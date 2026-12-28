# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cfd4a31c-f706-4c5d-9f8a-615d0a8d921c
Task: land-review

### Call 1

Command:
    ls .sdlc/work/643-failed-build-resumes-its-session/ .sdlc/work/643-failed-build-resumes-its-session/build 2>/dev/null; cat .sdlc/work/643-failed-build-resumes-its-session/intent.md; cat .sdlc/work/643-failed-build-resumes-its-session/spec.md 2>/dev/null | head -80; git diff 26fa50de2aa416ca937e87c38f039e2cdc9c63ea...HEAD --stat
Exit: 0
Output:
     .../runs/held.md                                   |   5 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  47 +
     .../runs/marshal-1.checked.md                      |   5 +
     .../runs/marshal-1.md                              |  14 +
     .../runs/marshal.sessions                          |   1 +
     .../runs/owed.md                                   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   6 +
     .../runs/step.md                                   |   6 +
     plugins/factory/README.md                          |  12 +
     plugins/factory/prompts/build.md                   |   4 +
     plugins/factory/scripts/factory.py                 |  78 +-
     tests/prompts/build-report-again.txt               |   3 +
     tests/test_factory_agent.py                        |  39 +
     tests/test_prompts.py                              |  10 +
     34 files changed, 1583 insertions(+), 7 deletions(-)

### Call 2

Command:
    git diff 26fa50de2aa416ca937e87c38f039e2cdc9c63ea...HEAD -- plugins tests/test_factory_agent.py tests/test_prompts.py tests/prompts; cat .sdlc/work/643-failed-build-resumes-its-session/build/round-1.gate.md; ls .sdlc/work/643-failed-build-resumes-its-session/checks.md
Exit: 1
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 5a0893e6c683a5f41bfad2ed2ef84bc8ec78346f
    Untracked: 1
    Changed: c37f7e1be8f89f77eed6cbffe3235d3bab82f85b0f842d747e864c831dbe2938
    Build: d52e681ec311b2f9
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 463.2s, ended 2026-12-28T00:03:53Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    (eval):1: no matches found: .sdlc/work/643-failed-build-resumes-its-session/checks.md

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py -k "failed_build" tests/test_prompts.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed, 283 deselected in 1.15s

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_prompts.py -k "report" 2>&1 | tail -5; grep -n "def failed_build\|def mark_failed_build" -A25 plugins/factory/scripts/factory.py | head -90
Exit: 0
Stages: 0 0
Output:
    9791-        raise OSError(why)
    9792-    before = path.read_text(encoding="utf-8") if path.is_file() else ""
    9793-    text = before + line + "\n"
    9794-    _vouch(root, folder, path, text)
    9795-    path.parent.mkdir(parents=True, exist_ok=True)
    9796-    path.write_text(text, encoding="utf-8", newline="\n")
    9797-
    9798-
    9799-def _append_line(path: Path, line: str) -> None:
    9800-    path.parent.mkdir(parents=True, exist_ok=True)
    9801-    with path.open("a", encoding="utf-8", newline="\n") as f:
    9802-        f.write(line + "\n")
    9803-
    9804-
    9805-def _drop_line(path: Path, line: str) -> None:
    9806-    """Remove the last `line` from `path`, every other line as it was."""
    9807-    with suppress(OSError):
    9808-        lines = path.read_text(encoding="utf-8").splitlines()
    9809-        if line in lines:
    9810-            del lines[len(lines) - 1 - lines[::-1].index(line)]

