# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8bda9768-3096-4293-b823-14f3f4fddcd9
Task: land-review

### Call 1

Command:
    git diff dc704356846d369214c3dbb25cb93af1d75581d0...HEAD --stat && ls .sdlc/work/644-gate-fresh-while-code-unchanged .sdlc/work/644-gate-fresh-while-code-unchanged/build; cat .sdlc/work/644-gate-fresh-while-code-unchanged/intent.md; cat .sdlc/work/644-gate-fresh-while-code-unchanged/checks.md
Exit: 1
Output:
    - Never let a code edit pass ungated: freshness is keyed on the code as it stands when `verdicts`
      reads it, not only on the last snapshot, since a mend or answer can edit code and nothing
      snapshots after it.
    - The landing's gate, the bisect and a patch round's gate keep their own freshness rules unchanged.
    - Old gate records keep reading: a `Build:` hashed the old way is simply not current.

    ## Open questions

    - Is the gate keyed on a fresh hash of the landable paths (`_landing_hashes()`, as the snapshot
      writes them) taken at each `verdicts`, or on the `Changed:` digest the round check already
      records? Whichever covers an edit made after the last snapshot.

    ## Approach

    Change `build_hash()` to hash the change's landable paths as they stand now (the same
    `_landing_hashes()` the snapshot uses), not the report and the stored snapshot, so `_gate_state()`,
    `cmd_gate()` and `take_check()` all key on the code. Keep its name, or rename it with its three
    callers. Update the docstring and the factory README's account of when a round gate runs again.
    Test the two cases in the Outcome with the gate stand-ins the gate tests already use.
    [31m[bat error][0m: '.sdlc/work/644-gate-fresh-while-code-unchanged/checks.md': No such file or directory (os error 2)

### Call 2

Command:
    git diff dc704356846d369214c3dbb25cb93af1d75581d0...HEAD -- plugins tests/test_factory_gate.py | head -400; cat .sdlc/work/644-gate-fresh-while-code-unchanged/build/round-1.gate.md
Exit: 0
Output:
     def test_a_check_after_a_red_gate_is_the_next_attempt(tmp_path, capfd) -> None:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: e701b96b235c69ece9fde3c2cc04b752e85036d4
    Changed: df9cdb1ca879b50cfed2e5a143a57ec6d91cf3bf435294b6ecb19503602df90a
    Build: 2a39214c2b991b3a
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 524.2s, ended 2026-12-27T23:57:02Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 3

Command:
    grep -n "def _landing_hashes" -A25 plugins/factory/scripts/factory.py | head -50; uv run --group dev pytest tests/test_factory_gate.py -q -k "644 or stays_current or unsnapshotted or no_code or edits_the_tree or taken_once" -p no:cacheprovider 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    5553-
    5554-
    5555-@memo_call
    5556-def cmd_snapshot(root: Path, ident: str, n: int) -> int:
    5557-    """Write `build/round-<N>.files`: a hash of every path the change touches as round `n`'s build
    5558-    left it, so the next round's reviewers read what the rework changed, but a path that can never
    5559-    land (`landing._unlanded()`, 415), a gate's output the base ignores. A file in the change's
    5560-    folder, never a commit, a stash or anything under `.git/`. The build is whole once this is
    5561-    written, so a green `check` that ran on it is then taken as the round's gate attempt, `gate`
    5562-    in what it prints saying so, or why not (`take_check()`, 559)."""
    5563-    folder, refusal = find_change(root, ident)
    5564-    if refusal:
    5565-        return emit({"refusals": [refusal]}, 1)
    5566-    if n < 1:
    5567-        return emit({"refusals": ["a round is 1 or more"]}, 1)
    5568-    base = _base(root)
    5569-    if base is None:
    5570-        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    .........                                                                [100%]
    9 passed, 237 deselected in 13.33s

