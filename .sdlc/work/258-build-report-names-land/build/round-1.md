The factory's build skill now points the person to `/sdlc-factory:land` as the next step, with `/sdlc:ship` kept only for a change land refuses. Nothing is committed. I reran each cited command on its own, unpiped. The new test passes, the whole `tests/test_skills.py` file passes (505 tests), and ruff is clean on the test file. I didn't do a full suite run, which is left to the gate. This is Tier 1 touching two files, so there's no `plan.md`.

**What changed** (all in `plugins/factory/skills/build/SKILL.md`):
- **Overview:** the supervisor now says each change is ready to land. The person lands it with `/sdlc-factory:land NNN` from the main checkout. `/sdlc:ship` from the worktree is only for a change land refuses (an irreversible path with no `- RECOVER:` line in `decision.md`). The supervisor never lands or ships anything itself.
- **Decisions paragraph:** "`/sdlc:ship` shows them all" now says the landing's question shows them all. The `/sdlc-factory:decide NNN` text is unchanged.
- **Step 4:** the heading is now "Report it ready to land". The supervisor says `NNN-slug is ready to land (READY|ESCALATE)`, still leading with ESCALATE when that is the decision. The report now ends by naming `/sdlc-factory:land <NNN>` from the main checkout as the next step, an ESCALATE included, and `/sdlc:ship <NNN>` only for a change land refuses.
- **"What's ready" paragraph:** land takes the batch. Shipping by hand is no longer an equal option; it is only for what land refuses (its `excluded` list).
- The other ship mentions the intent says to keep are untouched: the refused-`fresh` path, "ship's or land's", the note about running a check under a prompt, and Out of scope.

**Test added:** `tests/test_skills.py::test_the_build_report_names_land_before_ship`. It checks three pieces of text, each with whitespace collapsed: the whole Step 4 section, the report paragraph within it, and the overview paragraph. In each, `/sdlc-factory:land` must appear and no `/sdlc:ship` may come before it.

I check the report paragraph separately because the whole Step 4 section already passed before the edit: its "what's ready" paragraph named land first. The test failed on the overview and then on the report paragraph before the skill was edited.

**Left in `notes.md`** (one unticked line): a few other places still call a factory change "ready to ship". These are the build skill's own frontmatter `description`, `plugins/factory/README.md` (lines 60 and 72), the decide skill (line 45) and the root `README.md` (line 171). The Approach confines this change to the four paragraphs above, so I left them alone.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_skills.py
$ uv run --group dev pytest -q tests/test_skills.py::test_the_build_report_names_land_before_ship
$ uv run --group dev ruff check tests/test_skills.py
$ uv run --group dev ruff format --check tests/test_skills.py
