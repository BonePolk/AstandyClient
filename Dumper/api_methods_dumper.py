from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    import dnfile
except ImportError:  # pragma: no cover - exercised by users without deps.
    dnfile = None


SERVICE_ATTRIBUTE = "EHDFGFGDFBHAEEB"
METHOD_ATTRIBUTE = "FGFBHCFACCBFBAG"
EVENT_LISTENER_ATTRIBUTE = "ECDEGGAFAGEFADF"
EVENT_METHOD_ATTRIBUTE = "ADEECGDGECHDBBE"
CANCELLATION_TOKEN = "System.Threading.CancellationToken"


PRIMITIVE_TYPES = {
    0x01: "void",
    0x02: "bool",
    0x03: "char",
    0x04: "sbyte",
    0x05: "byte",
    0x06: "short",
    0x07: "ushort",
    0x08: "int",
    0x09: "uint",
    0x0A: "long",
    0x0B: "ulong",
    0x0C: "float",
    0x0D: "double",
    0x0E: "string",
    0x18: "IntPtr",
    0x19: "UIntPtr",
    0x1C: "object",
}


def heap_text(value: Any) -> str:
    return getattr(value, "value", str(value))


def heap_bytes(value: Any) -> bytes:
    return bytes(getattr(value, "value", getattr(value, "__data__", b"")))


def clean_generic_arity(name: str) -> str:
    return name.split("`", 1)[0]


def read_compressed_uint(data: bytes, offset: int) -> tuple[int, int]:
    first = data[offset]
    if first & 0x80 == 0:
        return first, offset + 1
    if first & 0xC0 == 0x80:
        return ((first & 0x3F) << 8) | data[offset + 1], offset + 2
    if first & 0xE0 == 0xC0:
        value = (
            ((first & 0x1F) << 24)
            | (data[offset + 1] << 16)
            | (data[offset + 2] << 8)
            | data[offset + 3]
        )
        return value, offset + 4
    raise ValueError(f"bad compressed uint at offset {offset}")


def read_ser_string(data: bytes, offset: int) -> tuple[str | None, int]:
    if data[offset] == 0xFF:
        return None, offset + 1

    size, offset = read_compressed_uint(data, offset)
    return data[offset : offset + size].decode("utf-8"), offset + size


def read_i32(data: bytes, offset: int) -> tuple[int, int]:
    return int.from_bytes(data[offset : offset + 4], "little", signed=True), offset + 4


def parse_service_attribute(data: bytes) -> str:
    if data[:2] != b"\x01\x00":
        raise ValueError("custom attribute blob has invalid prolog")
    service_name, _ = read_ser_string(data, 2)
    if not service_name:
        raise ValueError("service attribute has empty service name")
    return service_name


def parse_method_attribute(data: bytes) -> dict[str, Any]:
    if data[:2] != b"\x01\x00":
        raise ValueError("custom attribute blob has invalid prolog")

    rpc_name, offset = read_ser_string(data, 2)
    if not rpc_name:
        raise ValueError("method attribute has empty RPC name")

    rpc_code, offset = read_i32(data, offset)
    xmm, offset = read_i32(data, offset)
    encrypted = bool(data[offset])

    return {
        "rpc_method": rpc_name,
        "rpc_code": rpc_code,
        "xmm": xmm,
        "encrypted": encrypted,
    }


def parse_event_method_attribute(data: bytes) -> dict[str, Any]:
    if data[:2] != b"\x01\x00":
        raise ValueError("custom attribute blob has invalid prolog")

    event_name, offset = read_ser_string(data, 2)
    if not event_name:
        raise ValueError("event method attribute has empty event name")

    event_code, offset = read_i32(data, offset)
    xmm, offset = read_i32(data, offset)

    return {
        "event_method": event_name,
        "event_code": event_code,
        "xmm": xmm,
    }


@dataclass
class TypeName:
    kind: str
    name: str
    namespace: str = ""
    generic_args: list["TypeName"] = field(default_factory=list)
    element_type: "TypeName | None" = None

    def short(self) -> str:
        name = clean_generic_arity(self.name)
        if self.kind == "generic":
            args = ", ".join(arg.short() for arg in self.generic_args)
            return f"{name}<{args}>"
        if self.kind == "szarray":
            return f"{self.element_type.short()}[]"
        if self.kind == "array":
            return f"{self.element_type.short()}[*]"
        if self.kind == "byref":
            return f"ref {self.element_type.short()}"
        if self.kind == "ptr":
            return f"{self.element_type.short()}*"
        if self.kind == "pinned":
            return f"pinned {self.element_type.short()}"
        return name

    def full(self) -> str:
        if self.kind == "generic":
            base = self._full_base_name()
            args = ", ".join(arg.full() for arg in self.generic_args)
            return f"{base}<{args}>"
        if self.kind == "szarray":
            return f"{self.element_type.full()}[]"
        if self.kind == "array":
            return f"{self.element_type.full()}[*]"
        if self.kind == "byref":
            return f"ref {self.element_type.full()}"
        if self.kind == "ptr":
            return f"{self.element_type.full()}*"
        if self.kind == "pinned":
            return f"pinned {self.element_type.full()}"
        return self._full_base_name()

    def _full_base_name(self) -> str:
        name = clean_generic_arity(self.name)
        if self.namespace:
            return f"{self.namespace}.{name}"
        return name


@dataclass(frozen=True)
class ProtoMessage:
    name: str
    package: str
    file: str

    @property
    def full_name(self) -> str:
        if self.package:
            return f"{self.package}.{self.name}"
        return self.name


class SignatureReader:
    def __init__(self, dn: Any, data: bytes):
        self.dn = dn
        self.data = data
        self.offset = 0

    def read_u8(self) -> int:
        value = self.data[self.offset]
        self.offset += 1
        return value

    def read_compressed_uint(self) -> int:
        value, self.offset = read_compressed_uint(self.data, self.offset)
        return value

    def parse_method(self) -> dict[str, Any]:
        call_conv = self.read_u8()
        generic_param_count = 0
        if call_conv & 0x10:
            generic_param_count = self.read_compressed_uint()

        param_count = self.read_compressed_uint()
        return_type = self.parse_type()
        parameters = []

        for _ in range(param_count):
            if self.data[self.offset] == 0x41:  # SENTINEL for vararg methods.
                self.offset += 1
            parameters.append(self.parse_type())

        return {
            "call_convention": call_conv,
            "has_this": bool(call_conv & 0x20),
            "explicit_this": bool(call_conv & 0x40),
            "generic_param_count": generic_param_count,
            "return_type": return_type,
            "parameters": parameters,
        }

    def parse_type(self) -> TypeName:
        element_type = self.read_u8()

        if element_type in PRIMITIVE_TYPES:
            return TypeName("primitive", PRIMITIVE_TYPES[element_type])

        if element_type in (0x11, 0x12):  # VALUETYPE, CLASS
            return self.resolve_typedef_or_ref(
                self.read_compressed_uint(),
                "valuetype" if element_type == 0x11 else "class",
            )

        if element_type == 0x15:  # GENERICINST
            base = self.parse_type()
            arg_count = self.read_compressed_uint()
            args = [self.parse_type() for _ in range(arg_count)]
            return TypeName("generic", base.name, base.namespace, args)

        if element_type == 0x1D:  # SZARRAY
            return TypeName("szarray", "array", element_type=self.parse_type())

        if element_type == 0x14:  # ARRAY
            element = self.parse_type()
            self._skip_array_shape()
            return TypeName("array", "array", element_type=element)

        if element_type == 0x10:  # BYREF
            return TypeName("byref", "ref", element_type=self.parse_type())

        if element_type == 0x0F:  # PTR
            return TypeName("ptr", "ptr", element_type=self.parse_type())

        if element_type == 0x13:  # VAR
            return TypeName("generic-var", f"!{self.read_compressed_uint()}")

        if element_type == 0x1E:  # MVAR
            return TypeName("generic-method-var", f"!!{self.read_compressed_uint()}")

        if element_type in (0x1F, 0x20):  # CMOD_REQD, CMOD_OPT
            self.read_compressed_uint()
            return self.parse_type()

        if element_type == 0x45:  # PINNED
            return TypeName("pinned", "pinned", element_type=self.parse_type())

        return TypeName("unknown", f"ELEMENT_TYPE_0x{element_type:02x}")

    def resolve_typedef_or_ref(self, encoded: int, kind: str) -> TypeName:
        tag = encoded & 0x03
        rid = encoded >> 2
        if rid <= 0:
            return TypeName("unknown", f"<invalid:{encoded}>")

        try:
            if tag == 0:
                row = self.dn.net.mdtables.TypeDef[rid - 1]
            elif tag == 1:
                row = self.dn.net.mdtables.TypeRef[rid - 1]
            elif tag == 2:
                return self.resolve_typespec(rid)
            else:
                return TypeName("unknown", f"<TypeDefOrRef:{encoded}>")
        except IndexError:
            return TypeName("unknown", f"<TypeDefOrRef:{encoded}>")

        return TypeName(kind, heap_text(row.TypeName), heap_text(row.TypeNamespace))

    def resolve_typespec(self, rid: int) -> TypeName:
        try:
            row = self.dn.net.mdtables.TypeSpec[rid - 1]
        except IndexError:
            return TypeName("unknown", f"<TypeSpec:{rid}>")

        nested = SignatureReader(self.dn, heap_bytes(row.Signature))
        return nested.parse_type()

    def _skip_array_shape(self) -> None:
        rank = self.read_compressed_uint()
        sizes = self.read_compressed_uint()
        for _ in range(sizes):
            self.read_compressed_uint()
        lower_bounds = self.read_compressed_uint()
        for _ in range(lower_bounds):
            self.read_compressed_uint()
        _ = rank


def custom_attribute_name(attribute: Any, method_owner_by_id: dict[int, Any]) -> str:
    attribute_ctor = attribute.Type.row
    ctor_type = type(attribute_ctor).__name__

    if ctor_type == "MemberRefRow":
        owner = attribute_ctor.Class.row
    elif ctor_type == "MethodDefRow":
        owner = method_owner_by_id.get(id(attribute_ctor))
    else:
        owner = None

    if owner is None:
        return ""
    return heap_text(getattr(owner, "TypeName", getattr(owner, "Name", "")))


def metadata_token(table: int, rid: int) -> str:
    return f"0x{((table << 24) | rid):08X}"


def type_rows_by_method_id(dn: Any) -> dict[int, Any]:
    owners: dict[int, Any] = {}
    for type_row in dn.net.mdtables.TypeDef:
        for method_index in type_row.MethodList:
            owners[id(method_index.row)] = type_row
    return owners


def first_request_parameter(parameters: list[TypeName]) -> TypeName | None:
    for parameter in parameters:
        if parameter.full() != CANCELLATION_TOKEN:
            return parameter
    return None


def task_response_type(return_type: TypeName) -> TypeName | None:
    if return_type.kind != "generic":
        return None
    if clean_generic_arity(return_type.name) != "Task":
        return None
    if not return_type.generic_args:
        return None
    return return_type.generic_args[0]


def strip_proto_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return re.sub(r"//.*", "", text)


def display_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def load_proto_messages(proto_dir: Path | None) -> dict[str, ProtoMessage]:
    if proto_dir is None or not proto_dir.exists():
        return {}

    messages: dict[str, ProtoMessage] = {}
    for proto_file in sorted(proto_dir.glob("*.proto")):
        source = strip_proto_comments(proto_file.read_text(encoding="utf-8"))
        package_match = re.search(r"^\s*package\s+([\w.]+)\s*;", source, flags=re.M)
        package = package_match.group(1) if package_match else ""

        for match in re.finditer(r"^\s*message\s+(\w+)\s*\{", source, flags=re.M):
            message = ProtoMessage(
                name=match.group(1),
                package=package,
                file=display_path(proto_file),
            )
            messages.setdefault(message.name, message)

    return messages


def param_rows(method_row: Any) -> list[Any]:
    return [param_index.row for param_index in getattr(method_row, "ParamList", [])]


def dump_api_methods(
    dll_path: Path,
    proto_dir: Path | None = None,
    service_attribute: str = SERVICE_ATTRIBUTE,
    method_attribute: str = METHOD_ATTRIBUTE,
) -> list[dict[str, Any]]:
    dn = dnfile.dnPE(str(dll_path))
    proto_messages = load_proto_messages(proto_dir)

    method_owner_by_id = type_rows_by_method_id(dn)
    type_rids = {id(row): rid for rid, row in enumerate(dn.net.mdtables.TypeDef, 1)}
    method_rids = {id(row): rid for rid, row in enumerate(dn.net.mdtables.MethodDef, 1)}

    services: dict[int, str] = {}
    method_attributes: dict[int, dict[str, Any]] = {}

    for attribute in dn.net.mdtables.CustomAttribute:
        name = custom_attribute_name(attribute, method_owner_by_id)
        parent = attribute.Parent.row

        if name == service_attribute and type(parent).__name__ == "TypeDefRow":
            services[id(parent)] = parse_service_attribute(heap_bytes(attribute.Value))
        elif name == method_attribute and type(parent).__name__ == "MethodDefRow":
            method_attributes[id(parent)] = parse_method_attribute(heap_bytes(attribute.Value))

    records: list[dict[str, Any]] = []

    for type_row in dn.net.mdtables.TypeDef:
        service_name = services.get(id(type_row))
        if not service_name:
            continue

        for method_index in type_row.MethodList:
            method_row = method_index.row
            method_attr = method_attributes.get(id(method_row))
            if not method_attr:
                continue

            signature = SignatureReader(dn, heap_bytes(method_row.Signature)).parse_method()
            parameters = signature["parameters"]
            request_type = first_request_parameter(parameters)
            response_type = task_response_type(signature["return_type"])
            request_proto = proto_messages.get(request_type.short()) if request_type else None
            response_proto = proto_messages.get(response_type.short()) if response_type else None
            parameter_rows = param_rows(method_row)

            records.append(
                {
                    "service": service_name,
                    "class_name": heap_text(type_row.TypeName),
                    "class_namespace": heap_text(type_row.TypeNamespace),
                    "class_token": metadata_token(0x02, type_rids[id(type_row)]),
                    "rpc_method": method_attr["rpc_method"],
                    "method_name": heap_text(method_row.Name),
                    "method_token": metadata_token(0x06, method_rids[id(method_row)]),
                    "rpc_code": method_attr["rpc_code"],
                    "xmm": method_attr["xmm"],
                    "encrypted": method_attr["encrypted"],
                    "request_type": request_type.short() if request_type else None,
                    "request_full_type": request_type.full() if request_type else None,
                    "request_proto_file": request_proto.file if request_proto else None,
                    "request_proto_package": request_proto.package if request_proto else None,
                    "request_proto_full_name": request_proto.full_name if request_proto else None,
                    "response_type": response_type.short() if response_type else None,
                    "response_full_type": response_type.full() if response_type else None,
                    "response_proto_file": response_proto.file if response_proto else None,
                    "response_proto_package": response_proto.package if response_proto else None,
                    "response_proto_full_name": response_proto.full_name if response_proto else None,
                    "return_type": signature["return_type"].short(),
                    "return_full_type": signature["return_type"].full(),
                    "parameters": [
                        {
                            "name": heap_text(parameter_rows[index].Name)
                            if index < len(parameter_rows)
                            else None,
                            "type": parameter.short(),
                            "full_type": parameter.full(),
                        }
                        for index, parameter in enumerate(parameters)
                    ],
                }
            )

    return records


def dump_event_listeners(
    dll_path: Path,
    proto_dir: Path | None = None,
    listener_attribute: str = EVENT_LISTENER_ATTRIBUTE,
    event_method_attribute: str = EVENT_METHOD_ATTRIBUTE,
) -> list[dict[str, Any]]:
    dn = dnfile.dnPE(str(dll_path))
    proto_messages = load_proto_messages(proto_dir)

    method_owner_by_id = type_rows_by_method_id(dn)
    type_rids = {id(row): rid for rid, row in enumerate(dn.net.mdtables.TypeDef, 1)}
    method_rids = {id(row): rid for rid, row in enumerate(dn.net.mdtables.MethodDef, 1)}

    listeners: dict[int, str] = {}
    event_attributes: dict[int, dict[str, Any]] = {}

    for attribute in dn.net.mdtables.CustomAttribute:
        name = custom_attribute_name(attribute, method_owner_by_id)
        parent = attribute.Parent.row

        if name == listener_attribute and type(parent).__name__ == "TypeDefRow":
            listeners[id(parent)] = parse_service_attribute(heap_bytes(attribute.Value))
        elif name == event_method_attribute and type(parent).__name__ == "MethodDefRow":
            event_attributes[id(parent)] = parse_event_method_attribute(heap_bytes(attribute.Value))

    records: list[dict[str, Any]] = []

    for type_row in dn.net.mdtables.TypeDef:
        listener_name = listeners.get(id(type_row))
        if not listener_name:
            continue

        for method_index in type_row.MethodList:
            method_row = method_index.row
            event_attr = event_attributes.get(id(method_row))
            if not event_attr:
                continue

            signature = SignatureReader(dn, heap_bytes(method_row.Signature)).parse_method()
            parameters = signature["parameters"]
            payload_type = first_request_parameter(parameters)
            payload_proto = proto_messages.get(payload_type.short()) if payload_type else None
            parameter_rows = param_rows(method_row)

            records.append(
                {
                    "listener": listener_name,
                    "class_name": heap_text(type_row.TypeName),
                    "class_namespace": heap_text(type_row.TypeNamespace),
                    "class_token": metadata_token(0x02, type_rids[id(type_row)]),
                    "event_method": event_attr["event_method"],
                    "method_name": heap_text(method_row.Name),
                    "method_token": metadata_token(0x06, method_rids[id(method_row)]),
                    "event_code": event_attr["event_code"],
                    "xmm": event_attr["xmm"],
                    "payload_type": payload_type.short() if payload_type else None,
                    "payload_full_type": payload_type.full() if payload_type else None,
                    "payload_proto_file": payload_proto.file if payload_proto else None,
                    "payload_proto_package": payload_proto.package if payload_proto else None,
                    "payload_proto_full_name": payload_proto.full_name if payload_proto else None,
                    "return_type": signature["return_type"].short(),
                    "return_full_type": signature["return_type"].full(),
                    "parameters": [
                        {
                            "name": heap_text(parameter_rows[index].Name)
                            if index < len(parameter_rows)
                            else None,
                            "type": parameter.short(),
                            "full_type": parameter.full(),
                        }
                        for index, parameter in enumerate(parameters)
                    ],
                }
            )

    return records


def write_json(records: list[dict[str, Any]], output: Path | None) -> None:
    if output:
        with output.open("w", encoding="utf-8") as stream:
            json.dump(records, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
    else:
        json.dump(records, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")


def write_csv(records: list[dict[str, Any]], output: Path | None) -> None:
    fieldnames = [
        "service",
        "rpc_method",
        "rpc_code",
        "xmm",
        "encrypted",
        "request_type",
        "request_proto_file",
        "response_type",
        "response_proto_file",
        "class_name",
        "method_name",
        "class_token",
        "method_token",
        "return_type",
    ]
    stream = output.open("w", encoding="utf-8", newline="") if output else sys.stdout
    try:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow({field: record.get(field) for field in fieldnames})
    finally:
        if output:
            stream.close()


def write_event_csv(records: list[dict[str, Any]], output: Path | None) -> None:
    fieldnames = [
        "listener",
        "event_method",
        "event_code",
        "xmm",
        "payload_type",
        "payload_proto_file",
        "class_name",
        "method_name",
        "class_token",
        "method_token",
        "return_type",
    ]
    stream = output.open("w", encoding="utf-8", newline="") if output else sys.stdout
    try:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow({field: record.get(field) for field in fieldnames})
    finally:
        if output:
            stream.close()


def default_proto_dir() -> Path | None:
    root = Path(__file__).resolve().parents[1]
    candidates = (
        root / "generator" / "dumped_proto_so2",
        root / "generator" / "dunmped_proto_so2",
        root / "generator" / "protos",
    )
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return None


def build_parser() -> argparse.ArgumentParser:
    default_dll = Path(__file__).resolve().parent / "assets" / "Bolt.Api.dll"
    default_protos = default_proto_dir()
    parser = argparse.ArgumentParser(
        description="Extract Bolt remote service API methods from a .NET DLL.",
    )
    parser.add_argument("dll", nargs="?", type=Path, default=default_dll)
    parser.add_argument("-o", "--output", type=Path)
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    parser.add_argument("--kind", choices=("methods", "events"), default="methods")
    parser.add_argument(
        "--protos",
        type=Path,
        default=default_protos,
        help="Directory with dumped .proto files for request/response lookup.",
    )
    parser.add_argument("--service-attribute", default=SERVICE_ATTRIBUTE)
    parser.add_argument("--method-attribute", default=METHOD_ATTRIBUTE)
    parser.add_argument("--event-listener-attribute", default=EVENT_LISTENER_ATTRIBUTE)
    parser.add_argument("--event-method-attribute", default=EVENT_METHOD_ATTRIBUTE)
    parser.add_argument("--quiet", action="store_true")
    return parser


def main() -> int:
    if dnfile is None:
        print(
            "Missing dependency: dnfile. Install it with "
            "`python3 -m pip install -r Dumper/requirements.txt`.",
            file=sys.stderr,
        )
        return 2

    parser = build_parser()
    args = parser.parse_args()

    if not args.dll.exists():
        print(f"DLL not found: {args.dll}", file=sys.stderr)
        return 2

    if args.kind == "methods":
        records = dump_api_methods(
            args.dll,
            proto_dir=args.protos,
            service_attribute=args.service_attribute,
            method_attribute=args.method_attribute,
        )
    else:
        records = dump_event_listeners(
            args.dll,
            proto_dir=args.protos,
            listener_attribute=args.event_listener_attribute,
            event_method_attribute=args.event_method_attribute,
        )

    if args.format == "json":
        write_json(records, args.output)
    elif args.kind == "methods":
        write_csv(records, args.output)
    else:
        write_event_csv(records, args.output)

    if not args.quiet:
        owner_field = "service" if args.kind == "methods" else "listener"
        owner_name = "services" if args.kind == "methods" else "listeners"
        service_count = len({record[owner_field] for record in records})
        target = args.output if args.output else "stdout"
        print(
            f"Extracted {len(records)} {args.kind} from {service_count} {owner_name} to {target}.",
            file=sys.stderr,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
