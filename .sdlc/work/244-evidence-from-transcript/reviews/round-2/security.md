The round-1 fix is in, and I'm checking whether any field gets past the redactor. One does (`why`) — details below.

VERDICT: PASS

## Notes

The change kept from round 1 has been made. `write_evidence_record()` now sends each call through `redacted_calls()` before `evidence_run_text()` and `_placeholders()` (factory.py:2125). The command and the whole output are redacted before the 20-line tail is cut, so a private-key block cut in half is still caught. `SECRET_SHAPES` (factory.py:1905–1930) covers every shape the fix asked for:
- names holding `token`, `secret`, `password`, `passwd`, `api_key`, `private` or `credential`, written as `NAME=value`, `NAME: value` or `"name": "value"`
- `Authorization:` and `Bearer` values
- `gh[pousr]_` and `github_pat_` tokens
- `sk-` keys, which also catches `sk-ant-`
- `AKIA` keys
- `xox[abpr]-` tokens
- PEM private-key blocks, closed or cut off at the end of the output

`_command_key()` redacts the same way, so a reply's citation of a command holding a secret still matches its call. `test_no_secret_reaches_the_record` (tests/test_evidence_record.py:266) is portable and checks every shape in both the command and the output. The fixture secrets are built by concatenation, so the test file holds no literal token. It also checks that ordinary lines (`HOME=…`, `12 passed`) survive and that the caller's calls are left unchanged. The factory README describes the redaction.

**Medium: one field skips the redactor.** File: plugins/factory/scripts/factory.py:1943 (`redacted_calls()`) and :5616 (`_read_result()`).
- When a tool result is an error without Claude Code's `Exit code <n>` first line, `call["why"]` is set to that first line, raw. Examples are a permission denial or a sandbox refusal, which often quote the command they refused.
- `redacted_calls()` redacts only `command` and `output`. `evidence_run_text()` then writes `why` into `Exit: none (<why>)`, cut to `EVIDENCE_WIDTH` but never redacted.
- So a refusal such as "Permission to use Bash with command `GH_TOKEN=ghp_… gh api` has been denied" would put the token in the committed record, while the same command is redacted on its `Command:` line.
- The case is narrow, since most failures carry `Exit code <n>`. That's why it's Medium, not High.

Fix: in `redacted_calls()`, also redact `why` when it is set (`"why": _redacted(call["why"]) if call["why"] else call["why"]`), and add an `is_error` result with no exit line to the test.

**Low: the redactor misses some shapes.**
- An unquoted value that contains a space, such as `password: two words`, is cut at the first space, so only the first word is redacted.
- A credential in a URL, such as `https://user:pass@host`, isn't caught.
- A name like `DB_PASS` or `AUTH` with no listed word in it isn't caught.

These are common enough to note but not exploitable on their own. A URL-userinfo shape (`://[^/\s:@]+:[^@\s]+@`) would be cheap to add.

Round 1's Medium (an agent forcing the fallback to the old rules) and its Low and Info points are unchanged and stand as written then. I don't raise them again.

**What I checked and ran:**
- Round 1's `security.md` against the rework in factory.py lines 1899–2131 and `_read_result()`, which is the source of `why`.
- The new test, plus `decisions.md` (D1–D4 are open defaults; I supersede none).
- The gate record `build/round-2.gate.md`: `GATE: PASS`, `./check.sh` exited 0.
- I ran `uv run --group dev pytest -q tests/test_evidence_record.py -k secret`: 1 passed.
