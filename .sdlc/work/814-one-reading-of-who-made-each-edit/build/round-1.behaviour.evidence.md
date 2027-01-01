# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b188e0b2-0a67-4ff0-9ac4-c4dcc37219d1
Task: review

### Call 1

Command:
    cd .sdlc/work/814-one-reading-of-who-made-each-edit && ls; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -20
Exit: 0
Stages: 0 0
Output:
    - **By trees.** `round_owners()` in `landing.py` compares a round's opening and end trees with the
      worktree. It decides what a landing commit takes in, what it refuses, and what it names as
      unreviewed.
    - **By snapshots.** `_patch_strays()` and `_patch_wrote()`, in the same file, decide whether a round
      wrote an untracked file, from hashes, the ask record's list and a set-aside round's tree. A change's
      first landing commit asks both rules about the same files, one after the other (`_ship_args()`, then
      `_patch_plan()`).
    - **By the worktree as it stands.** The train's `_shared_paths()` compares two paired rounds by what
      has changed since each opened, whether or not the round has ended. `_round_diffs()` reads a round's
      trees again for itself.

    Bugs keep coming from this code. The retrospective of 2027-01-01 found that 15 of its window's 40 bugs
    name it, 8 of them introduced by 456 alone. 733, 752, 761, 780 and 789 each fixed one reader. 789 gave
    the put-back path a single reading, and the others stayed as they were.

    ## Outcome

    - One module answers, for each path outside the change's folder: which patch round made it, that none
    ...
    </persisted-output>

### Call 2

Command:
    sed -n 25,200p intent.md | cut -c1-400; echo ======; cat spec.md | cut -c1-500
Exit: 0
Output:
    ## Alternatives rejected

    - **Fix the next wrong reader where it stands.** That has been done five times (733, 752, 761, 780, 789). Each fix left the other readers as they were, and the next bug came from where they disagreed.
    - **Move both rules into the module side by side**, the snapshot rule for a first landing and the tree rule for a put-back. The disagreements above would still be there, just in one file. One rule answers both.
    - **Keep the snapshot rule and retire the tree rule.** A snapshot hashes files against the base. It can't say what a round changed from its opening, or that a path changed after the round ended (789 R4), and it reads a line-ending conversio
    - **Derive "there before" from the trees instead of the ask's `UNTRACKED:` list.** A path in the opening tree but not in the commit would do on a put-back. At a first landing the build's own new files match too, so it needs the build's snap
    - **Record what each round owns as it ends.** That would add a record line, and records from earlier versions lack it, so the reading from trees would have to stay alongside.
    - **Move `_patch_item()` into the module**, as the seed proposed. It builds the commit's `.amended` record and `Patched (patch-<k>)` paragraph. Its filter of paths is what git can stage, not who made them. 500 R5 keeps it beside the commit
    - **Move `_patch_diff()`.** Its callers all read a round still running, whose build is the worktree. That is the intent's one exception, and the guard's list names it.
    - **Move `_round_diffs()`.** It carries a round's content onto the pre-train commit and decides no owner. Moving it would put a write-side helper into a module that only reads.
    - **Move `_asks_read()`.** It decides how `land_signals()` words an unread reading, which is the landing's choice of words. It stays beside the words.
    - **The subtraction.** The change removes `_patch_strays()`, `_patch_wrote()`, `patch_snapshot()`, `_amend_patch()`'s untracked check and `PATCH_STRAYS`, and the first landing's second reading of the same files. It adds back only the one ch

    ## Verification

    - `./check.sh` exits 0. It runs ruff, the format check, `pytest --static`, the suite, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q -n auto --dist worksteal tests/test_land.py tests/test_land_base.py tests/test_train_patch.py tests/test_patch_round.py tests/test_train_loop.py tests/test_modules.py` passes, the new tests of R4 to R13 among
    - `uv run --quiet --script plugins/factory/scripts/factory.py accept NNN`, or the landing's own run of it, shows both `checks.md` sections of R14 passing.
    - `git diff --stat` against the base should show fewer lines in `landing.py`, `train.py` and `round_edits.py` together than `landing.py` and `train.py` held before. That is the intent's "less code", read by the person; no check enforces it.
    - None of the *Checks only a person runs* is due. No skill changes, so the skills' cases aren't in scope, and a remote gate run is the person's to make or skip.

### Call 3

Command:
    cat checks.md; head -30 build/round-1.gate.md; cat decisions.md | head -20
Exit: 0
Stages: 0 0
Output:
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 555.1s, ended 2027-01-01T05:43:23Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    # Decisions

    - [ ] D1 (builder round 1, default): Cut the heat indicator's per-file rows (`TOP` in `.sdlc/function-heat.py`) from 7 to 6 so the new file fits the retrospective's evidence limit. Going ahead with 6 unless told otherwise.
      - OPTION: 6 — its own comment says to cut it this way, and every module stays in the heat reading; each file shows one fewer hot function
      - OPTION: leave `round_edits.py` out of `FILES` — 7 rows stay; `test_heat_reads_every_factory_module` refuses it
      - OPTION: raise `retro.EVIDENCE_LIMIT` — rows stay; a bigger evidence payload for every retrospective
      - WHY: the gate failed at 20,961 against 20,000, and 6 is the cut the file itself documents
      - REASON: policy
    - [ ] D2 (builder round 1, default): Apply R6's rule to a stopped or set-aside round's handed-on edits too: a file there before that round opened, which no earlier round made, isn't handed on. Going ahead unless told otherwise.
      - OPTION: apply it to every round — the rule is one rule, and no file there before any round lands unnamed through a later one
      - OPTION: done rounds only, as R6's words literally say — a stopped round's change to such a file would land with the next round, named only as unreviewed
      - WHY: the intent says never to pick the answer that lets an edit through unnamed
      - REASON: spec

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/814-one-reading-of-who-made-each-edit && grep -nF 'round_edits.py' .sdlc/config.toml docs/CONTRIBUTING.md | head; grep -rnE 'def (_patch_strays|_patch_wrote|patch_snapshot)\(|^PATCH_STRAYS\b' plugins/factory/scripts/; grep -cE '^def (round_owners|unmade_edits|put_back_owners)\(' plugins/factory/scripts/landing.py plugins/factory/scripts/round_edits.py; git status --short | head; uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_modules.py tests/test_train_patch.py -k "round_edits or one_module or shared or aside or docstring" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    .sdlc/config.toml:87:  "plugins/factory/scripts/round_edits.py",
    docs/CONTRIBUTING.md:598:| `plugins/factory/scripts/round_edits.py` | the one reading of which patch round made each edit, which the landing, the train and the patch round all ask; it only reads, loaded and bound as `landing.py` is and list
    plugins/factory/scripts/landing.py:0
    plugins/factory/scripts/round_edits.py:3
     M .sdlc/config.toml
     M .sdlc/function-heat.py
     M docs/CONTRIBUTING.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M tests/round_gate.py
     M tests/test_land.py
    bringing up nodes...
    bringing up nodes...

    ..........................                                               [100%]
    26 passed in 4.74s

### Call 5

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_land.py tests/test_land_base.py tests/test_train_patch.py tests/test_patch_round.py -k "once or reads_the_rounds or before_a_round or stop_tree or put_back or 780 or 789 or shared or kinds or there_before or set_aside or aside" 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........................                                                [100%]
    25 passed in 102.43s (0:01:42)

