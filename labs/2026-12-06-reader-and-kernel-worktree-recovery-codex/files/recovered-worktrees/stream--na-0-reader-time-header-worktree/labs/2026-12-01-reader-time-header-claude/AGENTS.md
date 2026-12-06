# Lab 2026-12-01-reader-time-header-claude

Question: Does the v0.1b Python reader still pass its conformance vectors once the short header carries a 12-bit time delta plus two parity bits and the extended header carries an 18-bit delta, and what does the wider delta mean for finding F3 (a recorder-chosen delta moves the authority clock)?
Base: 2e8acaecd5c1be37bdad68f303e6ff434b730042
Working folder: ~/work/stream-lab--2026-12-01-reader-time-header-claude

- Read `design/README.md` first.
- Change files in the working folder, never in `files/`. Run
  `record.py lab save 2026-12-01-reader-time-header-claude` to capture them.
- Run every test through `record.py lab test 2026-12-01-reader-time-header-claude --by <author> -- <command>`.
  Never write or edit anything in `evidence/` by hand.
- Record what you touched with `record.py lab engage`.
- Keep failed attempts. Say what each one showed in `README.md`.
- Put no secrets, personal data or paths from this machine in the lab.
- Do not mark a lab accepted or rejected unless the owner decided it.
- A published lab does not change. Add to `notes/` or start a new lab.
