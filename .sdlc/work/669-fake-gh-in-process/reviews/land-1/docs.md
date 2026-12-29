VERDICT: PASS

The one doc edit, `docs/CONTRIBUTING.md:89-91`, is accurate. I found nothing else the diff made false.

- It names `tests/fake_gh.py`, `REAL_GH_TESTS` and the `real_gh` marker. All three exist, and `test_the_real_gh_set_is_named` ties the marked tests to the set.
- The in-process answer behind `Tracker._gh`, and the script that stays on `PATH` for child processes, match the diff.
- The change to `scripts/trackers/github.py` moves `gh auth token` behind `_gh`. No doc names that call.
- `AGENTS.md`, `README.md` and `docs/REFERENCE.md` don't mention the fake `gh`. The remaining `conftest.py` mentions in CONTRIBUTING (lines 101–146, 265, 738) are about other things.

## Notes
- NIT: docs/CONTRIBUTING.md:91: "only one can be timed out" is unclear. It means a fake in the test's own process can't be timed out, so those tests need a real process. Rewording would help. {docs S low}
- Done well: the one sentence says what the fake is, where it lives and which tests opt out, and it points to the set's name instead of copying it.
- Read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` (by grep only), the diff of `docs/CONTRIBUTING.md`, `scripts/trackers/github.py` and `pyproject.toml`, `intent.md`, and the `tests/fake_gh.py` and `tests/test_fake_gh.py` references to `REAL_GH_TESTS`.
