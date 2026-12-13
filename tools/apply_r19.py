import pathlib,hashlib,zlib,base64,json,re
root=pathlib.Path(__file__).resolve().parents[1]
p=root/'project/OpenRAM_D4_R09.kicad_pcb'
data=json.loads(zlib.decompress(base64.b64decode((root/'engineering/R19_patch.b64').read_text())))
assert hashlib.sha256(p.read_bytes()).hexdigest()==data['source_unfilled_sha256'],'source hash mismatch'
s=p.read_text()
def blocks(s,tag,indent=1):
    for m in re.finditer(r'^'+'\t'*indent+r'\('+tag+r'(?=\s)',s,re.M):
        e=s.find('\n',m.start());line=s[m.start():e]
        if line.count('(')==line.count(')'):yield line
        else:
            q=re.search(r'^'+'\t'*indent+r'\)\s*$',s[e:],re.M)
            assert q
            yield s[m.start():e+q.end()].rstrip()
ids={}
for t in ['segment','via']:
    for b in blocks(s,t):
        u=re.search(r'\(uuid "([^"]+)"\)',b)[1]
        assert u not in ids
        ids[u]=b
assert all(u in ids and ids[u].lstrip().startswith('(segment') for u in data['remove'])
for u in data['remove']:s=s.replace(ids[u],'',1)
for b in blocks(s,'filled_polygon',2):s=s.replace(b,'',1)
assert all(b.lstrip().startswith('(segment') for b in data['add'])
s=s.rstrip()[:-1]+'\n'+'\n'.join(data['add'])+'\n)\n'
assert s.count('(')==s.count(')')
p.write_text(s)
print('R19 geometry materialized:',len(data['remove']),len(data['add']),hashlib.sha256(p.read_bytes()).hexdigest())
