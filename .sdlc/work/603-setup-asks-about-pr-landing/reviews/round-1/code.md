VERDICT: PASS

## Notes

- Requirements R1–R7 each have code and a named test. R8–R12 are prose and docs, covered by the `checks.md` sections, which I did not run.
- The round gate (`build/round-1.gate.md`) is green. I read its record and did not rerun it.
- `land_unchosen()` is a single file read shared by `readiness` and `setup_nudge()`. It reads the file as written, not through `load_config()`, where an unset `land` already reads as `"local"`.
- `land_advice()` follows the three-valued rule. A capped count with fewer than two authors comes out undetermined, so it can only push the result towards `pr`.
- `land_facts()` only reads. It covers the cases the spec names: a branch GitHub doesn't have, an empty repo, a 403 or 404 on classic protection, and a ruleset `pull_request` rule.
- `_base_line()` now tells an empty `ls-remote` apart from a branch that is behind, and says to push it first.
- NIT: scripts/trackers/github.py:~455: `_requires_pr` reads `reviews is not None` as "reviews required". That is right only if `_read` returns None on every non-200 reply. I checked this from the tests passing, not from `_read` itself. {tests S low}

Tests run: none myself. My conclusions rest on the green gate record and on reading the diff.
