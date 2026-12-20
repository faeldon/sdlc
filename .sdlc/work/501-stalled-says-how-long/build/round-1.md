A stalled change now says how long it has sat instead of a UTC clock time, on the board and in `status`, and the deploy drawer no longer names a cause it can't know. Nothing is committed. The changed tests pass, along with all of `test_board.py`, `test_stalled.py` and `test_status.py`. I didn't run `./check.sh`; the gate runs it next.

**What changed**
- **The wording:** a new `idle_for(since, now)` in `scripts/sdlc.py`, next to `_ago()`, turns an idle span into words: minutes, then hours past the hour, then days past the day, singular at one. If either time can't be read it says `an unknown time`. It reads no clock.
- **`status`:** the Stalled line now reads `stalled at <step> for <n> minutes: <command>`. `cli_status()` already made one timestamp for every reading; it now keeps it as `a["now"]`, so the printed line uses the same time the stall was judged by.
- **Board card:** `yours()` in `scripts/board.py` builds its state line and its stalled line from `entry["now"]`, through `sdlc.idle_for()`. It still reads no clock or file, and its docstring says where the duration comes from.
- **Deploy drawer:** `paintDeploy()` in `scripts/board.html` now says `No open deploy for ${open.deploy} now.`
- **Tests:** `test_stalled.py` gets a new test, `test_idle_for_says_how_long_in_words`. It covers 1 minute, 25 and 59 minutes, 1 hour, 2 and 23 hours, 1 day and 3 days, plus a bad stamp and a missing `now`. The existing pins moved to the new words:
  - `test_status_prints_a_stalled_section` expects `for 30 minutes:` and no `UTC`.
  - `test_board_state_carries_stalled` checks the exact words.
  - In `test_board.py`, the `ROW_STATES` stalled row and the stalled `detail` now give `now` and expect `for 25 minutes`.
  - `test_the_deploy_drawer_is_built_by_h` checks for the new sentence and that the old cause is gone.
- **Docs:** `docs/REFERENCE.md` showed the old wording in two places, the Stalled section and the board row's examples. Both now use the new words.
- **`plan.md`:** written for this change (a Tier 1 touching five files), and the build followed it. Nothing went into `notes.md`.

**Each test broken on purpose, then restored with Edit**
- **Board card:** I put `yours()` back to the `HH:MM UTC` form. `test_each_state_has_its_row[stalled…]`, `test_yours_carries_the_detail_problems_and_command` and `test_board_state_carries_stalled` all failed on their assertions.
- **`status` line:** I put it back to `since HH:MM UTC`. `test_status_prints_a_stalled_section` failed on its assertion, showing `stalled at gate since 13:29 UTC`.
- **Deploy drawer:** I put the old sentence back. `test_the_deploy_drawer_is_built_by_h` failed on its assertion.
- **Singular at one:** I made it always add an `s`. `test_idle_for_says_how_long_in_words` failed on `1 minutes`, `1 hours` and `1 days`.

All of them passed again after the code was put back.

**The intent file:** when I first read `intent.md`, it had leftover tool-call text after its last line, and `vet` warned that the intent was still the template. By the time I went to edit it the file was already clean, so I changed nothing; it's worth one look before shipping.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_board.py tests/test_stalled.py tests/test_status.py
$ uv run --group dev ruff check scripts/sdlc.py scripts/board.py tests/test_board.py tests/test_stalled.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/board.py tests/test_board.py tests/test_stalled.py
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_stalled.py tests/test_board.py -k "test_idle_for_says_how_long_in_words or test_status_prints_a_stalled_section or test_board_state_carries_stalled or test_each_state_has_its_row or test_yours_carries_the_detail_problems_and_command or test_the_deploy_drawer_is_built_by_h"
$ ! git grep -n -e "since HH:MM UTC" -e "Stalled at arbitrate since" -e "deployed cleared it" -- docs README.md plugins scripts
```
