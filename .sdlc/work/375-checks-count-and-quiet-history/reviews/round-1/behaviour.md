VERDICT: PASS

- PREEXISTING: plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when a requirement "really has no code or no test", with no exemption for one that a `checks.md` check proves. It could still keep a request for a suite test that `guide/review.md` doesn't ask for. The intent's Outcome names only `reviewer-code.md` and `approver.md`, but its title says "every factory role".

## Notes

**End to end.** I used real `machine_slots()` blocks in a scratch repo, with real timing and no stand-in clock:
- Two instant blocks added no history row but did write their use rows.
- Six 3-second blocks each added a history row.
- Twenty more instant blocks left the history at 6 rows and `measured_cores()` at 0.999. All 28 blocks wrote use rows.

This matches the intent's third Outcome. The seven named history and measure tests pass.

**Gate.** `build/round-1.gate.md` records PASS for `./round-check.sh` (`Scope: round`). I did not run the gate or the whole suite.

**`checks.md`** (read, not run):
- *The code reviewer counts a checks.md check as a requirement's proof*: I expect it to pass. With whitespace squeezed, `reviewer-code.md` holds both quoted strings, in the Correctness pass and in the verdict rule. The check only reads the file.
- *The approver reads a sound checks.md section as a requirement's test*: I expect it to pass. `approver.md` holds the new clause exactly twice and holds the "has its test" sentence. The string "a requirement with no test" no longer appears. The check only reads the file.

**Smaller points, none needing a change:**
- `approver.md`'s ESCALATE paragraph still says "a requirement the reviewers couldn't find code or a test for". The new sentence, "no look and no ESCALATE on that ground", covers that case.
- `guide/review.md`'s clause ends with "(`notes.md` when it can't run)", which the prompts don't copy. The intent's Constraints limit the exemption to a check held in `checks.md`.
- A real step that always finishes in under 2 seconds now never gets a measure, so it keeps its fixed weight. That errs on the safe side.
- The floor of 2.0 s is the builder's open default (D1 in `decisions.md`). I have nothing against it.

## Evidence

$ SDLC_CPUS=1 uv run --group dev pytest -q tests/test_machine.py -k "under_the_floor or instant_blocks or cannot_be_written or adds_to_the_machine_history or trim_keeps or measured_cores"
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.PTT5JZLO4i/e2e.py plugins/factory/scripts/factory.py "$(mktemp -d)"
