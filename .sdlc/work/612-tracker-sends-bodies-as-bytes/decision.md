DECISION: READY

**Why:** `_gh()` now sends the body to `gh` as exact UTF-8 bytes and decodes the output itself, so Windows no longer turns `\n` into `\r\n`. It returns the same `CompletedProcess` with `str` output, so no caller changed. All five reviewers passed. The gate record is green, and the module's `portable` mark covers the new test. There is no `decisions.md` and no `notes.md`, so nothing is left open.

**Open items:** none. The four nits are recorded in `findings.md` as minor or recorded, and none is a blocker.

**Decisions to confirm:** none.

- SHOWN: The Windows fix is only proven by CI's Windows job. The new test passes on macOS against the old code too, because text mode adds `\r` only on Windows. The builder showed it can fail by temporarily injecting the Windows behaviour. — the first Windows CI run is the real confirmation.
- SHOWN: The security reviewer's nit says the test lacks a `@pytest.mark.portable` decorator. The module-level `pytestmark = pytest.mark.portable` in `tests/test_windows.py` already covers it, as the code, test and behaviour reviewers confirmed. — the nit is a false alarm.
- SHOWN: `scripts/trackers/` is a `[review] sensitive` path, and all reviewers ran. — the person should know the diff touches a sensitive path.

**For the person at ship:** look first at `_gh()` and the new `_text()` helper in `scripts/trackers/github.py`. Then look at `test_the_github_tracker_sends_a_body_byte_for_byte` in `tests/test_windows.py`. The change touches no published interface. It is internal to the tracker, and every caller keeps the same return type.

- IMPACT: patch — a body synced from Windows now reaches GitHub byte for byte instead of gaining a `\r`. Nothing else changes for anyone.

There are no undone items to dispose of, and the diff touches no irreversible paths.
