I've built the whole change except one step I'm not allowed to take: refreshing `.sdlc/setup.json` with `sdlc.py record`. The user-only guard refused it as a `/sdlc:setup` step, so I left it for you. Until it runs, the gate's `test_this_repos_setup_record_is_current` fails, because `guide/process.md` changed. Every other test I ran passes, and all seven `checks.md` checks exit 0. Nothing is committed.

**Slices built** (in the order of `plan.md`, which I wrote first):
1. **Repeat patches (R6).** A new helper, `indicators.repeat_runs()`, and `retro._subtraction()` add `simplicity.subtraction.repeats`. A path counts when 3 or more closed changes touched it within 7 days. Records, the register, `setup.json`, tests and hotspots are left out, and the count is null when the window has fewer than 3 changes.
2. **Rework chains (R7).** `indicators.rework_chains()` reads only the declared rework links, never blame's questions.
3. **Rules at each end of the window (R8).** `_rules()` reads with `git show` alone. It counts review bullets, host rules and required fields at the last retrospective and at the tip, and names each one added or removed. The guides and `templates/` count only in the plugin's own repo. With no start commit, `at_start` is null and the reason is given.
4. **Unmeasured, insight data and report (R9, R10).** `UNMEASURED` gains "the rule behind each stop" and "`start`'s refusals". `INSIGHT_DATA["Simplicity"]` now includes `simplicity.subtraction`. The report's Simplicity section shows the repeats, the chains and a rules table. `_simplicity_text()`'s new argument is optional, so existing callers are unchanged.
5. **Prose:**
   - `templates/intent.md` gains `## Adds or removes`.
   - The *Alternatives rejected* clause is in `templates/spec.md` and `spec-writer.md`.
   - `guide/process.md` gains `#### What a change could remove instead`.
   - The intent skill, `intent-writer.md` and the build skill's S2 now ask for the new section.
   - The retro skill gets a Step 0 line and a Process paragraph that turns findings into `Rethink` seeds.
   - `REFERENCE.md` and `FEATURES.md` document both.

**Tests added** (`tests/test_retro.py`): the 12 tests the spec names, plus `test_under_three_changes_the_repeats_are_not_counted`, which shows the count is null under 3 changes. All 13 failed first because the `subtraction` key and the new unmeasured entries didn't exist. After the code went in, the 6-or-more-changes test failed once more. That was a mistake in my fixture (3 of 6 is more than a third), so I changed it to 9 changes.

**Named runs, all unpiped:**
- The 20 retro tests matching the new figures: 20 passed.
- `test_retro.py`, `test_evals.py` and `test_retro_hosts.py` in full: 442 passed. `test_evals` covers R2.
- `test_defaults`, `test_skills`, `test_feature_map`, `test_surface` and `test_modules`, with the drift test left out: 847 passed. Run with that test included, it was the only failure.
- Ruff and the formatter are clean.

**`plan.md`:** step 5 now says `record` waits on you. `notes.md`: nothing left.

- DECISION: [blocking] Who refreshes `.sdlc/setup.json` for the guide edit? The guard refuses `sdlc.py record` to the builder because it is a `/sdlc:setup` step. Recommend the person runs `uv run --quiet --script scripts/sdlc.py record` in this worktree.
  - OPTION: the person runs `record` in this worktree, or `/sdlc:setup` — the gate goes green and the record is made by the step meant to make it; it needs the person to act before the gate reruns
  - OPTION: the builder edits `setup.json`'s guide hash by hand — no wait; but it does what the guard reserves for the person
  - OPTION: drop the guide block and state the principle elsewhere — no record needed; it breaks R5
  - WHY: R12 asks for `record`, and the guard's refusal says only the person may run it
- UNTESTABLE: none
- PERSON: R12: run `uv run --quiet --script scripts/sdlc.py record` from this change's worktree and check that `sdlc.py drift` reports nothing, the maintainer

## Evidence

```
$ uv run --group dev ruff check scripts/retro.py scripts/indicators.py tests/test_retro.py
$ uv run --group dev ruff format --check scripts/retro.py scripts/indicators.py tests/test_retro.py
$ uv run --group dev pytest -q -p no:randomly -n 1 tests/test_retro.py -k "repeat or chain or rules or unmeasured or subtraction"
$ uv run --group dev pytest -q -n 1 tests/test_retro.py tests/test_evals.py tests/test_retro_hosts.py
$ uv run --group dev pytest -q -n 1 tests/test_defaults.py tests/test_skills.py tests/test_feature_map.py tests/test_surface.py tests/test_modules.py --deselect tests/test_defaults.py::test_this_repos_setup_record_is_current
$ grep -q '^## Adds or removes$' templates/intent.md && tr -s '[:space:]' ' ' < templates/intent.md | grep -qF 'removing or changing something underneath'
$ tr -s '[:space:]' ' ' < scripts/sdlc.py | grep -qF '"headings": ("Problem", "Outcome", "Open questions"),' && ! grep -q 'Adds or removes' scripts/sdlc.py
$ grep -q 'Adds or removes' skills/intent/SKILL.md && grep -q 'Adds or removes' plugins/factory/agents/intent-writer.md && grep -q 'Adds or removes' plugins/factory/skills/build/SKILL.md
$ tr -s '[:space:]' ' ' < templates/spec.md | grep -qF "weigh the subtraction (removing or changing what's underneath)" && tr -s '[:space:]' ' ' < plugins/factory/agents/spec-writer.md | grep -qF "weigh the subtraction (removing or changing what's underneath)"
$ grep -q '^#### What a change could remove instead$' guide/process.md && test "$(grep -c 'What a change could remove instead' guide/process.md)" = 1 && ! grep -q 'What a change could remove instead' .sdlc/SDLC.md defaults/SDLC.md
$ grep -q 'simplicity.subtraction' skills/retro/SKILL.md && grep -q 'Rethink' skills/retro/SKILL.md
$ grep -q 'Adds or removes' docs/REFERENCE.md && grep -q 'simplicity.subtraction' docs/REFERENCE.md
$ ! uv run --quiet --script scripts/sdlc.py record
```

The last command is cited negated because a hook refused it before it ran. The hook said: "`sdlc.py record` is a step of /sdlc:setup, a skill only the person starts."

I fixed the one test the gate failed on, and the drift test is now green too.

**The fix:** `test_the_plugin_intent_keeps_the_sections_hosts_mirror` (in `tests/test_config_resolution.py`) pins the plugin intent template's `##` headings in order. R1 adds `## Adds or removes` after `## Outcome` on purpose, so I added it to the pinned list and changed the docstring to six sections. I left the template alone.

**Your decision:** you settled D1 by running `record` yourself, and `.sdlc/setup.json` now shows that change in the tree. `test_this_repos_setup_record_is_current`, the drift test that was the only expected failure last round, passes. Nothing in round 1's gate failed apart from this pin, so I changed nothing else.

**Something to know:** that test exists because a host may copy the intent's section list into its own tools. A host that does will see the new section once it takes this release. The intent's *Downstream* line already names this, so nothing new is decided here.

**Named runs:**
- The two tests above: 2 passed.
- The formatter check on the edited test file is clean.

The gate will rerun the full check, so I didn't run the suite myself. `plan.md` is unchanged, and `notes.md` has nothing.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_config_resolution.py::test_the_plugin_intent_keeps_the_sections_hosts_mirror tests/test_defaults.py::test_this_repos_setup_record_is_current
$ uv run --group dev ruff format --check tests/test_config_resolution.py
```
