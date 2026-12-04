VERDICT: PASS

I found no Critical or High issues in the landing diff.

## Notes

**Where untrusted data enters, and what it can reach**

1. **The new `/autopilot` page on the board** (`scripts/board.py`, `autopilot_file()`):
   - The `file` value in the request must be `escalations` or `summary` (`AUTOPILOT_FILES`).
   - The run id comes from the state file, never the request, and must match `^\d{8}T\d{6}Z$`.
   - The file path is built from the main checkout.
   - So a request can't use `..` to reach other files and can't pick another folder. The board still answers GET only, on `127.0.0.1`, behind the Host check it already had. I found no spoofing, tampering or information-disclosure path.

2. **Autopilot's state file in the git common dir**, read by the board:
   - It is opened read-only, never created. The lock is tried only when the state exists.
   - `factory_records.autopilot_state()` checks the type of every field the band reads, and `_autopilot_running()` wraps the rest in a try, so a bad file shows as a problem in the band instead of breaking the page.
   - The page builds the band with `h()` and `textContent` only: `ended.reason`, `summary` and `id` never become markup, and the links point only at fixed addresses. No XSS.

3. **Ship's step marker** (`sdlc-ship.<change>.json`):
   - The change name used in the file name comes from `change_dirs()` and `_change_trees()`, never raw input.
   - The marker is written through a temporary file and `os.replace`.
   - On reading, `shipping_of()` checks the change name with `names_change`, requires `step` to be one of `SHIP_STEPS`, and requires `since` to parse and be less than 3 hours old. The card shows only that checked step.

4. **Reloading `sdlc.py` while the board runs** (`_load_pair()`): it runs only the plugin's own `sdlc.py`, from beside `board.py`. The board already ran a reloaded `board.py` from the same folder, so this adds no new trust. A failed load keeps the code the board had and says to restart.

**Medium and Low findings**

- **Low, an attacker could hide a real need for up to 3 hours.** While a marker is fresh, `needs_of()` returns early, so the card hides the change's other needs (a stopped run, an unanswered escalation) under Landing, though problems still show. Anyone who can write to the git common dir can plant a marker. An interrupted ship's leftover marker does the same without an attacker. `answered()` correctly ignores the marker. 3 hours is what the spec chose (R6), so I'm noting it, not asking for a change.
- **Low, a read-only command now writes a marker without asking.** `preflight` and `findings` are in `READ_ONLY`, which means `ALLOW_RULES` lets a model run them without a prompt. With `--shipping` they now write the marker. The repo treats this like the CI cache: state outside any checkout, and the AGENTS.md update says so. The worst outcome is a misleading card column.
- **Info, worktree paths from the state file aren't checked.** `_autopilot_running()` builds paths from the state's `worktree` and `name` values and reads `runs/costs.jsonl` there. Only a summed dollar figure comes back, and the file is the same user's, so nothing leaks.

**What I checked and ran**

- Read the landing round's whole diff from `4f85b53`: `board.py`, `board.html`, `factory_records.py`, `sdlc.py`, ship's `SKILL.md` and `conflict.md`, AGENTS.md and REFERENCE.md.
- Read `build/land-1.md`. Both conflicts were additions only, in two test files.
- The landing gate record (`build/land-1.gate.md`) shows PASS, exit 0.
- Ran `pytest tests/test_board.py tests/test_ship_marker.py -k "autopilot or marker or reload or shipping"`: 83 passed, 1 skipped.
- No new dependencies, no secrets, nothing destructive or that pushes.
