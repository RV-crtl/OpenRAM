import pathlib,collections,math,uuid,json,sys
from regression import read,line,field,entries,O,STRtree
f=pathlib.Path(sys.argv[1]);p,objs,_=read(f);tree=STRtree([o.g for o in objs]);byid={o.u:o for o in objs};rem=set();new=[];counts=collections.Counter();seen={}
# Exact duplicates (identical centerline, net, layer, width) are electrically and geometrically redundant.
for o in objs:
 if o.kind!='track':continue
 key=(o.n,next(iter(o.ls)),o.r,tuple(sorted(o.pts)))
 if key in seen:rem.add(o.u);counts['duplicate_segments']+=1
 else:seen[key]=o.u
# A zero-length track is removable only if one retained object of same net and layer fully covers its disk.
for o in objs:
 if o.kind!='track' or o.pts[0]!=o.pts[1] or o.u in rem:continue
 for i in tree.query(o.g):
  q=objs[i]
  if q.u!=o.u and q.u not in rem and q.n==o.n and q.ls&o.ls and q.g.covers(o.g):rem.add(o.u);counts['covered_zero_length_segments']+=1;break
# Exact collinear degree-two merging with original grid endpoints; no geometry alteration.
G=collections.defaultdict(list)
for o in objs:
 if o.kind=='track' and o.u not in rem and o.pts[0]!=o.pts[1]:G[(o.n,next(iter(o.ls)),o.r)].append(o)
for (n,l,r),oo in G.items():
 adj=collections.defaultdict(set);edges={}
 for o in oo:
  a,b=o.pts;edges[tuple(sorted((a,b)))]=o;adj[a].add(b);adj[b].add(a)
 protected={o.pts[0] for o in objs if o.n==n and l in o.ls and o.kind in ('pad','via')}
 todo=collections.deque(adj)
 while todo:
  b=todo.popleft()
  if b in protected or len(adj[b])!=2:continue
  a,c=sorted(adj[b]);u=[round((a[i]-b[i])*1e6) for i in range(2)];v=[round((c[i]-b[i])*1e6) for i in range(2)]
  if u[0]*v[1]-u[1]*v[0] or u[0]*v[0]+u[1]*v[1]>=0:continue
  k1,k2,k3=[tuple(sorted(x)) for x in ((a,b),(b,c),(a,c))]
  if k3 in edges:continue
  assert abs(math.dist(a,b)+math.dist(b,c)-math.dist(a,c))<1e-8
  for k in (k1,k2):rem.add(edges.pop(k).u)
  uid=str(uuid.uuid5(uuid.NAMESPACE_URL,'OpenRAM-R10-compact'+str((n,l,r,a,c))));s=f'\t(segment (start {a[0]:.6f} {a[1]:.6f}) (end {c[0]:.6f} {c[1]:.6f}) (width {2*r:.6f}) (layer "{l}") (net "{n}") (uuid "{uid}"))';o=O(s,n,[l],line(a,c).buffer(r,quad_segs=64),'track',[a,c],r);edges[k3]=o;new.append(o);adj[a].remove(b);adj[c].remove(b);adj[b].clear();adj[a].add(c);adj[c].add(a);todo.extend([a,c]);counts['collinear_merges']+=1
for u in rem&byid.keys():p=p.replace(byid[u].b,'',1)
new=[o for o in new if o.u not in rem];p=p.rstrip()[:-1]+'\n'+'\n'.join(o.b for o in new)+'\n)\n';f.write_text(p)
counts['final_segments']=len(list(entries(p,'segment')));print(json.dumps(counts,indent=2));(f.parent.parent/'engineering/R10_compaction.json').write_text(json.dumps(counts,indent=2))
