VERDICT: PASS

## Notes

I found no Critical or Required problem. Each requirement R1–R24 has code, plus either a test that would fail without it or a `checks.md` section (R15, R17–R19, R21–R23).

**Nits**
- NIT: tests/test_bugs.py:1345: the spec's Design says script tests that need no shebang fake are marked `portable`. Of the new notes tests here, only the join test is, so Windows CI skips the `config`, `inbox-commit --notes`, `take-notes` and `drop` paths {tests S low}
- NIT: plugins/factory/scripts/factory.py:11788: `filed_notes()` and `remove_filed_notes()` repeat `sdlc.py`'s versions with a different return shape, and no test ties the two together. A pure `filed_notes()` path function in `run_records.py` would leave one definition of where a seed's notes are {refactor S low}

**For information, not a change**
- A change that autopilot opened never gets its seed's filed notes, even if the person later releases or builds it by hand. `take-notes` doesn't run for it, and close removes the notes once it lands. This follows the spec's "Autopilot reads the entry alone", so I haven't raised it.

**Done well**
- A removal happens only after the register commit, or once the committed register no longer holds the entry. A path is built only from a register id.
- `write_notes()` writes through a temporary file, so a write that stops partway keeps the old text.
- `test_nothing_else_names_the_notes` now checks each allowed script by top-level name instead of dropping the guard for the scripts that need to name the notes.

**What I ran**
- I read the gate record (`build/round-1.gate.md`: PASS, `./check.sh --round`). The last 80 lines it keeps show no test count.
- I read the diff with `git status` and `git diff`, and searched with `grep`. I ran no tests and no `checks.md` sections.
- Some read commands exited 75 because the machine's slots stayed short. I got what I needed on retry or by reading the files directly.
- I didn't review the docs diff, which is the docs reviewer's.
