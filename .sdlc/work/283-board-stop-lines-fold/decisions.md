# Decisions

- [x] D1 (builder round 1, default): With a single stopped-early reason, draw one grey line in full and no fold (the intent's open question). Going ahead with that unless told otherwise. → settled by the approver: The intent's Outcome folds only "when more than one" stopped-early reason. The code draws one neutral `state` line for a single reason and folds several, and the ux and behaviour reviewers both judge that sensible.
  - OPTION: one line, no fold — the reason is readable at a glance; a fold holding one item hides it for nothing
  - OPTION: always fold — the same shape whatever the count; one extra click to read a single reason
  - WHY: the intent's Outcome folds "when more than one"
- [x] D2 (builder round 1, default): Draw the `needs you:` line's `fix: <problem>` needs as one `fix its N problems` on the board page, leaving `needs_of()` and `status` unchanged. Going ahead unless told otherwise. → settled by the approver: The intent's Constraints keep `needs_of()` unchanged but not how the page draws it, and its Outcome asks for "one line naming how many". The page counts `fix: <problem>` needs as `fix its N problems`, with `needs_of()` and `status` untouched, and the code and behaviour reviewers confirmed it.
  - OPTION: count them on the page — the long text isn't repeated in red; the full text is one click away in the fold
  - OPTION: keep the needs line as `needs_of()` words it — no page rewording; each problem shows twice, in full and in red, which is the noise this change set out to stop
  - WHY: the Outcome's "one line naming how many"; the constraint keeps `needs_of()` unchanged, not the page's drawing of it
