import unittest

from abtest.design import sample_size_proportion


class TestDesign(unittest.TestCase):
    def test_sample_size_decreases_with_larger_lift(self):
        small = sample_size_proportion(0.10, 0.02)
        large = sample_size_proportion(0.10, 0.05)
        self.assertGreater(small, large)

    def test_sample_size_returns_positive_integer(self):
        n = sample_size_proportion(0.10, 0.05)
        self.assertIsInstance(n, int)
        self.assertGreater(n, 0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            sample_size_proportion(0.0, 0.05)
        with self.assertRaises(ValueError):
            sample_size_proportion(0.5, 0.0)


if __name__ == '__main__':
    unittest.main()
