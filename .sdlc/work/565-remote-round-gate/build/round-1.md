# Build report: 565 remote round gate, round 1 (evidence rerun)

The change is built and its tests are green. `./check.sh --round --remote` now runs the round's lint, format check and `pytest --round` on four GitHub Actions runners on the private mirror. It falls back to the local round gate whenever the remote can't run. Every requirement's test went red with its code broken and green again once restored. Nothing is committed.

I reran every cited command just now, each without a pipe. The full gate hasn't run unpiped; `factory.py check 565` would do it if you want a cited full run.

**Test-first wasn't followed for the helper.** For long stretches the machine's slots refused every shell command, so I wrote `tests/remote_gate.py` before its tests could run. Its tests passed on their first run, so I never saw them fail first; the broken runs below are the proof that they can. The `gate.yml` and `check.sh` slices did go red first: the workflow tests failed on the missing file, and `check.sh` refused `--round --remote`.

## Slices built
1. **`tests/remote_gate.py`** (new):
   - `run`, the local side: mirror check, login, sweep of stale refs, scratch commit through a temp index, workflow check, push with one retry, dispatch, find, poll, verdict, red output with the mirror's name removed, cleanup on exit and on signals.
   - `shard <i> <n>`, the runner side.
2. **`check.sh`** takes `--round --remote`. Helper exit 0 runs the two validates alone, 75 runs the local `--round` steps, anything else fails the gate.
3. **`.github/workflows/gate.yml`** (new): runs only on dispatch, token reads only, four shards with `fail-fast: false`, inputs reach steps only through `env:`, actions pinned to `check.yml`'s commits.
4. **Config, docs and checks:**
   - `.sdlc/config.toml`: `round_check` is the remote form and `land_rest` is removed.
   - `tests/test_windows.py` lists the helper.
   - `docs/CONTRIBUTING.md` gains a section, *The round gate off this machine*, and *Design philosophy* now opens on the *Principles*.
   - `.sdlc/SDLC.md`: both blocks updated.
   - `checks.md` holds R18–R21.

## Tests added, and each requirement's broken run
- **R1:** a `1:--remote:` case added to `check.sh` → `test_check_refuses_an_unknown_argument[--remote]` went red (exit 0, not 2).
- **R2:** the `0)` branch stopped skipping the local tests → `test_check_remote_passes_with_the_validates_alone` went red on its step list.
- **R3:** `mirror_of` accepted any value → `test_no_mirror_falls_back_before_anything_runs[bare]` went red on its one-line message.
- **R4:** the helper used the real index → `test_the_scratch_commit_is_the_worktree_and_moves_nothing[pass]` went red on `git status`.
- **R5:** the ref delete in cleanup turned off → `test_only_a_gate_ref_is_pushed_and_it_is_removed` saw one push, not two.
- **R6:** the retry removed → `test_a_refused_push_is_retried_once` got 75 where it expected 0.
- **R7:** the blob comparison turned off → `test_a_stale_mirror_workflow_falls_back[differs]` got 0 where it expected 75.
- **R8:** unset `SDLC_CHANGED` sent as `changed_set=true` → `test_the_runner_leaves_out_what_the_round_would` went red.
- **R9:** shard loads no longer counted → `test_the_split_is_deterministic` and `test_every_test_file_is_in_exactly_one_shard` both went red.
- **R10:** poll wait set to `sleep(1)` → `test_polls_are_spaced` saw views 1 s apart.
- **R11:** a red step mapped to 75 → `test_the_verdict_by_how_the_run_ended` went red on "pytest red".
- **R12:** colour codes left in → `test_a_red_run_ends_with_its_failures` found `\x1b` in the output.
- **R13:** `say()` printed without redaction → `test_output_never_names_the_mirror` found the mirror's owner in the output.
- **R14:** budget doubled → `test_a_spent_budget_cancels_and_falls_back` went red; `BUDGET` raised to 16 min → `test_the_budget_leaves_room_for_the_local_gate` went red.
- **R15:** SIGTERM not caught → `test_a_signal_cancels_and_removes_the_ref[SIGTERM]` exited −15; `stale()` always true → `test_stale_own_refs_are_swept_and_no_other` lost the fresh ref.
- **R16:** `fail-fast: true` in `gate.yml` → `test_the_gate_workflow_is_read_only_and_dispatch_only` went red.
- **R17:** `encoding=` dropped from the helper's subprocess call → `test_windows.py::test_every_text_subprocess_names_its_encoding[remote_gate.py]` went red.
- **R18–R21:** proved by `checks.md` sections, so no broken run; all four pass.

Every break was put back with Edit and its test rerun green.

**Tests run:**
- The named files (`test_remote_gate`, `test_round_gate`, `test_ci`, `test_windows`, `test_nothing_local`, `test_defaults`): 554 passed.
- The portable subset of the new tests and `test_ci`: 10 passed.
- `test_round_gate` alone: 39 passed.
- Lint, the format check and the four acceptance checks passed.

**Docs searches:**
- The search for places that restate the gate's forms finds only `docs/CONTRIBUTING.md`, `.sdlc/SDLC.md` and AGENTS.md's mention of CI's Windows job, which needs no change.
- Every place that mentions `land_rest` now says this repo no longer sets it.

## Changes to `plan.md`
`plan.md` now lists where the build departs from the spec's Design:
- **Ruff steps:** they run on every shard and do their work behind a shard-1 shell guard. A step-level `if:` would leave them `skipped`, and R11 passes a run only when every step succeeded.
- **`verdict()`:** it also requires each job to have run its `pytest` step.
- **The `changed` input:** each trigger path is kept once.
- **Redaction:** it also replaces `<name>/<name>`, the tail of the runner's checkout path. I couldn't write the full `/home/<name>/...` path, because the repo's no-local-paths scan reads it as a home directory.
- **Unexpected errors:** a helper exception it doesn't expect exits 75, not red.
- **Stale comments:** `round_gate.py`'s docstring and `check.sh`'s comments no longer call `--rest` this repo's `land_rest`.

Nothing is left in `notes.md`.

No decisions raised this round.

- PERSON: put this tree's `.github/workflows/gate.yml` on the mirror's `main` by the step in `docs/CONTRIBUTING.md`, *The round gate off this machine*. It replaces the pilot's copy. The maintainer.
- PERSON: protect the mirror's `main` (no force pushes or deletions), then run `git config gate.mirror <owner>/<name>` in the clone. The maintainer.
- PERSON: run Verification steps 2–5 against the real mirror: a passing run, a deliberately red run, the fallback with the key unset, and a factory round's record after landing. The maintainer.

## Evidence

```
$ uv run --quiet --group dev pytest -q -p no:cacheprovider -n 1 tests/test_remote_gate.py tests/test_round_gate.py tests/test_ci.py tests/test_windows.py tests/test_nothing_local.py tests/test_defaults.py
$ uv run --quiet --group dev pytest -q -p no:cacheprovider -m portable tests/test_remote_gate.py tests/test_ci.py
$ uv run --quiet --group dev pytest -q -p no:cacheprovider -n 1 tests/test_round_gate.py
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . && SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 565 >/dev/null
$ git grep -n "check.sh --round\|round_check\b.*check.sh\|workflows/check.yml\|check\.yml" -- README.md AGENTS.md docs .sdlc/SDLC.md .sdlc/REVIEW.md .sdlc/PRODUCT.md
$ git grep -n "land_rest" -- check.sh tests/round_gate.py .sdlc/config.toml docs/CONTRIBUTING.md .sdlc/SDLC.md
```
