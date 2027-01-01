# Decisions

- [x] D1 (builder round 1, default): Cut the heat indicator's per-file rows (`TOP` in `.sdlc/function-heat.py`) from 7 to 6 so the new file fits the retrospective's evidence limit. Going ahead with 6 unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: 6 — its own comment says to cut it this way, and every module stays in the heat reading; each file shows one fewer hot function
  - OPTION: leave `round_edits.py` out of `FILES` — 7 rows stay; `test_heat_reads_every_factory_module` refuses it
  - OPTION: raise `retro.EVIDENCE_LIMIT` — rows stay; a bigger evidence payload for every retrospective
  - WHY: the gate failed at 20,961 against 20,000, and 6 is the cut the file itself documents
  - REASON: policy
- [x] D2 (builder round 1, default): Apply R6's rule to a stopped or set-aside round's handed-on edits too: a file there before that round opened, which no earlier round made, isn't handed on. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: apply it to every round — the rule is one rule, and no file there before any round lands unnamed through a later one
  - OPTION: done rounds only, as R6's words literally say — a stopped round's change to such a file would land with the next round, named only as unreviewed
  - WHY: the intent says never to pick the answer that lets an edit through unnamed
  - REASON: spec
- [x] D3 (code round 1, default): D2 applies R6's "there before it opened" rule to rounds that ended unfinished as well. The spec's words cover done rounds only. I'd keep D2's reading. → decided: the assumed default, confirmed when landing
  - OPTION: every round, as built — one rule, and no file that was there before a round opened can pass through a later round unnamed
  - OPTION: done rounds only, as R6 literally says — a stopped round's change to such a file would land with the next round, named only as unreviewed
  - WHY: the intent says where two rules disagree, never to pick the answer that lets an edit through unnamed
  - REASON: spec
- [x] D4 (builder round 2, finding): At `stage: test`, `land-check` gives no signal when a patch round's tree won't read, so the batch can read clear. The landing then refuses with the unread words, and the train ejects the change after it has begun. This predates 814. An `unread` signal at `stage: test` in `land_signals()` would say so before the yes. → decided: seen at landing
