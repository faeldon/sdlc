VERDICT: PASS

The change does what the intent's Outcome says. The refusal, the per-check links, the new tests and the docs paragraph are all in place. The change has no `spec.md` or `checks.md`, and it is Tier 1. I used the intent's Approach and Outcome as the spec.

## Notes
- `checks.md`: none exists, so there was nothing to read.
- I ran no suite. The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, Scope: round), and I rely on that for the suite's result.
- `decisions.md`: none exists, so no decision is open.
- Nothing could not run.

## Evidence
- **Diff.** `git diff` shows `train._train_begin()` now calls the new `agent_refusal(by)` right after `by_refusal()`.
  - It refuses `--by person` and `--by auto` when `AGENT_SESSION_ENV` is set, whatever `--way` says.
  - It runs before the base is pulled or any state is written.
  - `--by autopilot` is still `by_refusal()`'s alone.
  - `way_refusal()`'s own check for the variable is removed, and its docstring and the REFERENCE and README sentences were updated to match.
- **Links.** The GitHub tracker's `proposal()` gains `check_links`.
  - It reads a check run's `detailsUrl` or a commit status's `targetUrl`, from the first failing entry of that name.
  - `safe_link()` keeps only an `https://` address of at most 500 characters with no whitespace or control character.
  - `closing.pr_check_links()` reports the links only while the head is the commit close pushed.
  - `landing._pr_red_attempt()` writes a check's own link, else `<pr url>/checks`, and re-checks the address with its own copy `_safe_link()`.
  - `check_runs`, `pr_checks` and `pr_gate` keep their shape.
- **Docs.** REFERENCE gains the "Guarding the gate" paragraph. It tells a host to pin each check to its reporting app and to list `.github/workflows/` under `[review] sensitive`, and says the plugin checks neither. CONTRIBUTING's `proposal()` entry names the new field.
- **Tests.** I ran `pytest tests/test_land_pr.py tests/test_land_direct_train.py -k "refus or agent or unknown or red or link or killed"` with `-n 2`: 54 passed. I ran `tests/test_archive.py -k link`: 9 passed.
  - The kill-between-the-red's-two-writes test exists at `tests/test_land_pr.py:1490`.
  - I did not read the test bodies line by line, only the names and the pass result.
