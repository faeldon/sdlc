VERDICT: PASS

No Critical or High finding.

## Notes

**The kept changes are all done**

- **R12 test:** `test_open_seed_removes_the_filed_notes` has a `group` case that seeds `[IDEA, FILED]`. It asserts both filed files go and `BUG`'s stays. The builder reports it went red when only the lead's file was removed; I didn't repeat that.
- **R16 check:** `checks.md` has a new section, *The question names the notes*. It reads both skills for the clause saying where the notes are kept, and for `Show them whole, beside the entry`. I read it but didn't run it, as only the builder runs `checks.md`.
- **`AGENTS.md`, what close deletes:** it now names the filed design notes and `_step_remove_notes()`, in the wording asked for.
- **`docs/REFERENCE.md`, *Output checks*:** both lines now say outside a code fence, and `AGENTS.md`'s matching sentence was corrected too.

**Both of my round 1 nits are done**

- **Link at the notes path:** `cmd_open_seed()` now unlinks the target before `shutil.copyfile`, so a tracked symlink at that path is replaced rather than written through. `test_open_seed_never_writes_the_notes_through_a_link` commits such a link and checks the outside file is untouched.
- **Credentials:** `skills/idea/SKILL.md` and `skills/bug/SKILL.md` both say "never a password, token or key", and the new `checks.md` section greps for it.

**What I checked in the reworked code**

- **Order of writes and removals:** `open-seed` writes the worktree's copy first, then removes the group's filed notes, then the seed folder's copy. A stop at any point leaves a source that a rerun can use. The only file unlinked before the copy is the target, and its source still exists then.
- **Scope of the removal:** the ids come from the seed folder's `entry.md` through `_group_of()`, so only the group's own files are removed. A file that can't be removed is reported in `notes_failed`.
- **Approval:** both skills still write the notes only after the yes and after the commit, at the path the script reports.
- **Exposure:** the rework adds no dependency, permission rule, network call or new reader of the notes, and I saw no secret in it.

**What I ran**

- `uv run --group dev pytest -q -n 1 tests/test_factory_seed.py -k "notes" 2>&1 | tail -8`: 26 passed.
- `build/round-2.gate.md` says PASS, exit 0, scope `round`. The output it keeps shows no test count.
