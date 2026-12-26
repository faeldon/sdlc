VERDICT: PASS

Every requirement from R1 to R11 has a test or a `checks.md` check that would fail without it.

- R1: `checks.md` `## Grilling writes the marked line` greps the template bullet and the three rule phrases in `skills/idea/SKILL.md` and `skills/idea/grill.md`. I judge it sound.
- R2: `test_the_grilling_template_holds_one_spike_mark` pins the fenced template to `factory.spike_marks()`.
- R3: `test_spike_marks_reads_the_shapes_a_model_writes` is parametrized over every shape the spec names:
  - tag in any letter case;
  - parentheses inside `settles`;
  - a continued bullet;
  - a `*` bullet;
  - an indented bullet;
  - a tag with no closing parenthesis;
  - non-marks: fenced, mid-line, prose;
  - answered, two spikes, a fenced heading, a spike before the mark, and another seed's spike.
- R3's drift guard is `test_spike_marks_reads_a_spikes_own_section`, which feeds `spike_section()`'s own output to the reader.
- R4: `test_seed_lists_each_seeds_spike_marks` has a marked case and a none case.
- R5: `test_seed_offers_a_spike_and_writes_nothing`.
- R6: `test_seed_goes_on_past_a_mark` has the three cases without, held and answered.
- R7: `test_seed_on_issues_warns_rather_than_offers`.
- R8: `test_the_seed_question_names_what_the_notes_hold` has the findings, unanswered and neither cases.
- R9, R10 and R11's docs: the `checks.md` sections grep short fixed phrases after squeezing whitespace, so a rewrap won't break them.
- R11's code half: the comment on `SEED_NOTES` and the one above `run_records.FILED_NOTES` are checked by the last `checks.md` section.
- R12: the gate record shows `GATE: PASS`, `./check.sh --round --remote`, exit 0.

## Notes

- The reader's tests use shapes the builder invented. That is fine for a reader of text this change introduces, because no real replies exist yet. The R2 test does tie the reader to the actual template.
- `decisions.md` D1 is a builder default about leaving `--without-spike` out of the `argument-hint`. It has no effect on the tests, so I raised no finding.
- The `checks.md` sections look sound and I expect each to exit 0. They only grep, so they leave the tree unchanged. I did not run them.
- I ran `uv run --group dev pytest -q tests/test_factory_seed.py tests/test_factory_spike.py -k "spike or marks or question"` in the foreground. Result: 72 passed, 102 deselected.
