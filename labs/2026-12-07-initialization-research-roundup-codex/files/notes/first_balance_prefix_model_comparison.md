# First-balance prefix model comparison

## Result

A-074's conservation invariant sharpens the status of the first-TO alternatives. Under plan 12, an ordinary internal TO preserves the per-unit total. Therefore no model can start with all account balances zero and obtain the first nonzero unit through ordinary TO alone. A phrase such as “TO places the Genesis quantity” can fit only if Genesis already provides an explicit typed account balance or a separately declared external source effect.

`experiments/context_probe/first_balance_prefix_models.csv` compares the Plan 12 fields, both workshop accounts, owner directions 004 and 006, and two analytic alternatives (seed-native balance and post-IS boundary issuance). It separates the initial total from later transfer behavior:

- **Plan 12 as listed:** no quantity/unit input is named in the Genesis signature; without an additional initial source, the first balance is absent.
- **Workshop 001:** its author's account says the mark creates quantity and first TO places it. Under strict TO, that wording needs the mark/Genesis quantity to be represented as an account balance or an explicit boundary-source effect before TO.
- **Workshop 002:** its non-adopted reading has a Genesis root-book balance and first TO moves it. The transfer itself can obey conservation, but the initial balance, root-book identity, unit validity and genesis field/lowering are additions beyond plan 12's listed constructor.
- **Owner direction 004:** it explicitly separates Kind from Unit and gives the candidate descent kind → kind unit → UnitRef cross, but does not establish when cross is available at Genesis or define a first TO.
- **Owner direction 006:** the quantity's type and account remain open; its author-interpreted “kind cross” account is not enough to validate a prefix, and the note asks for owner confirmation.
- **Seed-native alternative:** a typed bootstrap quantity can make a later ordinary TO coherent, but this adds a seed primitive/state constructor and is not selected by any reviewed source.
- **Post-IS boundary issuance alternative:** a UnitRef may become active before an explicitly authorized source event creates +1, after which ordinary TO preserves that balance. The source event is a new operation/policy and cannot be hidden inside internal TO.

The conservation result rules out only “ordinary internal TO mints the first unit from zero” under the strict operator. It does not choose among Genesis initial balance, an external issuance rule, or a seed-native bootstrap constructor, and it does not establish that any workshop model is implementable as written.

## Next evidence needed

For one candidate model, show K and S after every prefix; identify the typed unit and account before the first TO; show that any external source is represented and authorized; calculate each delta; and replay the trace from the same seed. If no initial quantity is needed for the intended kernel, state that explicitly and reconcile it with the owner direction that starts from one unit of kind.

No candidate is selected; the source status and added assumptions are preserved in the CSV.
