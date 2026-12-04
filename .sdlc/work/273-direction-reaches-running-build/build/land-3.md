The conflict files already had no markers when I started, so I didn't re-merge them. I checked the combined text and fixed one stale test stub. Two failures remain, and I can't fix them in the files I'm allowed to edit.

## What the merged files hold

- **`AGENTS.md`:** the `verdicts` paragraph keeps main's `runs/edited.md` / `session_edits()` text and 273's vouched answered and directed round records.
- **`plugins/factory/scripts/run_state.py`:** the docstring and `loop_state` keep 273's directions, `again` and `direct` verdicts. Main's park and edited-record handling is intact.
- **`plugins/factory/prompts/decided.md`:** 273's extra sentence in `## main` and its new `## again` part sit beside main's `## version` part.
- **`plugins/factory/scripts/factory.py`, `README.md`, `common.md`, `review.md` and the three test files:** both sides are present and no markers remain.

## What I changed
`tests/test_factory_agent.py`: the `_prompts` stand-in session returned a 4-tuple. Main's 280 change made `_claude` return five values, with the session's calls last. The stand-in now returns `said_calls(...)` as the fifth value, and I added the `said_calls` import. All 136 tests in that file pass.

## Failures I left, in files outside the allowed set
- **`tests/test_prompts.py::[decided-version]`:** 273 added a sentence to `decided.md`'s `main` part. The recorded copy `tests/prompts/decided-version.txt` came from main's 5912d5ed change and lacks it. The fix is to add ` Every other ticked line in decisions.md is settled: build on it, never raise it again.` after "Continue." in that file's first line. I tried this and reverted it, because `resolve --continue` would refuse the change.
- **`tests/test_factory_loop.py`:** `test_verdicts_names_direct_for_an_undelivered_direction` and `test_a_blocking_reraise_resumes_the_builder_with_the_answer` fail the same way. Their `_session` stand-in also returns a 4-tuple. So `build/round-1.md`'s evidence record isn't written, and verdicts say `stop` instead of `gate`. The fix is the same one-line change as above: return `said_calls(reply + EVIDENCE)` as a fifth value.

## Evidence

$ uv run --group dev pytest -q tests/test_factory_agent.py
