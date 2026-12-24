Both kept changes are in place and the named tests I ran for them pass (12 passed). I've checked my two earlier nits, both still true, and I'm writing up the review now.

VERDICT: PASS

Both kept test changes were made, and I found nothing new in the reworked paths that needs a change.

## Notes

- NIT: scripts/sdlc.py:11929: `drop`'s refusal when git doesn't ignore the filed path is untested; only the failed write is, so add a case asserting nothing is stamped {tests S low}
- NIT: plugins/factory/scripts/factory.py:13016: nothing tests `open-seed`'s `notes_failed` report when a filed file can't be removed {tests S low}

**Kept changes**
- **R12:** `test_open_seed_removes_the_filed_notes` now has a `group` case. It seeds `[IDEA, FILED]` with notes for both, asserts both filed files are gone, and checks that `BUG`'s stays. Removing only the lead's file would now fail it. Leading with `IDEA` instead of `FILED` does not weaken it.
- **R16:** `checks.md` has a new section, *The question names the notes*.
- **Build skill's append rule:** `## Build and drop say so` now greps for it.

**Also new in the rework**
- `test_open_seed_never_writes_the_notes_through_a_link` would catch a copy that follows the link, since `copyfile` writes through a symlink when the target is not removed first.
- `test_nothing_else_names_the_notes` still passes after `CHANGE_NOTES` moved to `run_records`.

**`checks.md`** (I ran none; these expectations come from reading the text)
- *The question names the notes*: I expect it to pass, since both skills' diffs hold each string it greps. It would fail without the change, because the notes wording is new. It only reads files, so it leaves the tree unchanged.
- *Build and drop say so*: I expect the added line to pass and to fail without the change.
- The other sections are as I judged them in round 1.

**The run**
- `build/round-2.gate.md` says `GATE: PASS`: `./check.sh --round`, `Scope: round`, exit 0, 412.5 s. The lines I read show plugin validation and no test count.
- The builder reports 914 passed on its named files.
- I ran `uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_factory_seed.py -k "open_seed_removes_the_filed_notes or through_a_link or names_the_notes or seed_starts_from or keeps_the_notes_it_has"`: 12 passed in 17.60s.
