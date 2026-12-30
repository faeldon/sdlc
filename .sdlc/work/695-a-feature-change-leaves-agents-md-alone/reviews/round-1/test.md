VERDICT: PASS

No CHANGE found. This is Tier 1 (`intent.md` only, no `R<n>` list), so I mapped its Outcome bullets to tests instead.

- **A module, cache, core agent, write before a WAIT or push caller no longer needs an `AGENTS.md` edit.**
  - Modules: `test_the_docs_point_to_the_new_modules` now fails on any `scripts/*.py` with no row in CONTRIBUTING.md's Layout. `test_the_docs_name_every_factory_module` does the same against the factory README's Mechanism, so a missing row fails them.
  - Core agents: `test_the_reference_names_every_core_agent` checks that REFERENCE.md names each `agents/*.md`.
  - Writes: `test_each_write_before_a_wait_says_so` and `test_each_write_with_no_wait_says_so` read each holder's docstring, or the comment above its constant, through `_said_of`. A holder missing its words fails them.
  - Pushers: they are held in `test_only_the_named_steps_push`, where the callers list moved into the docstring.
- **`AGENTS.md` still says each rule and gives the words to search for.** Both write tests assert that `AGENTS.md` holds the two search phrases. `test_seed_commands_are_documented` and the `test_the_docs_point_to_the_*` tests still read the file and check it names no function they leave to a docstring.
- **`notes.md` lists the 22 changes.** It says 6 would still edit the new file, within the limit of 7, and gives a reason for each.
- **The file is shorter than 478 lines.** `AGENTS.md` is now 421 lines. `round-1.gate.md` records `GATE: PASS` for `./check.sh --round --remote`, exit 0, with the tree unchanged. I ran no tests myself.

No checks in `checks.md` and no agent-reply readers are involved, because the change touches docstrings, docs and tests only.

## Notes
- NIT: tests/test_modules.py:3280: `WRITES_BEFORE_A_WAIT` and `WRITES_WITH_NO_WAIT` are hand lists. A new write that carries the tag but isn't added to them passes silently, and a new write with no tag at all still fails nothing. Something that scans the sources for the tag and compares that set with the lists would make a new write fail the gate, as the old `AGENTS.md` list did. {tests M med}
- NIT: tests/test_factory_docs.py:366: the test is named for REFERENCE.md but also pins one `AGENTS.md` sentence, a phrase that goes stale when it is reworded. {tests S low}
- NIT: tests/test_modules.py:1288: `if path.name == "README.md"` inside a loop over both files is clumsy. Splitting the `AGENTS.md` check from the README check would read better. {style S low}

Well covered: the module-row check across `scripts/*.py`, the factory Mechanism check, the `SHIP_ROUNDS` assertion for review rounds and `hash-object -w`, and the `cmd_seed` docstring check.
