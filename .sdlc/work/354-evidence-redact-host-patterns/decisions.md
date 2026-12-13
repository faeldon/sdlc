# Decisions

- [x] D1 (builder round 1, default): Redact only evidence records, not the filed replies that cite the same command? Going ahead with records only, as the Approach says. → decided: the assumed default, confirmed
  - OPTION: records only — matches the intent; a reply can be edited by hand, unlike the vouched record; a reply holding the pattern can still turn a host's check red until someone edits it
  - OPTION: also redact filed replies (through `_defused()` in `_placeholders()`, with `forbidden_lines()` naming the host's matches) — closes the gap for good; touches every record the factory files and the copies core pins
  - WHY: the intent's problem is the record that can't be fixed by hand, and its outcome expects a reply to cite the pattern
- [x] D2 (builder round 1, default): Let `evidence.py` ask `factory.evidence_redact(root)` itself, rather than have every `evidence_problems()` caller pass the patterns in? Going ahead with the one reader, and `EVIDENCE_REACHES` gains that name. → settled by the approver: `evidence.py` asks `factory.evidence_redact(root)` in both `write_evidence_record()` and `evidence_problems()`, so the record and the judge share one list. It still reads no config itself, `plan.md` explains the choice, and `tests/test_modules.py` pins the added name in `EVIDENCE_REACHES`.
  - OPTION: one reader asked from inside `evidence.py` — the record and the judge can never disagree; the module-boundary list grows by one name, and `evidence.py` still reads no config itself
  - OPTION: callers pass the patterns — `evidence.py`'s reach stays as it was; four call sites, and a missed one would silently disagree with the record
  - WHY: the intent says the record and the match must never disagree
