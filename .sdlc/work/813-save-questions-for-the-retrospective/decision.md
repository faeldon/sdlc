DECISION: READY

## Why
The build covers all 17 requirements. Each has a test the builder broke and watched fail, or a passing `checks.md` section. The round gate passed, and the code, docs and behaviour reviews all returned PASS. The only findings are five Minor nits, each already recorded as `minor` in `findings.md`. The person's retrospective run depends on `retro.evidence`, so no test stands in for it.

## Open items
- code: `scripts/retro.py:4437`. `_questions()` calls `questions_reading()` outside any guard (nit).
- code: `scripts/retro.py:4420`. `shown()` turns a failed `git show` into an `off` question with no reason (nit).
- code and docs: `docs/REFERENCE.md:3644` and `:3741`. Two list lines need re-wrapping (nits).

## Decisions to confirm
- CONFIRM: D1: The build allows `WITH RECURSIVE` in the question guard only, and `records` still refuses it. R5's never-ending-query test needs it, and the 10-second limit bounds it. It loosens a guard a little, so the person's yes at the landing should weigh it.
- CONFIRM: D2: The build refuses the experience table's header as a fifth read-back header, one more than R11 lists. `_last_experience()` reads it back, so a question shaped like it could pass itself off as the person's rating. The build is stricter than the spec, and a yes at the landing is enough.
- CONFIRM: D3: The build adds `test_this_repos_setup_record_holds_each_template_s_hash`. The spec's named test passes with a stale template hash, and the builder showed the new one failing on it. It adds one test beyond the spec, so the yes at the landing covers it.

D4 is a `finding` line: it asks nothing, and the landing shows it.

## What the person should see at the landing
- SHOWN: `.sdlc/questions/code-review-trial.sql` is untracked. The spec reads repo questions from the base branch's commit, so it answers only after the landing commits it. Until then `retro` shows two plugin questions.
- SHOWN: `sdlc.py retro` raises a `TypeError` in a repo with no base branch, in `_workarounds()`. It did this before the change, and R2's no-base case is tested on `_saved_questions()` and `_questions()` directly.
- SHOWN: `templates/retro.md` changed, and `setup.json`'s `retro.md` hash was re-recorded.

## A check only the person runs
- PERSON: From the main checkout, the maintainer runs `uv run --quiet --script scripts/sdlc.py retro | jq '.questions'` and then `retro --report`. Check three things: the questions answer within about a minute, the report's tables match the JSON, and the `-- ` line of `bugs-past-review` claims no finding was the bug. This runs `retro.evidence` and `retro.test_times`. It covers live timing on real data, which no repo test can.

## For the person at ship
Look first at `scripts/change_records.py` (the question guard, `own_only()` and `questions_reading()`), then `scripts/retro.py` (`_questions()` and the reading of files from the base branch). No published interface is touched beyond what the spec names.

- IMPACT: minor — a retrospective can now answer committed `.sql` questions, and two built-in ones ship.

- UNDONE: `sdlc.py retro` in a repo with no base branch raises `TypeError` in `_workarounds()` (`_log_blocks()` hands git a `None` revision), before any question is read; it did before this change. R2's no-base case is tested on `_saved_questions()` and `_questions()` for that reason. → seed: retro raises TypeError in a repo with no base branch

- RECOVER: templates/retro.md: fix forward. Edit the template back to the prior `## Indicators`-only shape, then run `uv run --quiet --script scripts/sdlc.py record` from the change's checkout so `setup.json`'s `retro.md` hash matches. A reverted commit leaves that hash stale until `record` runs.
