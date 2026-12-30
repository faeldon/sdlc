VERDICT: PASS

The one changed test skips cleanly offline when the register is on GitHub issues. I found no other test that reads this repo's live register. `findings_entries(ROOT / "templates")` reads a file, not GitHub.

## Notes
- This is a Tier 1 change, and no `checks.md` exists in the change folder. There were no acceptance checks to read.
- The diff beyond `tests/test_nits.py` is only the change's own `.sdlc/work/` records.
- The gate records are green: `round-1.gate.md` (round scope) and `land-1.gate.md`. I didn't run the gate or the full suite.
- A file register still gets the full assertions, because the skip applies only when `register_backend(ROOT)[0] == "issues"`. I didn't run that branch, since this repo's register is on issues.

## Evidence
The Approach says to prove the fix by running the test with `gh` off `PATH` and `GH_TOKEN` unset. I built a `PATH` holding only symlinks to `uv`, `git` and `python3`, plus `/usr/bin:/bin`. `command -v gh` found nothing on that `PATH`. I then ran `env -u GH_TOKEN -u GITHUB_TOKEN PATH=... uv run --group dev pytest tests/test_nits.py -q -rs`.

The result was 13 passed and 1 skipped. The skip was `test_this_repos_register_reads_clean`, with the reason "the register is on GitHub issues, which the suite never reads: inbox-commit's entry_problems() checks each entry as it is filed". The test made no `gh` call and didn't fail.

The workflow file is untouched, so it gains no token and keeps `permissions: contents: read`.
