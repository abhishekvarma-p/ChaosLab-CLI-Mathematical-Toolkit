import unittest
from chaoslab.systems.henon import orbit


class HenonTests(unittest.TestCase):
    def test_point_count(self):
        self.assertEqual(len(orbit(iterations=20, discard=5)), 20)


if __name__ == "__main__":
    unittest.main()
