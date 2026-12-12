#!/usr/bin/env python3
"""Exercise X1 retry identity across a simulated external effect boundary.

No Stream verb is assigned: X1 is an owner-confirmed domain-contract gap.
The provider's durable idempotency/lookup behavior is modeled explicitly.
"""
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "external-effect-retry-001"
OUT.mkdir(exist_ok=True)


def digest(value):
    return "sha256:" + hashlib.sha256(
        (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()
    ).hexdigest()


def request_hash(request):
    return digest({"destination": request["destination"], "payload": request["payload"]})


class Provider:
    def __init__(self, *, lookup=True, idempotency=True):
        self.lookup_supported = lookup
        self.idempotency_supported = idempotency
        self.effects = {}
        self.apply_calls = 0

    def find(self, key):
        if not self.lookup_supported:
            return None
        return self.effects.get(key)

    def apply(self, key, request, payload_hash):
        self.apply_calls += 1
        old = self.effects.get(key)
        if old:
            if old["payload_hash"] == payload_hash:
                return old, "provider-replay" if self.idempotency_supported else "duplicate"
            return None, "provider-key-conflict"
        if not self.idempotency_supported and self.apply_calls > 1:
            return None, "provider-cannot-deduplicate"
        receipt = {"provider_ref": f"effect-{self.apply_calls}",
                   "request_key": key, "payload_hash": payload_hash}
        self.effects[key] = receipt
        return receipt, "applied"


class Service:
    def __init__(self, provider, records=None):
        self.provider = provider
        self.records = list(records or [])
        self.requests = {}
        for record in self.records:
            if record["kind"] == "request":
                self.requests[record["request_key"]] = {
                    "payload_hash": record["payload_hash"], "status": "pending"}
            elif record["kind"] == "completed":
                self.requests[record["request_key"]] = {
                    "payload_hash": record["payload_hash"], "status": "complete",
                    "receipt": record["data"]["receipt"]}

    def record(self, kind, key, payload_hash, data):
        row = {"coordinate": None, "phase": None, "kind": kind,
               "request_key": key, "payload_hash": payload_hash, "data": data}
        self.records.append(row)
        return row

    def submit(self, key, request, *, lose_ack=False):
        phash = request_hash(request)
        prior = self.requests.get(key)
        if prior and prior["payload_hash"] != phash:
            self.record("conflict", key, phash,
                        {"expected_payload_hash": prior["payload_hash"],
                         "outcome": "refused; external effect not called"})
            return "conflict", None
        if prior and prior["status"] == "complete":
            return "replay", prior["receipt"]
        if not prior:
            self.record("request", key, phash,
                        {"destination": request["destination"], "status": "pending"})
            self.requests[key] = {"payload_hash": phash, "status": "pending"}
            receipt, outcome = self.provider.apply(key, request, phash)
        else:
            # After a lost acknowledgement, reconcile before attempting again.
            receipt = self.provider.find(key)
            if receipt:
                outcome = "lookup-recovered"
            elif not self.provider.idempotency_supported:
                self.record("uncertain", key, phash,
                            {"outcome": "manual reconciliation required; do not reapply"})
                return "uncertain-manual", None
            else:
                receipt, outcome = self.provider.apply(key, request, phash)
        if not receipt:
            return outcome, None
        if lose_ack:
            return "ack-lost", None
        self.record("completed", key, phash, {"receipt": receipt})
        self.requests[key] = {"payload_hash": phash, "status": "complete", "receipt": receipt}
        return outcome, receipt


key = "publish:regional:artifact-v1"
request = {"destination": "site:regional", "payload": {"artifact": "sha256:artifact-1",
                                                              "edition": "edition:7"}}
provider = Provider(lookup=True, idempotency=True)
service = Service(provider)

# Provider applies once; the caller loses the reply before persisting receipt.
first, _ = service.submit(key, request, lose_ack=True)
before_reconcile = {"local_status": service.requests[key]["status"],
                    "provider_effect_count": len(provider.effects),
                    "local_completed_receipts": sum(r["kind"] == "completed" for r in service.records)}
assert first == "ack-lost"
assert before_reconcile == {"local_status": "pending", "provider_effect_count": 1,
                            "local_completed_receipts": 0}

# Simulate process restart from durable local records, then provider lookup.
restarted = Service(provider, service.records)
recovered, receipt = restarted.submit(key, request)
same_retry, same_receipt = restarted.submit(key, request)
conflict, _ = restarted.submit(key, {"destination": request["destination"],
                                     "payload": {"artifact": "sha256:artifact-2",
                                                 "edition": "edition:7"}})
wrong_destination, _ = restarted.submit(key, {"destination": "site:other",
                                              "payload": request["payload"]})
assert recovered == "lookup-recovered" and receipt == same_receipt
assert same_retry == "replay" and conflict == "conflict" and wrong_destination == "conflict"
assert len(provider.effects) == 1 and provider.apply_calls == 1
assert sum(r["kind"] == "completed" for r in restarted.records) == 1

# Provider with neither receipt lookup nor idempotency cannot safely be retried
# after the same uncertainty; service records the unresolved state and stops.
weak_provider = Provider(lookup=False, idempotency=False)
weak_service = Service(weak_provider)
weak_first, _ = weak_service.submit("publish:weak:1", request, lose_ack=True)
weak_recovery, _ = weak_service.submit("publish:weak:1", request)
assert weak_first == "ack-lost" and weak_recovery == "uncertain-manual"
assert len(weak_provider.effects) == 1 and weak_provider.apply_calls == 1

# Records are domain-protocol records; no position is inferred from SEND/ACK
# resemblance. Keep external effect and local acknowledgment states separate.
records = [
    {"timeline": "provider-applies", "external_effect_count": 1,
     "caller_receipt_persisted": False, "local_state": "pending"},
    *restarted.records,
    {"timeline": "weak-provider", "external_effect_count": 1,
     "local_state": "uncertain-manual", "coordinate": None},
]
results = {
    "experiment": "external-effect-retry-001",
    "status": "synthetic service/provider contract; no Stream verb position assigned",
    "checks": {
        "lost_ack_after_external_apply_is_observable_as_uncertain": first == "ack-lost",
        "restart_lookup_recovers_existing_receipt": recovered == "lookup-recovered",
        "reconciliation_does_not_reapply_effect": provider.apply_calls == 1,
        "identical_retry_returns_original_receipt": same_retry == "replay" and receipt == same_receipt,
        "changed_payload_same_key_refused": conflict == "conflict",
        "changed_destination_same_key_refused": wrong_destination == "conflict",
        "provider_without_lookup_or_idempotency_stops_for_manual_reconciliation": weak_recovery == "uncertain-manual",
        "weak_provider_effect_not_repeated": weak_provider.apply_calls == 1,
        "no_matrix_coordinate_assigned": all(r.get("coordinate") is None for r in records if "coordinate" in r),
    },
    "limits": [
        "single-threaded in-memory provider/service model",
        "does not prove atomic request persistence or concurrent check-and-append",
        "does not prove any real provider's receipt durability or key semantics",
        "exactly-once behavior depends on provider lookup or idempotency support",
    ],
}
assert all(results["checks"].values())
OUT.mkdir(exist_ok=True)
(OUT / "records.jsonl").write_text(
    "".join(json.dumps(row, sort_keys=True) + "\n" for row in records), encoding="utf-8")
(OUT / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
print(json.dumps(results, indent=2))
