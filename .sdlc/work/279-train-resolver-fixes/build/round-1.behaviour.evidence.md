# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9e3ed0ff-4891-4937-a149-a25099f24753
Task: review

### Call 1

Command:
    cd .sdlc/work/279-train-resolver-fixes && ls . build; cat intent.md; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The resolver's and the builder's briefs say to edit with the Edit tool, never sed -i

    Each brief gains one sentence, which only an edit taking it out again could remove.

    ```sh
    grep -q 'Edit with the Edit tool, never `sed -i`' plugins/factory/agents/resolver.md && grep -q 'Edit files with the Edit tool, never `sed -i`' plugins/factory/agents/builder.md
    ```
    # Decisions

    - [ ] D1 (builder round 1, default): Only name a recognised sed backup in the refusal, never delete it from the script. Going ahead unless told otherwise.
      - OPTION: name only — the resolution check never deletes a file in a change's worktree; the person, or the train run, runs one `rm`
      - OPTION: delete it automatically — no stop on a `-E` file; but the script would delete a file it only guessed is a backup, and a real `foo-e` beside `foo` would be lost
      - WHY: the intent's Outcome says "naming the backups to delete", and the script has never deleted files in a worktree

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/279-train-resolver-fixes && git diff $(git merge-base HEAD main) --stat | tail -15; git diff $(git merge-base HEAD main) -- plugins/factory/scripts plugins/factory/agents; cat .sdlc/work/279-train-resolver-fixes/build/round-1.md | head -40
Exit: 0
Output:
    - `test_factory_docs.py`, `test_factory_agent.py` and `test_nothing_local.py`: 148 passed.
    - Ruff check and format on the two changed Python files: clean.

    **`checks.md`:** one acceptance check, a grep for the new sentence in both briefs, since only a revert could remove it. It passes.

    **Left in `notes.md`** (unticked): the refusal for leftover conflict markers gives `sdlc.py resolve --continue` or `--abort` as its way on. In a train, the way on that works is `factory.py resolve --continue` or eject, as the other refusals

    - DECISION: [default] Only name a recognised sed backup in the refusal, never delete it from the script. Going ahead unless told otherwise.
      - OPTION: name only — the resolution check never deletes a file in a change's worktree; the person, or the train run, runs one `rm`
      - OPTION: delete it automatically — no stop on a `-E` file; but the script would delete a file it only guessed is a backup, and a real `foo-e` beside `foo` would be lost
      - WHY: the intent's Outcome says "naming the backups to delete", and the script has never deleted files in a worktree

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_train.py -k "sed_backup or rerun_commit_that_lands or outside_its_files or outside_the_moved or staged_path_the_replayed or moved_file_the_resolution"
    $ uv run --group dev pytest -q -n 4 tests/test_factory_docs.py tests/test_factory_agent.py tests/test_nothing_local.py
    $ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
    $ grep -q 'Edit with the Edit tool, never `sed -i`' plugins/factory/agents/resolver.md && grep -q 'Edit files with the Edit tool, never `sed -i`' plugins/factory/agents/builder.md

### Call 3

Command:
    uv run --group dev pytest -q tests/test_train.py -k "sed_backup or rerun_commit_that_lands"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 187 deselected in 72.27s (0:01:12)

### Call 4

Command:
    cat .sdlc/work/279-train-resolver-fixes/build/round-1.gate.md | head -3
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

