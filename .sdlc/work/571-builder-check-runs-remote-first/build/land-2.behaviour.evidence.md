# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1789c256-91be-4e98-9940-ee04459a20f3
Task: land-review

### Call 1

Command:
    W=.sdlc/work/571-builder-check-runs-remote-first && cat $W/intent.md; ls $W $W/build; cat $W/checks.md; git diff --stat bd4ef222ee2cdf588bb8429d536d6e554d40b754...HEAD; cat $W/build/round-*.gate.md | tail -30
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (7)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/571-builder-check-runs-remote-first/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    head -12 .sdlc/work/571-builder-check-runs-remote-first/build/round-2.gate.md; cat .sdlc/work/571-builder-check-runs-remote-first/reviews/round-2/behaviour.md; git diff bd4ef222ee2cdf588bb8429d536d6e554d40b754...HEAD -- plugins/factory/scripts/factory.py tests/test_factory_gate.py
Exit: 0
Output:
    +    if since == "tree":
    +        _edit(root, "README.md")
    +    else:
    +        remote = "echo remote-ran" + (" again" if since == "remote" else "")
    +        check = "echo another" if since == "check" else "echo full-ran"
    +        extra = f'round_check = "true"\nround_remote = {json.dumps(remote)}\n'
    +        _gate_config(root, check, extra=extra)
    +    _build_report(root, 1)
    +    gate = _snapped(root, capfd)["gate"]
    +    if since == "check":
    +        assert gate["taken"] is True, gate
    +        return
    +    assert gate["taken"] is False, gate
    +    assert {"tree": "README.md", "remote": "round_remote"}[since] in gate["why"], gate
    +    assert _verdicts(root, capfd)["next"] == "gate"
    +
    +
     def test_the_builders_prompts_name_the_check_command(tmp_path, capsys) -> None:
         """155 R6: every prompt the builder is sent names the full `check` command, this factory's
         own script by its absolute path; no reviewer's, arbiter's or approver's does."""

### Call 3

Command:
    uv run --group dev pytest tests/test_factory_gate.py -q -n 1 -k "check" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....................................................                     [100%]
    52 passed in 24.64s

