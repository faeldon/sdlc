# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 61aa6dde-c640-4974-b3bc-b591b073797b
Task: review

### Call 1

Command:
    cd .sdlc/work/256-land-step-placeholders && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1) HEAD | tail -15
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh
    Build: 9d06d39d22e06a7c
    Exit: 0
    Seconds: 282.0
    Waited: 479.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/256-land-step-placeholders && git status --short | head; git diff HEAD --stat | tail -5; grep -n "def _record_land" -A25 plugins/factory/scripts/factory.py; grep -rn "land_step\|_record_land" plugins/factory/tests/*.py | grep -n "placeholder\|home\|forbidden" | head
Exit: 0
Output:
    3353-    (`WAITS:`). When the step or round changes, the one replaced (never a stop) is added to
    3354-    `runs/land-times.jsonl` with its seconds since its `SINCE:` and that `since`, for the board's
    3355-    typical times and `sdlc`'s close, which times the landing from the earliest. Each problem
    3356-    is written through `_placeholders()`, as the other records the change commits, so a refusal
    3357-    naming this machine's paths never fails the repo's scan."""
    3358-    path = folder / LAND_STEP
    3359-    try:
    3360-        old = read_land_step(path.read_text(encoding="utf-8", errors="replace"))
    3361-    except OSError:
    3362-        old = None
    3363-    moves = folder / LAND_MOVES
    3364-    out = {
    3365-        "step": step, "round": land_round(folder) or None,
    3366-        "moves": len(moves.read_text(encoding="utf-8").splitlines()) if moves.is_file() else 0,
    3367-        "limit": load_config(root)[0]["land"]["moves"],
    3368-    }  # fmt: skip
    3369-    train = read_train(root)
    3370-    if train and folder.name in train["order"]:
    3371-        out["moves"] = train["moves"]
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 3

Command:
    git diff HEAD; uv run --group dev pytest tests/test_land.py -q -k "placeholder or path or home" 2>&1 | tail -8
Exit: 0
Output:
    +    ]
    +    factory._record_land(root, folder, "stop", problems)
    +    text = (folder / factory.LAND_STEP).read_text(encoding="utf-8")
    +    assert root.as_posix() not in text and f"{home}/" not in text, text
    +    assert "- PROBLEM: ran the change's own code: <path-to-clone>/scripts/sdlc.py" in text, text
    +    assert "- PROBLEM: see <home>/notes/why.md" in text, text
    +    scan = _load("nothing_local_for_land", ROOT / "tests" / "test_nothing_local.py")
    +    assert scan.forbidden(root) == []
    +    assert factory.read_land_step(text)["problems"] == [
    +        "ran the change's own code: <path-to-clone>/scripts/sdlc.py",
    +        "see <home>/notes/why.md",
    +    ]
    +
    +
     @needs_uv
     def test_nothing_rewrites_decision_md(tmp_path, capsys) -> None:
         """145 R10: on an escalated change, `decisions`, `ask`, `sdlc.py gate`, `land-check` and the
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 104 deselected in 20.90s

## Run 2

Session: c180d314-8fd8-461a-af8f-302317058070
Task: mend

### Call 1

Command:
    cat .sdlc/work/256-land-step-placeholders/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/256-land-step-placeholders/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    ls .sdlc/work/256-land-step-placeholders; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    build
    intent.md
    reviews
    runs

### Call 3

Command:
    git diff $(git merge-base HEAD main) HEAD -- plugins tests
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    git status --short; git log --oneline -3; git diff HEAD -- plugins tests
Exit: 0
Output:
    +    problems = [
    +        f"ran the change's own code: {root.as_posix()}/scripts/sdlc.py",
    +        f"see {home}/notes/why.md",
    +    ]
    +    factory._record_land(root, folder, "stop", problems)
    +    text = (folder / factory.LAND_STEP).read_text(encoding="utf-8")
    +    assert root.as_posix() not in text and f"{home}/" not in text, text
    +    assert "- PROBLEM: ran the change's own code: <path-to-clone>/scripts/sdlc.py" in text, text
    +    assert "- PROBLEM: see <home>/notes/why.md" in text, text
    +    scan = _load("nothing_local_for_land", ROOT / "tests" / "test_nothing_local.py")
    +    assert scan.forbidden(root) == []
    +    assert factory.read_land_step(text)["problems"] == [
    +        "ran the change's own code: <path-to-clone>/scripts/sdlc.py",
    +        "see <home>/notes/why.md",
    +    ]
    +
    +
     @needs_uv
     def test_nothing_rewrites_decision_md(tmp_path, capsys) -> None:
         """145 R10: on an escalated change, `decisions`, `ask`, `sdlc.py gate`, `land-check` and the

### Call 5

Command:
    uv run --group dev pytest tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 3.64s

