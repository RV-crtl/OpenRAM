"""Engineering-only DDR4 SPD candidate, based on supplied component data and Annex L.
Never programs hardware. No manufacturer ID, serial, or qualification claim.
Uses conservative secondary timings across candidate 1600–3200 operation.
"""
import argparse,binascii,json,pathlib,math
from strict_spd import screen

def build(capacity):
    if capacity not in (8,16): raise ValueError("capacity")
    b=bytearray(512)
    b[:6]=bytes([0x23,0x11,0x0c,0x02,0x85 if capacity==8 else 0x86,0x21 if capacity==8 else 0x29])
    b[9]=0x60 # hPPR and sPPR described in component datasheets
    b[11]=3;b[12]=1;b[13]=3
    b[18]=5;b[19]=10 # 625–1250 ps
    b[20:24]=sum(1<<(cl-7) for cl in list(range(10,23))+[24]).to_bytes(4,'little')
    b[24:27]=bytes([110]*3) # 13.75 ns
    # Conservative full-range candidate, not validated as a module.
    ras=280;rc=390 # 35 ns, 48.75 ns
    b[27]=((rc>>8)<<4)|(ras>>8);b[28]=ras&255;b[29]=rc&255
    for i,ns in zip((30,32,34),(350,260,160) if capacity==8 else (550,350,260)):
        b[i:i+2]=(ns*8).to_bytes(2,'little')
    b[36]=0;b[37]=200 # tFAW 25 ns
    b[38]=40;b[39]=48;b[40]=50 # tRRD_S/L, tCCD_L 5/6/6.25 ns
    b[41]=0;b[42]=120 # tWR 15 ns
    b[43]=0;b[44]=20;b[45]=60 # tWTR_S/L 2.5/7.5 ns
    # Identity nibble mapping; no ECC check-byte lanes. Board mapping independently checked.
    b[60:68]=bytes([1,0x21]*4);b[68:70]=bytes(2);b[70:78]=bytes([1,0x21]*4)
    b[128]=17 # module height (31,32] mm
    b[129]=1 # provisional front protrusion (1,2] mm; back <=1 mm
    b[130]=0x1f # custom raw card ZZ, not a claimed JEDEC reference card
    b[131]=0 # no rank-1 mirror
    b[329:349]=f"OPENRAM-D4-{capacity}-ENG".encode().ljust(20,b' ')
    # Real JEP106 identifiers and manufacturing/serial data deliberately unset.
    for lo,hi in ((0,126),(128,254)):
        b[hi:hi+2]=binascii.crc_hqx(b[lo:hi],0).to_bytes(2,'little')
    return bytes(b)

def report(capacity):
    b=build(capacity);r=screen(b,capacity,3200)
    r.update(engineering_only=True,production_qualified=False,programming_permitted=False,
      tCK_range_ps=[625,1250],nominal_capacity_GiB=capacity,
      refresh_policy="8 Gb manufacturer floor; 16 Gb conservative Annex L density example retained pending vendor/module confirmation",
      conservative_secondary_timings_ns=dict(tRAS=35,tRC=48.75,tFAW=25,tRRD_S=5,tRRD_L=6,tCCD_L=6.25,tWR=15,tWTR_S=2.5,tWTR_L=7.5),
      manufacturing_identity_assigned=False,raw_card="ZZ",image_hex=b.hex())
    return r
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--capacity',type=int,choices=(8,16),required=True);p.add_argument('--output',type=pathlib.Path)
    a=p.parse_args();r=report(a.capacity);out=json.dumps(r,indent=2)+'\n'
    if a.output:a.output.write_text(out)
    else:print(out)
