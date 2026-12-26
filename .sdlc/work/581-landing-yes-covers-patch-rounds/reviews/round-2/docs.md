VERDICT: PASS

Both kept docs changes from round 1 are fixed, and I found no new false lines in the docs.

- **AGENTS.md hook sentence:** The sentence is back, at lines 422-423. It names the `SessionStart` hook on `compact`, `prompts/orienting.md` printed whole, and `instruct --hook`. The new 581 patch-round sentence is also still there.
- **`plugins/factory/README.md` rewraps:** Both rewrapped passages now read as normal wrapped prose. These are the *Mechanism* train bullet at about line 237 and the put-back sentence at about line 297. Neither has the lost-line-break problem any more.
- **Rework's doc edits:** The README's `check` and `arbitrate` rows and the `<role>.build` and `verified.build` wording match the vouching fix.
- **Other docs:** I found no other doc that still says the landing never edits code. The remaining "never edits code" lines are about the retrospective and the agents, and they are still true.

## Notes
- NIT: docs/REFERENCE.md:~2805: the `ejections` and `bisections` rewrap leaves a one-word `` `bisections`, `` line {docs S low}
- NIT: plugins/factory/README.md:238-239 and 297-299: the rewrap left short ragged lines ("again as stacked while its `checks.md` is the", "amended into that commit (`Patched (patch-<k>): …`) when"). Reflowing them to about 100 columns would tidy the wrap {docs S low}

Done well: the README describes the new train behaviour consistently in the train, the step table and the ejection causes. AGENTS.md carries the autopilot carve-out in a single clause.

I read AGENTS.md, plugins/factory/README.md, README.md and the diff hunks in docs/REFERENCE.md. I ran only grep and `awk` checks on line lengths. I did not read docs/CONTRIBUTING.md for this round, because no rework change touched it.
