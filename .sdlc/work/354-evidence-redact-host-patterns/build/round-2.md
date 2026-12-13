I fixed the kept change: a reply whose record was written before a host set `[evidence] redact` is no longer wrongly reported as "never ran it". I also made the README nit. The related tests pass (245); I didn't rerun the full suite.

**Rework, one line per KEPT change**
- **code, `evidence.py:910`**: `evidence_problems()` now applies the host's patterns to the record's own calls as well as to each citation. Before, only the citation was redacted, so an older record still held the command raw and matched nothing. The patterns are read once and used on both sides, so a record written before a pattern was set still matches the citation it matched then.
  - New test `test_a_record_from_before_the_pattern_still_matches`: an `agent` run writes the record with no pattern set, then the base branch adds one, and the reply citing the raw command still has no problems.
  - It failed before the fix. It doesn't call the config reader directly, so the `_resolve_trunk` test selection still matches the base's.
  - The docstring's judgement section now says this.

**Nit**
- **docs, `README.md:824`**: there is now a blank line before "`serve`, `shoot` and `paths` must all be set…", so it starts a new paragraph instead of running on from the redaction text. I rewrapped the line I lengthened.

**Runs**
- `test_evidence_record.py`, `test_evidence.py`, `test_factory_docs.py` and `test_modules.py` together: 245 passed.
- `ruff check` and `ruff format --check` are clean.

**`plan.md`**: the judge slice now says the record's calls are redacted too.

**`notes.md`**: unchanged.

No new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_evidence.py tests/test_factory_docs.py tests/test_modules.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
