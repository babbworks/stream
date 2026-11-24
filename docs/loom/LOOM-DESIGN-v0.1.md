# Loom

Design draft v0.1, 2026-11-24. A snapshot of the working document at
https://claude.ai/artifact/5q1e769sHCn8h1G3LPQmL7 (revision 9). The working
document is where the design is edited; this file changes only at milestones.

Loom is a small language for building applications on a STREAM log: its screens, forms, rules and automations, and the vocabulary they use. It is written by operators and domain people, such as a workshop lead or an ops lead, not only by developers. A Loom program compiles to a pack, so adopting an application is one BIND entry, and the application's definition lives in the same log as the work it shows.

The name comes from the Jacquard loom, whose punched cards inspired Babbage's engine. A loom weaves cloth from threads; Loom weaves screens from one log.

This is a design draft. Nothing here is built yet. Examples use two domains: an agent operator, matching the working Now screen in `babbworks/stream`, and a workshop.

## Principles

Every rule below follows from STREAM's kernel: the log is the only authority, and everything else is a function of it.

1. **One effect.** A Loom program changes the world in one way only: it submits an entry. A button, a form, a rule's verdict and an automation's reaction are all entries, accepted or refused by the log.
2. **Views are pure.** A view reads the log up to an address and nothing else: no clock, no randomness, no network. The same log gives the same screen, on any device.
3. **The phase decides the control.** The author names a verb; Loom picks the control. An instant is a button, a begin and its end are a toggle, and a sample is a live reading.
4. **Units are types.** Every quantity has a unit from the Register. Joules plus CPU-seconds does not compile. A price is the only bridge from a physical quantity to money, and it is always named.
5. **Values carry how they are known.** Measured, estimated (`~`) or derived: the marking travels with the value through arithmetic and onto the screen.
6. **Authority shapes the interface.** An act is shown only to viewers the log would accept it from. No screen ever offers what the log would refuse.
7. **Time is an address.** Any screen can be shown as of any position in the log. "Now" is just the latest address.
8. **Words are local, codes are universal.** Labels come from the Register in the viewer's language. The entries underneath use the 64 shared verbs.
9. **Nothing is fixed silently.** A rule either refuses an entry, which is journaled, or flags it, which shows in Attention. It never rewrites history.

## The constructs

Loom has six constructs. Each compiles to declarations in a pack, and each maps onto one part of STREAM.

| Construct | What it does | Compiles to | Part of STREAM |
| --- | --- | --- | --- |
| `kind`, `unit`, `profile` | Declares vocabulary: things, units, local dialects of verbs | CREATE entries | Register, Codebook |
| `view` | Computes something from the log | A view declaration with its inputs and method hash | Views |
| `rule` | Judges an entry when it is submitted | A rule declaration: refuse or flag | Validation |
| `act` | Defines a form for one verb | A form declaration bound to a verb and phase | Entries |
| `screen` | Arranges views and acts | A screen declaration | Interface |
| `when` | Reacts to entries by proposing or submitting an act | An automation declaration and its actor | TRIGGER, AUTOMATE |

**Vocabulary.** Declares what exists and how it is measured. A kind lists its fields; a profile narrows verbs for a domain.

```
unit pc   "pieces"  conserved  dimension count
kind machine { name: text, rate: J per s, pool: pool }
kind part    { name: text, spec: length mm ± 0.05 }
profile W "workshop" verbs ATTEND, START, FINISH, MEASURE, INSPECT  pairs by run
```

**View.** A pure function of the log. It names what it reads, so a log that lacks those entries shows the view as unavailable rather than wrong.

```
view scrap_rate(m: machine) : ratio reads FINISH, INSPECT =
  count(INSPECT where object.machine = m and result = "scrap")
    / count(FINISH where machine = m)
```

**Rule.** Checks an entry when it is submitted. Each rule says whether a failure refuses the entry or flags it. Flag is the default, so a rule written later never blocks history.

```
rule spend_needs_approval on PAY
  when total(legs, USD) > 500 USD
  require basis is an AGREE by role "approver"
  else refuse "spend over 500 USD needs an approval"
```

**Act.** A form for one verb. Its fields come from the verb's payload layout; Loom only says what to prefill and how to label it. The phase decides the control.

```
act punch_in = ATTEND( machine {
  actor  default viewer
  label  "Clock in"
}
```

**Screen.** Arranges views and acts. A list over a view gives each row its own acts.

```
screen Floor {
  list machines as m { show m.name, running_on(m), scrap_rate(m)   act punch_in(m) }
}
```

**Automation.** Reacts to entries. By default it proposes an act for a person to confirm. With a grant, a named automation actor submits it, and the entry cites the rule that fired as its basis.

```
when MEASURE* meter where q > spec.max
  propose ALERT(meter.machine) { note: "over specification" }
```

## Type rules

Loom's types are STREAM's own ideas, checked before a pack is adopted rather than discovered on a screen.

**Quantities.** A quantity is a decimal with a unit. Units with the same dimension convert exactly, using the `equals` the Register declares (1 kWh = 3,600,000 J). Units of different dimensions never mix.

```
use.J + use.xs              -- error: energy + cpu-time
use.J + 2 kWh               -- ok: 7,200,000 J added exactly
use.J * price(t1, J, USD)   -- ok: money, and the result names tariff t1
```

**Conversion is not pricing.** Converting kWh to J is a fact about units. Turning J into USD needs a declared price, which belongs to a frame, so a priced value always records which price it used. A screen can show the same energy under two tariffs side by side; the log is unchanged.

**How a value is known.** Every value is measured, estimated or derived. Combining them gives the weakest: measured plus estimated is estimated. A screen shows estimates with `~` unless the author asks otherwise.

| Left | Right | Result |
| --- | --- | --- |
| measured | measured | measured |
| measured | estimated | estimated |
| any | derived by a view | derived, citing the view |

**Conserved or not.** Only conserved units can be summed across acts. Wall time (`s`) is not conserved, so `sum(children.wall)` is an error; Loom offers `envelope` and `parallelism` instead.

**Addresses and time.** `at(addr)` shows any view as of a log position. Comparing occurrence times is allowed; treating them as an order is not. Order is the address.

**Authority.** Every act has a type that includes who may submit it, computed from the grants in force. A screen that shows an act to viewers who could never submit it is a compile warning. At run time, the act is hidden for that viewer.

**Profiles.** Verbs outside the adopted profiles are an error inside that profile's screens, so a workshop screen cannot offer PAY unless its pack says so.

## Example: the agent operator's Now screen

The Now screen running in `babbworks/stream/web` takes about 600 lines of JavaScript. In Loom it is about 30 lines, because forms, dry-run checks, receipts, retries and sequence numbers come from the kernel.

```
pack ops-console@1 uses agent-ops@1, si-units@1

view running = spans(R) where open, nested by parent

view so_far(s: span) : use =
  sum(children(s, closed).use) + meter(s.pool).since(s.begin)

view live(m: meter) : series J = samples(m) last 32, gaps shown

view attention = refusals ++ gaps ++ pairing_anomalies

act end(s: span) = s.verb ) s.object {
  run   s.run
  pool  s.pool
  use   prefill so_far(s), editable, estimate allowed
}

screen Now {
  header   log, as_of, seal_state                act SEAL, VERIFY
  list running as s {
    show   s.title, s.actor, elapsed(s), so_far(s)
    act    end(s)                                   -- ")" phase: an End button
  }
  palette R { QUERY, ACT, DEFER, FINISH, NOTE, ESTIMATE, PAY, AMEND }
  panel   live(meter:pdu-4)
  panel   attention
  panel   recent(14) as lines
}
```

What Loom supplies without being asked:

- **The End form's fields** come from the verb's payload layout in `agent-ops@1`. The author only says what to prefill.
- **`so_far` is marked estimated** wherever a child's use was estimated, because estimates propagate.
- **The palette shows only acts the viewer may submit.** As the operator, QUERY and ACT for the agent disappear, rather than being refused after the fact.
- **`elapsed(s)` is the only clock.** It is a display function, not a view, so views stay pure and the screen still updates every second.
- **Any screen can be shown as of an address,** so "Now at 1:19" is the same program run over a shorter log.

## Example: a workshop

A small machine shop with three lathes, operators who clock on and off machines, parts cut to specification, scrap, and energy from a meter per machine. The whole application, vocabulary included, is one pack.

```
pack workshop@1 uses si-units@1

-- vocabulary
unit pc "pieces" conserved dimension count
kind machine  { name: text, meter: meter, pool: pool }
kind job      { part: part, qty: pc, due: date }
kind part     { name: text, length: mm, tol: mm }
profile W "workshop" verbs ATTEND, START, FINISH, MEASURE, INSPECT, ALERT  pairs by run

-- views
view on_machine(m: machine) = spans(ATTEND) where open and object = m
view made(j: job) : pc = sum(FINISH where object = j, q)
view scrap(m: machine) : pc = count(INSPECT where machine = m and result = "scrap")
view energy_per_good(m: machine) : J per pc =
  sum(use.J where pool = m.pool) / (made_on(m) - scrap(m))
view operator_hours(a: actor) : h = capacity(a).drawn      -- overlap flagged, never split

-- acts
act clock_on(m: machine)  = ATTEND( m { label "Clock on" }
act clock_off(m: machine) = ATTEND) m { label "Clock off" }
act start(j: job, m: machine) = START( j { machine m }
act finish(j: job) = FINISH) j { q prefill 1 pc, label "Part done" }
act inspect(j: job) = INSPECT j { length: mm, result: choose "good" | "scrap" }

-- rules
rule one_machine_at_a_time on ATTEND(
  when on_machine(any).actor contains entry.actor
  else flag "already clocked on to another machine"

rule within_tolerance on INSPECT
  when abs(entry.length - entry.object.part.length) > entry.object.part.tol
  require entry.result = "scrap"
  else refuse "out of tolerance but not marked scrap"

-- automation
when INSPECT where result = "scrap" and scrap(entry.machine) >= 3 within shift
  propose ALERT(entry.machine) { note: "three scrapped parts this shift" }

-- screens
screen Floor {
  list machines as m {
    show  m.name, on_machine(m).actor, energy_per_good(m), scrap(m)
    act   clock_on(m), clock_off(m)
  }
  palette W { START, FINISH, INSPECT }
  panel attention
}

screen Job(j: job) {
  show  j.part.name, made(j) of j.qty, due: j.due
  act   finish(j), inspect(j)
}
```

The three kinds of judgement behave differently:

- **Clocking on to a second machine is flagged, not refused.** The punch is a fact; whether the hours split is decided later, as agreed for overlapping capacity.
- **An out-of-tolerance part marked good is refused.** The refusal is journaled, and a retry gets the same answer.
- **Three scrapped parts propose an alert.** A person confirms it. With a grant to `automation:scrap-watch`, the alert is submitted directly, citing the rule as its basis.

`energy_per_good` divides by good parts only, so scrap shows up as energy cost without anyone recording it twice.

## How Loom runs

A Loom program never touches the log directly. It is checked and compiled into a pack, adopted with one BIND, and from then on it only reads views and submits entries.

```
Loom program ──▶ Check, compile ──▶ Pack ──────────────▶ BIND
text, by          units,             hashed               preview,
operators         authority          declarations         then adopt
                                                             │
                                                             ▼
Submit entry ◀── Viewer ◀───────── Shell ◀──── views ──── Log
rules: refuse     sees only          runs views,          the only
or flag           allowed acts       draws screens        authority
     │                                                       ▲
     └──── accepted, refused or flagged: every answer is journaled
```

1. **Check.** The compiler checks units, profiles, view inputs and authority before anything is adopted. A unit error or a verb outside the profile stops compilation.
2. **Compile to a pack.** Every construct becomes a declaration. The pack's hash is the application's identity, so two logs running the same hash run the same software.
3. **Adopt.** BIND needs an admin grant. Before it, a preview lists every new kind, rule, automation and act, and any conflict with packs already in force refuses adoption.
4. **Run.** A generic shell, the successor to today's `web/` page, reads the screen declarations and draws them. It holds no state: it runs views over the log and redraws.
5. **Act.** A viewer's act becomes one entry. The log runs the kernel's checks and the pack's rules, then accepts, refuses or flags it, and every answer is journaled.
6. **Escape hatch.** Where the language cannot express a view, a view can name a WebAssembly module by hash, run with no imports, as the kernel's view rules already require.

The shell is the same for every pack, so a farm, a workshop and an agent fleet run on one program with different packs.

## Open decisions

Each has a recommended default, so a first version can proceed.

| Decision | Recommendation | Why |
| --- | --- | --- |
| Where do rules run? | **In the log, at submission,** compiled to the same check the kernel's dry run uses | A rule that only a screen enforces can be bypassed by any other writer. |
| Can a rule refuse entries from before it was adopted? | **No.** Rules judge entries submitted after their BIND; older entries are only flagged by a view | History is never made invalid after the fact. |
| Is Loom a separate syntax, or a spelling of entries? | **Separate syntax,** compiled to entries, and printable back from them | Domain people read `act clock_on(m)` more easily than canonical JSON; the pack stays the authority. |
| How much general programming? | **None at first:** expressions, filters, sums, counts and pairing only, with a WebAssembly view as the escape hatch | A small language can be checked completely before adoption, and agents can write it safely. |
| Who may adopt a Loom pack? | **Anyone with an admin grant,** with a preview showing every rule, automation and new act it adds | Adopting software changes what the log accepts; it should be seen first. |
| How do automations get authority? | **A grant to a named automation actor,** revocable like any other | Every automatic entry has a recorder and can be traced to its rule. |
| Labels in several languages? | **Yes, in the Register,** keyed by verb code and object kind | Words are local, codes universal (INT-3). |
| What happens when a pack changes? | **A new version, adopted by BIND;** earlier entries are read under the version in force at their position | The same rule as the kernel: meaning is relative to the frame. |
| A visual editor? | **Later,** on the 8×8 palette, writing the same text | Text first keeps one source of truth. |
