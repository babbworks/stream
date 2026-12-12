import unittest

from self_other import Case, Membership, Side, compare, effect_locality


class SelfOtherAlternativesTests(unittest.TestCase):
    def test_delegated_cross_boundary_case_separates_candidate_functions(self):
        case = Case(
            "delegated-cross-boundary",
            Membership.INSIDE,
            actor="delegate",
            recorder="owner",
            effect_endpoints=(Membership.INSIDE, Membership.OUTSIDE),
        )
        self.assertEqual(
            compare(case),
            {
                "selected-principal": Side.SELF,
                "actor-recorder": Side.OTHER,
                "effect-locality": Side.OTHER,
            },
        )

    def test_internal_effect_can_disagree_with_attribution_reading(self):
        case = Case(
            "internal-transfer-external-recorder",
            Membership.INSIDE,
            actor="member",
            recorder="external-system",
            effect_endpoints=(Membership.INSIDE, Membership.INSIDE),
        )
        values = compare(case)
        self.assertEqual(values["selected-principal"], Side.SELF)
        self.assertEqual(values["actor-recorder"], Side.OTHER)
        self.assertEqual(values["effect-locality"], Side.SELF)

    def test_unknown_historical_membership_stays_ambiguous(self):
        self.assertEqual(effect_locality((Membership.INSIDE, Membership.UNKNOWN)), Side.AMBIGUOUS)

    def test_external_effect_and_self_attribution_are_distinguishable(self):
        case = Case(
            "external-to-external",
            Membership.OUTSIDE,
            actor="operator-a",
            recorder="operator-a",
            effect_endpoints=(Membership.OUTSIDE, Membership.OUTSIDE),
        )
        values = compare(case)
        self.assertEqual(values["selected-principal"], Side.OTHER)
        self.assertEqual(values["actor-recorder"], Side.SELF)
        self.assertEqual(values["effect-locality"], Side.OTHER)


if __name__ == "__main__":
    unittest.main()
