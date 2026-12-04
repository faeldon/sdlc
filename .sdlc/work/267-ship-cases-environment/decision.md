DECISION: READY

**Why:** The gate is green on attempt 2. Attempt 1's only failure was a retro test, which the build fixed. All three reviewers pass, and each of the intent's three Outcome bullets maps to code and a test. The paid `factory.py cases 267` run is the person's check at the landing. It stands in for nothing the repo could test, because unit tests cover both the `in_place()` change and the new `environment` rule.

**Open items**
- NIT (code reviewer): `CASE_SCRIPT = "sdlc.py"` in `scripts/sdlc.py` matches any Bash command that contains the text, such as `which sdlc.py`. The risk is small.
- NIT (code reviewer): the `chmod 0o600` trick in `tests/test_update.py:377` denies nothing when the tests run as root, so the test would pass there anyway.

**Decisions to confirm**
- SETTLED: D1: The code reviewer and `plan.md`'s traces section found the faults in `in_place()`, the label rule and the fixture, none of which the setup script can reach, and the Outcome only asks for failures that name a grader.
- SETTLED: D2: `test_an_unreadable_git_is_read_in_place` covers it, the code reviewer has no objection, and the choice only skips a network call that the sandbox would fail anyway.
- SETTLED: D3: The code reviewer confirmed the fixture plants a real bug and that the grader still keeps the commit behind the fix, and either accepted answer fixes the finding before any commit.

**For the person at ship**
- Look first at `_environment_run()` and `CASE_SCRIPT` in `scripts/sdlc.py`. Then look at `in_place()`, the `ship-open-finding` fixture and grader in `evals/`, and the `docs/CONTRIBUTING.md` edit on the cases.
- Run `factory.py cases 267`, a paid run of at most $5. Check that `ship` and `ship-open-finding` come back passed, or failed with a named grader, not `environment`.
- No published interface the person hasn't approved is touched.

- IMPACT: patch — the skills' cases now label failures correctly, and an unreadable `.git` no longer crashes the update check, so a host merely gets better behaviour.

- UNDONE: The cases' sandbox still has no working `/usr/bin/git` (xcrun's stub is refused the Command Line Tools): a case's scaffold can set neither the session's `PATH` nor the sandbox's read list, so every run depends on the session finding a git itself. Worth raising with the `plugin eval` harness, or worth a case-side remedy if it ever honours a workspace's settings `env`. → seed: Raise the cases sandbox's missing git with the plugin eval harness
