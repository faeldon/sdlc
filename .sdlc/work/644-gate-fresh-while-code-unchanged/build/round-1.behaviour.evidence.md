# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b24699a5-6dc4-4e8a-ad7c-038642ce5122
Task: review

### Call 1

Command:
    cd .sdlc/work/644-gate-fresh-while-code-unchanged && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    callers. Update the docstring and the factory README's account of when a round gate runs again.
    Test the two cases in the Outcome with the gate stand-ins the gate tests already use.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: e701b96b235c69ece9fde3c2cc04b752e85036d4
    Changed: df9cdb1ca879b50cfed2e5a143a57ec6d91cf3bf435294b6ecb19503602df90a
    Build: 2a39214c2b991b3a
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 524.2s, ended 2026-12-27T23:57:02Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/644-gate-fresh-while-code-unchanged && git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || echo main) --stat | tail -15; grep -n "def build_hash" -A40 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5618-    reports, never under `reviews/land-<n>/`, whose every file the landing reads as a review."""
    5619-    return folder / "build" / f"land-{n}.gate.md"
    5620-
    5621-
    5622-def land_build_path(folder: Path, n: int) -> Path:
    5623-    """The base branch's `[commands] build` on a landing train's tip, landing round `n`, in the gate
    5624-    file's shape (`gate --land --build`): beside the gate's record."""
    5625-    return folder / "build" / f"land-{n}.build.md"
    5626-
    5627-
    5628-def land_checks_path(folder: Path, n: int) -> Path:
    5629-    """The approver's judgement of a `checks.md` changed since the person's yes, landing round
    5630-    `n` (`agent --task land-checks`): never under `reviews/land-<n>/`, read there as a review."""
    5631-    return folder / "build" / f"land-{n}.checks.md"
    5632-
    5633-
    5634-def read_gate_file(path: Path) -> dict | None:
    5635-    """A gate file's attempts, oldest first, or None when there is none: each its verdict, build,
    5636-    exit, the command it ran (None before the `Command:` line), its `scope` (`round` for a round
    5637-    check's attempt, `land_rest` for a landing's remainder, `bisect` for a bisected train prefix's

### Call 3

Command:
    git diff $(git merge-base HEAD main) -- tests/test_factory_gate.py | grep '^+def test'; uv run --group dev pytest tests/test_factory_gate.py -q -n 2 2>&1 | tail -8; git diff $(git merge-base HEAD main) -- plugins/factory/scripts/run_state.py
Exit: 0
Output:
    -    build exactly (`current`), else None, which calls for a fresh attempt."""
    +    build exactly (`current`), else None, which calls for a fresh attempt: the code as it stands
    +    (`factory.build_hash()`, 644), and for a red one the round's report too, so a fix is always
    +    gated again."""
         base = factory._base(root)
         command = factory._base_check(root, base) if base else None
         if command is None:
             return None, "the base branch's .sdlc/config.toml has no [commands] check"
         record = read_gate(folder, built) or {"attempts": [], "fails": 0}
         last = record["attempts"][-1] if record["attempts"] else None
    -    now = factory.build_hash(folder, built)
    -    current = last["verdict"] if last and last["build"] == now else None
    +    current = None
    +    if last:
    +        red = last["verdict"] != "PASS"
    +        report = factory.round_report(folder, built) if red else None
    +        if last["build"] == factory.build_hash(root, report):
    +            current = last["verdict"]
         out = {"command": command, "round": built, "fails": record["fails"], "current": current}
         return out | {"exit": last["exit"] if last else None}, None

