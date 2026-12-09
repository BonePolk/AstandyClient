import random
from urllib.parse import unquote, urlsplit

import aiohttp

from .client import StandClient
from .generated.protos import relay_message_pb2 as relay


class SomniaClient(StandClient):
    """
    Client with automatic login through Somnia.

    :param key: Somnia API key
    :param base_url: Somnia API address
    :param api_timeout: How long to wait for an API reply, in seconds
    """
    def __init__(self,
                 key: str,
                 *args,
                 base_url='https://somnia.pro/api/v1',
                 api_timeout=45.0,
                 **kwargs
            ):
        super().__init__('', *args, **kwargs)

        self._somnia_key = key
        self.email: str | None = None
        self.accounts: dict[str, dict] = {}
        self.base_url = base_url.rstrip('/')
        self.api_timeout = api_timeout

    async def _api_request(self, method: str, path: str, payload=None) -> dict:
        async with aiohttp.ClientSession(
            headers={'Authorization': f'Bearer {self._somnia_key}'},
            cookie_jar=aiohttp.DummyCookieJar(),
            timeout=aiohttp.ClientTimeout(total=self.api_timeout)
        ) as session:
            async with session.request(
                method,
                f'{self.base_url}{path}',
                json=payload,
                allow_redirects=False
            ) as response:
                response.raise_for_status()
                if 300 <= response.status < 400:
                    raise RuntimeError('Somnia API returned an unexpected redirect')
                data = await response.json()

        if not isinstance(data, dict):
            raise RuntimeError('Somnia API returned a non-object response')

        return data

    @staticmethod
    def _required_text(data: dict, field: str) -> str:
        value = data.get(field)
        if not isinstance(value, str) or not value:
            raise RuntimeError(f'Somnia API missing required string: {field}')

        return value

    async def somnia_me(self) -> dict:
        """
        Check API key and subscription.
        """
        return await self._api_request('GET', '/me')

    async def somnia_accounts(self) -> list[dict]:
        """
        Get saved Somnia accounts.
        """
        data = await self._api_request('GET', '/accounts')
        accounts = data.get('accounts')
        if not isinstance(accounts, list):
            raise RuntimeError('Somnia API missing accounts list')

        return accounts

    async def get_accounts(self) -> dict[str, dict]:
        """
        Load accounts again and return a dictionary with emails as keys.
        """
        accounts = {}
        for account in await self.somnia_accounts():
            if not isinstance(account, dict):
                raise RuntimeError('Somnia API returned an invalid account')
            email = self._required_text(account, 'email').strip().lower()
            accounts[email] = account

        self.accounts = accounts
        return self.accounts

    async def start(self, email: str | None = None):
        """
        Start the client with a saved Somnia account.

        :param email: Account email. Leave it out to load accounts and pick one at random.
        """
        task = getattr(self, '_run_task', None)
        if self._running or (task is not None and not task.done()):
            raise RuntimeError('Client is already started')

        if email is None:
            accounts = await self.get_accounts()
            if not accounts: raise ValueError('Somnia has no saved accounts')
            email = random.choice(list(accounts))

        if not isinstance(email, str) or not email.strip():
            raise ValueError('email must be a non-empty string')

        self.email = email.strip().lower()
        await super().start()

    async def _connect(self):
        if not self.email: raise ValueError('Select an account with start() before connecting')

        payload = {'email': self.email}

        data = await self._api_request('POST', '/handshake', payload)
        self._handshake = self._required_text(data, 'handshake')
        self._set_proxy(data.get('proxy'))

        await super()._connect()

    def _set_proxy(self, proxy: str | None):
        self.proxy_host = None
        self.proxy_port = None
        self.proxy_username = None
        self.proxy_password = None

        if not proxy or proxy == '(SOMNIA PROXY)': return

        parsed = urlsplit(proxy)
        if parsed.scheme != 'socks5' or not parsed.hostname or not parsed.port:
            raise ValueError('Somnia API returned an invalid SOCKS5 proxy')

        self.proxy_host = parsed.hostname
        self.proxy_port = parsed.port
        self.proxy_username = unquote(parsed.username) if parsed.username is not None else None
        self.proxy_password = unquote(parsed.password) if parsed.password is not None else None

    async def _warden(self, **payload):
        return await self.raw.RelayRemoteService.execute(
            self,
            relay.ExecuteRequest(
                payload={'provider': b'warden', **payload}
            )
        )

    async def _before_connected(self):
        await super()._before_connected()
        await self.handshake(self._handshake)

        token_response: relay.ExecuteResponse = await self._warden(method=b'token')
        token = token_response.values.items.get('token')
        if not token: raise RuntimeError('Warden did not return a session token')

        features_response: relay.ExecuteResponse = await self._warden(
            method=b'features',
            platform=b'android',
            cpu_arch=b'arm64',
            store=b'google_play'
        )
        data4 = features_response.values.items.get('data4')
        if not data4: raise RuntimeError('Warden did not return data4 challenge')

        data = await self._api_request('POST', '/device/run', {
            'email': self.email,
            'req': data4,
            'nonce': token
        })
        result = self._required_text(data, 'result')

        await self._warden(
            method=b'feature',
            name=b'data4',
            data=result.encode('utf-8')
        )
        await self.me()
