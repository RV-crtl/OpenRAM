"""OpenRAM MO-309 nominal geometry gate; not a fit certification."""
import sys, pathlib, re, math, json

def blocks(s,tag,indent=1):
    for m in re.finditer(r'^'+'\t'*indent+r'\('+tag+r'(?=\s)',s,re.M):
        e=s.find('\n',m.start()); first=s[m.start():e]
        if first.count('(')==first.count(')'):yield first
        else:
            z=re.search(r'^'+'\t'*indent+r'\)\s*$',s[e:],re.M)
            if not z:raise ValueError('unterminated '+tag)
            yield s[m.start():e+z.end()].rstrip()
def field(s,k):
    m=re.search(r'\('+k+r'\s+([^()]+)\)',s)
    if not m:raise ValueError('missing '+k)
    return m[1].strip().strip('"')
def xy(s,k):return tuple(map(float,field(s,k).split()))
def audit(p):
    checks={}; measured={}; errors=[]
    def ck(name,ok,val):
        checks[name]=bool(ok);measured[name]=val
        if not ok:errors.append(name)
    def close(a,b,t=.0001):return abs(a-b)<=t
    try:
        s=pathlib.Path(p).read_text(); lines=[(xy(b,'start'),xy(b,'end')) for b in blocks(s,'gr_line') if field(b,'layer')=='Edge.Cuts']; points=[v for l in lines for v in l]; x0=min(x for x,y in points);x1=max(x for x,y in points);y0=min(y for x,y in points);y1=max(y for x,y in points)
        ck('length',close(x1-x0,133.35,.15),round(x1-x0,6));ck('height',close(y1-y0,31.25,.15),round(y1-y0,6));th=float(field(s,'thickness'));ck('thickness',close(th,1.4,.1),th)
        # For this project's polygonized outline, the key occupies x0+71.5..73.0.
        key=[(x,y) for x,y in points if x0+71.5-.0001<=x<=x0+73.0+.0001 and y>y1-5];kx=[x for x,y in key];ky=[y for x,y in key];kc=(min(kx)+max(kx))/2-x0;kw=max(kx)-min(kx);kd=y1-min(ky)
        ck('key_center',close(kc,72.25,.05),round(kc,6));ck('key_width',close(kw,1.5,.05),round(kw,6));ck('key_depth',close(kd,3.85,.10),round(kd,6))
        # Four latch openings: both sides, two elevations; identify deepest boundary points.
        latch=[]
        for side in (x0,x1):
            for bottom,top in ((8.,11.),(14.6,17.6)):
                sidepts=[(x,y) for x,y in points if abs(x-side)<=2.25 and bottom-.001<=y1-y<=top+.001]
                depth=max(abs(x-side) for x,y in sidepts);actual=[y1-y for x,y in sidepts if abs(x-side)<.0001];latch.append([round(depth,5),round(min(actual),5),round(max(actual),5)])
        ck('latch_recesses',all(close(d,2.1,.15) and close(lo,b,.15) and close(hi,t,.15) for (d,lo,hi),(b,t) in zip(latch,[(8.,11.),(14.6,17.6)]*2)),latch)
        j=next(b for b in blocks(s,'footprint') if re.search(r'\(property "Reference" "J1"',b));ox,oy,*ang=xy(j,'at');ck('J1_origin',close(ox,x0) and close(oy,y0) and (not ang or close(ang[0],0)),[ox,oy,*ang]);pads={}
        for b in blocks(j,'pad',2):
            n=int(re.search(r'\(pad "(\d+)"',b)[1]);x,y,*_=xy(b,'at');w,h=xy(b,'size');ls=field(b,'layers');assert n not in pads;pads[n]=(x+ox,y+oy,w,h,ls)
        ck('contact_count',set(pads)==set(range(1,289)),len(pads));pitch=[pads[n+1][0]-pads[n][0] for n in list(range(1,144))+list(range(145,288))];ck('pitch',all(close(p,5.95 if n in (76,219) else .85) for n,p in enumerate(pitch)),{'ordinary_pitch_mm':.85,'key_gap_mm':5.95})
        ck('contact_width',all(close(v[2],.6,.03) for v in pads.values()),sorted(set(v[2] for v in pads.values())));ck('side_alignment',all(all(close(a,b) for a,b in zip(pads[n][:4],pads[n+144][:4])) for n in range(1,145)),144);ck('contact_layers',all(('F.Cu' if n<=144 else 'B.Cu') in v[4] and 'Paste' not in v[4] for n,v in pads.items()),'F.Cu/B.Cu without paste')
        ck('contact_end_centers',close(pads[1][0]-x0,3.35) and close(x1-pads[144][0],3.35),[round(pads[1][0]-x0,6),round(x1-pads[144][0],6)])
        tops=[v[1]-v[3]/2 for v in pads.values()];ck('contact_top_datum',all(close(y1-t,2.6,.15) for t in tops),[round(y1-max(tops),6),round(y1-min(tops),6)])
        # Conservative project rule, not a manufacturer dimension: no via annulus in wiping-height band.
        band=min(tops);vbad=[]
        for b in blocks(s,'via'):
            x,y=xy(b,'at');r=float(field(b,'size'))/2
            if y+r>band+.0001:vbad.append([x,y,r])
        ck('via_free_contact_band',not vbad,vbad)
    except (OSError,ValueError,KeyError,StopIteration,AssertionError,TypeError,IndexError) as ex:errors.append(str(ex))
    return {'nominal_geometry_pass':not errors,'mechanical_certified':False,'checks':checks,'measurements':measured,'errors':errors,'remaining':['full MO-309 tolerance and edge profile review','hard gold plating and bevel signoff','assembly height and socket/latch test','electrical pinout and native DRC']}
if __name__=='__main__':
    a=audit(sys.argv[1]);print(json.dumps(a,indent=2));sys.exit(not a['nominal_geometry_pass'])
