DECISION: READY

**Why:** All eleven requirements are built. Each has a test or `checks.md` check that would fail without it. Round 1 is five `VERDICT: PASS` reviews, and the gate record reads `GATE: PASS`. The only findings are nits. They don't ask for a fix, and a failed lookup fails towards running the suite. There is no `notes.md` or `decisions.md`, so no ledger line is open.

**Open items:** none. The nits are below under *SHOWN*.

**Decisions to confirm:** none.

- SHOWN: This change lands the old way, through `land_remote`, because `pr_checks` and `pr_rest` are read from the base branch. The next pull-request landing is the first to use the new gate — so the person knows the saving starts after this landing.
- SHOWN: `tests/ci_skip.py` imports `tomllib` at the top, so it crashes on Python older than 3.11. CI's runner has 3.12. If it did crash, `continue-on-error` leaves the output unset and the suite runs, so it is never unsafe — an observation, not a change request.
- SHOWN: Three reviewer nits are not carried to `notes.md`:
  - The check-runs read takes one page of 100, so a head with more runs reads as "check missing" and runs the suite.
  - The `why` line could carry a newline followed by `::` from gh's stderr, which the runner would read as a workflow command. This is theoretical.
  - The `land_remote` paragraph in `docs/CONTRIBUTING.md` doesn't say it now gates direct landings only. Lines 83 and 153–160 already do.
- PERSON: This change's own merge to `main` is the first live run of the workflow. Look for `scope` printing `skip=true` that names the pull request and tree, `linux` and `windows` skipped, and `sdlc.py status` reading CI on `main` as `green`. If it prints `skip=false`, the line names the failed condition. Check that before trusting the rule. The person who lands it runs this.
- PERSON: After the next pull-request landing, `factory.py pr-check` should show `required checks: met`. The tip's gate record should say `Scope: pr_rest` with no `Remote:` line. The change should land `gate=pr`. The person runs this.
- PERSON: After a direct landing or `/sdlc:publish`, `linux` and `windows` should run in full on `main`. The person runs this.

**For the person at ship:**
- Start with `.github/workflows/check.yml`: the `scope` job, its job-level permissions, and the `if:` on `linux` and `windows`.
- Then read `tests/ci_skip.py`'s `decide()`.
- Then the config diff (`pr_checks`, `pr_rest`, and `tests/ci_skip.py` added to `[review] sensitive`).
- No published interface is touched, and no key or behaviour of the plugin changes.

- IMPACT: none — this is only this repo's own config and CI. No key, default, template or guide changes, so no host sees it.
