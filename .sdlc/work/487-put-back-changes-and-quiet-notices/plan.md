# Plan — 487 put-back changes and quiet notices

> Tier 1, written because the Approach touches six files. What gets built, in what order, and how
> each part is proved.

## Files to change

- `plugins/factory/scripts/landing.py`: a pure `landed_tip(body, intent)`, the rule
  `_landing_commit()` applied inline to a branch tip's message and its `intent.md`, which that
  function now calls. It lives in `landing.py`, its only caller, as `test_modules.py`'s line between
  script and module asks (first drafted in `factory.py`, moved when that test said so).
- `plugins/factory/scripts/factory.py`: `rules_told()`, the agent exit's note, once per version,
  recorded as `told` in `CLAUDE_SEEN`; `command_slots()` keeps `told` when it rewrites the file.
- `scripts/factory_records.py`: pinned copies of `landed_tip()` (`landing.py`'s, its `factory.`
  names read bare), `frontmatter()` (`factory.py`'s) and `LANDED`, so core reads a put-back change
  by the factory's rule.
- `scripts/sdlc.py`: `put_back(home, branch, trunk)`, the two git reads `_unlanded_shipped()` makes
  (no `Close <branch>` on the base's first parents; the tip's message and intent), judged by
  `factory_records.landed_tip()`; status's ready loop sets `rec["put_back"]`; `_close_line()` names
  `/sdlc-factory:land NNN` for it.
- `scripts/board.py`: a shipped card reads `put_back` the same way, and its next step names
  `/sdlc-factory:land NNN` for it.
- `tests/test_train.py`: `STEP_GIT_BOUND` remeasured.
- Docs: the factory README's Per-command slots (the note once a version), `docs/REFERENCE.md`'s
  status section and `skills/status/SKILL.md` (the `→ /sdlc-factory:land NNN` line).
- Tests: `tests/test_modules.py` (the pins), a status and board test of both shipped cases,
  `tests/test_machine.py` (a second exit says nothing), `tests/test_update.py` (the in-place copy
  beside an older install).

Reused: `factory_records.LANDED`-style shared-name pinning (`test_every_shared_name_is_the_factorys`),
`_source_of()` pins, `_git()` in `sdlc.py`, `_record_write()` in `factory.py`.

## Work order

1. **The bound.** Remeasure `STEP_GIT_BOUND` on the base (156) and set it to 171 with its comment.
2. **Put back, status.** Test: a shipped change whose tip carries `Sdlc-Landed:` and no `Close`
   commit reads `/sdlc-factory:land NNN` in `status`; one shipped by hand reads `/sdlc:close NNN`.
   Then `landed_tip()` in both scripts, the pin, `put_back()` and `_close_line()`.
3. **Put back, board.** Test the board's next step for the same two; then the card's field.
4. **Rules note once.** Test: two `agent` exits under the same newer `claude`: the first's note
   names it, the second's doesn't; a later newer version is told again. Then `rules_told()`.
5. **The hook.** Test: a running copy read in place, an older marketplace install beside it and a
   newer release: the hook and `status` print no version line. As built, the in-place copy was
   already silent (`hook_line()` and `update_nudge()` ask `in_place()` of the running copy's own
   root), so the test pins it, and no code changed; the line seen came from a copy not read in
   place (see the report's FINDING).

## Tests

- Outcome 1: `test_status_names_land_for_a_put_back_change` (status), `test_board_names_land_for_a_put_back_change`
  (board), `test_landed_tip_is_the_factorys` (pin).
- Outcome 2: `test_a_clone_beside_an_older_install_is_never_told`.
- Outcome 3: `test_agent_says_a_newer_claude_once_per_version`.
- Outcome 4: the bound itself, `test_a_green_train_of_three_gates_once`.

## Rollback

Nothing outside git: `CLAUDE_SEEN` gains a `told` key, which older code ignores (it reads
`version` only). `git revert` undoes the rest.
