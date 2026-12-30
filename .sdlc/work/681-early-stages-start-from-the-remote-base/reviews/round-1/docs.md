VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:337: The new *Starting from the remote's base* paragraph leaves out a case the intent's Outcome and `closing.py` build in. In the plugin's own repo, a pull that would bring new `RUNNING_CODE` paths (`scripts/`, `guide/`, `templates/`, `hooks/`, `.claude-plugin/`, `plugins/factory/`) under the running process leaves the base unmoved. It reports `state: left` with a hand `command`. A host reader can't tell why `left` appears there, or that the base wasn't moved. Edit: after "and `new --base` naming another branch", add "and, in the plugin's own repo, a pull that would change code the running process loads, which it leaves to the printed hand command".

**Notes**
- NIT: docs/CONTRIBUTING.md: not edited. I found no mention of the pull and no stale line. A line under *When a change lands* would only be a pointer, so it is optional. {docs S low}
- NIT: plugins/factory/README.md:2076: "681:" is wedged mid-sentence, and the line is now very long. The sentence would read better with the number moved into parentheses or dropped. {docs S low}
- NIT: skills/ship/SKILL.md:71: The paragraph is dense. The new `pull` sentence is correct but hard to scan. {docs S low}
- Done well: AGENTS.md's count moves from ten to eleven in both places. The write-before-WAIT exception is named with its bounds (only forward, clean main, `--ff-only`, under the main lock). REFERENCE.md says the factory makes no network call of its own. The skills (`intent`, `ship`, `build`, `seed`, `land`) each say how to relay `pull`.
- Read: AGENTS.md, REFERENCE.md and the factory README diffs, and the skill diffs. I also read the intent and grepped `closing.py` for `pull_base`, `PULL_BASE_TIMEOUT` and `RUNNING_CODE`. The 30-second bound and the `left` state match the docs. I didn't read README.md in full, because the diff doesn't touch anything it covers.
- Unsure: I didn't confirm that `new` prints one line only for a non-`current` state, or how `sdlc.py` surfaces the `RUNNING_CODE` case. Reading `cmd_new` would settle it.
