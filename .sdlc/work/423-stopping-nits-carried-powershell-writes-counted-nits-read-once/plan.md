# 423 — Plan

> How this Tier 1 change is built: its Approach touches more than a couple of files, so the work
> order and the tests are written down here.

## Files to change

- `plugins/factory/agents/approver.md`, `plugins/factory/agents/arbiter.md`: one shared sentence,
  that a nit predicting a stopped run is never minor and is carried to `notes.md`, at least as a
  seed. The approver's READY rule (`what is left is minor and written down in notes.md`) and its
  `- UNDONE:` dispositions read it; the arbiter's drop list (style or taste) gains the exception.
- `scripts/metrics.py`: `_shell()` gains `PS_WRITES`, PowerShell's file-writing cmdlets
  (`Set-Content`, `Out-File`, `Add-Content`, `New-Item` of a file, never `-ItemType Directory`),
  read in any shell call, and `PS_WRITE_ALIASES` (`ac`, `ni`), read only when its new `tool`
  argument is `PowerShell` (round 1: a `Bash` call's `ac` is the accounting command, its `ni`
  @antfu/ni's). `_behaviour()` passes the call's tool name. Never `sc`, which is `sc.exe` in
  PowerShell 7. Matched case-insensitively as the segment's program, through the same
  `_segments()`/`_program()` walk the Bash shapes use. Its docstring no longer calls those
  cmdlets missed, and `docs/REFERENCE.md`'s `shell_edits=` names them (round 1).
- `plugins/factory/scripts/factory.py`: a reader kept for one call, `_nits_reader(main)`, read at
  its first call only; `_seed_nits()`, `_group_closed()` and `beyond_refusals()` take it as an
  optional `read=`, and `cmd_open_seed()` gives both checks the same one. Other callers keep their
  own reading (no change in what they read).
- Tests: `tests/test_skills.py`, `tests/test_metrics.py`, `tests/test_factory_seed.py`.

## Work order

1. **Briefs.** Red: a test that both briefs hold the shared sentence. Green: the sentence in each.
2. **PowerShell writes.** Red: `test_a_shell_edit_is_known_by_its_command` gains each cmdlet,
   an alias, `New-Item` of a directory and read-only calls (`Get-Content`, `Select-String`) as no
   write. Green: `PS_WRITES` in `_shell()`. `tests/test_guard.py` runs unchanged.
3. **One nits read.** Red: the 412 test (`open-seed` refusing a nit beyond the group, whose group
   holds a nit) counts `nits` once, with the same refusal. Green: the shared reader.

## Tests

- Outcome 1 (briefs carry a predicted stop): `test_a_nit_that_predicts_a_stop_is_never_minor`.
- Outcome 2 (PowerShell writes counted): `test_a_shell_edit_is_known_by_its_command`'s new cases
  (`ac -p`, `ac -d`, `ni --version` as no write in `Bash`),
  `test_a_powershell_alias_writes_only_in_powershell`,
  `test_an_alias_counts_as_a_write_only_from_the_powershell_tool` (through a transcript);
  `tests/test_guard.py` unchanged.
- Outcome 3 (one read): `test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start`.

## Rollback

Nothing outside git: no record, trailer or data is written differently. `git revert` undoes it.
