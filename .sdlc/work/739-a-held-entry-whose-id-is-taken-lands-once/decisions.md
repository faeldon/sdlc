# Decisions

- [x] R1 (person, direction): R13's checks.md section must match its phrases across line breaks (grep the file whole, with its whitespace a class), and its check on skills/close/pull-request.md must look for wording this change adds: the word 'finished' is already in that file, so that check can't fail.
- [x] D1 (builder round 1, default): Record an id the text match took as given too, so later reruns and `next-entry` hold it? Going ahead with recording it. → decided: the assumed default, confirmed when landing
  - OPTION: record it — a later rerun on this clone keeps the id even if the entry's text changes; one more record
  - OPTION: record only ids this run picked — matches "given" literally; a rerun leans on the text match again
  - WHY: the spec defines `fresh` as "the part this run gave that no record held", and the taken id is one no record held
  - REASON: spec
- [x] D2 (builder round 1, default): What R6's refusal tells the person to do. Going ahead with "give the held entry a new id from `next-entry`, ship again, then close again". → decided: the assumed default, confirmed when landing
  - OPTION: new id, ship, close — the record is keyed by the old id, so it stops applying and nothing else is needed
  - OPTION: retire the other entry — works only when the other entry is the person's own to retire
  - WHY: the spec names the refusal but not the way on, and a new held id is the step that always works
  - REASON: spec
