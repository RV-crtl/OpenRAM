"""Preflight only: DDR4 UDIMM SPD identity, organization, capacity, tCKmin and CRCs.
Does not generate a production SPD or qualify timing/JEDEC compliance.
"""
import argparse,binascii,json,pathlib,sys

def validate(b,capacity=8,rate=3200):
    errors=[]
    if len(b)!=512:return {'pass':False,'errors':['expected 512 bytes']}
    if b[2]!=0x0c:errors.append('not DDR4')
    if b[3]&0x0f!=2:errors.append('not UDIMM')
    den={5:8,6:16}.get(b[4]&15)
    width=4<<(b[12]&7); ranks=1+((b[12]>>3)&7); bus=8<<(b[13]&7); ext=(b[13]>>3)&3
    if width!=8 or ranks!=1 or bus!=64 or ext!=0:errors.append('expected single-rank x64 non-ECC with x8 devices')
    gib=None if den is None else den*bus*ranks/(8*width)
    if gib!=capacity:errors.append('density/capacity mismatch')
    if b[17]&0x0f:errors.append('unsupported timebase encoding')
    tck=125*b[18]+int.from_bytes(b[125:126],'little',signed=True)
    if tck<=0 or tck>2000000/rate:errors.append('tCKmin does not support requested rate')
    for lo,hi in ((0,126),(128,254)):
        if binascii.crc_hqx(b[lo:hi],0)!=int.from_bytes(b[hi:hi+2],'little'):errors.append('CRC mismatch at byte '+str(hi))
    return {'pass':not errors,'errors':errors,'capacity_GiB':gib,'tCKmin_ps':tck,'rank_count':ranks,'device_width':width,'bus_width':bus,'production_qualified':False}
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('image',type=pathlib.Path);a.add_argument('--capacity',type=int,choices=[8,16],default=8);a.add_argument('--rate',type=int,default=3200);z=a.parse_args();r=validate(z.image.read_bytes(),z.capacity,z.rate);print(json.dumps(r,indent=2));sys.exit(0 if r['pass'] else 1)
