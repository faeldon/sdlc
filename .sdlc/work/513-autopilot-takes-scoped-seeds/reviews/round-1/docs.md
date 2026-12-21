VERDICT: PASS

No CHANGE lines. The diff updates the docs it makes stale.

## Notes
- NIT: plugins/factory/README.md:1476: the sentence "A seed whose `Issue:` line names a public issue only when `--seeds` names it…" now follows the ranking sentences. Its subject is easy to misread as part of the ranking. Starting a new paragraph or sentence there would help. {docs S low}
- Done well:
  - AGENTS.md's "Eight" became "Nine" in both places it appears. The new write-before-WAIT, `RANKING_FILE`, is described with its hash check and its removal at `--begin`.
  - The README covers the whole flow: the ranking file's line format, `--preview`, `change the ranking`, `--begin --ranking <hash>`, the order check, and the rule that nothing is written to the register.
  - The README says a priority only informs the order and the planner, so a reader won't expect `low` to skip a seed.
- Read: `AGENTS.md` and `plugins/factory/README.md` diffs. Grepped `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and `README.md` for autopilot, ranking and `--seeds` text. None describes autopilot's candidate selection, so nothing there went stale.
- I only skimmed the autopilot code and `intent.md`, not `spec.md`, `plan.md` or the full code diff. I took the README's flag names and ranking line format from the `autopilot.py` hits in my grep, not from a full read. If the code differs on those, the README is where it would be wrong.
