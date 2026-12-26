I built all three tests and, because the intent allows it, removed one of the two skips in `_Run.once()`. The full check ran again unpiped and passed (exit 0), and nothing has been edited since. It ran past the shell's 900s limit and finished in the background. All edits are uncommitted. The change touches a sensitive path (`scripts/register_github.py`), so every reviewer runs.

**Slices built**
1. **The star run** (`tests/test_pull_request.py`): `test_prose_with_no_pair_is_sent_as_it_is` now includes `"Fix:\n" + "* " * 40 + "x"`. Python can't stop a regex from inside the process running it, so every case now runs `Tracker.defused()` in a child Python that is killed after 30s, which fails the case instead of hanging the gate. Before writing it I timed the broken pattern: it grows about fourfold per two stars, as the nit says.
2. **The lagging listing** (`tests/conftest.py`, `tests/test_register_github.py`): the fake `gh` gets a `FAKE_GH_LAG` setting. While it is set, `issue list` keeps showing the issues as they were at the first listing. `test_a_lagging_listing_reruns_no_landed_write[filing|retirement]` stops the run after each write in turn, then reruns it with the listing still lagging. The rerun must not resend any write that landed before the stop.
3. **The digest** (`tests/test_train.py`): `_ready()` gets `reported=False`, which builds the round but writes no report, snapshot or reviews; `_reviewed()` is split out of it. `test_a_remote_round_gate_taken_before_the_report_runs_land_rest` runs `round_remote` through `cmd_check` before `round-1.md` exists, then the snapshot takes that run as the round's gate. The report and reviews are written after, and then the train lands the change. The test asserts:
   - the train's `gate` step names `rest`;
   - the landing gate's record says `Scope: land_rest`;
   - `land_rest` was told the same paths as the round check, with nothing under `.sdlc/work/`;
   - their digest equals the round's `Changed:`.
4. **The skip removed** (`scripts/register_github.py`): `_Run.once()` loses its `sending` skip, its `landed` parameter and the three `landed()` readers. The module docstring now says what a rerun does with a write left `sending`.

**Proof each test can fail** (each break was put back with Edit and the test rerun green)
- **Approach 1:** I broke each side on its own. When the landing's list in `train.land_rest_for()` takes in the change folder, the new train test goes red on `gate.get("rest") == rest`. When the round's list in `factory._round_command()` takes it in, the same assertion goes red. A folder-blind `_changed_with_fork()` also makes the test fail, but at the landing itself, further from the digest.
- **Approach 2:** turning off the `done` skip turns both lagging-listing cases red on the "nothing resent" assertion. The two existing `reruns_once` tests stay green with it off, as the intent said. The `sending` skip could not be made to matter: I made its branch raise whenever `landed()` found anything and ran 1561 tests across every file that drives the register on issues, and it never fired. Its `landed()` reads the same view `plan()` read, and each caller has already returned when that view shows the write. Removing it leaves the full register file green (38 passed).
- **Approach 3:** putting `*` back into `[-+]` makes the star case fail with "defused() took over 30s"; the other 23 cases still pass.

**Named tests run:** star-run test 24 passed; register rerun tests 4 passed, and all of `tests/test_register_github.py` 38 passed; new digest test 1 passed. Ruff check is clean on the five changed files, and the full `factory.py check 587` passed.

**`plan.md`:** written before the code, with nothing changed afterwards.

**`notes.md`:** one open item. `_post_once()`, which posts triage's verdict comments, has its own `sending` skip that reads separately from `plan()`'s view. I didn't examine it.

**Docs:** no list or count changed. No doc restates the skips or the fake `gh`'s settings.

- DECISION: [default: spec] Remove `_Run.once()`'s `sending` skip and keep its `done` skip? Going ahead with that unless told otherwise.
  - OPTION: remove `sending`, keep `done` — the lagging-listing test fails without `done`; nothing in the suite ever reaches `sending`, because it reads the view each caller already checked; the cost is a touch on a sensitive file
  - OPTION: keep both — no change to `register_github.py`, but a branch stays that no test can make matter
  - OPTION: remove both — not safe: a lagging listing then resends every write that landed before the stop
  - WHY: the intent says a skip that can't be made to fail goes; `done` can, `sending` can't
- FINDING: while GitHub's listing lags, a rerun resends the stopped write itself (an issue opened or a comment posted whose answer was lost), and this was so before this change too: nothing on record says `done` and the listing can't show it. Writes before the stop are never resent. "Nothing filed twice" holds for those, and for the stopped write only once the listing has caught up.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_pull_request.py -k test_prose_with_no_pair_is_sent_as_it_is
$ uv run --group dev pytest -q tests/test_register_github.py -k "lagging_listing or reruns_once"
$ uv run --group dev pytest -q tests/test_register_github.py
$ uv run --group dev pytest -q tests/test_train.py -k "test_a_remote_round_gate_taken_before_the_report_runs_land_rest"
$ uv run --group dev ruff check scripts/register_github.py tests/conftest.py tests/test_register_github.py tests/test_pull_request.py tests/test_train.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 587
```
