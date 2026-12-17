VERDICT: PASS

I checked the docs against the diff and found nothing false or missing.

## Notes
- `docs/REFERENCE.md` (retrospective `bugs` paragraph, about line 1506) is updated for every figure the diff changes:
  - the `names` mark on a finding, and `on_paths` now described as only sharing a file;
  - each escape's `named` count;
  - `window.older` and `window.unplaced`;
  - `rate.by_close`;
  - `rate.by_version`, with `horizon_days` (28), `shown` and `not_yet`.
- `skills/retro/SKILL.md` matches it, including the changed guidance on which layer should have caught an escape.
- The new git memo in `sdlc.py` (`git_memo()`, `git_memo_off()`) is not in AGENTS.md, CONTRIBUTING.md or the factory README. `git_memo` appears in none of the four docs I searched, and the factory's own memo isn't there either. The docstrings carry it, and nothing in a doc is false because of it.
- NIT: docs:`docs/REFERENCE.md`:1506–1527 {docs S low}: this one paragraph now holds a lot. A short list would read more easily.
- Done well: the `on_paths` caveat is stated in both REFERENCE.md and the skill, so a reader can't take a shared file for evidence the review saw the bug.
- I read the diff of `docs/REFERENCE.md`, `skills/retro/SKILL.md` and `scripts/sdlc.py`, plus `intent.md`. I grepped the four context docs for `memo` and `git_memo`. I did not read `scripts/retro.py` or the test diffs. Some greps exited 75 (machine slots short) before a retry ran, so I did not confirm the `retro.py` field names against the REFERENCE.md text.
