---
id: 567
slug: remote-gate-holds-one-core
kind: plan
created: 2026-12-25
updated: 2026-12-25
---

# 567 — A round gate that runs on GitHub holds one core, not a gate's share · plan

> Written by the builder after reading `_gate_step()`, `_round_command()`, `_patch_command()`,
> `_run_check()`, `machine_pool.machine_slots()`, `train.reusable_gate()`, `check.sh` and
> `tests/remote_gate.py`, and their tests.

## Files to change

- `scripts/sdlc.py`: `CONFIG_KEYS["commands"]["round_remote"] = None`, with its comment (R1).
- `.sdlc/setup.json`: rerecorded by `sdlc.py record`, so `drift` reports nothing (R1).
- `plugins/factory/scripts/factory.py`: `_gate_step()`'s held run becomes `_held_run()`, one
  `machine_slots()` block that returns what the run found, called once as today or, where scope
  is `round` and the base branch names `round_remote`, first as an agent step
  (`step="remote-gate"`) and then, on a clean 75, again as a gate (R2–R10). `_run_check()`'s and
  `cmd_gate()`'s docstrings name `round_remote`. `REMOTE_FALLBACK_EXIT = 75`, a constant beside
  `COMMAND_BUSY_EXIT`'s kind (not a key).
- `plugins/factory/scripts/train.py`: `reusable_gate()` takes a round attempt whose command is the
  base branch's `round_check` or `round_remote` (R11). Sensitive.
- `plugins/factory/skills/build/SKILL.md`: the `gate` bullet names `commands.round_remote`, the
  key's reader for `test_every_key_has_a_reader` (R1).
- `check.sh`: `--round --remote` exits 75 on the helper's 75, running nothing more (R12).
  Sensitive.
- `tests/remote_gate.py`: the docstring, the couldn't-run line naming `./check.sh --round`, the
  `BUDGET` comment, `GH_HOST=github.com` in `Gate.env` and `--hostname github.com` on the three
  `gh api` calls (R12–R14). Sensitive.
- `.sdlc/config.toml`: `round_check = "./check.sh --round"`, `round_remote = "./check.sh --round
  --remote"`, and the comment saying which runs where (R15).
- Tests:
  - `tests/test_factory_gate.py`: the R2–R10 tests, in a new section.
  - `tests/test_train.py`: `test_a_remote_round_pass_is_reusable` (R11).
  - `tests/test_round_gate.py`: `test_check_remote_hands_75_back` replaces the two fallback tests
    (R12).
  - `tests/test_remote_gate.py`: the line's words, `test_the_budget_fits_the_gate_timeout`,
    `test_every_gh_call_names_github_com`, and the stand-in `gh` logging its `GH_HOST` (R12–R14).
    `test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed` pinned the privacy
    call's whole argument tail; it now pins its `--jq .private` pair, since R14 adds
    `--hostname github.com` after it.
  - `tests/test_config_resolution.py`: `test_round_remote_is_a_commands_key` (R1).
- `.sdlc/work/567-remote-gate-holds-one-core/checks.md` (new): R15's and R16's checks.
- Docs (R16): `docs/REFERENCE.md` (the `[commands]` example, *Three commands, three questions*
  and its reuse sentence, *The machine's share: `SDLC_CPUS`*, the machine-use rows' step names,
  retro's `round_check` figure and `gate_fail`'s gloss), `plugins/factory/README.md` (the gate
  step, its reuse sentence and the machine-use rows), `docs/CONTRIBUTING.md` (*The round gate off
  this machine*, the paragraph naming this repo's round gate, and the commands block's `--remote`
  line), `.sdlc/SDLC.md` (*The gate and the slow gate*).

Reused, not re-derived: `_base_command()` (the key from the base branch alone), `_run_check()`,
`machine_pool.machine_slots()` / `machine_share()`, `_landing_hashes()`, `worktree_tree()`,
`landing.untracked_outside()`, `parking.busy_of()` / `_gate_busy()`, and the attempt writer,
`_vouch()` and `emit()` exactly as they are.

## Work order

1. **The key.** R1's test, then `CONFIG_KEYS`, the build skill's line, `sdlc.py record`.
2. **The remote attempt decides on its own exit, holding one agent slot** (R2, R3, R9, R10):
   tests first, then `_held_run()` and the remote's call. A round without `round_remote`, and
   every other gate, still takes the one call it takes today.
3. **The fallback** (R4–R8): on a clean 75 the second `_held_run()` as a gate; the attempt's
   `Command:`, `Exit:`, `Seconds:` and `Waited:`, the tail, the `why`, busy read only off the
   deciding run, a wait past `SLOT_WAIT` parking.
4. **Reuse at landing** (R11): the train test, then `reusable_gate()`'s command test.
5. **`check.sh` and the helper** (R12–R14): the scratch-run test and the helper's tests, then the
   two files.
6. **This repo's config and the docs** (R15, R16): `checks.md` first, then `.sdlc/config.toml`
   and the four docs; the docs' lists checked with `git grep`.

## Tests

- R1: `test_round_remote_is_a_commands_key`; `test_every_key_has_a_reader` (existing);
  `sdlc.py drift` reports nothing.
- R2: `test_a_remote_round_gate_holds_one_agent_slot`.
- R3: `test_a_remote_round_gate_decides_on_its_own_exit` [0, 1, 3].
- R4: `test_a_remote_fallback_runs_the_round_check_on_a_gates_share`.
- R5: `test_a_remote_fallback_is_one_attempt`.
- R6: `test_a_remote_75_falls_back_even_where_75_is_busy`.
- R7: `test_a_remote_round_gate_that_edits_the_tree_fails`.
- R8: `test_a_remote_fallback_that_waits_past_the_slot_wait_parks`.
- R9: `test_a_remote_round_gate_never_teaches_the_gate_history`.
- R10: the existing round-gate tests unedited, and `test_round_remote_never_runs_outside_a_round_check`
  [landing, long].
- R11: `test_a_remote_round_pass_is_reusable` (`tests/test_train.py`).
- R12: `test_check_remote_hands_75_back`; the couldn't-run line's words in
  `test_no_mirror_falls_back_before_anything_runs`.
- R13: `test_the_budget_fits_the_gate_timeout`.
- R14: `test_every_gh_call_names_github_com`.
- R15, R16: `checks.md`, *This repo's round gate runs remote first* and *The docs name
  round_remote*.
- Manual (the spec's Verification): the two mirror runs a person makes.

## Rollback

`git revert` undoes all of it. What it doesn't: `machine-use.jsonl` rows and
`sdlc-factory-machine-history.jsonl` rows already written as `remote-gate` stay, read by no gate's
fit and aging out of the history's trim; close's `Sdlc-Use` trailers already written with a
`remote-gate` line stay in history, read back as any unnamed step is. Nothing is published, and no
host's data is touched.
