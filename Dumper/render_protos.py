"""Render recovered FileDescriptorSet as proto source; retain originals separately."""
from pathlib import Path
import json
from google.protobuf import descriptor_pb2 as pb, text_format


def literal(field, value):
    if field.type == field.TYPE_MESSAGE:
        return '{ ' + text_format.MessageToString(value, as_one_line=True) + ' }'
    if field.type == field.TYPE_ENUM:
        return field.enum_type.values_by_number[value].name
    if field.type == field.TYPE_BOOL:
        return str(value).lower()
    if field.type in (field.TYPE_STRING, field.TYPE_BYTES):
        return json.dumps(value)
    return str(value)


def options(opts):
    return [(f.name, literal(f, x)) for f, v in opts.ListFields()
            for x in (v if f.is_repeated else [v])]


def option_lines(opts):
    return [f'option {k} = {v};' for k, v in options(opts)]


def field_type(f):
    return f.type_name or pb.FieldDescriptorProto.Type.Name(f.type).removeprefix('TYPE_').lower()


def indent(lines):
    return ['  ' + line if line else '' for line in lines]


def render_enum(e):
    lines = option_lines(e.options)
    for v in e.value:
        opts = options(v.options)
        tail = ' [' + ', '.join(f'{k} = {x}' for k, x in opts) + ']' if opts else ''
        lines.append(f'{v.name} = {v.number}{tail};')
    for r in e.reserved_range:
        lines.append(f'reserved {r.start}' + (f' to {r.end}' if r.end != r.start else '') + ';')
    if e.reserved_name:
        lines.append('reserved ' + ', '.join(map(json.dumps, e.reserved_name)) + ';')
    return [f'enum {e.name} {{', *indent(lines), '}']


def render_field(f, syntax, maps, in_oneof=False):
    opts = options(f.options)
    if f.HasField('default_value'):
        val = json.dumps(f.default_value) if f.type == f.TYPE_STRING else f.default_value
        if f.type == f.TYPE_BYTES: val = '"' + f.default_value + '"'
        opts.append(('default', val))
    if f.HasField('json_name'):
        opts.append(('json_name', json.dumps(f.json_name)))
    typ = field_type(f)
    if f.type_name in maps:
        entry = maps[f.type_name]
        typ = f'map<{field_type(entry.field[0])}, {field_type(entry.field[1])}>'
        label = ''
    elif in_oneof:
        label = ''
    elif f.label == f.LABEL_REPEATED:
        label = 'repeated '
    elif f.proto3_optional:
        label = 'optional '
    elif syntax == 'proto2':
        label = 'required ' if f.label == f.LABEL_REQUIRED else 'optional '
    else:
        label = ''
    tail = ' [' + ', '.join(f'{k} = {v}' for k, v in opts) + ']' if opts else ''
    return f'{label}{typ} {f.name} = {f.number}{tail};'


def render_message(m, syntax, maps):
    lines = option_lines(m.options)
    for n in m.nested_type:
        if not n.options.map_entry:
            lines.extend(render_message(n, syntax, maps))
    for e in m.enum_type:
        lines.extend(render_enum(e))
    emitted = set()
    for f in m.field:
        if f.HasField('oneof_index') and not f.proto3_optional:
            i = f.oneof_index
            if i in emitted: continue
            emitted.add(i)
            o = m.oneof_decl[i]
            body = option_lines(o.options) + [render_field(x, syntax, maps, True) for x in m.field
                    if x.HasField('oneof_index') and x.oneof_index == i]
            lines.extend([f'oneof {o.name} {{', *indent(body), '}'])
        else:
            lines.append(render_field(f, syntax, maps))
    for r in m.reserved_range:
        end = 'max' if r.end == 536870912 else str(r.end - 1)
        lines.append(f'reserved {r.start}' + (f' to {end}' if r.end != r.start + 1 else '') + ';')
    if m.reserved_name:
        lines.append('reserved ' + ', '.join(map(json.dumps, m.reserved_name)) + ';')
    for r in m.extension_range:
        end = 'max' if r.end == 536870912 else str(r.end - 1)
        opts = options(r.options)
        tail = ' [' + ', '.join(f'{k} = {v}' for k, v in opts) + ']' if opts else ''
        lines.append(f'extensions {r.start} to {end}{tail};')
    prefix = ''
    if m.HasField('visibility'):
        prefix = {1: 'local ', 2: 'export '}.get(m.visibility, '')
    return [f'{prefix}message {m.name} {{', *indent(lines), '}']


def render(file):
    syntax = file.syntax or 'proto2'
    maps = {}
    def collect(m, parent):
        full = parent + '.' + m.name
        if m.options.map_entry: maps[full] = m
        for n in m.nested_type: collect(n, full)
    for m in file.message_type: collect(m, '.' + file.package)
    lines = [f'edition = "{pb.Edition.Name(file.edition).removeprefix("EDITION_")}";' if syntax == 'editions'
             else f'syntax = "{syntax}";', '', f'package {file.package};', '']
    for i, dep in enumerate(file.dependency):
        qualifier = 'public ' if i in file.public_dependency else 'weak ' if i in file.weak_dependency else ''
        lines.append(f'import {qualifier}"{dep}";')
    lines.extend(option_lines(file.options))
    for e in file.enum_type: lines.extend(['', *render_enum(e)])
    for m in file.message_type: lines.extend(['', *render_message(m, syntax, maps)])
    for e in file.extension:
        lines.extend(['', f'extend {e.extendee} {{', '  ' + render_field(e, syntax, maps), '}'])
    if file.service: raise ValueError('Service rendering not implemented')
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    descriptors = pb.FileDescriptorSet.FromString(Path('dump/descriptors.pb').read_bytes())
    for file in descriptors.file:
        path = Path('dump/protos') / file.name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(file))
    print(f'Rendered {len(descriptors.file)} proto files')
