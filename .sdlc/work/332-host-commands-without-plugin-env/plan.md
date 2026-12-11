---
id: 332
slug: host-commands-without-plugin-env
kind: plan
created: 2026-12-11
updated: 2026-12-11
---

# 332 — A host's commands run in the person's environment, not the plugin's own · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: new `host_env()` beside `_sh()` (R1, R2) and `python_found()` (R9). Every
  `subprocess.run`/`Popen` of `_sh(...)` passes `env=host_env()`: `cmd_lookup`, `cmd_accept`, the
  hand gate (`{**host_env(), SDLC_CPUS: …}`), the cases' `scope` (`Popen`) and `run`,
  `after_bump`, `prepare`, `release.publish` (R4). `_run_own()` builds `{**host_env(),
  OWN_SCRIPT_ENV: "ran"}` (R5). The hand gate's attempt gains `Python:` after `Exit:` (R9).
- `scripts/closing.py`: `_step_cleanup()` passes `env=sdlc.host_env()`; `_handoff()` builds from
  `sdlc.host_env()` (R4, R5).
- `scripts/retro.py`: `_evidence()` passes `env=sdlc.host_env()` (R4).
- `scripts/trackers/command.py`: a pinned copy of `host_env()`; `archive()` passes it (R3, R4).
- `plugins/factory/scripts/factory.py`: a pinned copy of `host_env()` and of `python_found()`;
  `child_env()` starts from `host_env()` (R6); `_sdlc()` starts from `host_env()`, then drops
  `UNSET_FOR_SDLC` (R7); the gate's attempt gains `Python:` after `Exit:` (R9).
- `tests/test_windows.py`: R1, R2 (`portable`), R3 pins (`host_env`, and `python_found`).
- `tests/test_modules.py`: the AST check for every core `_sh` child and the two re-runs (R4, R5);
  the docs test extended to `host_env()` (R10).
- `tests/test_autopilot.py`: `child_env()` without the fake env (R6), and `_sdlc()`'s env (R7).
- `tests/test_hand_gate.py`: the `Python:` line in both records (R9).
- `tests/test_adoption.py`: end to end, `accept` under `uv run --script` (R8).
- `docs/REFERENCE.md`, `plugins/factory/README.md`, `AGENTS.md`: the paragraph and sentences (R10).

## Work order

1. `host_env()` in `sdlc.py`, test first on POSIX and Windows shapes (R1, R2).
2. Core call sites and the two re-runs, with the AST test (R4, R5); R8's end-to-end test.
3. The copies in `factory.py` and `trackers/command.py`, pinned (R3); `child_env()` and `_sdlc()`
   from it, with their tests (R6, R7).
4. `python_found()` and the `Python:` line in both gate records (R9).
5. The docs and the docs test (R10).

## Tests

- R1, R2: `test_host_env_*` in `tests/test_windows.py`, `portable`, given env, prefix, base prefix
  and platform. The Windows shapes use `D:\Cache\uv\cache\environments-v2\sdlc-abc\Scripts`, not
  a `C:\Users\<name>` path, which `tests/test_nothing_local.py` refuses.
- R3: `test_the_copies_of_host_env_are_sdlc_s` in `tests/test_windows.py` via `_function()`,
  pinning `python_found()`'s factory copy too.
- R4, R5: `test_every_core_host_command_gets_host_env` in `tests/test_modules.py`.
- R6, R7: `test_child_env_leaves_out_the_plugins_environment` and
  `test_sdlc_runs_without_the_factorys_environment` in `tests/test_autopilot.py`.
- R8: `test_a_host_command_finds_the_persons_python` in `tests/test_adoption.py`, POSIX only.
- R9: `test_the_record_names_the_python_the_check_finds` (a fake plugin environment's `python`
  first on `PATH`, the person's named), `test_a_path_with_only_python3_names_it` and
  `test_a_path_with_no_python_says_so` in `tests/test_hand_gate.py`; the line-for-line test still
  passes.
- R10: `test_the_docs_point_to_the_parking_module` extended to `host_env()`.

## Rollback

`git revert` undoes it all: nothing is written outside the repo, and the `Python:` line it adds
to gate records is read by no parser (`read_gate_file()` and `read_gate_attempts()` skip it).
