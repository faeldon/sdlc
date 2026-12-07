VERDICT: PASS

## Notes

**Read**
- Screenshots: `index-1280x800.png` and `index-390x844.png` from round 2.
- Change records: `intent.md`, `decisions.md`, `build/round-2.md` and `build/round-2.gate.md`. The gate passed `./check.sh` with exit 0; the lines it keeps don't show a test count.
- Code and text: the verdict helpers, the stop wording and the mend and reask prompts in `factory.py`; `land_verdict()` in `landing.py`; `prompts/mend.md`; the stop and mend passages in the build and land skills; and the two board fixtures' `stopped.md`.
- I found no earlier UX review for this change, so I reviewed all of it. D1 is answered ("add it here") and I treated it as settled.

**The person's path**
- A reply with no verdict or decision line now goes to mend, then reask, then ship by hand. Before, a rerun read the same file and stopped again.
- In the code, each step names what to do next. At landing, the final stop names `/sdlc:ship <NNN>`.
- The reask at landing is still a three-answer question that says it is a paid run.

**States the screenshots don't show**
- The longer stop sentence appears only in the card's drawer, and the landing stops only in terminal output. I judged both from the source and fixtures.
- The board cards look the same at both widths. At 390px, "Needs you" comes first, and card 006's `next:` line wraps readably with both commands visible.

**Smaller finding**
- The `mend` sentence in `WAYS_WHY` ("A reply lacked its ## Evidence, held answers that disagree, or no answer line the script reads") takes a second read. "or held no answer line the script reads" would be clearer. It doesn't mislead, so it isn't a required change.

**Done well**
- The mend prompt says which problem the script found: no line at all, or lines that disagree. For the missing case, it also says that a verdict or decision run into a sentence isn't read, which is the mistake the agent needs to avoid.
