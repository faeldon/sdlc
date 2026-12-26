Round-2 review is nearly done: the kept change and the fail-open nit are both fixed, and I'm writing up the verdict. The one targeted test run I tried didn't get a machine slot. The verdict doesn't depend on it, since the gate record is green and covers the new test.

VERDICT: PASS

## Notes

Round 2: I checked the reworked paths (`docs/REFERENCE.md`, `plugins/factory/scripts/train.py`, `tests/test_train.py`) against the kept change and the nit handed to the builder.

**Kept change: done.** The `commands.bisect_check` sentence at `docs/REFERENCE.md:815` is re-wrapped. Lines 815–817 are now 90, 98 and 74 characters long, which matches the paragraph (81–99). This also fixes my round-1 wrap nit, so I'm not raising it again.

**Handed nit: done.** `pushed_leaks()` (`train.py:1419`) no longer fails open. If `merge-base` fails (`_git()` returns None), or the `diff -z` listing fails (`_git_z()` returns None), it now returns `[UNLISTED]`. `leak_lines()` and `leak_scan()` pass that on as a pushed hit, so the gate goes red with `Exit: leak`. The new test `test_a_pushed_file_list_git_cannot_give_is_a_hit` checks both the clean result and the case where git fails. The builder's notes say a mutation run (`return []`) made it fail. Returning `[]` when there's no base branch or no terms is still correct. With no terms there's nothing to find. With no base branch a landing can't proceed anyway.

**Low:**
- When the scan returns `UNLISTED`, the gate output (`factory._leak_output()`) still files it under "in the change's code or docs (a term in .sdlc/terms.local)" and says the builder should take the term out in a patch round. Since git failed, the right next step is to land again, not to start a patch round. The gate is correctly red, so this only misdirects the person. Fix: in `_leak_output()`, detect `UNLISTED` and print "land again" for it.

**Round-1 nits that are still true, word for word:**
- NIT: plugins/factory/scripts/train.py:1430: read each pushed file's committed content (`git cat-file blob HEAD:<path>`) rather than the working tree, so symlinks are checked by their target text and a dirty tree can't hide a hit {robustness M med}
- NIT: plugins/factory/scripts/train.py:1430: also match the terms against each pushed path, not only its lines {robustness S low}

On the first nit: `diff --name-only <fork>`, with no second commit, compares `fork` to the working tree, not to `HEAD`. So a committed file the working tree has put back to the base's content isn't listed at all, and then it isn't scanned either. Reading from `HEAD` (`diff <fork> HEAD` plus `cat-file`) closes both gaps. It's still unlikely in a landing checkout.

**Checked:** the diff of the reworked files, `_git()`, `_git_z()`, `_base()`, `_leak_output()`, the new test, and the round-2 gate record (`GATE: PASS`, round scope, remote). Nothing new reaches a shell, the network or a record's text: hits are still only `<path>:<line>`. I tried one run of the leak tests (`pytest tests/test_train.py -k "pushed_file or leak"`), but it exited 75 because no machine slot freed up. My verdict doesn't depend on it, since the green gate covers that test.
