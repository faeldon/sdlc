VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/evidence.py:910: [correctness] Only the citations are redacted with the host's patterns (line 921). The recorded calls read from the record are not, because `_command_key()` applies only `SECRET_SHAPES`. A record written before `[evidence] redact` was set, or before a pattern was added, holds the raw command. The citation now becomes `<redacted>`, so it matches nothing and a reply that used to pass is reported "the session never ran it".
  - This hits in-flight changes exactly when a host adds a pattern to unblock itself, since the base setting reaches every open change at once. I confirmed the two keys differ for a raw recorded command.
  - Fix: take `shapes = factory.evidence_redact(root)` before reading the record, and pass the parsed calls through `redacted_calls(read_evidence_record(record_text), shapes)`. That covers `calls`, `refusals`, `printed` and `last`.
  - Add a test that runs `agent` with no setting, then commits the pattern on the base branch with `base_redacts()`, and asserts `evidence_problems() == []`.

## Notes

- NIT: plugins/factory/scripts/factory.py:961: `re.compile("a{4294967296}")` raises `OverflowError`, not `re.error`, so such a pattern crashes config load instead of warning; catch `(re.error, OverflowError, RecursionError)` {robustness S low}
- NIT: plugins/factory/scripts/factory.py:961: a zero-width pattern such as `\b` or `(?=x)` doesn't match `""`, so it passes the empty check and puts `<redacted>` into gaps all through a record; the docstring says such patterns are left out {robustness S low}

**Done well:**
- The patterns have one reader, `evidence_redact()`, taken from the base branch only.
- A bad entry is warned about by name and the good ones are kept.
- Redaction runs on the whole output before the tail is cut.
- The record test asserts that no match survives anywhere in the file.

**What I ran:**
- The three new tests, `test_a_host_pattern_is_redacted_from_the_record`, `test_no_host_pattern_leaves_the_record_as_it_was` and `test_the_host_patterns_are_the_base_branchs`: 3 passed.
- A `uv run --quiet --group dev python -c` snippet comparing the two command keys and probing `re` on the two nit patterns.
- `git status`, `git diff` and `grep`.

The gate record shows round 1's second attempt passing with `Scope: round`. I did not run the gate or the full suite.
