I merged both files, but one test I ran fails. The cause is in a script I'm not allowed to edit.

## What I did

**`tests/conftest.py`** (the fake `gh issue list`):
- Both sides changed the `--state` filter. The earlier side (585, with the FAKE_GH_LAG lag from 587) used `every_state`, which treated any value other than `all` as OPEN. 590 uses `wanted`, which matches the uppercased state, so `closed` now works.
- I kept 590's `wanted` filter, so no `--state` and `--state all` return every issue, and `--state closed` returns closed ones.
- I kept the FAKE_GH_LAG block as the earlier side wrote it. The `found` line now reads `issues` (the lagged snapshot when FAKE_GH_LAG is set) and filters it with `wanted`.
- 585's behaviour is unchanged: no `--state` and `all` still return every state, and `open` still returns only open issues.

**`tests/test_archive.py`**: both sides only added tests at the end of the file, so I kept all of them. 585's `test_sync_and_close_keep_the_filed_text` comes first, then 590's block: `_commented`, `test_register_history_joins_pages_and_passes_since`, `_rendered`, the drop-line test, `_intent_comment` and the member-comment test. No conflict markers remain in either file.

## Test result

- The register-history, drop-line and member-comment tests pass.
- `test_sync_and_close_keep_the_filed_text` (585) fails with `TypeError: _Run.once() takes 3 positional arguments but 4 were given`.
- The call is `scripts/register_github.py:658`, `self.once(key, landed, call)`. It is 585's code, but `_Run.once` at line 573 takes `(self, key, call)`.
- The other `once` callers pass two arguments, so the signature stacked from another change differs from what 585 expects. I did not run tests on an earlier commit to find which change did it.
- I didn't touch it. It needs a person, or a resolution step that is allowed to edit `scripts/register_github.py`. The fix would be to make `once` accept the `landed` callback again, or to change 585's call.

## Evidence

```
$ uv run --group dev pytest -q tests/test_archive.py -k "keep_the_filed_text or register_history or drop_line or member_s_comment"
```
This ran with 3 passed and 1 failed (`test_sync_and_close_keep_the_filed_text`, the `TypeError` above). It is not a green run.
