# Round 1

## Slices

One slice. `register()` in `scripts/board.py` now sets `next` to the first row of `next_up()`'s
`items` whose command doesn't start with `held by `, or None. The order isn't changed, and neither
are `count`, `groups` and `taken_by`. Its docstring now states the rule. `board.html` needed no edit:
`seedRow()` highlights the row whose id equals `reg.next.id`, so the highlighted row is always the
box's row.

## Tests added (`tests/test_board.py`)

- `test_next_up_skips_a_seed_another_draft_holds[True/False]`: a draft led by `2026-11-09-1`
  holds the first ready row, `2026-11-02-1`. `status`'s items still list that row first, with
  `held by seed 2026-11-09-1's draft`. `next` is `items[1]`, and the held row stays in the
  drawer's groups. Runs with the factory on and off.
- `test_next_up_is_none_when_every_ready_row_is_held`: the only ready row is held by another
  lead's draft, so `next` is None.
- `test_next_up_keeps_a_drafts_own_lead`: the lead of a draft holding a second id stays `next`,
  with the command `/sdlc-factory:build <both ids>`.

## Proving the tests can fail

- Approach, skipping a held row: I broke the prefix (`"held by "` → `"held by!"`). The skip test
  (both params) and the none test went red on their assertions: `next` was the held
  `2026-11-02-1`, and in the none case `2026-11-01-1`.
- Approach, the lead stays eligible: I made the filter also skip rows whose command takes more than
  one id, as a draft's lead's does. `test_next_up_keeps_a_drafts_own_lead` went red
  (`AssertionError: None`). The first attempt failed on a `TypeError` on None, so I tightened the
  test to assert `nxt is not None`. An earlier break that skipped rows by `taken_by` left it green,
  because `items` rows carry no `taken_by`, so that break proved nothing and I discarded it.
- I restored the code with Edit each time, and all three tests passed again.

The tests I ran by name: `pytest tests/test_board.py -k "next_up or register"`, 9 passed.

- UNTESTABLE: none

## Docs

I searched the docs for places that restate the box's rule. Nothing restates it: README's and
REFERENCE.md's "Next up" lines describe `status`, which is unchanged.

- SKIP REVIEW: behaviour: the diff is one filter in `register()`'s `next` plus its tests. The tests
  check the resulting state directly, the page's highlight already follows `next`, and no
  user-facing command or flow changes.

## Evidence

- `uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "next_up_skips or next_up_is_none or next_up_keeps"`
  before the fix: 3 failed, 1 passed. The lead test passes either way, and the others failed on
  `next` naming the held row.
- After the fix, `uv run --group dev pytest -q tests/test_board.py -k "next_up or register"`: 9
  passed.
- `ruff format --check` and `ruff check` on both files: clean.
- `factory.py check 667`: the output ended in `✔ Validation passed`, the gate's last step, with
  only the remote-budget warning and the plugin-icon warning.
- `git grep -n -i "next up" -- README.md docs`: only `status` lines.
