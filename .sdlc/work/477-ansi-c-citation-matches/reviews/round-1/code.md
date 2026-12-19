VERDICT: PASS

I read the diff and the round gate record, and found nothing that needs rework. The gate (`./check.sh --round`) passed with exit 0. I ran no tests myself.

- DECISION: [default] Should a quoted non-breaking space stop matching a plain space? It already stands as D1 in `decisions.md` (the builder's open default), so I raise nothing new. Review is against its default of "part of its word".
  - OPTION: part of its word, as D1 assumes. The shell runs different words, so a citation that retyped the space as a plain one now fails, which is correct.
  - OPTION: keep reading it as a space inside quotes. Nothing that passes today fails, but two different commands would match.
  - WHY: the intent's constraint says nothing may pass unless the shell would run the same words.

## Notes
- Correctness: each outcome in the intent has code.
  - `$'…'` words are decoded by bash's ANSI-C rules and rewritten in one canonical form, so the escape and the character key alike, in either direction.
  - A quoted non-ASCII space stays part of its word.
  - Commands with no `$'` and no non-ASCII space take the old `str.split()` path, so their keys are unchanged.
  - An open quote falls back to `split()`.
  - A refusal shows each non-ASCII space as its escape (`_shown()`).
  - `_part_run` uses the same word reader as the whole-call key, so a command run as part of a longer one also matches.
- Tests cover the escape both ways, near misses (`\u00a0` vs `\u00a1`, `\\` vs `\x5c\x5c`), an unclosed `$'`, each quote kind, whole-call and part-run matches, the `CITED_UNSPLIT` refusal text, and the shown escape.
- NIT: tests/test_evidence_record.py:2300: the intent names `tests/test_evidence.py` but the new tests went into `test_evidence_record.py`, where the sibling evidence-key tests are. This is only a mismatch with the intent's wording. {tests S low}
- NIT: tests/test_evidence_record.py:2300: the new tests build their replies by hand. This change reads command text, not agent reply prose, so I don't count it a finding. Even so, a case copied from #474's real recorded call would pin the field shape. {tests S low}
