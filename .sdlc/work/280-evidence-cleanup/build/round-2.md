Round 1's kept change and the nit are both fixed. `tests/test_evidence_record.py` passes (32 tests), and `ruff check` and `ruff format --check` are clean on `plugins/` and `tests/`. I didn't run the full suite this round. Only `factory.py` and `tests/test_evidence_record.py` changed, and the script's gate will cover the rest. I reran the lint commands separately and unpiped this time, since my earlier reply cited them as one piped command the session hadn't run.

**Kept change (security, `factory.py:1995`):** a secret whose name had a suffix was no longer redacted. I went back to 244's wide match: any name containing a secret's word is redacted, including anything after the word. The one exception is `token` followed by `s`, so `max_tokens`, `num_tokens` and `tokens_used` are kept, as the intent asked. `x-api-key` is still matched.

I renamed the test to `test_redaction_keeps_a_count_of_tokens`:
- **Kept:** only `max_tokens: 4096`, `num_tokens=12` and `tokens_used: 310`.
- **Redacted:** I added the reviewer's `SECRET_KEY_BASE=abc123def` and `DB_PASSWORD_PROD=hunter2`, plus `token_value=zzz` and `password_file=/run/pw`. The test failed first because `SECRET_KEY_BASE=abc123def` came through unredacted, and it passes now.
- **Dropped:** `"private": true`, `tokenizer: bpe` and `password_hash_rounds: 10` were in the old kept list. They are redacted again under the restored match, as they were under 244.

One gap remains: a plural secret name such as `ACCESS_TOKENS=…` is not redacted, because of the `tokens` exception. A name that also contains another secret's word, like `tokens_secret`, is still caught.

**Nit (`factory.py:7093`):** the comment at the `_record_evidence()` call now says a record that can't be written is noted in `runs/unrecorded` and the reply stops.

**`plan.md`:** the `SECRET_NAME` line and the test's entry now describe the restored wide match, and why the first build's rule (a name had to end in the secret's word) was dropped. `notes.md` is unchanged.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py
$ uv run --group dev ruff check plugins tests
$ uv run --group dev ruff format --check plugins tests
