"""Additional fail-closed DDR4 1Rx8 UDIMM SPD profile screen (no programming).
Existing validate_spd.validate is retained for basic format/CRC checks.
This is a conservative candidate screen, not a complete JEDEC decoder or signoff.
"""
import argparse,json,pathlib,sys
from validate_spd import validate

def signed(b): return b-256 if b>=128 else b
def screen(b,capacity=8,rate=3200):
    if rate<=0 or capacity not in (8,16): return {'pass_strict':False,'errors':['unsupported rate/capacity'],'production_qualified':False}
    out=validate(b,capacity,rate)
    if len(b)!=512:return out
    errors=list(out['errors'])
    def need(ok,why):
        if not ok: errors.append(why)
    need(capacity in (8,16),'unsupported capacity')
    need(b[4] in (0x85,0x86),'expected four bank groups and four banks/group')
    need(b[5]==(0x21 if capacity==8 else 0x29),'row/column addressing mismatch (16/17 row, 10 column)')
    need(b[6]==0,'expected monolithic single-die package')
    need(b[17]==0,'expected standard 125ps/1ps timebase')
    need(b[11]&1==1,'1.2V operation not declared')
    need((b[12]&0x7f)==1 and b[13]==3,'single rank x8 and x64 non-ECC required')
    need(b[0]&0x70==0x20 and b[0]&0xf in (3,4),'expected 512-byte SPD, at least 384 bytes used')
    need(b[1]>>4==1,'unexpected SPD revision major')
    tckmin=125*b[18]+signed(b[125]);tckmax=125*b[19]+signed(b[124])
    need(tckmax>=tckmin>0,'invalid cycle-time range')
    need(rate>0,'invalid rate')
    # Low CAS bitmap range 7..36, bit 31 selects the alternate high range.
    bitmap=int.from_bytes(b[20:24],'little');start=23 if bitmap&(1<<31) else 7
    cas=[start+i for i in range(30) if bitmap&(1<<i)]
    period=2000000/rate if rate>0 else 0
    taa=125*b[24]+signed(b[123]);trcd=125*b[25]+signed(b[122]);trp=125*b[26]+signed(b[121])
    need(tckmin<=period<=tckmax,'requested rate outside SPD cycle range')
    need(all(x>=13750 for x in (taa,trcd,trp)),'below conservative -62 22-22-22 timing floor')
    need(any(cl*period>=taa for cl in cas),'no supported CAS latency meets tAA at requested rate')
    need(not bitmap&(1<<30),'reserved CAS bit set')
    refresh=[125*int.from_bytes(b[i:i+2],'little') for i in (30,32,34)]
    # Generic conservative JEDEC-density floor; exact device-specific values still need approval.
    minima=(350000,260000,160000) if capacity==8 else (550000,350000,260000)
    need(all(x>=y for x,y in zip(refresh,minima)),'refresh recovery below conservative density floor')
    out.update(pass_strict=not errors,errors=errors,cas_latencies=cas,tAA_ps=taa,tRCD_ps=trcd,tRP_ps=trp,tRFC_ps=refresh,tCKmax_ps=tckmax,production_qualified=False)
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('image',type=pathlib.Path);p.add_argument('--capacity',type=int,choices=(8,16),default=8);p.add_argument('--rate',type=int,choices=(2133,2400,2666,2933,3200),default=3200)
    a=p.parse_args();r=screen(a.image.read_bytes(),a.capacity,a.rate);print(json.dumps(r,indent=2));sys.exit(not r.get('pass_strict',False))
