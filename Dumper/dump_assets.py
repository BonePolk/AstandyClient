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


def extract(dll: Path, source: Path):
    dn = dnfile.dnPE(str(dll))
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
                record.update(service=owner, rpc_code=code, encrypted=None,
                              request_type=payload.short() if payload else None,
                              request_full_type=payload.full() if payload else None,
                              response_type=response.short() if response else None,
                              response_full_type=response.full() if response else None)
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
