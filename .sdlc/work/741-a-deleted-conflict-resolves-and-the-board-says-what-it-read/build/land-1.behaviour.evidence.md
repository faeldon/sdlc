# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 66d5dd20-84ad-4d19-b688-ae79fab15292
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/741-a-deleted-conflict-resolves-and-the-board-says-what-it-read; ls .sdlc/work/741-a-deleted-conflict-resolves-and-the-board-says-what-it-read; cat .sdlc/work/741-a-deleted-conflict-resolves-and-the-board-says-what-it-read/intent.md; cat .sdlc/work/741-a-deleted-conflict-resolves-and-the-board-says-what-it-read/spec.md | head -150; git diff 3af73bd6040665c0c0726c09dc372beb0740b00c...HEAD --stat
Exit: 0
Output:
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-ui.sessions                      |    1 +
     .../runs/reviewer-ux.sessions                      |    1 +
     .../runs/session-start.jsonl                       |    7 +
     .../runs/step.md                                   |    6 +
     docs/REFERENCE.md                                  |    4 +-
     scripts/board.py                                   |   29 +-
     scripts/run_records.py                             |   51 +-
     scripts/sdlc.py                                    |   75 +-
     skills/ship/SKILL.md                               |    2 +-
     skills/ship/conflict.md                            |    4 +-
     skills/ship/docs.md                                |    4 +-
     tests/test_board.py                                |  121 +-
     tests/test_preflight.py                            |   47 +
     tests/test_readiness.py                            |   11 +
     tests/test_resolve.py                              |   74 +
     44 files changed, 3358 insertions(+), 32 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/741-*; cat .sdlc/work/741-a-deleted-conflict-resolves-and-the-board-says-what-it-read/build/round-1.gate.md; ls .sdlc/work/741-a-deleted-conflict-resolves-and-the-board-says-what-it-read/checks.md; export SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n 2 tests/test_resolve.py tests/test_preflight.py tests/test_board.py -k "resolve or context or reviewed or unreadable or gate or tick or notes or link or task" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 475b3a86ea0e4e8ec433ef4ee6a2e09d76d7d0c9
    Changed: 4aa5849f44892078d4f5a63e1004ef055a9fcbb3fd287b0f6583b7be2c0d135c
    Build: 0651b935b157f8ea
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 350.7s, ended 2026-12-30T16:22:07Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    (eval):1: no matches found: .sdlc/work/741-a-deleted-conflict-resolves-and-the-board-says-what-it-read/checks.md
    bringing up nodes...
    bringing up nodes...

    ..................s.........s.......s...s.........sss..s................ [ 58%]
    ...................................................                      [100%]
    115 passed, 8 skipped in 10.65s

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/741-*; uv run --group dev pytest -q -n 2 tests/test_resolve.py 2>&1 | tail -3; git diff 3af73bd...HEAD -- scripts/sdlc.py | head -200
Exit: 0
Stages: 0 0
Output:
         """`context`'s report for checkout `root` against `base`, for `context` and `preflight`, its
    -    diff `found` when the caller has read it. None when there is no merge base."""
    +    diff `found` when the caller has read it. None when there is no merge base. Its docs lists
    +    are the base branch's first, then the checkout's, each once (`_docs_lists_at()`), so a
    +    change adds to them and never takes from them; `reviewed` is both `[docs] reviewed` lists, as
    +    the config writes them, for ship's docs reviewer."""
         cfg, _, _ = load_config(root)
         if found is _UNREAD:
             found = changed_paths(root, base) if base else None
         if found is None:
             return None
         mb, rows = found
    +    at = _docs_lists_at(root, base) or {k: [] for k in DOCS_LISTS}
    +    lists = {k: list(dict.fromkeys([*at[k], *cfg["docs"][k]])) for k in DOCS_LISTS}
         out = {"base": base, "merge_base": mb, "changed": len(rows)}
    -    return out | _context_of(root, cfg["docs"]["context"], rows)
    +    return out | _context_of(root, lists["context"], rows) | {"reviewed": lists["reviewed"]}


     def _context_of(root: Path, listed: list[str], rows: list[tuple[str, str, str | None]]) -> dict:

