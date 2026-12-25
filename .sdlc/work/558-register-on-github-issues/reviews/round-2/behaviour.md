VERDICT: PASS

The kept change is fixed. `view()` now routes every `retired`/`moved` mark through `_marked()`. A mark counts only when its comment's `association` is in `TRUSTED`. Otherwise it is recorded as a problem and nothing is retired. Both branches use it: the retired, not-yet-closed holders, and the seed holders.

The tests cover the case:
- `test_a_hostile_comment_changes_no_neighbour` has a new `strangers-retired-mark` case. It checks that the entries read as they would without the comment, and that a "isn't a member" problem names #3.
- `test_a_strangers_retired_mark_steers_no_retirement` (line 471) reruns a stopped retirement with a stranger's mark on another holder.

## Notes

I read each section of `checks.md` and ran none of them.
- **Sensitive path**: I expect it to pass. `scripts/register_github.py` is one of the sensitive paths in `.sdlc/config.toml`, and this round only edited that file and its test.
- **Issues-mode questions**: I expect it to pass. This round touched no skill prose.
- **The docs name the issues register**: I expect it to pass. This round touched no docs.
- **Retag wording gone**: I expect it to pass. This round did not edit `skills/idea/SKILL.md`.
- **Close deletes each nit**: I expect it to pass. This round did not edit `docs/REFERENCE.md`.

The spec has no separate end-to-end command. The closest path is the register's tests, which drive `inbox_entries()` and the retire and rerun path against a fake `gh`.

## Evidence

- I read `build/round-2.gate.md`. The gate passed (`./check.sh --round --remote`, exit 0, tree unchanged). I did not rerun it.
- I read `register_github.py` lines 255–310. The trust check sits in `_marked()` and both branches of `view()` call it.
- I ran `uv run --group dev pytest tests/test_register_github.py -q -n 2`. All 36 tests passed in 50.6s, including the two hostile-mark tests above.
- I did not call `view()` by hand with the stranger-on-#3 and owner-on-#7 map.
