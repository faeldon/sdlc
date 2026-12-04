# Notes

- [x] `decisions` matches a re-raise only by words, or by options and why. A builder that rewords → dropped: the spec chose this on purpose (R5, Alternatives rejected); revisit only if hosts show it, with new evidence.
  a decided question and changes its options still reaches the person (the spec's choice, R5);
  if that shows up in hosts, `builder.md` and the `again` part are where to press harder, never a
  match by meaning.
- [x] `direction_text()` puts `decided.again` (in `decided.md`) into every builder prompt that → dropped: it follows the spec as written and costs one extra refusal check.
  carries an answer asked again, so `_task()` also checks `decided.md` with `prompt_refusal()`
  then. Moving `again` into `common.md` would drop that extra check, but the spec names
  `decided.md`.
