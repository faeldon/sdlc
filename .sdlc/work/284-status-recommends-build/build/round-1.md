With the factory enabled, `status` now names `/sdlc-factory:build <id>` for a seed and for a theme's group of ideas. With it off, it names `/sdlc:intent` as before. Everything is uncommitted. The new and touched tests pass: 824 across 7 files. I didn't run the full suite and left that to the gate.

**Slices built**
1. **The seed's command.** `scripts/sdlc.py` has a new `seed_command(rows, factory, ignored)`. `next_up()` checks once whether the factory is enabled and whether `.sdlc/work/` is ignored, then uses the result for each seed row and each theme group. It names:
   - build when the factory is on and every row has a register id;
   - intent otherwise;
   - `/sdlc:setup` when `.sdlc/work/` is ignored;
   - `fix <id>'s Issue: line (#N) first` when an `Issue:` line isn't `#N`.

   The nits lines ("pay down the [theme] nits") stay intent's, since build can't take free words. They also turn into `/sdlc:setup` when the folder is ignored. The intent's constraint about waiting for 285 no longer applies: 285 has landed, so build takes groups and `worktree_setup`.
2. **The theme group.** `_next_themes()` now takes the command chooser as a parameter, so `status --all` names build for a theme's ideas when the factory is on.
3. **The pin against build.** A test checks that status names build for a seed or group exactly when the factory's own `cmd_seed()` accepts it, and names a fix exactly when `cmd_seed()` refuses it. Cases: one seed, groups, a bad `Issue:` line, an ignored folder.
4. **Skills and docs.** The idea, bug and triage skills (description, next-action step, Out of scope) and status's `SKILL.md` now defer to "the command `status` names". README, REFERENCE and PROCESS name build for a seed when the factory is on.

**Tests added**
- `test_next_up.py::test_a_seed_names_build_with_the_factory_on`: build with the factory on, intent with it off.
- `test_next_up.py::test_a_seed_neither_path_opens_names_its_fix`: a malformed `Issue:` names its fix whether the factory is on or off; an ignored folder names `/sdlc:setup`, nits included.
- `test_next_up.py::test_status_all_names_build_for_a_theme_with_the_factory_on`: the group line, a single seed's line, and the nits line staying intent's.
- `test_factory_seed.py::test_status_names_build_only_where_seed_takes_it`: the pin above. I removed the `Issue:` rule from `seed_command()` for one run and saw this test fail, then put it back.
- `test_skills.py::test_no_skill_names_intent_as_the_only_way_from_a_seed`, for status, idea, bug and triage.

The three `test_next_up.py` tests and the four skill cases failed before the code was written.

**Existing tests changed**
- `test_next_up.py` and `test_inbox.py` now hold the factory off for every test. Without that, a machine with the factory enabled in `~/.claude/settings.json` would change their expected commands.
- `test_skills.py::test_status_reads_next_up_s_two_groups` checked for the old wording `(/sdlc:intent <id> <id>)`. It now checks for the new wording.

**`plan.md`:** written before the code, and still matches what was built.

**`notes.md`:** two unticked items.
- Status still names build for a seed that another seed's draft folder already holds; build refuses it with "build it there".
- A theme group still takes only its ideas, though build now accepts bugs and nits in a group too.

- DECISION: [default] Show only the one command, with no "or `/sdlc:intent` by hand" beside it? Going ahead with one command unless told otherwise.
  - OPTION: one command: matches the intent's "names the one command"; intent is still reachable and documented
  - OPTION: build plus an intent alternative: shows both ways; a longer line, and two commands where the point was one question
  - WHY: the intent's open question; one command keeps status's line, and its `command` field, a single value
- DECISION: [default] Keep the nits line as `/sdlc:intent pay down the [<theme>] nits` with the factory on? Going ahead with intent unless told otherwise.
  - OPTION: keep intent: the line is free words, which build can't take
  - OPTION: build with the theme's nit ids: one question; but it hands build a fixed list of cost-S nits that intent would have chosen from
  - WHY: build takes ids, and the nits line names none
- DECISION: [default] Name build whichever checkout `status` runs from, even though build's seed path runs only from the main checkout on the base branch? Going ahead unless told otherwise.
  - OPTION: name it anywhere: the command is the same, and the person runs it from where build says
  - OPTION: name intent outside the main checkout: never shows a command that would be refused there; but the same seed's command would change with the directory
  - WHY: where the command runs is the person's choice, not a property of the seed

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_next_up.py tests/test_inbox.py tests/test_factory_seed.py tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_modules.py
$ uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py tests/test_inbox.py tests/test_factory_seed.py tests/test_skills.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py tests/test_inbox.py tests/test_factory_seed.py tests/test_skills.py
