import json
import unittest

from audit_corpus import MODEL_DIR
from model import encode
from to_transition import TransferFact, TransferState, TransferStatus, apply_to_out_instant


def pay_fact(overrides=None):
    corpus = json.loads((MODEL_DIR / "corpus.json").read_text(encoding="utf-8"))
    row_index, line = next(
        (index, line)
        for index, (group, line) in enumerate(corpus, 1)
        if group == "demo" and line.split(" ", 3)[1].startswith("PAY")
    )
    encoded, _, _ = encode(line)
    pair = next(fact for fact in encoded["facts"] if fact.get("_legs") == "pair")
    recorder = json.loads(line.split(" ", 3)[3])["rec"]
    fact = TransferFact(
        occurrence_id=f"corpus:demo:{row_index}:legs-pair",
        relation=pair["rel"],
        direction="out" if pair["dir"] == 1 else "into",
        modality="actual",
        phase=encoded["phase"],
        subject=pair.get("subject"),
        object=pair.get("object"),
        unit=pair.get("kind"),
        quantity=pair.get("measure"),
        recorder=recorder,
        source_ref=f"docs/kernel-model/test/corpus.json#row-{row_index}/legs-pair",
    )
    return TransferFact(**(fact.__dict__ | (overrides or {})))


def apply(state, fact):
    return apply_to_out_instant(
        state, fact,
        known_accounts=frozenset({"human:ops-lead", "vendor:model-api"}),
        known_units=frozenset({"USD"}),
    )


class ToTransitionTests(unittest.TestCase):
    def test_source_pair_is_derived_from_current_pay_corpus_row(self):
        fact = pay_fact()
        self.assertEqual((fact.relation, fact.direction, fact.phase, fact.modality),
                         ("to", "out", "instant", "actual"))
        self.assertEqual((fact.subject, fact.object, fact.unit, fact.quantity),
                         ("human:ops-lead", "vendor:model-api", "USD", "99"))
        self.assertEqual(fact.recorder, "human:ops-lead")

    def test_source_pair_appends_exact_attributed_balanced_postings(self):
        result = apply(TransferState(), pay_fact())
        self.assertEqual(result.status, TransferStatus.ACCEPTED)
        transfer = result.state.actual[0]
        self.assertEqual(transfer.quantity.as_tuple().digits, (9, 9))
        self.assertEqual([p.delta for p in transfer.postings], [transfer.quantity * -1, transfer.quantity])
        self.assertEqual(sum((p.delta for p in transfer.postings), start=transfer.quantity * 0), 0)
        self.assertEqual(transfer.source_ref, "docs/kernel-model/test/corpus.json#row-11/legs-pair")

    def test_possible_transfer_does_not_change_actual_projection(self):
        result = apply(TransferState(), pay_fact({"occurrence_id": "plan:pay", "modality": "possible"}))
        self.assertEqual(result.status, TransferStatus.ACCEPTED)
        self.assertEqual(result.state.actual, ())
        self.assertEqual(len(result.state.possible), 1)

    def test_non_out_or_noninstant_cells_are_unsupported_without_mutation(self):
        for overrides in ({"direction": "into"}, {"phase": "begin"}, {"phase": "sample"}):
            state = TransferState()
            result = apply(state, pay_fact(overrides))
            self.assertEqual(result.status, TransferStatus.UNSUPPORTED)
            self.assertEqual(result.state, state)

    def test_invalid_or_incomplete_transfer_is_rejected_without_mutation(self):
        cases = (
            {"quantity": "-3"}, {"quantity": "NaN"}, {"quantity": "not-a-number"},
            {"subject": "unknown:account"}, {"unit": "UNKNOWN"},
            {"subject": "vendor:model-api", "object": "vendor:model-api"},
            {"subject": None}, {"recorder": None}, {"source_ref": ""},
        )
        for override in cases:
            state = TransferState()
            result = apply(state, pay_fact(override))
            self.assertIn(result.status, {TransferStatus.INVALID, TransferStatus.REFUSED})
            self.assertEqual(result.state, state)

    def test_duplicate_occurrence_is_refused(self):
        first = apply(TransferState(), pay_fact())
        second = apply(first.state, pay_fact())
        self.assertEqual(second.status, TransferStatus.REFUSED)
        self.assertEqual(second.state, first.state)


if __name__ == "__main__":
    unittest.main()
