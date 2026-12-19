VERDICT: PASS

- NIT: plugins/factory/scripts/factory.py: `patch_asks(root, folder)[k]` in `_gate_step`, `patch_verdicts` and `_patch_task` can raise `KeyError` on a vouched but unreadable ask record {robustness S low}

## Notes

This round has nothing Critical or High. The nit above is round 2's, word for word: the rework didn't touch those lookups, at `factory.py:7686`, `:9014` and `:9147`.

**R27: autopilot now holds a change with an `unbuilt` signal (this was D5, and D7 said it wasn't built yet).**
- `land_batch()` has an `unbuilt` branch in its hold chain, beside the cases, person, probe and close-config holds. A change with that signal is held before `train --begin`, and the rest of the batch lands.
- This puts back the safeguard the removed carried-fix hold gave. A carried fix now reaches `unbuilt_signals()` as an `unbuilt` signal, so autopilot can no longer land without the fix the person asked for.
- `test_autopilot_holds_a_change_with_an_unbuilt_signal` checks three things: the reason word for word, that the held change is left out of `train --begin`, and that the other change lands.
- A host config that still weighs the retired `fixed` or `kept` kinds now gets a warning, not a refusal. That only affects config parsing; nothing weakens.

**R28: a `BUILT` line after the raise, in the same round's report.**
- **The input is untrusted.** It is the builder model's report, `build/round-<N>.md`. The `N` comes from the ledger's source, read by `fullmatch(r"builder round (\d+)")`, so the read path can't be steered outside `build/`. A source that doesn't match, or a file that can't be read, gives `False`, which reads as unbuilt.
- **It trusts the builder's word, as R1 already did.** Before this round, a builder could write `- BUILT: D<n>` in any later round's report. R28 only lets that word count inside the raising round, after the raise. The person chose this in D9.
- **Low: a guessed id could count early.** For this line to count, the builder would have to write a `BUILT` line, after its own raise, naming the id `decisions` later gives that raise. It can't know that id when it writes the report except by guessing the ledger's next number. If it did, a changed answer would read as built.
  - The narrower fix would be to count only a `BUILT` line in the part appended by `agent --task decided`: record the report's length or digest before the append, as `record_answer()`'s `before` already does, and count only lines past it.
  - It isn't worth a CHANGE: it needs a hallucinated future id, and a builder can already say `BUILT` falsely in any later round.
- **Core's copy matches the factory's.** `_built_after_raise()` in `factory_records.py` has the same regexes (`RAISED_RE`, `SUPERSEDES_RE`, `BUILT_RE`). `test_every_shared_name_is_the_factorys` and `test_core_reads_unbuilt_answers_as_the_factory_does` pin them.
- **No new injection, path or command surface.** The new code reads files and matches regexes. `RAISED_RE`'s `(.+?)\s*$` can backtrack in quadratic time on a long line of spaces, but the regex was already there, and its only input is the run's own report.

**Still open from round 2 (Medium, not raised as a CHANGE):**
- **A running patch round gives no landing signal.** `unbuilt_signals()` flags only a stopped one. R27's hold relies on that signal, so autopilot would not hold a change whose patch round the person has started and not finished. Fix: give a running round an `unbuilt` signal, or have `land-check` leave it out.
- **`cmd_patch()` still writes `UNTRACKED:` lines without refusing a file name that holds a newline.** Such a name makes the ask record unreadable, which leads to the `KeyError` in the nit.

**What I checked and ran**
- Read `decisions.md` (D1–D9 and R1), my round-2 review, `build/round-3.md`, `round-3.directed.md` and the round-3 gate record (`./check.sh --round`, `Scope: round`, PASS).
- Read the diffs of `autopilot.py` (`RISK_WEIGHTS`, `RETIRED_RISK`, `unbuilt_defaults()` moved here, `land_batch()`) and `builder.md`.
- Read `built_after_raise()` and `unbuilt_answers()` in `factory.py`, `unbuilt()` and `_built_after_raise()` in `factory_records.py`, `record_answer()`, the `decided` branch of the task builder, and `unbuilt_signals()` in `landing.py`.
- Ran, with `SDLC_CPUS=1` and no extra workers: `uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py::test_autopilot_holds_a_change_with_an_unbuilt_signal tests/test_factory_decisions.py::test_a_built_line_after_the_raise_in_its_own_round_counts tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does`. It printed `3 passed`.
  - The `exit=0` I echoed was `tail`'s exit, not pytest's.
- I did not run the gate.
