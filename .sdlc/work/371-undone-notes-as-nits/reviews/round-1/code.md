VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/landing.py:384: `read_nit_proposal()` takes any text before the first `: ` as a path, so a `→ nit:` can be filed with a `Paths:` that matches no file. `README.md:12: Say the flag {docs S med}`, the reviewers' own `path:line:` shape, files `Paths: README.md:12`. `Stale comment: it names the old flag {docs S med}`, which has no path at all, files `Paths: Stale comment`. `README.md and docs/a.md: …` and `README.md (the intro): …` are filed as single paths too. I ran all four through `read_nit_proposal()` and `nit_unfiled()`, and each came back fileable. Such a nit is never offered by `offered_nits()` or found by `nits --touching`, and the no-path case breaks R2 and the intent's "never filed with none". Fix:
  - Strip each path's backticks and then a trailing `:<line>` or `:<a>-<b>` (as `LEAD_RE` does).
  - Treat a path that still holds whitespace as unreadable, so it is carried as a seed with "its paths and title don't read".
  - Add these shapes to the R1 and R2 parametrized tests.

## Notes

- NIT: plugins/factory/scripts/factory.py:10470: `nits_beyond()` reads only the spec draft for a Tier 2, but `NIT_SECTIONS` also retires ids on the intent Approach's `Nits taken in:` line. An id put there, against build S2, is neither named in the seed's question nor checked as free; reading both sections for a Tier 2 would close it {robustness S med}
- NIT: plugins/factory/scripts/factory.py:10043: `offered_nits()` offers a register nit that `sdlc.py nits` reports a problem with, so one with no `Cost:` or `Value:` reaches the prompt as `(None None, …)`; skip entries whose cost or value is outside the rubric {robustness S low}

**Done well:**
- An unfileable `→ nit:` becomes a seed that says why, so a note is not silently dropped or a landing refused.
- `drafts_taken()` is shared by `missing_nits()` and `nits_beyond()`, so there is one reading of the taken-in lines.
- The R4 test reads the held entry back through both `held_entries()` and `nit_entries()`.

**What I ran and read:**
- I ran one short Python call over `read_nit_proposal()` and `nit_unfiled()` with the four tails above. I ran no tests.
- I read the gate record, `build/round-1.gate.md`: attempt 2 passed with `Scope: round`. Attempt 1's one failure was a test tripping on this worktree's name, and the fix for it is sound.
