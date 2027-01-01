VERDICT: PASS

Every requirement in the intent has a test that fails without it.

- **Refusal (R1–R3).**
  - `test_begin_by_person_refuses_a_change_its_question_didnt_cover` has four cases: a change outside the batch, no record, an unreadable record and a misshapen one. Each asserts exit 1, a reason naming `/sdlc-factory:land` and the right changes, no state file, and no pull.
  - `test_begin_by_person_takes_part_of_its_questions_batch` covers a subset beginning and `--by auto` beginning with no record.
- **Rewrite of an earlier person's `signals=` (R4).** `test_only_the_persons_train_records_a_relanded_landing_as_theirs` gained a person → put back → person case. It asserts the new `signals=checks`. It also asserts a rerun adds no reflog entry.
- **Reflog check.** The builder's report says a `rev-parse HEAD` comparison missed an amend made in the same second, so the test compares the reflog instead. That is the sound way to catch it.
- **`--by auto` and `--by autopilot` unchanged.** The auto case is in the subset test. Autopilot isn't directly tested, but `asked_refusal` is guarded by `by == "person"`, so it can't reach that path.
- **Tests that can fail.** The builder's report says it broke the guard, `uncovered()`, the regex and the equality check in turn, and each failure showed up in the named tests. Its evidence record agrees with that.
- **Removed cases.** The removed `None`, `{not json` and `other` cases of `test_begin_by_person_records_the_kinds_its_question_showed` are now the refusal test's. Nothing else was weakened.
- **`asked_about()` helper.** It writes the record directly, so the gate is no slower. It does nothing when the batch is already covered, and a test that relies on it can still fail on a real refusal.

`checks.md` doesn't exist for this change. Nothing in the change needs one, because each requirement has a suite test.

`build/round-1.gate.md` reads `GATE: PASS`: `./check.sh --round --remote`, Scope `round`, exit 0. I ran no tests myself.

## Notes
- NIT: plugins/factory/README.md:51: the inserted sentence leaves the line "about the refusal ... The difference is only a way to read the terms" over-long and breaks the paragraph's flow, since "The difference" no longer follows the way-direct sentence it refers to. Reflow the text and move the new sentence after the unrelated one {docs S med}
- NIT: tests/test_train.py:456: a misshapen record uses `{"batch": "all"}`, which exercises `batch` being a string. Add a case where `batch` is a list of non-strings, since `names_change` would then meet a non-string {tests S low}
