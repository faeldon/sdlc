# Decisions

- [x] D1 (builder round 1, default): The board's gate rule also applies to a finished track (a decision at `test`, or `handback`). With no round known, or no vouched `PASS` for the last round, its gate shows `gate –` rather than a tick. Going ahead with this unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: apply it to every build track — the tick is never shown without its record; a finished run with a missing record shows `gate –`
  - OPTION: only the round under way — finished tracks stay all done; a finished run with no gate record still shows a green tick
  - WHY: the intent says an unvouched gate never reads green, and a finished run's last round passed its gate, so a vouched record should be there.
  - REASON: spec
