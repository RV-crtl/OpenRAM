"""Hash-locked R10 -> R11 PCB patch. Refuses other revisions."""
import hashlib,json,pathlib,re,sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
def digest(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def apply(s,stages):
    if digest(s)==stages[-1]['to_sha256']:return s
    for step in stages:
        if digest(s)!=step['from_sha256']:raise ValueError('unexpected board source hash; no patch applied')
        for u in step['remove']:
            matches=[]
            for m in re.finditer(r'^\t\((?:segment|via)(?=\s)',s,re.M):
                e=s.find('\n',m.start()); first=s[m.start():e]
                if first.count('(')==first.count(')'):b=first
                else:
                    z=re.search(r'^\t\)\s*$',s[e:],re.M)
                    if not z:raise ValueError('unterminated board object')
                    b=s[m.start():e+z.end()].rstrip()
                if '(uuid "'+u+'")' in b:matches.append(b)
            if len(matches)!=1:raise ValueError('ambiguous or absent UUID '+u)
            s=s.replace(matches[0],'',1)
        s=s.rstrip()[:-1]+'\n'+'\n'.join(step['add'])+'\n)\n'
        if digest(s)!=step['to_sha256']:raise ValueError('patch output hash mismatch')
    return s
if __name__=='__main__':
    p=pathlib.Path(sys.argv[1]);s=p.read_bytes().decode('utf-8');new=apply(s,json.loads((ROOT/'engineering/R11_patch.json').read_text()));p.write_bytes(new.encode('utf-8'));print('R11 verified:',digest(new))
