VERDICT: PASS

## Notes

The `checks.md` section is "The docs name the issue register's history" (R21). I read it and did not run it. I expect it to pass, because every phrase it greps for is in the docs as they stand:
- In `docs/REFERENCE.md`: `**Where the register was.**`, `window splits into spans`, the `switched` line, `reads the drops back from their closed GitHub issues`, the `<!-- sdlc:dropped reached=<stage> proposed=<I ids or -> -->` line, `` `Sdlc-Seeds: <ids>` line `` and `beside `Sdlc-Counted``.
- In `AGENTS.md`: `reads a drop made through a pull request back from its closed issue` and `drops through a pull request back from their issues`.

To check this I grepped each phrase one by one against whitespace-normalised text, not the check's own command. All nine were found.

I did not run the whole suite or `check.sh`. The gate record `build/round-1.gate.md` shows PASS (`./check.sh --round --remote`, exit 0) for this build.

I did not run the spec's three person checks: a real register on issues, a signed-out `gh`, and a drop through a pull request. They need a live GitHub account.

## Evidence

**End-to-end path.** The spec names `uv run --quiet --script scripts/sdlc.py retro` in this repo, which has a file register and local landing. It exited normally with JSON on stdout and an empty stderr. It took longer than 7 minutes because it walks this repo's whole history.
- The `register` block had one `file` span (2026-12-24 to 2026-12-26) and `switched: null`.
- `register.unmeasured` was `{}`.
- `register.filed` was bug 7, idea 46, nit 21.
- `register.retired` was idea (superseded 5, duplicate 1) and nit (duplicate 2).
- `bugs` came out as before, with `retired: {}` and `triaged: {}` because no `Sdlc-Retired` or `Sdlc-Triaged` trailers exist here.
- The report has no GitHub-related line, as R2 asks.
- I did not separately watch for `gh` calls on this run. R2's own test covers that.

**Targeted tests.** I ran a keyword-selected subset of `tests/test_retro.py`, `tests/test_bugs.py`, `tests/test_register_github.py` and `tests/test_archive.py` with `-n $SDLC_CPUS`. The keywords were issue, switch, drop, seed, unreadable, pipeline, hosts, history and read-only. The subset covers the new behaviour: span switching, issue-history figures, drops through a pull request, `Sdlc-Seeds`, an unreadable GitHub, the `pipeline_counts` memo and the hosts' offline reading. All 158 passed, with no failures.
