# Type signatures required by the candidate seed expressions

## Question

The finite term probe keeps eight forms structurally distinct under its rewrite rules, while the seed workbook says `combine` may be a product constructor and its exact sorts are open. What signatures are required to type the candidate expressions, especially `X(P(...))`, and which extra semantics are introduced by each typing choice?

## Source-supported starting point

The seed workbook explicitly lists `cross`, `call`, `combine`, and `reenter` as operations whose exact signatures/effects are incomplete. It states `P(x,y)` is a constructor only if its input sorts are fixed, and that Cartesian-product semantics require an additional interpretation. It also warns repeated `C` requires a valid result-to-input typing rule. The existing finite syntax probe uses one untyped term constructor `X` at every depth, structural term equality, and equations `X²=id` and `C²=C`; this is a stipulated syntax, not a denotational algebra.

The candidate forms include both `X(M)` and `X(P(...))`. If `P` returns a distinct product sort, the latter cannot type-check from `X:U→U` alone. A product sort therefore requires either an explicit overloaded `X` on products, a lift/coercion, or a different expression encoding. Each option adds semantics not supplied by the two equations.

## Signature alternatives

[`typed_seed_signature_options.csv`](../experiments/context_probe/typed_seed_signature_options.csv) records six options: the current free term syntax; a monomorphic carrier; a distinct product sort with no lift; a separately defined product-level cross; a pointwise lift; and a role-sorted product with one asymmetric lift. The table reports typeability and commitments without choosing among them.

The monomorphic carrier keeps all terms typeable, but `P:U×U→U` is only an arbitrary operation, not a product constructor. The product-result reading preserves operands, but then the crossed product terms are ill-typed until additional cross behavior is given. A separate `X_Q` is coherent but independent of `X_U`; a pointwise lift derives product-cross behavior from `X_U` but is only one possible lift. With role-sorted operands, `X` also needs a role-specific product action. In all cases, the relevant involution equation must be stated on each result sort where `X` is used; a law on U does not automatically establish the law on Q.

## Findings

1. The candidate eight-term enumeration is well-typed only under a universal untyped term grammar or an algebra that closes `X` over every result sort used by `P`.
2. Treating combine as an ordered product changes the result sort and exposes an unfilled typing boundary at the outer `X` of crossed acts.
3. Choosing a lift resolves typeability but does not follow from `X(X(x))=x`; independent, pointwise, coordinate-only, or role-transforming lifts can differ.
4. Therefore structural distinctness in the current free term algebra and semantic distinction in an operational algebra are separate gates. Stage B needs explicit signatures and sort-indexed equations before its tree can claim the eight leaves as forced.

## Decision and limits

Keep the signature alternatives as an explicit Stage B decision surface. Do not retrofit a lift into the source, call the monomorphic finite models product semantics, or infer an owner preference from typeability. This audit is a type-contract analysis; it does not implement a typed evaluator or select an algebra. CSV rows were parser-checked for width and unique candidate labels; no test suite was run.
