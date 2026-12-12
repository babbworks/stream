import Lake
open Lake DSL

-- STREAM seed attempt A1, proved in Lean 4 (core only). One module per step of the unfolding;
-- each imports only the step before it. Names (N1-N9) live in Stream/Names.lean, which no proof imports.
package «stream_seed» where

@[default_target]
lean_lib «StreamSeed» where
  roots := #[`Stream]
