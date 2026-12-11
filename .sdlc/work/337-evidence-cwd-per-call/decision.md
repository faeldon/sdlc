DECISION: READY

**Why:** All four round 2 reviews pass, and the five changes the arbiter kept from round 1 are fixed. R1 is narrower than the spec's text because you decided that in D1, and `plan.md` explains it. The one gap I found is a missing docstring sentence that D3 assumes (see D3 below).

**Open items:** No CHANGE is unresolved. The nits left in `findings.md` are minor.

**Decisions to confirm**
- SETTLED: D2: The spec's *Boundaries* say to ask before loosening how a move outside the checkout is read, and D1's survey covered only moves inside it. `_home_calls()` therefore applies the failed-call rule only when every move is home or `_inside()`, and the *A move inside the checkout* docstring says so.
- CONFIRM: D3: The build applies "a failed call moves nothing" to `PowerShell` calls as well as `Bash`, although only `Bash` records support it. Your yes is enough because the record doesn't say which tool ran a call, and the risk is limited to a failed in-checkout move on Windows. D3 also assumes the docstring says the evidence is `Bash` records only, and it does **not** yet say that (F11).

**For the person at ship**
- **The missing sentence (D3):** saying yes accepts the behaviour, but *A move inside the checkout* in `plugins/factory/scripts/evidence.py` still says "every committed record shows…" with no `Bash`-only caveat. Add it by hand if you want the file to match D3's wording.
- **What to read first:** `_home_calls()` and `_inside()` in `evidence.py`. This is where the check gets looser.
- **How much it fixes:** `plan.md`'s notes attribute only 4 of 50 `never-run` lines to this `cd` cause. The spec expected three groups summing to 41; the notes have four groups summing to 50 and don't fully reconcile the two. The notes also say 327's reask ran eight calls, not the one the intent describes.
- **Spec text:** `spec.md` still states the broader R1. D1 is what was built.
- **Tests:** no lines were removed from `tests/test_evidence_record.py`. One expectation in `tests/test_land.py` changed from `never-run` to `copied`, which follows from R7.
- **Gate:** both build rounds ran the round-scoped check (`./round-check.sh`), and no reviewer ran the full `./check.sh`.
- **Approved contracts touched:**
  - The optional `Replaced:` line in the evidence record is in the spec's *Contracts touched*.
  - The looser `cd` home rule is in *Contracts touched* too, narrowed by your D1 answer.
  - The new `copied` mend cause is in R10 and in *Contracts touched* (`MEND_CAUSE_NAMES`).

- IMPACT: patch — the factory refuses fewer commands that did run and names a copied reply in its own words, with nothing for a host to do differently.
