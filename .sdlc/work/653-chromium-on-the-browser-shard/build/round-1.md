I built change 653 and left it uncommitted. The full gate (`factory.py check 653`) passed, with no edits since. Only shard 1 of the remote gate now installs Chromium, the browser test file always lands on shard 1, and on every shard a browser test that can't start Chromium fails instead of skipping.

**Slices built**
- **Pin the browser file to shard 1.** In `tests/remote_gate.py` I added `BROWSER_FILES = ("tests/test_board_browser.py",)`, `BROWSER_SHARD = 1` and `BROWSER_ENV = "SDLC_BROWSER"`. `split()` puts the browser file on shard 1 first and counts its weight there, then shares out the rest as before. Inputs without that file split exactly as they did.
- **Make a missing browser fail on the remote gate.** `shard_command()` sets `SDLC_BROWSER=required` for every shard, replacing whatever the caller's env held. In `tests/test_board_browser.py`, a new `_missing(reason)` helper fails under `required` and skips otherwise, with the same reason text. Both the "playwright isn't installed" and "Chromium isn't installed" cases go through it, so a missing library can't give a green run without the tests either.
- **Install on shard 1 only.** In `gate.yml` the step is now named `playwright install` and wrapped in `if [ "$SHARD" = 1 ]; then …; fi`. It keeps its 4-minute timeout and has a comment saying why it's guarded in the shell rather than with an `if:` key. `STEP_NAMES` is updated to match.

**Tests added**
- `test_every_browser_file_is_pinned`: every test file with a `pytest.mark.browser` line (decorator or `pytestmark`) is in `BROWSER_FILES`.
- `test_the_browser_file_rides_shard_one`: the file lands on shard 1 whatever the sizes, light set, measured times (the real ones included), order or shard count (2 or 4), and every file still lands exactly once.
- `test_the_browser_file_still_weighs_on_its_shard`: the pinned file counts towards shard 1's load.
- `test_every_shard_requires_the_browser`: all four shards get `required`, even when the caller set `SDLC_BROWSER=no`.
- `test_only_shard_one_installs_chromium_in_the_shell`: the step has the shell guard, no `if:` key, and its 4-minute timeout.
- `test_a_missing_browser_fails_where_it_is_required`: `required` gives Failed; unset, empty or `no` gives Skipped; the reason is the same.

**Each requirement broken on purpose, then restored**
- Pin: I disabled the seating condition (`and False`). `test_the_browser_file_rides_shard_one` went red: the file wasn't in `['a']`.
- Pin weight: I added the file's weight as 0. `test_the_browser_file_still_weighs_on_its_shard` went red: `[['a', browser], ['b']]` came back instead of `[[browser], ['a', 'b']]`.
- `required` on every shard: I set it on shard 1 only. `test_every_shard_requires_the_browser` went red: `'' == 'required'`.
- Fixture fails under `required`: I changed `pytest.fail` to `pytest.skip`. The first version of the test only skipped instead of failing, because the skip escaped `pytest.raises`. I rewrote it to catch either outcome and compare which one it got; it then went red on its assertion, `('Skipped', …) == ('Failed', …)`.
- Shell guard: I replaced it with `if: matrix.shard == 1`. `test_only_shard_one_installs_chromium_in_the_shell` went red: `'if' not in {…}`.
- Pin test: I set `BROWSER_FILES = ("tests/test_board.py",)`. `test_every_browser_file_is_pinned` went red: an extra item, `tests/test_board_browser.py`.

Each was put back with Edit and rerun green.

**Docs brought in line**
- `docs/CONTRIBUTING.md`: the browser paragraph now says `SDLC_BROWSER=required` makes a missing Chromium fail. The remote-gate paragraph says shard 1 alone installs Chromium and holds `BROWSER_FILES`.
- `gate.yml`'s header comment, the `remote_gate.py` module docstring (a 653 paragraph), the `test_board_browser.py` docstring and the `browser` marker text in `pyproject.toml` are updated too.
- The existing install-timeout test (600) still passes.

**What you need to do at the landing:** this change's own remote gates will fall back to local until the mirror's `main` holds this `gate.yml`. `check_workflow()` sees that the two copies differ, and so do the gates of every open worktree that still holds the old file.

No `plan.md`, and nothing left in `notes.md`.

- PERSON: after landing, copy this `gate.yml` to the gate mirror's `main` (CONTRIBUTING.md, *The round gate off this machine*), then run `./check.sh --remote` by hand from the base branch to prove the remote gate runs with the pin, the maintainer
- DECISION: [default: scope] Leave `check.yml`'s Linux job without `SDLC_BROWSER: required` in this change? The Approach doesn't include it. Going ahead without it unless told otherwise.
  - OPTION: leave it out — the change stays within its Approach and `check.yml`'s review; a failed install there already fails its own step, so only a launch that breaks some other way skips quietly
  - OPTION: add it — one line, closes the same quiet skip in CI and makes CONTRIBUTING's "they always run there" strictly true
  - WHY: the intent left it as an open question, not part of the Approach
- DECISION: [default: scope] Leave out a starting weight for the ~20 s install on shard 1? Going ahead without it unless told otherwise.
  - OPTION: leave it out — `split()` knows only test seconds, and adding a guessed constant is configuration nobody measured
  - OPTION: add ~20 s to shard 1's starting load — better balance, since shard 1 also runs ruff; one more number to keep true
  - WHY: the Approach doesn't ask for it, and the measured times will show whether shard 1 is the slow one

## Evidence

`uv run --group dev pytest -q tests/test_board_browser.py::test_a_missing_browser_fails_where_it_is_required tests/test_remote_gate.py -k "browser or shard_one or chromium"` before the code: 6 failed (missing names, a KeyError on `SDLC_BROWSER`, no `playwright install` step). `uv run --group dev pytest -q -n 4 tests/test_remote_gate.py tests/test_board_browser.py tests/test_ci.py`: 153 passed, run twice: after the code, and after the breaks were reverted and `ruff format` reformatted one file. `SDLC_BROWSER=required uv run --group dev pytest -q tests/test_board_browser.py -k drawer_holds_focus`: 1 passed, so a real browser test still runs under `required` where Chromium is installed. `uv run --group dev ruff check tests/` and `ruff format --check tests/`: clean. Each break's named rerun is listed above. `factory.py check 653`, the last command run: green, ending at `claude plugin validate` with "Validation passed".
