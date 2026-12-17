# 425 — Plan

> How the change is built: the files it touches, the order of its slices, the test each slice
> owes, and what a revert wouldn't undo.

## Files to change

- `scripts/guard.py`: `_Command.bodies` gains whether a body is a heredoc (a here-string is
  not); `_judge()` reads a quoted heredoc fed to a shell (`SHELLS`) whose body won't parse whole
  as bash reads it (`_shell_heredoc()`, new; round 1): lines gathered until they parse, each
  chunk scanned through `_scan()`, an unterminated tail (or one past `CHUNK_LINES`) matched on
  its text by `NAMED_RE`, and `RUN_RE`'s matches in the body added. Originally planned:
  backslash-newlines joined as the shell joins them, each line
  scanned through `_scan()`, a line that still won't parse matched on its text (`subcommands()`).
  A body that parses whole is scanned whole, as today; an unquoted heredoc and a heredoc fed to a
  non-shell are untouched. The module docstring says so.
- `plugins/factory/scripts/factory.py`: beside `RULES_MATCH_FROM`, `RULES_MATCH_CONFIRMED` (the
  newest `claude` a person confirmed, 2.1.346), `CLAUDE_SEEN` (the git common dir's record of the
  `claude` the last per-command session ran under), `rules_note()` (pure: the one line for a
  version newer than confirmed, else None) and `seen_note()` (pure: the note for
  `CLAUDE_SEEN`'s text). `command_slots()` writes `CLAUDE_SEEN` (via `_record_write()`) when it
  returns a plan, from the version `_claude_version()` already read: no new `claude` call.
  `_claude()` leaves `rules_note()` in `AGENT_HOLD["note"]` beside the audit's note, so every
  `agent` path's `note` carries it in one line. `_start_out()` adds `seen_note()` to `warnings`.
  The per-command decision (`rules_fall_back()`, `RULES_MATCH_FROM`) is untouched.
- `scripts/factory_records.py`: copies of `RULES_MATCH_CONFIRMED`, `CLAUDE_SEEN`, `rules_note()`
  and `seen_note()` under the factory's names (pinned by `tests/test_modules.py`'s shared-name
  check, and the two functions' sources compared as `read_hold`'s are).
- `scripts/sdlc.py`: `machine_use()` adds `rules`, `seen_note()` of `CLAUDE_SEEN`, read-only;
  `status` prints it under `■ Machine`, the section shown when slots are in use or the note is set.
- `plugins/factory/README.md` (*Per-command slots*): the recheck recipe, and what the note says.
- `plugins/factory/skills/build/SKILL.md`: `agent`'s `note` is passed on to the person, once,
  and each of `start`'s `warnings` is shown (the skill named only a seed's before).

## Work order

1. **Guard: a quoted shell heredoc read line by line.** Tests first in `tests/test_guard.py`:
   `bash <<'EOF'` with `don't` and a `sudo`-wrapped run (and `env`, a path) is denied, and
   `run_steps()` names the step; `<<"EOF"` and `<<-'EOF'` too; a body that is prose with an
   apostrophe and no run is no step, and leaves a run outside the heredoc found precisely; an
   unquoted heredoc and `cat <<'EOF'` read as today. Then `_lines()` and `_judge()`.
2. **Factory: the note.** Tests first in `tests/test_machine.py`: `rules_note()` for an older,
   equal and newer version (and one that won't read); `RULES_MATCH_CONFIRMED` equals the
   capture's `claude`; `command_slots()` writes `CLAUDE_SEEN` with the version read, and only when
   it returns a plan; `agent`'s `note` carries the line for a newer `claude` and not for the
   confirmed one; `start`'s `warnings` carries it from `CLAUDE_SEEN`. Then the code.
3. **Status.** Test in `tests/test_gate_queue.py` (beside the machine line's tests):
   `machine_use()`'s `rules` and `status`'s line, and the copies' pin in `tests/test_modules.py`.
   Then `factory_records.py` and `sdlc.py`.
4. **Docs:** README's recipe, the build skill's `note`.

## Tests

- R-guard (Outcome 2): the guard tests above.
- R-note (Outcome 1): the factory and status tests above; the existing `command_slots` tests
  prove the per-command holds behave as before.
- `./check.sh` (Outcome 3) is the gate's.

## Rollback

`git revert` undoes it all. `CLAUDE_SEEN` (`sdlc-factory-claude-seen.json` in the git common dir)
is written by running sessions and outlives a revert: nothing reads it after one, and a person may
delete it.
