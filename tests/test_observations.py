import unittest
from intelligence.observations import candidates, peaks
class Observations(unittest.TestCase):
    def test_candidates(self):
        self.assertEqual(candidates('W4DS and W4DS'),['W4DS'])
    def test_peak(self):
        self.assertEqual(peaks([0,0,20,0,0],100,10),[{'frequency_hz':120,'relative_db':20}])
