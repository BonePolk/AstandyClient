from __future__ import annotations

import json
import keyword
import argparse
import re
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DUMPER_DIR = ROOT / "Dumper"
API_METHODS_PATH = DUMPER_DIR / "dump" / "api_methods.json"
EVENT_LISTENERS_PATH = DUMPER_DIR / "dump" / "event_listeners.json"
PROTO_SOURCE_CANDIDATES = (
    DUMPER_DIR / "dump" / "protos"
)
OUTPUT_DIR = ROOT / "Astandy" / "generated"
LEGACY_PROTO_BUILD_DIR = OUTPUT_DIR / "proto_src"
LEGACY_RUNTIME_PATH = OUTPUT_DIR / "runtime.py"
PROTO_OUTPUT_DIR = OUTPUT_DIR / "protos"
DOCS_RAW_PATH = ROOT / "docs" / "raw.md"


PROTOS_INIT = '''from __future__ import annotations

import sys
from pathlib import Path


_PROTO_DIR = str(Path(__file__).resolve().parent)
if _PROTO_DIR not in sys.path:
    sys.path.insert(0, _PROTO_DIR)
'''


GENERATED_INIT = '''from .metadata import API_METHODS, API_METHODS_BY_SERVICE
from Astandy.types.rpc_target import RpcTarget
from .events import (
    GENERATED_UPDATES,
    GENERATED_UPDATES_BY_NAME,
    UPDATE_INDEX,
    GeneratedEvent,
    GeneratedEvents,
    resolve_update,
)
from .services import services

CADATA = \'''-----BEGIN CERTIFICATE-----
MIIESTCCAzGgAwIBAgIURvZnI5HhVeWWTrA8jjdZqmHsZDYwDQYJKoZIhvcNAQEL
BQAwgZkxCzAJBgNVBAYTAkNZMREwDwYDVQQIDAhMaW1hc3NvbDERMA8GA1UECgwI
QXhsZWJvbHQxDzANBgNVBAcMBkRldk9wczEeMBwGA1UEAwwVQ2VydGlmaWNhdGUg
QXV0aG9yaXR5MQ8wDQYDVQQLDAZEZXZPcHMxIjAgBgkqhkiG9w0BCQEWE2Rldm9w
c0BheGxlYm9sdC5jb20wHhcNMjQxMDIyMTEwNjQwWhcNMzQxMDEwMTEwNjQwWjCB
mTELMAkGA1UEBhMCQ1kxETAPBgNVBAgMCExpbWFzc29sMREwDwYDVQQKDAhBeGxl
Ym9sdDEPMA0GA1UEBwwGRGV2T3BzMR4wHAYDVQQDDBVDZXJ0aWZpY2F0ZSBBdXRo
b3JpdHkxDzANBgNVBAsMBkRldk9wczEiMCAGCSqGSIb3DQEJARYTZGV2b3BzQGF4
bGVib2x0LmNvbTCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQoCggEBANKXifNv
kS2NOTTwnb4f2mfD2jO2mlG4RYmj1xwyDWaxhUSzJ7Jht2xX0t7M5V7rsnav5SAY
YaSzn70BKuR4KOhyKALl86kyYxdt83AaCAmAxikIlar4KFELM4XrsqzbebRt/tXS
eMBH4BV0gmE32xMG16s+N9kAp+NODktZQiOo/RVsCSdPtPFcxqq14kmjWjTYsO4A
rCRGp9e7GVLRf9KFN2U4YBFvDrDrWJzQEDTnNbyzhrBT1xBkLMim6fEY32TZ/NGm
pOG0qvZPceeIViMDxKsP0ufUduYycLDIGuitP3x46+l39w/Ti6VdHaUkCKmVk6W8
LHrVHcQ+IFZt4m8CAwEAAaOBhjCBgzAdBgNVHQ4EFgQU9Qhz93lF/mWhO7dXtjSU
lVjhA+owHwYDVR0jBBgwFoAU9Qhz93lF/mWhO7dXtjSUlVjhA+owEgYDVR0TAQH/
BAgwBgEB/wIBADAOBgNVHQ8BAf8EBAMCAQYwHQYDVR0lBBYwFAYIKwYBBQUHAwEG
CCsGAQUFBwMCMA0GCSqGSIb3DQEBCwUAA4IBAQCxAD5io1i7JdX0fuRgkwCVX435
ZgWSTwZdyIInZ5sstoVyJX7JsZiSVcqxdFWP8FFk5sxbkNL/TtoPoK5OWDXp9DtD
kNl+A7lgOMkpOdY8vKTGEk6yhSmOUENB2agP8VqMSB8VbLgpdV6/cgdeoDGJtG0z
GQu2t+x0cUfvY3aTpXAoj06fyFm2CAUyjzM6Ks1fqTDnl8MFnJ5Jen2xjGF+EFLd
daVqeKur2T039baj2qEMRIYHyOjf63yNPVU8r/mTG8wBm26lJzCx9ADIxGyW5KrJ
8l8L2p6+gBAjubM6gQ3Dh5w4ydVRTUdgDVsMLE0pO9h3LQzuG3tye1hUWjtZ
-----END CERTIFICATE-----''\'


raw = services
events = GeneratedEvents


class GeneratedServices:
    raw = services


class Generated(GeneratedServices, GeneratedEvents):
    pass


__all__ = [
    "API_METHODS",
    "API_METHODS_BY_SERVICE",
    "GENERATED_UPDATES",
    "GENERATED_UPDATES_BY_NAME",
    "UPDATE_INDEX",
    "CADATA",
    "GeneratedEvent",
    "Generated",
    "GeneratedEvents",
    "GeneratedServices",
    "RpcTarget",
    "events",
    "resolve_update",
    "raw",
    "services",
]
'''


README = '''# Astandy/generated

This folder holds the generated API code used by the client.

The generator reads:

- `Dumper/dump/api_methods.json`
- `Dumper/dump/event_listeners.json`
- `Dumper/dump/protos/*.proto`

Method names come from DLL names, with the first letter changed to lower case.
All current requests use numeric RPC codes. If encryption is unknown, its value
stays `None` in the API data and request targets. Old method names still work
when they match one new method.

Contents:

- `services.py` - methods to build `RpcTarget` objects, read responses, and call services.
- `events.py` - event data classes, decorators, and event lookup tables.
- `protos/` - generated protobuf Python modules.
- `metadata.py` - dumped RPC method data.

The tools are in `Dumper/`. Files in this folder are used by the client. Include them in the Python package.

Example:

```python
from Astandy.generated.protos import matches_message_pb2

request = matches_message_pb2.GetPlayerMatchesRequest()
response = await client.raw.MatchesRemoteService.getPlayerMatches(client, request)
```
'''


def proto_module_name(proto_file: str | None) -> str | None:
    if not proto_file:
        return None
    return Path(proto_file).with_suffix("").name + "_pb2"


def message_expr(proto_file: str | None, message_name: str | None) -> str | None:
    module_name = proto_module_name(proto_file)
    if not module_name or not message_name:
        return None
    return f"{module_name}.{message_name}"


def pascal_identifier(*parts: str) -> str:
    raw = "_".join(part for part in parts if part)
    tokens = [token for token in re.split(r"[^0-9A-Za-z]+", raw) if token]
    return "".join(token[:1].upper() + token[1:] for token in tokens) or "Generated"


def constant_identifier(*parts: str) -> str:
    raw = "_".join(part for part in parts if part)
    raw = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", raw)
    raw = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", raw)
    raw = re.sub(r"[^0-9A-Za-z]+", "_", raw)
    raw = re.sub(r"_+", "_", raw).strip("_").upper()
    if not raw:
        raw = "GENERATED"
    if raw[0].isdigit():
        raw = "_" + raw
    return raw


def python_identifier(name: str) -> str:
    name = re.sub(r"[^0-9A-Za-z_]", "_", name)
    if not name:
        return "generated"
    if name[0].isdigit():
        name = "_" + name
    return name


def is_cancellation_token(parameter: dict) -> bool:
    return parameter.get("full_type") == "System.Threading.CancellationToken"


def method_parameters(record: dict) -> list[dict]:
    return [parameter for parameter in record["parameters"] if not is_cancellation_token(parameter)]


def primitive_parameters(record: dict) -> list[dict]:
    return [
        parameter
        for parameter in method_parameters(record)
        if parameter["type"] in {"string", "byte[]", "int", "long", "float", "double", "bool"}
    ]


def load_api_methods() -> list[dict]:
    records = json.loads(API_METHODS_PATH.read_text(encoding="utf-8"))
    messages = current_proto_messages()
    legacy_path = DUMPER_DIR / "dump" / "legacy_api_methods.json"
    legacy = json.loads(legacy_path.read_text()) if legacy_path.exists() else []
    def signature(r):
        return (r['service'], r.get('request_full_type'), r.get('response_full_type'))
    counts = {}
    for r in records:
        counts[signature(r)] = counts.get(signature(r), 0) + 1
    for record in records:
        record['rpc_method'] = record['method_name'][:1].lower() + record['method_name'][1:]
        if not record['rpc_code']:
            raise ValueError('Wire method name is unknown for a zero-code RPC')
        for kind in ('request', 'response'):
            attach_proto(record, kind, messages)
        record['aliases'] = sorted({old['rpc_method'] for old in legacy
                                    if signature(old) == signature(record)
                                    and counts[signature(record)] == 1
                                    and old['rpc_method'] != record['rpc_method']})
    for record in records:
        other_names = {r['rpc_method'] for r in records if r['service'] == record['service']
                       and r is not record}
        record['aliases'] = [a for a in record['aliases'] if a not in other_names]
    return records


def current_proto_messages() -> dict:
    from google.protobuf.descriptor_pb2 import FileDescriptorSet
    descriptors = FileDescriptorSet.FromString((DUMPER_DIR / 'dump/descriptors.pb').read_bytes())
    messages = {}
    for file in descriptors.file:
        for message in file.message_type:
            full_type = file.options.csharp_namespace + '.' + message.name
            if full_type in messages:
                raise ValueError(f'Duplicate CLR message: {full_type}')
            messages[full_type] = (file.name, file.package, file.package + '.' + message.name)
    return messages


def attach_proto(record: dict, kind: str, messages: dict) -> None:
    full_type = record.get(kind + '_full_type')
    info = messages.get(full_type)
    if full_type and not info:
        raise ValueError(f'No schema for {full_type}')
    for suffix, value in zip(('file', 'package', 'full_name'), info or (None, None, None)):
        record[kind + '_proto_' + suffix] = value


def load_event_listeners() -> list[dict]:
    if not EVENT_LISTENERS_PATH.exists():
        return []
    records = json.loads(EVENT_LISTENERS_PATH.read_text(encoding="utf-8"))
    messages = current_proto_messages()
    for record in records:
        if record['listener'].startswith('I') and record['listener'][1:2].isupper():
            record['listener'] = record['listener'][1:]
        record['event_method'] = record['method_name'][:1].lower() + record['method_name'][1:]
        attach_proto(record, 'payload', messages)
    return records


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def proto_source_dir() -> Path:
    if PROTO_SOURCE_CANDIDATES.is_dir() and any(PROTO_SOURCE_CANDIDATES.glob("*.proto")):
        return PROTO_SOURCE_CANDIDATES
    raise RuntimeError(f"no .proto files found in: {PROTO_SOURCE_CANDIDATES}")


def has_proto_file(file_name: str) -> bool:
    return (proto_source_dir() / file_name).exists()


def should_generate_hello_service(api_methods: list[dict]) -> bool:
    return has_proto_file("hello_message.proto") and not any(
        record["service"] == "HelloRemoteService" for record in api_methods
    )


def synthetic_hello_method() -> dict:
    return {
        "service": "HelloRemoteService",
        "rpc_method": "hello",
        "rpc_code": 1,
        "xmm": 0,
        "encrypted": True,
        "request_type": "HelloRequest",
        "request_proto_file": "generator/dumped_proto_so2/hello_message.proto",
        "request_proto_full_name": "standoff.rpc.support.HelloRequest",
        "response_type": "HelloResponse",
        "response_proto_file": "generator/dumped_proto_so2/hello_message.proto",
        "response_proto_full_name": "standoff.rpc.support.HelloResponse",
        "parameters": [
            {
                "name": "request",
                "type": "HelloRequest",
                "full_type": "standoff.rpc.support.HelloRequest",
            }
        ],
        "synthetic": True,
    }


def run_protoc() -> None:
    protoc = DUMPER_DIR / "protoc"
    if not protoc.exists():
        raise RuntimeError("Bundled protoc 25.8 is required for protobuf 4/5/6 compatibility")

    source_dir = proto_source_dir()
    if PROTO_OUTPUT_DIR.exists():
        shutil.rmtree(PROTO_OUTPUT_DIR)
    PROTO_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    proto_files = [str(path) for path in sorted(source_dir.glob("*.proto"))]
    
    command = [
        str(protoc),
        "-I",
        str(source_dir),
        f"--python_out={PROTO_OUTPUT_DIR}",
        f"--pyi_out={PROTO_OUTPUT_DIR}",
        # f"--protobuf-to-pydantic_out={PROTO_OUTPUT_DIR}",
        *proto_files,
    ]
    subprocess.run(command, check=True)

def generate_metadata(api_methods: list[dict]) -> str:
    by_service: dict[str, list[dict]] = {}
    for record in api_methods:
        by_service.setdefault(record["service"], []).append(record)

    return (
        "# This file was automatically generated by Dumper/generate_generated.py.\n\n"
        f"API_METHODS = {api_methods!r}\n\n"
        f"API_METHODS_BY_SERVICE = {by_service!r}\n"
    )


def generate_services(api_methods: list[dict]) -> str:
    include_hello_service = should_generate_hello_service(api_methods)
    modules = sorted(
        {
            proto_module_name(record.get(key))
            for record in api_methods
            for key in ("request_proto_file", "response_proto_file")
            if proto_module_name(record.get(key))
        }
    )
    if include_hello_service and "hello_message_pb2" not in modules:
        modules.append("hello_message_pb2")
        modules.sort()

    services: dict[str, list[dict]] = {}
    for record in api_methods:
        services.setdefault(record["service"], []).append(record)

    lines = [
        "# This file was automatically generated by Dumper/generate_generated.py.",
        "from __future__ import annotations",
        "",
        "from . import protos as _generated_protos",
        "",
        "from Astandy.parser import Parser",
        "from Astandy.types.rpc_target import RpcTarget",
    ]

    for module in modules:
        lines.append(f"from .protos import {module}")

    lines.append("")
    lines.append("")

    if include_hello_service:
        lines.extend(
            [
                "class HelloRemoteService:",
                "    _hello_CODE = 1",
                "    _hello_METHOD = 'hello'",
                "",
                "    @staticmethod",
                "    def helloRequest(request: hello_message_pb2.HelloRequest):",
                "        return RpcTarget(HelloRemoteService._hello_CODE, 'HelloRemoteService', HelloRemoteService._hello_METHOD, request.SerializeToString(), secure=True)",
                "",
                "    @staticmethod",
                "    def helloResponse(response) -> hello_message_pb2.HelloResponse:",
                "        return Parser.parse_rpc_response(response, hello_message_pb2.HelloResponse)",
                "",
                "    @staticmethod",
                "    async def hello(client, request: hello_message_pb2.HelloRequest, timeout=None):",
                "        target = HelloRemoteService.helloRequest(request)",
                "        if timeout is None:",
                "            response = await client.rpc_call(target)",
                "        else:",
                "            response = await client.rpc_call(target, timeout=timeout)",
                "        return HelloRemoteService.helloResponse(response)",
                "",
                "",
            ]
        )

    for service_name, records in services.items():
        lines.append(f"class {service_name}:")
        for record in records:
            lines.append(f"    _{record['rpc_method']}_CODE = {record['rpc_code']!r}")
            lines.append(f"    _{record['rpc_method']}_METHOD = {record['rpc_method']!r}")
        lines.append("")

        for record in records:
            encrypted = record["encrypted"]
            code_name = f"{service_name}._{record['rpc_method']}_CODE"
            service_const_name = f"{service_name!r}"
            method_name = f"{service_name}._{record['rpc_method']}_METHOD"
            request_expr = message_expr(record.get("request_proto_file"), record.get("request_type"))
            response_expr = message_expr(record.get("response_proto_file"), record.get("response_type"))
            primitive_params = primitive_parameters(record)

            if request_expr:
                lines.append("    @staticmethod")
                lines.append(
                    f"    def {record['rpc_method']}Request(request: {request_expr}):"
                )
                lines.append(
                    f"        return RpcTarget({code_name}, {service_const_name}, {method_name}, request.SerializeToString(), secure={encrypted!r})"
                )
            elif primitive_params:
                args = [f"value{index}" for index, _ in enumerate(primitive_params)]
                lines.append("    @staticmethod")
                lines.append(f"    def {record['rpc_method']}Request({', '.join(args)}):")
                params_repr = ", ".join(
                    f"({parameter['type']!r}, value{index})"
                    for index, parameter in enumerate(primitive_params)
                )
                lines.append(
                    f"        request_payload = Parser.serialize_primitive_request([{params_repr}])"
                )
                lines.append(
                    f"        return RpcTarget({code_name}, {service_const_name}, {method_name}, request_payload, secure={encrypted!r})"
                )
            else:
                lines.append("    @staticmethod")
                lines.append(f"    def {record['rpc_method']}Request():")
                lines.append(f"        return RpcTarget({code_name}, {service_const_name}, {method_name}, None, secure={encrypted!r})")

            lines.append("")

            if response_expr:
                lines.append("    @staticmethod")
                lines.append(
                    f"    def {record['rpc_method']}Response(response) -> {response_expr}:"
                )
                lines.append(
                    f"        return Parser.parse_rpc_response(response, {response_expr})"
                )
            else:
                lines.append("    @staticmethod")
                lines.append(f"    def {record['rpc_method']}Response(response) -> None:")
                lines.append("        return Parser.parse_empty_rpc_response(response)")

            lines.append("")

            call_args = ["client"]
            request_call_args: list[str] = []
            if request_expr:
                call_args.append(f"request: {request_expr}")
                request_call_args.append("request")
            elif primitive_params:
                for index, _ in enumerate(primitive_params):
                    arg = f"value{index}"
                    call_args.append(arg)
                    request_call_args.append(arg)
            call_args.append("timeout=None")
            request_call = ", ".join(request_call_args)
            if request_call:
                request_call = ", " + request_call

            lines.append("    @staticmethod")
            lines.append(f"    async def {record['rpc_method']}({', '.join(call_args)}):")
            lines.append(
                f"        target = {service_name}.{record['rpc_method']}Request({request_call.lstrip(', ')})"
            )
            lines.append("        if timeout is None:")
            lines.append("            response = await client.rpc_call(target)")
            lines.append("        else:")
            lines.append("            response = await client.rpc_call(target, timeout=timeout)")
            lines.append(f"        return {service_name}.{record['rpc_method']}Response(response)")
            lines.append("")

        for record in records:
            for alias in record.get('aliases', []):
                for suffix in ('', 'Request', 'Response'):
                    lines.append(f"    {alias}{suffix} = {record['rpc_method']}{suffix}")
        lines.append("")

        lines.append("")

    lines.append("class services:")
    if include_hello_service:
        lines.append("    HelloRemoteService = HelloRemoteService")
    for service_name in services:
        lines.append(f"    {service_name} = {service_name}")
    lines.append("")
    lines.append("")
    lines.append("__all__ = [")
    if include_hello_service:
        lines.append("    'HelloRemoteService',")
    for service_name in services:
        lines.append(f"    {service_name!r},")
    lines.append("    'services',")
    lines.append("]")
    lines.append("")

    return "\n".join(lines)


def generate_events(event_listeners: list[dict]) -> str:
    modules = sorted(
        {
            proto_module_name(record.get("payload_proto_file"))
            for record in event_listeners
            if proto_module_name(record.get("payload_proto_file"))
        }
    )

    lines = [
        "# This file was automatically generated by Dumper/generate_generated.py.",
        "from __future__ import annotations",
        "",
        "from collections.abc import Callable",
        "",
        "from google.protobuf.message import Message",
        "",
        "from . import protos as _generated_protos",
        "",
        "from Astandy.listener import Listener",
        "from Astandy.types.update import Update",
    ]

    for module in modules:
        lines.append(f"from .protos import {module}")

    lines.extend(
        [
            "",
            "",
            "class GeneratedUpdate(Update):",
            "    listener: str = ''",
            "    method: str = ''",
            "    code: int = 0",
            "",
            "    def __init__(self):",
            "        super().__init__()",
            "        self.data: Message | bytes | None = None",
            "",
            "    def __str__(self):",
            "        return f'{self.__class__.__name__}(event={self.event}, data={self.data})'",
            "",
            "",
            "class GeneratedEvent:",
        ]
    )

    event_infos: list[dict[str, str | int | None]] = []
    used_constants: set[str] = set()
    used_classes: set[str] = set()
    for index, record in enumerate(event_listeners):
        const_name = constant_identifier(record["listener"], record["event_method"])
        if const_name in used_constants:
            const_name = f"{const_name}_{index}"
        used_constants.add(const_name)

        class_base = pascal_identifier(record["listener"], record["event_method"])
        if class_base in used_classes:
            class_base = f"{class_base}{index}"
        used_classes.add(class_base)

        event_key = f"{record['listener']}.{record['event_method']}"
        lines.append(f"    {const_name} = {event_key!r}")
        event_infos.append(
            {
                "const_name": const_name,
                "class_base": class_base,
                "event_key": event_key,
                "listener": record["listener"],
                "event_method": record["event_method"],
                "event_code": int(record["event_code"]),
                "payload_expr": message_expr(record.get("payload_proto_file"), record.get("payload_type")),
            }
        )

    if not event_infos:
        lines.append("    pass")

    code_map: dict[int, list[str]] = {}
    name_map: dict[tuple[str, str], str] = {}
    for info in event_infos:
        code_map.setdefault(int(info["event_code"]), []).append(f"{info['class_base']}Update")
        name_map[(str(info["listener"]), str(info["event_method"]))] = f"{info['class_base']}Update"

    lines.extend(
        [
            "",
            f"    _CODES = {sorted(code_map)!r}",
            "",
            "    @staticmethod",
            "    def has_value(item):",
            "        return item in GeneratedEvent._CODES",
            "",
            "",
        ]
    )

    decorator_classes: list[str] = []
    for info in event_infos:
        class_base = str(info["class_base"])
        const_name = str(info["const_name"])
        payload_expr = info["payload_expr"]
        listener_name = str(info["listener"])
        method_name = str(info["event_method"])
        method_identifier = python_identifier(method_name)
        unique_method_identifier = python_identifier(class_base)

        decorator_classes.append(class_base)
        lines.extend(
            [
                f"class {class_base}Update(GeneratedUpdate):",
                f"    event = GeneratedEvent.{const_name}",
                f"    listener = {listener_name!r}",
                f"    method = {method_name!r}",
                f"    code = {int(info['event_code'])!r}",
                "",
                "    def __init__(self, payload: bytes):",
                "        super().__init__()",
                "        self.payload = payload",
            ]
        )
        if payload_expr:
            lines.extend(
                [
                    f"        self.data = {payload_expr}()",
                    "        self.data.ParseFromString(payload)",
                ]
            )
        else:
            lines.append("        self.data = payload")

        lines.extend(
            [
                "",
                "",
                f"class {class_base}Listener(Listener):",
                f"    event = GeneratedEvent.{const_name}",
                "",
                "    def __init__(self, callback):",
                "        super().__init__(callback)",
                "",
                f"    async def call(self, client, update: {class_base}Update):",
                "        await self._callback(client, update)",
                "",
                "",
                f"class {class_base}:",
                f"    def {unique_method_identifier}(self) -> Callable:",
                "        def decorator(func: Callable) -> Callable:",
                f"            self._dp.add_listener({class_base}Listener(func))",
                "            return func",
                "        return decorator",
            ]
        )
        if method_identifier != unique_method_identifier:
            lines.extend(
                [
                    "",
                    f"    def {method_identifier}(self) -> Callable:",
                    f"        return self.{unique_method_identifier}()",
                ]
            )
        lines.append("")
        lines.append("")

    if decorator_classes:
        bases = ", ".join(decorator_classes)
        lines.append(f"class GeneratedEvents({bases}):")
        lines.append("    pass")
    else:
        lines.append("class GeneratedEvents:")
        lines.append("    pass")

    lines.append("")
    lines.append("")
    lines.append("GENERATED_UPDATES = {")
    for code, update_classes in sorted(code_map.items()):
        lines.append(f"    {code!r}: [{', '.join(update_classes)}],")
    lines.append("}")
    lines.append("")
    lines.append("UPDATE_INDEX = {")
    for code in sorted(code_map):
        lines.append(f"    {code!r}: 0,")
    lines.append("}")
    lines.append("")
    lines.append("GENERATED_UPDATES_BY_NAME = {")
    for (listener_name, event_method), update_class in sorted(name_map.items()):
        lines.append(f"    ({listener_name!r}, {event_method!r}): {update_class},")
    lines.append("}")
    lines.append("")
    lines.append("")
    lines.append("def resolve_update(listener: str, event: str, code: int, payload: bytes):")
    lines.append("    update_cls = GENERATED_UPDATES_BY_NAME.get((listener, event))")
    lines.append("    if update_cls is None:")
    lines.append("        updates = GENERATED_UPDATES.get(code)")
    lines.append("        if not updates:")
    lines.append("            return None")
    lines.append("        update_cls = updates[UPDATE_INDEX.get(code, 0)]")
    lines.append("    return update_cls(payload)")
    lines.append("")

    return "\n".join(lines)


def generated_service_records(
    api_methods: list[dict], *, has_hello_proto: bool | None = None
) -> list[dict]:
    records: list[dict] = []
    include_hello = (should_generate_hello_service(api_methods)
                     if has_hello_proto is None else
                     has_hello_proto and not any(
                         record["service"] == "HelloRemoteService" for record in api_methods
                     ))
    if include_hello:
        records.append(synthetic_hello_method())
    records.extend(api_methods)
    return records


def markdown_anchor(title: str) -> str:
    anchor = re.sub(r"[^a-z0-9 -]", "", title.lower())
    return re.sub(r"\s+", "-", anchor).strip("-")


def docs_type(value: str | None) -> str:
    return f"`{value}`" if value else "`None`"


def docs_request(record: dict) -> str:
    if record.get("request_type"):
        return docs_type(record["request_type"])
    primitives = primitive_parameters(record)
    if primitives:
        return ", ".join(docs_type(parameter["type"]) for parameter in primitives)
    return "`None`"


def docs_source(record: dict) -> str:
    if record.get("synthetic"):
        return "synthetic"
    return "dll"


class DocsSchemas:
    """Read versioned protobuf descriptors without importing the client or game dumps."""

    def __init__(self):
        import ast
        from google.protobuf import descriptor_pb2

        self.messages = {}
        self.enums = {}
        self.modules = {}
        for path in sorted(PROTO_OUTPUT_DIR.glob("*_pb2.py")):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                        and node.func.attr == "AddSerializedFile"):
                    file = descriptor_pb2.FileDescriptorProto.FromString(ast.literal_eval(node.args[0]))
                    self._collect(file.package, file.message_type, file.enum_type, path.stem)

    def _collect(self, prefix, messages, enums, module):
        for enum in enums:
            name = prefix + "." + enum.name
            self.enums[name] = enum
            self.modules[name] = module
        for message in messages:
            name = prefix + "." + message.name
            self.messages[name] = message
            self.modules[name] = module
            self._collect(name, message.nested_type, message.enum_type, module)

    def name(self, record, kind):
        name = record.get(kind + "_proto_full_name")
        if name in self.messages:
            return name
        raise ValueError(f"Missing documentation schema: {record.get(kind + '_type')}")

    def link(self, name):
        name = name.lstrip(".")
        return f"[{name.rsplit('.', 1)[-1]}](#{markdown_anchor(name)})"

    def field_type(self, field):
        scalar = {1: "float (double)", 2: "float", 3: "int (int64)", 4: "int (uint64)",
                  5: "int (int32)", 6: "int (fixed64)", 7: "int (fixed32)",
                  8: "bool", 9: "str", 12: "bytes", 13: "int (uint32)",
                  15: "int (sfixed32)", 16: "int (sfixed64)",
                  17: "int (sint32)", 18: "int (sint64)"}
        name = field.type_name.lstrip(".")
        message = self.messages.get(name)
        if message is not None and message.options.map_entry:
            return f"dict[{self.field_type(message.field[0])}, {self.field_type(message.field[1])}]"
        value = self.link(name) if field.type in (11, 14) else scalar[field.type]
        return f"list[{value}]" if field.label == 3 else value

    def sample(self, field):
        name = field.type_name.lstrip(".")
        if field.label == 3:
            return "{}" if name in self.messages and self.messages[name].options.map_entry else "[]"
        if field.type == 11:
            return "{}"
        if field.type == 14:
            return str(self.enums[name].value[0].number)
        return {8: "False", 9: '"example"', 12: 'b"example"', 1: "0.0", 2: "0.0"}.get(field.type, "0")

    def table(self, name, prefix=""):
        fields = self.messages[name].field
        if not fields:
            return ["This message has no fields.", ""]
        lines = ["| Field | Python type | Default / notes |", "| --- | --- | --- |"]
        for field in fields:
            if field.label == 3:
                presence = "Empty by default"
            elif field.HasField("oneof_index"):
                group = self.messages[name].oneof_decl[field.oneof_index].name
                presence = "Optional" if field.proto3_optional else f"One of `{group}`"
            elif field.label == 2:
                presence = "Required by protobuf"
            elif field.type == 11:
                presence = "Not set by default"
            else:
                presence = f"Default: `{field.default_value}`" if field.HasField("default_value") else f"Default: `{self.sample(field).replace('example', '')}`"
            lines.append(f"| `{prefix}{field.name}` | {self.field_type(field)} | {presence} |")
        return lines + [""]

    def reference(self, roots):
        pending = list(roots)
        seen = set()
        lines = ["## Types and enum values", ""]
        while pending:
            name = pending.pop(0).lstrip(".")
            if name in seen:
                continue
            seen.add(name)
            if name in self.messages and self.messages[name].options.map_entry:
                pending.extend(f.type_name for f in self.messages[name].field if f.type_name)
                continue
            lines.extend([f"### {name}", "", f"Module: `{self.modules[name]}`", ""])
            if name in self.enums:
                lines.extend(["| Value | Number |", "| --- | ---: |"])
                lines.extend(f"| `{v.name}` | `{v.number}` |" for v in self.enums[name].value)
                lines.append("")
            else:
                lines.extend(self.table(name))
                pending.extend(f.type_name for f in self.messages[name].field if f.type_name)
        return lines


def generate_raw_docs(api_methods: list[dict], event_listeners: list[dict]) -> str:
    schemas = DocsSchemas()
    services = {}
    listeners = {}
    for record in api_methods:
        services.setdefault(record["service"], []).append(record)
    for record in event_listeners:
        listeners.setdefault(record["listener"], []).append(record)
    lines = ["# Raw Generated API", ""]
    for service, records in services.items():
        lines.extend([f"## {service}", "",
                      "Use field names exactly as shown, with the same upper and lower case letters. Replace example values with your own. A field can have a default value, but the server may still need you to set it.", ""])
        roots = []
        for record in records:
            method = record['rpc_method']
            request = message_expr(record.get('request_proto_file'), record.get('request_type'))
            response = message_expr(record.get('response_proto_file'), record.get('response_type'))
            primitives = primitive_parameters(record)
            args = ['client'] + ([f'request: {request}'] if request else [f'value{i}' for i, _ in enumerate(primitives)]) + ['timeout=None']
            lines.extend([f"### {method}", "", f"RPC code: `{record['rpc_code']}`", "", "```python", f"# {method}({', '.join(args)})", "```", "",
                          "`client`: your connected `StandClient`. `timeout`: how long to wait for the request, in seconds. You can leave it out.", ""])
            call_args = ['client']
            example = []
            if request:
                name = schemas.name(record, 'request')
                roots.append(name)
                lines.extend(["#### Request arguments", ""] + schemas.table(name))
                example.extend([f"from Astandy.generated.protos import {proto_module_name(record['request_proto_file'])}", "", f"request = {request}("])
                groups = set()
                for field in schemas.messages[name].field:
                    if field.HasField('oneof_index'):
                        if field.oneof_index in groups:
                            continue
                        groups.add(field.oneof_index)
                    if keyword.iskeyword(field.name):
                        example.append(f"    **{{{field.name!r}: {schemas.sample(field)}}},")
                    else:
                        example.append(f"    {field.name}={schemas.sample(field)},")
                example.append(")")
                call_args.append('request')
            elif primitives:
                lines.extend(["#### Arguments", "", "| Argument | Type |", "| --- | --- |"])
                for i, parameter in enumerate(primitives):
                    lines.append(f"| `value{i}` | `{parameter['type']}` |")
                    value = {'string': '"example"', 'byte[]': 'b"example"', 'bool': 'False', 'float': '0.0', 'double': '0.0'}.get(parameter['type'], '0')
                    example.append(f"value{i} = {value}")
                    call_args.append(f'value{i}')
                lines.append('')
            else:
                lines.extend(["This method has no request arguments.", ""])
            example.append(f"response = await client.raw.{service}.{method}({', '.join(call_args)})")
            lines.extend(["#### Example", "", "```python"] + example + ["```", ""])
            if response:
                name = schemas.name(record, 'response')
                roots.append(name)
                lines.extend([f"Returns: {schemas.link(name)}. Read its fields from `response`.", ""])
            else:
                lines.extend(["Returns: `None`.", ""])
        lines.extend(schemas.reference(roots))
    lines.extend(["## Generated Events", "",
                  "The client first finds an event by `(listener, event)`. If that fails, it tries the event code.", "",
                  "Event decorators take no arguments. Your handler gets `(client, update)`. Read event fields from `update.data`. If events share a short name, use the full decorator name shown below.", "",
                  "## Event listeners", ""])
    for listener, records in listeners.items():
        lines.append(f"- [{listener}](#{markdown_anchor(listener)}) - `{len(records)}` events")
    lines.append('')
    roots = []
    for listener, records in listeners.items():
        lines.extend([f"## {listener}", ""])
        for record in records:
            qualified = pascal_identifier(listener, record['event_method'])
            update = qualified + 'Update'
            lines.extend([f"### {listener}.{record['event_method']}", "", f"Code: `{record['event_code']}` · Update: `{update}`", "",
                          "```python", f"from Astandy.generated.events import {update}", "", f"@client.{qualified}()", f"async def handle_event(client, update: {update}):", "    print(update.data)", "```", ""])
            if record.get('payload_type'):
                name = schemas.name(record, 'payload')
                roots.append(name)
                lines.extend([f"Event data: {schemas.link(name)}", ""] + schemas.table(name, 'update.data.'))
            else:
                lines.extend(["Read the raw event bytes from `update.data`.", ""])
    if roots:
        lines.extend(schemas.reference(roots))
    return "\n".join(lines)


def main() -> int:
    global OUTPUT_DIR, PROTO_OUTPUT_DIR, LEGACY_PROTO_BUILD_DIR, LEGACY_RUNTIME_PATH, DOCS_RAW_PATH
    parser = argparse.ArgumentParser()
    parser.add_argument('--output-dir', type=Path, default=OUTPUT_DIR)
    parser.add_argument('--docs-output', type=Path, default=DOCS_RAW_PATH)
    args = parser.parse_args()
    OUTPUT_DIR = args.output_dir.resolve()
    PROTO_OUTPUT_DIR = OUTPUT_DIR / 'protos'
    LEGACY_PROTO_BUILD_DIR = OUTPUT_DIR / 'proto_src'
    LEGACY_RUNTIME_PATH = OUTPUT_DIR / 'runtime.py'
    DOCS_RAW_PATH = args.docs_output.resolve()
    api_methods = load_api_methods()
    event_listeners = load_event_listeners()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if LEGACY_PROTO_BUILD_DIR.exists():
        shutil.rmtree(LEGACY_PROTO_BUILD_DIR)
    if LEGACY_RUNTIME_PATH.exists():
        LEGACY_RUNTIME_PATH.unlink()
    run_protoc()

    write_text(PROTO_OUTPUT_DIR / "__init__.py", PROTOS_INIT)
    write_text(OUTPUT_DIR / "__init__.py", GENERATED_INIT)
    write_text(OUTPUT_DIR / "metadata.py", generate_metadata(api_methods))
    write_text(OUTPUT_DIR / "services.py", generate_services(api_methods))
    write_text(OUTPUT_DIR / "events.py", generate_events(event_listeners))
    write_text(OUTPUT_DIR / "api_methods.json", json.dumps(api_methods, ensure_ascii=False, indent=2) + "\n")
    write_text(OUTPUT_DIR / "event_listeners.json", json.dumps(event_listeners, ensure_ascii=False, indent=2) + "\n")
    write_text(OUTPUT_DIR / "README.md", README)
    write_text(DOCS_RAW_PATH, generate_raw_docs(generated_service_records(api_methods), event_listeners))

    print(f"Generated {len(api_methods)} API methods and {len(event_listeners)} events into {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
