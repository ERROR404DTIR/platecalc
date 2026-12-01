import unittest
from main import analyze_rows

class PlateCalcTests(unittest.TestCase):
    def test_blank_correction(self):
        result=analyze_rows([{"sample":"blank","value":"0.2"},{"sample":"A","value":"1.2"},{"sample":"A","value":"1.4"}])
        self.assertAlmostEqual(result["samples"][0]["mean"],1.1)
    def test_single_replicate(self):
        result=analyze_rows([{"sample":"B","value":"4"}])
        self.assertEqual(result["samples"][0]["stdev"],0)
    def test_bad_number(self):
        with self.assertRaises(ValueError): analyze_rows([{"sample":"A","value":"nan"}])
if __name__=="__main__": unittest.main()
