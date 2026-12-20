"""Dump current IL2CPP RPC metadata using C# attributes and DLL signatures.

The modern Rpc/Event attribute's second argument is OldMethodId, not xmm.
Encryption and wire method names are not recoverable from these attributes.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re

import dnfile
from api_methods_dumper import (
    SignatureReader, heap_bytes, heap_text, metadata_token, param_rows,
    first_request_parameter, task_response_type,
)


def index_dump_types(source: Path) -> dict[str, set[str]]:
    types: dict[str, set[str]] = {}
    namespace = None
    with source.open() as stream:
        for line in stream:
            if line.startswith('// Namespace: '):
                namespace = line.strip().removeprefix('// Namespace: ')
                continue
            match = re.match(r'^public (?:sealed )?(?:class|struct|interface) (\w+)\b', line)
            if match and namespace:
                types.setdefault(match[1], set()).add(f'{namespace}.{match[1]}')
    return types


def resolve_task_response(line: str, method_name: str, payload, dump_types: dict[str, set[str]]):
    match = re.search(rf'public (?:abstract )?Task<([^>]+)> {re.escape(method_name)}\(', line)
    if not match:
        return None, None
    short = match[1].strip()
    candidates = dump_types.get(short, set())
    if len(candidates) > 1 and payload and payload.namespace:
        preferred = f'{payload.namespace}.{short}'
        if preferred in candidates:
            return short, preferred
    if len(candidates) != 1:
        raise ValueError(f'Ambiguous or missing response type for {method_name}: {short} -> {sorted(candidates)}')
    return short, next(iter(candidates))


def extract(dll: Path, source: Path):
    dn = dnfile.dnPE(str(dll))
    dump_types = index_dump_types(source)
    classes = {}
    method_ids = {id(row): n for n, row in enumerate(dn.net.mdtables.MethodDef, 1)}
    for n, row in enumerate(dn.net.mdtables.TypeDef, 1):
        classes[(heap_text(row.TypeNamespace), heap_text(row.TypeName))] = (n, row)
    methods, events = [], []
    namespace = owner = None
    pending = None
    with source.open() as stream:
        for line_number, line in enumerate(stream, 1):
            if line.startswith('// Namespace: '):
                namespace = line.strip().removeprefix('// Namespace: ')
                owner = pending = None
            match = re.search(r'^public (?:class|interface) (\w+)', line)
            if match:
                owner = match[1]
            if namespace != 'Axlebolt.Bolt.Api' or owner is None:
                continue
            match = re.search(r'\[(Rpc|Event)\((-?\d+),\s*(-?\d+)\)\]', line)
            if match:
                pending = (match[1], int(match[2]), int(match[3]), line_number)
                continue
            if not pending:
                continue
            match = re.search(r'public (?:abstract )?\S+ (\w+)\(', line)
            if not match:
                continue
            kind, code, old_code, attribute_line = pending
            pending = None
            type_id, type_row = classes[(namespace, owner)]
            matches = [m.row for m in type_row.MethodList if heap_text(m.row.Name) == match[1]]
            if len(matches) != 1:
                raise ValueError(f'Ambiguous or missing DLL method: {owner}.{match[1]}')
            method = matches[0]
            signature = SignatureReader(dn, heap_bytes(method.Signature)).parse_method()
            params = signature['parameters']
            rows = param_rows(method)
            record = {
                'class_name': owner, 'class_namespace': namespace,
                'class_token': metadata_token(2, type_id),
                'method_name': match[1],
                'method_token': metadata_token(6, method_ids[id(method)]),
                'old_method_id': old_code,
                'source_line': attribute_line,
                'return_type': signature['return_type'].short(),
                'return_full_type': signature['return_type'].full(),
                'parameters': [dict(name=heap_text(rows[i].Name) if i < len(rows) else None,
                                    type=p.short(), full_type=p.full()) for i, p in enumerate(params)],
            }
            payload = first_request_parameter(params)
            if kind == 'Rpc':
                response = task_response_type(signature['return_type'])
                response_short = response.short() if response else None
                response_full = response.full() if response else None
                if response is None and signature['return_type'].full() == 'object':
                    response_short, response_full = resolve_task_response(line, match[1], payload, dump_types)
                    if response_short and response_full:
                        record['return_type'] = f'Task<{response_short}>'
                        record['return_full_type'] = f'System.Threading.Tasks.Task<{response_full}>'
                record.update(service=owner, rpc_code=code, encrypted=None,
                              request_type=payload.short() if payload else None,
                              request_full_type=payload.full() if payload else None,
                              response_type=response_short,
                              response_full_type=response_full)
                methods.append(record)
            else:
                record.update(listener=owner, event_code=code,
                              payload_type=payload.short() if payload else None,
                              payload_full_type=payload.full() if payload else None)
                events.append(record)
    if not methods or not events:
        raise ValueError('No RPC methods or events found; refusing to write an empty dump')
    return methods, events


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--assets', type=Path, default=Path(__file__).parent / 'assets')
    parser.add_argument('--output', type=Path, default=Path(__file__).parent / 'dump')
    args = parser.parse_args()
    dll, cs = args.assets / 'Bolt.Api.dll', args.assets / 'dump.cs'
    if not dll.exists():
        dll = args.assets / 'DummyDll' / 'Bolt.Api.dll'
    methods, events = extract(dll, cs)
    manifest = {
        'sources': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (dll, cs)},
        'methods': len(methods), 'events': len(events),
        'services': len({r['service'] for r in methods}),
        'listeners': len({r['listener'] for r in events}),
        'limitations': ['Encryption is unknown (null).',
                       'Method names are CLR names; wire names are not inferred.',
                       'OldMethodId is preserved separately; it is not the legacy xmm field.',
                       'Protobuf schemas and runtime code are not regenerated.'],
    }
    args.output.mkdir(parents=True, exist_ok=True)
    for name, value in [('api_methods', methods), ('event_listeners', events), ('manifest', manifest)]:
        (args.output / f'{name}.json').write_text(json.dumps(value, indent=2) + '\n')
    print(json.dumps(manifest, indent=2))


if __name__ == '__main__':
    main()
