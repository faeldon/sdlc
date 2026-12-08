All 13 requirements are built and the full gate passed: 5405 passed, 55 skipped, plus ruff, format and `plugin validate`. A host's `[cases] scope` and `run` now run from a fresh checkout of the base branch's tip. Nothing is committed.

**What I built, in plan order:**
1. **Quoting (R9).** A new helper, `_their_words()`, cuts a host command's last line to 200 characters and quotes it. The scope's non-zero exit and both of the run's skip reasons now use it. An empty last line still reads `nothing`.
2. **The scope from the base tree (R1–R7, R10, R13).**
   - `_host_cases()` resolves the base branch to one commit and reads the config there, so the config and the code always come from the same commit.
   - A new `_base_tree()` makes the checkout under the system temp dir from a throwaway index, offline, and always removes it afterwards. It adds no worktree.
   - A new `{checkout}` placeholder gives the command the change's checkout. A command without it runs nothing and says why.
   - If git can't make the checkout, the scope reads `unread` and the run is skipped, saying so.
3. **The run from the base tree (R2, R4, R10).** `_run_host_cases()` runs `run` from the base tree too. A `run` without `{checkout}` is skipped before any report folder is made. `_scope_runner_edited()` is removed, so a change that edits its runner now gets the base branch's answer instead of an `unread` or a skip.
4. **The timeout kills everything (R8).** The scope runs in its own process group. On a timeout the whole group is killed (`killpg` on POSIX, `taskkill /T /F` on Windows), and the wait after the kill is capped at 2 s (`CASE_KILL_GRACE`). `signal` is imported only inside the POSIX branch.
5. **Docs (R11, R12).** In `docs/REFERENCE.md`, the example, the placeholder list, the paragraph on commands the script runs and both bullets now say where the code comes from. The `[review] sensitive` advice and the old guard's wording are gone. I also updated the `AGENTS.md` paragraph and "the base branch's own runner" in `skills/ship/cases.md`.

**Tests added to `tests/test_host_cases.py`:**
- **The fake runner** can now import a module next to it (`casemap.py`) and logs the files in its working directory. The change's own copy logs a different kind, so a call of it would show.
- **New tests:** `test_the_scope_runs_from_the_base_tree` (R1); the two module-import tests for scope and run (R2); `test_a_changed_symlink_or_a_cd_still_runs_the_base_script` (R3); `test_a_scope_added_on_the_base_branch_after_the_cut_still_runs` (R7); `test_a_command_without_checkout_runs_nothing` (R4); and `test_two_scopes_get_two_trees` (R6).
- **R5's checks are split into four tests:** the tree is made only to run, it is removed after six different outcomes, a host's run removes its tree too, and a tree git can't check out reads unread.
- **R8:** `test_a_timed_out_scope_takes_its_children_with_it` (POSIX) and `test_a_timed_out_scope_on_windows_kills_the_tree` (`portable`).
- **Changed tests:** the two 313 guard tests are renamed and now expect the base branch's answer; the `ROWS` table expects quoted text and has a new 300-character row; the ship test has a case without `{checkout}`; the own-repo test asserts no base tree is made; the docs test asserts R11 and R12.

**Runs:**
- The new tests failed before the code for the expected reasons: the scope ran from the change's checkout, the guard said `unread`, and the grandchild outlived its scope.
- The symlink test first skipped because of a missing folder in the test, not because of symlinks. I fixed the test so it skips only when a symlink can't be made, and then it failed as it should.
- After the code: `test_host_cases.py` 67 passed. `test_windows`, `test_skills`, `test_nothing_local`, `test_modules`, `test_feature_map`, `test_config_resolution` and `test_surface` together: 959 passed. The portable tests in the two touched files: 239 passed.

**`plan.md`:** written before the code. The only later change is the R5 test names, since I split that test four ways. `notes.md` has nothing in it.

- DECISION: [default] Tell hosts about `{checkout}` with a changelog line at release, and no `.sdlc/deprecations.toml` entry. Going ahead with that unless told otherwise.
  - OPTION: changelog line only — no key is renamed or dropped, and a host without `{checkout}` sees why in its unread scope; a host that skips the release notes only finds out at its next ship
  - OPTION: a deprecations entry as well — `drift` and setup would point at it; but it isn't a retired key or a shim, so it doesn't fit that file
  - WHY: the spec's *Contracts touched* leaves `RETIRED_KEYS` and `breaking` alone, and the failure is loud, never an empty scope
- DECISION: [default] A runner that needs installed dependencies fails in the bare base tree, reads unread with its own quoted words, and REFERENCE says to use only what's on `PATH`. Going ahead with that unless told otherwise.
  - OPTION: accept it and document it — no host command runs unprompted beyond the scope itself; a runner with dependencies must install them elsewhere
  - OPTION: run `[commands] worktree_setup` in the tree — runners work as they are; it costs time on every `preflight` and is a second host command with no prompt
  - OPTION: a placeholder for an environment the host names — flexible; more contract to keep
  - WHY: the spec's design takes this route, and it fails loudly
- DECISION: [default] `preflight` (a read-only command) making and then removing a temp folder outside the repo is still read-only. Going ahead with that unless told otherwise.
  - OPTION: acceptable — nothing in the repo, an index, the common dir or the register is written; the eval's `e-*` workspaces already live in the same temp dir
  - OPTION: not acceptable — the scope leaves `preflight`, and ship and the landing call `cases <NNN>` behind their prompts; a bigger change than the intent asks for
  - WHY: the spec's *Contracts touched* leaves this as the one open policy question

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_host_cases.py -q -n auto
$ uv run --group dev ruff check scripts/sdlc.py tests/test_host_cases.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_host_cases.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 325
