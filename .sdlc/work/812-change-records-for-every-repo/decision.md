DECISION: READY

**Why:** All 13 requirements are built. Each has a test that fails without it, which the builder proved by breaking the code and watching the test fail. Code, behaviour and docs reviewers all returned PASS with no Critical or High findings, and the round's gate is green. The three steps the builder named for a person are manual checks of things the new tests already cover (reuse, the host query, the retro and survey figures). None of them stands in for a test the repo could run. The behaviour reviewer also ran the first two on a clone of this repo's history, and they matched the spec.

**Open items**
- None. No CHANGE is unresolved. The reviewers' nits are below.

**Decisions to confirm**
- SETTLED: D1: R11's comparison only means something if the survey still reads its kept cases. Stubbing `_records_path` hides only the records file, while `_ledger_dir` would null every figure. The code reviewer judged this sound, and `_failures()` is still tested with `_ledger_dir` stubbed as the spec words it.
- CONFIRM: D2: The build stores `fixed_bug.introduced_by` as `parse_trailers()` reads it, so `042` becomes `42`. The intent says existing readers are reused, and `bugs_retro()` already reads it this way. `introducer` still resolves it through `names_change()`, so the join works. The person's yes at the landing is enough. The only cost is the lost leading zeros in a column of the documented records file.

**What the person should see at the landing**
- SHOWN: `plan.md` is still the unfilled scaffold — a factory build's plan is the builder's choice, so no plan is owed.
- SHOWN: The builder rewrote the `checks.md` acceptance check so the factory's read-only list passes it — it now runs unattended, and it still fails if the docs are reverted.
- SHOWN: `tests/test_stage_lifecycle.py` gained a `PASSES_ON` entry for `change_records.reviewed`, because the gate read the table name `"stage"` as a stage read — a false positive.
- SHOWN: The code reviewer's nit: `scripts/retro.py:3995` `_numbers_only` has no docstring.
- SHOWN: The docs reviewer's nit: the records section of `docs/REFERENCE.md` is long and could take subheadings.

**A check only the person runs**
- None beyond the builder's three steps, which the landing shows.

**For the person at ship**
- Look first at `scripts/change_records.py`: the four new tables and the reuse key, with `_records_key()` and `_records_reused()` in `scripts/retro.py`.
- Then look at `_failures()` and `_survey_failures()` in `scripts/retro.py`. The survey must stay write-free, and `test_survey_writes_nothing` pins that.
- No published interface the person hasn't approved is touched. The new tables and the `rebuilt` field are in the approved spec, and the 811 tables are pinned byte for byte.

- IMPACT: minor — someone holding the previous release can now query four new tables (`stage`, `review`, `finding`, `fixed_bug`) in any repo, and `records` reuses its file.

- UNDONE: `_records_hosts()` reads the host list through `_read_hosts(home)`, which also runs `_discover()` (`claude plugin list`) on every rebuild, though the records read only its rows. Passing `discover=False` there, as the key's read does, would spare each rebuild that call. → nit: scripts/retro.py: pass discover=False in _records_hosts() to skip the plugin list call on each rebuild {perf S low}
