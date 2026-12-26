# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6f015edb-68bb-4bda-a476-979faa3f325a
Task: patch-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue; cat .sdlc/work/585-*/build/patch-1.md | head -60; git diff 82e3c4624680ecc24fa15fef4c33048023abd8f8 --stat; ls .sdlc/work/585-*/; cat .sdlc/work/585-*/build/patch-1.gate.md 2>/dev/null | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 1cc3b19d769d6eb4180964c2748b3f46526634e3
    Changed: a3e098c48e6bb0014697f5db9c9ce4002f892f8f671350eabdf21ab5dc7ef6f9
    Remote: round_remote
    Build: 3d930deff58caaf9
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 400.2
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue; git diff 82e3c4624680ecc24fa15fef4c33048023abd8f8 -- scripts plugins docs | head -300; cat .sdlc/work/585-*/checks.md
Exit: 0
Output:
    ```

    ## reference-names-the-filed-issue

    R14: `docs/REFERENCE.md`'s table row and *Issues people file* say the same, and that an adopted
    issue's body is never read and is kept below `<!-- sdlc:filed -->`; only rewording them could fail
    it.

    ```sh
    f=docs/REFERENCE.md; j=$(tr -s '[:space:]' ' ' < "$f"); n=$(printf '%s' "$j" | grep -o 'held on that issue itself' | wc -l); m=$(printf '%s' "$j" | grep -o 'no second issue' | wc -l); test "$n" -ge 2 && test "$m" -ge 2 && printf '%s' "$j" |
    ```

    ## contributing-names-the-tracker-calls

    R14: `docs/CONTRIBUTING.md`'s *Writing a tracker* names `issue()`, `mark()`'s `label=` and
    `keep_from`; only rewording it could fail it.

    ```sh
    j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' "$j" | grep -qF -- '- `issue(number)`:' && printf '%s' "$j" | grep -qF 'close=None, label=True)`' && printf '%s' "$j" | grep -qF '`keep_from`'
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue; uv run --group dev pytest -q -n 1 tests/test_register_github.py -k "adoption or closed_before_start or planted or filed_unread or filed_issue" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 12.07s

