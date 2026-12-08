# Decisions

- [x] D1 (builder round 1, default): Open the memo for a plain `cmd_train(root)` reading, not only inside `_train_reading()`? Going ahead with `cmd_train` unless told otherwise. → settled by the approver: R1 counts the whole of `cmd_train(root)`, so the memo has to cover its preamble too. `landing.cmd_train()` opens it only when no flag is given, and the code and security reviews had no objection.
  - OPTION: `cmd_train`'s plain reading — R1 counts the whole `cmd_train(root)`, including its preamble (`worktrees`, `load_config`); the body moved to `_train_command()`
  - OPTION: `_train_reading()` alone — matches the Design's wording; the preamble's reads repeat, so R1 fails
  - WHY: R1 measures `cmd_train(root)`, and only this scope satisfies it
- [x] D2 (builder round 1, default): Also open the memo for one `load_config()` call? Going ahead with it unless told otherwise. → settled by the approver: `load_config()` only reads, and its memo is dropped when the call returns (`factory.py: git_memo()`), so no git answer can go stale across a step. The security review checked this in round 1, and `plan.md` records the departure from the Design's wording.
  - OPTION: open it in `load_config()` — the base branch's `factory.toml` is read once per call instead of six times; nothing is kept past the call, and no git write happens inside it
  - OPTION: reading only — keeps the Design's "nothing else opens one"; every step and reading keeps 12 git calls per config load
  - WHY: it was the biggest remaining source of repeated reads in the train's steps, and it keeps nothing past one call
- [x] D3 (builder round 1, default): Measure the "Round" figures through `factory.py check` and take pytest's own seconds within the round? Going ahead with that unless told otherwise. → settled by the approver: the spec's Verification says M24 is read from real factory rounds after landing, not from these notes. Both round figures were measured the same way, `notes.md` says how and under what load, and the code review had no objection.
  - OPTION: `factory.py check`, pytest's seconds — follows my instruction never to run a bare `./check.sh`; `SDLC_CPUS` is the slot's share, not unset, and the wall time including slot waits is recorded beside it
  - OPTION: a bare `./check.sh` with `SDLC_CPUS` unset — R13's own wording; runs outside a gate slot and slows every other build
  - WHY: the builder's rules forbid the bare run, and both rounds were measured the same way
- [x] D4 (builder round 1, default): Keep R8's 15-second line as written, judged by the `Slow train tests` check at landing? Going ahead with it unless told otherwise. → settled by the approver: this keeps R8's 15-second line exactly as the spec wrote it. The spec's Boundaries require asking only before lowering it.
  - OPTION: keep 15 s and run the check on a quiet machine — the spec's line; under a load average of 60–120 the six measure 23–40 s, against the register's 28–35 s from a quiet machine, so this machine today can't show it either way
  - OPTION: lower the bar or measure it differently — the spec's Boundaries say to ask before lowering it
  - WHY: the spec asks first before lowering it, and today's numbers come from an overloaded machine
- [x] R1 (person, ship): raise `Slow train tests`' line in checks.md from 15 s to 30 s.
