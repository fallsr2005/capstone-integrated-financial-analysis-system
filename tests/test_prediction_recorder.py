"""Mechanical integrity checks only; no student prediction is created or run."""
import unittest
from student_experiment import prediction_matches_commit

class PredictionIntegrityTests(unittest.TestCase):
    def test_windows_line_endings_match_same_git_text(self):
        self.assertTrue(prediction_matches_commit(b'synthetic fixture\r\nsecond line\r\n',b'synthetic fixture\nsecond line\n'))

    def test_wording_change_is_rejected(self):
        self.assertFalse(prediction_matches_commit(b'synthetic original\n',b'synthetic edited\n'))

    def test_spacing_change_is_rejected(self):
        self.assertFalse(prediction_matches_commit(b'synthetic  fixture\n',b'synthetic fixture\n'))

if __name__=='__main__':
    unittest.main()
