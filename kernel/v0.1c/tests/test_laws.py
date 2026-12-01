"""The algebra of the kernel, checked on all 128 positions and every ordered pair, with no kernel code.

Standard library only. Run: python3 -I kernel/v0.1c/tests/test_laws.py
"""
import itertools
import unittest

D, O, M = 1, 8, 16                   # bits of a position c = 64F + 32S + 16M + 8O + 2R + D
CONTINUATION = D | O | M             # the bits a continuation may change
POSITIONS = range(128)


def mu(c): return c ^ D              # undo
def nu(c): return c ^ O              # the other side's record
def sigma(c): return c & ~M          # settle


MOVES = {"1": lambda c: c, "mu": mu, "nu": nu, "sigma": sigma}


def compose(*names):
    def apply(c):
        for name in reversed(names):
            c = MOVES[name](c)
        return c
    return apply


def legal_continuation(a, b):
    """The kernel's rule: only D, O, M differ, and M may only go from set to clear."""
    d = a ^ b
    if d & ~CONTINUATION:
        return False
    return not (d & M) or (a & M and not b & M)


class Laws(unittest.TestCase):
    def test_defining_relations(self):
        for c in POSITIONS:
            self.assertEqual(mu(mu(c)), c)
            self.assertEqual(nu(nu(c)), c)
            self.assertEqual(sigma(sigma(c)), sigma(c))
            self.assertEqual(mu(nu(c)), nu(mu(c)))
            self.assertEqual(mu(sigma(c)), sigma(mu(c)))
            self.assertEqual(nu(sigma(c)), sigma(nu(c)))

    def test_sigma_is_not_the_identity_and_not_invertible(self):
        self.assertTrue(any(sigma(c) != c for c in POSITIONS))
        self.assertTrue(len({sigma(c) for c in POSITIONS}) < 128)

    def test_exactly_eight_distinct_maps(self):
        maps = set()
        for word in itertools.product(MOVES, repeat=4):
            f = compose(*word)
            maps.add(tuple(f(c) for c in POSITIONS))
        self.assertEqual(len(maps), 8)

    def test_the_continuation_rule_is_exactly_the_image_of_the_monoid(self):
        image = {(a, b) for a in POSITIONS for word in itertools.product(MOVES, repeat=3)
                 for b in [compose(*word)(a)]}
        rule = {(a, b) for a in POSITIONS for b in POSITIONS if legal_continuation(a, b)}
        self.assertEqual(rule, image)
        self.assertEqual(len(rule), 128 * 8 - 64 * 4)       # settle merges a pending line with its fact twin

    def test_widening_the_monoid_with_a_flip_of_F_changes_the_accepted_set(self):
        phi = 64
        widened = {(a, b) for a in POSITIONS for b in POSITIONS
                   if not ((a ^ b) & ~(CONTINUATION | phi)) and (not ((a ^ b) & M) or (a & M and not b & M))}
        narrow = {(a, b) for a in POSITIONS for b in POSITIONS if legal_continuation(a, b)}
        self.assertEqual(len(widened), 2 * len(narrow))     # twice as many pairs, and a fact now "continues" its report


if __name__ == "__main__":
    unittest.main()
