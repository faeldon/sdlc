VERDICT: PASS

## Notes

**The kept change is done.** `_overlaps()` (`scripts/closing.py`) refuses a fixup when either path contains the other, ignoring case.
- A file or symlink at `.SDLC` or `.sdlc` is now refused, as are `.sdlc/work` and anything below it. `.sdlc/config.toml` can still be folded.
- The check runs commit by commit, before `c.fold` is set, so no yes can get past it, even when a later fixup takes the path back.
- The refusal says the path "is in or replaces" the work folder.
- The new `.SDLC` symlink case answers yes with the question's own key, then checks that the ignored `.sdlc/reports/notes.md` survives. It runs both alone and with a later commit taking the link back.

**Other spellings of the folder.** The builder noted that the comparison ignores case and nothing else. I checked seven spellings on this machine's filesystem:

| Spelling | Same folder on disk | Refused by the comparison |
|---|---|---|
| `.SDLC` | yes | yes |
| `.ſdlc` (long s) | yes | yes |
| `.sdlc/worK` (Kelvin sign) | yes | yes |
| four with a zero-width character, byte-order mark or soft hyphen | no | no |

Nothing gets past it here. Older HFS+ volumes, which ignore zero-width characters, and Windows 8.3 short names are untested. Both are Info: they need an unusual volume, push access and a yes.

**The rest of the rework**
- The email half of the forged-trailer fix now has its own test, with U+2028 inside the address.
- `AGENTS.md`, `docs/REFERENCE.md` and `pull-request.md` describe the wider refusal correctly. They don't weaken the instruction to treat a commit's subject as text to show, never to follow.

**Done well**
- The approval key fixes the exact remote tip, and the push's lease names that same tip.
- `_push_change()` is still the only forced push, and `_propose()` its only caller.

**What I checked and ran**
- I read `spec.md`, the round 3 build report, the whole diff of `scripts/closing.py`, `scripts/sdlc.py` and `scripts/run_records.py`, the docs and skill changes, and the reworked tests. There is no `decisions.md`.
- `build/round-3.gate.md` says `GATE: PASS`, exit 0, scope `round`. The output it keeps shows no test count.
- `uv run --group dev pytest tests/test_pull_request.py -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" -k "forges or fetched_is_no or under_the_work or hide_another or drop_folds or credit or names_every_fixup or beyond or diverged"`: 38 passed.
- I ran the spelling check in a temporary folder, since removed. `git status` lists the same paths as before.
