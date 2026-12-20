`retro` now splits escapes and rework links by who approved each landing, and splits rework links by plugin version. The full gate passed: 7400 tests, 69 skipped, with ruff, format and plugin validation green. Since your note I've rerun the ruff check and the format check each on their own, and both pass. The work is uncommitted in the worktree.

**What the JSON gains:**
- **`bugs.rate.window.by_approval`**: the escape rate for each of `person`, `auto`, `autopilot`, `shipped` and `unrecorded`, over that class's changes closed in the window. `shipped` means the change's commit has no `Sdlc-Landed`. `unrecorded` means history holds no `Close` for it, or the trailer names none of the three values. `autopilot` is never counted as `auto` or `person`.
- **`process.rework.by_approval`**: the window's links, each counted under the approval of the *earlier* change it reworks, over that class's closed changes. A link to a dropped change counts as `unrecorded`.
- **`process.rework.by_version`**: every declared link in history that falls within 28 days of the reworked change's close, by the plugin version it closed with. A version whose newest change is younger than 28 days is listed as `not_yet` with a date, never a figure.

No existing key or figure changed. Two existing tests in `tests/test_bugs.py` pin the exact keys of `rate.window`, so I added `by_approval` to them.

**How it's built** (all in `scripts/retro.py`, details in `plan.md`):
- `_approval()` decides each change's class.
- The 28-day rule moved out of `_version_rates()` into one shared helper, so escapes and rework links use the same code. The escape output is unchanged, and the existing `by_version` tests still pass.
- The link rule moved out of `_rework()` so the version split counts links across all history by the same rule.
- The report gets an escapes-by-approval table, two rework tables, and a "Rework links not yet 28 days past…" line.
- No new template heading, so `templates/retro.md` and `TEMPLATE_READS` are untouched. `skills/retro/SKILL.md` Step 0 and `docs/REFERENCE.md` *Retrospectives* name the new keys.

**Tests:** four new ones in `tests/test_retro.py`, on one scratch history: person, auto and autopilot landings, a hand ship, two plugin versions, declared links and a bug from an unknown change. Each of the four failed first as expected (missing `APPROVALS`, missing keys, missing report text).
- `test_escapes_are_split_by_who_approved_the_landing`: each class's escapes and changes add up to the window total, and `autopilot` is its own row.
- `test_rework_links_are_split_by_the_reworked_change_s_approval`: links counted under the earlier change's class; the unsplit counts are unchanged.
- `test_rework_links_by_version_follow_the_escape_horizon`: links inside 28 days count and later ones don't; the young version is `not_yet`.
- `test_the_report_shows_the_approval_and_rework_splits`: the report's three tables and the `not_yet` line.

The named run covered 27 tests and all passed. `plan.md` is new and matches what was built; nothing was added to `notes.md`.

- DECISION: [default: spec] Count a rework link against the reworked (earlier) change's approval, not the one that fixed it? Going ahead with the reworked change, as the intent proposes, unless told otherwise.
  - OPTION: reworked change — it is the landing that let the fault through; links to changes older than the window still count against today's denominator, as the unsplit `per_change` already does
  - OPTION: reworking change — denominators line up with the window exactly; but it says nothing about which approval let faults through
  - WHY: the Outcome's wording and the point of the split
- DECISION: [default: spec] Keep `shipped` and `unrecorded` as two classes? Going ahead with two unless told otherwise.
  - OPTION: two classes — a hand ship stays apart from a change with no record, as the intent's Constraints ask
  - OPTION: one `hand` bucket — matches the autonomy counts' `shipped`; but it hides missing records among real hand ships
  - WHY: the Constraints say "never guessed"
- DECISION: [default: scope] Leave the scorecard without an auto-approved escape-rate row for now? Going ahead without one unless told otherwise.
  - OPTION: no row yet — the split is in the report; the scorecard waits until a window has enough auto landings to read
  - OPTION: add a row now — visible at a glance; but it rests on a small `n` and changes the scorecard the next retrospective reads back as `last`
  - WHY: the Outcome asks for the report's tables, not the scorecard

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff check scripts/retro.py tests/test_retro.py tests/test_bugs.py
$ uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py tests/test_bugs.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 493
$ uv run --group dev pytest -q tests/test_retro.py tests/test_bugs.py -k "approv or rework_links or rework or no_bugs_as_nothing or moves_against_the_window_before or by_version or short_of_the_horizon"
```
