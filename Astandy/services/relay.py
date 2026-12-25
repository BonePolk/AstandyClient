import Astandy
from Astandy.generated.protos import relay_message_pb2 as relay
from Astandy.types.service import Service


class RelayRemoteService(Service):
    def __init__(self):
        super().__init__()

    async def execute(self: 'Astandy.StandClient', payload: dict[str, bytes]):
        raise NotImplementedError
