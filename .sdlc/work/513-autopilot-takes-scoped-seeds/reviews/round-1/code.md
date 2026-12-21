I've finished reading the diff against the spec, so I'm writing up the review now. I didn't run any tests. The gate record shows `./check.sh --round` passing.

VERDICT: PASS

## Notes

Every requirement from R1 to R17 has code behind it.
- R1–R4: `candidates()` and `goal_scope()` cover the pool, the in-run rule, the ranking order and the theme goal. The named tests are in `tests/test_autopilot.py`.
- R5–R6: `read_ranking()` handles the shapes and the problems.
- R7–R9: `preview()` and `preview_question()`.
- R10–R11: `begin_ranking()` and `cmd_autopilot()`.
- R12–R13: `wave_brief()`, `read_plan()` and `out_of_order()`.
- R14–R15: the summary lists the ranking, and a ranked run leaves the register alone.
- R16: the skill drafts the ranking.
- R17: the three `checks.md` sections.
- I saw no broken invariant or swallowed error.
- The `Write` grant is still absent from `allowed-tools`.
- `--begin` refuses in all four spec cases and writes nothing.

- NIT: plugins/factory/scripts/autopilot.py:194: `begin_ranking()` also refuses when the file holds a ranking and no `--ranking` is passed, and no candidate needs one. The spec's R10 doesn't list this refusal. It is safe, because the skill writes the file empty in that case, and the refusal says how to fix it. Mention it in R10's text or the README so the extra refusal isn't a surprise. {docs S low}
- NIT: plugins/factory/scripts/autopilot.py:109: A bullet or prose line that starts with a seed id followed by a dash is read as a ranking line, and the "has no number" problem rejects it. That is safe, because it fails closed with a fix. A heading or fenced example is skipped, but a prose sentence that starts with an id is not. {robustness S low}
- NIT: plugins/factory/scripts/autopilot.py:128: The `lines` list drops any line that has a problem, so `lines` and `problems` disagree about what was read. This is harmless today, because a ranking with problems is never used. {style S low}

Done well: the ranking is bound to its sha256 from the preview through `--begin`, so a change after the person saw it is refused. `out_of_order()` leaves WAITS and LEAVE as the one way to depart from the order. The old state shape (no `ranking` key) still works, as the spec asks.

I read `decisions.md`. D1 and D2 are builder defaults and findings, not open questions for the person. I don't object to either.
