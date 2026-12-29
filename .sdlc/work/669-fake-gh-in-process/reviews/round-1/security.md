VERDICT: PASS

## Notes

The review found nothing at Critical, High or Medium. Almost all of this change is in the test harness. The one production line is safe.

**Trust boundaries the diff touches**
- **`scripts/trackers/github.py:716`**: `readiness()` now calls `self._gh("auth", "token")` instead of a bare `subprocess.run(["gh", "auth", "token"], capture_output=True)`.
  - The token still lands only in captured stdout, and only `returncode` is read, so it reaches no log, error or return value.
  - The list argv has no shell and no input. The one new thing is `cwd=self.home`. `gh auth token` reads the user's gh config and `GH_HOST`, not files in the repo, so a host repo can't redirect it or plant anything for it.
  - Under STRIDE, I found no new information leak (I), elevation of privilege (E) or tampering (T).
- **Test-only code** (`tests/fake_gh.py`, `tests/conftest.py`, `tests/test_remote_gate.py`):
  - The PATH script loads `fake_gh.py` from a fixed path, `FAKE_GH_PY` written with `!r`.
  - `_STUB` is built by `exec` of a constant string in the module, never from data.
  - State goes to files under `tmp_path`, saved through a temp file and a replace.
  - The fake's `auth token` answer is the literal `"token"`, so no real credential is in any fixture.
- **Offline guarantee**: `in_process_gh` and `_gate_gh` answer in-process only when `PATH` (for the gate, the call's own `PATH`) finds the fixture's own script. Otherwise they fall through to the original `_gh` / `Gate.gh`, so a test reaches a real `gh` only where it did before this change. No test that used the fake can now reach GitHub with the person's credentials.
- **No new dependency.** The `pyproject.toml` change adds only the `real_gh` pytest marker.

**Info**
- `_gh` gives no timeout to the `auth token` call, which is what the bare call did too, so a hanging `gh` at readiness is no worse than before. Not a security finding.

**What I checked and ran**
- I read the intent, the spec, `decisions.md` (D1 and D2 are the builder's findings, neither about security) and the diff of every modified and new file's security-relevant parts.
- I read `build/round-1.gate.md`: PASS, with `Scope: round` and exit 0.
- I ran `pytest tests/test_fake_gh.py -n 1` (`SDLC_CPUS`=1) in the foreground: 11 passed.
