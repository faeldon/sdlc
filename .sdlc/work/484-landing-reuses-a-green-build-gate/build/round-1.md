The reuse is built and the full suite passes: 7360 passed, 69 skipped, with lint, format and both plugin validates green. There is one decision for you. The spec missed a hazard: a round gate can pass on a tree whose committed form fails the same check. I took the safe default and raised it below.

**What it does now.** The landing doesn't run `check` again for a change alone on the base whose round gate passed on the tree that lands, but for the register and the change's own folder. It writes a reused PASS instead and runs nothing. If that round ran `round_check`, the landing runs the new `[commands] land_rest` in `check`'s place, told the same changed paths (checked by digest). Each landed commit's `Sdlc-Landed:` line now ends with `gate=full|reused|rest|train|none`, and the retrospective counts those under `landing.gated`. All 13 requirements are built.

**The hazard (D below).** The full suite failed one existing test from change 217. Its check reads `git ls-files`. The round gate passed while the change's new file was untracked, and the same check fails once `land` commits it, though the tree is identical. Reusing that gate would have landed a change that fails `check`. So a round attempt now records how many paths outside the change folders were untracked as it ran (`Untracked: <n>`), and any count above zero blocks the reuse. `.sdlc/last-id` is exempt, since `new` leaves it untracked until ship. The cost: a change that adds a new file is always gated in full.

**Where the build departs from the plan and spec.** Each is in `plan.md`:
- **`gate=` shares an amend.** It is written in the same amend that already adds the landing records to the commit, not in a separate message-only amend. A separate amend pushed the git-call budget test for a train of three to 174 calls against its 156 limit. The base commit already sits at exactly 156, so this change adds none.
- **`.sdlc/setup.json` is recorded again.** A new `[commands]` key needs a fresh `sdlc.py record`, which the spec said it wouldn't. That also bumps the recorded plugin version from 1.15.0 to 2.0.0.
- **Question wording.** The new clause says "round gate", not "build gate": an existing test reserves "build" for the slow gate's clause. The land skill's quoted question is updated to match.
- **Where the R11 tests live.** The five `gate=` kinds are checked end to end in `test_train.py`, where real trains run. `test_land.py` has the unit tests, including the rerun, the `by=person` rewrite keeping the field, and the kinds matching the metrics list.
- **Small shape choices.** `Tree: unchanged` isn't parsed, because a PASS is only ever written with the tree unchanged. The retrospective's existing landing-gate total is unchanged; only the new `gated.seconds` counts just the gates that ran.
- **Other tests touched.** `test_hand_gate.py`, `test_modules.py`, `test_patch_round.py` and `test_land.py` needed small updates for the new record lines, the two new public functions, and the question text.

**Tests added, by requirement:**
- **R1:** a round, patch and landing attempt each record (or don't) the tree, the changed-paths digest and the untracked count; and the verdict stands when git can't write the tree.
- **R2:** nine refusal cases (base moved by code, build due, unvouched record, newest attempt failed, other command, tree pruned, no `Worktree:` line, untracked path, resolved conflict) and the positive case of a move by the register alone.
- **R3, R6:** a train of one past a filed idea runs no `gate` step, writes a vouched reused PASS, says `gate_reused` once, adds the `REUSED GATE:` line and closes. The loop prints the reuse and lists it in its exit JSON.
- **R4:** `land_rest` runs with the matching digest; `check` runs when it's unset or the digest differs; a red `land_rest` ejects the change.
- **R5:** a train of two never reuses the tip's round gate.
- **R7–R10, R12:** the config key, `--rest` splitting the suite with `--round` (and exiting 0 with nothing left out), the question's clause, the scope readers, and the retrospective's counts, medians, estimate and report line.

The new and changed tests were seen to fail before the code went in, or with it switched off, which caught three that had been written after the code.

**`notes.md`:**
- The git-call budget test sits exactly at its limit on the base commit, so the next change that adds a call will fail it.
- Two helpers list untracked paths with slightly different exemptions and could be folded into one.

- DECISION: [default: spec] Never reuse a round gate that ran with a path outside the change folders untracked (`.sdlc/last-id` aside)? Going ahead with never, unless told otherwise.
  - OPTION: never reuse it — keeps 217's guarantee that a check reading `git ls-files` judges the committed change; a change that adds a new file gets no reuse, so the reuse fires less often than the intent's figures assume
  - OPTION: reuse it anyway — the reuse fires for more changes; a check that reads git's index can pass on the round and fail on the landed commit, landing it untested, and 217's test `test_a_train_of_one_whose_commit_fails_the_check_is_ejected` would have to change
  - WHY: R5 requires the existing train-of-one tests to pass unchanged, and the constraint "nothing lands less checked than `check` on its final tree" holds only with this rule
- FINDING: The spec assumes the gate tests a tree. A check that reads git's index (`git ls-files`, `git grep`) sees an untracked new file only once `land` commits it, so a matching tree alone doesn't prove the landing would pass `check`. This repo's own suite has such a check (217 R2's test), and `tests/test_nothing_local.py` is described as scanning the repo.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "reusable_gate or round_gate or round_scope or land_rest or gate_was_reused or commit_fails_the_check or green_train_of_three or no_check_says"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "records_its_own_gate or records_none or covered_it or reused_gate_when_gated or kinds_are_the_trailers or question or accepts_verdict"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py tests/test_patch_round.py tests/test_config_resolution.py tests/test_round_gate.py tests/test_metrics.py tests/test_modules.py tests/test_hand_gate.py
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py -k "how_landings_were_gated or gated_is_null or null_with_no_factory or round_check_misses"
$ SDLC_CHANGED=$'tests/test_train.py\ntests/test_land.py\ntests/test_retro.py' ./check.sh --rest
$ ! ./check.sh --bogus
$ uv run --quiet --script scripts/sdlc.py accept 484
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 484
```
