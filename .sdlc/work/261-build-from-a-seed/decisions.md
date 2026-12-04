# Decisions

- [x] D1 (builder round 1, default): Have the seed question say the yes starts a build, by adding `, and run the factory on it: the builder plans and builds it` before the run clauses. Going ahead with it unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: add the clause — the question says a build starts; it is one clause more than R4 lists
  - OPTION: R4's clauses only — matches the spec word for word; nothing in the question says a build starts
  - WHY: the yes starts the builder, and `build_question()` says so in its own opening
- [x] D2 (builder round 1, default): Let `seed` write `.sdlc/reports/.gitignore` on a host's first use. It's the one file outside the seed folder, and the R1 test allows it by name. Going ahead with it unless told otherwise. → settled by the approver: The spec's assumptions say `_reports()` writes `.sdlc/reports/.gitignore`, the same file autopilot and shots already write. The R1 test allows it by name.
  - OPTION: keep `_reports()`'s `.gitignore` — the spec's own assumption names it; it's the same file autopilot and shots write
  - OPTION: a `.gitignore` inside each seed folder — R1 holds literally; a second way of ignoring the reports folder
  - WHY: the spec's assumptions say `_reports()` writes it
