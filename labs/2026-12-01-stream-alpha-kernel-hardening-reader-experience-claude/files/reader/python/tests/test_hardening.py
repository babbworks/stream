"""Hardening findings for v0.1c. Each test names the finding it reproduces."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_kernel_full import Base, may, to  # noqa: E402


class Algebra(unittest.TestCase):
    def test_the_kernel_continuation_mask_is_D_O_M(self):
        from stream01b.kernel import CONTINUATION_BITS
        self.assertEqual(CONTINUATION_BITS, 1 | 8 | 16)


class UnderGrant(Base):
    def test_under_an_unrelated_grant_does_not_hide_the_authorizing_grant(self):
        """Finding 2: `under` replaced the grant that authorised the act, so a one-use grant was never spent."""
        self.ok(may("actor:alice", "log:t", ["record"]))
        a = self.ok(may("actor:alice", "book:ops", [14], uses=1))[0].pos        # authorises, one use
        b = self.ok(may("actor:alice", "book:other", [14]))[0].pos            # unlimited, over something else
        act = lambda g: to("book:ops", "book:alice", "1.00", rec="actor:alice", ev={"under": [g]})
        self.refused(705, act(b))                 # an unrelated grant authorises nothing here
        self.ok(act(a))                           # the authorising grant, once
        self.refused(705, act(a))                 # its single use is spent
        self.refused(705, to("book:ops", "book:alice", "1.00", rec="actor:alice"))


def isf(s, o, m, **kw):
    f = {"R": "is", "D": 0, "M": 0, "phase": "instant", "rec": "actor:owner", "s": s, "o": o, "m": m}
    f.update(kw)
    return f


class OtherSide(Base):
    """Finding 1: a continuation with link "other side" skipped the authority guard."""

    def setUp(self):
        super().setUp()
        self.ok(may("actor:mallory", "log:t", ["record"]))

    def test_other_side_transfer_needs_the_same_authority_as_a_direct_one(self):
        x = self.ok(to("book:ops", "book:acme", "10.00"))[0].pos
        self.refused(705, to("book:ops", "book:acme", "10.00", rec="actor:mallory"))
        self.refused(705, to("book:ops", "book:acme", "10.00", rec="actor:mallory", cites=x))
        self.assertEqual(self.state().books["auth"][("book:ops", "unit:EUR")], 490)

    def test_other_side_property_write_needs_authority(self):
        x = self.ok(isf("thing:vault", "thing:colour", "red"))[0].pos
        self.refused(705, isf("thing:vault", "thing:colour", "blue", rec="actor:mallory", cites=x))
        self.assertEqual(self.state().reg["auth"][("thing:vault", "thing:colour")], "red")


if __name__ == "__main__":
    unittest.main()
