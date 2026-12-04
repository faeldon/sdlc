DECISION: READY

**Why:** Every requirement R1–R11 is built and tested by the reviewers' account. Round 2 is all `VERDICT: PASS` (behaviour, code, docs, security, test), and the gate is green (`./check.sh`, exit 0). Nothing in the reviews questions the spec. The only unticked note is a follow-up the intent already names as possible.

**Open items:** none.

**Decisions to confirm:**
- SETTLED: D1: spec R8 ("never a 0 for a change it can't read") and R10 ("say why the rest are missing") together require a reason word for a change whose records raise. `retro.py` (line 1139) counts it under `missing_because` as `unreadable`, so no figure is invented.
- SETTLED: D2: the intent's outcome is a retrospective that can say where specs fail, and the insight answers are how it says so. Round 1's security review found the new `spec` key holds only this repo's own change names and numbers, and the bundle stays local. `hosts_figures()` is untouched.

**For the person at ship:**
- Look first at `scripts/closing.py: finish()`. It is a sensitive path, and the edit is limited to the new `Sdlc-Spec` step with its try/except and ` spec=failed` coverage word.
- Then look at `scripts/retro.py: spec_view()` and `scripts/factory_records.py: spec_counts()`.
- No published interface beyond the spec's *Contracts touched* is changed. The spec only adds a trailer, which the metrics contract allows ("extend, never redefine").

- IMPACT: minor — hosts newly get an `Sdlc-Spec` trailer on Tier 2 `Close` commits and a *Specs* paragraph in the retrospective. Old commits are filled from history, and no config key or template changes.

**Undone items:**
- UNDONE: A spec written with `/sdlc:spec` still has no drift: recording a hash of `spec.md` when design ends would give it one (the intent's resolved question names it as a possible follow-up). → seed: Record a hash of spec.md at the end of /sdlc:spec so hand-written specs get drift figures
