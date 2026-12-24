---
id: 547
slug: closing-list-markers-and-board-alias
kind: plan
created: 2026-12-24
updated: 2026-12-24
---

# 547 — Closing keywords before a list marker, and the board's issue links through an SSH alias · plan

> The change is Tier 1, so the intent's Approach is its spec; this is the work order, written after
> reading the code.

## Files to change

- `scripts/trackers/github.py`: `CLOSING_PAIR_RE` takes three more things between keyword and
  reference; `defused()` runs to a fixed point, since `fixes [#12](<issue URL>)` holds two
  references. New `issues_url(url)`, reusing `_alias_path()`; the pattern of a github.com URL moves
  out of `_remote_of()` so both read it.
- `scripts/board.py`: `_issue_base()` asks the tracker, `GITHUB_RE` goes, and the answer is kept in
  memory by URL, since the page polls every 2 seconds and `ssh -G` can take up to `SSH_TIMEOUT`.
- `tests/test_pull_request.py`, `tests/test_board.py`.
- `tests/in_process.py`: the board's new cache, emptied before each in-process call.
- `docs/CONTRIBUTING.md` (*Writing a tracker*: `issues_url`), `docs/REFERENCE.md` (*Trackers*: the
  alias counts for the board's links too).

## Work order

1. The shapes: tests, then the pattern and `defused()`.
2. The board's links: tests, then `issues_url()` and `_issue_base()`, then the docs.

## Tests

- Outcome 1: `test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused`, a case per shape, and
  new cases in `test_prose_with_no_pair_is_sent_as_it_is` for what stays as it was.
- Outcome 2: `test_the_issue_link_reads_the_remote_as_the_tracker_does` with a fake `ssh`, and the
  existing issue-link test for a plain remote.
- Outcome 3: `ssh -G` alone is run, once per remote (the same test reads the fake's log); the
  board's existing no-write tests stand.

## Rollback

`git revert` covers it: no data is written and nothing is published.
