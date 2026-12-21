---
id: 514
slug: tests-502-left
tier: 2
impact: none
stage: shipped
created: 2026-12-21
opened: 2026-12-21T15:27Z
updated: 2026-12-22
shipped: 2026-12-22
idea: [2026-12-20-43, 2026-12-20-46, 2026-12-20-50]
depends_on:
serves: [O6]
origin: self
---

# 514 — The tests 502 left: a seed's preview, the docs reviewer's prompt, and the board's page-text tests

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

502-tests-that-can-fail went through the suite asking of each test whether it could ever fail, and
carried three things forward that it left undone. Each is a place where the suite says less than it
seems to.

- **A seed's preview and its question disagree (2026-12-20-43).** `seed_preview()` in
  `plugins/factory/scripts/factory.py` calls `build_preview(start, check)` without `sensitive`, so
  a seed's preview never names the docs-only round, while its question (`seed_question()`, given
  `_sensitive(main, base)`) does. A change's question and preview agree on it since 210; a seed's
  don't, so the yes on a seed approves a run whose preview leaves out a round the question names. No
  test calls `cmd_seed_start` with `[review] sensitive` on the base, which is how it went unseen.
- **The docs reviewer's prompt is tested in pieces (2026-12-20-46).**
  `tests/test_factory_docs.py::test_the_prompt_names_the_docs_and_their_stale_lines` calls
  `docs_prompt()` alone. Nothing shows that `cmd_agent` adds that text to the docs reviewer's
  session prompt (`if role == "docs" and task in reviewing …: prompt += docs_prompt(...)`), so the
  line could be deleted, or its task list narrowed, with the suite green.
- **About 38 of the board's tests read the page as text (2026-12-20-50).** Tests in
  `tests/test_board.py` read `scripts/board.html` with `read_text()` and assert that a fragment is
  `in page`. The audit 502 ran named them a softer pattern: they fail when a pinned line is
  reworded, but pass when the behaviour behind it breaks, since a fragment can stay in the file
  while the function that uses it no longer runs it. 502 rewrote two of them (its R5 and R9) to run
  the function under node through the file's existing harness (`_run_cards`), and left the rest out
  of scope as a large job.

## Outcome

- A seed's preview names the docs-only round whenever its question does, and a test that runs
  `start` on a seed with `[review] sensitive` on the base fails if the preview leaves it out.
- A test runs the docs reviewer's session prompt as `cmd_agent` builds it and fails when the
  `docs_prompt()` text is missing from it, for each task that reviews.
- Each board test that read the page as text either runs the code it is about (under node, through
  the harness, as 502's R5 and R9 do) or is shown to pin text that is itself the contract, so it
  stays as it is, and the change's notes say which. Each rewritten test is shown to fail on a
  mutation of the line it protects, recorded as 502 recorded its own.
- `./check.sh` passes, and the suite takes no longer than the rewrites need.

## Adds or removes

It adds one argument to one call (`seed_preview()` passes `sensitive` on to `build_preview()`), and
it adds no other rule or field: everything else is tests, rewritten or added. A rewritten board test
replaces the text check it was, never sits beside it. Removing a test whose rule another test
already pins, named, is allowed, as 502 allowed it.

## Affected

- **Area:** the factory's seed path, its agent prompts, and the board's tests.
- **Files & components:** `plugins/factory/scripts/factory.py` (`seed_preview()`, the call alone),
  `tests/test_factory_seed.py` or a test file beside it, `tests/test_factory_docs.py`,
  `tests/test_board.py`.
- **Downstream:** the person who reads a seed's preview at its build question; otherwise nothing
  reads tests but the gate.
- **Contracts:** the build question and preview agree (210), which a seed's preview now keeps
  too. `scripts/board.html` builds every node with `textContent`, never from a string of HTML
  (AGENTS.md, *The board*): unchanged, since the page is not edited.

## Constraints

- The board's page is not changed: what it shows, its wording and its code stay as they are. A
  test that can only be rewritten by editing the page is listed in the notes instead.
- No test is made slower than its rewrite needs, and node is used only through the harness the file
  already has.
- Every test removed names the test that pins its rule instead.
- The audit file stays uncommitted, as in 502.

## Open questions

- ~~Which of the ~38 page-text tests pin text that is itself the contract (a label the docs quote,
  a sentence a skill names), and so stay as they are?~~ Resolved: the spec sets the rule (R8) and a
  notes table decides each of the ~55 tests that read the page (R5).
- ~~Is the docs-prompt test better at the `cmd_agent` level (a fake `claude` reading its prompt) or
  by factoring the prompt's assembly into a function both `cmd_agent` and the test call?~~ Resolved:
  at the `cmd_agent` level, with a stand-in `_claude` (R3).
- ~~Do the board rewrites fit in one change, or should the spec split them by section of the page?~~
  Resolved: one change, the work ordered by section of the page.
