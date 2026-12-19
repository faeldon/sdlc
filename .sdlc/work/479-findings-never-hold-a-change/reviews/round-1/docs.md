VERDICT: PASS

The docs match the diff. The `open finding` line the docs now mention is real: `board.html` pluralises it at about line 1055. No doc I read still says a finding puts a change in Needs you.

## Notes
- NIT: docs/REFERENCE.md:1033-1042: the edit left a very long line, "`status` reads the board's reading of a landing…", on the end of the rewrapped paragraph. It reads awkwardly but isn't wrong. {docs S low}
- NIT: docs/REFERENCE.md:2457-2466: the finding bullet now covers where a finding shows, who ticks it, and the landing. It is long, but it holds the rule once and README.md and the skills point to it. {docs S low}

Done well:
- The rule is said once in `REFERENCE.md`, with the factory README and the `build`, `land` and `decide` skills following it.
- The `land` skill's literal question gained the new clause, `its agents' findings read as shown`.
- The new `Findings to read:` and `Findings seen:` names are used the same way everywhere.
- The `needs_of()` and `decide_step()` docstrings were updated with the code.

Read: AGENTS.md, README.md and docs/CONTRIBUTING.md (grep for finding), the diffs of REFERENCE.md, the factory README, the `build` and `land` skills and `sdlc.py`, `decide/SKILL.md`, `board.html`, and `intent.md`.

Not checked: the `landing.py` implementation and the tests. I didn't confirm line by line that the code writes `seen at landing` and `Findings seen:` exactly as the docs word them.
