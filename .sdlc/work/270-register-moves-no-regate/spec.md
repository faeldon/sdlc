---
id: 270
slug: register-moves-no-regate
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 270 — A landing train doesn't gate again when the base branch moved only by register commits · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

1. R1. `register_only(root, old, new, live)` in `landing.py` returns True only when all of these hold. (a) `old` is an ancestor of `new`. (b) `git diff --name-only --no-renames -z old new` names nothing, or names only `factory.INBOX`. (c) The own commits of every live change in the train (`on`..`stacked`) leave `factory.INBOX` alone. It returns False when git fails. `tests/test_train.py::test_a_register_only_move_is_told_from_any_other` covers six cases:
   - a `File` commit is True;
   - a `File` commit plus a commit touching `elsewhere.txt` is False;
   - a commit that changes no path at all is True;
   - a base that was rewritten, so `old` isn't its ancestor, is False;
   - a live change whose own commit edits the register is False;
   - a git failure is False.

   The test fails on any of the six.
2. R2. In a train, `land --close` that finds the base tip differs from `expected`, by a move `register_only()` accepts, doesn't re-stack. It doesn't clear any change's `stacked`, doesn't change `base_tip`, opens no new landing round and writes no gate record. It sets `expected` to the new tip and closes the change in the same call, through the existing rebase past (`rebase --onto <base> <on>`). `tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate` runs a train of three. It files an idea (`inbox-commit`) after `Close A` and before B's close, then drives the train to the end. It asserts:
   - the steps name `gate` once, at the tip, and `stack` for B once;
   - `review` for B appears once, and B's folder in its `Close` commit has no `reviews/land-2/`;
   - every live change's gate file holds one attempt;
   - the first-parent subjects read `Close C, C, Close B, B, File …, Close A, A`;
   - the register keeps the filed idea.
3. R3. A register-only move never adds to `moves` and never stops a train under `[land] moves`. It is counted in the train state's own `register_moves`, which the plain train reading and the loop's exit JSON both print. The same test sets `[land] moves = 1`, files two ideas at two closes, and asserts three things: the train lands all three changes, `moves == 0`, and `register_moves == 2`.
4. R4. A move whose diff names the register and any other path is followed exactly as today. Every live change re-stacks, the tip is gated again, the moved change is reviewed again, and the move counts toward `[land] moves`. `test_a_move_mid_train_re_stacks_the_rest_and_counts_once` is rewritten to move the base with a commit touching a code path alongside a `File` commit, and keeps all its current asserts: one more gate, B re-stacked and reviewed twice, and the stop past `moves = 1`. It fails if the code path is treated as register-only.
5. R5. When `sdlc.py close` is refused and the base has moved by a register-only move since the train's check (the race), `land --close` does three things. It sets `expected` to the new tip and adds one to `register_moves`. It leaves every `stacked` and `moves` as they were. It prints `{"state": "moved", "register_only": true, "moves": <unchanged>}` with exit 0. The next train reading names `close` for the same change, not `stack`. `tests/test_land.py::test_a_register_only_move_racing_close_closes_next` works like `test_a_move_racing_close_reads_as_moved`, but its race is an `inbox-commit`. It asserts the output above, that the next reading is `close`, and that the next `land --close` merges.
6. R6. When a live change's own commits touch the register, any move is followed as today, even if the move itself is register-only, because only `resolve --onto`'s conflict path handles a register conflict (`drop_entries()`). The R1 case covers it, and so does `tests/test_train.py::test_a_change_carrying_the_register_re_stacks_on_a_register_move`, which asserts `stack` is named again for that change.
7. R7. `land_question()` says what a register-only move does. Right after the clause "brought up to date as often as `<base>` moves while landing, up to `<moves>` times", it adds "(a move that touches only the register rebased as each change closes, never gated or reviewed again)", in both the gated and the ungated wording. Two things check it:
   - the question pins in `tests/test_land.py` (lines 693, 720, 752) and `tests/test_train.py` (line 422) are updated to the new text;
   - the new test `test_the_land_question_names_register_moves` asserts the clause in both wordings.

   The land skill's quoted "fullest form" (`plugins/factory/skills/land/SKILL.md`, Step 2) carries the same clause, checked by `rg -F "never gated or reviewed again" plugins/factory/skills/land/SKILL.md` exiting 0.
8. R8. `land --close` outside a train is unchanged: a base that moved, register-only or not, still stops with "moved since … was gated". The existing test of that stop keeps passing, and `test_a_register_only_move_outside_a_train_still_stops` adds an `inbox-commit` case.

## Design

**Where a move is found.** Only `cmd_land_close()` sees a move, in two places: before the close (`tip != state["expected"] and not merged`) and in the race after a refused close. Both call `_train_moved()` today. The new step comes first in both: `register_only(root, state["expected"], tip, live)`.

**`register_only()`** is a function of about 15 lines in `landing.py` (in `[review] sensitive`, so it gets the deep review):
- `_is_ancestor(root, old, new)`;
- one `_z_listing(root, "diff", "--name-only", "--no-renames", "-z", old, new)`, every path equal to `factory.INBOX.as_posix()`;
- for each live change with `on` and `stacked`, one `_z_listing(tree, "diff", "--name-only", "-z", on, stacked, "--", INBOX)`, which must be empty.

It reads only git, never the register's text. The criterion is the tree diff between the tip the train expected and the new tip, not the paths each commit touched. The gate tests a tree, so a commit and its revert, or a `Drop NNN-slug` record (a merge that keeps `main`'s tree), changes nothing the gate could see.

**Following a register-only move.** Before the close: set `state["expected"] = tip`, add one to `state["register_moves"]` (`.get(..., 0)` for a train begun before this change), `write_train()`, and fall through into the existing close path. `_amend_record()` runs, then `mine["on"] != tip` takes the existing `rebase -q --onto refs/heads/<base> <on>`, then `sdlc.py close`.

This is the mechanism the train already relies on for its own `Close` commits. Its comment says it replays a change onto a base "whose tree differs from what it sat on only under the change folders". A register commit widens "change folders" to "change folders and the register", and the register is under `.sdlc/work/` too. `_tree_changed()` already treats everything under `.sdlc/work/` as not code for the same reason. The changes after the closed one keep their `stacked` and `on`, so `_stacked()` stays true, `_train_gate()` finds their PASS on the same commits, `_train_build()` finds its PASS, and `land_verdict()` reads the same landing round. No step names `stack`, `gate` or `review` again. Each later change gets onto the new tip through its own close's rebase past.

In the race: the same state update, then `factory.emit({"change", "state": "moved", "register_only": True, "moves": state["moves"]})` with exit 0. The state file's bytes changed, so the loop's "same step twice" guard doesn't fire. Its next reading names `close`.

**The full move.** Any other move goes to `_train_moved()` as it is today. Its docstring and `cmd_land_close()`'s are updated to name the exception.

**Reading and records.** `_train_reading()` prints `register_moves` beside `moves`, and so does the `_run_end()` exit JSON (`keys` at line 2979). The `[land] moves` stop still compares `state["moves"]` alone. No new record file is written, no gate record is copied or carried onto a new commit, and the records ledger is untouched.

**Docs.**
- `plugins/factory/README.md` (line 108–109): the train re-stacks and re-gates when the base moves, "but past a move that touches only the register it rebases each change as it closes".
- `plugins/factory/skills/land/SKILL.md`: the `close` bullet (line 271–272) gets the same words, and the Step 2 quoted question gets R7's clause.
- AGENTS.md's factory paragraph ("each closed in order by `land --close`, which rebases it onto the base past the `Close` commits before it") gets "and past a move of the register alone".
- REFERENCE.md line 810 lists how often the base moved out of `[land] moves`; it gets "register-only moves aside".

**Boundaries.**
- Always: a move with any path but the register, a rewritten base, or a live change that carries the register is followed and gated as today.
- Ask first: widening the criterion beyond `INBOX` (other change folders, `.sdlc/retros/`, the direction doc). Each of those needs its own case that the gate can't read it.
- Never: the train edits, stages or commits the register; a gate record is written for a commit that wasn't gated; the hand path outside a train (R8) changes; `[land] moves` changes meaning for code moves.

## Contracts touched

- **The register is committed only by `inbox-commit` and close; a change's branch never edits it** (AGENTS.md, *The register*; intent Constraints). The design only reads diffs that name the register. The rebase past replays the change's own commits, which R1(c) requires to leave the register alone, onto a base that already holds the register commit, so nothing writes the register on the branch. R6 keeps a branch that does carry it on the old path, where `drop_entries()` governs a conflict.
- **A gate or build record is a verdict only on the commit it gated, vouched by the ledger** (AGENTS.md, *The factory*). No record is copied, rewritten or moved. The train reads the same PASS on the same `stacked` commit it read before the move. What lands differs from what was gated only under `.sdlc/work/`, the same guarantee every change after a train's first already lands on.

  A host whose `[commands] check` reads the register is the one place the gate could see it. This repo's `tests/test_nothing_local.py` scans every tracked file, the register included. Two points cover that host. The register commit was already on the base unchecked, since `inbox-commit` runs no gate. And the next gate anywhere still sees it. The train adds no unchecked surface the base doesn't already hold.
- **What a WAIT approves is the script's text** (`land_question()`, `test_every_wait_names_its_preview`). The yes now covers register-only moves landing without a new gate. R7 puts that in the question itself, and the skill quotes it, never words it.
- **The base branch is `git.base`, never `main` in a git call** (`test_no_git_call_names_main_itself`). Every new call uses `state["base"]` through `refs/heads/<base>` or commits in the train state.
- **Windows** (`tests/test_windows.py`). The new git reads go through `_z_listing()`, which already passes `encoding="utf-8"`. The register path is compared as `INBOX.as_posix()`.
- **`factory.py` never imports `sdlc.py`.** `register_only()` uses the factory's own `INBOX`, not `sdlc.py`'s `work.register`. In both, the register is `.sdlc/work/inbox.md`, a fixed path rather than a host setting.
- **Only `train --run`'s `RUN_STEPS` run in the loop; never a merge of `main` into a branch, a stash or a force.** No new step or command is added, and the only git write is the existing `rebase --onto` in `cmd_land_close()`.

No policy invariant needs to change.

## Alternatives rejected

- **Re-stack as today, then carry the old gate's PASS onto the new `stacked` commit.** That writes a gate verdict for a commit no gate ran on, against the ledger's rule that a record is a verdict only where its writer vouched for it. It also still opens a landing round (`resolve --onto` makes `land-<n+1>`), which is half the cost the intent removes.
- **Decide by each new commit's own paths (`git log --name-only old..new`) instead of the tree diff.** It agrees on `File`/`Update`/`Retire` commits, but calls a `Drop` record or a commit-and-revert a code move. The gate tests a tree, so the tree diff is the honest test.
- **Widen to all of `.sdlc/work/` (reuse `_tree_changed()`).** Another change's `Close` commit touches only its folder and the register, but close merges that change's code first, so the diff names code anyway. The wider rule would buy nothing for closes, and it would let a hand edit of another open change's folder on the base pass unexamined. The intent names the register alone.
- **Count a register-only move toward `[land] moves`.** Then filing three ideas during a landing would stop it, which is the friction the intent removes. `moves` bounds how often the train pays for gates and reviews, and a register move costs one rebase.
- **Follow a register-only move with an immediate re-stack of every live change (no gate).** That's extra rebases and records for nothing: the close-time rebase past already brings each change to the tip at the one moment it must be there.
- **Change `land --close` outside a train too.** Out of the intent's scope ("a landing train"). The hand path's stop sends the person to `/sdlc-factory:land`, which starts a train that then follows the move.

## Verification

```bash
uv run --group dev pytest tests/test_train.py tests/test_land.py -q -n auto
# healthy: all pass, including test_a_register_only_move_is_told_from_any_other,
# test_a_register_only_move_lands_with_no_new_gate, test_a_register_only_move_racing_close_closes_next,
# test_a_change_carrying_the_register_re_stacks_on_a_register_move,
# test_the_land_question_names_register_moves, test_a_register_only_move_outside_a_train_still_stops,
# and the rewritten test_a_move_mid_train_re_stacks_the_rest_and_counts_once.

rg -F "never gated or reviewed again" plugins/factory/skills/land/SKILL.md plugins/factory/scripts/landing.py
# healthy: one hit in each.

./check.sh
# healthy: ruff, format, the full suite and `claude plugin validate --strict` all green.
```

The person's check: on this repo's next real train of two or more, file an idea with `/sdlc:idea` from another session while the train is between its first and second close. Healthy output: `train --run`'s steps print no second `gate` or `stack` for the later changes, the exit JSON shows `"register_moves": 1` and `"moves": 0`, and the later change's `Close` commit holds a single `reviews/land-1/`.

