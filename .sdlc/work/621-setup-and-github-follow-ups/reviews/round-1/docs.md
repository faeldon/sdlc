VERDICT: CHANGES

- CHANGE: [context] docs/CONTRIBUTING.md:608-609: In the `land_facts` bullet, the edit left one line far past the 100-column wrap that the rest of the file keeps. It is "…and `why` the reason under each fact's name that couldn't be read, which is then None. A `base` the host doesn't have yet has none and needs no pull request. Only `pr-check". Re-wrap those lines to the file's width, and put "A `base` the host doesn't have yet…" and "--setup" on lines of their own. The content is correct, so only the wrapping needs fixing.

- DECISION: [default: scope] REFERENCE.md:545-547 says setup reads "how many people committed to the base branch in the last 90 days". That still holds. The new behaviour is that a busy one-author repo now gets `local` recommended, and a repo whose history reaches the page cap gets no recommendation. The docs say the recommendation is made "only when they settle it", which also still holds. I'd assume no edit. The alternative is a clause saying the read stops once two authors are seen or the cap is reached.
  - OPTION: No edit — the existing text stays true, and the cap is an implementation bound that `land_advice` states when it applies. Pro: nothing to maintain. Con: a reader doesn't learn why a very busy repo can still get no advice.
  - OPTION: Add one clause to REFERENCE.md:546 on the cap. Pro: more complete. Con: it states a constant that may change.
  - WHY: The bar for a new doc line is high, and the advice output already names the cap as the reason when it applies.

## Notes
- NIT: docs/REFERENCE.md:1368: {docs S low} The `sending`/`done` paragraph could say that a rerun now resends a post that isn't on the issue, when an older verdict or older notes are there. This is optional, because the paragraph's claim that a stopped run "writes nothing twice and finishes" is still true.
- Done well: the `drafts.md` edits cover both the `unset` and `refused` cases and say that a refused line is replaced even by `main`. REFERENCE.md:329-336 already describes `refused: <why>`, so it stayed true without an edit. The docstring in CONTRIBUTING.md of the `land_facts` signature `enough=2` matches the code's call.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md (the base-branch, landing-switch, register-sends and readiness sections), `intent.md`, and the diff of docs, `drafts.md`, `sdlc.py` and `closing.py`. I did not read the diffs of `github.py` or `register_github.py` line by line, so the behaviour I describe for them comes from the intent. I ran no gate.
