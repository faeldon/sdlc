VERDICT: PASS

## Notes

**checks.md:** the change folder has none, so there is no acceptance check to predict.

**End to end, hand-written spec and fixed bug.** I ran a Tier 2 change in a scratch repo through `new`, `mark-spec`, `ship`, `close` and `retro`, using this worktree's script.
- `mark-spec` wrote the same blob id `git hash-object` gives, kept `id: 001`, and replaced the line on a second run, leaving one `spec_hash:`.
- It refused on the base branch.
- After a requirement was added past the last mark, close wrote `Sdlc-Spec: requirements=4 model=hand drift=1 drift_reqs=1 drift_ids=R4`.
- `retro` read the grouped bug as `shipped` by `001-reopen-drafts`, and showed the `hand` spec as drifted.
- I wrote the scratch change's files and `findings.md` by hand. The `/sdlc:spec` skill itself was not run.

**This repo's history.** I ran `retro` and `retro --report` in a scratch clone on its `main`. I removed `[retro]`'s host commands and `archive.target` from the clone's config, so the full suite and GitHub were not reached.
- *Autonomy* has the line `Autopilot's calls overturned: 0 of 0 (rate —); stood 0, unread 0.`
- The approver's `overturned` figure still has no count.
- *Simplicity* says 18 keys are read on every run and 24 only on a branch. Five keys have no `read_on`.
- I did not confirm the spec's example (2026-11-20-27 fixed by 198); the scratch run covers that behaviour.

**Covered by named tests only.**
- This window holds no autopilot calls, so the stood, overturned and unread counting (R11, R12) was not exercised end to end.
- The history path for a hand spec's drift (R10) wasn't either, since the scratch change had its trailer.
- The 44 selected tests passed. The whole suite's result is `build/round-1.gate.md`, which reads PASS.

**Known gaps, both in `notes.md`, neither against the spec as written.**
- A spec written by hand and then built by the factory gets no drift, because the fallback runs only when `spec_counts()` returns None, as the spec's Design says. The intent's wording, "a hand-written spec gets the same drift figure", is broader than that.
- An autopilot answer holding a path could read as `overturned` if the person re-ticks the same answer.

**Not run:** the paid `run-cases` for the `spec` skill's case, which is the person's to run.

## Evidence

$ S=<tmp>/tmp.vWFOtWhkFQ; W="$PWD"; (cd $S/clone && uv run --quiet --script "$W/scripts/sdlc.py" retro > $S/retro.json); echo $?; python3 -I $S/show.py $S/retro.json
$ S=<tmp>/tmp.vWFOtWhkFQ; W="$PWD"; (cd $S/clone && uv run --quiet --script "$W/scripts/sdlc.py" retro --report > $S/report.md); echo $?; grep -nE "Autopilot's calls|keys read on every|^## " $S/report.md
$ bash <tmp>/tmp.vWFOtWhkFQ/full.sh "$PWD" <tmp>/tmp.vWFOtWhkFQ
$ uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_surface.py tests/test_archive.py tests/test_sdlc.py tests/test_skills.py tests/test_modules.py -k "fixed or titled_group or grouped_seed or seed_named_by_id or mark_spec or marks_the_spec or hand_spec or autonomy or autopilot_note or scan or reader_of_it or every_key_has_a_reader or read_on or when_they_are_read"
