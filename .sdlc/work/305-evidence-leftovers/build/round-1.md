I built all three fixes, and the 13 test files this change touches pass: 1440 tests. The full gate didn't run on my side. It was waiting behind another build, so I stopped it (that's the exit 144), and the script's own gate runs after this report.

**Slice 1: a `cd` into the session's own checkout** (`plugins/factory/scripts/evidence.py`)
- A cited `cd <dir> && <rest>` that never ran as written is now judged as `<rest>`, when `<dir>` is the session's own checkout. That covers the raw path, its marked form, and a bare `<path-to-clone>` (300's one-way rule), with quotes or a trailing `/` allowed.
- Two limits. The session must not have moved elsewhere with a `cd`, `pushd` or `popd` in any call. And the stripped form is used only if it finds a run; otherwise the citation is refused exactly as today.
- A `!` before the `cd` is kept on the rest. A `cd` into any other directory still has to have run.
- New code: `_own_checkout`, `_home`, `_home_cd`, `_stayed`, `LEADING_CD_RE`, `CD_MOVES_RE`, plus a docstring paragraph.
- `BARE_CLONE` is now what `BARE_CLONE_RE` is built from, so the module reaches no new `factory` name. A new test pins it to `factory.CLONE_MARK`.
- Tests:
  - `test_a_cd_into_the_session_s_own_checkout_is_satisfied`: green passes, red still red, `!` still expects non-zero.
  - `test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied`: uses a real `git worktree`; another change's worktree still never ran.
  - `test_a_cd_elsewhere_still_has_to_have_run`: other dirs, a session that moved away, a chained `cd`, `||`.
  - The first two failed before the fix with "the session never ran it". The third passed before and after, as it should.

**Slice 2: a main checkout reached through a symlink**
- New `_linked_main()` in `factory.py`'s `_placeholders()` and in its pinned copy `factory_records.placeholders()`. It takes the given path, minus its place under the main checkout, so the path through the link is marked as well as the resolved one.
- Test: `test_a_main_checkout_through_a_symlink_is_marked` (`test_hand_gate.py`, both copies). Before the fix it reproduced the bug, writing `<tmp>/…/link/repo/x`.

**Slice 3: the echoed-exit reader at ship**
- `skills/ship/behaviour.md`, `templates/findings.md`, the copy of that note in `factory.py`, and `docs/REFERENCE.md` no longer ask for an `exit:` line.
- `sdlc.py`: `EVIDENCE_EXIT_RE` is gone. `findings_evidence()` now returns `[{"command"}]`, and the "has no `exit:` line" problem is gone. `Behaviour check: ran` with no `$ ` line is still a problem.
- `test_the_exit_rule_is_one_rule` and its only helper `_pattern()` are removed. The `land-verdicts` docstring in `landing.py` was reworded.
- `sdlc.py record` was run: only the `findings.md` template hash changed in `.sdlc/setup.json`.
- Tests: `test_behaviour_evidence_is_read_not_counted` reworked, and `test_an_older_exit_line_is_only_output` replaces `test_an_exit_with_a_note_is_evidence`. Both failed before the fix on the old `exit:` problems.
- **`EXIT_RE` is kept** (decision below). `session_calls()` still reads a session's own `X; echo "exit: $?"` by it, and `tests/factory_helpers.py` uses it.
- The factory tests that still contain "has no `exit:` line" (e.g. `test_prompts.py`) only use it as a sample problem message. Nothing reads it, so I left them.

**`plan.md`**: written first, then updated to what was built: the new names, where the tests live, `findings_evidence()`'s new return shape, and the pin changes. Nothing was left in `notes.md`.

- DECISION: [default] Keep `EXIT_RE` and `session_calls()`'s echoed-exit read, and retire only `EVIDENCE_EXIT_RE`? Going ahead with keeping them unless told otherwise.
  - OPTION: keep them — a session that still echoes out of habit is read on its real exit; one regex stays that no prompt asks for
  - OPTION: drop them, and read an echoed call as having no exit — no echoed-exit code is left; a green echoed run becomes a stop and a paid mend
  - OPTION: drop them outright — the least code; `X; echo "exit: $?"` reads exit 0 whatever `X` did, so a red test could pass
  - WHY: the intent keeps a reader something still uses, and its outcome says every other refusal reads as it does today

## Evidence

$ uv run --group dev pytest -q -n 6 tests/test_findings.py tests/test_skills.py tests/test_defaults.py tests/test_modules.py tests/test_evidence_record.py tests/test_hand_gate.py tests/test_factory_gate.py tests/test_prompts.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_windows.py tests/test_factory_depth.py tests/test_land.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py record >/dev/null && git diff --stat .sdlc/setup.json && git diff .sdlc/setup.json

The gate failure is fixed. Both failing board tests now pass, and so do `tests/test_board.py` and `tests/test_board_browser.py` run whole: 402 passed, 29 skipped.

**What the gate showed:** `test_the_board_fixture_shows_every_card_state` and `test_a_cards_problems_fold_under_it` failed. Both use the board fixture `011-draft-preview`. Its `findings.md` had an `## Evidence` command with no `exit:` line, and that was its long problem. Slice 3 retired that problem, so the card went from two problems to one.

**Fix (test fixture only; no script change):**
- `tests/fixtures/board/changes/011-draft-preview/findings.md` now has a finding heading in the wrong shape instead: `## F1 `uv run …` shows a stale draft`, with no `.`, rank or pass. That is still a problem today, and it quotes the heading with the same long code span. So the card still has two problems, one over 120 characters, and the cut `code[title]` span the fold test checks.
- `test_a_cards_problems_fold_under_it` now expects the first problem to read `findings.md: '## F1 `uv run…' isn't `## F<n>. [rank] [pass] title``, in place of the old "has no `exit:` line".
- I also searched `tests/fixtures`, `docs` and `evals` for anything else still producing the retired problem. The only hit is my own new wording in `docs/REFERENCE.md`, which is correct.

`plan.md` is unchanged: this fix only touches a test fixture. Nothing was added to `notes.md`.

No new decisions this round. The `[default]` on keeping `EXIT_RE` from the first round still stands.

## Evidence

$ uv run --group dev pytest -q tests/test_board.py::test_the_board_fixture_shows_every_card_state tests/test_board_browser.py::test_a_cards_problems_fold_under_it
$ uv run --group dev pytest -q -n 6 tests/test_board.py tests/test_board_browser.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
