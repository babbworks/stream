# Lab 2026-12-06-replay-experiment-worktree-recovery-codex

Question: How can uncommitted Bundy interval and mixed synthetic workload experiments be preserved with reproducible fixtures and source provenance without adopting their methods?
Base: fd397901e3c7e75f5221e66b6798571e46333c1e
Working folder: ~/work/stream-lab--2026-12-06-replay-experiment-worktree-recovery-codex

- Read `design/README.md` first.
- Change files in the working folder, never in `files/`. Run
  `record.py lab save 2026-12-06-replay-experiment-worktree-recovery-codex` to capture them.
- Run every test through `record.py lab test 2026-12-06-replay-experiment-worktree-recovery-codex --by <author> -- <command>`.
  Never write or edit anything in `evidence/` by hand.
- Record what you touched with `record.py lab engage`.
- Keep failed attempts. Say what each one showed in `README.md`.
- Put no secrets, personal data or paths from this machine in the lab.
- Do not mark a lab accepted or rejected unless the owner decided it.
- A published lab does not change. Add to `notes/` or start a new lab.
