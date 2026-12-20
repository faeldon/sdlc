# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5d4c3146-5074-4c31-b747-58c994f6879a
Task: review

### Call 1

Command:
    cd .sdlc/work/480-patched-change-lands-in-one-step && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -80
Exit: 0
Output:
    - *Always:* write records only in the change's folder, vouched before they're written; stage with literal pathspecs; make every refusal before the first write at `stage: test`.
    - *Ask first:* any change to the train's reading or to `_run_loop()`'s repeated-step stop.
    - *Never:* edit code at landing; amend a round twice; add a trailer, a command, a skill step or a config key.

    ## Contracts touched

    - **The landing never edits code** (factory README; intent's Constraints). Only a record in the change's folder and the commit message change. The round's code paths are already in the worktree, and ship stages them today.
    - **Records are vouched before they are written** (`vouched()`, `RECORDS_LEDGER`, AGENTS.md *The factory*). The `.amended` record is vouched by `factory._vouch()` before `write_text`, as `_amend_patch()` does. Because it's in the folder bef
    - **`factory.py` never imports `sdlc.py`; core reads factory records through `factory_records.py` copies, pinned** (`tests/test_modules.py`). `PATCH_RECORDS` and the `.amended` name don't change, so no copy moves. Nothing in `scripts/` pars
    - **Every path the landing stages is a literal pathspec** (`_stage()`, 456). Any staging this adds goes through `_stage()`, and R1's test may reuse the spy from the 456 R18 test.
    - **A commit that stages what the change didn't write** (`.sdlc/REVIEW.md`). Nothing new is staged outside the change's folder. Untracked paths are still `_ship_args()`'s decision, unchanged.
    - **Git state read after the step that changed it** (`.sdlc/REVIEW.md`). The plan is read before ship stages anything. The round's paths come from the worktree's tree (`worktree_tree()`, which ignores the index), so ship's staging can't cha
    - **The landing commit's message shape.** The paragraph already exists (456 R18), and `Sdlc-Landed:` stays on the last line. The existing tests that assert `message.splitlines()[-1] == "Sdlc-Landed: by=person"` still hold.
    - **The scripts run on Windows.** `write_text` passes `newline="\n"`, and paths in the record are git's POSIX output.
    - **`[review] sensitive`.** `plugins/factory/scripts/landing.py` is on the list, so this change gets the deep review. No invariant has to change.

    ## Alternatives rejected

    - **`patch_unamended()` skips rounds that the landing commit already holds** (the intent's second option). The commit would then never carry the `Patched (patch-<k>):` paragraph, which is the only place history says what a round patched. De
    - **Removing the `pre is None and patch_unamended()` check from the train's reading** (the subtraction). It's what amends a put-back change's later round into its kept commit. Without it, 456 R18 breaks: a second put-back would drop the rou

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/480-patched-change-lands-in-one-step && cat .sdlc/work/480-*/checks.md; head -30 .sdlc/work/480-*/build/round-1.gate.md; git status --short | head
Exit: 0
Output:
          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/480-patched-change-lands-in-one-step/

### Call 3

Command:
    grep -n "before its first landing" plugins/factory/README.md; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -c "done before its first landing goes into that landing's own commit, with its \`Patched (patch-<k>): …\` paragraph"
Exit: 0
Output:
    749:done before its first landing goes into that landing's own commit, with its `Patched
    1

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_land.py::test_a_patch_round_done_before_the_first_landing_goes_into_its_commit tests/test_land.py::test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun tests/test_train.py::test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 17.32s

## Run 2

Session: 21f40664-b0d5-4ff7-bf99-e12b7ec7ed5e
Task: mend
Replaced: 3bc58120afab40e9

### Call 1

Command:
    cd .sdlc/work/480-patched-change-lands-in-one-step && ls . build reviews 2>/dev/null; cat intent.md; ls reviews/round-1 2>/dev/null
Exit: 0
Output:
    - The landing never edits code. Only records and the message change.
    - A patch round is never amended twice, and a rerun of `land` after a partial run changes nothing
      more.
    - `landing.py` is a `[review] sensitive` path, so this change runs at full depth.

    ## Open questions

    - ~~Should the first commit write the `.amended` record and the paragraph (one path shared with
      `_amend_patch()`), or should `patch_unamended()` skip rounds that a landing commit already
      holds?~~ Resolved: the first commit writes them, sharing the reading half with `_amend_patch()`
      (spec Design, Alternatives rejected).
    - ~~Does a patch round that ended `stop` (not `done`) before the first landing need the same care,
      or does `unbuilt` already keep such a change out of the batch?~~ Resolved: no; `patch_unamended()`
      counts only done rounds, and `unbuilt` shows a stopped one to the person (spec Edge cases).
    behaviour.md
    code.md
    docs.md
    security.md
    test.md

### Call 2

Command:
    git log --oneline -5; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    1f7e2f56 File 2026-12-20-4
    598b4ca9 Close 478-agent-park-loose-ends
    115ec579 An agent park survives its siblings, and a parked step writes no snapshot
    384f9416 Close 477-ansi-c-citation-matches
    5f063794 A citation with an ANSI-C escape matches the call that ran it

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/480-patched-change-lands-in-one-step; git status --short | head -20; cat .sdlc/work/480-*/spec.md | head -120; cat .sdlc/work/480-*/checks.md; head -30 .sdlc/work/480-*/build/round-1.gate.md
Exit: 0
Output:
    Seconds: 375.3
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 4

Command:
    uv run --group dev pytest tests/test_land.py -k "patch" -q -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....                                                                    [100%]
    5 passed in 3.74s

### Call 5

Command:
    uv run --group dev pytest tests/test_train.py -k "patch or put_back" -q -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 10.33s

### Call 6

Command:
    grep -n "first landing" plugins/factory/README.md
Exit: 0
Output:
    749:done before its first landing goes into that landing's own commit, with its `Patched

