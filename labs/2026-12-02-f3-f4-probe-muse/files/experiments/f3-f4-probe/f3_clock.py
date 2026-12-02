"""F3 probe: what breaks under each authority-clock option (d-020).

Each option is run against the Python reference reader (r2) in this lab's
working folder. The kernel carries one probe hook (time.clock /
time.max-delta); it is inert unless the log's policy names it.

Setup shared by every probe: the log opens at t=1,000,000, alice holds a
grant over book:ops (transfer, up to 50.00) valid until 1,000,100 -- a
100-second window. The question each probe answers is how that window dies.
"""
import sys
import tempfile
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "reader" / "python"))
from stream01b.logfile import LogFile  # noqa: E402

OWN = "actor:owner"
ALICE = "actor:alice"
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


def setup(tmp, policy=None, t0=1_000_000):
    Path(tmp).mkdir(parents=True, exist_ok=True)
    log = LogFile(Path(tmp) / "t.log")
    log.init(OWN, log_name="log:t", t0=t0, policy=policy)
    log.append([to("outside:EUR", "book:ops", "500.00")])
    log.append([may(ALICE, "log:t", ["record"])])
    log.append([may(ALICE, "book:ops", [14], m="50.00", valid={"until": 1_000_100})])
    return log


def state(log):
    r, _ = log.reader()
    return r


def alice_act(log, **kw):
    res = log.append([to("book:ops", "book:alice", "10.00", rec=ALICE, **kw)])
    return res[0]


def check(label, cond, detail=""):
    print(f"  {'ok  ' if cond else 'FAIL'} {label} {detail}")
    assert cond, label


def probe_c_as_built(tmp):
    """Option (c): leave it -- validity windows trust the recorder's clock."""
    print("F3-1  option (c), as built: deltas move the clock, anchors free")
    log = setup(tmp)
    r = alice_act(log)
    check("alice acts while the window is live", r.accepted, f"(pos {r.pos})")
    r = state(log)
    check("clock starts at 1,000,000", str(r.time) == "1000000", f"(time {r.time})")
    # One accepted entry with a large delta expires the window.
    res = log.append([to("book:ops", "book:acme", "1.00", delta=200)])
    check("an entry with delta=200 is accepted", res[0].accepted)
    r = state(log)
    check("the clock moved to 1,000,200", str(r.time) == "1000200", f"(time {r.time})")
    r = alice_act(log)
    check("alice is now refused 705 (window expired)", not r.accepted and r.code == 705,
          f"(got {r.code})")
    # The largest single jump: the 14-bit delta caps at 16,383 seconds.
    log2 = setup(tmp + "2")
    res = log2.append([to("book:ops", "book:acme", "1.00", delta=16383)])
    check("delta=16383 is accepted", res[0].accepted)
    r = state(log2)
    check("one entry jumps ~4.5 hours", str(r.time) == "1016383", f"(time {r.time})")
    res = log2.append([to("book:ops", "book:acme", "1.00", delta=16384)])
    check("delta=16384 is refused 302 (14-bit cap)", not res[0].accepted and res[0].code == 302,
          f"(got {res[0].code})")
    # The same expiry through one anchor line.
    log3 = setup(tmp + "3")
    log3.anchor(2_000_000)
    r = alice_act(log3)
    check("one anchor to 2,000,000 expires the window", not r.accepted and r.code == 705,
          f"(got {r.code})")


def probe_a_anchors_only(tmp):
    """Option (a): time for authority comes only from time anchors."""
    print("F3-2  option (a): anchors only -- deltas order entries, never move the clock")
    log = setup(tmp, policy={"time.clock": "anchors"})
    res = log.append([to("book:ops", "book:acme", "1.00", delta=200)])
    check("an entry with delta=200 is accepted", res[0].accepted)
    r = state(log)
    check("the clock did not move", str(r.time) == "1000000", f"(time {r.time})")
    r = alice_act(log)
    check("alice's window is still live", r.accepted, f"(got {r.code})")
    # The dead zone: with no anchor at all, a windowed grant is dead from birth.
    log2 = setup(tmp + "2", policy={"time.clock": "anchors"}, t0=None)
    r = alice_act(log2)
    check("no anchor: alice's windowed grant is refused 705 from birth",
          not r.accepted and r.code == 705, f"(got {r.code})")
    log2.anchor(1_000_000)
    r = alice_act(log2)
    check("one anchor makes the grant live", r.accepted, f"(got {r.code})")
    # Anchors still jump without bound, and name no recorder: the framing
    # line carries no `rec` and the reader applies no authority check to it.
    # Mallory holds only "record" on the log; the anchor he appends moves
    # the clock anyway.
    log2.anchor(2_000_000)
    r = alice_act(log2)
    check("one anchor to 2,000,000 expires the window", not r.accepted and r.code == 705,
          f"(got {r.code})")
    log3 = setup(tmp + "3", policy={"time.clock": "anchors"})
    log3.append([may(MALLORY, "log:t", ["record"])])
    log3.anchor(2_000_000)  # the line names no recorder; the reader checks none
    r = state(log3)
    check("an anchor from a low-privilege recorder moves the clock",
          str(r.time) == "2000000", f"(time {r.time})")


def probe_b_bounded(tmp):
    """Option (b): bound each delta by a policy maximum, refuse beyond it."""
    print("F3-3  option (b): max-delta 60 -- a rate limit, not a fix")
    log = setup(tmp, policy={"time.clock": "bounded", "time.max-delta": 60})
    res = log.append([to("book:ops", "book:acme", "1.00", delta=200)])
    check("delta=200 is refused 204", not res[0].accepted and res[0].code == 204,
          f"(got {res[0].code})")
    res = log.append([to("book:ops", "book:acme", "1.00", delta=60)])
    check("delta=60 is accepted", res[0].accepted)
    res = log.append([to("book:ops", "book:acme", "1.00", delta=60)])
    check("a second delta=60 is accepted", res[0].accepted)
    r = state(log)
    check("two 60s entries moved the clock to 1,000,120", str(r.time) == "1000120",
          f"(time {r.time})")
    r = alice_act(log)
    check("alice is refused 705 after two entries, not one", not r.accepted and r.code == 705,
          f"(got {r.code})")
    # The bound covers deltas only: an anchor still expires it in one line.
    log2 = setup(tmp + "2", policy={"time.clock": "bounded", "time.max-delta": 60})
    log2.anchor(2_000_000)
    r = alice_act(log2)
    check("one anchor still expires the window under the bound",
          not r.accepted and r.code == 705, f"(got {r.code})")


def main():
    with tempfile.TemporaryDirectory() as tmp:
        probe_c_as_built(tmp + "/c")
        probe_a_anchors_only(tmp + "/a")
        probe_b_bounded(tmp + "/b")
    print("F3: all probes passed")


if __name__ == "__main__":
    main()
