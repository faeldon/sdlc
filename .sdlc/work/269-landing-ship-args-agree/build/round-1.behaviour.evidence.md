# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8943eabe-a46b-408b-978e-05b5aa5cdba4
Task: review

### Call 1

Command:
    cd .sdlc/work/269-landing-ship-args-agree && ls && cat intent.md && cat build/round-1.gate.md | head -30; ls checks.md decisions.md 2>&1; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
    ls: checks.md: No such file or directory
    ls: decisions.md: No such file or directory

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/269-landing-ship-args-agree && sed -n 1,200p .sdlc/work/269-landing-ship-args-agree/spec.md; git diff --stat $(git merge-base HEAD HEAD~0) 2>&1 | tail -3; git log --oneline -3; git status --short | head
Exit: 0
Output:
    - `./check.sh` ends green: ruff, format, the full pytest run and `claude plugin validate --strict`.

    The person's check: watch the next real factory landing of a change that edits `scripts/sdlc.py`'s
    `ship` or `preflight` (this change itself doesn't, so it can't show it). It should reach
    `state: committed` and close with no hand ship. The `land` output should name no "ran the change's
    own code" for `ship`.

     tests/test_factory_decisions.py    |   2 +-
     tests/test_land.py                 | 126 +++++++++++++++++++++++++++++++++++--
     6 files changed, 145 insertions(+), 16 deletions(-)
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal
     M docs/CONTRIBUTING.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_factory_decisions.py
     M tests/test_land.py
    ?? .sdlc/work/269-landing-ship-args-agree/

### Call 3

Command:
    git diff plugins/ | head -150; uv run --group dev pytest -q tests/test_land.py tests/test_archive.py tests/test_train.py -n auto 2>&1 | tail -8
Exit: 0
Output:
             if code:
                 why = f"sdlc.py ship refused: {said.strip()[-500:]}"
                 plain = SHIP_REFUSED.format(id=folder.name.split("-")[0])
    @@ -1540,7 +1540,7 @@ def cmd_land(root: Path, ident: str, by: str) -> int:
             if why:
                 return _land_refused(root, folder, out, why, plain)
             factory._record_land(root, folder, "ship")
    -        code, _, said = factory._sdlc(["ship", folder.name, *flags], root)
    +        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
             if code:
                 why = f"sdlc.py ship refused: {said.strip()[-500:]}"
                 plain = SHIP_REFUSED.format(id=folder.name.split("-")[0])
    ........................................................................ [ 14%]
    ........................................................................ [ 29%]
    ........................................................................ [ 44%]
    ........................................................................ [ 59%]
    ........................................................................ [ 74%]
    .........................................................s.............. [ 88%]
    ......................................................                   [100%]
    485 passed, 1 skipped in 260.81s (0:04:20)

### Call 4

Command:
    uv run --group dev pytest -q tests/test_land.py -n 4 -rs 2>&1 | tail -5; grep -n "a-flag-only\|OWN_SCRIPT_ENV" tests/test_land.py | head
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [ 59%]
    .................................................                        [100%]
    121 passed in 77.00s (0:01:16)
    102:    assert factory.OWN_SCRIPT_ENV == sdlc.OWN_SCRIPT_ENV
    103:    assert factory.OWN_SCRIPT_ENV in factory.UNSET_FOR_SDLC
    1219:        "if sys.argv[1:2] == ['ship'] and '--a-flag-only-the-change-knows' not in sys.argv:\n"
    1220:        "    print('⚠  ship needs --a-flag-only-the-change-knows', file=sys.stderr)\n"

## Run 2

Session: 49527259-5759-49c3-abc7-fd746e38fed0
Task: mend

### Call 1

Command:
    cat .sdlc/work/269-landing-ship-args-agree/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/269-landing-ship-args-agree/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cat .sdlc/work/269-landing-ship-args-agree/intent.md; ls .sdlc/work/269-landing-ship-args-agree; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    ## Constraints

    - Close already hands itself to `main`'s script and then to the merged one (`_handoff()`); the fix
      keeps that handoff as it is.
    - `landing.py` and `closing.py` are `[review] sensitive`.

    ## Open questions

    - ~~Run the change's own `landing.py` for its landing (as close hands off to the change's own
      script), or have `ship` tell the landing which arguments it needs?~~ Resolved: neither; the
      landing's `ship` and `preflight` are pinned to the factory's own version (spec R1, R2).
    - ~~Is this repo the only one that can hit it, since only here does a landing run a change's own
      `sdlc.py`?~~ Resolved: yes, only `_own_repo()` hands off (spec's questions).
    build
    intent.md
    plan.md
    reviews
    runs
    spec.md

### Call 3

Command:
    cat .sdlc/work/269-landing-ship-args-agree/spec.md; ls .sdlc/work/269-landing-ship-args-agree/checks.md; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) HEAD
Exit: 0
Output:
    ```bash
    uv run --group dev pytest -q tests/test_land.py tests/test_archive.py tests/test_train.py -n auto
    ./check.sh
    ```

    Healthy output:
    - The R1–R4 and R6 tests pass, including the end-to-end R3 test (skipped only without `uv`).
    - The existing own-script tests in `tests/test_archive.py` (R5) and the close handoff test in
      `tests/test_train.py` (R4) pass unchanged.
    - `./check.sh` ends green: ruff, format, the full pytest run and `claude plugin validate --strict`.

    The person's check: watch the next real factory landing of a change that edits `scripts/sdlc.py`'s
    `ship` or `preflight` (this change itself doesn't, so it can't show it). It should reach
    `state: committed` and close with no hand ship. The `land` output should name no "ran the change's
    own code" for `ship`.

    ls: .sdlc/work/269-landing-ship-args-agree/checks.md: No such file or directory
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal

### Call 4

Command:
    git diff --stat main...HEAD; git status --short | head -20
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_factory_decisions.py
     M tests/test_land.py
    ?? .sdlc/work/269-landing-ship-args-agree/

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_archive.py tests/test_train.py -n auto -k "pinned or own_script or hands_off or handoff or landing_ships or owns_script_env or OWN_SCRIPT or runs_its_own or never_runs"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...........................                                              [100%]
    27 passed in 49.79s

### Call 6

Command:
    git diff plugins/factory/scripts/
Exit: 0
Output:
    @@ -1520,7 +1520,7 @@ def cmd_land(root: Path, ident: str, by: str) -> int:
             nits = factory.named_nits(root, folder)
             # Before ship stages the change's paths, so the step goes into the change's commit.
             factory._record_land(root, folder, "ship")
    -        code, _, said = factory._sdlc(["ship", folder.name, *flags], root)
    +        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
             if code:
                 why = f"sdlc.py ship refused: {said.strip()[-500:]}"
                 plain = SHIP_REFUSED.format(id=folder.name.split("-")[0])
    @@ -1540,7 +1540,7 @@ def cmd_land(root: Path, ident: str, by: str) -> int:
             if why:
                 return _land_refused(root, folder, out, why, plain)
             factory._record_land(root, folder, "ship")
    -        code, _, said = factory._sdlc(["ship", folder.name, *flags], root)
    +        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
             if code:
                 why = f"sdlc.py ship refused: {said.strip()[-500:]}"
                 plain = SHIP_REFUSED.format(id=folder.name.split("-")[0])

### Call 7

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_archive.py tests/test_train.py tests/test_factory_decisions.py -n auto -k "pinned or own_script or handoff or hands_off or runs_its_own" -v -p no:xdist
Exit: 4
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ERROR: usage: pytest [options] [file_or_dir] [file_or_dir] [...]
    pytest: error: unrecognized arguments: -n
      inifile: <path-to-clone>/.claude/worktrees/269-landing-ship-args-agree/pyproject.toml
      rootdir: <path-to-clone>/.claude/worktrees/269-landing-ship-args-agree

### Call 8

Command:
    uv run --group dev pytest tests/test_land.py tests/test_archive.py tests/test_train.py tests/test_factory_decisions.py -n 4 -k "pinned or own_script or handoff or hands_off or runs_its_own" -v
Exit: 0
Output:
    [gw1] [ 61%] PASSED tests/test_archive.py::test_main_runs_the_changes_own_script_or_carries_on[0]
    tests/test_archive.py::test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it[ship-new-flags]
    [gw3] [ 65%] PASSED tests/test_archive.py::test_main_runs_the_changes_own_script_or_carries_on[None]
    tests/test_archive.py::test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it[preflight]
    [gw0] [ 69%] PASSED tests/test_archive.py::test_no_handoff_when_the_running_copy_is_the_changes
    tests/test_archive.py::test_main_never_hands_off_a_command_that_only_reads
    [gw1] [ 73%] PASSED tests/test_archive.py::test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it[ship-new-flags]
    tests/test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold
    [gw3] [ 76%] PASSED tests/test_archive.py::test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it[preflight]
    tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock
    [gw0] [ 80%] PASSED tests/test_archive.py::test_main_never_hands_off_a_command_that_only_reads
    tests/test_factory_decisions.py::test_the_upgraded_record_pattern_is_a_pinned_copy
    [gw0] [ 84%] PASSED tests/test_factory_decisions.py::test_the_upgraded_record_pattern_is_a_pinned_copy
    [gw2] [ 88%] PASSED tests/test_archive.py::test_a_host_repo_never_hands_off[{not json]
    tests/test_archive.py::test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it[findings]
    [gw3] [ 92%] PASSED tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock
    [gw2] [ 96%] PASSED tests/test_archive.py::test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it[findings]
    [gw1] [100%] PASSED tests/test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold

    ============================= 26 passed in 11.30s ==============================

### Call 9

Command:
    grep -n "a_flag_only\|needs_uv" tests/test_land.py | head
Exit: 0
Output:
    37:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    217:@needs_uv
    297:@needs_uv
    331:@needs_uv
    359:@needs_uv
    386:@needs_uv
    420:@needs_uv
    489:@needs_uv
    515:@needs_uv
    580:@needs_uv

### Call 10

Command:
    uv run --group dev pytest tests/test_land.py -k "new_required or required_argument or only_the_change_knows or lands_a_change" -v -n 2
Exit: 5
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ============================= test session starts ==============================
    platform darwin -- Python 3.12.12, pytest-9.1.1, pluggy-1.7.0 -- <path-to-clone>/.claude/worktrees/269-landing-ship-args-agree/.venv/bin/python
    cachedir: .pytest_cache
    rootdir: <path-to-clone>/.claude/worktrees/269-landing-ship-args-agree
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    created: 2/2 workers
    2 workers [0 items]

    scheduling tests via LoadScheduling

    ============================ no tests ran in 0.88s =============================

### Call 11

Command:
    git diff tests/test_land.py | grep -n "^+def test_\|^+@"
Exit: 0
Output:
    12:+def test_the_factory_names_the_own_script_variable_as_sdlc_does() -> None:
    19:+@pytest.mark.portable
    20:+def test_a_pinned_sdlc_call_stops_the_own_script_handoff(tmp_path, monkeypatch) -> None:
    69:+@needs_uv
    70:+def test_the_landing_pins_every_ship_and_preflight_and_never_close(
    100:+@needs_uv
    101:+def test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory(tmp_path, capsys) -> None:
    131:+def test_every_landing_call_to_an_own_script_command_is_pinned() -> None:

### Call 12

Command:
    uv run --group dev pytest tests/test_land.py -k "wants_a_new_flag or pins_every_ship" -v -n 2
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ============================= test session starts ==============================
    platform darwin -- Python 3.12.12, pytest-9.1.1, pluggy-1.7.0 -- <path-to-clone>/.claude/worktrees/269-landing-ship-args-agree/.venv/bin/python
    cachedir: .pytest_cache
    rootdir: <path-to-clone>/.claude/worktrees/269-landing-ship-args-agree
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    created: 2/2 workers
    2 workers [2 items]

    scheduling tests via LoadScheduling

    tests/test_land.py::test_the_landing_pins_every_ship_and_preflight_and_never_close
    tests/test_land.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory
    [gw0] [ 50%] PASSED tests/test_land.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory
    [gw1] [100%] PASSED tests/test_land.py::test_the_landing_pins_every_ship_and_preflight_and_never_close

    ============================== 2 passed in 11.23s ==============================

