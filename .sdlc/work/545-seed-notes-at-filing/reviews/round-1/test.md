VERDICT: CHANGES

- CHANGE: tests/test_factory_seed.py:2368: R12 says `open-seed` removes the group's filed notes, but every case seeds one id (`_seeded(tmp_path, capsys, 1)`, seed `IDEA`), so removing only the lead's file would still pass. Add a case that seeds two ids (`[FILED, IDEA]`) with notes filed for both, runs `open-seed`, and asserts both filed files are gone while `BUG`'s stays.
- CHANGE: .sdlc/work/545-seed-notes-at-filing/checks.md: R16's question and display wording has no proof. `test_every_wait_names_its_preview` only looks for `design notes` in the preview, and no section or test reads the new clause, so both skills could drop it and everything would stay green. In `## Filing drafts the notes`, or a section of its own, grep both filing skills' space-squeezed text for `keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md` and `Show them whole, beside the entry`, or each skill's own words for the latter.

## Notes

- NIT: plugins/factory/skills/build/SKILL.md:253: the new rule to add after notes already there, rather than `Write` over the ones `take-notes` moved, has no check; add it to `## Build and drop say so` {tests S med}
- NIT: scripts/sdlc.py:11929: `drop`'s refusal when git doesn't ignore the filed path is untested; only the failed write is, so add a case asserting nothing is stamped {tests S low}
- NIT: plugins/factory/scripts/factory.py:13016: nothing tests `open-seed`'s `notes_failed` report when a filed file can't be removed {tests S low}

**Well covered**
- R1 to R11 each have a test that asserts behaviour through the real commands.
- The join, the R4 cases, `drop`'s failed write and rerun, and close on both the local and pull request paths are all exercised.
- R14's test now limits each of the four scripts to named code.
- R24 checks both the fenced line and the same line outside the fence.
- The `seeds_named` reading of `fixes:` is exercised by the drop and close tests.

**`checks.md`** (I ran none; the expectations come from reading the text, and the builder reports all 8 passed)
- `Filing drafts the notes`, `Notes follow the commit`, `A short entry`, `Who files notes`, `Intent takes the notes`, `Spec reads the notes`, `Build and drop say so` and `Docs`: I expect each to pass, to fail if the change were reverted, and to leave the tree unchanged.
- I read `skills/idea/SKILL.md` against its sections. I didn't read the other skill and doc texts, so my expectation for those rests on the check text and the builder's report.

**The run**
- `build/round-1.gate.md` says `GATE: PASS`: `./check.sh --round`, `Scope: round`, exit 0, 425.7 s. Its last 80 lines show only plugin validation, so I have no test count from it. The builder reports 8794 passed and 109 skipped on its own full `check`.
- I ran no tests; both findings rest on reading the diff of the tests.
- Several shell reads exited 75 because the machine's slots stayed short. The script and test diffs came through on a retry, and nothing the verdict rests on was left unread.
