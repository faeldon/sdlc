VERDICT: PASS

I found nothing Critical or Required. I read the diff and the gate record, `build/round-1.gate.md`, which shows attempt 1 red (3 failed) and attempt 2 PASS. I did not look into why attempt 1 failed. I ran no tests myself.

Requirement-by-requirement, each one has code and a named test in the diff:
- **R1–R3:** `read_directions` and `DIRECTION_RE`, the `direction` prompt part added to every builder prompt in `_task`, and a vouched `directed.md` written by `record_directed`.
- **R4, R6:** `loop_state` names `direct` before `gate` and `parked`, and before `approve`. A red gate is left to `fix`, which carries the words itself. `_reanswered` limits re-answers to once per id per round.
- **R5:** `reraise_of` matches only the same raiser role and kind, only against a decided line, and requires two or more options for the options match. `decisions` files such a raise as nothing and lists it in `reraised`.
- **R7–R9, R11–R13:** the new `decided` and `directed` prompt parts, `builder.md`, the build skill's new section and its one `Bash` rule, and the README, AGENTS.md and `run_state.py` docstring updates. `board.py`'s `AT` entry for `direct` is in the diff.

## Notes
- NIT: plugins/factory/scripts/run_state.py:307: a `direct` before `approve` when rounds are exhausted adds a build round beyond `run["rounds"]`. The spec allows it, but the reply gets no matching review. Say in the README that this is deliberate. {docs S low}
- NIT: plugins/factory/scripts/factory.py:6986: `record_directed` returning False (an OSError while vouching) leaves the direction undelivered, so `direct` repeats until the run's retry limit. A one-line comment saying this is intended would help. {robustness S low}
- Done well:
  - `directed.md` is vouched before it is written, so a hand-written record delivers nothing.
  - The re-raise match keys on the raiser role, not the round, which is what actually caused the repeat in the host.
  - The words only ever reach an agent through its prompt, never argv.
- Ran: `git diff` and `git status`, the gate record, and the intent and spec. No tests, and not the gate.
