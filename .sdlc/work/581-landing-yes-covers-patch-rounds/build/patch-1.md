AGENTS.md now fits on this tree and should fit stacked on main. The gate passed on this tree (remote run 51900678907, exit 0), with nothing edited after it. I couldn't run git this round, so I checked the stacked result by merging with `diff3` against main's AGENTS.md as it is on disk, not against a fresh stacked tip.

## What went wrong
Main has rewritten AGENTS.md's factory and Autopilot blocks since 581's base, and no line of either matches the base any more. 581's sentence sat inside the Autopilot block, next to `NO_PATCH_AUTOPILOT`, so stacking it on main meant a conflict. The train's resolver settled that conflict with a line past 100 columns, line 345 at the stacked tip.

## What I changed, all in AGENTS.md
- **The Autopilot block** is back to the base text, so no 581 edit touches it.
- **The 581 sentence** is now a block of its own, between *Landing through a pull request* and *Dropping*:
  `**A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or new terms.`
  It is exactly 100 columns. It still says what R18 asks: in place, the fourth-round cap, and the halts. Main kept the lines on both sides unchanged, so it merges without a conflict.
- **The *skills' cases* block** is rewrapped, from 15 lines to 13. Main kept this block as it was, so the rewrap merges cleanly. The two lines it frees pay for the new block (the sentence and its blank line), so this tree's Architecture section stays at its 400-line limit.

I edited nothing else, and ran no git command.

## Checks
- **The cause:** the previous round's AGENTS.md, merged onto main's with `diff3`, conflicts in the Autopilot block (exit 1, one conflict).
- **This version, merged the same way:** no conflict and no line past 100 columns. Its longest Architecture block is 20 lines, and the section is 299 lines.
- **On this tree:** no line past 100 columns, the longest block is 30 lines (the limit), and the section is 400 lines (the limit).
- **Tests:** `tests/test_feature_map.py` and `tests/test_factory_docs.py`, 58 passed. `sdlc.py accept 581` passed.

## For your call
- **The new place departs from D6, which the approver settled.** D6 put the sentence in the Autopilot block. No edit there can merge cleanly onto main, so I used D6's third option, a block of its own. I'm raising this as a default below rather than changing D6 silently.
- **D7 is still open in the README.** Two README lines (244 and 246) still run past 100 columns. You marked D7 "seen at landing", and this round was scoped to AGENTS.md, so I didn't touch them.

`plan.md`'s AGENTS.md entry now says where the sentence sits and why.

- BUILT: R2: rewrapped 581's AGENTS.md edits so they merge onto main with no conflict and every line fits 100 columns: the Autopilot block is back to its base text, the 581 sentence is a one-line block of its own before *Dropping*, and the *skills' cases* block is rewrapped to keep the Architecture section at 400 lines.

- DECISION: [default] Move AGENTS.md's 581 sentence from the Autopilot block (D6) to a one-line block of its own between *Landing through a pull request* and *Dropping*, so it merges onto main without a conflict. Going ahead unless told otherwise.
  - OPTION: a block of its own before *Dropping* — merges clean with unchanged lines on both sides; the rule leaves the Autopilot block, which still says autopilot never patches
  - OPTION: keep it in the Autopilot block (D6) — beside the autopilot rule; main rewrote every line there, so it conflicts at every stacking, and the resolver decides how it wraps
  - WHY: R2 asks for a file that fits stacked on main, and only lines main left unchanged merge without the resolver

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_docs.py
$ uv run --quiet --script scripts/sdlc.py accept 581
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 581
```

The last command is the green gate (remote run 51900678907, exit 0). I ran the `diff3` merges in the session, but they aren't listed here because each one's exit was read inside a longer command.
