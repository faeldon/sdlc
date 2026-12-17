# 412 — Plan

> How the Approach is built: the files it changes, the order of its slices, the test each slice
> owes, and what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/factory.py`
  - `cmd_open_seed()`: after `_shown_refusals()` and `_group_closed()`, before `new`, rerun the
    beyond-group nit check `start` makes, through a new `_beyond_claimed()` beside
    `nits_beyond()`. It reuses `nits_beyond()` for the ids and reads `sdlc.py nits` once (as
    `_seed_nits()` does), naming who holds the nit (`building`, else `taken_by`). `cmd_seed_start()`
    calls the same helper, so the two refuse in one set of words. A nit that left the register
    keeps `start`'s current words. A claimed nit now names the change too.
  - `_write_row()` / `cmd_tell()`: the person's-write row also carries `id`, the `R<n>` or `D<n>`
    `tell` wrote, so a stop can name the direction. `person_chain()` reads only `from`/`sha256`,
    and `vouched()` never matches a row with `from`, so nothing else reads the new field. No core
    copy of this row exists.
  - New `person_rows(root, folder)`: this change's `decisions.md` person's-write rows, oldest
    first. `cmd_agent` notes how many there are beside `watched_texts()` when a builder or
    resolver session starts. `session_edits()` takes that count (`rows=`, None for no check).
    When rows were added during the session, `decisions.md` ends byte for byte as it began, and
    the newest added row's `sha256` isn't the text now, it records an `EDITED: decisions.md`
    section in the vouched `runs/edited.md`. Its `WAS:` is that row's digest, and it adds a
    `TOLD:` line naming the ids. The stop's words name them too ("removed the person's R1, told
    during its session"). `edit_problems()` then reads it as it reads every other section, so
    `verdicts` stops with way `rerun`.
  - `cmd_verdicts`' docstring names the register stop.
- `plugins/factory/scripts/run_state.py`: new `register_problems(root, folder)`. It lives here,
  not in `factory.py`, since only `loop_state()` calls it (`tests/test_modules.py`'s rule). When
  the checkout's tree (committed on the branch, staged, unstaged or untracked) changes
  `factory.INBOX` against `merge-base <base> HEAD`, it returns one problem naming
  `.sdlc/work/inbox.md`, `entries.md` and the way out. It returns [] with no base or no fork.
  `loop_state()` adds it beside `edit_problems()`. It is not mendable, so the stop's way is
  `rerun`.
- `plugins/factory/agents/builder.md`: the rule beside "never commit". A change's branch never
  edits `.sdlc/work/inbox.md`: an entry to file or retire goes in the change's `entries.md`,
  which close files.
- `plugins/factory/README.md`: `runs/edited.md`'s row in the records table gains the `TOLD:`
  form.

### Open question: `verdicts`, not `gate`

The register check goes in `verdicts` (`loop_state()`), as a problem. A problem there is a
`stop` whose way is `rerun` (it isn't a reply problem, so not `mend`/`reask`/`hand`), so
`STEPS` and `WAYS` stay as they are. `verdicts` runs after every builder report and before the
`gate` step, so no gate runs and no reviewer reads a round that edits the register. In `gate`,
the check would have to write a red attempt the host's check never made (the gate record is the
host's verdict, and the hand gate copies its shape), or refuse with no record. Neither fits the
`gate` → `fix` path without a new kind of attempt. Here the check is one git read, not a state
file, and `verdicts` already asks git for `HEAD`.

## Work order

1. **The register stop.** Test: a round whose tree edits `.sdlc/work/inbox.md` (committed on the
   branch, and once only in the working tree) makes `verdicts` say `stop`/`rerun`, naming the
   file and `entries.md`. A round that doesn't touch it reads `gate`. Then `register_problems()`
   and the `loop_state()` call. Then `builder.md`.
2. **The removed direction.** Test: a builder session whose stand-in `_claude()` runs `tell` and
   then writes `decisions.md` back to its text from before is a stop naming `R1`, with a vouched
   `runs/edited.md`, and `verdicts` reads `rerun`. A direction told before the session and
   removed by nobody changes nothing (the 378 tests still pass). The row-shape test gains `id`.
   Then `person_rows()`, `_write_row()`'s `id`, and `session_edits()`' check.
3. **The nit at the yes.** Test: `start` passes, then the nit the drafts take in beyond the group
   is claimed by another open change (a stand-in `sdlc.py nits` naming it `taken_by`), then
   `open-seed` refuses without running `new`, naming the nit and the change. Then
   `_beyond_claimed()`, called by both.

## Tests

- `tests/test_factory_loop.py` or beside the verdicts tests: the register stop.
- `tests/test_factory_edits.py`: the removed direction, and the updated row shape.
- `tests/test_factory_seed.py`: the nit claimed between `start` and `open-seed`.

## Rollback

`git revert` undoes everything. The ledger rows written with the new `id` key stay in the git
common dir, and the old code ignores the extra key.
