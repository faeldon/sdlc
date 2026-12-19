# Decisions

- [x] D1 (builder round 1, default): Leave the agent's per-command wrapper (`command-run`) out of this change, the intent's open question. Going ahead with leaving it unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: leave it — `command-run` sets no timeout of its own, so only the Bash tool's own timeout ends it; this change stays the four call sites the intent names
  - OPTION: give it the same process-group start — it would end its tree if the harness kills only the wrapper, but it changes how every agent command is started, which no test here covers
  - WHY: the intent's Outcome names only the four commands that run under a timeout of their own, and `command-run` has none
  - REASON: scope
