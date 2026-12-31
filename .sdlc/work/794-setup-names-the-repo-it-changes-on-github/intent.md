---
id: 794
slug: setup-names-the-repo-it-changes-on-github
tier: 2
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-31T04:06Z
updated: 2026-12-31
shipped: 2026-12-31
idea:
depends_on:
serves: [O1]  # proposed from 2026-12-31-51: O1 (First closed change)
origin: self  # proposed from 2026-12-31-51
---

# 794 — Setup names the GitHub repo whose auto-merge it turns on, and says when it does

## Problem

782 lets setup's one yes turn on *Allow auto-merge* on GitHub. The reviews left two gaps in that clause.

- **The yes doesn't name the repo** (nit `2026-12-31-52`). The question and its preview say "the whole
  repo". Which repo that is depends on what `gh` picks from the checkout's remotes, so on a fork, or a
  clone with several remotes, it can be another one than the person has in mind. The setting is on
  GitHub, where git can't undo it.
- **Nothing says what happens when setup can't commit** (nit `2026-12-31-51`). When Step 4's `--check`
  refuses, the yes approves the files but no commit, and `SKILL.md` leaves `setup-commit` out.
  `drafts.md` says to turn auto-merge on "after `setup-commit`", so a session can read it either way:
  still turn it on, or skip it.

## Outcome

- Setup's question and its preview name the repo as `owner/repo` wherever they offer to turn auto-merge
  on, in words the script gives.
- What is changed is the repo the question named, or nothing is changed and setup says why.
- The skill says, in one place, whether auto-merge is turned on when the yes approved no commit, and
  Step 6's report matches what happened.
- **Moves O1:** a first setup changes nothing on GitHub that its yes didn't name.

## Adds or removes

It adds the repo's name to a clause that exists and one sentence that settles a case. Dropping the
clause would undo what 782 was for.

## Affected

- **Area:** setup's landing question
- **Files & components:** `skills/setup/drafts.md`, `scripts/land_change.py` (`_pr_defaults()`),
  `scripts/sdlc.py` (`cmd_allow_auto_merge()`), `scripts/trackers/github.py` if it must give the name,
  `docs/REFERENCE.md` where it describes the clause, and their tests
- **Downstream:** every repo that picks pull request landing at setup
- **Contracts:** a skill's WAIT step (`.sdlc/SDLC.md`, *Always Tier 2*), and that nothing is written
  before the yes

## Constraints

- Setup keeps its one question, and `skills/setup/SKILL.md` stays within its 150 lines.
- No new `allowed-tools` rule lets a writing command run unasked, beyond the one 782 has.
- `allow-auto-merge` still changes one setting, for an admin, on the GitHub tracker alone.
- When the repo's name can't be read, the clause isn't offered, and setup says where a person turns the
  setting on.

## Open questions

- ~~With no commit approved, is auto-merge still turned on? Recommended: yes, when the chosen yes named
  it, since the person approved it and it doesn't depend on the commit.~~ Resolved: Yes, whenever the chosen yes named it (spec R8).
- ~~Does `allow-auto-merge` take the approved repo's name and refuse another, or is showing the name
  enough? Recommended: it takes the name, so the yes and the write can't differ.~~ Resolved: It takes the name and refuses another (spec R4 to R6).
