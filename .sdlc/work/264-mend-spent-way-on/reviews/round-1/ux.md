VERDICT: PASS

## Notes

I read both screenshots, `intent.md`, `FACTORY_STOP_NEEDS` and the `MENDING_WAYS` comment in `scripts/sdlc.py`, build's `SKILL.md` (the `reask` and `hand` text), and the 006 `runs/stopped.md` fixture. I did not read the spec's requirement text, the landing skill, the prompts or the tests. I did not open the 390px screenshot or the board's rendering code. The board's `reask` and `hand` cards, which are the change's states, don't appear in the screenshots. The 1280px board shows only 006's `mend` card, which this change reworded.

- **The task.** A stop whose mend is spent now has two ways on, in order. The first is `reask`: a rerun's existing question approves one fresh session per role. The second is `hand`: ship by hand. `rerun` is no longer named where it can't help, which is what the intent asks for. The WAIT is reused, so the person sees nothing new to learn.
- **The words.** The needs are `rerun to ask an agent afresh` for `reask` and `ship it by hand` for `hand`. They read as plain actions and stay distinct from `mend`'s `rerun to ask an agent again`. The fixture's stopped sentence says the cost and the choice in one line: a fresh session, or `/sdlc:ship 006`.
- **Smaller findings:**
  - On the 006 card, "stopped: rerun to ask an agent again" sits above "rerun … or /sdlc:ship 006". The two lines repeat each other, but each is clear, and the layout is unchanged from before this change.
  - Fresh sessions are paid runs. The question and preview name that cost, according to the skill text, so the person knows it before saying yes.
  - I couldn't see the board's `hand` card. Judging by `FACTORY_STOP_NEEDS`, "ship it by hand" names the single way on.
- **Done well.** The person approves each fresh session, and the run never takes one unasked. The dead-end `rerun` is replaced by a way that moves the run, and the board, `status` and `runs/stopped.md` all get their wording from the same table.
