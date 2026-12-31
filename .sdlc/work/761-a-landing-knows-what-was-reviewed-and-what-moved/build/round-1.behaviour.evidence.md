# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 98687dc3-7bd8-4da1-84e7-08e15f1614ec
Task: review

### Call 1

Command:
    cd .sdlc/work/761-*/ && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
       to; and the limit in a person's round and in a train's.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 2ca790f368717d9d6cf3b8a763ea10a73302aeb0
    Untracked: 1
    Changed: aac646ecd0cbae35d1cb8a7f6bfac514542e4506d02c9b4aa29c84aa9b97576b
    Build: cd09d6688a5a0e99
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 491.3s, ended 2026-12-31T00:04:59Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/761-*/ && git diff --stat 363ac61e1b20bcc8e7046bd1fac377361e8eadd5 | tail -20; git diff 363ac61e1b20bcc8e7046bd1fac377361e8eadd5 -- plugins/factory/scripts | head -500
Exit: 0
Stages: 0 0
Output:
    +    or not, and the change's landing records (`_stray()`), and that
         every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()` and the
         worktree's `_status_entries()`, each read once, before anything is staged), then, in a train
         that kept the stages, writes the vouched `LAND_RESOLUTION` (`_write_resolution()`), then
    @@ -4510,10 +4511,12 @@ def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) ->
             )
             return factory.landing._land_refused(root, folder, {}, why, plain)
         files = factory._conflicted(root)
    -    # Where a deleted file's content went (`factory.deleted_sides()`): the resolver may carry the
    -    # other side's edit into those files, so they pass the fence and are staged with the conflict's.
    +    # Where a deleted file's content went (`factory.deleted_sides()`), or a split file's lines
    +    # (`factory.split_sides()`, 761): the resolver may carry the other side's edit into those
    +    # files, so they pass the fence and are staged with the conflict's.
         sides = factory.deleted_sides(root)
    -    moved = list(dict.fromkeys(p for d in sides for p in d["moved"]))
    +    split = factory.split_sides(root)
    +    moved = list(dict.fromkeys(p for d in [*sides, *split] for p in d["moved"]))
         # The replayed commit's own paths and the index as the resolution left it, each read once,
         # before this script stages anything (198 R8, R9).
         replayed, staged = _replayed(root), _staged(root)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/761-*/ && git diff 363ac61e --stat -- tests >/dev/null; git diff 363ac61e -U0 -- tests | grep -E '^\+def test_|^\+\s+def test_' ; 
Exit: 0
Stages: 0 0
Output:
    +def test_a_reviewed_patch_round_clears_only_what_it_changed_on_reviewed_content(tmp_path) -> None:
    +def test_a_put_back_change_keeps_an_edit_a_reviewed_round_opened_on(tmp_path, capsys) -> None:
    +def test_a_patch_round_stops_at_its_third_red_gate_whatever_its_fixes_say(
    +def test_a_split_files_conflict_carries_the_edit_to_where_its_lines_went(

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/761-*/ && SDLC_CPUS=2 uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_land_base.py tests/test_patch_round.py tests/test_train_resolve.py tests/test_prompts.py -k "reviewed_patch_round or put_back or third_red or split or unreviewed" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ............                                                             [100%]
    12 passed in 8.33s

