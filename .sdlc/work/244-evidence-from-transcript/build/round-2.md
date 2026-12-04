I've addressed the security change and both nits from round 1; everything is still uncommitted (`HEAD` is `a9d3dbd`).

The security change's text in my prompt was cut off at "It should cover:", so I took the full list of credential shapes from `reviews/round-1/security.md`.

## Kept changes
- **security C1:** evidence records no longer keep credentials. New code in `factory.py` (`_redacted()` and `redacted_calls()`) replaces each credential with `<redacted>` in every call's command and in its whole output, before the output is cut to its last 20 lines. Cutting afterwards means a private key block that straddles the cut is still caught. `write_evidence_record()` now goes through it before writing. It covers every shape the reviewer listed:
  - `NAME=value`, `NAME: value` and `"name": "value"`, where the name contains token, secret, password, passwd, api_key, private or credential
  - `Authorization:` values and `Bearer` tokens
  - `gh[pousr]_…` and `github_pat_…`
  - `sk-…`, which also covers `sk-ant-…`
  - `AKIA…`
  - `xox[abpr]-…`
  - `-----BEGIN … PRIVATE KEY-----` blocks

  Citations are redacted the same way before matching, so a cited command that contains a secret still finds its call. The new portable test `test_no_secret_reaches_the_record` builds each secret from parts, so the test file never holds one whole. The factory README now mentions the redaction.
- **code nit:** `cmd_agent()` now writes a record, and adds the `evidence` field to its output, only when `evidence_record()` maps the reply to a record. A reply with no mapping no longer gets an `evidence` field that reads like a failure. I wrote no test for this; I found no reply that owes evidence without a mapping.
- **test nit:** the R10 test's `readings()` now includes `factory.holds()` for the builder's report, the behaviour reply and a code reviewer's reply.

I didn't change plan.md. In `notes.md` I added two unticked lines:
- The security review's unkept note: an agent can force the old rules for its own reply by making its record's write fail.
- The redaction errs wide: a line like `max_tokens: 4096` in a call's output gets redacted too.

No new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -3
FAILED tests/test_evidence_record.py::test_no_secret_reaches_the_record - Att...
1 failed, 20 passed in 3.77s
exit: 0
(red before the redactor, as intended; the exit is `tail`'s)

$ uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | grep -E "^E |passed|failed" | head
21 passed in 2.90s
exit: 0

$ uv run --group dev ruff format . 2>&1 | tail -1; uv run --group dev ruff check . --output-format concise 2>&1 | grep -v warning; uv run --group dev pytest -q tests/test_evidence_record.py tests/test_suite_shape.py tests/test_nothing_local.py tests/test_windows.py tests/test_modules.py tests/test_factory_agent.py 2>&1 | tail -1; echo "exit: $?"
2 files reformatted, 359 files left unchanged
All checks passed!
303 passed in 44.02s
exit: 0

$ uv run --group dev pytest -q tests/test_factory_docs.py tests/test_nothing_local.py 2>&1 | tail -1; echo "exit: $?"; git log --oneline -1
35 passed in 21.01s
exit: 0
a9d3dbd File 2026-12-04-11
