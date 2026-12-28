import unittest
import numpy as np
from demo import groups, association, welch


class SurveyTests(unittest.TestCase):
    def test_keep_zero(self):
        a,b = groups([dict(experience='0',support=v) for v in ['0','1','']], 'support')
        self.assertEqual(a.tolist(),[0,1])

    def test_equal(self):
        x = np.arange(10)
        self.assertEqual(welch(x,x)[-1],1)

    def test_sign(self):
        x = np.arange(20)
        self.assertAlmostEqual(welch(x,x+2)[0],2)

    def test_sparse(self):
        with self.assertRaises(ValueError):
            association([np.array([0,1])]*2)

    def test_independent(self):
        self.assertEqual(association([np.array([0,1]*10)]*2)[2],0)
