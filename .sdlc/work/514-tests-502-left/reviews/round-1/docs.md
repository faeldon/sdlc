VERDICT: PASS

No doc this change touches has gone false. The diff is one internal fix in `plugins/factory/scripts/factory.py` plus tests. `seed_preview()` now gets the `sensitive` list, so a seed's preview names the docs-only round the way its question already did. It adds no command, flag, key or path, and it changes no documented default.

I checked the docs for stale claims. `plugins/factory/README.md:723` describes the docs-only round and still holds. The preview now agrees with that line.

## Notes
- The docs-only fix is covered by the `seed_preview()` docstring ("514 R1"), so no other doc needs a line.
- Done well: the fix computes `sensitive` once in `cmd_seed_start`. The question, the hold digest and the preview all use that one list, so they can't disagree again.
- Read: `AGENTS.md`, `intent.md`, the `factory.py` diff, and a grep of `README.md`, `docs/*.md` and `plugins/factory/README.md` for `seed_preview` and `docs-only`. I didn't read the test diffs in full, and none of the docs I was given covers them.
