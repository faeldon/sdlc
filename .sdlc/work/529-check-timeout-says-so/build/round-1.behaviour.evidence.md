# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1480e350-b962-4e9e-9fb5-9ce7ade507cc
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; D=.sdlc/work/529-check-timeout-says-so; ls -R $D; cat $D/intent.md $D/spec.md $D/checks.md $D/decisions.md; cat $D/build/round-1.gate.md; echo $SDLC_CPUS; git log --oneline -8; git diff main...HEAD --stat
Exit: 0
Output:
        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    1
    2e006de7 File 2026-12-22-18
    856d6961 Close 523-lifecycle-tables
    6234b975 The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests
    0475d744 Close 526-ranking-cut-says-judged
    b1bf2322 The autopilot ranking's "… more" line says how many cut seeds the supervisor judged in scope
    919eb5df Close 525-deploy-drawer-opens
    8d92d140 Clicking a deploy card on the board opens its drawer again
    e273175e File 2026-12-22-17

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git status --short; git diff HEAD --stat; git diff HEAD -- scripts plugins templates skills docs/REFERENCE.md
Exit: 0
Output:
     plugins/factory/scripts/factory.py    |  66 ++++++++---
     plugins/factory/scripts/landing.py    |  88 ++++++++++-----
     plugins/factory/scripts/train.py      |  14 ++-
     plugins/factory/skills/build/SKILL.md |   6 +-
     plugins/factory/skills/land/SKILL.md  |   9 +-
     plugins/factory/skills/land/resume.md |   9 +-
     scripts/run_records.py                |  16 ++-
     scripts/sdlc.py                       | 125 ++++++++++++++++-----
     skills/ship/SKILL.md                  |   8 +-
     templates/checks.md                   |   6 +-
     tests/in_process.py                   |   5 +-
     tests/test_acceptance.py              | 201 ++++++++++++++++++++++++++++++++--
     tests/test_autopilot.py               |  34 ++++++
     tests/test_config_resolution.py       |  20 ++++
     tests/test_land.py                    | 136 ++++++++++++++++++++++-
     tests/test_machine.py                 |   4 +-
     tests/test_modules.py                 |  22 +++-
     tests/test_skills.py                  |   1 +
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git diff HEAD -- scripts
Exit: 0
Output:
             )
         passed = not found["problems"] and all(r["passed"] for r in results)
    -    report = {"change": path.name, "checks": results, "passed": passed, "base": sha}
    +    slow = not passed and not found["problems"] and all(
    +        r["passed"] or r["timed_out"] for r in results
    +    )  # fmt: skip
    +    report = {"change": path.name, "checks": results, "passed": passed, "timed_out": slow,
    +              "base": sha}  # fmt: skip
         print(json.dumps({**report, "problems": found["problems"], "warnings": found["warnings"]},
                          indent=2, ensure_ascii=False))  # fmt: skip
         return 0 if passed else 1
    @@ -11709,7 +11774,7 @@ def cmd_preflight(root: Path, ident: str) -> int:
             "undone": _undone_report(root, path),
             "nits": _nits_report(root, path, None),
             "closes": _closes_report(root, path),
    -        "checks": _checks_report(path),
    +        "checks": _checks_report(root, path),
             "findings": _findings_report(path),
             "risk": _risk_report(root, path),
             "context": _context_report(checkout, trunk),

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git diff HEAD -- plugins/factory/scripts
Exit: 0
Output:
    +            only = verdict["timed_out"] if len(verdict["problems"]) == 1 else None
    +            late = {"timed_out": only} if only else {}
    +            return ejecting(name, "; ".join(verdict["problems"]), "review", **late)
             if verdict["next"] == "accept":
                 # Run again as stacked: by the loop itself only while cleared (185 R2–R8).
                 cleared = factory.landing.checks_clearance(tree, folder, state["changes"][name])
    @@ -1672,9 +1675,12 @@ def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
                 f"run git status in its worktree, then {RERUN}",
             )
         if nxt == "eject" and reading.get("cause") not in RUN_EJECTS:
    +        # Checks that only ran out of time may pass a second run, which is the person's to choose:
    +        # one can be a paid build (529 R12). A passing one is read as any other, and lands it.
    +        again = f"factory.py accept {num}, then {RERUN}; or " if reading.get("timed_out") else ""
             return stop(
                 reading.get("reason") or f"the train names a fault in {name}",
    -            f"{RERUN} to leave {num} out and go on, or {PUT_BACK}",
    +            f"{again}{RERUN} to leave {num} out and go on, or {PUT_BACK}",
             )
         if nxt not in RUN_STEPS or not name or not reading.get("worktree"):
             return stop(f"the loop can't take the step {nxt!r}", f"run train, then {RERUN} by hand")

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git diff HEAD -- docs templates skills plugins/factory/skills plugins/factory/README.md plugins/factory/agents; sed -n 1,80p tests/test_acceptance.py; grep -n "accept" .sdlc/config.toml
Exit: 0
Output:
    def _check(name: str, command: str, why: str = "Only a revert could fail it.") -> str:
        return f"## {name}\n\n{why}\n\n```sh\n{command}\n```\n"


    def _checks(*sections: str) -> str:
        return "# Checks\n\n> The change's checks.\n\n" + "\n".join(sections)


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
        )
        return out.stdout.strip()


    @pytest.fixture
    def repo(tmp_path: Path) -> Path:
        root = tmp_path / "repo"

### Call 6

Command:
    S=$(mktemp -d /tmp/beh529.XXXXXX); echo $S; W=<path-to-clone>/.claude/worktrees/529-check-timeout-says-so; grep -n "^def test_.*\(tim\|limit\)" $W/tests/test_land.py $W/tests/test_train.py $W/tests/test_autopilot.py $W/tests/test_acceptance.py $W/tests/test_modules.py; git -C $W grep -n "300" -- docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_land.py:3019:def test_sdlc_is_run_under_the_time_it_is_given(tmp_path, monkeypatch) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_land.py:6337:def test_each_landing_step_change_writes_a_times_row(tmp_path, monkeypatch) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_land.py:7208:def test_a_timed_out_probe_takes_its_children_with_it(tmp_path, monkeypatch) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_train.py:1496:def test_a_stacked_check_out_of_time_pauses_the_train(tmp_path, capsys, monkeypatch, then) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_train.py:1534:def test_a_timeout_beside_another_fault_isnt_only_a_rerun(tmp_path, capsys, monkeypatch) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_train.py:4313:def test_a_changed_limit_is_a_changed_check(tmp_path, monkeypatch, before, after, told) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_autopilot.py:464:def test_autopilot_holds_a_check_out_of_time_and_never_reruns_it(tmp_path, monkeypatch) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_acceptance.py:246:def test_accept_times_out(repo: Path, capsys) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_acceptance.py:255:def test_accept_timing_out_ends_its_whole_tree(repo: Path, capsys) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_acceptance.py:316:def test_a_timed_out_checks_output_is_text(repo: Path, capsys) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_acceptance.py:456:def test_the_default_limit_is_the_base_branchs(
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_acceptance.py:471:def test_the_limit_is_300_with_no_setting(repo: Path, capsys, monkeypatch, how: str) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_acceptance.py:490:def test_a_check_sets_its_own_limit_in_either_direction(repo: Path, capsys, monkeypatch) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_acceptance.py:515:def test_a_raised_limit_lets_a_slower_check_finish(repo: Path, capsys) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_acceptance.py:523:def test_a_bad_limit_stops_checks_accept_and_vet(repo: Path, capsys) -> None:
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_acceptance.py:551:def test_a_timeout_is_told_from_a_failure(
    <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/tests/test_acceptance.py:566:def test_a_check_that_cant_start_didnt_time_out(repo: Path, capsys, monkeypatch) -> None:
    docs/REFERENCE.md:103:timeout = 300                               # the default: seconds one acceptance check may run, 1 to 1800; read from the base branch
    docs/REFERENCE.md:182:  non-empty lines of stdout and of stderr, kept apart, each cut to 300 characters, exactly as
    docs/REFERENCE.md:1402:1800, 300 when unset, read from the base branch's committed config, so a change can't raise the

### Call 7

Command:
    cat > /tmp/beh529.8ibf60/e2e.sh <<'EOF'
    set -u
    W=<path-to-clone>/.claude/worktrees/529-check-timeout-says-so
    R=/tmp/beh529.8ibf60/repo
    rm -rf "$R"; mkdir -p "$R/.sdlc/work/001-slow"; cd "$R"
    git init -q -b main; git config user.email t@example.com; git config user.name t
    printf '[checks]\ntimeout = 2\n' > .sdlc/config.toml
    printf -- '---\nid: 001\nslug: slow\ntier: 1\nstage: build\n---\n\n# 001 — Slow\n' > .sdlc/work/001-slow/intent.md
    git add -A; git commit -qm init
    printf '# Checks\n\n## Over the default\n\n```sh\nsleep 4\n```\n\n## Own limit raised\n\nTimeout: 10\n\n```sh\nsleep 3\n```\n\n## Plain failure\n\n```sh\necho timed out after 2s; exit 1\n```\n' > .sdlc/work/001-slow/checks.md
    S="uv run --quiet --script $W/scripts/sdlc.py"
    echo "--- checks"; $S checks 001; echo "exit $?"
    echo "--- accept mixed"; $S accept 001; echo "exit $?"
    printf '# Checks\n\n## Over the default\n\n```sh\nsleep 4\n```\n' > .sdlc/work/001-slow/checks.md
    echo "--- accept only timeout"; $S accept 001; echo "exit $?"
    echo "--- uncommitted config is ignored"; printf '[checks]\ntimeout = 30\n' > .sdlc/config.toml; $S checks 001; echo "exit $?"
    echo "--- bad value"; printf '[checks]\ntimeout = 0\n' > .sdlc/config.toml; $S config | grep -i -B1 -A1 'timeout'
    git checkout -q .sdlc/config.toml
    echo "--- bad line"; printf '# Checks\n\n## Bad\n\nTimeout: 1801\n\n```sh\ntrue\n```\n\n## Twice\n\nTimeout: 5\nTimeout: 6\n\n```sh\ntrue\n```\n' > .sdlc/work/001-slow/checks.md
    $S checks 001; echo "exit $?"
    $S accept 001; echo "exit $?"
    EOF
    bash /tmp/beh529.8ibf60/e2e.sh
Exit: 0
Output:
      "problems": [
        "checks.md: ## Bad: `Timeout:` must be a whole number of seconds from 1 to 1800",
        "checks.md: ## Twice: holds 2 `Timeout:` lines, not one: `Timeout:` must be a whole number of seconds from 1 to 1800"
      ],
      "warnings": []
    }
    exit 1
    {
      "change": "001-slow",
      "checks": [],
      "passed": false,
      "timed_out": false,
      "base": "7908c4d290a048a6fb871960014bad9f2b990c20",
      "problems": [
        "checks.md: ## Bad: `Timeout:` must be a whole number of seconds from 1 to 1800",
        "checks.md: ## Twice: holds 2 `Timeout:` lines, not one: `Timeout:` must be a whole number of seconds from 1 to 1800"
      ],
      "warnings": []
    }
    exit 1

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; uv run --group dev pytest -q -n ${SDLC_CPUS:-1} tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out tests/test_land.py::test_a_record_with_no_timeout_reads_as_it_did tests/test_land.py::test_the_landing_shows_a_limit_a_check_sets tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train tests/test_train.py::test_a_timeout_beside_another_fault_isnt_only_a_rerun tests/test_train.py::test_a_changed_limit_is_a_changed_check tests/test_autopilot.py::test_autopilot_holds_a_check_out_of_time_and_never_reruns_it
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 27.56s

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git grep -n -i "within 300\|300 seconds" -- docs skills plugins templates
Exit: 0
Output:
    plugins/factory/agents/builder.md:122:> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    templates/checks.md:8:> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;

### Call 10

Command:
    bash /tmp/beh529.8ibf60/e2e.sh
Exit: 75
Output:
    529-check-timeout-says-so: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 11

Command:
    bash /tmp/beh529.8ibf60/e2e.sh
Exit: 0
Output:
      "problems": [
        "checks.md: ## Bad: `Timeout:` must be a whole number of seconds from 1 to 1800",
        "checks.md: ## Twice: holds 2 `Timeout:` lines, not one: `Timeout:` must be a whole number of seconds from 1 to 1800"
      ],
      "warnings": []
    }
    exit 1
    {
      "change": "001-slow",
      "checks": [],
      "passed": false,
      "timed_out": false,
      "base": "0bc98cccf9ff57af9c06db53d250eb5076fd764c",
      "problems": [
        "checks.md: ## Bad: `Timeout:` must be a whole number of seconds from 1 to 1800",
        "checks.md: ## Twice: holds 2 `Timeout:` lines, not one: `Timeout:` must be a whole number of seconds from 1 to 1800"
      ],
      "warnings": []
    }
    exit 1

### Call 12

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-1} tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out tests/test_land.py::test_a_record_with_no_timeout_reads_as_it_did tests/test_land.py::test_the_landing_shows_a_limit_a_check_sets tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train tests/test_train.py::test_a_timeout_beside_another_fault_isnt_only_a_rerun tests/test_train.py::test_a_changed_limit_is_a_changed_check tests/test_autopilot.py::test_autopilot_holds_a_check_out_of_time_and_never_reruns_it
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 28.05s

