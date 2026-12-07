VERDICT: PASS

## Notes

**Kept change: done.** `test_the_run_fields_are_the_run_start_names` now sets a gate and a sensitive list on the base branch. It asserts that `hold` accepts `start`'s `hold.run` with exit 0, and refuses that digest once `[review] sensitive` changes. The field-by-field comparison over `RUN_KEYS` is still there.

**D5: built as decided.** `cmd_start()` spends an approving hold's yes before the question whenever `released.starts` is false and nothing is refused.
- `hold --wait`, `hold --release` and `released_by()` read through `_start_out()`, so none of them spends it.
- Autopilot's own children write nothing.
- A hold that would start is left for `--release`.
- Running `/sdlc-factory:build NNN` while the hold is still waiting also spends the yes. This follows D5's wording, and the builder's report already puts it to you.

**D4** is reviewed against your answer: D1 stays as built.

**Nits**
- NIT: plugins/factory/scripts/factory.py:5726: `SEEN:` is read from `waits_on()` when `hold` runs, not when the question was asked. A same-code change that appears while the dialog is open is recorded as seen and never blocks the release, although the question couldn't have named it as the train's to absorb. Record only waits whose `hold` is false {robustness S med}
- NIT: plugins/factory/scripts/factory.py:2280: once a dropped change is also closed, its worktree is gone and `dep_states()` reads `unknown`, so `why` says "names no open or closed change" rather than "was dropped, not landed". It still stops {robustness S low}
- NIT: plugins/factory/scripts/factory.py:5700: `HELD:` takes every `depends_on:` id, including a dropped or unknown one that `start` only warned about at the yes. `release_state()` then refuses that hold for good {robustness S low}
- NIT: [contract] AGENTS.md:116: `start` now rewrites `runs/held.md` before the build question (D5), and the "Writes before a WAIT" list doesn't name it. Add a sentence saying this write only takes an approval away {docs S low}

I haven't re-raised the round 2 nit about `held_step()` saying "with no question". D6 has since settled that R9's wording stays.

**Done well:** D5 reuses the existing `RELEASED:` line through one `spend_hold()` function, so no reader or pinned copy had to change. Its test covers all four cases: a hold that starts, autopilot, a stop that spends the yes, and a cause that later clears.

**Ran:** I ran four tests in `tests/test_factory.py` by name, in the foreground, and all 12 cases passed:
- `test_the_run_fields_are_the_run_start_names`
- `test_a_stop_that_asks_spends_the_yes`
- `test_a_release_is_spent_once`
- `test_a_released_hold_starts_only_when_nothing_changed`

I didn't run the gate. `build/round-3.gate.md` records `GATE: PASS` for `./check.sh` with exit 0, and its saved tail shows no test count.
