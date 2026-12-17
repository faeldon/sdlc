VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:2475: `UNRUN_FORGED` says "remove it, then rerun", but after this change removing a `runs/unrun` the ledger ever vouched for reads as `UNRUN_FORGED` again (`unrun_replies()`, line 2509). A person whose note was edited follows the message and gets the same stop on every rerun, and a person whose note is already gone is told to remove nothing. When `ever_vouched()` is true, for both the edited and the missing note, say to restore `runs/unrun` to the last version the script wrote and then rerun. Keep "remove it" only for a note the ledger never vouched for, and keep `factory_records.py`'s pinned copy (line 186) in step.

- DECISION: [default] (supersedes D1) Give a vouched `runs/unrun` that was later edited or removed its own message: the stop is still a forged-record stop, and the way out it names is to restore the last version the script wrote.
  - OPTION: a message that says to restore it — names the one action that clears the stop; one more string to keep in step with `factory_records.py`
  - OPTION: reuse `UNRUN_FORGED` as it is — one string; following it never clears the stop
  - OPTION: let removal clear the stop — the old message stays true; reopens the deleted-note hole the intent closes
  - WHY: the intent asks for a missing note to stop as an edited one does. That doesn't require telling the person to do the thing that keeps the run stopped.

## Notes

I read both screenshots (1280×800 and 390×844), `intent.md`, `decisions.md`, the builder's report, the build skill's Step 0, `scripts/board.html`'s round chips, `scripts/board.py`'s call, and the relevant parts of `factory_records.py`, `factory.py` and `holding.py`. I didn't run anything.

Neither screenshot shows an unrun reply, a forged-note problem or a still-waiting hold, so I judged those from the code. The existing board layout looks unaffected at both widths.

Smaller findings:
1. `scripts/factory_records.py:763`: a vouched note that was deleted returns `{}` with no problem, so the card shows the unrun reply as a plain PASS while `verdicts` stops on it. An edited note does show the problem, so the deleted one should too.
2. `scripts/board.html:464`: the chip's text is only the role name. "Unrun" is carried by the strike-through and a `title` tooltip, which a phone or a screen reader won't give. `code unrun` as the text would say it outright, the way a CHANGES chip already says `code 1`.
3. `plugins/factory/skills/build/SKILL.md:208`: on a still-waiting hold, rerunning `/sdlc-factory:build NNN` now asks nothing and waits, for up to about two hours. The report line could say how to stop waiting or build now instead, for someone who reran because they changed their mind.

What it does well: keeping the yes while a hold only still waits matches what the person agreed to ("build once these land"), and the skill reports `still held until <numbers> land, then its run starts`, which says both the state and what happens next.
