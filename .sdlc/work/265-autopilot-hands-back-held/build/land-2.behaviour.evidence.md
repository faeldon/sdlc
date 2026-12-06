# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 619ecba6-695f-48a1-8785-529b4603e0bd
Task: land-review

### Call 1

Command:
    git diff 65a9322574f89e83ca68c36b9a245ead18a626d4...HEAD --stat; cat .sdlc/work/265-autopilot-hands-back-held/build/round-*.gate.md | tail -20; ls .sdlc/work/265-autopilot-hands-back-held
Exit: 0
Output:
        Plugin directory checks for <path-to-clone>/.claude/worktrees/265-autopilot-hands-back-held/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    build
    decision.md
    decisions.md
    findings.md
    intent.md
    plan.md
    reviews
    runs

### Call 2

Command:
    cat .sdlc/work/265-autopilot-hands-back-held/build/land-2.md; git diff 65a9322574f89e83ca68c36b9a245ead18a626d4...HEAD -- tests/test_autopilot.py | head -80; uv run --group dev pytest tests/test_autopilot.py -q -k held_ready 2>&1 | tail -5
Exit: 0
Output:
    +    name, mine, folder = _only(root)
    +    assert mine["place"] == "held" and "touches guarded paths" in mine["why"]
    +    assert _stage_of(folder) == "test"
    +    assert [r["change"] for r in factory.ready(root)] == [name]
    +    assert not steps.ran("train", "--begin") and not out["landed"]
    +    # The landing sees the hold: a signal, so its WAIT never approves itself (`land.auto`).
    +    code, got, _ = _quiet(factory.landing.cmd_land_check, root, [])
    +    (entry,) = got["batch"]
    +    held = [s for k, s in zip(entry["signal_kinds"], entry["signals"], strict=True) if k == "held"]
    +    assert held and "touches guarded paths" in held[0], entry
    +    assert got["clear"] is False
    +
    +
    +def test_a_held_escalate_is_handed_back_at_stage_test(tmp_path, capsys, monkeypatch) -> None:
    +    """265 D1: a held ESCALATE moves to `stage: test` too, as the supervisor's run leaves one."""
    +    real = ap.finish
    +
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 104 deselected in 3.13s

