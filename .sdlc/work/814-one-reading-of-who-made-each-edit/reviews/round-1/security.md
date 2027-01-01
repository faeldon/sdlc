VERDICT: PASS

## Notes

I found no Critical or High finding. This is a read-only refactor of how the factory decides which patch round made each edit. It adds no new trust boundary: no subprocess of its own (git goes through `factory._git_z()` and `_git()`), no shell, no network, no new dependency, and no secrets.

**Trust boundaries I weighed.** The untrusted input is what the builder and hand edits leave in a change's worktree. The property that matters is that no edit lands unnamed, and that `--by auto` never approves a batch over an edit no review read. I checked it two ways:

- **Every uncommitted path still gets exactly one outcome.**
  - On a put-back, a path is either owned by a round or refused. `unmade_edits()` names every uncommitted path outside the folder that isn't in `owned`, and `after` paths are left out of `made`, so they're refused too. The untracked check that used to sit in `_amend_patch()` gave the same answers: `_counted_dirty()` drops files the base ignores, as the old check did.
  - At `stage: test`, `_ship_args()` adds an untracked path only when the build's snapshot names it or the reading puts it in `owned` or `after`. Anything else is still refused as a stray.
- **The unreviewed signal doesn't depend on who made an edit.**
  - At `stage: test`, `land_unreviewed()` compares content hashes against the reviewed snapshot, carried through reviewed rounds (`_review_reach()`). A wrong owner decides whether a path is taken in or refused. It can't stop a path being named unreviewed.
  - On a put-back, `patch_unreviewed()` checks every owned path through the same `_review_reach()`. It clears a path only where the round's opening content was itself reviewed.
  - So case F (a stopped round's `STOP-TREE:` file now lands with the next round) and case A (a set-aside file) are still named before the yes. The R9 test asserts this: an `unreviewed` signal, `clear: False`, and `--by auto` refused.
- **Failure stays closed.**
  - `round_owners()` returns `None` when it can't read. `_ship_args()` then counts no round's path as made, so those files are refused as strays.
  - `_patch_item()` refuses on `None`.
  - In the train, `unmade_edits() != []` is true for `None`, which sends the change to `land`, and `land` refuses.
- **The module writes nothing.** It stages, commits, amends and writes no file (R2's parametrized test). Record reads go through `vouched()`, `patch_asks()` or `done_record()`.
- **Its review depth is pinned.** `[review] sensitive` now names `round_edits.py`, and it's read from the base branch, so later changes to it get full review.

**Medium, Low and Info:**

- **Info:** when the reading is unread at a first landing and there are untracked round files, `_ship_args()` refuses with the stray wording ("not in the build's snapshot"). It doesn't say the rounds' records wouldn't read. It still fails closed, but the board's line misleads about the cause.
- **Info:** a done round recorded before 789, with no `DONE-TREE:`, now takes in a set-aside round's `ASIDE-TREE:` paths with no `after` split. This only arises with records from versions 614 to 788. `_review_reach()` still names those paths unreviewed, since the round's opening content wasn't reviewed, so nothing lands unnamed.
- **Info:** a path excluded by R6 ("there before") drops out of `round_paths()`, so a train pair may not count it as shared. This is about the train's correctness, not security: the landing refuses that path anyway through `unmade_edits()`.

- NIT: plugins/factory/scripts/landing.py:3546: when `round_owners()` returns None, `_ship_args()`'s refusal could say the rounds' records wouldn't read instead of calling the files strays, so the board names the real cause {robustness S low}

**Done well:** the landing reads the rounds once and hands that reading to `_ship_args()` and `_patch_plan()`. The two rules that used to disagree case by case are gone. And R13's guard fails if another module starts working out a round's edits for itself.

**What I checked and ran:** I read `intent.md`, `spec.md`, `decisions.md`, the round-1 gate record (PASS), the whole of `round_edits.py`, and the diffs of `landing.py`, `train.py`, `patch_round.py`, `factory.py`, `.sdlc/config.toml` and `.sdlc/function-heat.py`. I also read `_patch_item()`, `patch_unreviewed()`, `land_unreviewed()`, `_review_reach()`, `_counted_dirty()` and `_unreviewed_at_test()`. On one core (`SDLC_CPUS=1`) I ran the new landing tests for R4 to R9, `test_one_module_says_which_round_made_each_edit` and `test_the_round_edits_guard_finds_a_new_reader`: 12 passed. I didn't run the gate.
