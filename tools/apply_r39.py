import base64,zlib,json,hashlib,pathlib,re,uuid
p=pathlib.Path('project/OpenRAM_D4_R09.kicad_pcb')
s=p.read_text()
j=json.loads(zlib.decompress(base64.b64decode(pathlib.Path('engineering/R38_data_patch.b64').read_text())))
assert hashlib.sha256(s.encode()).hexdigest()==j['baseline_sha256']
segs=[]
for m in re.finditer(r'^\t\(segment(?=\s)',s,re.M):
 e=s.index('\n',m.start());first=s[m.start():e]
 if first.count('(')==first.count(')'):segs.append(first)
 else:
  end=re.search(r'^\t\)\s*$',s[e:],re.M)
  segs.append(s[m.start():e+end.end()].rstrip())
for i in j['remove_idx']:s=s.replace(segs[i],'',1)
layers=['F.Cu','In1.Cu','In2.Cu','In3.Cu','In4.Cu','In5.Cu','In6.Cu','B.Cu']
added=[]
for n,l,pts in j['groups']:
 a=pts[0]
 for d in pts[1:]:
  b=[a[0]+d[0],a[1]+d[1]]
  x,y=[v/1e6 for v in a];u,v=[v/1e6 for v in b]
  ident=uuid.uuid5(uuid.NAMESPACE_URL,f'R38:{n}:{l}:{a}:{b}')
  added.append(f'\t(segment (start {x:.6f} {y:.6f}) (end {u:.6f} {v:.6f}) (width 0.12) (layer "{layers[l]}") (net "{n}") (uuid "{ident}"))')
  a=b
assert len(added)==2273
p.write_text(s.rstrip()[:-1]+'\n'+'\n'.join(added)+'\n)\n')

# Remove only the redundant vias reported by native R38 DRC.
s=p.read_text()
ids=set(["c8f3943a-b4f3-4ab0-ad9d-cc6388dda15b","d01b52f2-b2bc-479e-af73-4566053edf8f","809dca0b-7dcd-408e-b269-95225b83aabd","710ffda3-7007-4ca5-9b8b-499f563e2178","570d47d6-1d93-4a84-b109-4922db9c647d","91300000-0013-4000-8000-000000000637","8764b1d6-8ba0-4c2b-84bc-dd239e2dd473","aebe2bc1-7399-4b8e-92d7-c8d4ce2a8e62","e06a5624-691f-453e-a68d-6778b3692685","8af4fae2-5ebf-47b2-b4f2-407c138e2630","91300000-0013-4000-8000-000000000917","2b01fd75-b2e9-489a-85c0-fd15c4485bff","0b104c1a-1b6a-4eb5-8d11-5cda2fce7059","c413fc35-a153-494d-ab1a-3e4d6242b66c","1461dae9-beac-49e8-95b5-7c894498b3b5","a8db819e-5a12-443d-a5dc-e2a2c7431414","c5dea37a-8655-46db-90bc-05e63c3c8a09","f9a36774-44bf-4667-b752-4336443dc031","1d46c2d4-e744-4fdf-8bac-cbbeec129813","5ef3baed-6a88-4700-88b5-cc57e66d3c73","40f26281-2a43-430d-b512-056a79a83718","c6169fac-885b-4042-a358-925e58c145d6","daea27a1-0ea4-47ac-a523-a2e713cb843e","0c80818d-460a-4b3d-bd3b-4f2008996304","d3e71a80-a55d-456c-b504-951cd0037c2b","b6cd5e95-57c2-4a6b-b273-4db8c70e8892","2009288e-9aaf-4228-9c1c-73185c941f8b","d21e9673-af44-41bc-9b1b-1407fed253b5","148b6d3e-51b7-4131-a99b-50950b89bca6","09b2a5bb-6a24-4510-b20d-5ffc54800611","91300000-0013-4000-8000-000000000041","91300000-0013-4000-8000-000000000491","afcf2de9-f894-4e6a-b501-4932b6d936f2","91300000-0013-4000-8000-000000000747","a16ac591-dc2f-445f-a821-6b6bcac372a1"])
removed=[]
for m in re.finditer(r'^\t\(via(?=\s)',s,re.M):
 e=s.index('\n',m.start()); first=s[m.start():e]
 if first.count('(')==first.count(')'): block=first
 else:
  end=re.search(r'^\t\)\s*$',s[e:],re.M)
  block=s[m.start():e+end.end()].rstrip()
 for ident in ids:
  if ident in block:removed.append((ident,block))
assert len(removed)==35 and set(i for i,b in removed)==ids
for ident,block in removed:s=s.replace(block,'',1)
p.write_text(s)
