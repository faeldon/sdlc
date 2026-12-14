---
id: 377
slug: user-only-writes-ask
kind: plan
created: 2026-12-14
updated: 2026-12-14
---

# 377 — Keep a user-only skill's write steps the person's, even when a model reads its SKILL.md · plan

> Written after reading `hooks/hooks.json`, `scripts/metrics.py`'s transcript readers,
> `tests/test_metrics.py`'s entry helpers, `tests/test_skills.py` (`_bash_rules()`,
> `test_sdlc_loads_nothing_from_plugins`), `tests/test_windows.py`'s `SCRIPTS` and
> `scripts/sdlc.py`'s `READ_ONLY`.

## Files to change

- `scripts/guard.py` (new): the `PreToolUse` hook. Stdlib only, `dependencies = []`; loads
  `metrics.py` by path (`_metrics()`) only once a guarded subcommand is found, and reuses
  `_lines`, `_entry_text`, `_only_tool_results`, `_harness`, `SKILL_RE`, `COMMAND_RE`. Holds
  `READ_ONLY` (a pinned copy), `guarded()`, `active_skill()`, `decide()`, `main()`.
- `hooks/hooks.json`: add the `PreToolUse` entry, matcher `Bash|PowerShell`, timeout 10; the
  `SessionStart` entry byte for byte; the description covers both.
- `tests/test_guard.py` (new, `portable`): R2–R10, R12; transcripts built with
  `tests/test_metrics.py`'s `user()`, `cmd()`, `asst()`, `tool()`, `result()` and `_skill_call()`,
  imported.
- `tests/test_skills.py`: `test_sdlc_loads_nothing_from_plugins` pins the two hooks (R1).
- `tests/test_windows.py`: `SCRIPTS` lists `guard.py` (R11).
- `guide/process.md`, *Confirm before write*: the user-only sentence (R13).
- `skills/setup/drafts.md`: the `.claude/settings.json` bullet's sentence (R13).
- `docs/REFERENCE.md`: a block on the guard: what's guarded, deny, ask, `!` (R13).
- `AGENTS.md`: *Updates* "the one hook" becomes two; `guard.py` in *Modules loaded by path* (R13).
- `docs/FEATURES.md`: the update check's "one hook"; a `the user-only guard` entry (R13).
- `docs/CONTRIBUTING.md`: a Layout row for `scripts/guard.py` (found while building).
- `tests/test_round_tests.py`: `cmd_ready`'s and `folder_ignores`' measured caps rise by one,
  since the round selector picks `test_guard.py` (it starts `guard.py` as a process and passes
  `status`/`vet` in its commands); found by the full gate run, noted in the test's docstring.
- `.sdlc/work/377-user-only-writes-ask/checks.md` (new): *User-only steps are documented* (R13).
- `.sdlc/setup.json`: re-recorded by this checkout's `sdlc.py record` (R14).

## Work order

1. **Derivation slice.** `test_guard.py`'s R2/R3/R10/R12 tests red, then `guard.py` with
   `READ_ONLY`, `guarded()` and the PEP 723 block; `SCRIPTS` gains it (R11).
2. **Decision slice.** R4–R9 tests red (in-process `main()` with stdin and a monkeypatched
   `_metrics`), then `subcommands()`, `active_skill()`, `decide()`, `main()`; one subprocess
   run through `uv run --script` for the end-to-end shape.
3. **Hook slice.** `test_sdlc_loads_nothing_from_plugins` pins two hooks, red; then
   `hooks/hooks.json`.
4. **Docs slice.** `checks.md` written, run red; then the five docs; `sdlc.py record`.

## Tests

- R1: `tests/test_skills.py::test_sdlc_loads_nothing_from_plugins`.
- R2: `test_guarded_is_the_skills_rules_less_read_only` (equality with `_bash_rules()`, spot
  values, no `READ_ONLY` key).
- R3: `test_guard_read_only_is_sdlcs`.
- R4: `test_a_step_outside_its_skill_is_denied` (none, another skill, `/sdlc-factory:build`).
- R5: `test_a_step_inside_its_skill_passes` (typed, both as `cmd()` writes it and as Claude Code
  records it, `<command-message>` first, through `typed()`; text + Skill call, interview, dialog,
  meta, tool results, a reply opening with a path, a harness entry opening with a command).
- R6: `test_only_the_person_starts_a_skill` (harness quote, compaction, Skill call alone, tool
  result naming it, `/compact`, `/sdlc-factory:land`).
- R7: `test_every_way_the_command_is_written` and the chain cases.
- R8: `test_an_unguarded_call_reads_nothing`.
- R9: `test_an_unreadable_transcript_asks`, `test_no_command_prints_nothing`,
  `test_odd_lines_neither_raise_nor_count`, and the subprocess run.
- R10: `test_guard_reads_through_metrics_and_imports_nothing_else`.
- R11: `tests/test_windows.py`'s checks over `SCRIPTS`.
- R12: `test_no_agent_or_factory_skill_runs_sdlc_by_hand`.
- R13: `checks.md`, *User-only steps are documented*.
- R14: the gate's drift test (`sdlc.py drift`).
- A1/A2 (harness behaviour): the person's live checks in the spec's Verification.

## Rollback

`git revert` undoes all of it: `guard.py` writes nothing, keeps no cache and touches no host
settings. A host that took the release keeps the hook until it updates to the revert's release.
