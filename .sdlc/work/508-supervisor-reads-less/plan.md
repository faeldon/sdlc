---
id: 508
slug: supervisor-reads-less
kind: plan
created: 2026-12-21
updated: 2026-12-21
---

# 508 — The supervisor reads less: a new order of picks, orienting.md printed by its hook, and build and land split into a core and side files · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `cmd_instruct_hook()` prints R13's line and
  `orienting.md`'s text before the open instructions, R14's fallback on a failed read; its
  docstring and the `SESSION_PROMPTS` comment say it prints the file (R16).
- `plugins/factory/prompts/orienting.md`: *The order of picks* rewritten as four groups and ten
  picks with four rules (R11); *Recording instructions* gone, *How to check* cut to what the build
  skill doesn't say plus a pointer to `skills/build/words.md`, the example update gone, *Status is
  one input*, the opening note and *After a summary* reworded (R12); pick 2 names a design
  conversation still open, and four rules for conversations follow the four rules (R18, added by
  D2).
- `plugins/factory/skills/build/SKILL.md`: the branches moved out, each replaced by a pointer
  sentence (R1, R3, R7); *Keep the person oriented* reworded (R15); Step 2 touched only by the
  cross-reference rewrites R4's check lists.
- `plugins/factory/skills/build/{seed,patch-round,hold,rerun,park,answers,words}.md` (new): the
  text the spec's Design assigns each, moved whole, cross-references reworded.
- `plugins/factory/skills/land/SKILL.md`: *Resuming*, the stop list, the after-summary paragraph
  and the cases' run moved out (R2, R3); Step 0 reworded (R15).
- `plugins/factory/skills/land/{cases,resume}.md` (new).
- `scripts/retro.py`: `prose_metrics()` gains `factory_skills` when `_factory_in_play(home)`,
  one inner function for both passes (R10).
- `plugins/factory/hooks/hooks.json`: `description` says the hook prints the file (R16).
- Docs (R16): `AGENTS.md`'s factory paragraph, `plugins/factory/README.md`'s *The supervisor keeps
  you oriented*, `docs/REFERENCE.md`'s instructions paragraph and its retro `prose` sentence,
  `docs/FEATURES.md`'s `orienting` entry, `skills/retro/SKILL.md`'s `prose` line.
- Tests:
  - `tests/test_supervisor.py`: the hook test rewritten as
    `test_the_hook_prints_orienting_and_is_silent_in_an_agents_session`, with R14's case (R13, R14).
  - `tests/test_skills.py`: new `test_the_factory_build_and_land_skills_stay_under_their_budgets`
    (R8); the hook test's docstring (R16); assertions on moved text read `_skill_text()` (R9).
  - `tests/test_retro.py`: new `test_prose_counts_the_factory_s_skills_where_it_is_in_play` (R10).
  - `tests/test_factory_docs.py`, `test_factory_loop.py`, `test_factory_seed.py`,
    `test_holding.py`, `test_land.py`, `test_factory_decisions.py`: each assertion on moved text
    reads the skill whole (a local `_skill_text()` copy) or the side file it moved to (R9).
- `.sdlc/work/508-supervisor-reads-less/checks.md` (new): the acceptance checks R1 to R6, R11,
  R12, R15, R16, R18 and R9's assertion count name.

Reused rather than re-derived: `_side_files()`/`_skill_text()` in `tests/test_skills.py` (copied
locally where a test file needs it, since test files don't import each other);
`sdlc.bash_commands()` and `size()` in `prose_metrics()`; `_skill_dirs()`'s factory root
(`sdlc.PLUGIN_DIR / FACTORY_DIR / "skills"`); `open_instructions()` in the hook, unchanged.

## Work order

1. **The hook (R13, R14).** Rewrite the supervisor test first (red on the old first line), then
   `cmd_instruct_hook()`. Prove it can fail by dropping the file's text from `out`.
2. **`orienting.md` (R11, R12).** Write the *The order of picks* and *orienting.md trimmed*
   checks, then the file. The hook test from slice 1 still holds, since it reads the file it
   prints.
3. **`retro`'s `factory_skills` (R10).** The test first (red on a missing key), then
   `prose_metrics()`. Before build's split it sees build with no `branches`; the test asserts the
   seven side files, so it goes green only after slice 4. Write it now, assert after slice 4.
4. **Build's split (R1, R3, R4, R5, R6, R7, R15).** Move each branch into its side file, one file
   at a time, running `test_skills.py` after each (the side-file, rule and verdicts-steps tests).
   Then the checks.md sections for build, and the tests in the R9 list that read build's text,
   switched to the joined text or the side file.
5. **Land's split (R2, R3, R4–R6, R15).** The same for `cases.md` and `resume.md`.
6. **Budgets (R8).** Measure the two `SKILL.md` files, set each ceiling to the next 500 bytes
   above, write the test, prove it fails with the ceiling lowered.
7. **Docs (R16).** Each doc that says the hook names or points, reworded; `prose` lines name
   `factory_skills`; the *No doc says the hook points* check.
8. **Conversations (R18, added by D2).** The *The rules for conversations* check first (red on
   the file as it stood), then pick 2's clause and the four rules in *The order of picks*, outside
   *The update*, which R12 keeps as it was.

### As built: where the build departs from the plan and the spec's Design

- **The ceilings (R8).** Every piece the Design assigns a side file was moved, and what the Design
  keeps in `SKILL.md` still came to 47.3 KB for build before any pointer, and 32.9 KB for land:
  past R8's "never above 45,000" and "31,000". The ceilings are the sizes left, 50,565 and 32,892
  bytes, rounded up: 51,000 and 33,000. Raised as a `[default: spec]` decision in the round's
  report; meeting the caps would mean moving text the Design keeps (Step 1's design notes and file
  list, the mend paragraph, or land's *What the loop does*).
- **"Show each wait with its measure"** stays in `SKILL.md`, at the end of *What the change waits
  on*: it binds every wait, a change past its first builder included, which `hold.md` alone
  wouldn't reach. The rest of the Design's hold range is in `hold.md`.
- **Pointers beyond the seven sentences.** Step 3 opens with one ordering paragraph (Fable's record,
  the hold's answer and a seed's `open-seed` before `write-spec` or `stage`, and what a restart, a
  reask or an expired park runs before step 2), and the `gate`, `parked`, `move`, `amend`,
  `upgrade`, `spec` and `stop` bullets each keep one line naming the file their body moved to, so
  the loop's order reads in `SKILL.md`.
- **R6's check compares counts.** Build's fork point said `config` and `fresh` twice each (Step 0
  and the seed's S1; Step 0 and a released hold); each occurrence moved with its text, so the check
  is that every command occurs as often as it did, and no other.
- **R9's tests.** Where a test reads build's or land's text by position (a command before or after
  the WAIT, a Step's section), it reads the skill as a run does: `_as_run()` in
  `tests/test_factory_seed.py` and `_land_as_run()` in `tests/test_skills.py` splice each side
  file back where its text stood. The rest read the joined skill (`_skill_text()`,
  `_flat_skill()`) or the side file the text moved to.

## Tests

- R1, R2: `test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate` (unchanged) and checks.md
  *Build's side files*, *Land's side files*.
- R3: checks.md *Side files are read whole*.
- R4: checks.md *The WAITs are unchanged*.
- R5: checks.md *Frontmatter unchanged*.
- R6: checks.md *Every command said once*, plus the unchanged rule tests.
- R7: `test_the_build_skill_handles_every_step_verdicts_names` (unchanged).
- R8: `test_the_factory_build_and_land_skills_stay_under_their_budgets`.
- R9: the R9 test files green; checks.md *No assertion lost*.
- R10: `tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play`, and
  `test_prose_counts_each_of_the_plugins_skills` unchanged.
- R11: checks.md *The order of picks*.
- R12: checks.md *orienting.md trimmed*.
- R13, R14: `tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session`.
- R15: checks.md *The skills say the hook prints it*.
- R16: checks.md *No doc says the hook points*, and `test_the_factory_has_one_hook_after_a_summary`.
- R17: `factory.py check 508` (the whole gate).
- R18: checks.md *The rules for conversations*.

## Rollback

`git revert` undoes all of it: the change writes no data outside the repo, publishes nothing and
renames nothing another repo points at. A supervisor session running when it lands may hold the
old build skill's text in context until its next summary or invocation; nothing it does with it
writes differently.
