import argparse,re,pathlib,collections,math,json,hashlib
from shapely.geometry import Point,LineString,box
from shapely.ops import polygonize
from shapely.strtree import STRtree
L=['F.Cu','In1.Cu','In2.Cu','In3.Cu','In4.Cu','In5.Cu','In6.Cu','B.Cu']
def entries(s,t,indent=1):
 for m in re.finditer(r'^'+'\t'*indent+r'\('+t+r'(?=\s)',s,re.M):
  end=s.find('\n',m.start()); first=s[m.start():end]
  if first.count('(')==first.count(')'):yield first
  else:
   z=re.search(r'^'+'\t'*indent+r'\)\s*$',s[end:],re.M);yield s[m.start():end+z.end()].rstrip()
def field(b,k):
 m=re.search(r'\('+k+r'\s+([^()]+)\)',b);return m[1].strip().strip('"') if m else ''
def xy(b,k):return tuple(map(float,field(b,k).split()))
def line(a,b):return LineString([a,b]) if a!=b else Point(a)
class O:
 def __init__(self,b,n,ls,g,kind,pts,r=0,ref=''):self.b=b;self.n=n;self.ls=set(ls);self.g=g;self.kind=kind;self.pts=pts;self.r=r;self.u=field(b,'uuid');self.ref=ref

def read(path):
 p=path.read_text();objs=[]
 for b in entries(p,'footprint'):
  x,y,*ang=xy(b,'at');assert not ang or ang[0]==0
  ref=re.search(r'\(property "Reference" "([^"]*)"',b)[1]
  for a in entries(b,'pad',2):
   xx,yy=xy(a,'at')[:2];xx+=x;yy+=y;w,h=xy(a,'size');ls=[l for l in L if l in field(a,'layers').split('" "')];shape=a.splitlines()[0].split()[-1];assert shape in ['circle','rect','roundrect','oval'],shape
   g=Point(xx,yy).buffer(w/2,quad_segs=64) if shape=='circle' else box(xx-w/2,yy-h/2,xx+w/2,yy+h/2)
   objs.append(O(a,field(a,'net'),ls,g,'pad',[(xx,yy)],ref=ref+':'+a.splitlines()[0].split()[1]))
 for b in entries(p,'segment'):
  a,c=xy(b,'start'),xy(b,'end');r=float(field(b,'width'))/2;objs.append(O(b,field(b,'net'),[field(b,'layer')],line(a,c).buffer(r,quad_segs=64),'track',[a,c],r))
 for b in entries(p,'via'):
  a=xy(b,'at');r=float(field(b,'size'))/2;objs.append(O(b,field(b,'net'),L,Point(a).buffer(r,quad_segs=64),'via',[a],r))
 outline=list(polygonize([LineString([xy(b,'start'),xy(b,'end')]) for b in entries(p,'gr_line') if field(b,'layer')=='Edge.Cuts']))[0]
 assert len({o.u for o in objs})==len(objs)
 assert p.count('(')==p.count(')')
 return p,objs,outline

def groups(objs):
 tree=STRtree([o.g for o in objs]);parent=list(range(len(objs)))
 def root(i):
  while i!=parent[i]:parent[i]=parent[parent[i]];i=parent[i]
  return i
 for i,o in enumerate(objs):
  for j in tree.query(o.g.buffer(1e-8)):
   if j>i and o.n==objs[j].n and o.ls&objs[j].ls and o.g.distance(objs[j].g)<1e-8:parent[root(j)]=root(i)
 return {o.u:root(i) for i,o in enumerate(objs)}

def run(a,b):
 pa,aa,oa=read(a);pb,bb,ob=read(b); A={o.u:o for o in aa};B={o.u:o for o in bb};common=A.keys()&B.keys();new=B.keys()-A.keys();removed=A.keys()-B.keys();ga=groups(aa);gb=groups(bb)
 # Every original component must remain connected across all surviving copper objects (not just pad endpoints).
 mapped=collections.defaultdict(set)
 for u in common:mapped[ga[u]].add(gb[u]);assert A[u].n==B[u].n and A[u].ls==B[u].ls and A[u].g.equals(B[u].g),u
 split=[k for k,v in mapped.items() if len(v)>1]
 lost_entire=[k for k in set(ga.values()) if k not in mapped]
 assert not split,split
 assert not lost_entire,lost_entire
 assert all(A[u].kind=='track' for u in removed)
 assert oa.equals(ob)
 t=STRtree([o.g for o in bb]);violations=[];mind=999;drill_min=999;min_edge=999
 for u in new:
  o=B[u];min_edge=min(min_edge,o.g.distance(ob.boundary));assert ob.buffer(-.2005).covers(o.g),u
  for j in t.query(o.g.buffer(.121)):
   q=bb[j]
   if q.u==u or q.n==o.n or not (q.ls&o.ls):continue
   d=o.g.distance(q.g);mind=min(mind,d)
   if d<.1205:violations.append([u,q.u,d])
  if o.kind=='via':
   for j in t.query(o.g.buffer(.6)):
    q=bb[j]
    if q.u==u:continue
    if q.kind=='via':drill_min=min(drill_min,math.dist(o.pts[0],q.pts[0])-.2);assert math.dist(o.pts[0],q.pts[0])>=.424,(o.u,q.u)
    if q.kind=='pad':assert q.g.distance(Point(o.pts[0]))>=.125,(o.u,q.u)
 assert not violations,violations
 cnt=lambda z:dict(collections.Counter(o.kind for o in z))
 lens=lambda z:sum(math.dist(*o.pts) for o in z if o.kind=='track')
 pads=lambda z,g:len(set(g[o.u] for o in z if o.kind=='pad' and not o.n.startswith('unconnected-')))
 r={'baseline_sha256':hashlib.sha256(a.read_bytes()).hexdigest(),'candidate_sha256':hashlib.sha256(b.read_bytes()).hexdigest(),'counts_before':cnt(aa),'counts_after':cnt(bb),'new_objects':len(new),'removed_objects':len(removed),'existing_copper_components_split':len(split),'existing_copper_components_lost_entirely':len(lost_entire),'surviving_objects_checked':len(common),'new_copper_clearance_violations':len(violations),'minimum_nearby_new_copper_clearance_mm':mind,'minimum_new_via_hole_edge_spacing_mm':None if drill_min==999 else drill_min,'minimum_new_copper_edge_clearance_mm':min_edge,'total_trace_length_mm_before':lens(aa),'total_trace_length_mm_after':lens(bb),'pad_bearing_components_before_excluding_zones':pads(aa,ga),'pad_bearing_components_after_excluding_zones':pads(bb,gb),'limitations':'Geometry approximation; circular pads polygonized, other pads bounded by rectangles, no zone fill or native KiCad; via contact to plane is not verified.'}
 print(json.dumps(r,indent=2));return r
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('baseline',type=pathlib.Path);p.add_argument('candidate',type=pathlib.Path);p.add_argument('--out',type=pathlib.Path);a=p.parse_args();r=run(a.baseline,a.candidate)
 if a.out:a.out.write_text(json.dumps(r,indent=2))
