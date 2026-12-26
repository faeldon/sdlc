VERDICT: PASS

The change is mostly plugin and process text. The one screen it touches is the board, where it hides an unfilled `plan.md` from a factory build's card files (`shown_artifacts`). I judged that against the two screenshots, `board.py` and the spec's intent.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. Both show the board rendering normally. The "Needs you", "Stalled" and workflow-column states are all legible. At 390px the filter chips wrap, the cards stack in one column, and the task (reading a card and what it needs next) is still doable.
- **Paths read:** `scripts/board.py`. That covers the `shown_artifacts` call near line 594, the `unfilled` field it sets on each card, and the next-step wording near lines 1562–1574. I did not read the other changed paths: they are docs, agent prompts, tests and factory internals with no UI of their own.
- **States I couldn't see:** a factory Tier 2 card whose plan is a scaffold, and one with a filled plan. The screenshots are of a demo "drafts" repo and don't show either case. From the code, the card drops the unfilled `plan.md` from its files list, so the person isn't pointed at an empty file. A filled plan still appears.
- **Smaller finding:** for a stage-`plan` Tier 2 change the board still says "/sdlc:spec", and for a Tier 1 change "plan mode, then build it". Neither tells a person that a factory build's plan is now optional. This is only the next-step hint, so it doesn't mislead. It's worth a look if the spec meant the board to say so.
- **Done well:** the board gains no empty "plan" file or false "unfilled" flag on a factory card. Its next-step guidance is unchanged for hand builds, so the flow the change didn't touch stays as it was.
