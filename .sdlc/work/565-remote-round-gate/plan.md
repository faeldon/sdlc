---
id: 565
slug: remote-round-gate
kind: plan
created: 2026-12-25
updated: 2026-12-25
---

# 565 — Run the build-round gate on GitHub Actions, off this machine · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `tests/remote_gate.py` (new): the helper. `run` (the local side) and `shard <i> <n>` (the
  runner's), standard library, `git` and `gh` only. It imports `round_gate` for `TRIGGERS` and
  `left_out()`, and reuses them rather than restating either.
- `check.sh`: the argument `case` gains `2:--round --remote`; that mode runs the helper first,
  takes its status with `|| status=$?`, and on 0 runs the two validates, on 75 falls through to the
  same lines `--round` runs, on anything else exits non-zero. The usage line names the new form.
- `.github/workflows/gate.yml` (new): dispatch-only, read-only, a four-shard matrix, actions pinned
  to `check.yml`'s commits, inputs through `env:` alone.
- `.sdlc/config.toml`: `round_check = "./check.sh --round --remote"`, its comment saying how it
  runs; `land_rest` removed (R18); and, from patch round 1 (D1), `tests/remote_gate.py` in
  `[review] sensitive`, its comment saying why, proved by the `checks.md` section *The remote
  gate's helper gets the deep review*.
- `tests/test_remote_gate.py` (new): the helper's tests, with a bare mirror reached through
  `url.<bare>.insteadOf`, a `pre-receive` hook that logs (and can refuse) each ref, and a stand-in
  `gh` answering from a plan file.
- `tests/test_round_gate.py`: `test_check_refuses_an_unknown_argument` takes the new refused forms;
  the stand-in `uv` gains `STUB_EXIT`; new `test_check_remote_*` (R2).
- `tests/test_windows.py`: `tests/remote_gate.py` in `SCRIPTS` (R17).
- `docs/CONTRIBUTING.md`: *The gate* (command block, what runs where, `gate.mirror`, the fallback,
  updating the mirror's `gate.yml`, protecting its `main`; the `land_rest` paragraph rewritten now
  the key is unset); *Design philosophy* opens on the *Principles* (R20) and its gate paragraph says
  `./check.sh` stays offline and the remote round gate falls back (R19).
- `.sdlc/SDLC.md`: *The gate and the slow gate* and *Checks only a person runs* (R19).
- `.sdlc/work/565-remote-round-gate/checks.md` (new): R18–R21's acceptance checks.

Reused, not re-derived: `round_gate.TRIGGERS` and `round_gate.left_out()` (R8, R9);
`test_round_gate._scratch_run()` and its stand-ins (R2); `test_ci.unpinned()` already scans every
workflow file (R16). `factory.py`'s `worktree_tree()` method (temp index, `git add -A`,
`write-tree`) is copied, not imported: this repo's tooling doesn't load the plugin's script.

Where the build departs from the spec's Design, each within its requirements:

- `gate.yml`'s `ruff check` and `ruff format --check` steps run on every shard, doing their work
  behind `if [ "$SHARD" = 1 ]` rather than a step `if:`. A step `if:` would leave them `skipped` on
  shards 2–4, and R11 passes a run only when every step concluded `success`.
- `verdict()` also requires each job to have run its `pytest` step, so a run that somehow skipped
  the tests falls back (75) rather than passing.
- `reduced_changed()` keeps each trigger path once: `left_out()` reads the paths as a set, and a
  16 KB `SDLC_CHANGED` could otherwise repeat a trigger thousands of times in the input.
- The redaction also covers `<name>/<name>`, the tail of the runner's checkout path
  (`.../work/<name>/<name>`), which a traceback in a red run's log prints.
- An exception the helper doesn't expect exits 75, not red: a fault in the remote attempt never
  reads as a red build, and the local round gate that runs then tests the helper itself.
- Round 1's review: once the mirror is read and before the scratch commit, `run` asks GitHub
  whether it is private (`gh api repos/<mirror> --jq .private`) and falls back unless the answer
  is `true`, since the scratch commit carries the change's uncommitted folder. Tested by
  `test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed`; *The round gate off
  this machine* says the mirror must be private.
- `tests/round_gate.py`'s docstring and `check.sh`'s comment no longer call `--rest` this repo's
  `land_rest`, since R18 unsets the key.

## Work order

1. **The pure parts, portable.** `reduced_changed()` (R8), `split()` (R9), `verdict()` (R11),
   `failure_lines()`/`summary()` (R12), `Redactor` (R13), the mirror-shape check (R3). Each with its
   test, red first.
2. **`shard`** on top of 1: sets `SDLC_CHANGED` from `CHANGED`/`CHANGED_SET`, runs pytest on its
   files. Tested by the runner-equivalence test (R8) and the split tests (R9).
3. **`run`, the fallback paths first:** no mirror (R3), then the scratch commit and the push to a
   bare mirror with the stale-workflow fallback (R4, R7), then the push and its delete and retry
   (R5, R6), then dispatch, find and poll with a stood-in clock (R10, R11, R14), the red output
   (R12, R13), the sweep (R15), signals (R15).
4. **`check.sh --round --remote`** and its stand-in tests (R1, R2).
5. **`gate.yml`** and its test (R14's `timeout-minutes`, R16).
6. **Config, docs, checks.md** (R18–R21), and R17's listing.

## Tests

- R1: `test_check_refuses_an_unknown_argument` (extended); the three existing `check.sh` step tests
  unchanged.
- R2: `test_check_remote_passes_with_the_validates_alone`, `test_check_remote_red_runs_nothing_else`,
  `test_check_remote_falls_back_to_the_round`.
- R3: `test_no_mirror_falls_back_before_anything_runs`, and a portable shape test.
- R4: `test_the_scratch_commit_is_the_worktree_and_moves_nothing`.
- R5: `test_only_a_gate_ref_is_pushed_and_it_is_removed`.
- R6: `test_a_refused_push_is_retried_once`.
- R7: `test_a_stale_mirror_workflow_falls_back`.
- R8: `test_the_runner_leaves_out_what_the_round_would`.
- R9: `test_every_test_file_is_in_exactly_one_shard`, `test_the_split_is_deterministic`.
- R10: `test_polls_are_spaced`.
- R11: `test_the_verdict_by_how_the_run_ended`.
- R12: `test_a_red_run_ends_with_its_failures`.
- R13: `test_output_never_names_the_mirror`.
- R14: `test_a_spent_budget_cancels_and_falls_back`, `test_the_budget_leaves_room_for_the_local_gate`.
- R15: `test_a_signal_cancels_and_removes_the_ref`, `test_stale_own_refs_are_swept_and_no_other`.
- R16: `test_the_gate_workflow_is_read_only_and_dispatch_only`; `test_ci.py`'s pin check.
- R17: `tests/test_windows.py`'s per-script checks, once listed.
- R18–R21: `checks.md` sections.

## Rollback

`git revert` undoes the code, the workflow, the config and the docs. It doesn't undo:

- the clone's `gate.mirror` setting: `git config --unset gate.mirror` (unset, a reverted tree has
  nothing that reads it anyway);
- the mirror's copy of `gate.yml` on its `main`, and the mirror itself, both outside this repo:
  delete them on GitHub if no longer wanted;
- any `refs/gates/<login>/*` ref an interrupted run left behind:
  `git ls-remote <mirror-url> 'refs/gates/*'`, then `git push <mirror-url> :<ref>` for each.
