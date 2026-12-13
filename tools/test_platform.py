import unittest,binascii
from platform_economics import evaluate
from strict_spd import screen

def sample(cap):
    # Synthetic test fixture; deliberately no manufacturer or module-specific production data.
    b=bytearray(512);b[0]=0x23;b[1]=0x11;b[2]=12;b[3]=2;b[4]=0x85 if cap==8 else 0x86;b[5]=0x21 if cap==8 else 0x29
    b[11]=1;b[12]=1;b[13]=3;b[18]=5;b[19]=12;b[21]=0x80;b[24]=b[25]=b[26]=110
    for i,ns in zip((30,32,34),(350,260,160) if cap==8 else (550,350,260)):b[i:i+2]=(ns*8).to_bytes(2,'little')
    return seal(b)
def seal(b):
    for lo,hi in ((0,126),(128,254)):b[hi:hi+2]=binascii.crc_hqx(b[lo:hi],0).to_bytes(2,'little')
    return b
class Tests(unittest.TestCase):
    def test_synthetic_8_16(self):
        for c in (8,16):self.assertTrue(screen(sample(c),c)['pass_strict'])
    def test_capacity_mismatch(self):self.assertFalse(screen(sample(8),16)['pass_strict'])
    def test_bad_rows(self):
        b=sample(16);b[5]=0x21;self.assertFalse(screen(seal(b),16)['pass_strict'])
    def test_bad_refresh(self):
        b=sample(16);b[30:32]=(350*8).to_bytes(2,'little');self.assertFalse(screen(seal(b),16)['pass_strict'])
    def test_missing_cl(self):
        b=sample(8);b[21]=0;self.assertFalse(screen(seal(b))['pass_strict'])
    def test_crc(self):
        b=sample(8);b[90]^=1;self.assertFalse(screen(b)['pass_strict'])
    def test_economics(self):
        a=evaluate(8,10,12,8,5,4,2,500,1000,.95,.25,149)
        b=evaluate(16,10,12,8,5,4,2,500,1000,.95,.25,149)
        self.assertEqual(a['cost_good_ex_gst'],b['cost_good_ex_gst'])
        self.assertAlmostEqual(a['cost_per_GiB'],b['cost_per_GiB']*2,places=3)
        self.assertAlmostEqual(b['max_device_price_ex_gst'],8.1389,places=4)
        self.assertFalse(b['target_feasible'])
    def test_yield(self):
        self.assertGreater(evaluate(16,10,12,8,5,4,2,500,1000,.95,.25,149)['cost_good_ex_gst'],evaluate(16,10,12,8,5,4,2,500,1000,1,.25,149)['cost_good_ex_gst'])
if __name__=='__main__':unittest.main()
