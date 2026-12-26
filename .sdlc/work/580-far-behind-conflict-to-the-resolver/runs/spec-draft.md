---
id: 580
slug: far-behind-conflict-to-the-resolver
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 580 — A far-behind change's conflict at train --begin goes to the resolver · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. Sometimes `train --begin`'s move meets a conflict on a far-behind change that git can't settle. When `resolve --abort` then succeeds, the change stays in the train. It begins `live`, with no `ejected` entry and no `ejections` row. Its branch, HEAD and worktree stay as they were before begin. Begin's output lists it under a new `to_resolve` key, as `{change, reason}`, never under `left_out`. The reason names the conflicted files and says the change's first stack hands the conflict to the landing agent and is reviewed again. A batch made only of such changes begins a train; it is not refused. Check: `test_a_far_behind_change_git_cant_bring_up_stays_in_the_train` in `tests/test_land.py`, which replaces `test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was`. It fails if the change is ejected, if begin refuses, or if HEAD moved.

R2. The train meets that change's conflict at its first stack, where the resolver already runs. The reading names `commit` for it first, so its landing commit is made on the base it had. Then it names `stack` onto the base's tip, and after `resolve <NNN> --onto` the reading names `resolve` with `files` holding the conflicted path. No agent runs at begin. Check: the same test drives it through `land` and `resolve --onto` to the `resolve` step. It also fails if `factory.agent` or any `agent --task` is called during `--begin` (a stand-in that raises).

R3. The resolution goes through the stack's own path, unchanged. `resolve <NNN> --continue` writes `runs/land-resolved` naming the round the stack opened (`land-<n>`). The reading then names that round's `review` and never `close` until the round's review passes. Check: `test_a_far_behind_conflict_is_reviewed_again_before_it_closes` in `tests/test_land.py`. It writes the resolved file as an agent would, runs `--continue`, and fails if the marker is missing or if `close` is named before the round passes.

R4. Every other refusal of the begin move still leaves the change out from the start, ejected with cause `refusal` and its reason, as today. That covers `sdlc.py base` not running, `base` refusing as not resolvable, `resolve` refusing, and `resolve --abort` refusing (which leaves the worktree mid-rebase). `MEMBER_LIFECYCLE`'s `(None, "ejected", "train --begin")` stays reachable. Check: `test_a_begin_move_refused_otherwise_is_left_out` in `tests/test_land.py`, with `fresh_branch` stood in to return `("refused", None, why)`. Also `test_each_command_makes_a_changes_declared_moves_and_no_other` in `tests/test_train_lifecycle.py`, its `conflicts` stand-in renamed `refused`, still taking `None → ejected`.

R5. `factory.fresh_branch()` separates a real conflict it aborted cleanly from every other refusal. It returns `("conflict", None, "<name> conflicts with <base> in <files>")` for the first and keeps `"refused"` for the rest. `cmd_fresh`'s output is byte for byte what it is today: `state: refused`, and a refusal that names the files and ends `: left as it was, for the person to resolve with /sdlc:ship from its worktree, or sdlc.py resolve`. No agent runs before a build's yes. Check: `test_fresh_refuses_a_real_conflict_for_the_person` in `tests/test_land.py` (or beside the existing `fresh` tests). It fails if the state or that wording changes.

R6. A kept change's `moved` record says its branch never moved: `state: "refused"`, `undo: None`, as today. `train --stop` and an ejection both put it back at `pre`, its landing commit, once it has one, and otherwise leave it as it was. Neither ever offers a `moved_undo`. Check: `test_a_kept_far_behind_change_stops_where_it_was` in `tests/test_land.py`. It fails if `--stop` offers `moved_undo` or if HEAD differs from where begin found it.

R7. Each far-behind change git can bring up to date is still brought up at begin by `fresh`'s move, with no agent, and is listed under `brought_up` as today. Check: the existing `test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack`, `test_a_put_back_returns_a_moved_change_to_before_its_move`, `test_a_stop_offers_no_undo_that_would_drop_a_landed_commit` and `test_a_begin_killed_after_a_move_leaves_its_undo` pass unchanged.

R8. The landing's `behind` signal and its question's details say that a conflict git can't settle on a far-behind change is resolved at its first stack by the landing agent and reviewed again. Neither says it is left out for the person to resolve by hand. The signal still names the commit count and the paths both sides changed. Check: `test_a_far_behind_change_signals_behind` additionally asserts that `BEHIND_SAID` holds `landing agent` and `reviewed again` and not `by hand`. `test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack` still finds `its far-behind changes brought up to date on main before its first stack` in `details`.

R9. No doc still says begin leaves a far-behind conflict to the person. That covers the land skill's Step 1 signal list and Step 3 paragraph on `--begin` (which names `to_resolve`), the factory README's far-behind sentence, and the docstrings of `_bring_up_behind()`, `fresh_branch()` and `cmd_fresh()` with the comment above `BEHIND_SAID`. Check: `checks.md`'s `## No doc leaves a far-behind conflict to the person`. It exits non-zero when `grep -rnE "can't settle left out|left out of the train, as it was|leaves out one whose conflict git can't settle|never resolved by an agent" plugins/factory scripts docs README.md AGENTS.md` matches, or when `grep -n 'to_resolve' plugins/factory/skills/land/SKILL.md` finds nothing.

R10. `closed_on_base()` takes a `Close <name>` commit on the base's first-parent line as the change's own only when that commit has one parent and carries `Sdlc-LandedVia: way=pr commits=<n>`, where `n` equals the train's `proposed.commits` wherever that is recorded and non-zero. A commit whose subject alone matches is passed over. The reading then stops for `/sdlc:close` by hand, and the stop's reason says no `Close <name>` that close proposed is on the base. It never records the change `landed`. The tests' stand-ins for close's merged `Close` commit carry the trailer as close writes it. Check: `test_a_close_subject_alone_never_finishes_a_proposed_change` in `tests/test_land_pr.py`. It fails if a trailerless or miscounted `Close` subject is returned, or if a correct one is refused.

Nits taken in: 2026-12-25-25

## Design

**The one change of behaviour is in `_bring_up_behind()`** (`plugins/factory/scripts/train.py`). Today a far-behind change whose `fresh` move refuses goes into `left`, and `_train_begin()` ejects it on a refusal. Now the refusal comes in two kinds, which `fresh_branch()` tells apart:

- **`conflict`**: `sdlc.py resolve` stopped on a real conflict, and `resolve --abort` put the worktree back. The branch never moved. `_bring_up_behind()` returns these in a third dict, `kept` (name → reason), with `moved.update(state="refused", undo=None)` as today, so `_back_to()` and `_train_stop()` read the change as unmoved with no reader changed (R6). `_train_begin()` neither ejects these nor counts them towards "nothing moved", and reports them as `to_resolve` (R1).
- **`refused`**: everything else, the abort that failed included. That case leaves the worktree mid-rebase, where the train's own `resolve` step would read a rebase that isn't the train's. These are left out, ejected with cause `refusal`, as today (R4).

**Nothing new handles the conflict.** A kept change is a normal live member whose `on` is its old merge base. Step 1 of `_train_reading()` names `commit`, and `land` makes its landing commit in the worktree as it stands. Step 2 finds `on != train_onto()` and names `stack`. `resolve --onto` rebases its commits onto the base tip (the first change) or the previous change's stacked commit. A conflict there takes the path every stack conflict takes: `_conflict_stages()` keeps the sides, `_replay()` replays a kept resolution where it can, the reading names `resolve`, and the loop runs `agent --task train-resolve`, then `resolve --continue`. The landing round the stack opened then reviews the resolution at the run's depth (`land_verdict()`) before `close` is named (R2, R3). A resolver that can't settle it, a `--continue` the script refuses, or a round whose review doesn't pass all end as a stack conflict's do today. `_land_refused()` records a landing stop, which `needs_of()` already shows under Needs you, and the person's rerun leaves the change out with `train --eject` (`resume.md`).

**`fresh_branch()`** (`factory.py`) returns `("conflict", None, "<name> conflicts with <base> in <files>")` when `resolve --abort` reports `aborted`. When the abort fails it returns today's `"refused"` with the undo in its words. `cmd_fresh()` already refuses on any `why`. It appends `: left as it was, for the person to resolve with /sdlc:ship from its worktree, or sdlc.py resolve` for a `conflict`, so its output keeps today's exact text (R5). Begin builds its own reason from the same words plus `: left as it was for its first stack, where the landing agent resolves it and every reviewer at the run's depth reviews it again`. The arity stays three, so the stand-ins in `test_train_lifecycle.py` and the 422 test keep working.

**The question** (`landing.py`). `BEHIND_SAID` becomes `brought up to date on the base before its first stack, a conflict git can't settle resolved at that stack by the landing agent and reviewed again`. The `behind` signal and `land_question()`'s far-behind clause both take it as they do now, so the signal still shows with its count and shared paths (R8). The gate clause's `a conflict resolved by one landing agent and reviewed again` stays as it is. A `land-check --asking` run will show the reworded clause under `changed` for a batch shown before. That is the yes's terms changing, which is what `changed` is for.

**Nit 2026-12-25-25** (`landing.py`, `closed_on_base()`). One `git show -s --format=%P%x00%B <sha>` is read for each candidate whose subject matches. The candidate is kept only with one parent and an `Sdlc-LandedVia` line whose words, read by `factory._words()` (the existing copy of `metrics.parse_trailers`), give `way=pr`, plus `commits=` equal to `int(mine["proposed"]["commits"])` when that is non-zero. That is the shape `closing.proposed_entry()` already checks on a remote `Close` commit. Both callers handle `None` already: the step-0 reading stops for `/sdlc:close`, with its message reworded to "no Close <name> that close proposed", and `_pr_waiting()` emits close's own output without recording `landed`. `_through_pr()` in `tests/test_train_lifecycle.py` and the `test_land_pr.py` fixtures write the trailer (R10).

**Unchanged**: `run_records.py`'s `TRAIN_LIFECYCLE` and `MEMBER_LIFECYCLE` (a kept change takes `(None, "live", "train --begin")`, and the other refusals still take `(None, "ejected", ...)`), `TRAIN_STEPS`, `RUN_STEPS`, `RUN_STOPS`, the resolver's prompt and agent, `resume.md` (which says nothing of begin's left-out case), `docs/REFERENCE.md` (its `[land] behind` sentence stays true) and autopilot. Begin's code doesn't branch on `--by`, so an autopilot landing keeps a far-behind conflict for the resolver as a person's landing does, and the resolver already runs under autopilot's loop.

### Boundaries

- **Always**: the resolver edits only the files the stack's conflict names. The script stages them and continues the rebase. The resolution is reviewed at the run's depth before the change closes. Each far-behind change's undo is written before its branch moves (422).
- **Asks first**: nothing new. The landing's one question already covers a stack conflict's resolution, and now says so of a far-behind one too.
- **Never**: no agent runs at begin or before a build's yes (`fresh`). No resolver runs on `fresh`'s own rebase. A worktree left mid-rebase by a failed abort is never kept in the train. No new lifecycle state or train step. The register is not touched.

## Contracts touched

- **A skill's WAIT, what it approves** (`.sdlc/SDLC.md`, always Tier 2). The landing's yes now also covers the resolver on a far-behind change's conflict. The question already approves "a conflict resolved by one landing agent and reviewed again" for every stack, and `BEHIND_SAID` now says the same of a far-behind change, so the yes names what runs. No write before the WAIT is added: begin runs after the yes.
- **No agent commits; only the builder and the resolver edit, the resolver only the files a train conflict names.** These are kept by reusing `cmd_resolve()`'s fence (`_stray()`, `_staged()`, `_replayed()`) unchanged, so this change adds no second resolver path.
- **`fresh` is a write before a WAIT that leaves the worktree as it found it on a conflict, and runs no agent before the run's yes.** This is kept: `fresh_branch()` still aborts, and `cmd_fresh()`'s output is unchanged (R5).
- **The lifecycle tables are where states and moves are declared.** No state, move or guard is added. A kept change takes a declared move.
- **A begin killed part way leaves the record `--stop` and the person can use (422).** The `moved` record is written before any move as today, and a kept change's record reads exactly as a refused one does today (R6).
- **Modules** (`tests/test_modules.py`): `fresh_branch()` stays in `factory.py`, which both `cmd_fresh()` and the train call. `closed_on_base()` stays in `landing.py`. Both `train.py` and `landing.py` are `[review] sensitive`, so the change is reviewed at full depth.
- **The factory never imports `sdlc.py`.** The trailer is read with the factory's own copy of the parser (`_words()`), as `CLOSE_PREFIX` and `TRAILER_RE` already are. Nothing is imported.
- **The review doc's classes.** Two apply here. *A state an off-path end leaves that no step clears*: a kept change that the resolver can't settle ends at a landing stop, which `needs_of()` shows and the rerun's `--eject` clears. *A new rule blind to a kind already there*: every kind `fresh_branch()` can refuse with is named, and R4 tests the non-conflict kinds. A relanded change, put back at its landing commit by an earlier train, is kept the same way, and `_back_to()` returns it to `pre`.
- **A doc's claim the change made false**: R9's `checks.md` section.

## Alternatives rejected

- **Run the resolver at begin, on `fresh`'s rebase.** At begin the change has no landing commit (`land` makes it at `commit`), so there is no `on` and no landing round to review a resolution. `resolve --onto` has kept no conflict stages, and the rebase under way is `sdlc.py resolve`'s, over a temporary commit of set-aside work, not the train's. Making `resolve --continue`, `_write_resolution()` and the landing round work there would mean a second resolver path, with its own fence and review, for the same agent the first stack already runs. It would also run an agent on work no landing commit holds yet.
- **Remove the begin move altogether**, so every far-behind change meets the base only at its first stack. This is the larger subtraction: it would delete `_bring_up_behind()`, the `moved` records and `_back_to()`'s pre-move case. But the intent's Outcome keeps the move for every change git can bring up ("brought up as today, with no agent"), and 415 and 422 pin its records and undo. It could be weighed in a change of its own. Deferring only the conflict case gets the outcome without reopening those.
- **Let the loop eject on its own when the resolver fails** (adding it to `RUN_EJECTS`), so the change is "put back" with no rerun. A stack conflict that can't be settled stops for the person today, by design (`RUN_STOPS`). Treating a far-behind one differently would make the two cases differ again, which this intent exists to end.
- **Report a kept change under `brought_up` with state `conflict`.** `brought_up` means the branch moved onto today's base, and readers take it so. A separate `to_resolve` key says what will happen without changing what `brought_up` means.
- **Record a kept change's move as `state: "conflict"`.** `_back_to()` and `_train_stop()` both read `"refused"` as "never moved". A new value would make both readers change for no difference in behaviour.

## Verification

- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_land.py -k "behind or fresh or kept"`: all pass, among them R1–R8's tests, the four unchanged 415/422 tests and the existing `test_a_far_behind_change_signals_behind`.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_train.py tests/test_train_lifecycle.py tests/test_land_pr.py tests/test_resolve.py`: all pass. `wrong_moves` reports nothing, and R10's test passes.
- `checks.md`'s `## No doc leaves a far-behind conflict to the person`, through `factory.py accept <NNN>`: exit 0.
- `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict`, all green.
- **The person's**: at the first real landing with a far-behind change whose conflict git can't settle, check that begin's output lists it under `to_resolve`. Then check that the loop runs `agent --task train-resolve` at its first stack (a paid agent run), and that its landing round's reviewers pass before `close`. If a remote gate runs at the tip, it runs against the real mirror, which is also the person's to watch.

