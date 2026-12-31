VERDICT: PASS

No doc is false after this diff, and I found nothing a reader needs that the docs leave unsaid.

- **`docs/REFERENCE.md`:** The diff adds three things here.
  - `status` says `landed on <base>, its close unfinished: /sdlc:close NNN finishes it`, and `status --json` gains `ready` with `unfinished`.
  - The `■ Train` section adds `landed, its close unfinished` and `unfinished` on a landed change.
  - The GitHub tracker passage says an issue GitHub already closed counts as archived only once it holds the landed text and labels.
- **`plugins/factory/README.md`:** The README's bug-kept-in-train-state passage is replaced by the new rule. Close keeps the bug with its `Close` commit, and every later run names it, including the one that finishes the change. The new `finish` step and `left_unfinished` are described.
- **`land/resume.md` and `land/steps.md`:** Both add `finish`, with `left_unfinished` on `--stop`.
- **`land/SKILL.md` and `land/pr.md`:** Both stay true as written. `fixes_unknown` is still reported for a landed or proposed change, and by the run that finishes it.
- **`docs/CONTRIBUTING.md`:** The tracker contract line for `archive(change)` still holds. The "already closed" behaviour is the GitHub tracker's own, and REFERENCE covers it.
- **`AGENTS.md`:** Its map statements (the close, pull-request and train descriptions) are unchanged in substance.

## Notes
- NIT: docs/REFERENCE.md:1856: the status paragraph is long, and the `ready` JSON key description sits mid-sentence {docs S low}.
- Done well: each doc change names 792 and says where the rule lives. The rule is stated once, in REFERENCE and the factory README, and `resume.md` and `steps.md` point to it.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md (the tracker interface), docs/REFERENCE.md, the factory README, the land skill's `SKILL.md`, `resume.md`, `steps.md` and `pr.md`, and the diffs of `scripts/sdlc.py`, `closing.py`, `land_change.py` and `trackers/github.py`.
- Not verified: I did not run `--help` or any command to check the docs' claims. I judged them against the diff only.
