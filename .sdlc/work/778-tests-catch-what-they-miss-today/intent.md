---
id: 778
slug: tests-catch-what-they-miss-today
tier: 1
impact: none
stage: shipped
created: 2026-12-31
opened: 2026-12-31T01:09Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-31-11, 2026-12-31-12]
depends_on:
serves: none
origin: self
---

# 778 — The tests catch three things they miss today, and the suite passes inside an agent's session

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Five gaps in the tests. The code they cover works today; what's missing is the test that would say so if it
broke, or a test that runs everywhere.

- **A new write before a WAIT can go unlisted** (nit `2026-12-31-8`). `tests/test_modules.py` keeps two lists of the
  writes made before a WAIT, or with none, and checks that each one says so in the words AGENTS.md gives. It
  never looks the other way: a write that carries the words and isn't on a list passes. AGENTS.md also says
  `git grep` for the words prints the list. It misses four of the 19, whose words wrap over two lines.
- **A stranger's comment copying an entry has no test at close** (nit `2026-12-31-10`). When a close is finished on
  another clone, it finds an entry it already filed by its text. Only a member's comment may count. The rule
  holds, but no test of that step would fail if it broke.
- **One fill in the retrospective has no test of its own** (nit `2026-12-31-27`). The retrospective reads the details
  of an old bug fix from GitHub and uses them in four places. For the rework figures by version, removing the
  fill fails no test.
- **The factory tests' `_git` is written three times** (`2026-12-31-11`). `tests/land_helpers.py` and
  `tests/train_helpers.py` each repeat the one in `tests/factory_helpers.py`, differing only in naming
  `encoding="utf-8"`, which the Windows rule asks for.
- **Six tests fail inside an agent's session** (`2026-12-31-12`). With `SDLC_FACTORY_AGENT_SESSION` set, five test
  functions in `tests/test_train_lifecycle.py` and
  `test_a_put_back_change_takes_its_patch_into_its_landing_commit` in `tests/test_train_gate.py` fail. A builder that
  runs them sees failures it didn't cause. In the first file, the module fixture `made` begins a train before
  the fixture that clears the variable runs. In the second, the test's own `monkeypatch.undo()` puts it back.

## Outcome

- A write whose docstring or comment carries either phrase and isn't on its list fails the gate, naming the file
  and the write. Today's 19 pass. A phrase that wraps over lines counts.
- AGENTS.md no longer says a plain `git grep` prints the whole list, and says the test compares both ways.
- With the filed entry's comment written by someone who isn't a member, a close finished on another clone files
  the entry again under a fresh id, and a test says so. It fails when that comment is trusted.
- A test fails when the retrospective's fill before `rework_splits()` is removed, and only that fill.
- `_git` is defined once for the factory's landing and train tests, in `tests/factory_helpers.py`, with
  `encoding="utf-8"`.
- `tests/test_train_lifecycle.py` and the put-back test pass with `SDLC_FACTORY_AGENT_SESSION` set, and without it.
- No plugin script changes. `./check.sh` passes.

## Adds or removes

Adds a reverse check to two existing tests and two new test cases. Removes two copies of `_git`. The lists stay:
a list built from the scan alone would pass when a write lost its words, which is what the lists catch today.

## Affected

- **Area:** the tests, and one paragraph of AGENTS.md.
- **Files & components:** `tests/test_modules.py`, `tests/test_register_github.py`, `tests/test_bugs.py`,
  `tests/factory_helpers.py`, `tests/land_helpers.py`, `tests/train_helpers.py`, `tests/test_train_lifecycle.py`,
  `tests/test_train_gate.py`, `AGENTS.md`.
- **Downstream:** whoever adds a write before a WAIT, and every agent that runs the train's tests. No host sees
  any of it.
- **Contracts:** none.

## Constraints

- A write with no words at all still passes the scan: nothing in the source tells it apart. The test's docstring
  says so rather than claiming more.
- The skills word their own exceptions differently and are held by `tests/test_skills.py`: they stay out of the
  scan.
- What each existing test proves stays the same.

## Open questions

- ~~Do the other test files' copies of `_git` go too?~~ Resolved: no. Another 61 files define one of their own, several of
  them different on purpose. This takes the two that the landing and train helpers repeat.

## Approach

Nits taken in: 2026-12-31-8, 2026-12-31-10, 2026-12-31-27.

**The two lists.** In `tests/test_modules.py`, scan the plugin's scripts (`scripts/`, `scripts/trackers/`,
`plugins/factory/scripts/`) with the helpers already there (`_tree()`, `_lines()`, `_said_of()`): each top-level
function's docstring and each top-level constant's comment, spaces squeezed. Compare what carries each phrase with
its list, both ways. A small made-up source holding an unlisted write proves that the scan finds one. Then correct
AGENTS.md's two paragraphs.

**The stranger's comment.** Beside `test_another_clone_finishes_a_renamed_entry_once`, the same finish with the filed
comment's association set to `NONE`. The fresh id skips the one the comment names, since an id seen on GitHub is
never given again. No existing assertion changes.

**The retrospective's fill.** In `tests/test_bugs.py`, a fixture whose reworked change closed with a plugin version, its
fix within 28 days, and a retrospective dated more than 28 days after that version's newest change, asserting the
version's row counts the link.

**`_git`.** `factory_helpers._git` names the encoding; the two helpers import it, so no test file changes its import.

**The agent's session.** `made` clears the variable itself with `pytest.MonkeyPatch.context()`, as
`tests/test_deploy_lifecycle.py` does. The put-back test undoes only the two stand-ins it set, in a context of its
own. Check both with the variable set.
