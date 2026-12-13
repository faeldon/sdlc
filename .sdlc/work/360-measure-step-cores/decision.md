DECISION: READY

**Why:** R1–R14 are each built and tested by the reviewers' account, and every round-2 review passes after all six changes kept from round 1 were made. What is left is minor. The paid factory run in the spec's Verification doesn't stand in for a repo test: each path it checks has its own test, and the behaviour reviewer ran check, gate, close and retro end to end.

**Open items**

None: no CHANGE is unresolved. The remaining nits, none blocking:
- `_use_end()` calls `is_dir()` outside its `try` (code).
- `_number()` accepts `NaN` and `Infinity` (code, security).
- No use-row test runs a `ui-agent` hold (test).
- One sentence in the factory README reads as if peak memory were divided by wall time (docs).
- `factory.py`'s module docstring still says `check` "writes nothing" (behaviour).

**Decisions to confirm**

- SETTLED: D1: the spec and the tests answer it. Core reads `runs/` as the mark of a factory run, and 155 R5's test in `tests/test_factory_gate.py` pins that a green `check` leaves such a folder as it was. The spec also says the hand path is not one of the factory's measured steps. `_use_end()` implements the default, `test_a_use_row_never_makes_a_runs_folder` covers it, and `plan.md` records the departure. The one exception, a hand-built `check` that had to wait, is stated in `docs/REFERENCE.md` and the factory README.

**For the person at ship**

- **Look first:** `_use_lines()` in `scripts/closing.py`, a sensitive path. It writes lines only for a factory change that wasn't dropped, and a failure adds ` use=failed` without stopping close. Then `_use_end()` and the two `yield` paths of `machine_slots()` in `factory.py`.
- **Interfaces you already approved in the spec:**
  - The `Sdlc-Use` trailer line (*Contracts touched*, R11).
  - The record `runs/machine-use.jsonl` (R1).
  - The retrospective's `pipeline.use` (R13).
  - A landing build's wait and use rows now being named `build` (R7).
- **Tests so far:** both build rounds ran the round gate only (`Scope: round`), so the whole suite first runs at the landing's gate. The Windows fix was checked with `resource` blocked on macOS, not on Windows.
- **Still yours to do after landing:** the paid factory build and landing in the spec's Verification.

- IMPACT: minor — a host can newly see the CPU and memory each kind of factory step used, on `Close` commits and in the retrospective; nothing they do today changes.

**Undone items**

- UNDONE: `_append_wait()` (359) still makes a change's `runs/` folder when a `check` on a change → dropped: the same fault as the `pre-existing:` item on `factory.py:5154`, which is filed as a bug
- UNDONE: `factory_records.machine_use()` (a run's use rows, 360) and `sdlc.py`'s `machine_use()` → dropped: the spec named the reader, the two live in separate modules, and nothing behaves wrongly
- UNDONE: pre-existing: plugins/factory/scripts/factory.py:5154: `_append_wait()` goes through `_record_write(append=True)`, which creates `runs/`. A `check` on a change built by hand that waits past the grace therefore marks it as a factory run, and the hand gate then refuses it. The builder also noted this in `notes.md`. → bug: med: plugins/factory/scripts/factory.py: A check on a hand-built change that waits for slots creates runs/, so the hand gate refuses it as a factory run
- UNDONE: pre-existing: plugins/factory/scripts/factory.py:5086: `_record_write(..., append=True)` follows a symlink at a record path in the change's tree. The builder controls that tree, so a factory-written JSON line could be appended to a file outside it (Low). The fix is to open with `O_NOFOLLOW`, or to refuse a record path that is a symlink. → bug: low: plugins/factory/scripts/factory.py: A record append follows a symlink in the change's tree and can write outside it
