VERDICT: CHANGES

- CHANGE: plugins/factory/agents/arbiter.md:53: the reworded line says "the landing reviews the diff again either way", but a factory landing runs no second review. `plugins/factory/skills/land/SKILL.md:21` says "The factory's review rounds stand in for ship's review". Only a hand ship reviews again. Say so without the phrase "`/sdlc:ship` reviews the diff", which the change's second check rejects.
- CHANGE: plugins/factory/agents/approver.md:13: the reworded line says "the landing shows it with its own review before a person approves the commit", but `/sdlc-factory:land` has no review of its own (same line of the land skill). Its question can also pass itself (`Sdlc-Landed: by=auto`). Keep "its own review" for the hand ship only, and don't promise that a person approves every factory landing.

## Notes

**What ran and held**
- **Rewrap:** in all three files, the words, block starts and fenced blocks match `HEAD`; the word comparison ignores `>` quote markers.
- **Line length:** the lines still over 100 characters are in code fences, table rows or the skill's frontmatter.
- **The `awk` runs:** `awk` here counts bytes, so the lines it prints hold multibyte characters. The character count in `verify.py` does not list them as over 100.
- **Own-script list:** CONTRIBUTING's sentence now names the nine commands, and its new test passes.
- **Agent prompts:** all nine name `/sdlc-factory:land`. The `/sdlc:ship` left at `builder.md:88` is the quoted `checks.md` template text, which `notes.md` records as a follow-up.
- **Gate:** the round's gate record shows attempt 1 failing on one REFERENCE wording test and attempt 2 passing. That test passes now.

**Checks in `checks.md` (read, not run)**
- **"The three docs' prose stays within 100 columns":** I expect it to pass, since every line over 100 characters falls in one of the places it skips.
- **"The factory's agents name the landing…":** I expect it to pass. Each of the nine files names `/sdlc-factory:land`, and none of the rejected phrases remains. It does not catch the two false claims above.

## Evidence

$ python3 -I <tmp>/tmp.qkB1EvDitl/verify.py
$ awk '/^[ \t]*```/{open=!open; next} length($0)>100 && !open && !/^[ \t]*\|/{print FILENAME":"FNR}' docs/REFERENCE.md plugins/factory/README.md
$ awk '/^[ \t]*```/{open=!open; next} length($0)>100 && !open && !/^[ \t]*\|/{print FILENAME":"FNR}' plugins/factory/skills/build/SKILL.md
$ uv run --group dev pytest -q tests/test_registry.py::test_contributing_names_every_own_script_command tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths tests/test_skills.py::test_the_script_gates_each_build_before_any_reviewer tests/test_update.py::test_reference_says_the_hook_carries_setup_s_line
$ cd <path-to-clone> && grep -nE 'sdlc:ship|sdlc-factory:land' plugins/factory/agents/*.md; grep -n -A14 '^OWN_SCRIPT_CMDS' scripts/sdlc.py
$ grep -niE 'review|sdlc:reviewer' plugins/factory/skills/land/SKILL.md
$ grep -nE 'reviews the diff again|with its own review|review rounds stand in' plugins/factory/agents/arbiter.md plugins/factory/agents/approver.md plugins/factory/skills/land/SKILL.md
