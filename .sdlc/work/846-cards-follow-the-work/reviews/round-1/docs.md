VERDICT: PASS

I found no false or missing lines in the docs. I read the diff and the doc changes only. I did not run `./check.sh`, because that gate is the script's.

## Notes
- The four docs you named need no edit: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I did not check their text against the code.
- I checked the doc text against the diff and against the intent's Outcome. It matches on each point:
  - Column placement: Building while a patch round runs, Ready once it is done, Needs you when it stopped, and Landing left as it is when the landing is in flight.
  - `PATCH-ROUNDS:` on the `runs/land-step.md` record, described in the factory README.
  - `next_up.drafts`.
  - Gone seeds on a draft's card, and a draft with every seed gone showing no card.
  - Every draft's card staying when the register can't be read.
  - The new `Fixed in patch round 1 · land it` state.
- `skills/status/SKILL.md` matches the new behaviour for the put-back change and the Ready pick.
- The `held by seed <lead>'s draft` wording in REFERENCE.md (line 1825) and `skills/status/SKILL.md` (line 117) still holds.
- AGENTS.md and CONTRIBUTING.md mention neither `land-step` nor the draft rules. Nothing there needs an edit.
- NIT: docs/REFERENCE.md:1813–1815: the `next_up.drafts` sentence has grown long and runs past the wrapped width. Re-wrapping it would make it easier to read. {docs S low}
- Done well: the stop's `PATCH-ROUNDS:` rule is stated in the factory README, where the record is defined, and again, in a few words, in REFERENCE.md where it is used.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md (grep only), docs/REFERENCE.md (the changed parts), plugins/factory/README.md, skills/status/SKILL.md, and `intent.md`.
