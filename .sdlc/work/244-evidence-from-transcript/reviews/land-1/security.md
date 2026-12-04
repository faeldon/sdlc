VERDICT: PASS

## Notes

The fix you asked for is in. `redacted_calls()` (plugins/factory/scripts/factory.py:1948) now passes `why` through `_redacted()` whenever it has a value, and leaves a `None` as `None`. This is the Medium finding from round 2: an error result with no `Exit code` line, such as a refusal that quotes the command it blocked, could put a token in the committed record.

**Trust boundary:** the session stream's tool results flow into `_read_result()`, which sets `why`, then into `redacted_calls()`, then `evidence_run_text()`, then the committed `build/*.evidence.md`. The `why` field is now redacted before it is cut to `EVIDENCE_WIDTH` and written as `Exit: none (<why>)`. A secret can't survive by straddling the cut, because redaction runs on the whole string first. That cut can only shorten the `REDACTED` mark.

**Other places `why` reaches:** `evidence_problems()` (factory.py:2105) quotes `call['why']` in a problem message. That `call` comes from `read_evidence_record()` on the record already written, so it holds the redacted text. I found no other path that writes a raw `why`.

**Test:** `test_no_secret_reaches_the_record` (tests/test_evidence_record.py) gained a refused call. Its `why` holds a Bearer token and a GitHub token, both built by joining strings, so the file contains no literal secret. The test checks:
- both tokens are gone from the redacted call and from the rendered record
- the rest of the message is kept
- the input call is left unchanged
- a `None` `why` stays `None`

The builder reports the test failed before the fix.

**Still open from round 2 (Low, not raised again):** the redactor misses a few shapes: an unquoted value with a space in it, a credential inside a URL (`user:pass@host`), and names like `DB_PASS`.

**What I checked and ran:**
- Read `build/land-1.md`, `decisions.md` (R1, D5), round 2's `security.md`, and the diff of `redacted_calls()` and every use of `why`.
- Ran `uv run --group dev pytest -q tests/test_evidence_record.py`: 21 passed.
- There is no `build/land-1.gate.md` in the folder yet, so I couldn't read this round's gate result. Round 2's gate record shows `GATE: PASS`.
