VERDICT: PASS

No CHANGE items. The spec names no end-to-end command, so I ran the closest path: the change's own tests for the in-process fake `gh`.

- FINDING: The build record says the `real_gh` set collects to 18 items, not the 16 the spec's Verification gives. Parametrized cases account for the difference, and the tests and the set are right.

## Notes

- **`## No test renamed, merged or deleted`:** I expect it to pass. I ran its logic against the base, and it found no missing test names and no removed parametrize lines (the count was 0).
- **`## CONTRIBUTING says where the fake answers`:** I expect it to pass. `docs/CONTRIBUTING.md` contains `Tracker._gh`, `real_gh` and `REAL_GH_TESTS`, once each.
- **`## tests/remote_gate.py is unchanged`:** I expect it to pass. `git diff --quiet` against the base on that file exited 0.
- **Not run by me:** the spawn-profiler re-measure (the build record's `PERSON:` item). The intent's last Outcome bullet needs it, and it is a figure a person checks.
- **Gate:** I did not rerun it. Its record, `build/round-1.gate.md`, says `GATE: PASS` for `./check.sh --round --remote`.

## Evidence

I ran two things, both in the foreground at one worker.

- **`tests/test_fake_gh.py`:** all 11 tests passed. They cover the two transports answering alike, no `gh` process started, the stand-in answering only for the fixture's `gh`, a fault in the fake being an exit, threads sharing one state, hang knobs naming the marker, the stand-in's undo, the `real_gh` set pinned by name, and the tracker's `readiness()` going through `_gh`.
- **`tests/test_remote_gate.py`, four selected tests:** 6 passed. They were the in-process and shim answers matching, a gate run starting no `gh` process, `test_every_gh_call_names_github_com`, and the signal test.

I also checked the diff stat. The production edit is one line in `scripts/trackers/github.py`, the `readiness()` change. The other changes are in `tests/`, `pyproject.toml` and `docs/CONTRIBUTING.md`, which fits the spec's scope.
