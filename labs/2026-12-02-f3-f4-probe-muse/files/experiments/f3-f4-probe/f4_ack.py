"""F4 probe: what does an other-side acknowledgement look like (d-021)?

The question: an authorised other-side line posts again -- is it an
acknowledgement (posts nothing), or a second act? This probe reproduces
the double-post, then tries three acknowledgement forms plus the
idempotent re-post option (d-021c).

The kernel carries two probe hooks (the "acknowledges" evidence kind and
the idempotent other-side check); both are inert unless a log uses them.
"""
import sys
import tempfile
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "reader" / "python"))
from stream01b.logfile import LogFile  # noqa: E402

OWN = "actor:owner"
ACME = "actor:acme"
MALLORY = "actor:mallory"


def to(s, o, m, **kw):
    f = {"R": "to", "D": 0, "M": 0, "phase": "instant", "rec": OWN,
         "s": s, "o": o, "k": "EUR", "m": m}
    f.update(kw)
    return f


def may(holder, over, actions, **kw):
    f = {"R": "may", "D": 0, "M": 0, "phase": "instant", "rec": OWN,
         "s": holder, "o": over, "k": actions}
    f.update(kw)
    return f


def isf(s, o, m, **kw):
    f = {"R": "is", "D": 0, "M": 0, "phase": "instant", "rec": OWN,
         "s": s, "o": o, "m": m}
    f.update(kw)
    return f


def setup(tmp, pull=True):
    Path(tmp).mkdir(parents=True, exist_ok=True)
    log = LogFile(Path(tmp) / "t.log")
    log.init(OWN, log_name="log:t", t0=1_000_000)
    log.append([to("outside:EUR", "book:ops", "500.00")])
    log.append([may(ACME, "log:t", ["record"])])
    if pull:
        log.append([may(ACME, "book:ops", ["pull"])])
    return log


def balances(log, part="auth"):
    r, _ = log.reader()
    return r.balances(part)


def check(label, cond, detail=""):
    print(f"  {'ok  ' if cond else 'FAIL'} {label} {detail}")
    assert cond, label


def probe_double_post(tmp):
    """F4-1: reproduce the double-post (HARDENING.md)."""
    print("F4-1  reproduce: one logical transfer, posted twice")
    log = setup(tmp)
    res = log.append([to("book:ops", "book:acme", "10.00")])
    x = res[0].pos
    check("owner moves 10.00", res[0].accepted, f"(pos {x})")
    b = balances(log)
    check("ops 490, acme 10 after the transfer",
          b.get("book:ops/EUR") == Decimal("490") and b.get("book:acme/EUR") == Decimal("10"),
          f"({b})")
    res = log.append([to("book:ops", "book:acme", "10.00", rec=ACME, cites=x)])
    check("acme's other-side line is accepted", res[0].accepted, f"(got {res[0].code})")
    check("its link is 'other side'", res[0].link == "other side", f"(link {res[0].link})")
    b = balances(log)
    check("ops 480, acme 20 after ONE logical transfer",
          b.get("book:ops/EUR") == Decimal("480") and b.get("book:acme/EUR") == Decimal("20"),
          f"({b})")


def probe_report_form(tmp):
    """F4-2: the counterparty reports instead of posting (F=1)."""
    print("F4-2  form 1: a report (F=1) -- the acknowledgement lives in obs, not auth")
    log = setup(tmp)
    res = log.append([to("book:ops", "book:acme", "10.00")])
    check("owner moves 10.00", res[0].accepted)
    res = log.append([to("book:ops", "book:acme", "10.00", rec=ACME, src="bank")])
    check("acme's report is accepted", res[0].accepted, f"(got {res[0].code})")
    b = balances(log, "auth")
    check("auth books unchanged: ops 490, acme 10",
          b.get("book:ops/EUR") == Decimal("490") and b.get("book:acme/EUR") == Decimal("10"),
          f"({b})")
    bo = balances(log, "obs")
    check("obs books show the report as an observation: ops -10, acme 10",
          bo.get("book:ops/EUR") == Decimal("-10") and bo.get("book:acme/EUR") == Decimal("10"),
          f"({bo})")
    # The trap: recording that report into auth moves the books again.
    rep = res[0].pos
    res = log.append([to("book:ops", "book:acme", "10.00", ev={"records": [rep]})])
    check("recording the report into auth is accepted", res[0].accepted, f"(got {res[0].code})")
    b = balances(log, "auth")
    check("auth now reads ops 480, acme 20 -- the report was double-posted",
          b.get("book:ops/EUR") == Decimal("480") and b.get("book:acme/EUR") == Decimal("20"),
          f"({b})")
    res = log.append([to("book:ops", "book:acme", "10.00", ev={"records": [rep]})])
    check("recording the same report twice is refused 611",
          not res[0].accepted and res[0].code == 611, f"(got {res[0].code})")


def probe_framing_form(tmp):
    """F4-3: the acknowledgement as a framing line."""
    print("F4-3  form 2: a framing line -- posts nothing, and leaves no state")
    log = setup(tmp)
    res = log.append([to("book:ops", "book:acme", "10.00")])
    x = res[0].pos
    log.path.write_text(log.path.read_text() + f"STREAM/1 ack pos={x} by={ACME}\n")
    r, _ = log.reader()  # the log still reads: the unknown kind is traced, not refused
    b = r.balances("auth")
    check("auth books unchanged after the ack line",
          b.get("book:ops/EUR") == Decimal("490") and b.get("book:acme/EUR") == Decimal("10"),
          f"({b})")
    check("the ack leaves no entry in the fold (no pos, no item)",
          x == max(r.items), f"(last item pos {max(r.items)})")
    check("the ack line is in the file",
          any(l.startswith("STREAM/1 ack") for l in log.lines()))


def probe_evidence_form(tmp):
    """F4-4: the acknowledgement as a new evidence kind (probe hook)."""
    print("F4-4  form 3: ev acknowledges -- posts nothing, is recorded once")
    log = setup(tmp)
    res = log.append([to("book:ops", "book:acme", "10.00")])
    x = res[0].pos
    ack = {"R": "is", "D": 0, "M": 0, "phase": "instant", "rec": ACME,
           "s": "thing:receipt-1", "o": "thing:acknowledged", "m": "true",
           "ev": {"acknowledges": [x]}}
    res = log.append([ack])
    check("acme's acknowledgement is accepted", res[0].accepted, f"(got {res[0].code})")
    b = balances(log, "auth")
    check("auth books unchanged: ops 490, acme 10",
          b.get("book:ops/EUR") == Decimal("490") and b.get("book:acme/EUR") == Decimal("10"),
          f"({b})")
    r, _ = log.reader()
    check("the acknowledgement is an item in the fold (a fact about a thing)",
          any(i.body.get("ev", {}).get("acknowledges") == [x] for i in r.items.values()))
    res = log.append([dict(ack, s="thing:receipt-2")])
    check("a second ack of the same entry is refused 611",
          not res[0].accepted and res[0].code == 611, f"(got {res[0].code})")
    log.append([may(MALLORY, "log:t", ["record"])])
    res = log.append([dict(ack, s="thing:receipt-3", rec=MALLORY)])
    check("a non-party's ack is refused 610",
          not res[0].accepted and res[0].code == 610, f"(got {res[0].code})")


def probe_idempotent(tmp):
    """F4-5: idempotent re-post (d-021c) -- the cap, not a fix."""
    print("F4-5  option (c): idempotent re-post -- the first still double-posts")
    log = setup(tmp)
    res = log.append([to("book:ops", "book:acme", "10.00")])
    x = res[0].pos
    res = log.append([to("book:ops", "book:acme", "10.00", rec=ACME, cites=x)])
    check("the first other-side line posts", res[0].accepted)
    b = balances(log)
    check("ops 480, acme 20 after the first re-post",
          b.get("book:ops/EUR") == Decimal("480") and b.get("book:acme/EUR") == Decimal("20"),
          f"({b})")
    res = log.append([to("book:ops", "book:acme", "10.00", rec=ACME, cites=x)])
    check("a second identical other-side line is refused 611",
          not res[0].accepted and res[0].code == 611, f"(got {res[0].code})")
    b = balances(log)
    check("the books did not move again",
          b.get("book:ops/EUR") == Decimal("480") and b.get("book:acme/EUR") == Decimal("20"),
          f"({b})")
    res = log.append([to("book:ops", "book:acme", "5.00", rec=ACME, cites=x)])
    check("a different amount is accepted -- the continuation rule checks s/o/k, not m",
          res[0].accepted, f"(got {res[0].code})")
    b = balances(log)
    check("it posts 5.00 more: ops 475, acme 25 (dedup is by exact legs only)",
          b.get("book:ops/EUR") == Decimal("475") and b.get("book:acme/EUR") == Decimal("25"),
          f"({b})")


def main():
    with tempfile.TemporaryDirectory() as tmp:
        probe_double_post(tmp + "/d")
        probe_report_form(tmp + "/r")
        probe_framing_form(tmp + "/f")
        probe_evidence_form(tmp + "/e")
        probe_idempotent(tmp + "/i")
    print("F4: all probes passed")


if __name__ == "__main__":
    main()
