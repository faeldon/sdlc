# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 17a1a454-f449-4f2e-ba38-5f5d60a7d167
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers; D=.sdlc/work/515-fold-copied-readers; ls -R $D; cat $D/intent.md $D/spec.md $D/checks.md $D/decisions.md $D/build/round-1.gate.md
Exit: 1
Output:
          ❯ agents: sdlc-factory:builder
          ❯ agents: sdlc-factory:intent-writer
          ❯ agents: sdlc-factory:resolver
          ❯ agents: sdlc-factory:reviewer-behaviour
          ❯ agents: sdlc-factory:reviewer-code
          ❯ agents: sdlc-factory:reviewer-docs
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (7)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/515-fold-copied-readers/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers; git diff db3e5108d36f0a9f6e11adc67c66c2d8d1616a2e...HEAD --stat; git status --short
Exit: 0
Output:
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/515-fold-copied-readers/runs/step.md    |    6 +
     .sdlc/work/515-fold-copied-readers/spec.md         |  156 +++
     docs/CONTRIBUTING.md                               |    2 +-
     plugins/factory/scripts/factory.py                 |   45 +-
     plugins/factory/scripts/landing.py                 |   80 +-
     plugins/factory/scripts/parking.py                 |   21 +-
     plugins/factory/scripts/run_state.py               |    8 +-
     scripts/run_records.py                             |   29 +-
     tests/test_factory_decisions.py                    |    4 +-
     tests/test_factory_gate.py                         |   19 +
     tests/test_land.py                                 |   71 +-
     tests/test_modules.py                              |   65 +-
     45 files changed, 2617 insertions(+), 177 deletions(-)
     M .sdlc/work/515-fold-copied-readers/build/land-accept.md
     M .sdlc/work/515-fold-copied-readers/runs/land-step.md
     M .sdlc/work/515-fold-copied-readers/runs/land-times.jsonl
     M .sdlc/work/515-fold-copied-readers/runs/machine-use.jsonl
     M .sdlc/work/515-fold-copied-readers/runs/reviewer-behaviour.sessions
     M .sdlc/work/515-fold-copied-readers/runs/session-start.jsonl

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers; cat .sdlc/work/515-fold-copied-readers/spec.md
Exit: 0
Output:
    - **A pure filter over a list of paths, each caller keeping its own git listing.** The gate's `ls-files` would stay. The exemptions would be shared, but there would still be two sources of the list. One source makes "the gate counts what th
    - **Keeping each merged name as a same-name wrapper, and teaching `test_no_record_reader_is_defined_twice` to tell a wrapper from a copy.** That would mean an AST rule for "delegates", which is fragile. A new name is simpler, and keeps `KEP
    - **Renaming the five that mean different things, to empty `KEPT_APART`.** For example, `run_records.landing()` → `landing_in_flight()`. The board, `status` and close call it, and the intent asks to keep these apart, not to rename them.
    - **Merging `_whole` as `run_records._whole(v) and v > 0`.** It is one line, it means something different, and merging gains nothing.
    - **One change per pair, as the seed proposed.** Each of the four merges is a rename plus a call, and three of them touch `landing.py`. One change gets one deep review of it. The five left apart differ in meaning, so no per-pair seed is lef
    - **The subtraction: deleting `_untracked_outside()` and nothing else.** That is in this change (R4). But on its own it leaves the gate's copy, which is the one that drifts.

    ## Verification

    - `./check.sh` passes: ruff, format, the full suite, `claude plugin validate --strict`.
    - `uv run --group dev pytest -q -n auto --dist worksteal tests/test_land.py tests/test_factory_gate.py tests/test_modules.py tests/test_factory_park.py tests/test_factory_decisions.py tests/test_train.py` passes, the two new tests included
    - `checks.md` `## The copied readers are gone` exits 0 when this finds nothing:

      `grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|^def (capped_park|shown_items|resolved_files|_terms)\(' plugins/factory/scripts`
    - `checks.md` `## No doc names a removed reader` exits 0 when this finds nothing:

      `grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|parking\.capped_park|landing\.(shown_items|resolved_files)\(|factory\.py.s `?_terms' AGENTS.md README.md docs plugins scripts`

      The `factory.py`'s `_terms` form is the one `run_records.py`'s docstring uses today.
    - Nothing here is a person's check. No paid run, no deploy and no manual pass is needed.

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers; git diff db3e5108d36f0a9f6e11adc67c66c2d8d1616a2e...HEAD -- plugins scripts docs tests
Exit: 0
Output:
    -def _unseen_paths(root: Path) -> list[str]:
    -    """The untracked paths in checkout `root` outside the change folders and the id counter `new`
    -    writes beside them (`COUNTER`, untracked until ship commits it) (484): what a check reading
    -    git's index can't see until they are committed. [] when git can't say."""
    -    work = work_rel(root) + "/"
    -    found = _git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
    -    return [p for p in found if p and not p.startswith(work) and p != COUNTER]
    -
    -
     def _changed_paths(root: Path, base: str) -> list[str]:
         """The paths `_changed_with_fork()` gives."""
         return _changed_with_fork(root, base)[1]
    @@ -5945,36 +5936,24 @@ def _placeholders(text: str, root: Path) -> str:
         return _defused(text, root)


    -def _terms(root: Path | None) -> list[str]:
    ...
    </persisted-output>

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers; D=.sdlc/work/515-fold-copied-readers; cat $D/checks.md $D/findings.md $D/decision.md $D/build/round-1.md $D/reviews/round-1/behaviour.md
Exit: 0
Output:
    ## Notes
    - The gate record `build/round-1.gate.md` is `GATE: PASS` for `./check.sh --round`, with scope `round`. I did not rerun the gate.
    - I ran the new tests and the suites the spec's Verification names. They all pass: 426 tests, including `test_one_reader_lists_the_untracked_paths_outside_a_change` (R1), `test_the_gate_counts_untracked_paths_as_the_landing_reads_them` (R2)
    - I did not run `tests/test_train.py` or the existing `tests/test_land.py` tests R3 cites. The gate record covers them.
    - The first grep exited 75 because the machine's slots stayed short, so it never ran. I ran it again and it did.
    - Reading the source, I found these:
      - `landing.untracked_outside`, `landing.decision_shown`, `landing.conflicts_resolved` and `factory._main_terms` exist.
      - `landing.py` defines `untracked_outside`, so `factory.py` doesn't.
      - `run_records.py` still defines `capped_park`, `shown_items`, `resolved_files` and `_terms`. That is the intended single definition.
      - No `_unseen_paths`, `_all_untracked_outside` or `_untracked_outside` remains in `plugins`, `scripts`, `docs`, `AGENTS.md` or `README.md`.
    - `checks.md`, read and not run:
      - **`## The copied readers are gone`:** I expect it to exit 0. Nothing in `plugins/factory/scripts` matches its pattern. The only `def` hits are in `scripts/run_records.py`, outside the folder it searches.
      - **`## No doc names a removed reader`:** I expect it to exit 0. My own grep of the same names, plus `parking.capped_park` and `landing.(shown_items|resolved_files)(`, found nothing in the docs, plugins or scripts. I did not search for it

    ## Evidence
    ```
    $ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them tests/test_modules
    $ grep -rnE '_unseen_paths|_all_untracked_outside|_untracked_outside|^def (capped_park|shown_items|resolved_files|_terms)\(|parking\.capped_park|landing\.(shown_items|resolved_files)\(' plugins scripts docs AGENTS.md README.md | head; grep
    ```

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers; git diff db3e5108d36f0a9f6e11adc67c66c2d8d1616a2e...HEAD -- plugins scripts; git log --oneline -5; cat .sdlc/work/515-fold-copied-readers/build/land-accept.md; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    Verdict: PASS
    Build: f4bf101af32536f2

    - The copied readers are gone: exit 0, passed
        (no output)
    - No doc names a removed reader: exit 0, passed
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: 36e715d5ffe6876c
    By: train

    - The copied readers are gone: exit 0, passed
        (no output)
    - No doc names a removed reader: exit 0, passed
        (no output)
    cpus=1

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers; grep -n "def _status_entries" -A30 plugins/factory/scripts/landing.py; grep -rnw -e _unseen_paths -e _all_untracked_outside -e _untracked_outside plugins scripts tests docs AGENTS.md README.md; grep -rnE '(factory|landing|parking)\.(_terms|shown_items|resolved_files|capped_park)\b' plugins scripts tests docs
Exit: 0
Output:
    2916-    i = 0
    2917-    while i < len(entries):
    2918-        entry = entries[i]
    2919-        if len(entry) > 3:
    2920-            found.append((entry[:2], entry[3:]))
    2921-            if entry[0] in "RC":
    2922-                i += 1
    2923-        i += 1
    2924-    return found
    2925-
    2926-
    2927-def _z_listing(root: Path, *args: str) -> list[str] | None:
    2928-    """The `\\0`-separated fields a git listing prints in `root`, read as git printed them: never
    2929-    through `_git()`, whose strip takes a leading space. None when git fails."""
    2930-    return factory._git_z(root, *args)
    2931-
    2932-
    2933-def _amend_record(
    2934-    root: Path, folder: Path, also: list[str] = (), message: str | None = None
    2935-) -> str | None:

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers; grep -rnE '\b(_terms|shown_items|resolved_files|capped_park)\b' plugins/factory/scripts tests scripts | grep -v '^scripts/run_records.py'
Exit: 0
Output:
    plugins/factory/scripts/run_state.py:589:    (`run_records.capped_park()`), or None: none, a gate's, or one `_park_state()` already
    plugins/factory/scripts/run_state.py:598:    return factory.run_records.capped_park(park, cfg["park"]["deadline"])
    plugins/factory/scripts/parking.py:21:`capped_park()`, the one cut `status` and the board read by too), so a change can't give its own
    plugins/factory/scripts/parking.py:198:    to the base branch's (`run_records.capped_park()`), whether it is `expired` at `now`, and
    plugins/factory/scripts/parking.py:208:    park = factory.run_records.capped_park(park, cfg["park"]["deadline"])
    plugins/factory/scripts/landing.py:274:    by `run_records.resolved_files()` (515 R7), the file read strictly as UTF-8: the name and
    plugins/factory/scripts/landing.py:277:    return factory.run_records.resolved_files(
    plugins/factory/scripts/landing.py:605:    decision's: its `- SHOWN:` notes as `run_records.shown_items()` reads them (515 R6), the file
    plugins/factory/scripts/landing.py:610:    return factory.run_records.shown_items(path.read_text(encoding="utf-8").splitlines())
    plugins/factory/scripts/factory.py:5940:    """The regexes in the main checkout's `TERMS_FILE` (`run_records._terms()`, 515 R8), that
    plugins/factory/scripts/factory.py:5946:    return run_records._terms(checkouts[0] if checkouts else root)
    tests/test_factory_decisions.py:2401:        sdlc.run_records.shown_items(
    tests/test_land.py:2602:    `conflicts_resolved()` does, through `run_records.resolved_files()`: each `- ` line's path,
    tests/test_modules.py:1790:    "_terms", "placeholders", "timed_rows", "land_sinces", "autonomy_counts", "spend_rows",
    tests/test_modules.py:1791:    "read_gate_attempts", "resolved_files", "pipeline_counts", "specifying",
    tests/test_modules.py:1803:    "capped_park",
    tests/test_modules.py:1816:    "RECONSIDER_KEEP", "look_risk", "question_lines", "shown_items", "approver_line",
    tests/test_modules.py:2570:    blocking line; `look_mark()` reads the factory's look answers. `shown_items()` is one
    tests/test_modules.py:2867:    kept_apart = {"open_ledger", "_terms"}
    scripts/sdlc.py:2067:    return run_records.resolved_files(

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers; uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_land.py::test_land_commits_the_builds_new_file_and_refuses_a_stray tests/test_land.py::test_land_without_a_snapshot_refuses_an_untracked_path tests/test_land.py::test_a_landing_leaves_out_what_the_base_ignores tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit tests/test_train.py::test_a_relanded_close_never_commits_a_staged_stray tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths tests/test_factory_gate.py::test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder tests/test_factory_park.py tests/test_factory_decisions.py::test_shown_lines_read_in_every_shape tests/test_land.py::test_shown_notes_are_asked_shown_and_committed tests/test_land.py::test_the_landings_resolutions_are_the_ones_sdlc_reads tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 30%]
    ........................................................................ [ 60%]
    ........................................................................ [ 91%]
    .....................                                                    [100%]
    237 passed in 56.18s

