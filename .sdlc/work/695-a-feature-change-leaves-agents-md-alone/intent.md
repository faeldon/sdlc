---
id: 695
slug: a-feature-change-leaves-agents-md-alone
tier: 1
impact: none
stage: shipped
created: 2026-12-31
opened: 2026-12-30T16:15Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-30-21
depends_on:
serves: [O5]
origin: self
---

# 695 — A feature change doesn't have to edit AGENTS.md

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`AGENTS.md` loads into every session and every factory agent here. 579 cut its *Architecture* section
to a map, but changes still have to edit it: 22 of the 123 landed since, 9 of them among the last 30.
Each edit is another conflict for a landing train to settle, another doc for a reviewer to find false,
and usually a longer file for every later session to read.

Those 22 edits mostly landed in the same few places, and each is a list or a count kept a second time:

| Where | Changes that edited it | Where the same thing is already kept |
|---|---|---|
| *Writes before a WAIT*: "Eleven", each one named | 5 | the docstring of the function that writes |
| *Updates*: the "six writes made with no WAIT" | 5 | beside each cache's name in the code |
| *Only the named steps push*: every function that pushes | 5 | `tests/test_skills.py`, which holds the exact callers |
| *Landing through a pull request*, step by step | 3 | `land_change.py`'s docstring, REFERENCE.md |
| *Skills*: every skill that writes | 3 | `tests/test_skills.py` |
| *The factory*: which command starts a session | 3 | the factory README, `factory.py`'s docstrings |
| *Modules loaded by path*: every module's name | 2 | CONTRIBUTING.md's *Layout*, one row each |

For some of them the edit isn't even a choice. `test_agents_md_names_every_state_write` wants each
cache's name and the words "six writes" in the file, `test_the_docs_name_every_factory_module` wants
every factory module, and `test_the_docs_point_to_the_landing_modules` and
`test_agents_md_names_every_core_agent` want theirs. A new module, cache or agent fails the gate until
`AGENTS.md` is edited too.

- **Moves O5:** a change reads a shorter `AGENTS.md` at every stage, and most changes no longer touch
  it.

## Outcome

- A change that adds a module, a cache, a core agent, a write before a WAIT, or a caller of a push
  passes the gate without editing `AGENTS.md`. Each is still held by a test, against the place it is
  kept.
- `AGENTS.md` still says each rule those lists stood for: what may be written before a yes and why,
  what may push and how, that modules are loaded by path and bound. It says where each list is.
- Nothing a reader can learn from today's file is lost: each sentence cut is already said where its
  pointer leads, or is moved there.
- `notes.md` lists the 22 changes and says of each whether it would still have to edit the new file.
  At most 7 would.
- The file is shorter than its 478 lines, and `./check.sh` passes.

## Adds or removes

It removes: second copies of lists, the counts beside them, and the tests that keep the copies in
step. Where a docstring lacks something the list said, that sentence moves into it. A hook or a test
that refuses edits to `AGENTS.md` was set aside, since a change that alters a rule should edit it.

## Affected

- **Area:** the contributor docs, docstrings and the tests that pin them. No behaviour.
- **Files & components:** `AGENTS.md` (*Architecture* and *Invariants the tests enforce*); docstrings
  and comments in `scripts/` and `plugins/factory/scripts/`; `docs/CONTRIBUTING.md`, and
  `docs/REFERENCE.md` or the factory README only where a pointer leads; the tests that read
  `AGENTS.md`, in `tests/test_modules.py`, `tests/test_factory_docs.py`,
  `tests/test_factory_seed.py`, `tests/test_skills.py`, `tests/test_host_cases.py` and
  `tests/test_feature_map.py`.
- **Downstream:** every session and factory agent in this repo. No host reads the file.
- **Contracts:** `[docs] policy` is `AGENTS.md`, so `/sdlc:spec` and the reviews read the invariants
  from it: every invariant stays there as a rule. The caps on the map's size stay.

## Constraints

- No rule is dropped or loosened, and no guard is weakened: what a test holds today it still holds,
  only against another file.
- Docstrings, comments, docs and tests only. No code runs differently.
- *Nothing public names the agent*, *Commands* and *Design rule* stay as they are.
- A pin on a phrase in `AGENTS.md` moves with the phrase, in the same change. None is deleted without
  its fact being held somewhere else.

## Approach

Go through the table above, then the rest of the file, block by block. Ask of each sentence: is it a
rule, or is it what a change did? A rule stays, in as few words as it takes. Anything else goes where
its pointer leads.

1. **Writes before a WAIT.** Keep the rule: each is a named exception, whose docstring says why it
   decides nothing the yes hasn't seen, and never a stash or a merge of the base. Drop the count and
   the list. Give every function on today's list the same searchable words in its docstring
   (`a write before its WAIT, by a named exception`), so one `git grep` prints the list. A test holds
   that each of today's functions carries them.
2. **Writes with no WAIT at all.** The same, for the caches: the rule and the words to search for in
   `AGENTS.md`, and the reason beside each constant. `test_agents_md_names_every_state_write` reads
   the constants instead.
3. **Pushes.** Keep who may push in terms of rules: only the script, never a skill; the base branch
   never forced; a forced push only with a lease and only to the plugin's own branches; ship never.
   Point at `test_only_the_named_steps_push`, which already holds every caller.
4. **Modules, core agents and the skills that write.** Keep how a module is loaded and bound, and
   point at CONTRIBUTING.md's *Layout*, the factory README's *Mechanism*, `agents/` and the test's own
   list. Their tests keep holding those places and stop reading `AGENTS.md`.
5. **The other blocks** (*Landing through a pull request*, *The factory*, *Autopilot*,
   *Retrospectives*, *Setup*, *The register*): keep the boundary and what a session must not break,
   and cut the steps, field names and change numbers that the pointer already gives.

Before cutting a sentence, find it where the pointer leads. Where it isn't there, move it in the same
words. Then go through the 22 changes, by `git log -- AGENTS.md` since 579, and write the table into
`notes.md`.

## Open questions

- Two open groups are about to change nearby text (`2026-12-30-69` and `739`). Whichever lands second
  resolves it. Is that fine? Recommended: yes, since neither has edited `AGENTS.md` so far.
