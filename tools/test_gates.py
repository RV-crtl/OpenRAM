import unittest,tempfile,pathlib,json,binascii
from native_gate import gate
from validate_spd import validate
class GateTests(unittest.TestCase):
 def test_missing_fails(self):
  with tempfile.TemporaryDirectory() as d:self.assertFalse(gate(d,d)['native_electrical_pass'])
 def test_native_synthetic(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d);(p/'test.kicad_pcb').touch();(p/'test.kicad_sch').touch();(p/'version.log').write_text('10.0.0');(p/'native.net').write_text('synthetic')
   for n in ('erc','drc','netlist'):(p/(n+'.exit')).write_text('0')
   (p/'erc.json').write_text(json.dumps({'sheets':[{'violations':[]}],'ignored_checks':[]}));dr={'violations':[],'unconnected_items':[],'schematic_parity':[],'ignored_checks':[]};(p/'drc.json').write_text(json.dumps(dr))
   r=gate(p,p);self.assertTrue(r['native_electrical_pass']);self.assertFalse(r['fabrication_ready']);dr['unconnected_items']=[{}];(p/'drc.json').write_text(json.dumps(dr));self.assertFalse(gate(p,p)['native_electrical_pass']);dr['unconnected_items']=[];(p/'drc.json').write_text(json.dumps(dr));(p/'erc.exit').write_text('5');self.assertFalse(gate(p,p)['native_electrical_pass'])

 def test_ignored_rule_fails(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d);(p/'test.kicad_pcb').touch();(p/'test.kicad_sch').touch()
   (p/'version.log').write_text('10.0.8');(p/'native.net').write_text('synthetic')
   for n in ('erc','drc','netlist'):(p/(n+'.exit')).write_text('0')
   (p/'erc.json').write_text(json.dumps({'sheets':[{'violations':[]}],'ignored_checks':[]}))
   dr={'violations':[],'unconnected_items':[],'schematic_parity':[],'ignored_checks':[{'key':'missing_courtyard'}]}
   (p/'drc.json').write_text(json.dumps(dr))
   self.assertFalse(gate(p,p)['native_electrical_pass'])
   dr['ignored_checks']=[];(p/'drc.json').write_text(json.dumps(dr))
   self.assertTrue(gate(p,p)['native_electrical_pass'])
 def test_spd(self):
  b=bytearray(512);b[2]=12;b[3]=2;b[4]=5;b[12]=1;b[13]=3;b[18]=5
  for lo,hi in ((0,126),(128,254)):b[hi:hi+2]=binascii.crc_hqx(b[lo:hi],0).to_bytes(2,'little')
  self.assertTrue(validate(b)['pass']);self.assertFalse(validate(b,16)['pass']);self.assertFalse(validate(b,8,3600)['pass']);b[20]^=1;self.assertFalse(validate(b)['pass']);self.assertFalse(validate(b[:256])['pass'])
if __name__=='__main__':unittest.main()
