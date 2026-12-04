I removed the old-rules fallback, so a reply is now judged only on the session's own record. The full gate passed with exit 0 on the final tree. That run went over the foreground time limit and finished in the background, so it isn't in the Evidence below; the script's gate will rerun it. No open change predates 244: I checked every open worktree before removing anything, and each report and landing reply has its record.

**What changed**

- **Redaction narrowed:** a key now counts as secret only if its name *ends* in a secret's word (`token`, `secret`, `password`, `api_key`/`x-api-key`, `access_key`, `secret_key`, `private_key`, `credential(s)` and a few others). So `max_tokens: 4096`, `num_tokens=12` and `"private": true` are kept. `api_key: sk-…`, `AWS_SECRET_ACCESS_KEY=…`, `DB_PASSWORD: …`, `Authorization:` lines and the value shapes (`ghp_…`, `sk-…`, `AKIA…`, PEM blocks) are still redacted.
- **A failed record write is recorded:** when `agent` can't write a reply's record (no stream, or an `OSError`), it adds a `<reply>: <why>` line to `runs/unrecorded`. A later run that writes successfully removes that line. `evidence_problems()` names the failure, including when an earlier run's vouched record is still there. On a landing, `runs/unrecorded` counts as one of the resolver's own records, so it isn't reported as a stray edit.
- **Fallback removed:** `read_evidence()`, `is_read()` and its read allowlist are gone. A reply with no record, a directory at the record's path, or a record the script didn't write now gets one problem naming the record, and its typed `exit:` lines are never read. `EXIT_RE` stays because `session_calls()` still uses it.
- **Docs:** the factory README and AGENTS.md no longer describe the fallback.

**Tests** (all in `tests/test_evidence_record.py`):
- `test_redaction_keeps_a_key_that_only_holds_a_secrets_word`: failed first on `max_tokens: <redacted>`, now passes.
- `test_a_failed_record_files_the_reply_and_is_named`: a failed write is noted and named, a later successful run clears it, and a failed later run is named even with an earlier record in place.
- `test_without_a_record_the_reply_is_a_stop` replaces the R9 old-rules test; `test_an_edited_record_is_not_read` now expects the stop. Both failed before the code change.
- `test_no_old_rules_remain` replaces `test_read_evidence_has_one_caller`.

Removing the fallback broke about 45 other tests that filed replies by hand. To fix them:
- I added `said_calls()` and `_recorded()` to `tests/factory_helpers.py`. They write a vouched record from the commands a reply says it ran.
- That record is now written by `_build_report()`, `_review()`, `drive_train()` and the hand-filed replies in `test_land.py` and `test_train.py`. The in-process `_claude` stand-ins now return their calls as a stream.
- `test_records_ledger.py` now counts only the gate's ledger rows.
- I deleted the tests for the old rules themselves: `test_evidence_headings.py` (deleted with `git rm`, so that deletion is staged), the read-allowlist cases in `test_factory_depth.py`, test_land's 119 and `NO_EXIT` read cases, and test_factory_gate's `is_read` line. The `NO_EXIT` landing tests now test a missing record instead. `test_a_fix_commit_needs_an_ask` now checks a citation the session never ran.

**`plan.md`** was written first. I then updated it to list the test-helper changes and the final test names, and corrected the secret-name list (it wrongly included `auth`).

**`notes.md`** has two items left open:
- `runs/unrecorded` isn't vouched for. A later agent session could delete a line about an earlier run's failed write. A missing first record is a stop either way.
- `EXIT_RE` could be retired once nothing asks for an echoed exit.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_depth.py tests/test_records_ledger.py tests/test_feature_map.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ ! git grep -nE "read_evidence\(|is_read\(|_simple_read" -- plugins scripts docs AGENTS.md README.md
