# Decisions

- [x] D1 (builder round 1, default): Use the existing `UNRUN_FORGED` wording for a vouched `runs/unrun` that is now missing, as the intent says. Going ahead unless told otherwise. → superseded by D2
  - OPTION: reuse `UNRUN_FORGED` — matches the intent's Outcome and keeps one message; "remove it" reads oddly for a file that's already gone
  - OPTION: a separate message for the missing file — can say how to restore it; one more string to keep in step with `factory_records.py`
  - WHY: the intent names `UNRUN_FORGED` for this case
- [x] D2 (ux round 1, default): Give a vouched `runs/unrun` that was later edited or removed its own message: the stop is still a forged-record stop, and the way out it names is to restore the last version the script wrote. → decided: the assumed default, confirmed when landing
  - OPTION: a message that says to restore it — names the one action that clears the stop; one more string to keep in step with `factory_records.py`
  - OPTION: reuse `UNRUN_FORGED` as it is — one string; following it never clears the stop
  - OPTION: let removal clear the stop — the old message stays true; reopens the deleted-note hole the intent closes
  - WHY: the intent asks for a missing note to stop as an edited one does. That doesn't require telling the person to do the thing that keeps the run stopped.
- [x] D3 (behaviour round 1, finding): The intent's Outcome says an unrun reply shows as unrun in "the board's and `status`'s round counts", but `status` shows no round counts. `card_reading()` is called only from `scripts/board.py:473`, so this change shows unrun on the board alone. No code change is needed, but that part of the intent's premise doesn't hold. → decided: seen
