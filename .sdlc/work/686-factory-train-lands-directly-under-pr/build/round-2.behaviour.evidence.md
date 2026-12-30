# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3b2dcffb-3607-405f-95c0-b101aa393a44
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr; git status --short | head; cat .sdlc/work/686-*/build/round-*.gate.md | tail -20; grep -n "_direct_resume" -r plugins/factory/scripts/*.py tests/test_land_direct_train.py | head -20
Exit: 0
Stages: 0 0
Output:
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (9)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    plugins/factory/scripts/landing.py:61:train's state until close's record settles it (`_direct_close()`, `_direct_resume()`): close
    plugins/factory/scripts/landing.py:3704:        if handed and (code := _direct_resume(root, folder, state)) is not None:
    plugins/factory/scripts/landing.py:4120:def _direct_resume(root: Path, folder: Path, state: dict) -> int | None:

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr; sed -n 4115,4160p plugins/factory/scripts/landing.py; grep -n "^def test\|no record\|unreadable" tests/test_land_direct_train.py | head -60; ls .sdlc/work/686-*/build/
Exit: 0
Output:
    434:def test_a_direct_train_stops_rather_than_proposing(
    474:def test_a_change_the_marshal_adds_to_a_direct_train_is_proposed(
    519:def test_a_direct_close_stopped_after_its_push_is_finished_on_rerun(
    543:def test_a_lost_race_stops_the_direct_train_cleanly(
    547:    half done (the branch, its worktree and the local base where they were, no record, the mark
    580:def test_stop_and_eject_leave_a_change_handed_to_close(
    600:def test_a_direct_close_the_train_never_heard_finish_is_recorded_landed(
    636:def test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh(
    639:    """R11: a marked change whose `close --check` shows no record has its mark cleared, and the
    655:def test_a_mark_whose_check_won_t_read_is_kept(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr; sed -n 630,700p tests/test_land_direct_train.py; head -12 .sdlc/work/686-*/build/round-2.gate.md; uv run --group dev pytest tests/test_land_direct_train.py -q -k "cleared_and_closed or won_t_read" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
        there = lp._git(remote, "rev-parse", "main")
        code, out = lp._close(reading, capsys)
        assert code == 1 and out["way_on"] == "/sdlc:close 001", out
        assert "no JSON here" in out["refusals"][0], out
        assert not _closes(calls) and lp._git(remote, "rev-parse", "main") == there
        assert factory.read_train(root)["changes"]["001-aa"]["direct"] == {"commits": 1}
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 7d798ea161dd8a416c8febfec40fd7b55c10033e
    Untracked: 1
    Changed: cba54b89c38617835cf9bb0c161834431450562f719f0b8ddcac4172aea3c173
    Weighed: round_check 495.0s here, round_remote 69.2s overhead, so remote
    Remote: round_remote
    ..                                                                       [100%]
    2 passed, 30 deselected in 8.42s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr; cat .sdlc/work/686-*/checks.md 2>/dev/null | head -60
Exit: 0
Stages: 0 0
Output:
    grep -qF 'On `yes, land directly`, add `--way direct`' plugins/factory/skills/land/SKILL.md
    grep -qzE 'A clear batch, which approves itself, never[[:space:]]+passes `--way`' plugins/factory/skills/land/SKILL.md
    grep -cF 'factory.py train *)' plugins/factory/skills/land/SKILL.md | grep -qx 1
    ```

    ## The docs name the direct train

    R17: AGENTS.md, the factory README and REFERENCE.md say what a direct train does, and the README
    no longer says the base is never pushed whatever the answer, so only a revert of that prose could
    fail it.

    ```sh
    grep -qF 'landing._direct_close()' AGENTS.md
    grep -qzE 'a factory train.s[[:space:]]+`yes, land directly`, which approves one such push' AGENTS.md
    grep -qzE 'lands a change directly[[:space:]]+\(686,' AGENTS.md
    grep -qzE 'on the plain `yes` the base branch is never[[:space:]]+pushed' plugins/factory/README.md
    grep -qF 'yes, land directly' plugins/factory/README.md
    grep -qF '**A direct train** (686)' docs/REFERENCE.md
    grep -qzE '`sdlc.py pr-check` says the same offer[[:space:]]+as its `direct` part' docs/REFERENCE.md
    ```

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr; f=plugins/factory/skills/land/pr.md; s=plugins/factory/skills/land/SKILL.md
    grep -qF '**`yes, land directly`**' $f; echo $?; grep -qF -e '--by person' $f; echo $?; grep -qzE 'train --begin <NNN…> --by person[[:space:]]+--way direct' $f; echo $?; grep -qF '`left_direct`' $f; echo $?; grep -qF 'On `yes, land directly`, add `--way direct`' $s; echo $?; grep -qzE 'A clear batch, which approves itself, never[[:space:]]+passes `--way`' $s; echo $?; grep -cF 'factory.py train *)' $s
    grep -qF 'landing._direct_close()' AGENTS.md; echo $?; grep -qzE 'a factory train.s[[:space:]]+`yes, land directly`, which approves one such push' AGENTS.md; echo $?; grep -qzE 'lands a change directly[[:space:]]+\(686,' AGENTS.md; echo $?
    grep -qzE 'on the plain `yes` the base branch is never[[:space:]]+pushed' plugins/factory/README.md; echo $?; grep -qF 'yes, land directly' plugins/factory/README.md; echo $?; grep -qF '**A direct train** (686)' docs/REFERENCE.md; echo $?; grep -qzE '`sdlc.py pr-check` says the same offer[[:space:]]+as its `direct` part' docs/REFERENCE.md; echo $?
    grep -c '^## ' .sdlc/work/686-*/checks.md
Exit: 0
Output:
    0
    0
    0
    0
    0
    0
    1
    0
    0
    0
    0
    0
    0
    0
    2

