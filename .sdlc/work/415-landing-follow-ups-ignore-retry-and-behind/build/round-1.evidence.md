# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a70422c8-0260-4968-90db-86de38f310c9
Task: build

### Call 1

Command:
    ls .sdlc/work/415-landing-follow-ups-ignore-retry-and-behind && cat .sdlc/work/415-landing-follow-ups-ignore-retry-and-behind/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Slice 3 proves the third (brought up to date before the first stack; named in the question; a
      conflict refused, not resolved by an agent).
    - The resolver's rule is prose: an acceptance check in `checks.md`.

    ## Rollback

    `git revert` undoes it all. Nothing is published or migrated; a `build/land-<n>.fixed` marker
    written meanwhile is an extra file in a change's folder that nothing reads after the revert.
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/resolver.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_land.py
     M tests/test_modules.py
    ?? .sdlc/work/415-landing-follow-ups-ignore-retry-and-behind/
    317d1296 Retire 2026-12-17-3
    52c23a8e Close 407-train-reading-asks-git-less
    1853b971 The train's plain reading asks git less

### Call 2

Command:
    ls -R .sdlc/work/415-landing-follow-ups-ignore-retry-and-behind/runs; cat .sdlc/work/415-landing-follow-ups-ignore-retry-and-behind/runs/* 2>/dev/null | head -50; git diff --stat
Exit: 0
Output:
    {"step": "command", "kind": "agent", "since": "2026-12-16T22:57:43Z", "until": "2026-12-16T23:02:45Z", "pool": 301.5, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:02:49Z", "until": "2026-12-16T23:07:51Z", "pool": 301.5, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:07:55Z", "until": "2026-12-16T23:12:56Z", "pool": 301.3, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:13:04Z", "until": "2026-12-16T23:14:55Z", "pool": 110.6, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:14:58Z", "until": "2026-12-16T23:20:00Z", "pool": 301.7, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:20:26Z", "until": "2026-12-16T23:23:27Z", "pool": 181.0, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:23:31Z", "until": "2026-12-16T23:28:32Z", "pool": 301.0, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:28:50Z", "until": "2026-12-16T23:29:20Z", "pool": 30.3, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:29:23Z", "until": "2026-12-16T23:34:24Z", "pool": 300.9, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:34:31Z", "until": "2026-12-16T23:39:32Z", "pool": 301.0, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:40:30Z", "until": "2026-12-16T23:45:31Z", "pool": 300.9, "memory": 0.0, "took": false}
     docs/REFERENCE.md                    |   3 +-
     plugins/factory/README.md            |   5 +-
     plugins/factory/agents/resolver.md   |   4 ++
     plugins/factory/scripts/factory.py   |  79 ++++++++++++----------
     plugins/factory/scripts/landing.py   | 124 +++++++++++++++++++++++++++++++----
     plugins/factory/skills/land/SKILL.md |   9 ++-
     tests/test_land.py                   | 108 +++++++++++++++++++++++++++++-
     tests/test_modules.py                |   2 +
     8 files changed, 285 insertions(+), 49 deletions(-)

### Call 3

Command:
    git diff -- plugins docs tests/test_modules.py
Exit: 0
Output:
    +Its `brought_up` names each far-behind change it brought up to date, and `left_out` each one git
    +couldn't, with why: say each in a line. A change left out is ejected from the start; the rest
    +begin.
    +
     And start the loop with the Bash tool's `run_in_background`:

     ```bash
    diff --git a/tests/test_modules.py b/tests/test_modules.py
    index fa723c70..f89a4b32 100644
    --- a/tests/test_modules.py
    +++ b/tests/test_modules.py
    @@ -178,6 +178,8 @@ LANDING_NAMES = {
         "checks_sha",
         # 308 R7: the landing's acceptance checks cleared before ready, beside `_accept_state()`.
         "cmd_precheck",
    +    # 415: what can never land, by 405's `_base_ignored()`, which a round's snapshot leaves out.
    +    "_unlanded",
     }

     # 171 R1: the build loop's one reading, and every function only it calls.

### Call 4

Command:
    git diff -- tests/test_land.py
Exit: 0
Output:
    +    real = L._say_fixed
    +    monkeypatch.setattr(L, "_say_fixed", lambda *a: "the process stopped here")
    +    code, out = _run(capsys, L.cmd_land_fix, tree, "001", None, True)
    +    assert code == 1 and out["refusals"] == ["the process stopped here"], out
    +    assert _git(tree, "show", "HEAD:README.md").splitlines()[1] == "TWO", "the fix amended in"
    +    assert "Fixed while landing" not in _git(tree, "log", "-1", "--format=%B")
    +    monkeypatch.setattr(L, "_say_fixed", real)
    +    code, out = _run(capsys, L.cmd_land_fix, tree, "001", None, True)
    +    assert (code, out["fixed"], out["already_made"]) == (0, ["README.md"], False), out
    +    message = _git(tree, "log", "-1", "--format=%B")
    +    assert message.count(f"Fixed while landing (land-1): {FIX_WORDS}") == 1, message
    +    code, out = _run(capsys, L.cmd_land_fix, tree, "001", None, True)
    +    assert code == 0 and _git(tree, "log", "-1", "--format=%B") == message, out
    +    assert _git(tree, "status", "--porcelain") == ""
    +    assert _git(tree, "rev-list", "--count", "main..HEAD") == "1"
    +
    +
     @pytest.mark.parametrize("doc, new", [("intent.md", False), ("plan.md", True), ("spec.md", True)])
     def test_a_fix_to_the_changes_own_documents_is_a_fix(tmp_path, capsys, doc, new) -> None:
         """350: a fix whose whole edit is one of the change's own documents (its `intent.md`, tracked,

### Call 5

Command:
    grep -n "^def vouched_text\|^def _git_call\|^def _git_z\|^def _vouch\b\|^def _vouch(" plugins/factory/scripts/factory.py; grep -n "def _base_ignored\|def _behind_base" plugins/factory/scripts/landing.py; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    663:def _git_call(root: Path, args: tuple[str, ...] | list[str], kind: str) -> tuple[int, str]:
    698:def _git_z(root: Path, *args: str) -> list[str] | None:
    4511:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    4551:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    1353:def _behind_base(worktree: Path, base: str) -> tuple[int, list[str]]:
    2837:def _base_ignored(root: Path, paths: list[str]) -> set[str]:
    SDLC_CPUS=1

### Call 6

Command:
    uv run --group dev pytest -q tests/test_land.py -k "far_behind or base_ignores_is_never_unreviewed or retried_fix_commit or landing_fix_is_said or behind_bound or hand_edit_after_the_approver" tests/test_modules.py
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 407 deselected in 12.39s

### Call 7

Command:
    grep -ln "cmd_fresh" tests/*.py
Exit: 0
Output:
    tests/test_factory_decisions.py
    tests/test_factory_gate.py

### Call 8

Command:
    uv run --group dev pytest -q tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 50%]
    ........................................................................ [100%]
    144 passed in 19.97s

### Call 9

Command:
    grep -n "def test.*fresh" tests/test_factory_decisions.py tests/test_factory_gate.py | head -20
Exit: none (The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that )
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 10

Command:
    grep -n "def test.*fresh" tests/test_factory_decisions.py tests/test_factory_gate.py | head -20
Exit: 0
Output:
    tests/test_factory_decisions.py:1474:def test_fresh_holds_an_upgraded_run(tmp_path, capsys, monkeypatch, stage) -> None:
    tests/test_factory_gate.py:734:def test_fresh_fast_forwards_a_change_behind_the_base(tmp_path, capsys) -> None:
    tests/test_factory_gate.py:754:def test_fresh_holds_a_run_that_stopped_part_way(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_gate.py:767:def test_fresh_refuses_a_stage_no_fresh_run_starts_from(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_gate.py:785:def test_fresh_resolves_what_git_can_and_stops_on_a_real_conflict(tmp_path, capsys) -> None:
    tests/test_factory_gate.py:818:def test_fresh_refuses_without_its_own_sdlc(tmp_path, capsys, monkeypatch) -> None:

### Call 11

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py tests/test_factory_decisions.py -k fresh
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 233 deselected in 5.18s

### Call 12

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_modules.py
Exit: 75
Output:
    415-landing-follow-ups-ignore-retry-and-behind: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 13

Command:
    tr -s '[:space:]' ' ' < plugins/factory/agents/resolver.md | grep -qF 'A side that deletes lines is a deletion to keep, never "keep both".'
Exit: 75
Output:
    415-landing-follow-ups-ignore-retry-and-behind: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 14

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    4 files already formatted

### Call 15

Command:
    tr -s '[:space:]' ' ' < plugins/factory/agents/resolver.md | grep -qF 'A side that deletes lines is a deletion to keep, never "keep both".'
Exit: 0
Output:
    (Bash completed with no output)

### Call 16

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 415
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/415-landing-follow-ups-ignore-retry-and-behind/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of wha

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

