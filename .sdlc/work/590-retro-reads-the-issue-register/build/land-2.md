I resolved `tests/test_archive.py`. I kept 590's added tests and dropped one 585 test that doesn't belong in this train.

**What I kept**
- **590 (HEAD side empty):** I kept all of 590's additions. That is the "the register's history (590)" section: `_commented`, `test_register_history_joins_pages_and_passes_since`, `_rendered`, `test_a_dropped_change_s_issue_carries_the_drop_line`, `_intent_comment` and `test_a_drop_s_reason_is_read_from_a_member_s_comment_alone`.
- **581, 594, 599:** none of them touched this region of the file, so nothing from them was lost.

**What I dropped**
- **`test_sync_and_close_keep_the_filed_text`:** the conflict block also held this 585 test. 590's diff doesn't add it. It came from 590's old base, commit 60719a67 (585), which isn't in this train's history. It depends on 585's code: `register_github.FILED_MARK`, and `test_register_github`'s `_taken` and `FILED_BODY`. None of those exist at HEAD, so the test would fail here. When 585 lands, it brings the test with it.

I removed every conflict marker.

**Noticed and left alone**
- 590's commit message already lists its own follow-ups. I didn't act on any of them.

## Evidence

```
$ uv run --group dev pytest -q tests/test_archive.py -k "register_history or drop_line or member_s_comment"
```

I only ran the three register-history tests by name, not the full suite, and they passed.
