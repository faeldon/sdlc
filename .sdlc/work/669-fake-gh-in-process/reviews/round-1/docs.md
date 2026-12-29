VERDICT: PASS

I read the diff, and the one doc it touches, `docs/CONTRIBUTING.md`, is accurate. It says the fake `gh` now lives in `tests/fake_gh.py`, answers in the test's own process behind `Tracker._gh`, and is still a script on `PATH` for child processes. It says the `real_gh` marker and `REAL_GH_TESTS` keep a real process for the tests that need one. I checked that `REAL_GH_TESTS` exists in `tests/fake_gh.py` and that `tests/test_fake_gh.py` pins it against the marks. I also checked that `pyproject.toml` registers the `real_gh` marker.

The `gh auth token` call in `scripts/trackers/github.py` now goes through `_gh`, so no doc line about it goes stale.

## Notes
- NIT: docs/CONTRIBUTING.md:91: "only one can be timed out" is terse. It could say that a timeout or a hang needs a real process. {docs S low}
- Done well: the doc change is a small edit in place. It names the file, the marker and the pinned set, and it doesn't repeat the code.
- Read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` (the changed passage and its `conftest.py` mentions) and `docs/REFERENCE.md` (matched against the diff). I also read the diff itself and `intent.md`. I found no other mention of the fake `gh` in the docs.
