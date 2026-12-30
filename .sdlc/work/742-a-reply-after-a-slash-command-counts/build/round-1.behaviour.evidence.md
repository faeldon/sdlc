# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f61b0c98-f07c-4459-9da8-4cce341f7025
Task: review

### Call 1

Command:
    cd .sdlc/work/742-*/ && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    between the command and the reply, a command before any turn, and an interrupt during a turn a custom
    command started. `test_another_slash_command_is_not_a_stop` stays as it is.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 2485aa9b5be7dd79bb52d2e8909037cc3cc2c055
    Changed: 34abc810e81c0dfdaec353e0668c4b220b30d54ec99c5c523841efe024d76c2c
    Build: ebfde869a0e3d1f0
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 367.1s, ended 2026-12-30T16:08:45Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/742-a-reply-after-a-slash-command-counts && git diff $(git merge-base HEAD main) --stat | tail -8; grep -n "def test_.*command\|def _session\|def _entries\|^def _" tests/test_metrics.py | head -40; grep -n "^def read_events\|^def summarize" scripts/metrics.py
Exit: 0
Output:
    1372:def _spike_dirs(tmp_path: Path) -> list[Path]:
    1426:def _launch(t: float, call: str, run: object, branch: str = BRANCH) -> list[dict]:
    1435:def _with(path: Path, *added: dict) -> None:
    1441:def _workflow(folder: Path, session: str, run: str, agents: dict[str, tuple]) -> None:
    1454:def _spike_with_workflows(tmp_path: Path) -> list[Path]:
    1945:def test_a_shell_edit_is_known_by_its_command(command: str, writes: bool) -> None:
    1964:def test_a_powershell_alias_writes_only_in_powershell(command: str, writes: bool) -> None:
    1992:def test_a_test_run_is_known_by_its_program(command: str, check, test: bool) -> None:
    2006:def test_a_command_ending_in_a_lone_ampersand_goes_to_the_background(command, bg) -> None:
    2022:def _role_events(
    2035:def _role_line(events: list, role: str = "builder") -> dict:
    2063:def test_a_backgrounded_command_is_known_by_its_result(tmp_path: Path) -> None:
    2302:def _t(minutes: float) -> datetime:
    2567:def _ran(entry: dict, version: str | None, model: str | None = None) -> dict:
    2661:def _spec(n: int, design: str = "", **changed: str) -> str:
    2699:def _decision(rel: str, said: str, escalate: bool = True) -> dict:
    2968:def _branch_of(files: dict):
    3104:def _use(step: str, since: str, until: str, **fields) -> str:
    1131:def read_events(
    1376:def summarize(

### Call 3

Command:
    uv run --group dev pytest -q -n 1 tests/test_metrics.py -k "command or approval or wait_split or output" 2>&1 | tail -8; sed -n 327,460p tests/test_metrics.py; git diff $(git merge-base HEAD main) -- scripts/metrics.py
Exit: 0
Output:
                 if turn_end is not None:
                     wait(turn_stage, turn_end, event["ts"])
    -                if event["command"] and not event.get("plugin", True):
    -                    stages[turn_stage]["command"] += 1
    -                elif not event["command"]:
    +                if not event["command"]:
                         why = (
                             "interrupt" if event.get("interrupt")
                             else "asked" if event.get("asked")
    @@ -1482,7 +1496,9 @@ def summarize(
                             span["stops"].append(stop)
                         else:
                             stops.append(stop)
    -            turn_end = None
    +            # A command that starts no turn leaves the person there: the next reply ends the wait.
    +            keep = other and turn_end is not None and not event.get("started")
    +            turn_end = event["ts"] if keep else None
             elif kind == "plan" and event["action"] == "exit":
                 stops.append({"stage": current or "build", "kind": "gate", "reply": "approve"})
             elif kind == "question":

