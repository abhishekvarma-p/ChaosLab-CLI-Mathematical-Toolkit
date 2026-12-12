import math
import unittest
from chaoslab.systems.logistic import step, orbit, lyapunov


class LogisticTests(unittest.TestCase):
    def test_step(self):
        self.assertAlmostEqual(step(0.5, 2.0), 0.5)

    def test_orbit_length(self):
        self.assertEqual(len(orbit(3.9, iterations=25)), 25)

    def test_lyapunov_at_four(self):
        self.assertAlmostEqual(lyapunov(4.0), math.log(2), delta=0.08)


if __name__ == "__main__":
    unittest.main()
