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
