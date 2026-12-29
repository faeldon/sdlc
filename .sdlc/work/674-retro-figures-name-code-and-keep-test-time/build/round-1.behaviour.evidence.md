# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2a30c1e0-531d-4578-a0c5-fd7ae233cae9
Task: review

### Call 1

Command:
    cd .sdlc/work/674-*; ls; cat intent.md; cat spec.md 2>/dev/null | head -120; cat build/round-1.gate.md | head -30; cat checks.md; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
      the top 10 pairs was code with code. Both read the last 30 closed changes (`ARCH_LOOKBACK`),
      against 124 closed since the last retrospective.
    - **Its report keeps no test time.** None of the 8 committed reports under `.sdlc/retros/` has a
      Tests section, so no retrospective can say whether the suite grew or which file's share rose.
    - **In this repo the timed pass never finishes.** `retro.test_times` runs the whole suite under a
      600 second limit; the suite takes 7 min 48 s on a quiet machine and longer while factory runs
      hold it, and the direction doc records that it "ran out its 600 seconds again". No test has
      been named for its time.
    - **Nothing shows what a code unit costs the tests.** A measured run started 576,501 child
      processes; the largest rows were test code itself (60,527), `factory.py:_changed_with_fork`
      (35,795) and `sdlc.py:_config_at` (23,550), and the fake `gh` was started 16,484 times. A
      process count held within 0.2% across two machines where seconds differed 2.7 times. No list
      the retrospective prints shows any of it.

    ## Outcome

    For any host:

    ...
    </persisted-output>

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/674-*/.sdlc/work/674-*; sed -n 40,400p intent.md | head -60; echo =====SPEC; cat spec.md | head -150; echo ====CHECKS; cat checks.md; echo ===GATE; head -20 build/round-1.gate.md
Exit: 0
Output:
      the machine, read from a report a full run left. With that report missing or stale the state is
      `failed` with the reason, never old figures.
    - The report's `## Indicators` holds `test processes` rows per code unit, with a row for the
      tests' own starts and one for each stand-in program. A missing or stale tally reads
      `failed: exited N`, never zero.

    - **Moves O4:** the retrospective's architecture pass and its next direction can cite the code
      unit and the test file that cost most, from figures the committed report keeps.

    ## Adds or removes

    It adds a report section (`## Tests` in `templates/retro.md`), a per-kind cut of two existing
    lists, a pure function that sums a JUnit report per file, and reference guidance; and, in this
    repo, one measuring module under `tests/`, one script under `.sdlc/` and a changed
    `retro.test_times` command. It adds no skill, command, config key, guide, agent or status nudge.

    A host's own indicator row for total test seconds would need no plugin change, but it would not
    do in place of the Tests section: an indicator row is one number, so it cannot carry the top
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/674-*; D=$(ls -d .sdlc/work/674-*); grep -n '^## \|^### \|^- \*\*R\|^R[0-9]' $D/spec.md | head -60; echo; head -15 $D/build/round-1.gate.md; echo; grep -n '^## ' $D/checks.md; git status --short | head -20; git diff --stat main...HEAD 2>/dev/null | tail -20
Exit: 0
Output:
    34:## No gate loads the tally
    46:## This repo's retro reads the kept record
    56:## Contributing names the suite record
     M .sdlc/config.toml
     M .sdlc/setup.json
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/indicators.py
     M scripts/retro.py
     M skills/retro/SKILL.md
     M templates/retro.md
     M tests/test_indicators.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_windows.py
    ?? .sdlc/suite-cost.py
    ?? .sdlc/work/674-retro-figures-name-code-and-keep-test-time/
    ?? tests/suite_tally.py
    ?? tests/test_suite_cost.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/674-*; D=$(ls -d .sdlc/work/674-*); sed -n 16,48p $D/spec.md; sed -n 102,140p $D/spec.md; cat $D/checks.md
Exit: 0
Output:
    R22: this repo's own config, which only an edit back could change.

    ```sh
    grep -qF 'test_times = ["uv run --quiet --script .sdlc/suite-cost.py times"]' .sdlc/config.toml
    grep -A3 '^indicators = \[' .sdlc/config.toml | tail -1 | grep -qF '"uv run --quiet --script .sdlc/suite-cost.py processes",'
    grep -qzE 'within[[:space:]]+two[[:space:]]+days[[:space:]]+of[[:space:]]+a[[:space:]]+retrospective' .sdlc/config.toml
    ```

    ## Contributing names the suite record

    R23: prose beside the impact map's rebuild under *The gate*, which only an edit back could take out.
    The first grep keeps it there: from the map's build command to the record's, no `#`, so no
    heading, comes between.

    ```sh
    grep -qzE 'tests/impact_map\.py[[:space:]]+build`([^#]|[[:space:]])*uv[[:space:]]+run[[:space:]]+--group[[:space:]]+dev[[:space:]]+python[[:space:]]+tests/suite_tally\.py[[:space:]]+build' docs/CONTRIBUTING.md
    grep -qzE 'outside[[:space:]]+any[[:space:]]+gate' docs/CONTRIBUTING.md
    grep -qzE "test's[[:space:]]+own[[:space:]]+process[[:space:]]+starts" docs/CONTRIBUTING.md
    grep -qzE 'within[[:space:]]+two[[:space:]]+days[[:space:]]+before[[:space:]]+a[[:space:]]+retrospective' docs/CONTRIBUTING.md
    ```

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/674-*; export SUITE_TALLY_DIR=; unset SUITE_TALLY_DIR
    uv run --quiet --script .sdlc/suite-cost.py times | head -c 200; echo "exit ${PIPESTATUS[0]}"
    uv run --quiet --script .sdlc/suite-cost.py processes | head -c 300; echo "exit ${PIPESTATUS[0]}"
    uv run --quiet --script scripts/sdlc.py retro 2>&1 | python3 -c "
    import sys,json
    d=json.load(sys.stdin)
    t=d.get('tests');print(json.dumps(t)[:600])
    a=d['architecture'];print({k:(list(v) if isinstance(v,dict) else type(v)) for k,v in a.items() if k in('hotspots','co_change')})
    print(json.dumps(a.get('host'))[:600])
    "; git status --short | head -20; ls $(git rev-parse --git-common-dir) | grep -i -E 'suite|retro'
Exit: 0
Output:
    no suite record at <path-to-clone>/.git/suite-record.json: run `tests/suite_tally.py build`
    exit
    no suite record at <path-to-clone>/.git/suite-record.json: run `tests/suite_tally.py build`
    exit
    Command did not complete within its 420s timeout and was moved to the background (ID: b037ttz1s). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-674-retro-figures-name-code-and-
    Session cwd remains <path-to-clone>/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time; directory changes made by the backgrounded command do not apply to subsequent commands.

### Call 6

Command:
    cat /private/tmp/claude-501/*/2a30c1e0*/tasks/b037ttz1s.output | head -c 1500; pgrep -fl "sdlc.py retro" | head
Exit: 75
Output:
    674-retro-figures-name-code-and-keep-test-time: memory stayed short for 303.4s, so the command didn't run

### Call 7

Command:
    ls /private/tmp/claude-501/*/2a30c1e0*/tasks/ ; pgrep -fl "sdlc.py retro" | head
Exit: 0
Stages: 1 0
Output:
    b037ttz1s.output
    bh7px4dxe.output

### Call 8

Command:
    cat /private/tmp/claude-501/*/2a30c1e0*/tasks/b037ttz1s.output | head -c 3000
Exit: 0
Stages: 0 0
Output:
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/indicators.py
     M scripts/retro.py
     M skills/retro/SKILL.md
     M templates/retro.md
     M tests/test_indicators.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_windows.py
    ?? .sdlc/suite-cost.py
    ?? .sdlc/work/674-retro-figures-name-code-and-keep-test-time/
    ?? tests/suite_tally.py
    ?? tests/test_suite_cost.py
    sdlc-factory-busy-674-retro-figures-name-code-and-keep-test-time.023c20703c2b.lock
    sdlc-factory-session-674-retro-figures-name-code-and-keep-test-time.023c20703c2b.json
    sdlc-retro-tests.json

    [exited with code 0]

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/674-*; uv run --quiet --script .sdlc/suite-cost.py times >/dev/null 2>&1; echo times=$?; uv run --quiet --script .sdlc/suite-cost.py processes >/dev/null 2>&1; echo proc=$?; head -c 700 $(git rev-parse --git-common-dir)/sdlc-retro-tests.json; echo; git status --short | wc -l
    grep -n 'test_times\|indicators' .sdlc/config.toml | head; git show main:.sdlc/config.toml | grep -n 'test_times'
Exit: 0
Output:
          "cases": 539,
          "seconds": 609.742,
          "share": 0.062
        },
        {
          "file": "tests.test_retro",
          "cases": 467,
          "seconds": 501.77,
          "share": 0.051
        },
        {
          "file": "tests.test_release_pull_request",
          "cases": 146,
          "seconds": 437.84,
          "share": 0.044
        }
          17
    101:indicators = [
    110:test_times = ["uv run --quiet --script .sdlc/suite-cost.py times"]
    107:test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --dist worksteal --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/674-*; timeout 300 uv run --quiet --script scripts/sdlc.py retro --report 2>&1 | grep -n -A16 '^## Tests' | head -30; git status --short | wc -l
Exit: 0
Stages: 0 0
Output:
    563:## Tests
    564-
    565-| Test figure | Value | Last retrospective | Change |
    566-|---|---|---|---|
    567-| Cases | 11464 | — | — |
    568-| Seconds | 9911.917 | — | — |
    569-| Seconds: tests.test_train | 3143.474 | — | — |
    570-| Share: tests.test_train | 0.317 | — | — |
    571-| Seconds: tests.test_land | 636.863 | — | — |
    572-| Share: tests.test_land | 0.064 | — | — |
    573-| Seconds: tests.test_pull_request | 609.742 | — | — |
    574-| Share: tests.test_pull_request | 0.062 | — | — |
    575-| Seconds: tests.test_retro | 501.77 | — | — |
    576-| Share: tests.test_retro | 0.051 | — | — |
    577-| Seconds: tests.test_release_pull_request | 437.84 | — | — |
    578-| Share: tests.test_release_pull_request | 0.044 | — | — |
    579-| Seconds: tests.test_record_pull_request | 382.067 | — | — |
          17

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/674-*; sed -n 98,112p .sdlc/config.toml; grep -rlE 'suite_tally|SUITE_TALLY_DIR' check.sh tests/remote_gate.py tests/conftest.py .github/workflows; echo R18=$?; grep -c 'ranked apart\|sdlc-retro-tests.json\|same kind of run\|prints a kept report' docs/REFERENCE.md; grep -n 'suite_tally.py build\|outside any gate\|own process starts\|within two days before' docs/CONTRIBUTING.md | head; grep -n 'ranked apart under\|hotspots.code' skills/retro/SKILL.md | head -3
Exit: 0
Stages: 0 0
Output:
    # record is missing or more than two days old.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
      "uv run --quiet --script .sdlc/suite-cost.py processes",
    ]
    # Per-test run times for the pruning pass: the JUnit report the last full run of the suite left,
    # printed alone, never a run of its own, which overran the 600-second limit. Build the record by
    # hand within two days of a retrospective (`uv run --group dev python tests/suite_tally.py build`,
    # docs/CONTRIBUTING.md); a missing or older one fails, never old figures.
    test_times = ["uv run --quiet --script .sdlc/suite-cost.py times"]
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    R18=1
    4
    184:checkout: `uv run --group dev python tests/suite_tally.py build`. Like the map's build, it clones
    185:the base branch's tip into a temp folder and runs the whole suite there once, outside any gate,
    188:process a test's own process starts, by the code unit that started it, and each start of the fake
    176:  over the window. `hotspots` (the files the most changes touched, ranked apart under `code`,
    291:   `hotspots.code` is one most changes had to touch: say whether that is a boundary missing.

### Call 12

Command:
    cd <path-to-clone>/.claude/worktrees/674-*; sed -n 182,194p docs/CONTRIBUTING.md; grep -zoE 'within[[:space:]]+two[[:space:]]+days[[:space:]]+before' docs/CONTRIBUTING.md | tr '\0' '\n'
Exit: 0
Stages: 0 0
Output:
    (674), not from a run of its own, which ran past its 600 seconds. Build the record by hand within
    two days before a retrospective, with the base branch current and no gate running, from any
    checkout: `uv run --group dev python tests/suite_tally.py build`. Like the map's build, it clones
    the base branch's tip into a temp folder and runs the whole suite there once, outside any gate,
    with `tests/suite_tally.py` as a plugin and a JUnit report, then writes `suite-junit.xml` and
    `suite-record.json` into the git common dir; a red suite writes nothing. The record counts each
    process a test's own process starts, by the code unit that started it, and each start of the fake
    `gh` and `claude`; it counts nothing a script run as a real child starts. `.sdlc/suite-cost.py`
    reads both for `retro.test_times` and `retro.indicators`, and fails while the record is missing or
    more than two days old (`MAX_AGE`). No gate loads the plugin.
    A bisected prefix of a landing train whose tip's gate was red runs `./check.sh --failed`, this
    repo's `[commands] bisect_check` (564): `tests/failed_gate.py` reads the red attempt the factory
    names (`SDLC_RED_GATE`, `SDLC_RED_ATTEMPT`), and when its tail holds pytest's `N failed` with no
    within
    two days before

