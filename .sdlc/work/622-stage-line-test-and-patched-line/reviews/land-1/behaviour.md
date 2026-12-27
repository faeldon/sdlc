VERDICT: PASS

The change does what the intent asks. Two caveats: the round-1 gate record shows no `landing.py` case beyond the new test, and the non-gate fallback wording isn't tested.

## Notes
- `checks.md` doesn't exist for this change, so there is no check to read.
- The gate record `build/round-1.gate.md` is green for both attempts. I did not rerun the gate.
- Without a `cause`, `_patched_line()` now says "no recorded cause" (my reading of the diff). The intent doesn't specify this case, and I judge it consistent with "never the person's words".

## Evidence
- **Tests:** I ran the new `test_a_gate_rounds_paragraph_names_the_gate_not_the_person` and the parametrised `test_every_captured_run_leaves_one_stage_line`. All 3 passed.
- **Stage-line test:** the stopped call's pipeline is now `true | false`, which writes nothing, so it can't die of a broken pipe (exit 141). Running `bash -c 'set -e; true | false'` five times gave exit 1 each time. The test still asserts one stage line per captured call.
- **Gate round:** a `CAUSE: gate` ask record with no answers, kept lines or directions now yields `Patched (patch-1): the landing gate (622-reopen-drafts/build/land-1.gate.md attempt 2)`. The test asserts the line has no "person".
- **Person's words:** a round with `DIRECTION: R1` still yields `Patched (patch-2): R1: say more`, the same as before.
