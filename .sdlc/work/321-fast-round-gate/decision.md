DECISION: READY

**Why**

All four round 2 reviews pass, every change the arbiter kept in round 1 was made, and the round 2 gate ran the full `./check.sh` green. The one real departure from the spec, how the selector matches callers (D2), is explained in `plan.md`. The landing, ship and CI still run the full check, so you can weigh it at the landing.

**Open items**

- None: no CHANGE is unresolved.

**Decisions to confirm**

- SETTLED: D1: `test_every_key_has_a_reader` (`tests/test_surface.py`) fails on a config key that no command or skill names. The added clause in `plugins/factory/skills/build/SKILL.md` only describes what the round gate runs, with no `allowed-tools` change and no skill running it. `plan.md`'s Departures records it, and the round 2 docs review and gate passed.
- CONFIRM: D2: The build matches callers more narrowly than R11b's words. A test runs for an indirect caller only if it reads that caller in code, asks for it as a fixture or quotes its command name, so a call on a local or fixture receiver can be missed. Your yes is enough because the full check still runs at the landing, ship and CI, and misses that eject a change are counted (R8). The ledger's pick counts are out of date: it is now 66 of 73 test files for `factory_records.py`, 67 for `factory.py` and 32 for `retro.py`.

**For the person at ship**

- **Read `.sdlc/round-tests.py` and `round-check.sh` first.** This change adds them to `[review] sensitive`, but the base branch's list doesn't name them yet.
- **Don't expect under 60 s on most script rounds.**
  - The behaviour check passed a very small round (a test comment and a text file) in 23.6 s.
  - In round 1, a one-line `scripts/closing.py` edit picked 22 files and took 267.7 s. The round 2 fixes pick more (33 files for a similar edit, not timed).
  - The spec leaves this timing for you to check after landing, so the intent's speed goal is not yet shown.
- **Interfaces you already approved in the spec:**
  - the `[commands] round_check` key (R1, R2)
  - `SDLC_CHANGED` and `SDLC_FORK` (R5)
  - the `Scope: round` record line (R7)
  - the retrospective's round-check figures (R8)
- **One addition beyond the spec:** `run_digest()` now covers `round_check` when it is set. Only the function itself is tested, not its four call sites (F23).

**Release impact**

- IMPACT: minor — a host can newly set `[commands] round_check` to gate build rounds with a narrower check; a host that doesn't set it behaves as before.

**Undone items**

- UNDONE: `verdicts`' `gate.command` (`run_state._gate_state()`) still names `check` when a round runs `round_check`; the record's `Command:` line is right. Naming the round's command there would mean computing the changed paths on every `verdicts`. → dropped: weighed low value in review (F4); the gate record's `Command:` line, which is the evidence, is right
- UNDONE: Rule (e) of `.sdlc/round-tests.py` (a test whose text holds `uv_run` or `--script`) adds 20 test files to any script change, several only because a docstring or a skill's literal says `--script`. Reading the test's code for a subprocess call would narrow it; the spec words it as text, so it stays. → seed: Narrow the round selector's run-a-script rule to tests that really run one
