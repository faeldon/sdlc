---
id: 585
slug: triage-adopts-the-filed-issue
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T01:57Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-24-19
depends_on:
serves: [O2]
origin: self
---

# 585 — Triage on the issue register adopts the filed issue, never copies it

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

With the register on GitHub issues (558, `[register] backend = "issues"`), a seed is an issue: the
plugin opens one per idea or bug, labels it `sdlc:idea` or `sdlc:bug`, writes a summary body
marked `<!-- sdlc:seed:<id> -->` (`seed_body()`), and keeps the entry in a member's marked comment
(`entry_comment()`), which `register_github.view()` reads.

`/sdlc:triage` still works as it did for the file register (`skills/triage/SKILL.md`, Step 4's
issues wording). For each issue someone filed that it files as an idea or a bug, it opens a second
issue holding the entry. Then `mark-triaged` labels the filed issue `triaged` and comments `Filed
as <id> ([kind]) in #M`, naming the new issue. So one request becomes two issues:
- the filer's issue holds their words and their discussion;
- the seed's copy holds the entry, and it is the copy that a change takes up, and closes when it
  lands.

The filer follows an issue they didn't open, any comment added later on their issue is never
read into the entry, and the two drift. 558 left this out of scope on purpose ("grilling or
alignment at triage … is 2026-12-24-19").

## Outcome

- With issues on, triage files an issue someone filed as an idea or a bug on that issue itself:
  - it labels it with its kind (and its theme and priority, as `labels_of()` mirrors them);
  - it posts the entry as a member's marked comment on it;
  - it opens no second issue.

  The register reads it as that seed's issue, `intake()` stops offering it because it carries a
  seed label, and a teammate's machine never offers it again.
- What triage can't settle from the code, it asks the issue's author on the same issue, with the
  questions shown in triage's WAIT (`needs-info`). The author's answer brings it back to triage as
  `replied`, as today.
- A verdict that closes the issue (resolved, duplicate, wontfix, not a bug) is a comment on it and
  closes it, as today. One related to an open entry is related to that entry's issue, as today.
- When a change takes up the seed, it takes the filer's issue as its own (`adopt()`), and that is
  the issue its landing closes. The filer's words are never erased.
- With the file register, triage is unchanged.
- **Moves O2:** a request someone filed stays one issue from filing to landing, with nothing lost
  between a copy and the original.

## Adds or removes

It removes the copy: triage's issues path stops opening a second issue for an idea or a bug filed
from intake. What it adds is the adoption itself: the filed issue gains the seed's marker and the
entry comment, which the register's readers and `adopt()` already read. Nothing underneath can do
it instead, since today's readers only know an issue the plugin opened.

## Affected

- **Area:** the register on GitHub issues, triage and intake.
- **Files & components:**
  - `scripts/register_github.py`: `write()`'s plan for a new entry on an existing issue, `view()`,
    `adopt()`, `seed_body()`;
  - `scripts/sdlc.py`: `recorded_issues()`, `_verdicts()`, `cmd_mark_triaged()`, `intake`;
  - `skills/triage/SKILL.md`: the issues wording of Step 4's question and Step 5;
  - the GitHub tracker (`scripts/trackers/github.py`) if a new call is needed;
  - `docs/REFERENCE.md`'s register-on-issues section;
  - tests in `tests/test_register_github.py`, `tests/test_intake.py`, `tests/test_skills.py`.
- **Downstream:**
  - people who file issues, whose issue now becomes the seed and later the change's;
  - teammates whose triage reads the same issues;
  - `sync`, which rewrites a change issue's body;
  - the board and `status`, which read the register's cache.
- **Contracts:**
  - one register behind `register_of()`;
  - `recorded_issues()` is the one reader, one record per issue, written before the issue is told;
  - core never calls `gh`, and a tracker never reads `.sdlc/`;
  - intake skips seed issues (558 R16);
  - an entry is read only from a member's comment (`TRUSTED`);
  - nothing public names the agent;
  - a skill's WAIT, what it approves: always Tier 2.

## Constraints

- The filer's own text is never rewritten or removed. `seed_body()`'s summary, which the plugin
  rewrites at each change, can't be the body of an issue someone else wrote.
- The entry stays in a member's marked comment. Labels mirror the text and are never the record.
- With the file register, nothing changes.
- A rerun after a stop part way never posts an entry twice, nor relabels or comments twice
  (`REGISTER_SENDS`, the record before the tell).

## Open questions

- ~~How does an adopted issue carry the seed's marker, which `view()`'s `seeds` and `adopt()` read
  from the body today?~~ Resolved: from the entry comment's marker; the filer's body is never edited (spec R4).
- ~~When a change takes up an adopted issue, `adopt()` prepends the change's marker to the body, and
  `sync` later rewrites a change issue's body whole. How is the filer's text kept?~~ Resolved: `adopt()` puts `<!-- sdlc:filed -->` above the filer's body, and `sync` and close's `archive` replace only the text above it; a drop gives the body back as filed (spec R7–R9).
- ~~An issue someone filed is open to its author's later edits. Does the register read anything from
  the issue's body or the author's comments?~~ Resolved: no; only a member's entry comment is read (spec R4).
- ~~Is the `triaged` label still added to an adopted issue, beside the seed label?~~ Resolved: no; the seed label keeps it out of intake (spec R5).
- ~~Does "grills" mean more than `needs-info`, such as asking the author with the grilling's three
  kinds of line?~~ Resolved: no; `needs-info` as it is, and grilling at take-up stays 2026-12-23-13's (spec R5, Alternatives rejected).
