
**Resolved**

- **One change or several?** One. The release fix is one small helper (R16), and the retro rule
  needs no code (R17). Each rule and its rewritten test pass or fail together.
- **Release reads the register.** The rule is kept and the code fixed. `unreleased()` takes the
  open changes from the change folders alone (R16). Release uses `analyze()` only for `["open"]`,
  which never depends on the register (`scripts/sdlc.py`, the `open_ids is None` branch of
  `unreleased()`).
- **Retro-commit opens the memo.** R12 is narrowed to what it protects: never held across
  retro-commit's writes. `git_memo()` already empties and closes the memo when `retro_report()`
  returns, before the report's write, `git add` and `git commit` (`cmd_retro_commit` in
  `scripts/retro.py`). Narrowing keeps 429 R11's memo for the report.
- **The retrospective's pruning criterion.** Not here. The method goes in `docs/CONTRIBUTING.md`
  (R19), and the retrospective step can be a later seed. The intent and the notes agree.
- **The board's page-text tests.** Not here. Only R5 and R9, both among the twelve, are touched.

**Left for you**

- **Confirm narrowing 429 R12.** The alternative is keeping it literal, by running `retro_report()`
  unmemoised inside retro-commit, which makes the report slower to build.
- **File the two code faults as `[bug]` entries?** The notes say you hadn't decided. This change
  fixes the release one and settles the retro one by narrowing its rule. If you file them anyway,
  this change would retire them.
- **R2's memory test:** a reading asserted on macOS alone, as specced, or deleted outright with
  `test_a_failed_reading_is_none` as its cover?

**Nits**

- **Left 2026-12-20-32**, as you asked: 501-stalled-says-how-long takes it. No nit is taken in, so
  the spec has no `Nits taken in:` line.
- **Shared files with 501.** R5 still edits `scripts/board.html` and `tests/test_board.py`, the
  nit's two files, but in other places: the status line moves into the cards section, and the
  reload test is rewritten. Neither touches the deploy drawer's sentence or its pin, so the two
  changes share files but nothing they do clashes.

**Design notes accounted for**

The notes are unchanged since the first draft.
- *The repeatable evaluation matters as much as the fixes:* R19 and R20.
- *Build seed 2026-12-20-18 with 2026-12-20-38 as one change:* R18 and the whole spec.
- *500 may land first:* Design, the drifted ten.
- *The two code bugs settled with their tests:* R15 to R17.
- *The two options the supervisor turned down:* Alternatives rejected.
- No disagreement between the notes and the intent.
- Nothing the notes name was unread: the audit file was read whole, and they name no image.
