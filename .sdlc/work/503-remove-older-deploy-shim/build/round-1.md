I removed the older-deploy-record shim, so the release refusal `shim older-deploy-record is due by 2.1.0` should go away once this lands. The new and changed tests pass (48 in the final named run), but I haven't run the full suite; the gate runs it next. Everything is left uncommitted in the worktree.

**Slices**
1. **Plan.** `plan.md` replaces the scaffold. It lists the files, the three steps below, which test proves each requirement, and rollback: `git revert` covers everything, because no host's deploy record is migrated or rewritten.
2. **Tests first, with the shim still in.**
   - **R3:** a new test, `test_an_entry_in_a_state_no_reader_knows_is_shown_as_written`. Old-format `pending` and `owed` entries come back from `deploy_record()` unchanged, and `deploys_of()` shows each in its own state, never running, with no `steps` or `deploy_command`. Each shows the stopped line ending `sdlc.py deployed 009`, and nothing is written.
   - **R4:** a sibling status test, `test_an_entry_in_a_state_status_never_writes_is_needs_you`, so the shared `_deploys()` fixture and its counts stay as they were. The board's `test_the_state_and_page_carry_each_open_deploy` gets a `pending` entry.
   - **R5:** the rerun test gets a `pending` case, plus a check that the entry is left as written.
   - **R6:** the close-refusal test gets an `old` (`owed`) case.
   - **R7:** the `deployed` test now removes an old `pending` entry and checks what it removed is the entry exactly as written.
3. **Shim removed.**
   - `older_deploy()` is gone, and `deploy_record()` returns each entry as written.
   - The comment above `DEPLOY_RECORD` now says an entry in any other state is read as written, and the docstring no longer names the shim.
   - The shim's test and its `[[shim]]` table are gone; the deprecations file keeps its header and example.
4. **Docs and checks.** In `docs/REFERENCE.md`, the spec's R8 sentence replaces the old one. `checks.md` has *The shim is gone* (R1, R2) and *REFERENCE.md says what an old entry does* (R8).

**Proof each test can fail.** The broken code for each requirement is the shim itself, which is the code this change removes. With it still in, every new or extended test went red on its assertion, not on a missing name:
- **R3:** `deploy_record()` returned `owed` as `stopped` and `pending` as `deploying`.
- **R4:** status showed state `deploying` instead of `pending`; the board did the same.
- **R5:** the rerun said "its close ended before recording how the deploy ended" instead of "its record holds no deploy to run".
- **R6:** the refusal line gained `: ./b`, read from the old entry's `steps`.
- **R7:** the removed entry came back as `deploying` with `started`, not as written.

All went green once the shim was removed. R1, R2 and R8 are proved by the `checks.md` checks. Both pass now, and HEAD still holds every string they look for, so each would fail on the old tree.

**Other runs.** The deploy, status, board and deprecations tests passed (81) after the removal, `test_this_repos_shims_are_well_formed_and_not_overdue` among them. Ruff check and format are clean on the touched files. A repo-wide search outside the change folder finds no `older_deploy`, `older-deploy-record` or the old sentence. No count or list in the docs changed.

`plan.md` matches what was built. Nothing is left in `notes.md`. Nothing changed in `scripts/closing.py` or `scripts/board.html`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py::test_an_entry_in_a_state_status_never_writes_is_needs_you tests/test_status.py::test_a_running_deploy_is_landing_not_needs_you tests/test_board.py::test_the_state_and_page_carry_each_open_deploy tests/test_deprecations.py
$ ! grep -rn "older_deploy" scripts tests docs AGENTS.md && ! grep -n "test_a_deploy_record_from_before_reads_as_deploying_or_stopped" tests/test_deploy.py && ! grep -nE '^\[\[shim\]\]|older-deploy-record' .sdlc/deprecations.toml && test -f .sdlc/deprecations.toml
$ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "An entry in any other state, which only an earlier plugin wrote, is read as it was written" && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "An entry an earlier plugin wrote reads as one of the two states"
$ ! git grep -n -e "older_deploy" -e "older-deploy-record" -e "reads as one of the two states" -- . ':!.sdlc/work'
$ uv run --group dev ruff check scripts/sdlc.py tests/test_deploy.py tests/test_status.py tests/test_board.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_deploy.py tests/test_status.py tests/test_board.py
$ uv run --group dev pytest -q tests/test_deploy.py::test_an_entry_in_a_state_no_reader_knows_is_shown_as_written tests/test_deploy.py::test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open tests/test_deploy.py::test_deployed_removes_the_entry_and_refuses_none tests/test_status.py tests/test_board.py::test_the_state_and_page_carry_each_open_deploy tests/test_deprecations.py
```
