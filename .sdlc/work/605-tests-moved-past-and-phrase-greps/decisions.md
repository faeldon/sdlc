# Decisions

- [x] D1 (builder round 1, default): One warning line per check carrying both shapes, rather than two lines? Going ahead with one line unless told otherwise. → settled by the approver: The intent's Outcome asks for one warning per check. `landing.warnings_by_check()` keeps one warning per check, and `landing.py` is a sensitive path, so one joined line is the only option that leaves it alone. The code reviewer and the behaviour reviewer both agreed in round 1.
  - OPTION: one line, both reasons joined — the landing shows both without touching `landing.py`; the line is longer
  - OPTION: two lines — simpler to read; the landing drops the second (`setdefault`) unless `landing.py`, a sensitive path, changes
  - WHY: the intent asks for one warning per check, and the landing keeps one per check
- [x] D2 (builder round 1, finding): the new warning, like the `merge-base` one, is a risk signal at the landing, so a factory change with a phrase-grep check no longer lands without the person's yes. A wrong match costs that one question. → decided: seen at landing
- [x] D3 (behaviour round 1, finding): the new warning is a landing risk signal, like the `merge-base` one. A factory change with a phrase-grep check no longer lands on the auto-approval path. → decided: seen at landing
