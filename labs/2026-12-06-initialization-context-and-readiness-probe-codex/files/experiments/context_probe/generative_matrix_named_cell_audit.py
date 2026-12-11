"""Join review 19's named cells to base-coordinate and operator evidence."""

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PAIR_COVERAGE = ROOT / "experiments/context_probe/o_coordinate_pair_denominators.csv"
OUTPUT = ROOT / "experiments/context_probe/generative_matrix_named_cells.csv"
RELATIONS = ("in", "is", "may", "to")

EXAMPLES = (
    ("00", "OPEN", "Identify opened segment or boundary, interval rules and recorder authority.", "Candidate IN cell; signature and occurrence policy still required."),
    ("0C", "GRANT", "Issuer, grantee, action, scope, identity evidence and root path.", "Candidate MAY cell; bounded authority evidence is required."),
    ("12", "PROPOSE", "Proposed content, author and adoption link; no immediate activation.", "Candidate possible IS cell; proposal/activation lifecycle is outside the current narrow IS probe."),
    ("2E", "DRAW", "Machine endpoints, quantity/unit and measurement/accounting boundary.", "Missing from archived O base-pair witness set; may fit strict TO only if it is an exact typed conserved posting."),
    ("4F", "SEND", "Message/artifact identity, recipients, copy/delivery semantics and receipt policy.", "Missing from archived O base-pair witness set; representation transfer is not established by strict paired-quantity TO."),
    ("5E", "QUERY", "Requested information, intended respondent and fulfillment condition; the question was actually sent.", "Missing from archived O base-pair witness set; possible information request is not established by strict paired-quantity TO."),
    ("6F", "PAY", "Payer/payee, amount/unit, instrument and settlement evidence.", "Candidate actual TO; exact endpoints/quantity and settlement contract still required."),
    ("7E", "INVOICE", "Claimed obligation, counterparty and due terms; separate issuance from future payment.", "Candidate possible TO in review 19; obligation status and actual issuance require separate typed facts or an explicit compound contract."),
    ("7F", "QUOTE", "Offered resource/service, conditions and acceptance; the quote document is already actual.", "Candidate possible TO in review 19; distinguish actual quote record from possible fulfillment."),
)


def decode(hex_code: str) -> dict[str, str]:
    value = int(hex_code, 16)
    rel_index = (value >> 1) & 3
    return {
        "coordinate": str(value),
        "F": str((value >> 6) & 1), "S": str((value >> 5) & 1),
        "M": str((value >> 4) & 1), "O": str((value >> 3) & 1),
        "R": RELATIONS[rel_index], "D": str(value & 1),
    }


def main() -> None:
    with PAIR_COVERAGE.open(newline="", encoding="utf-8") as handle:
        coverage = {row["pair_id"]: row for row in csv.DictReader(handle)}
    fields = (
        "hex_coordinate", "source_label", "coordinate_decimal", "F", "S",
        "M", "O", "R", "D", "base_pair_id", "archive_base_pair_coverage",
        "evidence_grade", "required_contract_or_limit",
    )
    output = []
    for hex_code, label, required, fit in EXAMPLES:
        axes = decode(hex_code)
        pair_id = f"F{axes['F']}S{axes['S']}M{axes['M']}-{axes['R']}-D{axes['D']}"
        if pair_id not in coverage:
            raise ValueError(f"coordinate {hex_code} does not map to a known base pair")
        output.append({
            "hex_coordinate": hex_code, "source_label": label,
            "coordinate_decimal": axes.pop("coordinate"), **axes,
            "base_pair_id": pair_id,
            "archive_base_pair_coverage": coverage[pair_id]["archived_coverage"],
            "evidence_grade": "textual candidate interpretation in review 19 §8; not a typed or executed witness",
            "required_contract_or_limit": f"{fit} Additional obligations stated in §8: {required}",
        })
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(output)
    print(f"mapped {len(output)} named examples; "
          f"{sum(row['archive_base_pair_coverage'] == 'no_archived_candidate_witness' for row in output)} "
          "map to base pairs with no archived O-profile witness")


if __name__ == "__main__":
    main()
