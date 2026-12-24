VERDICT: PASS

## Notes

**Kept changes, all four done**
- **R12:** `test_open_seed_removes_the_filed_notes` now has a `group` case. It seeds `[IDEA, FILED]`, asserts both filed files are gone and `BUG`'s stays. It leads with `IDEA` rather than `FILED`, which tests the same thing.
- **R16:** `checks.md` has a new section, *The question names the notes*. It reads the question with and without notes, and `Show them whole, beside the entry`, in both skills. I read it but did not run it.
- **`AGENTS.md`:** the `close_cleanup` sentence reads as worded.
- **`docs/REFERENCE.md`:** both *Output checks* lines now say "outside a code fence". The builder fixed the same claim in `AGENTS.md`.

**Done well**
- `open-seed` removes whatever is at the worktree's notes path before copying. `test_open_seed_never_writes_the_notes_through_a_link` checks that a tracked link there is never written through.
- The folder's `notes.md` is removed last, so a rerun after a stop still finishes the job.
- I found nothing in the reworked paths that breaks an earlier pass.

**Nits from round 1, both still true**
- NIT: tests/test_bugs.py:1345: the spec's Design says script tests that need no shebang fake are marked `portable`. Of the new notes tests here, only the join test is, so Windows CI skips the `config`, `inbox-commit --notes`, `take-notes` and `drop` paths {tests S low}
- NIT: plugins/factory/scripts/factory.py:11788: `filed_notes()` and `remove_filed_notes()` repeat `sdlc.py`'s versions with a different return shape, and no test ties the two together. A pure `filed_notes()` path function in `run_records.py` would leave one definition of where a seed's notes are {refactor S low}

**Tests run**
- I ran `uv run --group dev pytest -q -n 4 tests/test_factory_seed.py -k "open_seed_removes_the_filed_notes or never_writes_the_notes_through or nothing_else_names_the_notes"`: 7 passed.
- The round's gate record (`./check.sh --round`, scope round) is PASS. I did not run the gate or any `checks.md` section.
