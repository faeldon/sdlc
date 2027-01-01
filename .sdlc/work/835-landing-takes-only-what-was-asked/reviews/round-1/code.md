VERDICT: PASS

## Notes

I found no Critical or Required findings. Each point the intent asks for has code and a test that fails without it:

- **The refusal is only for a person's train.** A change outside the batch, a missing record, an unreadable one and a misshapen one are each refused. The check is in `train.py:896` (`asked_refusal()`) and covered by `test_begin_by_person_refuses_a_change_its_question_didnt_cover`. It runs after `way_refusal()` and before `_begin_pull`, and the test asserts that nothing was pulled and no state was written.
- **Part of the batch still begins, and `--by auto` needs no record.** Covered by `test_begin_by_person_takes_part_of_its_questions_batch`.
- **The rewrite now covers an earlier person's train.** `_relanded_by_person()` rewrites its `signals=` too, and amends only when the text changes. The test checks the reflog for the rerun rather than `rev-parse HEAD`: an amend in the same second keeps the same hash, so `rev-parse` can't catch a second commit.
- **`read_shown()` still never refuses,** and the `joined` rule is unchanged.
- **Nothing else begins a person's train.** The only other caller of `--begin` is autopilot, with `--by autopilot`, which this doesn't touch. In the land skill, `leave one out` runs Step 0 again and asks again, so a new record is written before the smaller batch begins.

What's done well:
- `uncovered()` is now the one reading of a record's batch, used by both `way_refusal()` and the new refusal, so the two can't drift apart.
- `train_driver.asked_about()` writes the question's record directly instead of running `land-check --asking`, which keeps the gate from slowing, as the intent asked.
- Removing the `None`, `{not json` and `other` cases from the signals test is right: each now refuses before signals are read, and the new refusal test covers them.

- NIT: plugins/factory/README.md:51: the added sentence leaves that line well past the file's wrap width, ending `…still begins. The difference is only a way to read the terms: the yes approves`. Rewrap the paragraph. {style S low}
- NIT: tests/train_driver.py:48: the docstring of `asked_about()` breaks its line early at "A record whose batch", leaving a short line. Rewrap it. {style S low}

What I ran: I read the intent (Tier 1, so there is no spec or plan), the build report, the gate record (PASS, scope round), the diff, `read_shown()`, the land skill's Steps 2 and 3, and the callers of `_relanded_by_person()` and `train --begin`. I ran only `uv run --group dev pytest -q -n 2 tests/test_train.py -k "didnt_cover or part_of_its_questions or relanded_landing_as_theirs or records_the_kinds_its_question"`, and all 10 passed.
