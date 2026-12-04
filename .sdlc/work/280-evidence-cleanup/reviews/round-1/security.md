VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:1995: The narrowed `SECRET_NAME` now redacts a name only when it *ends* in a secret's word. Secrets whose names carry a suffix are no longer redacted, and 244's pattern caught them. I checked this against the patterns in the diff: `SECRET_KEY_BASE=abc123def`, `DB_PASSWORD_PROD=hunter2`, `token_value=zzz` and `password_file=…` all come through unchanged. A builder, resolver or behaviour session that runs `cat .env`, `env` or `printenv` (common when debugging) would write e.g. Rails' `SECRET_KEY_BASE` or a `*_PASSWORD_<ENV>` value into `build/*.evidence.md`. That file is committed and pushed, so the secret stays in the history for good. The fix: keep 244's wide match (a name that *holds* the word, with any `[A-Za-z0-9_]*` suffix) and carve out only what the intent names. Either skip the word when it is the plural `tokens` (`max_tokens`, `num_tokens`, `tokens_used`), or leave a value alone when it is all digits or `true`/`false`. Then add `SECRET_KEY_BASE=…` and `DB_PASSWORD_PROD=…` to the redacted list in `test_redaction_keeps_a_key_that_only_holds_a_secrets_word`, beside `max_tokens: 4096` in the kept list.

## Notes

**Trust boundaries looked at.**
- The reply of the agent under check (builder, resolver, behaviour): untrusted model output, written in a worktree it can edit.
- The session's own stream: trusted, read by the script.
- The new `runs/unrecorded` note: in the worktree, so the agent can write to it.
- The records ledger in the git common dir: the root of trust.
- The evidence record: committed and pushed, which is why redaction is the only thing between a printed credential and published history.

**Medium: a failed note leaves a stale record in charge.**
- Where: `plugins/factory/scripts/factory.py:2066` (`_note_unrecorded`).
- What happens: when the note can't be written it does nothing, on the grounds that "a reply with no record is a stop without it". That holds only when there is no earlier record. On a mend, the reply and its record are the same files as Run 1's, so Run 1's vouched content is still there.
- How an agent could use it: during its mend session it could `chmod 444` its own record, so the append fails after `_vouch`, and `mkdir runs/unrecorded`, so the note fails too. `evidence_problems()` then finds a vouched record and judges the mend's citations against Run 1's calls. A Run 2 failure (say a red `pytest`) disappears behind Run 1's pass.
- Why it's only Medium: it needs a mend, the commands must already appear in Run 1, and the gate runs independently either way.
- Fix: fail closed. Either keep the note in the git common dir beside the ledger, out of the agent's reach, or have `evidence_problems()` require that the record's last `## Run` names the session that wrote the reply (the session id is already in each run's header). That would also cover a failed write with no note at all.

**Low.** `factory.py:7093`: the comment still says "a record that can't be written stops nothing, and the reply is judged as before (R6)". After this change that is false, and someone reading it could restore the fallback.

- NIT: plugins/factory/scripts/factory.py:7093: the comment above `_record_evidence()`'s call still says a record that can't be written stops nothing and the reply is judged as before; say it is noted in `runs/unrecorded` and the reply stops {docs S med}

**What is done well.**
- Removing `is_read()`, `read_evidence()` and the allowlists takes away a large, hard-to-get-right parser of untrusted shell text, along with the fallback that let a typed `exit: 0` pass.
- `evidence_problems()` now fails closed in each of the missing, not-a-file and unvouched cases.
- The `unrecorded()` line goes through `_own_folder()` and `_placeholders()`, so an OSError's path doesn't leak a home directory.
- `cmd_resolve` lists `UNRECORDED` among the resolver's own files, so `_stray` won't flag it.

**What I checked and ran.**
- Read the diff of `factory.py` and `landing.py`, plus `write_evidence_record()`, `evidence_record()` and the `agent` caller.
- Probed `SECRET_SHAPES` with a throwaway script run under `python -I`, and deleted the script afterwards. Results:
  - `max_tokens` and `num_tokens` are kept.
  - `GH_TOKEN`, `api_key`, `x-api-key`, `AWS_SECRET_ACCESS_KEY` and `"client_secret"` are redacted.
  - `SECRET_KEY_BASE`, `DB_PASSWORD_PROD` and `token_value` leak.
- Read `build/round-1.gate.md`: green.
- No new dependencies. No `decisions.md` in the folder.
