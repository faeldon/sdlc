# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 647e6a62-5bc4-4897-b6b5-1f4f85bd3466
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers/.sdlc/work/515-fold-copied-readers && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150
Exit: 0
Output:
    ## Alternatives rejected

    - **One exemption for both callers.** Leaving out every change folder at the landing would drop a stray in another change's folder from `_ship_args()`'s refusal. It would sit in the worktree until close stops on it. Leaving out only the cha
    - **The reader in `factory.py`.** That is the other place `landing.py` reaches without a pinned copy. But then what the landing stages would be decided outside `[review] sensitive`, and a one-line edit there would escape the deep review.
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

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers && cat .sdlc/work/515-fold-copied-readers/checks.md; head -30 .sdlc/work/515-fold-copied-readers/build/round-1.gate.md
Exit: 0
Output:
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 398.0
    Waited: 5.0
    Tree: unchanged

    Last 80 lines of its output:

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

### Call 3

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them tests/test_modules.py tests/test_factory_park.py tests/test_factory_decisions.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 16%]
    ........................................................................ [ 33%]
    ........................................................................ [ 50%]
    ........................................................................ [ 67%]
    ........................................................................ [ 84%]
    ..................................................................       [100%]
    426 passed in 88.03s (0:01:28)

### Call 4

Command:
    grep -rnE '_unseen_paths|_all_untracked_outside|_untracked_outside|^def (capped_park|shown_items|resolved_files|_terms)\(|parking\.capped_park|landing\.(shown_items|resolved_files)\(' plugins scripts docs AGENTS.md README.md | head; grep -n "def untracked_outside\|def decision_shown\|def conflicts_resolved\|def _main_terms" -r plugins scripts
Exit: 75
Output:
    515-fold-copied-readers: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 5

Command:
    grep -rnE '_unseen_paths|_all_untracked_outside|_untracked_outside|^def (capped_park|shown_items|resolved_files|_terms)\(|parking\.capped_park|landing\.(shown_items|resolved_files)\(' plugins scripts docs AGENTS.md README.md | head; grep -rn "def untracked_outside\|def decision_shown\|def conflicts_resolved\|def _main_terms" plugins scripts
Exit: 0
Output:
    scripts/run_records.py:428:def capped_park(park: dict, minutes: int) -> dict:
    scripts/run_records.py:966:def shown_items(lines: list[str]) -> list[str]:
    scripts/run_records.py:2159:def resolved_files(text: str) -> list[str]:
    scripts/run_records.py:2790:def _terms(home: Path) -> list[str]:
    plugins/factory/scripts/landing.py:271:def conflicts_resolved(folder: Path) -> list[str]:
    plugins/factory/scripts/landing.py:602:def decision_shown(folder: Path) -> list[str]:
    plugins/factory/scripts/landing.py:3191:def untracked_outside(entries: list[tuple[str, str]], root: Path, own: Path) -> list[str]:
    plugins/factory/scripts/factory.py:5939:def _main_terms(root: Path | None) -> list[str]:
    scripts/sdlc.py:2063:def conflicts_resolved(path: Path) -> list[str]:

