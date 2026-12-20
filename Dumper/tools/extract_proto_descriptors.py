import json, struct, re, base64
from pathlib import Path
from google.protobuf.descriptor_pb2 import FileDescriptorProto,FileDescriptorSet
root=Path('dump/protobuf-work')
binary=Path('assets/libunity.so').read_bytes()
ph=struct.unpack_from('<Q',binary,32)[0];size,n=struct.unpack_from('<HH',binary,54)
segments=[struct.unpack_from('<IIQQQQQQ',binary,ph+i*size) for i in range(n)]
sh=struct.unpack_from('<Q',binary,40)[0];size,n=struct.unpack_from('<HH',binary,58)
relocs={}
for i in range(n):
 s=struct.unpack_from('<IIQQQQIIQQ',binary,sh+i*size)
 if s[1]==4:
  for off in range(s[4],s[4]+s[5],s[9]):
   a,info,v=struct.unpack_from('<QQq',binary,off)
   if info & 0xffffffff==1027:relocs[a]=v
literals={}
for idx,s in enumerate(json.load(open('assets/stringliteral.json'))):
 entry={**s,'index':s.get('index',idx)}
 for a in s['addresses'] if 'addresses' in s else [s['address']]:
  literals[int(a,16)]=entry
def read(a):
 if a in literals:return ('string',a)
 if a in relocs:return relocs[a]
 for p in segments:
  if p[0]==1 and p[3]<=a<=p[3]+p[5]-8:return struct.unpack_from('<Q',binary,a-p[3]+p[2])[0]
 return None
script=json.load(open('assets/script.json'))
base64_call=next(m['Address'] for m in script['ScriptMethod'] if m['Name']=='System.Convert$$FromBase64String')
descriptor_call=next(m['Address'] for m in script['ScriptMethod'] if m['Name']=='Google.Protobuf.Reflection.FileDescriptor$$FromGeneratedCode')
concat={m['Address'] for m in json.load(open('assets/script.json'))['ScriptMethod'] if m['Name']=='System.String$$Concat'}
fds=FileDescriptorSet(); manifest=[]; failures=[]
for row in (root/'ranges.tsv').read_text().splitlines():
 addr,name=row.split('\t');regs={};pieces=[];calls=[]
 def get(s):
  if s.startswith('#'):return int(s[1:],0)
  if s in ('xzr','wzr'):return 0
  return regs.get(s.replace('w','x',1))
 for line in (root/f'{addr}.asm').read_text().splitlines():
  a,m,op=line.split('\t',2);args=op.split(', ')
  dst=args[0].replace('w','x',1)
  if m in ('adrp','mov'):
   regs[dst]=get(args[1])
  elif m in ('add','sub'):
   v,w=get(args[1]),get(args[2]);regs[dst]=v+(w if m=='add' else -w) if isinstance(v,int) and isinstance(w,int) else None
  elif m in ('ldr','ldur','ldrb'):
   match=re.fullmatch(r'\w+, \[(\w+)(?:, #(-?(?:0x[0-9a-f]+|\d+)))?\]',op)
   if match:
    base=get(match[1]);off=int(match[2] or '0',0)
    regs[dst]=read(base+off) if isinstance(base,int) and m=='ldr' and args[0].startswith('x') else None
   else:regs[dst]=None
  elif m=='str':
   value=get(args[0])
   if isinstance(value,tuple) and value[0]=='string':pieces.append({'instruction':a,'literal_address':hex(value[1]),'index':literals[value[1]]['index'],'value':literals[value[1]]['value']})
  elif m=='bl':
   target=int(args[0][1:],0);calls.append(target)
   if target in concat and not pieces:
    for r in range(4):
     value=get('x'+str(r))
     if isinstance(value,tuple) and value[0]=='string':
      lit=literals[value[1]];pieces.append(dict(instruction=a,literal_address=hex(value[1]),index=lit['index'],value=lit['value']))
   if target==base64_call:break
   for r in range(19):regs['x'+str(r)]=None
 if base64_call not in calls:print('SKIP',name);continue
 try:
  raw=base64.b64decode(''.join(p['value'] for p in pieces),validate=True)
  d=FileDescriptorProto.FromString(raw)
  assert d.name.endswith('.proto') and len(d.message_type)+len(d.enum_type)>0
  assert any(f'\tbl\t#{descriptor_call:#x}' in line for line in (root/f'{addr}.asm').read_text().splitlines())
  out=Path('dump/descriptors')/ (d.name+'.bin');out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(raw)
  fds.file.add().CopyFrom(d)
  manifest.append(dict(name=d.name,constructor=name,address='0x'+addr,bytes=len(raw),fragments=[{k:v for k,v in p.items() if k!='value'} for p in pieces]))
  print('OK',d.name,len(raw),len(pieces))
 except Exception as e:
  failures.append(name);print('FAIL',name,len(pieces),str(e))
if failures:raise RuntimeError(f'Incomplete extraction: {failures}')
Path('dump/descriptors.pb').write_bytes(fds.SerializeToString())
Path('dump/protobuf_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('TOTAL',len(fds.file))
