VERDICT: PASS

The spec's Verification path does what it says for every requirement I could check without timing. No failures, and no new decisions. D1 and D2 are already on the ledger as open defaults, so I haven't raised them again.

## Notes

- **Boundary set:** 10 passed and 1 skipped as real processes. I take the skip to be the Windows-only kill test, since this is macOS; the quiet output doesn't name it.
- **Requirement tests:** the in-process parity, env, own-version, held-lock, module-cache, step-shape, step-state, guard, `git_calls`, boundary-set and git-bound tests gave 12 passed.
- **R10:** the spec's command (`main...HEAD`) and `git status` on the same paths both print nothing. A diff against the tip of `main` does list scripts, but those are commits `main` gained after this branch was cut. The change is still uncommitted, so `git status` is the check that covers it.
- **R11 and R12:** no test name was deleted. `real_processes` appears in all three files. The `grep` for the old docstring phrase prints nothing, so its exit 1 is the expected result.
- **`checks.md`:** the change folder has none, so there is nothing to predict.
- **Gate:** `build/round-1.gate.md` records a pass for `./round-check.sh` (`Scope: round`). I did not rerun it, and the whole suite is left to the landing's gate.
- **Timing was not measured.** The two targets (at most half the test time, no test over 20s alone) are the person's measurement under Verification. So this PASS says nothing about whether the change meets the intent's timing outcome. The builder's report and `notes.md` warn that "at most half" may be missed, because most of the remaining time is git calls, which R10 keeps out of this change. Run that measurement before treating the outcome as met.

## Evidence

$ uv run --group dev pytest -q -m real_processes tests/test_train.py tests/test_land.py
$ uv run --group dev pytest -q tests/test_land.py tests/test_train.py -k "in_process or held_lock or module_cache or script_process or git_calls_leaves or boundary_set or git_within"
$ git diff --name-only main...HEAD -- scripts plugins tests/test_adoption.py tests/uv_run.py
$ git status --porcelain -- scripts plugins tests/test_adoption.py tests/uv_run.py
$ for f in tests/test_train.py tests/test_land.py; do comm -23 <(git show main:$f | grep -o '^def test_[a-z0-9_]*' | sort) <(grep -o '^def test_[a-z0-9_]*' $f | sort); done
$ grep -n real_processes docs/CONTRIBUTING.md pyproject.toml tests/in_process.py
$ grep -n "can't reach the agents" tests/train_driver.py
