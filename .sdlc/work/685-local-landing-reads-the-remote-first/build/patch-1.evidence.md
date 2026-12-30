# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5abaf768-bcc6-488d-9952-40e7d230f4d9
Task: patch

### Call 1

Command:
    grep -n "def _deploy_plan\|def _cleanup_plan\|def _config_at" -A12 scripts/closing.py scripts/sdlc.py | head -60; cat .sdlc/work/685-local-landing-reads-the-remote-first/decisions.md | tail -15; ls .sdlc/work/685-local-landing-reads-the-remote-first/build/
Exit: 0
Output:
    - [x] D3 (builder round 1, default): `commits` is null for `unreadable` and `absent`. For `diverged` it is the remote's own count, with both counts in `why` and the refusal. Going ahead unless told otherwise. → settled by the approver: Spec
      - OPTION: as built — one number, matching `left` and `behind` (what the base lacks)
      - OPTION: a `{ours, theirs}` pair for diverged — both numbers machine-readable; a second shape in R2's one shape
      - WHY: R2 asks for one shape, and the refusal names both counts already
      - REASON: spec
    - [x] D4 (approver round 2, look): scripts/closing.py: `close --check`'s question and the run's deploy and cleanup config (`_config_at()`) — the question names the commands from the base before the pull, and the run reads them after it. A c
      - RISK: medium: a host command run on close or deploy may differ from the one the person approved. Only someone who can already push to the base can cause it.
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 2

Command:
    cat >> tests/test_base_pull.py <<'EOF'


    COMMANDS = {
        "deploy": ("land_deploy = 'echo {}'\n", "echo {}"),
        "cleanup": ("close_cleanup = 'echo {}'\nclose_cleanup_runs = true\n", "echo {}"),
    }


    @pytest.mark.parametrize("which", COMMANDS)
    def test_a_pull_that_changes_a_command_the_question_named_refuses_the_close(
        tmp_path: Path, capsys, monkeypatch, which: str
    ) -> None:
        """D4: the remote's base changes close's deploy or cleanup command after `--check` named it: the
        run pulls, refuses naming the command that changed, and lands nothing; `--check` again then
        names the new command, and the run lands."""
        line, shown = COMMANDS[which]
        root, tree = _closing(tmp_path, capsys, "current", "[commands]\n" + line.format("one"))
        code, out = _close(root, capsys, monkeypatch, check_only=True)
        assert code == 0 and out[which]["command"] == shown.format("one"), out
        theirs = _remote_moves(tmp_path, {".sdlc/config.toml": "[commands]\n" + line.format("two")})
        _git(tree, "fetch", "-q", "origin")
        _git(tree, "rebase", "-q", "origin/main")
        code, out = _close(root, capsys, monkeypatch)
        assert code == 1 and out["done"] == [] and out["pull"]["state"] == "pulled", out
        said = [r for r in out["refusals"] if f"{which} command" in r]
        assert len(said) == 1 and shown.format("one") in said[0] and shown.format("two") in said[0]
        assert "--check" in said[0] and _git(root, "rev-parse", "main") == theirs, said
        assert tree.is_dir()
        code, out = _close(root, capsys, monkeypatch, check_only=True)
        assert code == 0 and out[which]["command"] == shown.format("two"), out
        code, out = _close(root, capsys, monkeypatch)
        assert code == 0 and _git(root, "log", "-1", "--format=%s", "main") == f"Close {tree.name}"
    EOF
    uv run --group dev pytest -q tests/test_base_pull.py -k changes_a_command 2>&1 | grep -E "^E   |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>.../repo', 'archive': {'target': 'none', 'location': None, 'kept_because': 'archive.target is none
    E       assert (0 == 1)
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>.../repo', 'archive': {'target': 'none', 'location': None, 'kept_because': 'archive.target is none
    E       assert (0 == 1)
    2 failed, 76 deselected in 2.31s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "changes_a_command or holding_the_remote_tip or behind_the_remote" 2>&1 | grep -E "^E   |passed|failed" | head -6
Exit: 0
Stages: 0 0 0
Output:
    5 passed, 73 deselected in 3.53s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "changes_a_command" 2>&1 | grep -E "^E       assert|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0 == 1)
    E       assert (0 == 1)
    2 failed, 76 deselected in 1.84s

### Call 5

Command:
    grep -n "None and \" and" scripts/closing.py; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests && uv run --group dev pytest -q tests/test_base_pull.py tests/test_modules.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    239 files already formatted
    292 passed in 41.18s

### Call 6

Command:
    awk 'length > 100 {print FILENAME": "FNR}' docs/REFERENCE.md scripts/closing.py; uv run --group dev ruff check scripts && uv run --quiet --script scripts/sdlc.py accept 685 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['problems'], d['warnings'])"
Exit: 1
Stages: 1
Output:
    docs/REFERENCE.md: 3778
    docs/REFERENCE.md: 3787
    docs/REFERENCE.md: 3813
    docs/REFERENCE.md: 3819
    docs/REFERENCE.md: 3820
    docs/REFERENCE.md: 3859
    scripts/closing.py: 35
    scripts/closing.py: 1603
    E501 Line too long (114 > 100)
        --> scripts/closing.py:1603:101
         |
    1601 |     remote's, one the pull left behind, a remote that can't be read where close would push to
    1602 |     it, and a pull that changed the deploy or cleanup command the question named
    1603 |     (`_commands_changed()`). `--check` also refuses what the run's pull would leave refused: a branch that doesn't
         |                                                                                                     ^^^^^^^^^^^^^^
    1604 |     hold the remote's tip."""
    1605 |     main, trunk, branch = c.main, c.trunk, c.branch
         |

    Found 1 error.

### Call 7

Command:
    python3 - <<'EOF'
    import textwrap
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); lines = p.read_text(encoding="utf-8").split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith("A local landing reads the remote first too."))
    end = start
    while lines[end + 1].strip():
        end += 1
    lines[start:end + 1] = textwrap.wrap(" ".join(lines[start:end + 1]), 100, break_on_hyphens=False, break_long_words=False)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    EOF
    grep -n "A local landing reads the remote first too" -A16 docs/REFERENCE.md | awk '{ if (length($0) > 106) print "LONG: " $0 }'; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests && uv run --quiet --script scripts/sdlc.py accept 685 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['problems'], d['warnings'])"
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    239 files already formatted
    True [] []
    [This command modified 1 file you've previously read: docs/REFERENCE.md. Call Read before editing.]

### Call 8

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 685 2>&1 | grep -vE "^remote-gate-time" | grep -E "FAILED|passed|failed|Validation|Remote gate|couldn't" | tail -12
Exit: 0
Stages: 0 0 0 0
Output:
    8 passed, 745 deselected in 1.39s
    Remote gate run 52669174758 dispatched
    Remote gate passed: run 52669174758
    ✔ Validation passed
    ✔ Validation passed

### Call 9

Command:
    cat .sdlc/work/685-local-landing-reads-the-remote-first/build/patch-1.ask.md; ls .sdlc/work/685-local-landing-reads-the-remote-first/build/
Exit: 0
Output:
    ANSWER: D4
    BASE-TREE: a991c792a71aec39defc44688ce266887bff0098
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

