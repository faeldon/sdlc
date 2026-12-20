# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 42fc21d0-b789-4106-976e-8a4059b8812d
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate; ls .sdlc/work/484-*/ .sdlc/work/484-*/build; git diff --stat d7c1e31a492b4ad1a740a8336b6cf8ce94032153...HEAD
Exit: 0
Output:
     plugins/factory/scripts/factory.py                 |  166 +-
     plugins/factory/scripts/landing.py                 |  302 +-
     plugins/factory/skills/land/SKILL.md               |   12 +-
     scripts/factory_records.py                         |   16 +-
     scripts/metrics.py                                 |   10 +
     scripts/retro.py                                   |   76 +
     scripts/sdlc.py                                    |    3 +
     tests/conftest.py                                  |   32 +-
     tests/round_gate.py                                |    4 +-
     tests/test_config_resolution.py                    |   24 +
     tests/test_factory_gate.py                         |   53 +
     tests/test_hand_gate.py                            |    4 +
     tests/test_land.py                                 |  113 +-
     tests/test_metrics.py                              |   14 +
     tests/test_modules.py                              |    8 +-
     tests/test_patch_round.py                          |    7 +
     tests/test_retro.py                                |   74 +
     tests/test_round_gate.py                           |   61 +-
     tests/test_train.py                                |  331 +-
     79 files changed, 9186 insertions(+), 107 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate; cat .sdlc/work/484-*/checks.md; head -30 .sdlc/work/484-*/build/round-1.gate.md; ls .sdlc/work/484-*/reviews/round-1; cat .sdlc/work/484-*/reviews/round-1/behaviour.md
Exit: 0
Output:
    - **R8, `--rest`:** `SDLC_CHANGED=README.md ./check.sh --rest` ran 843 tests (1 skipped) and exited 0. With the three heavy test files in `SDLC_CHANGED`, nothing is left out, so `--rest` ran no tests and exited 0. `./check.sh --bogus` print
    - **R7:** `sdlc.py config` lists `land_rest` as `./check.sh --rest`, with no `unknown key` line.
    - **R12:** `retro --metrics` prints a `gated` part with `alone` and `saved_s`, as the spec says. I only filtered it by keyword, so I did not read the full figures. The `unknown`-for-every-change claim in Verification is unchecked.
    - **Gate record:** I read `build/round-1.gate.md`: PASS, `Scope: round`, exit 0. I did not run the gate again.
    - **`checks.md`, "The docs name the reused landing gate":** I expect it to pass. I read the section and did not run it. I only sampled the docs separately:
      - `plugins/factory/README.md` holds `REUSED GATE:` and `reuses no round gate`.
      - `docs/REFERENCE.md` has the `land_rest = "make rest"` line, and `AGENTS.md` names `reusable_gate()`.
      - No file in the sampled paths still says "The landing still runs".
    - **Not run:** the scenario tests the spec lists (R2–R6, R9, R11, R12), the same Verification command, and a real train landing. Those are the gate's coverage, plus the person's post-landing step in the spec.

    ## Evidence

    ```
    $ SDLC_CHANGED=README.md ./check.sh --rest
    $ SDLC_CHANGED=$'tests/test_train.py\ntests/test_land.py\ntests/test_retro.py' ./check.sh --rest
    $ ./check.sh --bogus
    $ uv run --quiet --script scripts/sdlc.py config 2>&1 | grep -n -i -E "land_rest|unknown"
    $ uv run --quiet --script scripts/sdlc.py retro --metrics 2>&1 | grep -i -E "gated|alone|saved" | head
    $ grep -c -E "REUSED GATE:|reuses no round gate" plugins/factory/README.md; grep -rn "The landing still runs" plugins docs AGENTS.md .sdlc/SDLC.md .sdlc/config.toml tests/round_gate.py check.sh | head -3; grep -n "land_rest" docs/REFERENCE.
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate; head -14 .sdlc/work/484-*/build/land-1.gate.md; grep -n "reusable_gate\|def test.*reus\|def test.*gate_kind\|def test.*rest" tests/test_train.py | head -30
Exit: 0
Output:
    Last 80 lines of its output:
    2504:def test_a_move_mid_train_re_stacks_the_rest_and_counts_once(tmp_path, capsys) -> None:
    3372:def test_train_run_ejects_a_gate_fault_and_lands_the_rest(tmp_path, capsys, monkeypatch) -> None:
    4634:def test_a_docs_only_fix_reuses_the_green_build(tmp_path, capsys) -> None:
    4687:def test_no_reuse_without_a_valid_build_when(tmp_path, capsys, when) -> None:
    4722:def test_an_earlier_build_the_reuse_cant_take_runs_it_in_full(tmp_path, capsys, before) -> None:
    4752:def test_train_run_says_a_build_was_reused(tmp_path, capsys, monkeypatch) -> None:
    4814:def test_reusable_gate_refuses(tmp_path, capsys, case) -> None:
    4844:    assert factory.landing.reusable_gate(state, tree.name) is None
    4849:def test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict(
    4862:    found = factory.landing.reusable_gate(state, tree.name)
    4868:        assert factory.landing.reusable_gate(changed, tree.name) is None, key
    4871:    assert factory.landing.reusable_gate(state, tree.name) is None, "runs/land-resolved"
    4875:def test_a_train_of_one_reuses_its_round_gate(tmp_path, capsys) -> None:
    4908:def test_a_train_of_two_never_reuses_the_tips_round_gate(tmp_path, capsys) -> None:
    4918:    assert factory.landing.reusable_gate(state, bb.name) is None
    4942:def test_a_round_scope_reuse_runs_land_rest(tmp_path, capsys) -> None:
    4995:def test_a_red_land_rest_ejects_the_change(tmp_path, capsys) -> None:
    5066:def test_train_run_says_a_gate_was_reused(tmp_path, capsys, monkeypatch) -> None:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate; uv run --group dev pytest -q -n 1 tests/test_train.py -k "reusable_gate or reuses_its_round_gate or never_reuses or run_land_rest or red_land_rest or says_a_gate_was_reused" 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 20.88s

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate; grep -c "REUSED GATE:" plugins/factory/README.md; grep -qF 'land_rest = "./check.sh --rest"' .sdlc/config.toml; echo $?; grep -rF 'The landing still runs `check`' plugins docs AGENTS.md .sdlc/SDLC.md .sdlc/config.toml tests/round_gate.py check.sh | head -3
Exit: 0
Output:
    1
    0

## Run 2

Session: d2a3faf1-1b02-46cf-b341-f6117324b748
Task: land-mend
Replaced: 23194bfb7fa91e08

### Call 1

Command:
    grep -c "REUSED GATE:" plugins/factory/README.md
Exit: 0
Output:
    1

### Call 2

Command:
    grep -qF 'land_rest = "./check.sh --rest"' .sdlc/config.toml; echo $?
Exit: 0
Output:
    0

### Call 3

Command:
    grep -rF 'The landing still runs `check`' plugins docs AGENTS.md .sdlc/SDLC.md .sdlc/config.toml tests/round_gate.py check.sh | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    ls .sdlc/work/484-landing-reuses-a-green-build-gate .sdlc/work/484-landing-reuses-a-green-build-gate/build | head -40
Exit: 0
Output:
    runs
    spec.md

    .sdlc/work/484-landing-reuses-a-green-build-gate/build:
    land-1.behaviour.evidence.md
    land-1.gate.md
    land-accept.md
    patch-1.amended
    patch-1.ask.md
    patch-1.behaviour.evidence.md
    patch-1.done.md
    patch-1.evidence.md
    patch-1.gate.md
    patch-1.md
    patch-1.snapshot
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

