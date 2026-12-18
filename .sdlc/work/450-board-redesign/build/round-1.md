I've built change 450 (the board redesign) and left it uncommitted in the worktree. The full gate passes: 6886 tests passed, 69 skipped (existing parametrize pairs that don't apply), and ruff, format and `claude plugin validate --strict` are clean.

**Slices built** (as `plan.md` orders them):
1. **Server fields:** `factory_records.run_span()` and `file_notes()` with `gate_record()`. `board.py` now gives each card `run` (factory cards only) and `file_notes`, adding `notes.md`'s undone count and `findings.md`'s counts. `register()` gives nit rows `group: "ready"`, copying the rows so `next_up()`'s own are untouched. These tests failed first for the expected reasons (4 red, the R14 test a passing guard), then passed.
2. **Fixture:** added `017-draft-sort` (stalled) and `018-draft-undo` (held, waiting on 005), a `plan.md` on 005, and a round gate record on 014 that goes FAIL then PASS. `build.sh` now vouches each `build/*.gate.md` in the records ledger.
3. **Cards and layout:** Needs you and Stalled form an attention band at every width (the phone-only rule is gone), then a divider and the five flow columns. Cards are reordered with a footer, a separate chevron button and a one-line collapsed form. Factory findings render as a count, never `[object Object]` (R4). The header and its collapse and theme switches are in.
4. **Strip and drawers:** the Machine strip has the slot meter, `cpu` only when the reading has both figures, queue rows, and Waiting on others rows. The seeds drawer opens from the left with filters, a Next up box and Copy. The change drawer shows meta, needs, and files grouped with notes and tone dots. The new node tests failed against the old `board.html` (4 red) before passing.
5. **Browser tests** for R5–R11, plus the existing seeds test updated to read the count from the button's name. I installed Chromium's headless shell locally so these ran instead of skipping.
6. **Docs (R16):** `docs/REFERENCE.md` no longer calls Needs you the last column. It now describes the attention band, the header, the collapse and theme switches, the run clock, the seeds drawer's filters and Copy, the grouped change drawer with its notes, and the three-part Machine strip. `MACHINE.md` and the factory README describe the strip as built, keeping the quoted `1 of 10 slots in use …` line that a test pins. `docs/FEATURES.md` has new `attention band` and `Machine strip` entries. `checks.md` has `## Board docs`, which passes now and fails against the base's docs.

**Fixed after screenshots** (light, dark, collapsed, both drawers, phone width):
- On a collapsed card the pill shrank to one letter beside a long cost. It now keeps up to 60% of the line, and the clock and cost are cut with an ellipsis.
- The pill also widened its column past the page; `.card-wrap` now has `min-width: 0`.
- In the change drawer a note broke the file name (`verified.m` / `d`); the note now drops to its own line.

**Fixed in my own tests:**
- A new helper in `test_board.py` clashed with an existing `_stamp`; I renamed it `_epoch`.
- `test_the_register_is_status_s_ranking` now expects nit rows to carry `group: "ready"`, which R3 requires.

**`plan.md`:** the docs entry now names the two FEATURES entries, and says `skills/dashboard/SKILL.md` was read and needed no edit.

**`notes.md`:** records my screenshot look and the fixes above. Nothing is left undone in it.

- DECISION: [default: spec] The footer clock reads `run <dur>` (`run 2h 14m`) rather than a bare duration. Going ahead with `run <dur>` unless told otherwise.
  - OPTION: `run <dur>` — says what the time measures beside the cost; four more characters
  - OPTION: bare `dur(run.elapsed)` — the spec's literal text; a lone `2h 14m` is ambiguous beside the step's own timing
  - WHY: the card already shows the current step's elapsed time, so an unlabelled duration reads as that
- DECISION: [default: spec] A collapsed card with no needs, live step, badge, clock or cost shows an empty line under its title, rather than a stand-in pill. Going ahead with the empty line unless told otherwise.
  - OPTION: empty line — follows R8 ("the first of these the card has"); the top row and title still say what it is
  - OPTION: a stand-in pill (its stage) — never blank, but adds a pill source R8 doesn't list
  - WHY: R8 lists the pill's sources exhaustively
- DECISION: [default: spec] The gate-ran text (`./check.sh: …, exit 0`) stays in the card's top row after the badges, where it was, rather than moving into the card's body. Going ahead unless told otherwise.
  - OPTION: top row after the badges — the badge's meaning stays beside the badge
  - OPTION: into the body — a shorter top row, but the badge and what it ran come apart
  - WHY: the comment on it says it is there so the gate badge never claims more than the gate ran
- PERSON: Serve the fixture (`tests/fixtures/board/serve.sh`) and look at it in light and dark, collapsed and expanded, at desktop and phone width. Check the seeds drawer's three filters and Copy, and the change drawer's folded rounds, then record what it showed in `notes.md`. The maintainer, at the landing.
- PERSON: Whichever of 448, 449 and 450 lands second carries the other's `board.html` lines over (449's `cpu` reading goes in `machineLine()`). The maintainer, at that landing.

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_board_browser.py
$ uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_register_is_status_s_ranking tests/test_board.py::test_the_register_gives_nits_the_ready_group
$ uv run --group dev pytest -q -p no:randomly tests/test_feature_map.py tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_nothing_local.py
$ uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_windows.py tests/test_hand_gate.py
$ sh -c "$(sed -n '/^## Board docs/,/^## /p' .sdlc/work/450-board-redesign/checks.md | sed -n '/^```sh/,/^```/p' | sed '1d;$d')"
$ rm -rf /tmp/450-red-docs && mkdir -p /tmp/450-red-docs/docs /tmp/450-red-docs/plugins/factory && for f in docs/REFERENCE.md docs/FEATURES.md plugins/factory/MACHINE.md plugins/factory/README.md; do git show HEAD:$f > /tmp/450-red-docs/$f; done && sed -n '/^## Board docs/,/^## /p' .sdlc/work/450-board-redesign/checks.md | sed -n '/^```sh/,/^```/p' | sed '1d;$d' > /tmp/450-red-docs/check.sh && cd /tmp/450-red-docs && ! sh check.sh
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 450
```
