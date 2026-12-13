"""Single-rank non-ECC UDIMM edge-map regression, Micron Rev G Table 4/Fig 4.
NC denotes unused optional features for this configuration. This is not a full electrical qualification.
"""
import re,sys,json,pathlib
from mechanical_audit import blocks,field
# Reference transcribed from datasheet pages 4–5, ordered by contact number.
EXPECTED='''
- GND DQ4 GND DQ0 GND DM0_N - GND DQ6 GND DQ2 GND DQ12 GND DQ8 GND DM1_N - GND DQ14 GND DQ10 GND DQ20 GND DQ16 GND DM2_N - GND DQ22 GND DQ18 GND DQ28
GND DQ24 GND DM3_N - GND DQ30 GND DQ26 GND - GND - GND - - GND - GND - GND RESET_N VDD CKE0 VDD ACT_N BG0 VDD A12_BC_N A9 VDD A8 A6 VDD A3 A1
VDD CK0_P CK0_N VDD VTT - A0 VDD BA0 A16_RAS_N VDD CS0_N VDD A15_CAS_N ODT0 VDD - VDD - VDD - GND DQ36 GND DQ32 GND DM4_N - GND DQ38 GND DQ34 GND DQ44 GND DQ40
GND DM5_N - GND DQ46 GND DQ42 GND DQ52 GND DQ48 GND DM6_N - GND DQ54 GND DQ50 GND DQ60 GND DQ56 GND DM7_N - GND DQ62 GND DQ58 GND SA0 SA1 SCL VPP VPP -
- VREFCA GND DQ5 GND DQ1 GND DQS0_N DQS0_P GND DQ7 GND DQ3 GND DQ13 GND DQ9 GND DQS1_N DQS1_P GND DQ15 GND DQ11 GND DQ21 GND DQ17 GND DQS2_N DQS2_P GND DQ23 GND DQ19 GND
DQ29 GND DQ25 GND DQS3_N DQS3_P GND DQ31 GND DQ27 GND - GND - GND - - GND - GND - GND - VDD - VDD BG1 ALERT_N VDD A11 A7 VDD A5 A4 VDD A2
VDD CK1_P CK1_N VDD VTT PARITY VDD BA1 A10_AP VDD - A14_WE_N VDD - VDD A13 VDD - - VDD - SA2 GND DQ37 GND DQ33 GND DQS4_N DQS4_P GND DQ39 GND DQ35 GND DQ45 GND
DQ41 GND DQS5_N DQS5_P GND DQ47 GND DQ43 GND DQ53 GND DQ49 GND DQS6_N DQS6_P GND DQ55 GND DQ51 GND DQ61 GND DQ57 GND DQS7_N DQS7_P GND DQ63 GND DQ59 GND VDDSPD SDA VPP VPP VPP
'''.split()
assert len(EXPECTED)==288

def audit(path):
 s=pathlib.Path(path).read_text();fp=next(b for b in blocks(s,'footprint') if re.search(r'\(property "Reference" "J1"',b));actual={}
 for b in blocks(fp,'pad',2):
  i=int(re.search(r'\(pad "(\d+)"',b)[1]);m=re.search(r'\(net "([^"]*)"\)',b);n=m[1].lstrip('/') if m else '';assert i not in actual
  actual[i]='-' if not n or n.startswith('unconnected-') else n
 errors=[{'pin':i,'expected':n,'actual':actual.get(i)} for i,n in enumerate(EXPECTED,1) if actual.get(i)!=n]
 return {'source':'Micron MTA8ATF1G64AZ Rev G March 2021, Table 4 and Figure 4','url':'https://datasheet.ersaelectronics.com/static/datasheets/micron-technology/mta8atf1g64az-3g2j1.pdf','checked':len(actual),'matched':288-len(errors),'mismatches':errors,'pass':not errors and len(actual)==288,'qualification':'Edge net names only; not device ballout, electrical topology, orientation, physical mating or SI certification.'}
if __name__=='__main__':
 x=audit(sys.argv[1]);print(json.dumps(x,indent=2));sys.exit(not x['pass'])
