I've built change 427: a landing train now reuses an earlier green slow build when a landing fix that touches no `build_when` or sensitive path is the only thing that changed. The new and existing build tests pass, and the full gate passed too (6508 passed, 76 skipped). The work is uncommitted.

One call you should check: the intent says the green build must sit on "an earlier tip of the same train", but a train never builds before a fix. A fix the reviewers keep ejects the change and the train stops; the fix is only made by the next train, begun with `--fix`. Read literally, the feature would never fire for issue #381. So I look in the tip change's own earlier build records (`build/land-<k>.build.md`), not the train's state, and treat "same train" as same base commit, same changes, same order. It's raised as D1 below.

**Slices built**
- **Reuse after a docs-only fix.** In `plugins/factory/scripts/landing.py`, `_train_build()` asks the new `_reusable_build()` before it would start the build. An earlier build is reused only when all of these hold:
  - its record is vouched, it passed, it really ran (not itself a reuse), and it ran the same command the base branch names now;
  - git can still find its commit, and that commit and the tip are each exactly as many commits above the train's base as there are changes, each bringing in the right change in order (`_stack_matches()`);
  - `build_when` is set and is a valid regex;
  - every path that differs, outside `.sdlc/work/`, misses both `build_when` and `[review] sensitive`.

  If any of these fails, the build runs in full. `_reuse_build()` then adds a vouched PASS attempt to the tip's current build record. It has `Exit: reused`, a `Reused: land-<k> attempt <i>, build <hash>` line and the output line `build: reused from land-<k>`, and no `Seconds:` line because nothing ran. The train's reading carries a `reused` entry, and the loop prints `train: build reused from land-<k> on <change>`.
- **Full runs** for a fix touching a `build_when` path, a sensitive path, a moved base, or a changed batch.
- **Docs:** the landing paragraph in `plugins/factory/README.md`, and *Three commands* in `docs/REFERENCE.md`.

**Tests added** (`tests/test_train.py`)
- `test_a_docs_only_fix_reuses_the_green_build`: a change is reviewed, kept and ejected, then rerun with a docs-only fix. The second train has no `build` step, the reading reports the reuse from `land-1`, and the new round's record is vouched and says it was reused. It failed before the code, for the expected reason: `build` was still named.
- `test_a_fix_the_green_build_cant_cover_runs_it_in_full`, with cases `build-when`, `sensitive`, `moved-base` and `changed-batch`. These passed before the code existed, so I removed each rule from `_reusable_build()` in turn: all four failed, and I put the file back.

**Runs:** the 15 named build tests passed, and lint and format are clean.

**`plan.md`** was written first. The only later change was the second test's name, plus a note that both tests read the record from the landed commit, because close removes the worktree.

**Left in `notes.md`**
- The loop's printed reuse line has no `train --run` test of its own; the tests check the reading it prints from.
- If a reader ever counts attempts in `.build.md` records, it should skip `Reused:` attempts.

**Decisions**
- DECISION: [default] Look for the earlier green build in the tip change's own vouched build records from any earlier landing round, as long as the base commit, changes and order match, rather than only in the running train's state. Going ahead with this unless told otherwise.
  - OPTION: earlier landing rounds' records, same base, changes and order — fixes #381 as reported (a kept fix always lands in the next train); depends on the old commit still being in the repo, and runs the build in full once `gc` prunes it
  - OPTION: only the running train's state — the intent's literal words; a fix after a kept review always comes in a new train, so this never reuses anything
  - WHY: the intent's Problem and its first outcome describe the next-train case, and `build: reused from land-<n>` names an earlier landing round

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 427
$ uv run --group dev pytest -q -n 1 tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover or which_changes_call_for_the_build or red_build_stops or train_of_one_runs_the_build or no_build_runs_unless"
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py
```
