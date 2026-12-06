# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 851ba8cf-c157-4e08-b94d-1d736d09eeac
Task: review

### Call 1

Command:
    cd .sdlc/work/284-status-recommends-build && ls && cat intent.md && cat spec.md 2>/dev/null | head -80 && cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30; cat build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: f393eaf47466c7b3
    Exit: 0
    Seconds: 383.7
    Waited: 168.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/284-status-recommends-build && grep -n "def seed_command" -A60 scripts/sdlc.py | head -110; git status --short | head
Exit: 0
Output:
    8053-    def history() -> list[dict]:
    8054-        """Every closed change, walked once however many readers ask."""
    8055-        if not walked:
    8056-            walked.append(closed_changes(home, None, cfg["git"]["base"]))
    8057-        return walked[0]
    8058-
    8059-    unmet: set[str] = set()
    8060-    if dangling:
    8061-        shipped = [i for c in history() for i in ideas_of(c)]
    8062-        unmet = {t for t in dangling if not any(same_ref(s, t) for s in shipped)}
     M README.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/sdlc.py
     M skills/bug/SKILL.md
     M skills/idea/SKILL.md
     M skills/status/SKILL.md
     M skills/triage/SKILL.md
     M tests/test_factory_seed.py
     M tests/test_inbox.py

### Call 3

Command:
    grep -n "worktree_setup\|several\|one seed\|more than one" plugins/factory/scripts/factory.py | sed -n 1,40p; grep -n "seed_command" scripts/sdlc.py
Exit: 0
Output:
    6142:# the intent-writer drafts one seed's intent. Both read and reply alone.
    8610:    """`[commands] worktree_setup` as the base branch holds it (`_base_command()`): what `start`
    8613:    return _base_command(main, base, "worktree_setup") if base else None
    8677:    and a repo whose `.sdlc/work/` is ignored. A `commands.worktree_setup` is named, never run.
    8769:        worktree_setup=_base_setup(main),
    8989:    (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed
    9040:    setup = out["worktree_setup"] = _base_setup(main)
    9103:    `entry.md` holds and the base branch's `commands.worktree_setup` included."""
    9113:            f"commands.worktree_setup changed since start showed it: run start {seed} again"
    9124:# How long `open-seed` waits on a host's `commands.worktree_setup` before reporting it timed out.
    9129:    """Run the base branch's `commands.worktree_setup` once, from the main checkout, `{worktree}`
    9193:    running no `new`, while a draft, the group or the base branch's `commands.worktree_setup`
    8002:def seed_command(rows: list[dict], factory: bool, ignored: bool | None) -> str:
    8068:        return seed_command(rows, factory, ignored)

### Call 4

Command:
    git diff HEAD -- tests/test_factory_seed.py | head -120
Exit: 0
Output:
    +        commands[" ".join(ids)] = sdlc.seed_command([rows[i] for i in ids], True, False)
    +    for ids, command in commands.items():
    +        code, out = _run(capsys, factory.cmd_seed, root, ids.split())
    +        if command == f"/sdlc-factory:build {ids}":
    +            assert code == 0 and out["refusals"] == [], (ids, out)
    +            _run(capsys, factory.cmd_seed, root, ids.split()[0], True)
    +        else:
    +            assert command.startswith("fix ") and BAD_ISSUE in command, (ids, command)
    +            assert code == 1 and any("Issue:" in r for r in out["refusals"]), (ids, out)
    +
    +    # A host that ignores the folder never tracked it: `check-ignore` reads the index.
    +    (root / ".gitignore").write_text(".claude/worktrees/\n.sdlc/work/\n", encoding="utf-8")
    +    _git(root, "rm", "-q", "--cached", ".sdlc/work/inbox.md")
    +    _git(root, "commit", "-qam", "ignore the work folder")
    +    assert set(_status_commands(root, monkeypatch).values()) == {"/sdlc:setup"}
    +    code, out = _run(capsys, factory.cmd_seed, root, IDEA)
    +    assert code == 1 and any("ignored" in r for r in out["refusals"]), out
    +
    +
     # ---------------------------------------------------------------- R14, R16: the skill and docs

### Call 5

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k status_names_build 2>&1 | tail -5; uv run --quiet --script scripts/sdlc.py status 2>&1 | grep -n "intent\|build" | head
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 52 deselected in 51.10s
    1:<path-to-clone>/.claude/worktrees/284-status-recommends-build/.sdlc/work — 2 open, 4 total   today: 2026-12-06
    8:    284  T1 build      1d  status-recommends-build      decisions intent notes plan  · 2 undone  · 1 open question(s)  · touched 0m ago
    9:                              284 — With the factory on, status recommends build for a seed, not intent
    32:    253  autopilot-intent-lines       patch
    40:    258  build-report-names-land      patch
    43:    261  build-from-a-seed            minor
    63:    285  build-opens-several-seeds    minor
    68:    Ready to build: 12
    69:      priority high · idea  [style] Pay down the style and refactor nits  (14d)  → /sdlc-factory:build 2026-11-22-51
    70:      priority high · idea  [factory] A person's direction reaches a running build, and an answered decision is never raised again  (2d)  → /sdlc-factory:build 2026-12-04-13

