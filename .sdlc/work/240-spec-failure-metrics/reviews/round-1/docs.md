VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1755-1757: The new clause was spliced into the middle of the `Sdlc-Rework` parenthetical list. The list now reads "(the spec or plan edited after their stage, as the transcripts show it, so a spec a factory agent or a landing fixed counts none there: `Sdlc-Spec` measures that from git, `revise` answers, failed gate runs, …". The colon cuts the list off and `revise` answers now looks like part of the `Sdlc-Spec` clause. Fix: keep the list intact, as "(the spec or plan edited after their stage, `revise` answers, failed gate runs, ship reruns, lines written against lines kept, …)". After the list, add a separate sentence: "The spec edits are read from the session transcripts, so a spec that a factory agent or a landing fixed counts none there; `Sdlc-Spec` measures that from git."

## Notes
- NIT: docs/REFERENCE.md:1755: the line is now very long and has an odd break; rewrapping it with the edit above fixes that. {docs S low}
- Done well: REFERENCE.md documents the new trailer's fields, its failure mode (`Sdlc-Coverage` gains ` spec=failed`) and the retro `spec` figures. The FEATURES.md entry is added and its dependencies are named.
- Read: the diffs of docs/FEATURES.md, docs/REFERENCE.md, scripts/retro.py and scripts/metrics.py (grepped for the Specs section, `spec=failed` and `drift_ids`), plus intent.md. AGENTS.md, README.md and CONTRIBUTING.md were not changed and don't mention `Sdlc-Rework` or `Sdlc-Spec`. I didn't open the full spec.md or plan.md.
