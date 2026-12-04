"""Compile recovered schemas and check descriptor equivalence."""
from pathlib import Path
import json
import subprocess
from google.protobuf import descriptor_pb2 as pb


def normalize(file):
    copy = pb.FileDescriptorProto()
    copy.CopyFrom(file)
    copy.ClearField('source_code_info')

    def message(m):
        for f in list(m.field) + list(m.extension):
            f.ClearField('json_name')  # protoc synthesizes these when absent.
        for child in m.nested_type:
            message(child)
        for attr, key in [('field', lambda f: f.number), ('nested_type', lambda m: m.name),
                          ('enum_type', lambda e: e.name)]:
            items = sorted(getattr(m, attr), key=key)
            del getattr(m, attr)[:]
            getattr(m, attr).extend(items)
    for m in copy.message_type:
        message(m)
    for f in copy.extension:
        f.ClearField('json_name')
    return copy


files = sorted(str(p.relative_to('dump/protos')) for p in Path('dump/protos').rglob('*.proto'))
subprocess.run(['protoc', '-I', 'dump/protos', '--descriptor_set_out=dump/roundtrip.pb', *files], check=True)
original = pb.FileDescriptorSet.FromString(Path('dump/descriptors.pb').read_bytes())
compiled = pb.FileDescriptorSet.FromString(Path('dump/roundtrip.pb').read_bytes())
index = {f.name: f for f in compiled.file}
assert {f.name for f in original.file} == set(index)
for f in original.file:
    assert normalize(f) == normalize(index[f.name]), f'Descriptor mismatch: {f.name}'
report = {'files': len(original.file), 'compilation': 'passed', 'descriptor_equivalence': 'passed',
          'normalization': ['implicit json_name', 'field/nested-type/enum declaration order']}
Path('dump/protobuf_validation.json').write_text(json.dumps(report, indent=2) + '\n')
print(f'Validated all {len(original.file)} schemas by descriptor round trip')
