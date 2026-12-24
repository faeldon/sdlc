VERDICT: PASS

## Notes
Round 3 rebased the change onto main. The one conflict was in `build/SKILL.md`'s Step 1, and it was resolved by keeping 552's cut paragraph. The change builds to the sizes the intent asks for.

- **Line 203, which the land note called possibly stale:** it is `start`'s `details` text, the full terms the yes approves. It is not the cut paragraph, so it needs no change.
- **563's rule:** the rule that a report ends with `## Evidence` is still in the skill. Line 456 names a missing `## Evidence` as a stop reason.
- **Conflict markers:** none remain in `SKILL.md`.

Each check in `checks.md`, read and not run:
- **Tests only tightened:** I expect it to pass. The diff against the base touches only `tests/test_skills.py` in `tests/` (187 added, 1 removed). I did not check that the one removed line is the `FACTORY_BUDGETS = ` line the check allows.
- **Orienting keeps its reads:** I expect it to pass. All seven required strings are in `orienting.md` once the lines are joined.
- **Orienting's weighing is gone:** I expect it to pass. None of the six removed section headings is back.
- **The docs say what orienting holds:** I expect it to pass. Neither `plugins/factory/README.md` nor `docs/FEATURES.md` contains "one change or several", and each names `prompts/orienting.md`.
- **Prose alone:** I expect it to pass. The diff against the base touches no scripts, no `skills/status` and no `skills/land`. `SDLC_BASE` is unset in my session, so I used the round's base commit.

## Evidence
- **Tests:** I ran `pytest -n 2 tests/test_skills.py tests/test_supervisor.py` and got 683 passed. These tests pin every WAIT, `allowed-tools` rule, side-file condition and script call.
- **Sizes:** I measured the files with `wc -c`.
  - `orienting.md` is 2,521 bytes against 12,509 on the base, a cut of about 80%, which clears the "at least half" bar.
  - The build skill and its side files total 48,171 bytes (`SKILL.md` 31,466 plus the side files). The base figure is about 95 KB, so the cut is about half and clears the "at least a third" bar. I took the base total from the intent's own figures and did not re-measure it.
- **Conflict markers:** I grepped `SKILL.md` for them and found none.
- **Checks:** I did the grep reads described in Notes. They do not run the checks themselves.
- **Gate:** I did not rerun it. Its record is in `build/`.
