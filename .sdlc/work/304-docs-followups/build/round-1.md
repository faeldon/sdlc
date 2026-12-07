I've built all three parts of 304 and left them uncommitted. The test files that read the changed docs pass (1,264 tests in 12 files). I didn't get a full-suite result: my one full run hit the background time limit before pytest reported, after ruff and the format check had passed. The script's own gate runs the whole suite. I reran the two commands the script couldn't accept on their own, unpiped, and both pass.

**Plan.** I wrote `plan.md` even though this is Tier 1, because the Approach touches more than a couple of files. During the build it gained the agents' frontmatter descriptions and two test updates in `tests/test_skills.py`.

**Slices built**
1. **CONTRIBUTING's list.** A new test, `tests/test_registry.py::test_contributing_names_every_own_script_command`, reads the sentence and checks it names exactly what `OWN_SCRIPT_CMDS` holds, in the same order.
   - It failed first for the expected reason (`'sync' != 'resolve'`).
   - It passed once I added `resolve`, `run-cases` and `gate`.
2. **The agents' prompts.** These agents now say a person reads their work at the landing, `/sdlc-factory:land`'s question: `builder`, `approver`, `arbiter`, and the reviewers `code`, `docs`, `behaviour`, `test`, `ui` and `ux`. `/sdlc:ship` is named only for a change shipped by hand.
   - Where a check is run, they name `factory.py accept` for the landing and `sdlc.py accept` for a hand ship.
   - The builder's and approver's frontmatter descriptions said the same thing and are reworded too.
   - Left as they were:
     - The approver's "keeps the change out of the landing, for `/sdlc:ship`", which really does mean a hand ship.
     - The core agents in `agents/`, which `/sdlc:ship` itself starts.
   - The intent expected prompt tests and recorded prompt copies that pin this wording. There are none: no file in `tests/prompts/` names `/sdlc:ship`, so nothing there changed.
3. **The rewrap.** The three files had 97 prose lines past 100 columns: 53 in `REFERENCE.md`, 19 in the factory README and 25 in the build skill.
   - A script outside the repo refilled them, and a comparison against `HEAD` confirms each file's words are unchanged.
   - The diff is still large, about 190 changed lines in `REFERENCE.md`, because a long line's overflow pushes words down the rest of its paragraph.
   - The build skill's two long quoted questions now span several `>` lines. That broke two tests in `tests/test_skills.py` that read each question as one string, so they now skip the `>` markers first.
   - The `reviewer-behaviour` test pins `**Never run them yourself**` on one line, so I kept it on one line.

**Acceptance checks** (`checks.md`). Both pass now, and both fail against the base commit's files:
- The three docs stay within 100 columns.
- Each factory agent names `/sdlc-factory:land` and no longer uses the old `/sdlc:ship` phrasing.

**Left in `notes.md`**
- The builder quotes `templates/checks.md`'s note, which still says `/sdlc:ship` reruns the checks. The fix belongs in the template itself.
- A shared test helper for reading wrapped `>` quotes.

No decisions raised.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_registry.py::test_contributing_names_every_own_script_command -q
$ uv run --group dev ruff check tests/test_skills.py tests/test_registry.py && uv run --group dev ruff format --check tests/test_skills.py tests/test_registry.py
$ python3 -I /tmp/b304/long.py plugins/factory/agents/*.md && echo agents-ok
$ uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_registry.py tests/test_prompts.py tests/test_nothing_local.py tests/test_factory_docs.py tests/test_factory_depth.py tests/test_modules.py tests/test_surface.py tests/test_windows.py tests/test_factory_agent.py
$ python3 -I /tmp/b304/same_words.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md && sh /tmp/b304/check0.sh && sh /tmp/b304/check1.sh && git status --short

The red gate is fixed: `tests/test_update.py` passes again (29 tests), and only `docs/REFERENCE.md` changed.

**What the gate showed:** one failure, `tests/test_update.py::test_reference_says_the_hook_carries_setup_s_line`. The rewrap had broken one paragraph in *After an update* in two ways:
- It split "no release line" across two lines, so the test, which reads the phrase as written, couldn't find it.
- It collapsed the double space inside the code span `sdlc setup: set up with 1.10.0, the plugin is 1.11.0  /sdlc:setup`. That double space is part of the line the hook actually prints. My word comparison ignored whitespace, so it didn't catch this.

**The fix:** I rewrapped that paragraph by hand. "no release line" is back on one line, and the code span is on a line of its own with the double space restored.

**Making sure it wasn't happening elsewhere:** I wrote a new check, `/tmp/b304/doubles.py`, that looks for any double space in the base commit's version of the three rewrapped files that is now gone. It found none in any of them. The same-words comparison and both acceptance checks still pass.

No change to `plan.md` or `notes.md`. No decisions raised.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_update.py
$ python3 -I /tmp/b304/same_words.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md && python3 -I /tmp/b304/doubles.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md && sh /tmp/b304/check0.sh && sh /tmp/b304/check1.sh
