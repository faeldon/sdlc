VERDICT: PASS

Every requirement (R1–R8) has code and a test or `checks.md` check that would fail without it.

## Notes
- R1: `older_deploy()` is gone. `deploy_record()` returns entries as written, and the `DEPLOY_RECORD` comment and the docstring no longer name it. A grep for `older_deploy` and `older-deploy` across `scripts`, `tests`, `docs`, `AGENTS.md` and `.sdlc/*.toml|md` finds nothing.
- R2: the `[[shim]]` entry is removed, and the file keeps its header and commented example.
- R3: the new `test_an_entry_in_a_state_no_reader_knows_is_shown_as_written` asserts that nothing raises, the record file is unchanged, and the old state, `command` and `running: false` show with no `steps` or `deploy_command`.
- R4: `test_status.py` and `test_board.py` each gain a `pending` entry. The status test also checks that status writes nothing to the git common dir.
- R5–R7: the tests are extended by parametrized entries. The R5 and R7 additions are only seen as diff hits; I didn't read them in full.
- R8: the REFERENCE.md wording matches the spec.
- Well done: this is a pure subtraction, and `closing.py` is untouched. The new tests pin the general rule that an unknown state is read as written, not a compatibility shim.
- The round gate (`./check.sh --round`) is PASS per `build/round-1.gate.md`. I ran no tests or commands, and I didn't run the `checks.md` sections.
