---
id: 722
slug: posting-a-review-is-its-own-command-no-rule-allows
tier: 2
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-30T14:57Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-44
depends_on:
serves: none  # inferred: it guards a public act; no outcome in the product doc measures that
origin: self  # proposed from 2026-12-30-44
---

# 722 — Posting a pull request review is a command of its own, which no skill rule allows

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`/sdlc:review-pr` reads text strangers can write, and can post an approval under the person's own
GitHub login. Its `allowed-tools` hold one rule, `sdlc.py review-pr *`, which covers reading,
rendering and `--post` alike. The post needs a key, but `--render` prints the key to the same
session. So if text planted in a pull request got a session to skip the skill's question, nothing
else would stop the post in a permission mode where Claude Code prompts. A posted review can't be
deleted, and an approval may merge a pull request with auto-merge on.

537's spec accepted this, with the key as the guard. A key the session itself can read guards
against posting a changed draft, not against skipping the question.

What Claude Code does with a command no rule covers, by its docs as read on 2026-12-30:

- it prompts in the `default` and `acceptEdits` modes;
- it denies it in `dontAsk`;
- in `auto`, its classifier allows or blocks it, and the person isn't asked. The classifier can also
  block a command a skill's rule covers, so auto mode checks the post today and gains little here;
- in `bypassPermissions` nothing changes;
- an `ask` rule in the person's settings prompts in auto mode too.

## Outcome

- Posting a review is a command that no rule in the skill covers, and that no rule for `review-pr`
  can match, whatever flags `review-pr` gains later.
- In `default` and `acceptEdits`, Claude Code asks before a review is posted, after the skill's own
  question. In `auto`, its classifier decides, as for any command no rule covers.
- Reading, rendering and clearing a pull request run without a prompt, as now.
- `docs/REFERENCE.md` says which modes ask, and gives the one `ask` rule that makes auto mode ask too.
- What is posted, and every check made before it, is unchanged.

## Adds or removes

It moves one action from a flag to a command and removes the flag. It adds one prompt after the
skill's yes, in the modes that prompt. It adds no config key and no setup question.

## Affected

- **Area:** reviewing a teammate's pull request.
- **Files & components:** `scripts/sdlc.py` (the command table), `scripts/pull_review.py`,
  `skills/review-pr/SKILL.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`, `docs/PROCESS.md`,
  `tests/test_skills.py`, `tests/test_pull_review.py` or wherever the post is tested.
- **Downstream:** a person who posts from `default` mode answers one more prompt. A session still
  holding the old skill text has its `--post` refused, and posts nothing.
- **Contracts:** narrow `allowed-tools`, and a skill's WAIT step: its question and what it approves
  don't change.

## Constraints

- The skill's one question stays, worded by the script, `no` first.
- The key stays, and so does the refusal when the draft no longer renders to it.
- The new command is never in `READ_ONLY`, `ALLOW_RULES` or a skill's `allowed-tools`.
- The plugin's one hook stays the only one.
- `/sdlc:bug`'s `upstream *` rule stays as it is: that skill reads no text a stranger wrote unless
  the person hands it over, and the script builds the public issue from an allowlist.

## Open questions

- ~~Should setup offer the `ask` rule for the new command, as it offers one for `sdlc.py new`?~~ Resolved: no; `docs/REFERENCE.md` gives the line (spec R4, R7).
- ~~Should `review-pr --post` keep working for a while, or name the new command?~~ Resolved: removed, with no shim (spec R3).
