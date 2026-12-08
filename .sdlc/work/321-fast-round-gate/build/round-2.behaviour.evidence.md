# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 16f8d841-a171-4801-998c-15803718895e
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/321-fast-round-gate; ls .sdlc/work/321-fast-round-gate .sdlc/work/321-fast-round-gate/build .sdlc/work/321-fast-round-gate/reviews/*; git status --short; git log --oneline -5
Exit: 0
Output:
     M scripts/sdlc.py
     M tests/test_config_resolution.py
     M tests/test_factory.py
     M tests/test_factory_docs.py
     M tests/test_factory_gate.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_windows.py
    ?? .sdlc/round-tests.py
    ?? .sdlc/work/321-fast-round-gate/
    ?? round-check.sh
    ?? tests/test_round_tests.py
    ae1d52d6 Close 313-host-skill-cases
    c97a9847 A host declares its own skills' cases, and ship and the landing run them
    9557a43a Close 310-gate-faster
    d3a7487f The train reads git once per question, and the slow and drifted tests are pruned
    23e893be File 2026-12-08-19

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/321-fast-round-gate; ls .sdlc/work/321-fast-round-gate/checks.md; cat .sdlc/work/321-fast-round-gate/build/round-2.md
Exit: 0
Output:
    - **docs, `builder.md:60` and `:185`:** the round's gate is `check`, or `round_check` when the base branch sets one, marked `Scope: round`. The landing's gate always runs the full `check`. The advice to run named tests, and to use `factory.
    - **docs, the reviewer paragraph:** updated in `reviewer-code.md`, `arbiter.md` and the six other reviewers. In `reviewer-code.md`, `reviewer-test.md` and `reviewer-behaviour.md`, "the whole suite's result" now says that a `Scope: round` re

    ## Nits

    - **`run_digest()`:** it now takes the base branch's `round_check` when one is set, at all four places it is called. When it is unset the digest is unchanged. Pinned by `test_the_run_digest_covers_the_round_check_when_set`, which I saw fail
    - **The tests' helpers in the name graph:** pinned by `test_a_test_reaching_a_change_through_its_helpers_runs`, where a test reaches the changed function only through a helper in `tests/`.

    I wrote the new selector and script tests against code that was already fixed, so I didn't see them fail first. Instead I applied nine mutations, one per test, each removing what the test pins (the chain rule, the fixed-point loop, the comm

    On this change's own diff, the selector now picks 66 of 73 test files for `factory_records.py`, 67 for `factory.py` and 32 for `retro.py`. That is more than before, because the two fixes add callers that were wrongly dropped. plan.md's depa

    ## Decisions

    The two round-1 defaults, D1 (the skill clause) and D2 (scope-aware references), still stand. This round extends what D2 counts as a reference by the two reviewer fixes, and raises no new decision.

    ## Evidence

    $ uv run --group dev pytest -q -n 4 tests/test_round_tests.py tests/test_factory.py tests/test_factory_docs.py tests/test_prompts.py tests/test_factory_decisions.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.p
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .

### Call 3

Command:
    S=$(mktemp -d /tmp/beh321.XXXXXX) && git clone -q . "$S/repo" && git ls-files -m -o --exclude-standard -z | rsync -a --from0 --files-from=- ./ "$S/repo/" && cd "$S/repo" && git add -A && git -c user.name=t -c user.email=t@example.com commit -qm wip && git rev-parse HEAD && echo $S
Exit: 0
Output:
    d83706e1f1fc65f9588c8f411c0f37124c7ae5e5
    /tmp/beh321.QXPGOA
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 4

Command:
    cd /tmp/beh321.QXPGOA/repo && grep -n -A8 "^def _inherit_lock" scripts/closing.py; grep -n -A6 "^def pipeline_counts" scripts/factory_records.py | head; grep -n "^def cmd_ship" -A5 scripts/sdlc.py
Exit: 0
Output:
    4915-    root: Path,
    4916-    ident: str,
    4917-    leave: list[str] | tuple[str, ...] = (),
    4918-    fixed: list[str] | tuple[str, ...] = (),
    4919-    through: str | None = None,
    --
    9943:def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
    9944-                      closing: list[int], split: list[int], bugs: bool = False,
    9945-                      changed: list[str] | None = None) -> int:  # fmt: skip
    9946-    """Print ship's WAIT question for a change, from what its Step 4 decided, its findings.md, and
    9947-    what its diff touches, CI on the base's tip (`base_ci()`), the review rounds in its ship
    9948-    marker (`review_rounds_of()`) and a factory run's open defaults
    --
    10022:def cmd_ship_preview(root: Path, ident: str, changed: list[str] | None = None) -> int:
    10023-    """Print ship's WAIT preview for a change (`ship_preview()`), refusing a findings.md that won't
    10024-    read, or a `changed` id that isn't an open default, as its question does. Writes nothing."""
    10025-    path = _one_change(root, ident)
    10026-    if path is None:
    10027-        return 1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 5

Command:
    cd /tmp/beh321.QXPGOA/repo && python3 -c "
    p='scripts/closing.py';s=open(p).read();open(p,'w').write(s.replace('    key = str(_lock_path(home))\n    if held != key:','    key = str(_lock_path(home))\n    if held == key:',1))" && SDLC_CHANGED=scripts/closing.py SDLC_FORK=$(git rev-parse HEAD) uv run --quiet --script .sdlc/round-tests.py > ../picked.txt; echo $?; wc -l ../picked.txt; grep -E "test_(cleanup|push|close|adoption)" ../picked.txt; git checkout -q scripts/closing.py
Exit: 0
Output:
    0
          33 ../picked.txt
    tests/test_adoption.py
    tests/test_cleanup.py
    tests/test_push.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 6

Command:
    cd /tmp/beh321.QXPGOA/repo && python3 -c "
    import importlib.util,pathlib
    s=importlib.util.spec_from_file_location('rt','.sdlc/round-tests.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    r=pathlib.Path('.')
    print('_pipeline' in m.callers(r,{'pipeline_counts'}))
    c=m.callers(r,{'cmd_ship'});run={v for d,v in m.commands(r).items() if d in c};print(sorted(run))
    " && python3 -c "
    p='scripts/sdlc.py';s=open(p).read();i=s.index('def cmd_ship(');j=s.index('\"\"\"',i)+3;open(p,'w').write(s[:j]+'x '+s[j:])" && SDLC_CHANGED=scripts/sdlc.py SDLC_FORK=$(git rev-parse HEAD) uv run --quiet --script .sdlc/round-tests.py > ../ship.txt; wc -l ../ship.txt; grep -E "test_ship_(rounds|marker)" ../ship.txt; git checkout -q scripts/sdlc.py
Exit: 0
Output:
    True
    ['ship']
          43 ../ship.txt
    tests/test_ship_marker.py
    tests/test_ship_rounds.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 7

Command:
    cd /tmp/beh321.QXPGOA/repo && git branch --show-current; git branch -a; grep -n -B3 -A8 "round_check" .sdlc/config.toml; uv run --quiet --script plugins/factory/scripts/factory.py gate --help
Exit: 0
Output:
    9-# `.sdlc/round-tests.py` picks. The landing's tip gate, ship and CI still run check.sh in full.
    10:round_check = "./round-check.sh"
    11-
    12-[docs]
    13-# The invariants live in AGENTS.md under "Invariants the tests enforce". The root CLAUDE.md only
    14-# imports it (`@AGENTS.md`), so pinned here: the policy is the file that holds them.
    15-policy = "AGENTS.md"
    16-# A diff that changes what sdlc.py reads or does can make any of these false: the README (what a
    17-# user does), docs/REFERENCE.md (every key and default) and docs/CONTRIBUTING.md (how it's built).
    18-context = ["AGENTS.md", "README.md", "docs/REFERENCE.md", "docs/CONTRIBUTING.md"]
    usage: factory.py gate [-h] [--land] [--build] id

    positional arguments:
      id

    options:
      -h, --help  show this help message and exit
      --land      on the change as a landing rebased it
      --build     with --land: [commands] build, at a train's tip
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 8

Command:
    cd /tmp/beh321.QXPGOA/repo && export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.com && cp -R .sdlc/work/321-fast-round-gate ../folder && git checkout -q -b main && git rm -rq .sdlc/work/321-fast-round-gate && git commit -qm base && git checkout -q -B 321-fast-round-gate && mkdir -p .sdlc/work/321-fast-round-gate && cp ../folder/intent.md ../folder/spec.md ../folder/plan.md .sdlc/work/321-fast-round-gate/ && printf '\n# a neutral comment\n' >> tests/test_suite_shape.py && echo hello > zz-sample.txt && git add -A && git commit -qm change && git log --oneline -3
Exit: 0
Output:
    afd46acd change
    b6dd72d2 base
    d83706e1 wip
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 9

Command:
    cd /tmp/beh321.QXPGOA/repo && uv run --quiet --script plugins/factory/scripts/factory.py gate 321
Exit: 1
Output:
    {
      "refusals": [
        "no builder report yet: build/round-1.md comes first"
      ]
    }

### Call 10

Command:
    cd /tmp/beh321.QXPGOA/repo && mkdir -p .sdlc/work/321-fast-round-gate/build && printf 'A scratch build.\n' > .sdlc/work/321-fast-round-gate/build/round-1.md
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 11

Command:
    cd /tmp/beh321.QXPGOA/repo && uv run --quiet --script plugins/factory/scripts/factory.py gate 321
Exit: 1
Output:
    {
      "change": "321-fast-round-gate",
      "round": 1,
      "attempt": 1,
      "verdict": "FAIL",
      "exit": "1",
      "seconds": 0.7,
      "waited": 0.0,
      "slot": 0,
      "tree": "unchanged",
      "scope": "round",
      "to": ".sdlc/work/321-fast-round-gate/build/round-1.gate.md"
    }

### Call 12

Command:
    cat /tmp/beh321.QXPGOA/repo/.sdlc/work/321-fast-round-gate/build/round-1.gate.md
Exit: 0
Output:
    Command: ./round-check.sh
    Scope: round
    Build: 29473bf110388d23
    Exit: 1
    Seconds: 0.7
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

        All checks passed!
        unformatted: File would be reformatted
          --> tests/test_suite_shape.py:57:1
           |
        56 |
        57 +
        58 | # a neutral comment
           |

        1 file would be reformatted

### Call 13

Command:
    cd /tmp/beh321.QXPGOA/repo && python3 -c "
    p='tests/test_suite_shape.py';s=open(p).read();open(p,'w').write(s.replace('\n\n# a neutral comment\n','\n\n\n# a neutral comment\n'))"
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 14

Command:
    cd /tmp/beh321.QXPGOA/repo && uv run --quiet --script plugins/factory/scripts/factory.py gate 321
Exit: 0
Output:
    {
      "change": "321-fast-round-gate",
      "round": 1,
      "attempt": 2,
      "verdict": "PASS",
      "exit": "0",
      "seconds": 23.6,
      "waited": 0.0,
      "slot": 0,
      "tree": "unchanged",
      "scope": "round",
      "to": ".sdlc/work/321-fast-round-gate/build/round-1.gate.md"
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 15

Command:
    uv run --group dev pytest -q -n 4 tests/test_round_tests.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_retro.py tests/test_config_resolution.py tests/test_factory_docs.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 24%]
    ........................................................................ [ 37%]
    ........................................................................ [ 49%]
    ........................................................................ [ 62%]
    ........................................................................ [ 74%]
    ........................................................................ [ 86%]
    ........................................................................ [ 99%]
    ....                                                                     [100%]
    580 passed in 64.51s (0:01:04)

### Call 16

Command:
    grep -n "round_check" docs/REFERENCE.md; grep -n "round_check\|Scope: round" plugins/factory/agents/*.md; grep -n "def test_\|FAIL_ON" tests/test_round_tests.py
Exit: 0
Output:
    211:def test_a_changed_test_runs(repo) -> None:
    213:    _write(repo, "tests/test_new.py", "def test_it():\n    pass\n")
    219:def test_a_test_that_runs_a_script_whole_follows_every_script(repo) -> None:
    230:def test_a_text_path_selects_the_tests_naming_it(repo) -> None:
    240:def test_the_always_run_set_always_runs(repo) -> None:
    250:def test_an_untracked_script_counts_whole(repo) -> None:
    253:    _write(repo, "tests/test_fresh.py", "def test_it():\n    assert brand_new\n")
    260:def test_a_script_that_wont_parse_runs_the_tests_naming_it(repo) -> None:
    266:def test_main_prints_the_selection_one_a_line(repo, capsys, monkeypatch) -> None:
    272:    _write(repo, "tests/test_other.py", "def test_it():\n    assert other is not None\n")
    297:# Fails, with FAKE_EXIT, only on a call whose argv holds FAIL_ON (set empty, every call).
    299:  *"${FAIL_ON-<none>}"*) exit "${FAKE_EXIT:-1}" ;;
    331:def test_round_check_delegates_without_its_inputs(tmp_path) -> None:
    336:    failing = {**env, "SDLC_CHANGED": "a.py", "FAIL_ON": "", "FAKE_EXIT": "3"}
    340:def test_round_check_runs_its_steps_in_order(tmp_path) -> None:
    360:    code, log = _run(here, {**env, "SDLC_CHANGED": "README.md", "FAIL_ON": "round-tests",
    365:def test_round_check_has_no_tolerance_for_pytests_exit_5(tmp_path) -> None:
    369:    env = {**env, "SDLC_CHANGED": "README.md", "SDLC_FORK": "abc", "FAIL_ON": "pytest",
    376:def test_round_check_with_no_changed_path_runs_the_always_set_and_validates(tmp_path) -> None:
    392:def test_this_repo_sets_and_guards_its_round_check() -> None:

### Call 17

Command:
    rm -rf /tmp/beh321.QXPGOA && git status --short | wc -l
Exit: 0
Output:
          34

### Call 18

Command:
    uv run --group dev pytest -q -n 4 tests/test_round_tests.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_retro.py tests/test_config_resolution.py tests/test_factory_docs.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 24%]
    ........................................................................ [ 37%]
    ........................................................................ [ 49%]
    ........................................................................ [ 62%]
    ........................................................................ [ 74%]
    ........................................................................ [ 86%]
    ........................................................................ [ 99%]
    ....                                                                     [100%]
    580 passed in 65.08s (0:01:05)

### Call 19

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/agents/reviewer-ux.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/factory_records.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/test_config_resolution.py
     M tests/test_factory.py
     M tests/test_factory_docs.py
     M tests/test_factory_gate.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_windows.py
    ?? .sdlc/round-tests.py
    ?? .sdlc/work/321-fast-round-gate/
    ?? round-check.sh
    ?? tests/test_round_tests.py

