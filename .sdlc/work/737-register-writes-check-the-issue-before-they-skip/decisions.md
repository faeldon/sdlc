# Decisions

- [x] D1 (builder round 1, default): Should a copy with the same text, on an idea's or a bug's own issue other than the retired one's, have that issue unlabelled and closed too? Going ahead with yes. → decided: the assumed default, confirmed when landing
  - OPTION: close it as the retired entry's own is — no open seed issue is left holding only a retired comment; it is one more write the spec doesn't name
  - OPTION: mark the comment alone — the narrowest reading of R6; the issue stays open with a seed label and nothing in it
  - WHY: R6 clears the entry, and an open seed issue with nothing in it is what a stop leaves behind
  - REASON: spec
- [x] D2 (builder round 1, default): Should a rename's rerun need this edit's `file:` key on record in both of `plan()`'s cases, not only the first? Going ahead with yes. → decided: the assumed default, confirmed when landing
  - OPTION: need it in both — no fresh filing of an id ever turns into a rename; a stop always records that key before any write, so no rerun is missed
  - OPTION: need it only in the first, as the spec words it — any copy holding this text renames, even on a filing never sent before
  - WHY: only a stopped run's own filing should be renamed, and the key is always recorded before the post
  - REASON: spec
