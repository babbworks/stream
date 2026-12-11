import json
import unittest
from collections import Counter
from pathlib import Path

from audit_corpus import (
    MODEL_DIR,
    ROOT,
    build_audit,
    build_cell_coverage,
    build_role_audit,
    encode,
)
from fact_ordering import canonical_fact_key, order_expanded_facts


def reverse_object_keys(value):
    """Reverse JSON object order while preserving every array's order."""
    if isinstance(value, dict):
        return {key: reverse_object_keys(child) for key, child in reversed(list(value.items()))}
    if isinstance(value, list):
        return [reverse_object_keys(child) for child in value]
    return value


class CorpusAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = build_audit()

    def test_audits_all_75_source_rows(self):
        self.assertEqual(len(self.rows), 75)

    def test_byte_exact_metric_reproduces_74_of_75(self):
        self.assertEqual(sum(row["roundtrip_exact"] for row in self.rows), 74)

    def test_json_semantic_metric_accepts_key_order_only_difference(self):
        self.assertEqual(sum(row["roundtrip_json_semantic"] for row in self.rows), 75)

    def test_byte_mismatch_is_the_intentionally_noncanonical_fixture(self):
        mismatches = [row for row in self.rows if row["roundtrip_exact"] == 0]
        self.assertEqual(len(mismatches), 1)
        self.assertEqual(mismatches[0]["corpus_row"], 41)
        corpus = json.loads((MODEL_DIR / "corpus.json").read_text(encoding="utf-8"))
        fixture = (ROOT / "spec/conformance/04-not-canonical/seg-000001.log").read_text(
            encoding="utf-8"
        ).splitlines()
        self.assertEqual(corpus[40][1], fixture[2])
        expected = (ROOT / "spec/conformance/EXPECTED").read_text(encoding="utf-8")
        self.assertIn("04-not-canonical      open: not in canonical form", expected)

    def test_context_is_reported_as_verb_lookup_not_role_derivation(self):
        statuses = {row["context_derivation_status"] for row in self.rows}
        self.assertEqual(statuses, {"lookup-only; role derivation not implemented"})
        self.assertTrue(all(row["context_coordinate_source"] for row in self.rows))
        self.assertEqual(
            {row["typed_context_fields_consumed"] for row in self.rows},
            {"none; no context derivation function"},
        )

    def test_context_lookup_sources_do_not_supply_typed_derivation_evidence(self):
        sources = {}
        for row in self.rows:
            sources[row["context_coordinate_source"]] = (
                sources.get(row["context_coordinate_source"], 0) + 1
            )
        self.assertEqual(
            sources,
            {"verb/phase position lookup": 65, "special sensing mapping": 10},
        )
        self.assertEqual(len(self.rows), 75)
        self.assertTrue(
            all(row["typed_context_fields_consumed"] == "none; no context derivation function"
                for row in self.rows)
        )

    def test_role_provenance_and_context_derivation_remain_distinct(self):
        rows = build_role_audit()
        self.assertEqual(len(rows), 401)
        self.assertIn("legacy_emission_ordinal", rows[0])
        self.assertNotIn("fact_ordinal", rows[0])
        attached = [row for row in rows if row["fact_kind"] == "attached"]
        self.assertEqual(len(attached), 326)
        self.assertEqual(
            sum("fallback to main position" in row["direction_origin"] for row in attached),
            313,
        )
        self.assertEqual(
            sum(row["direction_origin"] == "model fact expansion literal" for row in attached),
            13,
        )
        explicit_complete = sum(not row["missing_required_roles"] for row in rows)
        candidate_complete = sum(row["candidate_signature_complete"] for row in rows)
        self.assertEqual((explicit_complete, candidate_complete), (22, 152))
        unmatched_is = [
            row for row in attached
            if row["relation"] == "is"
            and row["candidate_missing_required_roles"] == "measure"
        ]
        self.assertEqual(len(unmatched_is), 45)
        self.assertEqual(
            {key: sum(row["fact_expansion_origin"].endswith(f"({key})") for row in unmatched_is)
             for key in ("kind", "ref")},
            {"kind": 42, "ref": 3},
        )

    def test_candidate_fact_ordering_preserves_duplicates_and_array_order(self):
        repeated = {"rel": "is", "kind": "name", "measure": "same"}
        array_fact = {"rel": "is", "kind": "legs", "measure": ["first", "second"]}
        ordered = order_expanded_facts((repeated, array_fact, repeated))
        self.assertEqual(len(ordered), 3)
        self.assertEqual(Counter(canonical_fact_key(fact) for fact in ordered)[
            canonical_fact_key(repeated)
        ], 2)
        self.assertIn(array_fact["measure"], [fact["measure"] for fact in ordered])

    def test_legacy_attached_fact_order_is_not_json_key_order_invariant(self):
        corpus = json.loads((MODEL_DIR / "corpus.json").read_text(encoding="utf-8"))
        order_changed = 0
        for _index, (_source, line) in enumerate(corpus, start=1):
            timestamp, type_token, target, payload_text = line.split(" ", 3)
            payload = json.loads(payload_text)
            original, _, _ = encode(line)
            reordered_line = " ".join((
                timestamp,
                type_token,
                target,
                json.dumps(
                    reverse_object_keys(payload),
                    ensure_ascii=False,
                    separators=(",", ":"),
                ),
            ))
            reordered, _, _ = encode(reordered_line)
            self.assertEqual(original["code"], reordered["code"])
            self.assertEqual(original["phase"], reordered["phase"])
            self.assertEqual(original["main"], reordered["main"])
            original_facts = [canonical_fact_key(fact) for fact in original["facts"]]
            reordered_facts = [canonical_fact_key(fact) for fact in reordered["facts"]]
            self.assertEqual(Counter(original_facts), Counter(reordered_facts))
            # Candidate indexes stabilize if and only if list order is
            # semantically irrelevant; that condition remains unresolved.
            self.assertEqual(
                [canonical_fact_key(fact) for fact in order_expanded_facts(original["facts"])],
                [canonical_fact_key(fact) for fact in order_expanded_facts(reordered["facts"])],
            )
            order_changed += original_facts != reordered_facts
        self.assertEqual(order_changed, 73)

    def test_role_presence_audit_covers_all_model_facts_without_inference(self):
        rows = build_role_audit()
        self.assertEqual(len(rows), 401)
        self.assertEqual(
            {row["interpretation_status"] for row in rows},
            {"explicit presence plus one conditional candidate rule"},
        )
        counts = {}
        for row in rows:
            counts[row["relation"]] = counts.get(row["relation"], 0) + 1
        self.assertEqual(counts, {"is": 207, "may": 84, "in": 75, "to": 35})
        complete = {}
        for row in rows:
            if not row["missing_required_roles"]:
                complete[row["relation"]] = complete.get(row["relation"], 0) + 1
        self.assertEqual(complete, {"in": 6, "is": 1, "may": 2, "to": 13})
        inherited = sum(bool(row["inherited_candidate_roles"]) for row in rows)
        candidate_complete = sum(row["candidate_signature_complete"] for row in rows)
        markers = {}
        for row in rows:
            if row["inherited_candidate_roles"]:
                markers[row["attachment_marker"]] = markers.get(row["attachment_marker"], 0) + 1
        self.assertEqual(inherited, 175)
        self.assertEqual(candidate_complete, 152)
        self.assertEqual(markers, {"key": 174, "set": 1})

    def test_every_fact_has_source_path_or_explicit_absence_for_each_role(self):
        rows = build_role_audit()
        self.assertTrue(all(row["fact_expansion_origin"] for row in rows))
        self.assertTrue(all(row["direction_origin"] for row in rows))
        for row in rows:
            for column in ("subject_origin", "object_origin", "kind_origin", "measure_origin"):
                self.assertTrue(row[column] == "absent" or row[column].strip())
        self.assertTrue(any(row["subject_origin"].startswith("candidate only:") for row in rows))

    def test_lookup_methods_and_label_dependencies_are_audited(self):
        placements = {}
        for row in self.rows:
            placements[row["placement_method"]] = placements.get(row["placement_method"], 0) + 1
        self.assertEqual(placements, {"position": 65, "sensing": 10})
        self.assertEqual(sum(row["label_required_for_roundtrip"] for row in self.rows), 0)

    def test_main_position_coverage_spans_the_same_64_candidate_cells(self):
        rows = build_cell_coverage()
        self.assertEqual(len(rows), 64)
        self.assertEqual(len({row["cell_id"] for row in rows}), 64)
        self.assertEqual(sum(row["source_entry_count"] for row in rows), 75)
        self.assertTrue(all("not derived cell semantics" in row["evidence_class"] for row in rows))
        pay = next(row for row in rows if row["cell_id"] == "to.out.actual.instant")
        self.assertEqual(pay["source_entry_count"], 3)
        self.assertIn("PAY", pay["example_verbs"])

    def test_specific_main_position_cells_keep_source_signature_gaps_visible(self):
        rows = {row["cell_id"]: row for row in build_cell_coverage()}
        self.assertGreater(rows["in.into.actual.instant"]["source_entry_count"], 0)
        self.assertGreater(rows["in.into.actual.instant"]["explicit_main_signature_incomplete"], 0)
        self.assertGreater(rows["is.into.possible.instant"]["source_entry_count"], 0)
        self.assertIn("ESTIMATE", rows["is.into.possible.instant"]["example_verbs"])


if __name__ == "__main__":
    unittest.main()
