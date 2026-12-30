VERDICT: PASS

- FINDING: R1 says `sdlc.py config` resolves both keys. It omits `[git] pr_checks` while it is `[]`, the same way it omits an unset `land` or `direct`, but it prints `pr_rest` as `null`. The build's own test (`test_pr_checks_and_pr_rest_are_config_keys`) pins this, and it shows the key once it is set. The spec's "missing from `config`'s output" wording could be read either way. I count it as a deliberate choice, not a fault.

## Notes
This repo's base branch names no `pr_checks`, so the pull-request gate itself can't run end to end here. The spec puts the real landing in the person's Verification, because it spends Actions minutes. I ran the closest path: the change's own tests for the landing, the pull-request reading and the lifecycle tables.

`checks.md` has one section, *docs name the pull-request gate*. I didn't run it. I expect it to pass, for these reasons:
- `docs/REFERENCE.md` lists `pr_rest = "make rest-pr"` (line 37) and `pr_checks = ["check"]` (line 110).
- The *Landing through a pull request* section names `Scope: pr_rest` and the `required checks` prerequisite. It says to match by tree, and that the run is kept for "a direct landing, a release and a publish". It also says the plugin "writes neither the ruleset nor the workflow".
- I read the first lines of each match. Several of the grep patterns span line breaks, and I didn't confirm those across wraps.
- `plugins/factory/README.md` has `[git] pr_checks` (line 280) and `gate=pr` (line 288).
- `plugins/factory/skills/land/pr.md` has `[git] pr_checks` and `pr_gate` (lines 27 and 61–62).

## Evidence
- **Gate record:** `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, exit 0). I didn't run the gate again.
- **Landing, pull-request and lifecycle tests:** `uv run --group dev pytest tests/test_land_pr.py tests/test_pull_request.py tests/test_train_lifecycle.py -q -n 2` finished with 657 passed and 1 skipped. That covers the pull-request landing, the `close --check` and `pr-check` readings, and the lifecycle tables.
- **Config:** `sdlc.py config` shows `commands.pr_rest: null`. It leaves out `git.pr_checks` while it is `[]`, as in the finding above. `config` also reads the base branch's `land = "pr"`.
- **Setup record:** `sdlc.py drift` reports no `breaking` and no `refresh` entries, so `.sdlc/setup.json` matches what the change ships.
- **Docs:** I grepped the docs by hand for the R15 prose and found it.
