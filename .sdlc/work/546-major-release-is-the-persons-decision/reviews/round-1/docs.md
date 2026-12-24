VERDICT: PASS

- PREEXISTING: [context] docs/REFERENCE.md:1027: it says `sdlc.py ship` deletes a fixed bug's register entry with the fix. Ship edits nothing in the register and only reports "close retires bug …"; `/sdlc:close` deletes the entry in the `Close` commit, as REFERENCE.md:976-982 already says. The edit is to replace "`sdlc.py ship` deletes it with the fix, and `/sdlc:close` writes" with "`/sdlc:close` deletes it in the `Close` commit and writes".

## Notes

I found no line in `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` that this diff makes false, and no stale path lines were named.

Done well:
- REFERENCE.md's *Releases* now gives the new table, the rule that a person names any major version, how an old `impact: major` is read, and what `next_major` prints. That matches `next_version()`, `release_due()`, `release_notes()` and `next_major()` in the diff.
- The *Templates* section says an override of `direction.md` must keep the `## Next major release` heading, which the new `TEMPLATE_READS` entry enforces.
- CONTRIBUTING.md's tracker `vocabulary` now covers the old impact name, and README.md no longer offers `major` as an impact.

Two older lines still hold, so I raised neither. REFERENCE.md:3140 says which spec items are counted as requirements, and the change to indented `R<n>` lines only affects wrapped text inside an item. REFERENCE.md:1026 says `status` leaves a bug out "while the change is open", which still covers a shipped, unclosed change.

What I read:
- The change folder's `intent.md`, `spec.md` and `plan.md`.
- `git status` and `git diff --stat`.
- The diff of every changed Markdown file, `.sdlc/setup.json` and the changed scripts. I did not read the test diffs.
- The relevant sections and search hits in the four named docs, not each file end to end. `AGENTS.md` came with my instructions.
- Part of `cmd_ship()` in `scripts/sdlc.py`, to check the line above.
