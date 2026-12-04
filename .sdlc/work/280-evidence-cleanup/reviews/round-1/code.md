VERDICT: PASS

I found no Critical or Required findings. The leftover matches for `read_evidence` and `is_read(` are only `read_evidence_record` (a different function), the test that asserts the old names are gone, and an old retro report.

Requirement walk-through, using the intent's three follow-ups:
- **Fallback gone:** `read_evidence()`, `is_read()` and the old-rules fallback are removed. `test_no_old_rules_remain` checks that no factory script names them and that `factory` no longer has them. `evidence_problems()` now returns one problem naming the record when it is missing, not a file, or not vouched for. `test_without_a_record_the_reply_is_a_stop` covers all four roles, including a typed `exit: 0` and a directory sitting at the record's path.
- **Failed write named:** `agent` records a failed write, or a session with no stream, in `runs/unrecorded`. `evidence_problems()` names it even when an earlier run's record exists and is vouched. A later successful write drops the line, and `test_a_failed_record_files_the_reply_and_is_named` covers both the naming and the clearing.
- **Narrower redaction:** a name is now treated as a secret only when it ends in a secret word, so `max_tokens`, `num_tokens`, `"private": true` and `tokenizer` are kept. `api_key`, `x-api-key`, `access_token`, `client_secret`, `AWS_SECRET_ACCESS_KEY`, `credentials` and `DB_PASSWORD` are still redacted, and `test_redaction_keeps_a_key_that_only_holds_a_secrets_word` covers both lists.

## Notes
- NIT: plugins/factory/scripts/factory.py:349: the `# fmt: skip` on the `_placeholders(_own_folder(...))` call hides a clumsy line break; a local variable would read better {style S low}
- What is done well: `_note_unrecorded()` never raises, and a reply with no record is already a stop without its note. `runs/unrecorded` is also added to the script-owned files, so an agent can't use it to quiet its own reply.
- Ran `tests/test_evidence_record.py` with `-n0`: 32 passed.
- Did not run the gate. `build/round-1.gate.md` records `GATE: PASS`.
- Did not check the intent's open question about whether any open change's record predates 244.
