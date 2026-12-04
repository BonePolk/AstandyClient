"""Offline checks for the staged or installed runtime (set PYTHONPATH)."""
import asyncio
import importlib
import json
from pathlib import Path
from types import SimpleNamespace

import pytest
from google.protobuf import descriptor_pb2 as pb
from Astandy.generated import API_METHODS, raw
from Astandy.generated.events import resolve_update
from Astandy.parser import Parser
from Astandy.schemes.messages_pb2 import Response
from Astandy.services.bolt import BoltRemoteService
from Astandy.services.player import PlayerRemoteService
from Astandy.services.handshake import HandshakeRemoteService

ROOT = Path(__file__).resolve().parents[1]
EVENTS = json.loads((ROOT / 'staging/Astandy/generated/event_listeners.json').read_text())


def message(record, kind):
    module = importlib.import_module('Astandy.generated.protos.' +
                                     Path(record[kind + '_proto_file']).stem + '_pb2')
    return getattr(module, record[kind + '_type'])


@pytest.mark.parametrize('record', API_METHODS, ids=lambda r: r['service'] + '.' + r['rpc_method'])
def test_method(record):
    service = getattr(raw, record['service'])
    method = record['rpc_method']
    request = message(record, 'request')()
    target = getattr(service, method + 'Request')(request)
    assert target.code == record['rpc_code'] != 0
    assert target.request == request.SerializeToString()
    assert target.secure is None  # Unknown in the new attributes, not guessed.
    wire = Parser.new_msg('test', target.code, target.request, target.service, target.method)
    from Astandy.generated.protos.rpc_message_pb2 import RpcRequest
    decoded = RpcRequest.FromString(wire)
    assert decoded.methodId == target.code
    assert decoded.params[0].one == target.request
    response_cls = message(record, 'response')
    response = Response()
    response.data.add(one=response_cls().SerializeToString())

    async def rpc_call(actual, **kwargs):
        assert actual == target
        assert kwargs == {'timeout': 7}
        return response

    result = asyncio.run(getattr(service, method)(SimpleNamespace(rpc_call=rpc_call), request, timeout=7))
    assert isinstance(result, response_cls)
    for alias in record['aliases']:
        for suffix in ('', 'Request', 'Response'):
            assert getattr(service, alias + suffix) is getattr(service, method + suffix)


@pytest.mark.parametrize('record', EVENTS, ids=lambda r: r['listener'] + '.' + r['event_method'])
def test_event(record):
    cls = message(record, 'payload')
    payload = cls().SerializeToString()
    for listener, name in [(record['listener'], record['event_method']), ('', '')]:
        update = resolve_update(listener, name, record['event_code'], payload)
        assert isinstance(update.data, cls)
        assert update.code == record['event_code']


def test_all_application_descriptors():
    descriptors = pb.FileDescriptorSet.FromString((ROOT / 'dump/descriptors.pb').read_bytes())
    for file in descriptors.file:
        if file.name.startswith('google/'):
            continue
        module = importlib.import_module('Astandy.generated.protos.' + Path(file.name).stem + '_pb2')
        actual = pb.FileDescriptorProto.FromString(module.DESCRIPTOR.serialized_pb)
        assert actual.package == file.package
        expected = {m.name: m for m in file.message_type}
        assert {m.name for m in actual.message_type} == set(expected)
        for msg in actual.message_type:
            assert [(f.name, f.number, f.type, f.type_name) for f in msg.field] == [
                (f.name, f.number, f.type, f.type_name) for f in expected[msg.name].field]


def test_convenience_services():
    calls = []

    async def rpc_call(target):
        calls.append(target)
        response = Response()
        response.data.add(one=b'')
        return response

    client = SimpleNamespace(raw=raw, rpc_call=rpc_call)
    assert asyncio.run(BoltRemoteService.subscribe(client, 'test-topic')) is True
    assert calls[-1].code == 41
    assert asyncio.run(HandshakeRemoteService.handshake(client, 'test-ticket')) is True
    assert calls[-1].code == 3
    result = asyncio.run(PlayerRemoteService.me(client))
    assert calls[-1].code == 23
    assert result.DESCRIPTOR.name == 'GetPlayerResponse'
