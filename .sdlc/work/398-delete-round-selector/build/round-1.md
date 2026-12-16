The selector is deleted and a build round's gate is now the whole `./check.sh`. My full run of that gate on the finished build was **not green**: 2 of its tests failed (6,292 passed, 62 skipped, 2 failed, pytest 460.22 s). The failures look like a test-isolation problem in an untouched file, not something this change broke. Everything is left uncommitted.

**The failure.** The two cases `host0` and `host2` of `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` failed. The test reads `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the environment it runs in, and my builder session sets both (420000 and 900000), so it got 720000 and 1200000 where it expected 420000 and 900000. With both variables unset, all 3 of its cases pass. The factory's own gate should be green as long as it doesn't run with those variables set.

**What changed** (one slice):
- **Deleted:** `.sdlc/round-tests.py`, `.sdlc/round-corpus.py`, `.sdlc/round-corpus.json` and `tests/test_round_tests.py`.
- **`round-check.sh`:** now just a header calling it a stand-in to delete once no base branch names it, `set -euo pipefail`, a `cd` to its own folder and `exec ./check.sh`. It is still executable (100755).
- **`.sdlc/config.toml`:** `[commands]` holds `check` alone. `[review] sensitive` no longer lists `round-check.sh` or `.sdlc/round-tests.py`, and its comment is reworded and rewrapped; `check.sh` is still listed.
- **`.sdlc/SDLC.md`:** *The gate and the slow gate* now says a factory build round's gate is `./check.sh` in full, as the landing's, ship's and CI's are.
- **`tests/test_windows.py`:** the two deleted scripts are out of its script list.

**Tests:**
- **New:** `test_the_gate_itself_is_reviewed_in_depth` in `tests/test_factory_depth.py` takes over the check that `check.sh` is on `[review] sensitive`, which only the deleted test file held. I saw it fail with `check.sh` taken off the list, then pass once it was back.
- **Named run:** `tests/test_factory_depth.py`, `tests/test_windows.py` and `tests/test_defaults.py`: 455 passed. `sdlc.py drift` reports nothing to change, and I didn't run `sdlc.py record`.
- **Acceptance checks:** the outcomes only a revert could break are five checks in `checks.md`, all passing through `sdlc.py accept 398`.

**`plan.md`:** written for this Tier 1 change because it touches more than a couple of files. It covers the one slice, the test and rollback (plain `git revert`), and the build didn't depart from it.

**`notes.md`:**
- **Timing:** the round gate's seconds before (388: 602.3 s, 392: 647.4 s, 396: 415.0 s) and after (460.22 s of pytest in the full gate on this change).
- **This change's own gates:** they are still recorded as `Scope: round`, `Command: ./round-check.sh`, though each runs the whole gate.
- **Unticked:** delete `round-check.sh` in a change built after this one lands.
- **Unticked:** make the timeout test clear both variables (`monkeypatch.delenv`) before setting its own.

`tests/test_evidence_record.py`, `tests/fixtures/evidence-327-*` and `.sdlc/work/inbox.md` still mention the old selector's names. I left them alone: the first two only use those names as sample strings or recorded history, and the intent says not to edit the register.

- FINDING: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` fails its `host0` and `host2` cases when the suite runs inside a factory builder session, which sets `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`. Any builder's full `factory.py check` run will be red until the test clears both variables. It passes with them unset.
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_depth.py tests/test_windows.py tests/test_defaults.py
$ uv run --quiet --script scripts/sdlc.py drift
$ uv run --quiet --script scripts/sdlc.py accept 398
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait
