VERDICT: PASS

The change does what the spec says on every path I could run without a paid factory run. The 26 new and related tests with "person" in their name pass. The gate record is green.

- The `- PERSON:` line is read by `PERSON_RE` and collected by `person_steps()` from the current run's builder reports only.
- `early_stop()` is untouched, so a `- PERSON:` line sends the run to `rework` and never to the approver's `untestable` part.
- The approver gets the new `person` part only when steps exist.
- `land_parts()` carries `person` into each batch entry, and `land_signals()` adds a `person` signal, so `clear` is false.
- `land_shown()` lists `Person's steps`, and `land_question()` adds the clause after the checks' clause.
- `land_batch()` holds a change with a `person` signal and never passes it to `train --begin`.
- The docs name the line.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- I did not run the spec's Verification item that needs a paid factory run on a scratch host: a Tier 1 change carrying a `- PERSON:` line, then `/sdlc-factory:land`. I covered the same behaviour with the targeted tests only. That item and the by-hand landing are the person's, since autopilot holds this change.
- I did not run the whole suite. I cite the gate record instead.

## Evidence
$ cat .sdlc/work/250-person-steps-at-landing/build/round-1.gate.md
$ uv run --group dev pytest -q -n auto tests/test_factory_loop.py tests/test_land.py tests/test_prompts.py tests/test_autopilot.py -k "person"
