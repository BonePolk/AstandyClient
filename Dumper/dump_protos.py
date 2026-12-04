"""Recover protobuf descriptors with the installed unidbg ARM64 disassembler.

Run from Dumper using .venv/bin/python dump_protos.py.
Reads assets/libunity.so, script.json and stringliteral.json. Does not run
the game or initialize the target library; resolves literal loads statically.
"""
from pathlib import Path
import bisect
import hashlib
import json
import struct
import subprocess
import sys


def main():
    root = Path('dump/protobuf-work')
    root.mkdir(parents=True, exist_ok=True)
    data = Path('assets/libunity.so').read_bytes()
    phoff = struct.unpack_from('<Q', data, 32)[0]
    size, count = struct.unpack_from('<HH', data, 54)
    segments = [struct.unpack_from('<IIQQQQQQ', data, phoff + i * size) for i in range(count)]
    script = json.loads(Path('assets/script.json').read_text())
    addresses = sorted(set(script['Addresses']))
    rows = []
    for method in script['ScriptMethod']:
        if 'Reflection$$.cctor' not in method['Name']:
            continue
        address = method['Address']
        end = addresses[bisect.bisect_right(addresses, address)]
        segment = next(p for p in segments if p[0] == 1 and p[3] <= address < p[3] + p[5])
        offset = address - segment[3] + segment[2]
        (root / f'{address:x}.bin').write_bytes(data[offset:offset + end - address])
        rows.append(f'{address:x}\t{method["Name"]}')
    (root / 'ranges.tsv').write_text('\n'.join(rows))
    jars = [str(p) for p in (Path.home() / '.m2/repository').rglob('*.jar')
            if not any(x in p.name for x in ('-sources', '-javadoc', '-tests'))]
    if not any('/unidbg-android/' in p for p in jars):
        raise RuntimeError('Build/install unidbg in the local Maven repository first')
    classpath = ':'.join(jars)
    subprocess.run(['javac', '-cp', classpath, '-d', str(root), 'tools/ProtoDisassemble.java'], check=True)
    subprocess.run(['java', '--enable-native-access=ALL-UNNAMED', '-cp', str(root) + ':' + classpath,
                    'ProtoDisassemble', str(root)], check=True)
    subprocess.run([sys.executable, 'tools/extract_proto_descriptors.py'], check=True)
    subprocess.run([sys.executable, 'render_protos.py'], check=True)
    subprocess.run([sys.executable, 'tools/verify_protos.py'], check=True)
    provenance = {
        'method': 'Static recovery from unidbg ARM64 disassembly, ELF relocations and IL2CPP string literals',
        'target_executed': False,
        'descriptor_constructor': 'Google.Protobuf.Reflection.FileDescriptor.FromGeneratedCode',
        'sources': {name: hashlib.sha256((Path('assets') / name).read_bytes()).hexdigest()
                    for name in ('libunity.so', 'script.json', 'stringliteral.json')},
        'regenerate': '.venv/bin/python dump_protos.py',
        'requirements': 'Local Maven installation of unidbg, JDK, protoc 36+, requirements.txt',
    }
    Path('dump/protobuf_sources.json').write_text(json.dumps(provenance, indent=2) + '\n')


if __name__ == '__main__':
    main()
