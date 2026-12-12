import unittest
from chaoslab.systems.lorenz import simulate


class LorenzTests(unittest.TestCase):
    def test_state_count(self):
        self.assertEqual(len(simulate(steps=50)), 51)


if __name__ == "__main__":
    unittest.main()
