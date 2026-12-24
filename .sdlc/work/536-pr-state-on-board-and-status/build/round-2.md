The kept change and both nits are done, and the tests they touch pass. I didn't rerun the whole suite, and the work is still uncommitted.

**Kept change**
- **docs C1:** `docs/REFERENCE.md` now says `status` and a running board each ask at most once every five minutes, so at most twice with both in use. I used the reviewer's wording, and the `checks.md` check still passes.
- I corrected the same shorthand in `docs/FEATURES.md` and in one place in `AGENTS.md`. The other `AGENTS.md` line the arbiter mentioned is about `status` alone, so it was already right and I left it.

**Nits**
- **code:** `remote_proposals()` now drops changes that have a folder here first, and reads the base branch's history only if any remain. A new test, `test_the_base_s_history_is_read_only_for_one_with_no_folder`, failed before the fix and passes now.
- **test:** `PR_TIMEOUT = 10` and `PR_LIMIT = 100` are now asserted beside `PR_EVERY`. I changed both values and saw `test_status_asks_once_an_interval` fail on that assertion, then put them back and confirmed the file's hash.

`plan.md` needed no change, and there are no new decisions or notes.

## Evidence

```
$ uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py tests/test_checkout.py tests/test_feature_map.py tests/test_skills.py tests/test_defaults.py tests/test_modules.py tests/test_stage_lifecycle.py
$ shasum -c /tmp/p536.sums && uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py
$ uv run --quiet --script scripts/sdlc.py accept 536
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
$ ! git grep -n -e "each pull request at most once every" -e "moves it on, read at most once" -e "read through the tracker at most once in .PR_EVERY" -- docs AGENTS.md README.md skills scripts
```
