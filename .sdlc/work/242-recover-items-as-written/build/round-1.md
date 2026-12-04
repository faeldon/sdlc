I've built change 242: landing now reads a `- RECOVER:` item as the approver wrote it. The three new tests and the full gate pass. Nothing is committed.

**Slices built**
1. **Steps under an item (2026-12-04-3).** The indented lines under a `- RECOVER:` line are now part of the item. They show in `land-check`'s `recover`, in the landing preview (indented under the item's `- `) and in the commit's `How to recover:`.
   - A blank line between steps is skipped. Another `- RECOVER:` or `- UNDONE:` line always starts a new item.
   - `RECOVER_RE` in `factory.py` now also reads `- RECOVER: <path>:` with nothing after the colon, the steps all below. A one-line item reads exactly as before.
   - A `- RECOVER:` line that doesn't read, or an item with no way back at all, keeps the change out of the landing and the refusal quotes the line. So an item is never half-shown.
2. **Ways of naming paths (2026-11-23-1).** A new `recover_subjects()` splits a subject on commas outside `{…}` and `(…)`, drops a trailing `(…)` note, strips backticks and expands `{a,b}` brace lists. If the brackets don't balance, the subject covers nothing. `unrecovered()` now uses it.
3. **Refusal wording.** When paths are left uncovered and some item's subject covers none of the irreversible paths, the refusal quotes that subject (`` `- RECOVER: <subject>:` covers none of the irreversible paths, leaving N with no How to recover: … ``). Otherwise the old wording stays.
4. **`agents/approver.md`.** The `- RECOVER:` bullet now lists the subject shapes the script reads, and says a multi-step way back ends its line with a colon and gives the steps as an indented list.

I left `prompts/approve.md` unchanged: its one-line format still holds, and changing it would also mean regenerating the `tests/prompts/approve-irreversible.txt` snapshot.

**Tests added** (`tests/test_land.py`)
- `test_a_recover_item_keeps_the_steps_under_it`: a three-step item, an item whose steps are all below its line, and a one-line item. It checks all three in `recover`, the preview and the commit message.
- `test_a_recover_subject_covers_the_paths_its_brace_list_or_glob_names`: brace lists (one and two groups), a glob with a note, a comma list, an unbalanced subject, and the result of `unrecovered()` and `covering_none()`.
- `test_a_recover_item_the_script_cant_read_is_quoted`: runs `land-check` end to end. It covers an unread line being quoted, an unbalanced subject being quoted with all six uncovered paths listed, and the plain refusal for one missing path.

All three failed first for the expected reasons: the steps were dropped, and `recover_subjects` didn't exist yet.

**Named tests run:** `tests/test_land.py -k recover`, 5 passed; `tests/test_land.py` with `tests/test_autopilot.py`, 185 passed. I also ran the full gate (`factory.py check 242`) twice: 4205 passed, 29 skipped, ruff clean, validation passed. The first run's `exit: 0` came from `tail`, not the gate, so I reran it to record the gate's real exit code.

**`plan.md`:** written before the code, then updated to match the build: it adds `recover_unread()` and `covering_none()`, and says the refusal lives in `land_signals()`, not `cmd_land_check()`.

**`notes.md`:** nothing left there.

**Intent's open questions:** I carried the steps rather than requiring one line per item, as the Approach says.

- DECISION: [default] The refusal lists every uncovered irreversible path, not just the first five. Going ahead with every path unless told otherwise.
  - OPTION: every path — the refusal can't read as if the approver skipped files it covered; a long refusal line when many paths are missing
  - OPTION: first five — a short line; hides paths, which is how 2026-11-23-1 misled the person
  - WHY: the intent's second open question, and the misreading 2026-11-23-1 reports

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_land.py -k "recover_item or recover_subject"   (before the code)
FAILED tests/test_land.py::test_a_recover_item_keeps_the_steps_under_it - Ass...
FAILED tests/test_land.py::test_a_recover_subject_covers_the_paths_its_brace_list_or_glob_names
FAILED tests/test_land.py::test_a_recover_item_the_script_cant_read_is_quoted
3 failed, 103 deselected in 2.30s
exit: 1

$ uv run --group dev ruff format --check plugins/factory/scripts tests/test_land.py; uv run --group dev ruff check plugins/factory/scripts tests/test_land.py
5 files already formatted
All checks passed!
exit: 0

$ uv run --group dev pytest -q tests/test_land.py tests/test_autopilot.py -n auto
185 passed in 40.05s
exit: 0

$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 242 2>&1 | grep -E "passed|failed|error" | head -5; echo "exit: ${pipestatus[1]}"
All checks passed!
4205 passed, 29 skipped in 396.30s (0:06:36)
✔ Validation passed
✔ Validation passed
exit: 0

$ uv run --group dev pytest -q tests/test_land.py -k "recover"; echo "exit: ${pipestatus[1]}"
5 passed, 101 deselected in 66.60s (0:01:06)
exit: 0

$ awk 'length>100' .sdlc/work/242-recover-items-as-written/plan.md | wc -l
0
exit: 0

The first block's `exit: 1` is pytest's exit code for failing tests; that run printed the exit through `tail`, so the number wasn't copied from the shell.
