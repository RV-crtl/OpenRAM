import unittest,binascii
from spd_candidate import build,report
class CandidateTests(unittest.TestCase):
    def test_profiles(self):
        for c in (8,16):
            b=build(c);r=report(c)
            self.assertEqual(len(b),512);self.assertTrue(r['pass_strict'])
            self.assertFalse(r['production_qualified']);self.assertFalse(r['programming_permitted'])
            self.assertEqual(b[4],0x85 if c==8 else 0x86);self.assertEqual(b[5],0x21 if c==8 else 0x29)
            self.assertEqual(b[60:78],bytes([1,33]*4+[0,0]+[1,33]*4))
            self.assertEqual(b[128:132],bytes([17,1,31,0]));self.assertEqual(b[320:329],bytes(9))
            self.assertEqual(b[350:353],bytes(3))
            for lo,hi in ((0,126),(128,254)):
                self.assertEqual(int.from_bytes(b[hi:hi+2],'little'),binascii.crc_hqx(b[lo:hi],0))
            self.assertEqual(((b[27]&15)<<8|b[28])*125,35000)
            self.assertEqual(((b[27]>>4)<<8|b[29])*125,48750)
            self.assertEqual(int.from_bytes(b[30:32],'little')*125,350000 if c==8 else 550000)
    def test_invalid(self):
        with self.assertRaises(ValueError): build(32)
if __name__=='__main__':unittest.main()
