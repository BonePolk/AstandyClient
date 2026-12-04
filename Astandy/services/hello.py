from secrets import token_bytes

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPrivateKey, RSAPublicNumbers

import Astandy
from Astandy.types.rpc_target import RpcTarget
from Astandy.generated.protos import hello_message_pb2 as hello
from Astandy.types.service import Service

class HelloRemoteService(Service):
    def __init__(self):
        super().__init__()

        self._rsa_key: RSAPrivateKey
        self._public_nums: RSAPublicNumbers
        
    def generate_keys(self):
        self._rsa_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=1024
        )
        self._public_nums = self._rsa_key.public_key().public_numbers()

    async def hello(self: 'Astandy.StandClient'):
        request = hello.HelloRequestV2(
            sdkVersion = "0.27.1"
        )

        target = RpcTarget(2, 'HelloRemoteService', "helloV2", request.SerializeToString(), secure=False)
        raw_response = await self.rpc_call(target)

        self.logger.info(f"{raw_response}")

        return True
