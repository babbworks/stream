# Genesis initial-quantity and first-TO dependency analysis

## Question

Can the archived Genesis/first-kind directions be made into one prefix-valid typed accounting sequence without assuming a unit identity, book balance, or minting rule that the sources do not provide?

## Cross-source result

`experiments/context_probe/genesis_initial_quantity_contracts.csv` compares five source models. Their differences concern both *when* the first quantity exists and *what sort of identity* `cross` denotes:

- Owner direction 004 explicitly separates Kind from Unit: a kind named `unit` can classify a unit such as `cross`. It says whether that unit is a member of kind `unit` or a primitive-description remains open.
- Later direction 006 says the first activation starts from one unit of kind `kind`, and its author-interpreted consequence says `cross` is itself a kind under kind `kind` and the root book holds one unit of it. The note explicitly leaves open whether this interpretation is the owner's intended meaning.
- Workshop answer 001 says the mark creates quantity 1 and the first TO places it from Genesis into a book, after the initial IS definitions.
- Workshop answer 002 (explicitly not adopted) says the root book already holds 1 unit:cross at Genesis and the first TO moves that balance out. This reverses the first TO's role compared with answer 001.
- Plan 12 separates seed knowledge K from state S and initializes S with Genesis under completed K, but its listed Genesis fields contain no quantity/unit. Its strict TO operator transfers a typed exact amount between accounts with paired, balanced postings.

These are not just alternate wordings. The identity may be a Kind object, a Unit object, or both; and the quantity may be created/held at Genesis or first placed/moved by TO. None is fully specified as a typed, prefix-effective transcript.

## Necessary transition constraint

Under plan 12's proposed TO contract, an ordinary TO applies balanced postings; it cannot create net quantity from an empty state. Therefore a first quantity requires at least one explicit source of nonzero balance: a Genesis/seed initial condition, an authorized mint/source constructor, or a prior balanced movement from an already initialized source. The first-TO-as-placement account cannot stand alone without naming that source and its typed balance. If Genesis already owns the quantity, its kind/unit identity and root-book key must be valid at the Genesis prefix or the contract must explicitly permit a bootstrap reference/constructor.

The plan's K/S split means this is not automatically a logical cycle: the seed could supply a meta-sort or primitive unit identity while the Register later activates a domain definition. But no reviewed source specifies which names and operations belong to seed K versus domain Register S for `kind`, `unit`, or `cross`, nor whether a later IS can justify an earlier Genesis field. Thus a cycle is **conditional**, not proved: it arises if Genesis balance requires an active Register definition of `cross`, while the first post-Genesis IS is the only way to activate that definition and no forward-reference rule exists.

## Conservation argument for the first balance

For a fixed unit `u`, let `b_n` be the vector of balances over internal accounts after prefix `n`. A plan-12 internal TO of exact amount `q` from account `i` to account `j` has

```text
b_(n+1) = b_n - q e_i + q e_j
1^T b_(n+1) = 1^T b_n - q + q = 1^T b_n
```

By induction, if all internal balances of `u` start at zero, every sequence of internal TOs preserves total zero. It cannot reach a state whose nonnegative internal balances total one unit. A transfer may place an already-existing unit in the root book, but some source account must hold that unit first. A negative source balance can offset a positive root balance while preserving total zero, but that models an explicit credit/liability condition, not creation from an empty state.

An external source/sink or mint can change the total over the internal-account boundary only if the model records that boundary-crossing effect and its evidence/policy. Adding the outside account to the accounting boundary restores the same paired-transfer equation; its initial balance or creation rule must then be stated. This makes the phrase “Genesis is the source” insufficient by itself: Genesis must be an explicit typed initial condition or a defined source/sink constructor.

## Shared requirements across candidate models

Regardless of model, a complete trace needs:

1. Separate identity sorts for Kind, Unit, quantity measure, Book/account and Genesis root, or an explicit equality/adapter between them.
2. A rule for whether identity existence in K is enough to type an S fact before a Register definition is active.
3. A precise Genesis initial-state constructor or a prior source/sink operation for the first nonzero quantity.
4. A root-book/account identity and a prefix-valid first balance.
5. A first TO with exact source, destination, unit, amount, direction and balanced delta, plus replay at every prefix.
6. The first IS constructor's own bootstrap type/signature and the authority rule that lets the root define it.

## Decision and status

Do not choose among initial-balance-at-Genesis, Genesis-sourced first TO, or seed-native typed primitive. Preserve the distinction between an identity being parseable, its definition being active, and a balance being posted. Treat the first TO as an ordinary conserved transfer unless a selected profile explicitly defines a different constructor. No cycle is claimed without the missing prefix-typing premise.

This is source reconciliation and a necessary-condition analysis, not an adopted initialization contract, formal proof, implementation test, or owner decision.
