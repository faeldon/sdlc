VERDICT: PASS

I found no Critical or Required findings. The gate record `build/round-1.gate.md` is PASS (`./check.sh --round`, scope round, exit 0).

## Notes
- This is a Tier 1 change, so there is no `spec.md`. I walked the intent's Approach and Outcome against the diff instead:
  - **Prove it can fail:** step 3 is in `builder.md`. It requires an Edit-only break and a named test that fails on its assertion. The code is then put back and the test goes green again. Only the green run is cited, which matches the evidence contract (a cited command whose last run failed is a stop). `checks.md`-proven and `- UNTESTABLE:` requirements are exempt, and the proof is limited to named tests.
  - **The lists your docs restate:** it is in *What you return*. It says to `git grep -n` the docs and cite the search in `## Evidence`. For a search that should find nothing, it says to cite it negated as `! git grep -n …`. `evidence.py` supports negated citations, so this is consistent.
  - **Pins:** `checks.md` pins both prompt steps and the README line. This fits the process rule for requirements that only a revert could fail, so asking for a suite test would be wrong. I did not run the checks.
- The README entry names both steps. The rework-round paragraph in `builder.md` also applies both rules to kept changes.
- I searched for stale references to the old step numbers (the old step 3 became step 4). I found none.
- Both new checks pin phrases through `tr -s` whitespace collapsing, so line re-wrapping can't break them.
- NIT: `plugins/factory/agents/builder.md:249`: the docs search names `README.md` and `docs/` but not the host's `[docs] context` and `[docs] reviewed`, which the intent left as an open question. The prompt says only "the ones your prompt names". If the builder's prompt doesn't list them, a host's docs fall outside the search. {docs S low}
- Nothing was run beyond reading the diff, the gate record and `evidence.py`.
