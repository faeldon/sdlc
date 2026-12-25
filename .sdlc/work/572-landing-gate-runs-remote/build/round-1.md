I've built all of change 572 (R1–R15) in its worktree and left it uncommitted. The full gate (`factory.py check 572`) passed when rerun without a pipe. The suite ran on the gate mirror and both validates passed here. The other cited commands were rerun the same way.

Its first full run was red on one test, `test_every_key_has_a_reader`. Trimming the land skill to its 33,000-byte budget had dropped the `commands.` prefix from the new key names, and that test finds a key's reader by that exact form. I put the prefixes back by shortening other wording in the same bullet. The skill is now exactly at its ceiling, so the next change to it will need room found or the budget raised.

## Slices built
1. **The keys:** `land_remote` and `bisect_remote` added to the config keys; `sdlc.py record` rewrote `.sdlc/setup.json`.
2. **The record's reader:** `run_records.py` now reads a gate attempt's `Remote: <key>` line and passes it on with each gate.
3. **The landing's remote:** `_gate_step()` now chooses among three remotes. `land_remote` runs only where a landing would run `check` in full, holding one agent slot. If it exits 75, `check` runs here in the same attempt. A remote that decided an attempt writes `Remote: <key>` just before `Build:`; this applies to `round_remote` as well.
4. **The bisect's remote:** a bisected prefix runs `bisect_remote` first, falling back to `bisect_check` on 75. `train.py` is unchanged, and its readers handle the new records correctly.
5. **The retrospective:** `land_remote` attempts get a seconds figure of their own and are kept out of the local `check` median.
6. **The helper and the runner:** `remote_gate.py` gains `run --full` and `run --failed`. A failed run carries the test ids as `Failed:` lines in the scratch commit. The runner reads them from `HEAD` into `SDLC_FAILED_IDS`, which `conftest.py` reads in place of the red record.
7. **`check.sh`:** accepts `--remote` alone and `--failed --remote`; the usage line and header comment are updated.
8. **Config, docs and checks:**
   - `.sdlc/config.toml` sets both keys.
   - The docs R15 names are updated: REFERENCE.md, the factory README, the land skill, CONTRIBUTING.md, SDLC.md, `check.sh`, and the two helpers' docstrings.
   - `checks.md` has three sections, for R13, R14 and R15.

## Each requirement's broken run
For each, I broke the code with an Edit, saw the named test fail on its assertion, restored it with an Edit and reran it green.
- **R1:** reading the remote from the checkout's `config.toml` instead of the base branch's failed `test_land_remote_is_read_from_the_base_branch_alone` and `test_bisect_remote_is_read_from_the_base_branch_alone`. The two config-key tests went red before any code existed.
- **R2, R4, R5 (landing):**
  - Choosing the remote by scope alone failed every landing remote test.
  - Disabling the 75 fallback (`and False`) failed `test_a_remote_landing_fallback_is_one_attempt_of_check` and `test_a_remote_landing_75_never_parks`.
  - Dropping the tree-unchanged condition failed `test_a_remote_landing_gate_that_edits_the_tree_fails`.
- **R3, R4, R5 (bisect):** removing the `bisect` remote failed 5 tests, including the agent-slot, own-exit and `bisect_check` fallback tests.
- **R6:**
  - Running the remote at every landing gate failed the land-build, bisect and `land_rest` cases of `test_land_remote_runs_only_where_a_landing_runs_check`.
  - Running it at every gate also failed the round, full-round and patch cases.
  - Always choosing `bisect_remote` failed 6 of 7 cases of `test_bisect_remote_runs_only_where_bisect_check_would`.
  - The leak, `factory.py check` and hand-gate cases never reach the choice, so these breaks can't make them fail.
- **R7:** suppressing the `Remote:` line failed the round and landing "decides on its own exit" tests (6 failed).
- **R8:**
  - Breaking the reader failed `test_a_remote_line_reads_as_the_attempts_remote`.
  - Breaking the bisect filter failed `test_a_remote_bisect_red_ejects_as_a_local_one`.
  - Removing the landing remote failed both end-to-end train tests.
  - Misreading `Remote:` as `land_rest` failed test_land's `land_remote` case.
  - Having `bisect_for()` read `bisect_remote` failed `test_bisect_remote_alone_bisects_nothing`.
- **R9:** counting remote attempts in the local median failed the retro's landings-gated test.
- **R10:** removing both new `check.sh` forms failed all 10 `check.sh` remote tests.
- **R11:** each of these failed its own `test_remote_gate.py` test:
  - always sending the round's changed paths;
  - leaving the ids out of the scratch commit;
  - removing the no-ids guard;
  - a single fallback name for every mode;
  - `--failed` mapped to the full run.
- **R12:**
  - Always running pytest with `--round` failed `test_a_failed_run_s_shards_run_the_named_ids_alone`.
  - Disabling conftest's `SDLC_FAILED_IDS` branch failed `test_failed_ids_come_from_sdlc_failed_ids_when_set`.
  - Leaving tests out on a full run failed `test_a_full_run_s_shards_hold_the_whole_suite`.
- **R13–R15:** proved by `checks.md`, not suite tests. All three pass. Against the base branch's files, the R14 config grep and the SDLC.md macOS sentence fail, and CONTRIBUTING.md still holds the old "every landing's `./check.sh`" text, so they can fail.

## Tests run
- Skills, surface, factory docs, config, remote gate and round gate: 885 passed.
- Gate, patch round, landing, retro and modules, selected by name: 147 passed.
- Train, remote and bisect tests: 15 passed.
- Ruff and the format check are clean, `sdlc.py drift` reports nothing, and `sdlc.py accept 572` passes all three checks.

## plan.md
The bisect gate tests for R3, R5 and R6 are in `test_factory_gate.py`, not `test_train.py`, because `test_train.py` loads its own copy of the factory and the gate step is `factory.py`'s. plan.md now says so, and names two tests not in the first draft: `test_a_patch_gate_never_runs_land_remote` and `test_bisect_remote_alone_bisects_nothing`.

## Other doc lines brought in line
- REFERENCE.md: the `gate_fail` sentence now says a landing runs `land_remote` first when set.
- REFERENCE.md: the machine-use rows sentence now names all three remotes as `remote-gate` rows.

The searches below found nothing else that restates the changed lists.

`notes.md`: nothing left.

- FINDING: 571 changes the same files (`factory.py`, `test_factory_gate.py`), so whichever lands second may need its conflicts resolved there.
- PERSON: run `./check.sh --remote` once against the real mirror with `gate.mirror` set, and note the time, the maintainer.
- PERSON: run `SDLC_RED_GATE=<record> SDLC_RED_ATTEMPT=<n> ./check.sh --failed --remote` once, against a red record that names failed ids, the maintainer.
- PERSON: check that the first factory landing after this lands records `Remote: land_remote`, holds one `remote-gate` slot at weight 1 and says `gate=full`, the maintainer.
- PERSON: check that the next red train tip's prefixes record `Scope: bisect` and `Remote: bisect_remote`, the maintainer.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 572
$ uv run --quiet --group dev ruff check .
$ uv run --quiet --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py drift
$ uv run --quiet --script scripts/sdlc.py accept 572
$ git diff --quiet "$(git merge-base HEAD main)" -- plugins/factory/scripts/train.py .github/workflows/gate.yml
$ uv run --quiet --group dev pytest -q -n 1 tests/test_skills.py tests/test_surface.py tests/test_factory_docs.py tests/test_config_resolution.py tests/test_remote_gate.py tests/test_round_gate.py
$ uv run --quiet --group dev pytest -q -n 1 tests/test_factory_gate.py tests/test_patch_round.py tests/test_land.py tests/test_retro.py tests/test_modules.py -k "remote or land_remote or bisect or scope or gated or gate_kind or record or patch_gate or own_gate"
$ uv run --quiet --group dev pytest -q -n 1 tests/test_train.py -k "remote or bisect"
$ git grep -n "round_remote" -- README.md docs plugins .sdlc/SDLC.md scripts tests/*.py
$ git grep -n "round gate to run here\|check.sh \[--round\|--round \[--remote\] |"
$ git grep -n "gate=full" -- docs plugins/factory/README.md plugins/factory/skills
$ git grep -n "Build:" -- docs plugins/factory/README.md plugins/factory/scripts/*.py scripts/run_records.py
$ git grep -ln "CONFIG_KEYS" tests
```
