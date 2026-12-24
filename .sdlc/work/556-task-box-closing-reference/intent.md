---
id: 556
slug: task-box-closing-reference
tier: 1
impact: patch
stage: shipped
created: 2026-12-24
opened: 2026-12-24T14:16Z
updated: 2026-12-24
shipped: 2026-12-24
idea:
depends_on: []
serves: [O2]
origin: self
---

# 556 — A closing keyword before a task-list box still has its reference quoted

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`defused()` in `scripts/trackers/github.py` puts in backticks every reference a closing keyword
stands right before, so a pull request that quotes somebody's prose (an intent, a review's notes)
closes nothing by it as it merges. Since 547, `CLOSING_PAIR_RE` lets a list's markers at a line's
start stand between the two (`LIST_MARKERS`: `-`, `+`, `*`, `1.`, `1)`, a quote's `>`), but not a
task list's box after the marker. So `Fixes:\n- [ ] #12` and `Fixes:\n- [x] #12` are sent as they
are, and if GitHub reads the keyword through the box, merging the pull request closes issue #12,
which may be somebody else's and not done. Nit 2026-12-24-14, left by 547: the intent named list
markers alone, and the box was never tried on GitHub.

## Outcome

- `defused("Fixes:\n- [ ] #12")` gives ``Fixes:\n- [ ] `#12` ``, and the same for `[x]` and `[X]`,
  after each marker `LIST_MARKERS` takes (`-`, `+`, `*`, `1.`, `1)`, under a `>` and indented), and
  for each reference form `REFERENCE` takes (`#12`, `o/r#12`, `gh-12`, an issue URL).
- A second pass adds nothing, and only backticks are added.
- What isn't a box stays as it was: a `[` that opens a link's text is still read as `LINK_TEXT`,
  and `see\n- [ ] #12`, with no keyword, is left alone.
- **Moves O2:** a pull request the plugin writes never closes an issue by a task list it quotes.

## Adds or removes

Adds an optional task box, `\[[ xX]\]` and its white space, after each list marker in
`LIST_MARKERS`. Nothing underneath would do instead: the pattern errs towards a match, so the box
has to be one of the things it lets stand between a keyword and its reference.

## Approach

In `scripts/trackers/github.py`, widen `LIST_MARKERS` so each marker may be followed by a task
box, `[ ]`, `[x]` or `[X]`, then white space, before the reference; keep the comment above it
saying what stands between the two, now with the box. Add the cases above to
`test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused` in `tests/test_pull_request.py`
(each with its `sent`, and the second pass), and `see\n- [ ] #12` to the test of what stays as it
was beside it. Run `uv run --group dev pytest tests/test_pull_request.py -q -k defused`. Whether
GitHub closes an issue through a box can't be told offline, and needn't be: the quoting errs
towards a match, so the box is quoted either way.

Nits taken in: 2026-12-24-14.
