DECISION: READY

**Why:** The change moves 55 functions from `factory.py` into `plugins/factory/scripts/machine_pool.py` and changes no code. `move_check.py` reports 671 definitions and 0 problems, and `reach_check.py` reports 93 files and 0 problems. The round gate passed, and the builder's report says the full suite also passed. All five reviews are `VERDICT: PASS` with no open `- CHANGE:` findings. The one edit to a sensitive path is a single changed reach in `landing.py`, which the spec allows, and `autopilot.py` is unchanged.

**Open items:** None.

**Decisions to confirm:**
- SETTLED: D1: The spec's rewrite can't show the five reaches the pins and R14's check compare as source, a file or a run-time lookup. The code reviewer saw "no assertion was weakened", the check lists each exemption with its reason, and the move's own checks pass. This is a wording call about the check, not about scope, policy or a published interface.

**What the person should see at the landing:**
- SHOWN: The module is named `machine_pool.py`, while `intent.md` and `spec.md` still say `machine.py`. The docs and code follow the built name, so the only mismatch is in those two files. The docs reviewer raised it as a nit.
- SHOWN: `.sdlc/function-heat.py`'s `TOP` drops from 11 to 10, as the spec's Design anticipated. It only changes a retrospective indicator.
- SHOWN: The gate record is `Scope: round`. The full-suite pass rests on the builder's report, not on a gate record.

**A check only the person runs:**
- PERSON: Check that CI's Windows job is green on the pushed tip — the maintainer.
- PERSON: Optionally, once landed, watch one real factory gate and check that the board's Machine strip and `status`'s `Machine` line still show its slots and hold — the maintainer.

**For the person at ship:** Look first at `plugins/factory/scripts/machine_pool.py` (the loader `_load_machine_pool()` in `factory.py`) and at the one-line reach change in `landing.py`'s `cmd_precheck`. After those, look at the D1 exemptions in `tests/test_modules.py` and at `move_check.py` in the change folder. No published interface is touched.

- IMPACT: none — this is an internal refactor, and nothing a host or user receives changes.

`notes.md` does not exist, so there are no undone items.
