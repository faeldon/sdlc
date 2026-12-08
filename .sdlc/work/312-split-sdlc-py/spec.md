---
id: 312
slug: split-sdlc-py
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 312 — sdlc.py's self-contained jobs move into modules of their own · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Three jobs move: the update check, the base branch's CI reading, and upstream bugs. Each goes to its own module under `scripts/`. "The base" below is the commit the change branched from (`git merge-base HEAD main`, since this repo's `git.base` is `main`).

R1. `scripts/updates.py` defines the update check, and `sdlc.py` defines none of it, not even as an alias. The moved names are `cmd_update`, `hook_line`, `update_nudge`, `update_line`, `check_update`, `read_update_cache`, `_update_cache_path`, `installed_check`, `update_report`, `latest_release`, `_stale`, `UPDATE_CACHE`, `UPDATE_EVERY`, `RELEASE_TAG_RE` and `IN_PLACE_WHY`. `sdlc.py` still defines the readers that other modules share: `release_source`, `in_place`, `parse_installs`, `plugin_installs`, `most_specific`, `_scope_rank`, `SCOPE_ORDER`, `UPDATE_PLUGINS`, `UPDATE_MARKETPLACE`, `UPDATE_TIMEOUT`, `setup_nudge` and `cli_update`. `test_the_named_code_lives_in_its_module[updates]` checks the move. A new `test_the_update_check_lives_in_updates` checks that the shared readers stay. Either fails if a name is on the wrong side.

R2. `scripts/ci_reading.py` defines the CI reading, and `sdlc.py` defines none of it. The moved names are `base_ci`, `ci_problem`, `_ci_red_at`, `_ci_cache_path`, `_read_ci_cache`, `_write_ci_cache`, `CI_CACHE`, `CI_EVERY`, `CI_FRESH`, `CI_TIMEOUT`, `CI_STATES` and `CI_FAILED`. The check is `test_the_named_code_lives_in_its_module[ci_reading]`.

R3. `scripts/upstream.py` defines upstream bugs, and `sdlc.py` defines none of it. The moved names are `upstream_tracker`, `_upstream_path`, `upstream_info`, `parse_upstream_input`, `host_specifics`, `_layout`, `_cut_path`, `_cut_host`, `_tool_version`, `upstream_diagnostics`, `_fence`, `upstream_body`, `_upstream_record`, `_write_upstream_record`, `upstream_render` and `upstream_send`. The constants that move are `UPSTREAM_INPUT`, `UPSTREAM_RECORD`, `UPSTREAM_FIELDS`, `UPSTREAM_MARKER`, `UPSTREAM_TAIL`, `LEFT_OUT_NOTE`, `UPSTREAM_COMMON`, `UPSTREAM_GENERIC`, `UPSTREAM_SHORT`, `_URL_RE`, `_PATH_RE`, `_SCP_RE`, `_MENTION_RE`, `_TRAILER_RE`, `_SHA_RE`, `_ISSUE_REF_RE`, `_REMOTE_RE` and `_HELD`. `cli_upstream` stays in `sdlc.py`. The check is `test_the_named_code_lives_in_its_module[upstream]`.

R4. A branch named `DEFAULT_TRUNK` (`main`) is still one of the names `host_specifics()` leaves uncut. The default name now joins `UPSTREAM_COMMON` when the function runs, not when the module loads. A new `test_the_default_branch_is_still_a_common_name` fails if `main` shows up among the names to cut for a repo on `main`.

R5. Each module is loaded once by path, from `sdlc.py`, and imported nowhere. Each one's `sdlc` is bound to a live view of `sdlc.py`'s globals. Nothing a module evaluates while it loads reads `sdlc`. These tests check it, each with the three new modules added to its parameters:
- `test_the_modules_are_loaded_by_path`
- `test_the_modules_are_bound_live`
- `test_the_modules_read_nothing_while_loading`

R6. The rule for where each function lives holds for every module. A function moves when it is in the module's named set, or when only moved code calls it. Anything `sdlc.py` calls stays, as does anything the other bound modules call (`retro.py`, `board.py`, `closing.py`, and the other two new ones). `test_the_line_between_script_and_module_holds` checks it, with one `PAIRS` entry per new module, each listing the other bound modules as its siblings. Each new module is also added to `closing`'s siblings.

R7. Every command behaves exactly as before: the same JSON, the same refusals in the same words, the same caches and records. The behaviour suites pass with their assertions unchanged. These are `tests/test_update.py`, `tests/test_base_ci.py` and `tests/test_upstream.py`. Their diff against the base changes only references: `sdlc.<name>` becomes `sdlc.updates.<name>`, `sdlc.ci_reading.<name>` or `sdlc.upstream.<name>`, including where a monkeypatch target names one. The check is the Verification pipeline marked R7, which prints nothing. Then `./check.sh` passes as a whole.

R8. No test is removed, skipped or renamed. Every `def test_` name under `tests/` at the base is still there at the tip, and the diff adds no `skip` or `xfail`. The check is the Verification commands marked R8, which print nothing.

R9. The Windows rules cover each new module. `tests/test_windows.py`'s `SCRIPTS` lists all three. A new `test_every_core_module_is_a_windows_script` fails if one is missing.

R10. The source guards read each new module:
- the `main`-in-a-git-call guard and the `gh` guard, through `CORE` in `tests/test_sdlc.py`;
- the work-path guard, through `CORE` in `tests/test_work_folder.py`.

A new `test_the_source_guards_reach_the_new_modules` plants a bad line in each module's text and shows that each guard finds it.

R11. Each module's docstring is the contract for its rules. One test per module fails if the docstring lacks a token:
- `test_the_updates_docstring_holds_the_rules`: `sdlc-update.json`, `UPDATE_EVERY`, `git ls-remote`, `claude plugin list`, `hooks/hooks.json`, `exit 0`, `in place`;
- `test_the_ci_reading_docstring_holds_the_rules`: `sdlc-ci.json`, `ci()`, `unknown`, `never red`, `CI_EVERY`, `CI_FRESH`;
- `test_the_upstream_docstring_holds_the_rules`: `sdlc-upstream-input.md`, `sdlc-upstream.json`, `sdlc:host-bug:`, `allowlist`, `--render`, `--send`, `recorded_issues()`.

Each docstring also states where the module's line falls and how it is bound, naming `tests/test_modules.py` and `live view`.

R12. The docs point to each module instead of restating its rules:
- `AGENTS.md`'s **Modules loaded by path.** paragraph names `updates.py`, `ci_reading.py` and `upstream.py` among the bound modules.
- `AGENTS.md` names none of a new module's functions except the ones `sdlc.py` calls into, worked out from the source. So `check_update()` and `upstream_tracker()` are reworded to name their module.
- `docs/CONTRIBUTING.md`'s Layout table has a row for each module.

`AGENTS.md` still names `UPDATE_CACHE`, `CI_CACHE`, `UPSTREAM_INPUT` and `UPSTREAM_RECORD`, and still says "three writes made with no WAIT". `test_agents_md_names_every_state_write_and_factory_read` checks those, unchanged. A new `test_the_docs_point_to_the_new_modules` checks the rest.

R13. `sdlc.py` is measurably smaller. `git diff --numstat` against the base shows at least 600 more lines deleted than added in `scripts/sdlc.py`. The exact figure goes in the change's `notes.md`. The check is the Verification command marked R13.

R14. Nothing outside the scripts, the tests and the two docs changes. Against the base, `git diff --quiet` passes for all of these: `hooks/`, `skills/`, `plugins/`, `scripts/trackers/`, `defaults/`, `templates/`, `guide/`, `.sdlc/config.toml`, `docs/REFERENCE.md` and `.claude-plugin/`. So no tracker, skill, hook, default or `[review]` setting moves, and no path in `[review] sensitive` is touched. The check is the Verification command marked R14.

## Design

**Checked in the code before designing.**
- `closing.py` sets the pattern. `sdlc.py`'s `_load_closing()` loads it with `spec_from_file_location`, then sets `mod.sdlc = _Names(globals())`. The module declares `sdlc = None` and reads every shared name as `sdlc.<name>` when it runs. Its tests reach its own names as `sdlc.closing.<name>`.
- The three jobs are consecutive blocks of `sdlc.py`: `# --- updates` (from line 10614), `# --- CI on the base branch` (from line 10967), and the upstream block (from line 11080) up to `cli_upstream`. Together they are about 800 lines of the file's 12,291.
- These are the callers outside those blocks:
  - `status` calls `update_nudge()`, `ci_problem()`, `base_ci()` and `CI_EVERY`.
  - `preflight` and ship's question call `base_ci()` with `CI_FRESH`.
  - Ship's question calls `_ci_red_at()`.
  - Intake reads `UPSTREAM_MARKER`.
  - `retro.py` calls `sdlc.plugin_installs`.
  - The upstream code calls `release_source()`, `in_place()`, `plugin_installs()`, `most_specific()` and `UPDATE_TIMEOUT` from the updates block.
- Tests stand in for shared names on `sdlc` itself: `PLUGIN_DIR`, `plugin_installs`, `setup_nudge`, `subprocess.run` and `shutil.which`. Only one test stands in for a name that moves (`check_update`, in `tests/test_update.py`).

**The modules.** Each new file follows `closing.py`'s shape:
- a docstring that is its contract (R11);
- stdlib imports as whole modules (`import subprocess`, `import shutil`, `import os`), never `from subprocess import run`. A test's stand-in on `subprocess.run` or `shutil.which` patches the shared module object, so it still reaches the code. `platform` stays imported inside `upstream_diagnostics()`, as now;
- `sdlc = None`;
- then the moved code, unchanged apart from how it names what stays. A name that stays in `sdlc.py` is read as `sdlc.<name>` (for example `sdlc._ledger_dir`, `sdlc._git`, `sdlc.tracker`, `sdlc.plugin_version`, `sdlc._older`, `sdlc.PLUGIN_DIR`, `sdlc.CONFIG_KEYS`, `sdlc.ISSUE_LIMIT`). A name that moved with the code is read bare.

No module has a PEP 723 block, adds a dependency, or names `__file__`.

- **`updates.py`**: the update check, from `UPDATE_CACHE` to `cmd_update`. The block's opening comment becomes the docstring. The readers of the plugin's installs stay in `sdlc.py` under their own comment: `release_source()`, `in_place()`, `parse_installs()`, `plugin_installs()`, `most_specific()`, `_scope_rank()`, and the four constants they read. `retro.py` and `upstream.py` read them too, and the intent keeps in `sdlc.py` what other modules read. `hook_line()` reads `sdlc.setup_nudge`, so the stand-in in `tests/test_update.py` still reaches it.
- **`ci_reading.py`**: the whole CI block, its comment as the docstring. It isn't called `ci.py` because `ci` is already a local name in ship's question and in `status` (`ci["url"]`, `if ci := …`). A module of that name would be shadowed there.
- **`upstream.py`**: the whole upstream block, from `UPSTREAM_INPUT` to `upstream_send()`, its comment as the docstring.
  - `UPSTREAM_COMMON` drops `DEFAULT_TRUNK`, which it can't read while the module loads. `host_specifics()`'s `add()` tests against `{sdlc.DEFAULT_TRUNK, *UPSTREAM_COMMON}` when it runs, so the set is the same (R4).
  - `upstream_send()` takes the main lock as `sdlc.closing._main_lock(home)`.
  - `upstream_tracker()` still loads the GitHub tracker through `sdlc._tracker_module("github")`. The tracker's docstring ("loaded by path from `sdlc.py`… and by `upstream_tracker()`") stays true, so `scripts/trackers/github.py` isn't touched.

**Loading.** `sdlc.py` gets `_load_updates()`, `_load_ci_reading()` and `_load_upstream()` beside `_load_closing()`, each written the same way. Each module is bound at import as `updates`, `ci_reading` and `upstream`. None of them loads lazily the way the board does: `status` uses the first two on every run, and intake reads `upstream.UPSTREAM_MARKER`.

The call sites become:
- `updates.update_nudge(root)`;
- `updates.cmd_update(...)` in `cli_update`;
- `ci_reading.ci_problem(ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY), …)`;
- `ci_reading.base_ci(home, cfg, ci_reading.CI_FRESH)`;
- `ci_reading._ci_red_at(ci)`;
- `upstream.UPSTREAM_MARKER`;
- `upstream.upstream_info/render/send` in `cli_upstream`.

The `@command` adapters stay in `sdlc.py`, so `COMMANDS`, the retrospective's `surface`, `READ_ONLY` and `ALLOW_RULES` are unchanged.

**Tests.** `tests/test_modules.py` gets `UPDATES_NAMES`, `CI_READING_NAMES` and `UPSTREAM_NAMES` (R1–R3), plus a `SHARED_UPDATE_NAMES` set that must stay in `sdlc.py`. The new modules are added to the existing tests' parameters (R5, R6), along with the new tests R4 and R9–R12 name. In the three behaviour suites, only references change (R7). The source-guard lists and `SCRIPTS` gain the three paths (R9, R10).

**Edge cases.**
- **A stand-in for a moved function.** It must target `sdlc.<module>`. One on `sdlc` itself would set a name no code reads. R1–R3 forbid aliases, so such a test fails rather than passing silently.
- **A close handed off to the merged script, or ship running the change's own script.** Each script loads the modules next to it through `PLUGIN_DIR`. An old `sdlc.py` never loads a new module, and a new one never runs without its modules.
- **`update --hook`.** It still catches every exception and exits 0, now inside `updates.cmd_update`.

**Boundaries.**
- Always: the code moves unchanged, apart from how it names what it shares. The same commands, words, files and cache formats.
- Ask first: if R6's line test calls for moving a function not named here, or for keeping one named here in `sdlc.py`, the builder names it in its report rather than renaming or reshaping it.
- Never: a shim or alias left in `sdlc.py`, a test removed, skipped or renamed, or a change to a tracker, skill, hook, default, template, `[review]` setting or `docs/REFERENCE.md`. The setup drift, readiness and intake code isn't touched either.

## Contracts touched

- **Modules loaded by path (AGENTS.md).** Never imported, so that `uv run --script` and the tests find them the same way. Bound to a live view so that a test's stand-in reaches them. Each module's docstring is its contract. The three follow `closing.py` exactly (R5, R11), and AGENTS.md's paragraph gains them (R12).
- **The base branch: `git.base`.** No git call names `main`. `UPSTREAM_COMMON` still uses `DEFAULT_TRUNK`, the one name allowed, read when it runs. `test_no_git_call_names_main_itself` reads the new modules through `CORE` (R10).
- **`.sdlc/work/` paths come from `work_rel()`.** `_layout()` builds from `sdlc.HOST_DIR` and `DIR_RE`, as now. The work-path guard reads the new modules (R10).
- **Trackers.** Core renders and the tracker sends. Core never calls `gh`: `upstream.py` goes through the tracker's methods alone, and the `gh` guard reads it (R10). The tracker never reads `.sdlc/`, and it isn't touched.
- **Writes before a WAIT, and the three state writes with no WAIT.** `UPSTREAM_INPUT`, `UPSTREAM_RECORD`, `UPDATE_CACHE` and `CI_CACHE` keep their file names in the git common dir and their temp-file-then-`os.replace` writes. `upstream_send()` writes its record only under the main lock, after the yes, as now (R7).
- **Updates: the one hook.** `hooks/hooks.json` is unchanged and `update --hook` still exits 0 whatever happens (R7, R14). `plugin_installs()` stays "its one reader", in `sdlc.py`.
- **The Windows rules.** No module imported at the top exists on only one platform. Every text-mode `subprocess.run` names `encoding="utf-8"`. Every `write_text` passes `newline="\n"`. `test_windows.py` now reads the new modules (R9).
- **Script dependencies.** None added. The modules use the stdlib alone, so the PEP 723 block and `pyproject.toml` are unchanged. `tests/test_adoption.py`'s bare-repo run, in the gate, loads all three by path.
- **Releasing: shims.** No shim and no `RETIRED_KEYS` entry, so `.sdlc/deprecations.toml` gets nothing. No `@command` or config key changes.
- **One shape for the shipped docs, and `record`.** `defaults/`, `templates/` and `guide/` are untouched (R14), so `sdlc.py record` doesn't need to run.
- **`[review] sensitive`.** Read from the base branch. This change touches no path on it (R14), and it doesn't add one: see the questions.

None of these needs to change.

## Alternatives rejected

- **One module for all three.** It would mix jobs that share no state. A review or a `[review] sensitive` entry couldn't name one without the other two, and a change to the update check would reopen the upstream cutter.
- **Aliases in `sdlc.py`, so the tests keep `sdlc.<name>`.** A stand-in on an alias never reaches the module's own bare call, so those tests would check nothing while still passing. The 153 split rejected this for `closing.py` too.
- **Copying the shared names into each module at load** (`from`-style binding). Stand-ins wouldn't reach them, and `sdlc` is unbound while the module loads.
- **Pure modules like `metrics.py`, with nothing bound.** All three need `_git`, `_ledger_dir`, the config, the tracker loader and the lock. Passing each one in would rewrite every signature, and with it every test.
- **Moving the install readers into `updates.py`.** `retro.py` and `upstream.py` read them, so they'd reach across two modules (`sdlc.updates.plugin_installs`). The intent keeps what other modules read in `sdlc.py`.
- **Splitting setup's drift and readiness, or intake, now.** Readiness owns `READ_ONLY` and `ALLOW_RULES`, which setup, the permissions check and the tests read. `drift_pending()` and `setup_nudge()` are shared with `status` and the hook. `recorded_issues()` is read by preflight, ship and triage. None of them stands alone without most of its names crossing back. Each is a change of its own if wanted.
- **Naming the CI module `ci.py`.** `ci` is a local name in two of its callers.
- **Loading lazily, as the board does.** `status` and intake use these modules on every run, so a lazy load saves nothing. It would only give the tests a second path to reach the code.

## Verification

In the change's worktree, with `base=$(git merge-base HEAD main)`:

- `./check.sh`: ruff and the formatter are clean, every test passes, and `claude plugin validate --strict` is OK. This covers R1–R6 and R9–R12 through `tests/test_modules.py`, `tests/test_windows.py`, `tests/test_sdlc.py` and `tests/test_work_folder.py`, and R7's suites.
- `uv run --group dev pytest -q -m portable`: green. This is what CI's Windows job runs, and `test_modules.py` and `test_windows.py` are portable.
- R7, the assertions unchanged:
  `d=$(git diff -U0 "$base" -- tests/test_update.py tests/test_base_ci.py tests/test_upstream.py | grep -E '^[-+][^-+]' | sed -E 's/sdlc\.(updates|ci_reading|upstream)\b/sdlc/g'); diff <(printf '%s\n' "$d" | grep '^-' | cut -c2- | tr -d ' \n(),') <(printf '%s\n' "$d" | grep '^+' | cut -c2- | tr -d ' \n(),')`
  prints nothing. Stripping spaces, parentheses and commas absorbs a line the formatter rewraps once a reference grows.
- R8, no test removed:
  `comm -23 <(git grep -h -E '^\s*def test_\w+' "$base" -- tests/ | sed -E 's/^\s*def (test_\w+).*/\1/' | sort -u) <(git grep -h -E '^\s*def test_\w+' HEAD -- tests/ | sed -E 's/^\s*def (test_\w+).*/\1/' | sort -u)`
  prints nothing.
- R8, no test skipped: `git diff "$base" -- tests/ | grep -E '^\+.*(mark\.skip|pytest\.skip|mark\.xfail)'` prints nothing.
- R13: `git diff --numstat "$base" -- scripts/sdlc.py` shows deletions minus additions of at least 600. Write the figure, and `wc -l scripts/sdlc.py` before and after, in `notes.md`.
- R14: `git diff --quiet "$base" -- hooks/ skills/ plugins/ scripts/trackers/ defaults/ templates/ guide/ .sdlc/config.toml docs/REFERENCE.md .claude-plugin/` exits 0.

The person's checks, at ship's behaviour check, at their prompt:
- In this repo: `uv run --quiet --script scripts/sdlc.py status` shows the same sections as on the base.
- `sdlc.py update --installed` prints the in-place reason.
- `sdlc.py upstream` prints `own_repo: true` with the same `why`.

In a host with a cached install, a session start's hook line and `/sdlc:bug`'s rendered body read as before. None of these is a requirement's check.

