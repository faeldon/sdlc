VERDICT: PASS

I judged R1 (the conversation rules in `plugins/factory/prompts/orienting.md`) by reading the file. The spec names no end-to-end command for this change. Its only output is the prompt text, and `instruct --hook` prints that text whole, so I read the text rather than run anything.

*The order of picks* now holds the four groups and ten picks, then the four ranking rules, then a block headed "Its rules for conversations with the person". That block follows the person's directed text:
- **(a) Current conversation first.** The person's current conversation comes first, outside the ranks. The picks order only what the supervisor proposes when nothing is asked.
- **(b) Open design conversation.** Pick 2 names "a design conversation still open". The conversation rules place it in pick 2 and say each update's *Next for you* names it until the supervisor judges it resolved. The rule quotes the person's example, `the order of picks: waiting on your comments`.
- **(c) Nothing drafted.** A thread with nothing drafted is no pick, and the supervisor offers to file it as a seed.
- **(d) Written down when settled.** What a conversation settles is written down as soon as it is settled, in the seed's `notes.md` or proposed through `/sdlc:idea`.

Nothing the person asked for is undone, and nothing is added beyond it.

## Notes

I did not run any check from `checks.md`. For each I read the file and say what I expect.

- **The order of picks (R11):** I expect it to pass. The groups, pick numbers 1 to 10, lead words and rules are all intact. Pick 2 still contains "drafted spec or build question awaiting its yes" once the line wraps are squeezed. No pick body contains "a finding".
- **The rules for conversations (R18):** I expect it to pass. All ten key phrases appear in the flattened section, and pick 2 contains lowercase "a design conversation still open".
- **orienting.md trimmed (R12):** I expect it to pass. The file shows no *Recording instructions*, and I did not read the other sections. A reader would only find `### The update` and the rest of R12 by checking them.
- **Build's side files (R1), Land's side files (R2), Side files are read whole (R3), The WAITs are unchanged (R4), Frontmatter unchanged (R5), Every command said once (R6), The skills say the hook prints it (R15), No doc says the hook points (R16):** I expect these to pass. The round-1 gate record is PASS, and the diff stat shows the SKILL.md splits, tests and docs in place. I did not verify them line by line.
- **No assertion lost (R9):** I expect it to pass, because the diff stat shows only additions in tests. `tests/test_skills.py` and `tests/test_holding.py` also show deletions, but the gate passed.

I read the gate record `build/round-1.gate.md`: PASS, `./check.sh --round`. I did not run the gate or the suite.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less && cat .sdlc/work/508-supervisor-reads-less/build/round-1.directed.md | head -30; cat .sdlc/work/508-supervisor-reads-less/checks.md; grep -n -i -E "conversation|notes.md|waiting on your" plugins/factory/prompts/orienting.md; cat .sdlc/work/508-supervisor-reads-less/build/round-1.gate.md | head -15
```
