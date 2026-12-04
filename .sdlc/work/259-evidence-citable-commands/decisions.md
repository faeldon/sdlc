# Decisions

- [x] D1 (builder round 1, default): Leave the behaviour reviewer's brief out of 259 and file its cited-but-never-run `cat` as its own bug. Going ahead with that unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: file separately — 259 stays the narrow `;` fix it was opened for; the behaviour reviewer's problem is a different one (citing a file it read with Read, not a chained command), and nothing about chains fails it, since a part counts as run for that role whatever the exit.
  - OPTION: take it in here as a third brief — one change instead of two; but its sentence and test would be about something else (only cite a command run in a shell), which is beyond this intent's Outcome.
  - WHY: the intent's Outcome names only the builder and resolver briefs, and the behaviour reviewer's failure is a different one.
