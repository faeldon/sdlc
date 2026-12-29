VERDICT: PASS

I found no Critical or Required problems. I read `spec.md`, the gate record and the builder's report. I also read the diff to `scripts/trackers/github.py`, `tests/fake_gh.py`'s stand-in half (`stand_in`, `_loader`, `in_process_gh`), and the doc, `pyproject.toml` and `impact_gate.py` diffs. I did not read the `answer()` body line by line, the rewritten `tests/conftest.py`, or the tests (`tests/test_fake_gh.py`, `tests/test_remote_gate.py`, the three small test-file marks). My PASS rests on the gate record, the builder's per-requirement break-and-restore notes in `round-1.md`, and a read of the stand-in.

- **Correctness:**
  - R3 to R5 and R9 hold in `in_process_gh`.
  - It answers only when `shutil.which("gh")` resolves to the fixture's script. Otherwise it calls the module's own `_gh`, so a PATH with no `gh` still raises the `OSError`.
  - It converts arguments with `os.fsdecode(os.fspath(a))`, so a bad argument raises the same `TypeError` as `subprocess.run`.
  - It holds `_LOCK` around each in-process answer.
  - It patches `Tracker._gh` only while that function is still the module's own (`__globals__ is vars(mod)`). A test's own `_gh` is never overwritten, and a freshly loaded module is patched once.
  - `_loader` leaves the same module object in `_TRACKERS`.
- **R11:** `readiness()` now calls `self._gh("auth", "token")`. One behaviour difference: the call now runs in `self.home` where it had no `cwd` before, and `_gh` is the only place the tracker starts `gh`.
- **Gate:** `build/round-1.gate.md` says `GATE: PASS` for `./check.sh --round --remote`.
- **Contract:**
  - No core module changed.
  - `tests/remote_gate.py` has no diff (R16).
  - `tests/fake_gh.py` is in `REACHES_ALL` (R13).
  - Imports are standard library only, in keeping with the Windows invariant.
- **Cost:** one fake body serves both transports, so nothing is duplicated.

## Notes

- NIT: docs/CONTRIBUTING.md:89: "keep a real `gh` process: only one can be timed out" is a garbled clause. Reword it, for example "keep a real `gh` process, which is the only way to prove a timeout". {docs S low}
- NIT: .sdlc/work/669-fake-gh-in-process/spec.md: Verification says the `real_gh` set "collects to 16 items", but it collects to 18, as the builder noted. Fix the figure. {docs S low}
- Done well: the transports are compared at the `_gh` level. The builder's break-and-restore notes show each requirement's test failing when its code is removed. The fixture imports `fake_gh` inside itself, which handles `test_spawn_git.py`'s by-path load of `conftest.py`.
- I ran no tests. I rely on the gate record, which `factory.py` produced.
