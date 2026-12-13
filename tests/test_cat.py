import unittest
from unittest.mock import patch
from cat.client import CAT
class CATTests(unittest.TestCase):
    def test_frequency(self):
        self.assertEqual(CAT.parse_frequency(b"FA00003834000;"),3834000)
    def test_bad_response(self):
        with self.assertRaises(ValueError):
            CAT.parse_frequency(b"?;")
    def test_tune(self):
        c=CAT()
        with patch.object(c,"exchange",side_effect=[b"MD1;",b"FA00003834000;",b"FA00003834000;"]) as x, patch("cat.client.time.sleep"):
            self.assertTrue(c.tune(3834000,"LSB")["accepted"])
            self.assertEqual([a.args[0] for a in x.call_args_list],["MD1;","FA00003834000;","FA;"])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            CAT().tune(1,"LSB")
if __name__=="__main__":
    unittest.main()
