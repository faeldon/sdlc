The update check, the base branch's CI reading and upstream bugs now live in their own modules, and `sdlc.py` is 742 lines smaller. Nothing is committed: the change is uncommitted in the worktree.

**Not cited:** a full gate run. My rerun of `factory.py check 312` waited about six minutes for a slot, was moved to the background, and was stopped at the background time limit, so it left no exit. I didn't start it again. My first gate run this round did pass, but its output went through `| tail`, so it can't be cited either. The script's own gate decides this.

**What moved**
- **`scripts/updates.py`** (267 lines) has R1's names: the update check, the hook's line, `update`'s report and the update cache.
- **`scripts/ci_reading.py`** (142 lines) has R2's names: the base branch's CI reading and its cache.
- **`scripts/upstream.py`** (500 lines) has R3's names: building and filing a bug on the plugin's repo.
- **Loading:** each module is loaded once by path and bound to a live view of `sdlc.py`'s names, as `closing.py` is. Each loader sits next to `_load_closing()`.
- **What calls in:** `status`, `preflight`, ship's question and intake now go through the modules. `cli_update` and `cli_upstream` stay in `sdlc.py` and call their module.
- **What stays in `sdlc.py`:** the readers of the plugin's installs, under a new comment heading, and `_checked_now()`. Both `updates.py` and `ci_reading.py` call `_checked_now()`, so the R6 rule keeps it in `sdlc.py`. It is not one of the spec's listed names.
- **R4:** `UPSTREAM_COMMON` no longer contains `DEFAULT_TRUNK`. `host_specifics()` adds `sdlc.DEFAULT_TRUNK` when it runs, so the set of names it leaves alone is the same as before.

**Tests added** (all failed before the move and pass after)
- **`tests/test_modules.py`:**
  - the three name sets, in the named-code test (R1–R3);
  - the modules added to the loaded-by-path, bound-live and read-nothing-while-loading tests (R5);
  - one `PAIRS` entry each, with each new module also added to `closing`'s siblings (R6);
  - `test_the_update_check_lives_in_updates`, which checks the shared install readers stay in `sdlc.py` (R1);
  - `test_the_default_branch_is_still_a_common_name` (R4);
  - three docstring tests (R11);
  - `test_the_docs_point_to_the_new_modules` (R12).
- **`tests/test_windows.py`:** the three modules in `SCRIPTS`, and `test_every_core_module_is_a_windows_script` (R9).
- **`tests/test_sdlc.py` and `tests/test_work_folder.py`:** the three modules in `CORE`, and `test_the_source_guards_reach_the_new_modules`, which plants a `main` ref, a `gh` call and a `work/` path in each (R10).
- **The three behaviour suites:** only references changed, including the `check_update` monkeypatch target (R7).

**Docs:** the Modules-loaded-by-path paragraph in `AGENTS.md` names the three modules, and the mentions of `check_update()` and `upstream_tracker()` now name their module instead. `docs/CONTRIBUTING.md`'s Layout table has a row for each.

**Checks I ran**
- The slice's named tests: 444 passed.
- ruff lint and format checks on `scripts/` and `tests/`: clean.
- `verify.sh` (in `/tmp/sdlc312/`) printed nothing, so R7, both R8 checks and R14 hold. I had to rewrite the spec's R7/R8 commands for macOS: its `sed` doesn't understand `\b`, `\s` or `\w`, so the original R7 command printed every line. The rewritten pattern also accepts the monkeypatch target, which the spec allows, and R8 compares against the working tree because nothing is committed yet.
- R13: `git diff --numstat` shows 65 lines added and 807 deleted in `scripts/sdlc.py`, which goes from 12,631 to 11,889 lines.
- `checks.md` holds R13 and R14 as acceptance checks for the landing. I ran both blocks and both exit 0.
- By hand: `update --installed` gives the in-place reason, `upstream` gives `own_repo: true` with the same reason as before, and `status --json` runs.

**`plan.md`:** written before the build. It now also says the three moves were done as one scripted cut, based on the code's syntax tree and checked by hand, and that `checks.md` was added.

**`notes.md`:** the size figure, why `_checked_now()` stays, the macOS `sed` note, and one unticked item: write the spec's Verification commands so they also work with macOS's `sed`.

No decisions raised. No `- UNTESTABLE:`, `- PERSON:` or `- BUILT:` lines.

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_update.py tests/test_base_ci.py tests/test_upstream.py tests/test_modules.py tests/test_windows.py tests/test_work_folder.py tests/test_sdlc.py::test_the_source_guards_reach_the_new_modules
$ uv run --group dev ruff check scripts/ tests/ && uv run --group dev ruff format --check scripts/ tests/
$ bash /tmp/sdlc312/verify.sh
$ git diff --numstat "$(git merge-base HEAD main)" -- scripts/sdlc.py
$ wc -l scripts/sdlc.py scripts/updates.py scripts/ci_reading.py scripts/upstream.py
$ sh -c 'git diff --numstat "$(git merge-base HEAD main)" -- scripts/sdlc.py | awk "{ exit !(\$2 - \$1 >= 600) }"'
$ git diff --quiet "$(git merge-base HEAD main)" -- hooks/ skills/ plugins/ scripts/trackers/ defaults/ templates/ guide/ .sdlc/config.toml docs/REFERENCE.md .claude-plugin/
$ uv run --quiet --script scripts/sdlc.py update --installed && uv run --quiet --script scripts/sdlc.py upstream && uv run --quiet --script scripts/sdlc.py status --json
