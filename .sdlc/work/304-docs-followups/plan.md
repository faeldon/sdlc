---
id: 304
slug: docs-followups
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 304 — Rewrap the remaining long lines, complete CONTRIBUTING's own-script list, and name the landing in the agents' prompts · plan

> The builder's plan for this Tier 1 change, written after reading the code: what it touches, in
> what order, what proves it, and what a revert leaves behind.

## Files to change

- `docs/REFERENCE.md`, `plugins/factory/README.md`, `plugins/factory/skills/build/SKILL.md`:
  rewrap every prose line past 100 columns (53, 19 and 25 lines as found), outside fences, tables
  and frontmatter. Each long line is refilled from where it starts, joining the next lines of its
  paragraph only until a filled line ends where an original one did, so the diff stays near the
  long line. Continuation lines keep the paragraph's indent (a list item's text column, a `> `
  quote's prefix), and no line is broken before a token that would start a list, heading, quote
  or table. A scratch script outside the repo does the refill; the check is that each file's text,
  with whitespace collapsed, is the same before and after.
- `docs/CONTRIBUTING.md`: add `resolve`, `run-cases` and `gate` to the own-script sentence, in
  `OWN_SCRIPT_CMDS`'s order.
- `tests/test_registry.py`: a test reading `OWN_SCRIPT_CMDS` against CONTRIBUTING's sentence.
- `plugins/factory/agents/{builder,approver,arbiter,reviewer-code,reviewer-docs,reviewer-behaviour,reviewer-test,reviewer-ui,reviewer-ux}.md`:
  where a person reads the agent's work, name the landing's question (`/sdlc-factory:land`), with
  `/sdlc:ship` only for a change shipped by hand. Lines that already mean a hand ship stay
  (approver's "keeps the change out of the landing, for `/sdlc:ship`"), and so does the builder's
  copy of `templates/checks.md`'s note, which is that file's text, not the agent's claim.
  The builder's and approver's frontmatter `description` named `/sdlc:ship` the same way and are
  reworded too.
- `tests/test_skills.py`: the build skill's two quoted questions are now wrapped `>` lines, so the
  two tests that read the question whole
  (`test_the_build_verifies_before_rework_and_states_its_depths`,
  `test_the_script_gates_each_build_before_any_reviewer`) drop the `>` markers before joining.
  `reviewer-behaviour.md` keeps `**Never run them yourself**` on one line, as its pin reads it.
- `.sdlc/work/304-docs-followups/checks.md` (new): the 100-column rule over the three files, and no
  factory agent naming `/sdlc:ship` alone as where its work is read.

Reused: 295's 100-column check (its `checks.md`), extended to skip table rows. The core agents in
`agents/` are spawned by `/sdlc:ship` itself, so their wording is already right and stays.

## Work order

1. CONTRIBUTING's list: the test first (red on the three missing names), then the sentence.
2. The agents' prompts: reword each mention; run the prompt tests (`tests/test_prompts.py`,
   `tests/test_factory_agent.py`) and 295's agents check. No recorded prompt in `tests/prompts/`
   names `/sdlc:ship`, so none changes.
3. The rewrap, one file at a time, each checked for unchanged words and the 100-column rule; then
   the tests that read those files (`tests/test_skills.py`, `tests/test_feature_map.py`,
   `tests/test_defaults.py`).
4. `checks.md`.

## Tests

- CONTRIBUTING's list: `tests/test_registry.py::test_contributing_names_every_own_script_command`.
- The rewrap and the agents' wording are only undone by a revert: acceptance checks in
  `checks.md`, plus the whitespace-collapsed comparison run while building.
- Nothing a skill or the script does changes: the existing suite, run by the gate.

## Rollback

Docs, prompts and one test only: `git revert` undoes all of it. Nothing is written outside the
repo.
