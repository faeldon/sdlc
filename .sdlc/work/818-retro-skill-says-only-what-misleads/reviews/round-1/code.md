VERDICT: PASS

## Notes
- The change does what the intent asks. Step 0 no longer lists the output's fields. It now has a short "How to read it" block of rules that hold everywhere, and a few one-line facts about names that aren't clear.
- `skills/retro/SKILL.md` is 33,332 bytes, against 48,282 before. That is 14,950 bytes smaller, and the intent asked for at least 11,000. It is under the new `RETRO_BUDGET` of 33,500. The intent said to round up to the next 500 and stay at or under 37,500, so 33,500 is within it.
- `git diff be3896a -- scripts templates` is empty, so `sdlc.py retro` prints what it printed before.
- Step 4 to the end of the file is byte-identical to the base. I ran both `checks.md` conditions as read-only diff comparisons, which are not the check sections themselves.
- The rules the intent says must survive are each in the skill: the `unknown`, null and `problems` rules; the `bugs`, `by_way`, `hosts` and `origins` rules; the `metrics`, `spend`, `architecture`, `product`, `harness`, `direction` and `follow_through` rules; and `rework` and `rework_questions`.
- The new `test_retro_s_readings_are_each_said_once` pins 29 of these phrases at exactly one occurrence. Tests that had checked for a name in Step 0 now check the rule where it moved, so none was deleted or weakened.
- The new facts in `docs/REFERENCE.md` (`process` fields, `hosts.read.unlisted` and `hosts.busiest`, the `uncited` `why`s) are added in its own words.
- I read `build/round-1.gate.md` for the gate: PASS, `./check.sh --round --remote`, exit 0. I didn't rerun the gate or any test, and I didn't read the builder's evidence record or its row-by-row table of what was kept or cut.
- NIT: `skills/retro/SKILL.md:` in the Direction pass, the line "given the above and the product pass first of all, propose up to three open goals and the milestones that reach them, new ones" runs past the wrap width of its neighbours. It is not from this change, so I left it. {style S low}
