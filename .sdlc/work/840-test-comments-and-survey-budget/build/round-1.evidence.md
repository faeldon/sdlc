# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4a407246-3572-4467-af74-a2220f25a602
Task: build

### Call 1

Command:
    ls .sdlc/work/840-test-comments-and-survey-budget && cat .sdlc/work/840-test-comments-and-survey-budget/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Approach

    Nits taken in: 2027-01-01-16, 2027-01-01-22, 2027-01-01-25.

    1. **2027-01-01-16:** drop the count from `_factory_beside()`'s docstring, as `_beside()` in the same
       file already does. The nit asked for a corrected count; with none, the next module can't make it
       wrong.
    2. **2027-01-01-22:** add `tests/test_skills.py::test_survey_s_skill_stays_under_its_budget` to
       `STATIC`, beside the other skills' budgets.
    3. **2027-01-01-25:** reword the two comments: each figure was measured again at 817, whose cuts it
       doesn't count. Name the tests that do guard them: `test_begin_asks_git_for_no_changes_paths` and
       `TRAIN_GIT_BOUND` (`tests/test_train.py`),
       `test_a_change_below_the_bound_is_never_compared_with_its_base` (`tests/test_land_base.py`) and
       `test_a_change_entry_reads_its_parts_once_but_after_a_probe` (`tests/test_land_question.py`).
       Both limits stay: 254 plus 5% is 267 and 170 plus 10% is 187, which is already the measured figure
       plus the margin the nit asks for.
    ?? .sdlc/work/
    3dcb5903b Close 817-a-landing-records-what-made-it-ask
    700b96ee4 A landing records what made it ask, and drops the git reads it never uses
    1c8807811 Close 818-retro-skill-says-only-what-misleads

### Call 2

Command:
    grep -n "_factory_beside\|def _beside" -A8 tests/test_modules.py | head -40; cat tests/static_gate.py; grep -n "GIT_BOUND" -B6 -A2 tests/test_train_gate.py | head -60; grep -n "budgets" docs/CONTRIBUTING.md; grep -n "def test_.*budget" tests/test_skills.py
Exit: 0
Output:
    2041:READING_GIT_BOUND = 267
    2042-
    2043-
    --
    2065-# 395 with `git_memo` stood out; 146 on the base branch before 388, 142 with every command's memo
    2066-# and the base's `factory.toml` read once a commit (388 R9, its notes.md), and 142 still with 407's
    2067-# cuts to the readings. Measured again at 156 on 2026-12-20 (487), on the base after 484 landed,
    2068-# whose calls had grown to meet the old bound exactly: the bound is that plus 10%, so the next
    2069-# change that adds a git call to a landing step has room. Measured at 170 with 817's cuts to the
    2070-# landing's reads, the bound that plus 10%.
    2071:STEP_GIT_BOUND = 187
    215:the skills' budgets, AGENTS.md's shape and the term scan, which read files alone and take about
    304:its push, `remote_gate.py run` reads the mirror owner's budgets and this month's usage report, at
    601:| `plugins/factory/scripts/autopilot.py` | autopilot, its state, its loop, its holds and its budgets, loaded and bound as `landing.py` is and listed in `[review] sensitive` too |
    1639:def test_survey_s_skill_stays_under_its_budget() -> None:
    1648:def test_retro_s_skill_stays_under_its_budget() -> None:
    1973:def test_setup_s_skill_stays_under_its_budget() -> None:
    2134:def test_ship_s_skill_stays_under_its_budget() -> None:
    2152:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    2167:def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:

### Call 3

Command:
    grep -n "def test_begin_asks_git_for_no_changes_paths\|^TRAIN_GIT_BOUND" tests/test_train.py; grep -n "def test_a_change_below_the_bound_is_never_compared_with_its_base" tests/test_land_base.py; grep -n "def test_a_change_entry_reads_its_parts_once_but_after_a_probe" tests/test_land_question.py; grep -rn "STATIC\b" tests/*.py | grep -v static_gate.py | head
Exit: 0
Stages: 0 0 0
Output:
    508:def test_begin_asks_git_for_no_changes_paths(tmp_path, capsys, monkeypatch) -> None:
    1419:TRAIN_GIT_BOUND = 485
    1329:def test_a_change_below_the_bound_is_never_compared_with_its_base(tmp_path, monkeypatch) -> None:
    861:def test_a_change_entry_reads_its_parts_once_but_after_a_probe(tmp_path, monkeypatch) -> None:
    tests/conftest.py:94:    first, only the static tests `static_gate.STATIC` names (646)."""
    tests/conftest.py:141:    Under `--static` (646), every test but those `static_gate.STATIC` names is; an id it names
    tests/conftest.py:220:    """`items` cut to `static_gate.STATIC`, the rest deselected; refused, as a usage error, when
    tests/impact_gate.py:10:lacks, the static tests (`static_gate.STATIC`), the tests of the shape files in `ALWAYS_FILES` and
    tests/impact_gate.py:207:    always, static = set(ALWAYS_FILES), set(static_gate.STATIC)
    tests/test_impact_gate.py:120:        "static": static_gate.STATIC[0],
    tests/test_round_gate.py:284:STATIC, SUITE = STEPS[2], STEPS[3]
    tests/test_round_gate.py:326:    assert _steps(steps) == [STATIC, HELPER, *VALIDATES]
    tests/test_round_gate.py:335:    assert _steps(steps) == [STATIC, HELPER]
    tests/test_round_gate.py:344:    assert _steps(steps) == [STATIC, HELPER]

### Call 4

Command:
    for i in 1 2 3; do awk -v n=$i '/^```sh/{c++; f=(c==n); next} /^```/{f=0} f' .sdlc/work/840-test-comments-and-survey-budget/checks.md > /tmp/840c$i.sh; sh -e /tmp/840c$i.sh; echo "check $i exit $?"; done
Exit: 0
Output:
    check 1 exit 1
    check 2 exit 1
    check 3 exit 1

### Call 5

Command:
    for i in 1 2 3; do sh -e /tmp/840c$i.sh; echo "check $i exit $?"; done; uv run --group dev ruff check tests/test_modules.py tests/static_gate.py tests/test_train_gate.py && uv run --group dev ruff format --check tests/test_modules.py tests/static_gate.py tests/test_train_gate.py; uv run --group dev pytest -q --static 2>&1 | tail -3
Exit: 0
Output:
    check 1 exit 0
    check 2 exit 0
    check 3 exit 0
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 13ms
    All checks passed!
    3 files already formatted
    ..........                                                               [100%]
    10 passed, 785 deselected in 2.10s

### Call 6

Command:
    git grep -niE "(nine|ten|9|10) static|static tests" -- README.md docs/ AGENTS.md tests/conftest.py check.sh | head; git grep -n "all eight others\|817's cuts" | head
Exit: 0
Stages: 0 0
Output:
    check.sh:39:# unless a remote can't run. Every form but `--rest` and `--failed` with ids runs the static tests
    check.sh:91:# The static tests `tests/static_gate.py` names (646), in about 2 s, before any pytest run or
    check.sh:101:    echo "The remote gate couldn't run: the static tests are red here, so the remote wasn't" \
    docs/CONTRIBUTING.md:180:otherwise the round is exactly the one above. A test the map lacks, the static tests, the shape
    tests/conftest.py:94:    first, only the static tests `static_gate.STATIC` names (646)."""
    tests/conftest.py:98:        help="the static tests check.sh runs first: only those static_gate.py names",
    tests/test_train_gate.py:2040:# that plus 5%. Measured again at 254 at 817, the bound that plus 5%. 817's cuts to the landing's
    tests/test_train_gate.py:2074:# that plus 10%. 817's cuts to the landing's reads are not among the calls it counts, so it doesn't

