- KEPT: code: C1: plugins/factory/scripts/landing.py:384: `read_nit_proposal()` accepts any text before the first `: ` as a path, so a `path:line`, a bare sentence, "a and b" or "path (note)" is filed as a `[nit]` whose `Paths:` matches no file
- KEPT: behaviour: C2: plugins/factory/scripts/landing.py:382: a `→ nit:` with no path but a colon in its title is filed with a bogus path instead of being carried as a seed (R2); treat a "path" containing whitespace as no path and add that test case

## Notes

- **What I ran:** I applied copies of `NIT_PROPOSAL_WEIGHT_RE` and `NIT_PROPOSAL_RE` to C1's four examples and C2's one. Each split into a single "path" and a title: `README.md:12`, `Stale comment`, `README.md and docs/a.md`, `README.md (the intro)` and `Tidy the log`. I read `nit_unfiled()`, which checks only that the path list isn't empty, so all five would be filed. I also read `nit_touches()` and `offered_nits()`, neither of which would match these strings to the file meant.
- **One fix covers both:** C2 is the no-path case of C1.
- **Whitespace alone is not enough:** `README.md:12` has no whitespace, so C2's rule would still let it through. The fix also needs to strip a trailing `:<line>` from a path, or refuse it and carry the note as a seed.
- **Spec design:** it says to split paths with the bug proposal's rule, and the build did that. R2 ("no path" is carried as a seed) and the intent ("never filed with none") still aren't met for these inputs.
- **C1's text:** it ends at "Fix:" with nothing after it, so it proposes no fix of its own.
- **Gate:** `build/round-1.gate.md` opens with `GATE: PASS`, but the part of its attempt 1 that I saw says `Verdict: FAIL`. I didn't read later attempts. I ran no gate or tests.
