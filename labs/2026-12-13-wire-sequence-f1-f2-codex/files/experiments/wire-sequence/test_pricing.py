import unittest
from pricing import envelope, sequence, u, SEQUENCES

class PricingTest(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual([u(n) for n in (0, 127, 128, 16384)], [1, 1, 2, 3])
        with self.assertRaises(ValueError): u(-1)
    def test_envelope(self):
        self.assertEqual([envelope(n, False) for n in range(1, 5)], [10, 13, 16, 19])
        self.assertEqual([envelope(n) for n in range(1, 5)], [12, 15, 18, 21])
        with self.assertRaises(ValueError): envelope(0)
    def test_sequences(self):
        self.assertEqual(sequence(SEQUENCES['reverse'], False), 24)
        self.assertEqual(sequence(SEQUENCES['reverse'], True), 21)
        self.assertEqual(sequence(SEQUENCES['reverse'], True, True), 23)
        self.assertEqual(sequence(SEQUENCES['initiate'], True, True), 6)

if __name__ == '__main__': unittest.main()
