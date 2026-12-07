I've finished checking the rebased change (rewrap, own-script list, agent prompts) and everything held, so I'm writing up the review now.

VERDICT: PASS

## Notes

**End-to-end path:** the intent names none, since this changes only docs, prompts and one test (plus two test edits for the wrapped quote). I compared the three docs against the rebase base and ran the named tests.

- **Rewrap:** `docs/REFERENCE.md`, the factory README and the build skill keep the same words, list and heading markers, paragraph breaks and fenced blocks. The comparison ignores `>` quote markers between words. Prose lines over 100 columns went from 53, 19 and 25 to none.
- **Own-script list:** the test that compares CONTRIBUTING's sentence with `OWN_SCRIPT_CMDS` passes, as do the two build-skill question tests.
- **Agent prompts:** where they say a person reads the work, they now name the landing, with `/sdlc:ship` for a change shipped by hand. The remaining `/sdlc:ship` mentions are hand-ship cases or the builder's copy of the checks template, which the plan keeps.
- **Gate:** `build/land-1.gate.md` records `./check.sh` passing on build `431a8487b675f0ca`.

**Checks in `checks.md` (read, not run)**
- **"The three docs' prose stays within 100 columns":** I expect it to pass, since my own comparison found no long prose line in the three files.
- **"The factory's agents name the landing as where a person reads their work":** I expect it to pass. All nine agent files name `/sdlc-factory:land`, and I saw none of the rejected phrases in the `/sdlc:ship` lines.

`build/land-accept.md` also records both checks passing on this build.

## Evidence

$ python3 -I <tmp>/tmp.AyNC6GyGmG/v.py
$ grep -n "/sdlc:ship" plugins/factory/agents/*.md
$ uv run --group dev pytest -q tests/test_registry.py::test_contributing_names_every_own_script_command tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths tests/test_skills.py::test_the_script_gates_each_build_before_any_reviewer
