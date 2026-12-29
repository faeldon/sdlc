I'm writing the verdict now. The one production line is safe, and everything else is test harness or a one-line marker merge.

VERDICT: PASS

## Notes

Nothing came up at Critical, High or Medium. Almost all of this landing round's diff (`git diff f8b6c30e…HEAD`) is test harness and the change's own records. It has one production line, and the conflict this round resolved was in a single line of marker text in `pyproject.toml`.

**Trust boundaries the diff touches**
- **`scripts/trackers/github.py:716`**: `readiness()` now calls `self._gh("auth", "token")` instead of a bare `subprocess.run(["gh", "auth", "token"], capture_output=True)`.
  - `_gh` (lines 234–250) still runs `gh` with no shell, captures its output and reads only `returncode`, so the token reaches no log, error or return value.
  - The one new thing is `cwd=self.home`. `gh auth token` reads the user's gh config and `GH_HOST`, not anything in the repo, so a host repo can't redirect it.
  - Under STRIDE, I found no new spoofing, tampering, information leak or elevation of privilege.
- **`tests/fake_gh.py` `in_process_gh` and `tests/test_remote_gate.py` `_gate_gh`**: each answers in-process only when `shutil.which("gh")` resolves to the fixture's own script. For the gate, that lookup uses the call's own `PATH`. In every other case the call falls through to the original `_gh` / `Gate.gh`. So no test that used the fake before can now reach a real `gh` with the person's credentials, and a test reaches GitHub only where it already did.
- **`_STUB` built by `exec(compile(GH_STUB, …))`**: `GH_STUB` is a constant string in the module, not data from a file or the environment, so nothing can be injected.
- **`conftest.py:452`**: the PATH script loads `fake_gh.py` from a fixed path written with `!r`, so a path with quotes or spaces can't break out.
- **No new dependency.** The `pyproject.toml` change adds only the `real_gh` marker. The land resolution kept 670's reworded `real_processes` line and added 669's line after it, which I checked against `build/land-1.md`.
- **No secrets in the change's artifacts.** The fake's `auth token` answer is a literal string, and the gate record writes the home directory as `<home>`.

**Info**
- `readiness()`'s `auth token` call still has no timeout, as before, so a hanging `gh` there is no worse than it was. This isn't a security finding.

**What I checked and ran**
- I read the intent, the round-1 security review (PASS), `decisions.md` (D1 to D4 are all about the count of `real_gh` tests, none about security) and `build/land-1.md`.
- I read the diff of every non-record file: `scripts/`, `docs/CONTRIBUTING.md`, `pyproject.toml`, `tests/impact_gate.py`, and the files that only gained a `real_gh` mark.
- I read the dispatch code of both in-process stand-ins.
- `build/land-1.gate.md` shows the full gate, `./check.sh --remote`, passed with exit 0. I ran no tests.
