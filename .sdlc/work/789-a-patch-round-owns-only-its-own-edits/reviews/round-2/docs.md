VERDICT: PASS

I found no doc that the diff makes false, and nothing the diff adds is missing from the docs.

## Notes
- NIT: plugins/factory/README.md:~1160-1176: the patch-round paragraph is still one long run of several rules, which is hard to scan. A short list would read easier. {docs S low}
- NIT: plugins/factory/README.md:~1172: the line starting "it changed those files or not, so an amend cut short..." is much longer than the paragraph's other lines, so the wrap is uneven. {docs S low}
- The README now says what round 1 asked for. A round's edits are read from its own records (opening tree to end tree). A path changed after its round ended is named with the round and its tree, never removed. A stopped round's edits are taken in by the next done round. The `DONE-TREE:` and `STOP-TREE:` lines are in the step table and the file layout.
- `patch-round.md` now shows the `unmade_said` lines instead of its own "until it is removed" wording. `cmd_patch` returns `unmade_said` (patch_round.py:486), so the skill text matches the code.
- I did not check the `_amend_patch` rerun-floor finding. It is a code issue and not a doc claim. The README's "an amend cut short takes in the same edits when it runs again" is the intended behaviour.
- I read the diff of `plugins/factory/README.md` and `plugins/factory/skills/build/patch-round.md`. I grepped `patch_round.py` and `landing.py` for `unmade_said`. I did not read the four context docs (AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md) in this round. The diff touches none of them, and the prompt names no stale lines.
