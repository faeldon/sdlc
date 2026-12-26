# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bd79282a-82c3-4f9d-b292-ba2bf807baab
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/594-landing-scans-every-pushed-file/.sdlc/work/594-landing-scans-every-pushed-file && ls -R . | head -50 && cat intent.md && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) HEAD | tail -15
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: aaa656df4fcb8b2d4b8687a6795c4bd1b8fc0139
    Changed: a9481b10f2487bc8cbb8a5afe75c5112d719617f207e2c472095d23091ced4e3
    Build: 2f91ad4d084ebedd
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 461.0s, ended 2026-12-26T04:55:35Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    ed027a90 File 2026-12-26-24
    e684f423 Update 2026-12-26-19
    f758489e File 2026-12-26-19
    a6e21422 File 2026-12-26-18
    171282bc File 2026-12-26-17

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/594-landing-scans-every-pushed-file && git status --short | head; cat .sdlc/work/594-landing-scans-every-pushed-file/build/round-1.md | head -40; git diff HEAD --stat | tail; git branch --show-current; git log --oneline -3 --stat | head -20
Exit: 0
Output:
     docs/REFERENCE.md                    |  7 +++--
     plugins/factory/README.md            |  8 +++--
     plugins/factory/scripts/factory.py   | 39 ++++++++++++++++--------
     plugins/factory/scripts/train.py     | 58 ++++++++++++++++++++++++++++++------
     plugins/factory/skills/land/SKILL.md |  4 +--
     tests/test_factory_gate.py           |  2 +-
     tests/test_modules.py                |  3 ++
     tests/test_train.py                  | 36 ++++++++++++++++++++++
     tests/test_train_lifecycle.py        |  4 +--
     9 files changed, 128 insertions(+), 33 deletions(-)
    594-landing-scans-every-pushed-file
    ed027a90 File 2026-12-26-24
     .sdlc/work/inbox.md | 14 ++++++++++++++
     1 file changed, 14 insertions(+)
    e684f423 Update 2026-12-26-19
     .sdlc/work/inbox.md | 24 ++++++++++++------------
     1 file changed, 12 insertions(+), 12 deletions(-)
    f758489e File 2026-12-26-19
     .sdlc/work/inbox.md | 14 ++++++++++++++
     1 file changed, 14 insertions(+)

### Call 3

Command:
    git diff plugins/factory/scripts/train.py; uv run --group dev pytest tests/test_train.py -q -k "pushed_file or leak" -n 1 2>&1 | tail -5; cat .sdlc/work/594-landing-scans-every-pushed-file/decisions.md | tail -20
Exit: 0
Output:
    +            lines = (root / rel).read_text(encoding="utf-8").splitlines()
    +        except (OSError, UnicodeDecodeError):
    +            continue
    +        found += [f"{rel}:{n}" for n, line in enumerate(lines, 1) if pattern.search(line)]
    +    return found


     def _reuse_gate(tree: Path, name: str, stacked: str, found: dict) -> str | None:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 10.32s
    # Decisions

    - [ ] D1 (builder round 1, default): Outside the change folders, should the landing scan look only for the main checkout's `.sdlc/terms.local` terms, not the leak patterns (the `DEFUSE` shapes)? The Outcome asks for both, and the open quest
      - OPTION: terms only — this closes the bug's gap, because the terms are what a remote runner never sees. The repo's own scan already applies the patterns there. It leaves `tests/test_nothing_local.py` alone; that file plants home paths on
      - OPTION: patterns and terms, as the Outcome says — every landing that edits `tests/test_nothing_local.py` would fail, and a host's own legitimate home-path text in any file a change touches would block its landing. It would need a skip l
      - WHY: the bug is the terms file missing on the runner, and the patterns already run there. Switching back is a one-line change in `pushed_leaks()`.
      - REASON: spec

