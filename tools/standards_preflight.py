"""R29 source-based preflight. Geometry/count checks, not a compliance certificate."""
import json,math,pathlib,re,sys,collections
from mechanical_audit import blocks,field,xy
def audit(path):
    s=pathlib.Path(path).read_text()
    footprints={}
    for f in blocks(s,'footprint'):
        ref=re.search(r'\(property "Reference" "([^"]+)"',f)[1]
        at=xy(f,'at'); pads={}
        for p in blocks(f,'pad',2):
            n=re.search(r'\(pad "([^"]+)"',p)[1]
            px,py,*_=xy(p,'at')
            net=re.search(r'\(net "([^"]+)"\)',p)
            pads[n]={'net':net[1].lstrip('/') if net else '', 'xy':[at[0]+px,at[1]+py], 'size':xy(p,'size')}
        footprints[ref]={'value':re.search(r'\(property "Value" "([^"]+)"',f)[1],'pads':pads}
    def nets(ref):return sorted(p['net'] for p in footprints[ref]['pads'].values())
    def cap_pair(a,b):return [r for r in footprints if re.fullmatch(r'C\d+',r) and nets(r)==sorted((a,b))]
    lines=[(xy(f,'start'),xy(f,'end')) for f in blocks(s,'gr_line') if field(f,'layer')=='Edge.Cuts']
    setbacks=[]
    for n,p in footprints['J1']['pads'].items():
        x,y=p['xy']; candidates=[]
        for (ax,ay),(bx,by) in lines:
            if min(ax,bx)-1e-8<=x<=max(ax,bx)+1e-8 and abs(bx-ax)>1e-9:
                t=(x-ax)/(bx-ax);candidates.append(ay+t*(by-ay))
        setbacks.append(max(candidates)-(y+p['size'][1]/2))
    # Check identity mapping end to end across the 15-ohm resistor, not merely PCB labels.
    map_errors=[]
    for i in range(64):
        edge='DQ'+str(i); u='U'+str(1+i//8)
        rr=[r for r in footprints if re.fullmatch(r'R\d+',r) and footprints[r]['value']=='15R' and edge in nets(r)]
        if len(rr)!=1 or nets(rr[0])!=sorted([edge,edge+'_IC']) or footprints[u]['pads'][['C2','B7','D3','D7','D2','D8','E3','E7'][i%8]]['net']!=edge+'_IC':
            map_errors.append(edge)
    zq_errors=[]
    for i in range(8):
        u='U'+str(i+1); r='R'+str(12*(i+1))
        if nets(r)!=sorted(['GND','ZQ'+str(i)]) or footprints[r]['value']!='240R 1%' or footprints[u]['pads']['B9']['net']!='ZQ'+str(i) or footprints[u]['pads']['G9']['net']!='GND':
            zq_errors.append(u)
    vdd=cap_pair('VDD','GND'); vpp=cap_pair('VPP','GND'); vtt=cap_pair('VTT','VDD'); vref=cap_pair('VREFCA','VDD')
    bulk=[r for r in vdd if footprints[r]['value']=='4.7uF']
    result={'contact_count':len(setbacks),'contact_setback_min_mm':min(setbacks),'contact_setback_max_mm':max(setbacks),
      'contact_setback_nominal_pass':len(setbacks)==288 and all(.10<=x<=.40 for x in setbacks),
      'DQ_net_pair_screen_errors':map_errors,'ZQ_TEN_screen_errors':zq_errors,
      'VDD_GND_caps':len(vdd),'VDD_bulk_4u7_count':len(bulk),'VPP_GND_caps':len(vpp),'VTT_VDD_caps':len(vtt),'VREFCA_VDD_caps':len(vref),
      'incorrect_reference_count':len(cap_pair('VTT','GND'))+len(cap_pair('VREFCA','GND')),
      'open_findings':['Verify local decoupling placement and PDN, not count alone','VDD bulk guideline >=4; present '+str(len(bulk)),'VPP guideline one per DRAM VPP ball plus edge; minimum 17; present '+str(len(vpp)),'VTT guideline resistor network and edge; placement/alternative network-end rule unresolved','Full mechanical metalization, height, plating and fit, SI and production SPD unqualified'],
      'production_qualified':False}
    result['corrected_geometry_regression_pass']=result['contact_setback_nominal_pass'] and not map_errors and not zq_errors and result['incorrect_reference_count']==0 and len(vtt)==13 and len(vref)==9
    return result
if __name__=='__main__':
    a=audit(sys.argv[1]);print(json.dumps(a,indent=2));sys.exit(not a['corrected_geometry_regression_pass'])
