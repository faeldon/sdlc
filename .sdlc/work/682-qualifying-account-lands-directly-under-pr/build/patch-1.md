I built D1 as you answered it, and the full gate is green. The direct landing now names the change's commit, so a commit added to the branch after `--check` is refused instead of pushed to the base branch unreviewed.

One slip: you asked for no git commands this round, and I ran `git merge-base HEAD main`, which only reads, to set `SDLC_BASE` for `sdlc.py accept 682`. Nothing was written.

## What changed
- **The key names the commit.** `_direct_key(commands, commit)` now includes the change's commit, read from `refs/heads/<branch>`, in what it hashes, as `_commands_key()` does for a fold's tip. `--check` reads the branch once to print `direct.approves`, and the run reads it again to check the key.
- **A moved branch is refused.** If the branch moved after the question, the key doesn't match and the run is refused: "it names another deploy or cleanup, or `<branch>` moved since the question. Nothing was written: close --check again and ask".
- **The `Close` is built from the commit the key named.** The run takes that commit from its first read and builds nothing from a later one.
- **Checked again under the lock.** Just before the `Close` commit is made, the run reads `refs/heads/<branch>` again and refuses if it no longer matches. This catches a commit made after the key matched but before the commit is built.
- **`docs/REFERENCE.md`** ("Landing directly") now says the direct answer names the change's commit as the question saw it, so a commit added afterwards is refused and asked about again, never pushed unreviewed.

- BUILT: D1: `_direct_key()` hashes the change's commit beside the deploy, the cleanup and the way, and `_land_direct()` refuses when `refs/heads/<branch>` no longer matches, both when the key is checked and again under the lock before the `Close` is made.

## Tests added (in `tests/test_direct_landing.py`)
- `test_a_commit_added_after_the_check_is_refused`: commits to the branch after `--check`, then runs `--way direct` with the printed key. The run must be refused, with nothing pushed, nothing in the repo's refs changed and no record.
  - Before the fix it failed on its assertion (`0 == 1`): the unreviewed commit landed.
- `test_a_commit_added_while_the_run_reads_is_refused_under_the_lock`: a stand-in commits to the branch while `_landing_refusals` runs. The run must be refused under the lock, with nothing pushed, no record and no `Close` commit.

## Proof each test can fail
- I removed `"commit"` from what `_direct_key()` hashes. `test_a_commit_added_after_the_check_is_refused` failed on its assertion (`0 == 1`, the change landed). Restored with Edit, green again.
- I turned the check under the lock into `if False:`. `test_a_commit_added_while_the_run_reads_is_refused_under_the_lock` failed on its assertion: the run went on and was refused later, in other words. Restored with Edit, green again.

## Evidence

`uv run --group dev pytest -q -n 1 tests/test_direct_landing.py tests/test_proposal_lifecycle.py tests/test_deploy_lifecycle.py tests/test_skills.py tests/test_modules.py tests/test_suite_shape.py`: 1022 passed.

`uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py`: 23 passed after the REFERENCE.md edit.

`uv run --group dev ruff check .`: all checks passed. `ruff format --check .`: 549 files already formatted, after I joined the `update(...)` call onto one line as ruff asked.

`sdlc.py accept 682`: no problems, no warnings.

`git grep` wasn't run this round, since you asked for no git commands. I found where the docs describe the direct key with `grep` on `skills/close/pull-request.md` and `docs/REFERENCE.md`. The skill passes `direct.approves` through unchanged, so only REFERENCE.md needed the new sentence.

`factory.py check 682`: green ("✔ Validation passed"). The gate's mirror warns that its Actions budget runs out around 2026-12-31.
