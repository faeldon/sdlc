VERDICT: PASS

The change does what the intent says. I found nothing to send back.

- **Gate lines:** `check.sh:15`, `round-check.sh:34` and CI's Linux job (`check.yml:30`) all run `-n ... --dist worksteal`. The Windows job is untouched (`check.yml:42`, `-m portable`).
- **Docs and config:** `AGENTS.md`, `docs/CONTRIBUTING.md` and `retro.test_times` in `.sdlc/config.toml` quote the new flag.
- **Pinned tests:** the two command lines in `tests/test_round_tests.py` (`:1595` and `:1624`) expect `--dist worksteal`. They match the line `round-check.sh` runs.
- **Floor:** `pyproject.toml` has `pytest-xdist>=3.2`, and `uv.lock` records the same specifier, locked at 3.8.0.
- **Gate record:** I read `build/round-1.gate.md` as the gate's result and did not rerun the gate.

## Notes

- **checks.md, "CI's Linux job runs the suite with worksteal, and the Windows job is unchanged":** I expect it to pass. Both lines exist verbatim in `check.yml` at lines 30 and 42, with the same six-space indent.
- **checks.md, "The dev group needs an xdist with worksteal":** I expect it to pass. `pyproject.toml:17` has `"pytest-xdist>=3.2",` and `uv.lock:297` has `{ name = "pytest-xdist", specifier = ">=3.2" }`.
- **Timing outcome:** the intent's third outcome (before and after wall times) is recorded in `notes.md`, with the builder's reasons for not rerunning them. The rerun is an unticked `- [ ]` line, so ship will give it a disposition. It is not a CHANGE, because the 647 s and 616 s figures come from the intent itself.
- **Unrelated failures:** the builder's `notes.md` says two `tests/test_machine.py` cases fail inside a builder session because they read the session's `BASH_*_TIMEOUT_MS` variables. That is a leak in the test, not worksteal's doing, and it is already an unticked note. I did not rerun the suite.

## Evidence

$ grep -n "worksteal" check.sh round-check.sh .github/workflows/check.yml tests/test_round_tests.py AGENTS.md docs/CONTRIBUTING.md .sdlc/config.toml
$ grep -n xdist pyproject.toml uv.lock
$ git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || git merge-base HEAD main)..HEAD; ls .sdlc/work/387-xdist-worksteal .sdlc/work/387-xdist-worksteal/build
$ cat .sdlc/work/387-xdist-worksteal/notes.md; sed -n 20,35p round-check.sh; sed -n 1590,1600p tests/test_round_tests.py; grep -n "pytest" .github/workflows/check.yml
