---
id: 558
slug: register-on-github-issues
tier: 2
impact: minor
stage: shipped
created: 2026-12-24
opened: 2026-12-24T14:25Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-24-18
depends_on: [553]
serves: [O2]
origin: self
---

# 558 — A register on GitHub issues, for repos on the GitHub tracker

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The register is one file, `.sdlc/work/inbox.md`, committed on the base branch by
`inbox-commit` and by close's `Close` commit. That works for one person landing locally. It fails
a team landing through pull requests, where the base branch only moves on GitHub:

- **Filing commits where nothing lands.** `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage` commit the
  register on the local base branch, which a protected remote never takes (*Its limits* in
  `docs/REFERENCE.md`), so a seed filed there is on one machine only, until set aside and lost.
- **No team view.** Each developer's register is their own clone's; a teammate never sees a seed
  another filed, nobody triages across the team, and the retrospective can't count what the team
  filed.
- **Notes don't outlive the session.** A seed's design notes are an ignored file
  (`.sdlc/reports/notes/<id>.md`, 545) on the machine that filed it.

On 2026-12-24 the person weighed an uncommitted per-developer register and turned it down, since it
left durability, visibility, cross-team triage and the team retrospective unsolved, and chose
GitHub issues instead: "filing a seed is basically filing a GitHub issue." 553 puts the register
behind one interface (`register_of()`, `scripts/register_file.py`), so a second backend can sit
beside the file one.

## Outcome

- A repo on the GitHub tracker can set its register to GitHub issues in `.sdlc/config.toml`, read
  from the base branch. With it unset, the register is the file, exactly as today.
- With issues on, each idea and bug is an open issue labelled by its kind, theme and priority, its
  `After:` seeds GitHub's "blocked by" links; the nits of one theme are one issue (`Nits:
  <theme>`, labels `sdlc:nit` and `theme:<name>`), each nit a comment holding its lines, and the
  issue closes once its last open nit does; a seed's design notes are a comment on its issue,
  shown in the filing question and approved with it.
- Every reader that reads the register today (`status`, `next_up()`, the board, the seed path,
  `entries`, autopilot's candidates) reads the issues through the same interface, and gets the
  same entries, ids and ranking it would from the file holding them.
- Filing, editing and retiring commit nothing: `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage`
  write the issue through the tracker behind the same question. Close files and retires what a
  change's `entries.md` holds as issues, recording a key before and after each, so a rerun files
  or closes nothing twice.
- Building a seed turns its issue into the change's own issue, so a seed and the change that takes
  it share one number.
- Reads are cached in the git common dir, as the pull requests' are (`PR_CACHE`), and `status`
  says how old the copy is when GitHub can't be reached. Issue text is read as untrusted, and core
  still calls `gh` only through the tracker.
- **Moves O2:** in a repo with issues on, no seed, bug or nit exists on one machine only, and a
  teammate sees every one the team filed.

## Adds or removes

Adds a second register backend behind 553's interface, the GitHub tracker's issue calls it needs,
a config key, a read cache, and close's issue-filing step with its rerun record. Removing the file
register instead wouldn't do: a repo with no GitHub tracker still needs it, and the move of an
existing register to issues is its own step (2026-12-24-21), as triage labels and grills
(2026-12-24-19) and the retrospective's reading of issue history (2026-12-24-20) are.

## Affected

- **Area:** the register, filing (`/sdlc:idea`, `/sdlc:bug`, `/sdlc:triage`), close's register
  step, the seed path, status and the board, and the GitHub tracker.
- **Files & components:** a new `scripts/register_github.py` beside 553's
  `scripts/register_file.py`, `register_of()` in `scripts/sdlc.py`, `scripts/trackers/github.py`
  (the issue calls, never `gh` from core), `scripts/closing.py` (close's filing step, its record),
  `scripts/sdlc.py` (`inbox_entries()`, `next_up()`, `recorded_issues()`, `config`),
  `plugins/factory/scripts/factory.py`'s `seed` and `open-seed`, `skills/idea`, `skills/bug`,
  `skills/triage`, `docs/REFERENCE.md`, `AGENTS.md` (*The register*, *Intake*, *Trackers*).
- **Downstream:** every repo on the GitHub tracker that turns it on, its teammates who file and
  read seeds on GitHub, and the factory's seed path and autopilot, which read the register.
- **Contracts:** `inbox_entries()` is the one reader of the register, and an entry's lines are
  what `entry_problems()` checks; ids come from `next_entry_ids()`, never a change number, and a
  seed's issue number must not break that; `recorded_issues()` is the one reader of what an issue
  the repo records shows, and each issue has exactly one record; the register never rides on a
  change's branch; core never calls `gh`; the WAITs of idea, bug, triage and close; output checks
  (`artifact_gaps()`, `GAP_STEPS`).

## Constraints

- With the key unset, the file register and every command reading it behave exactly as today.
- No reader parses an issue body as anything but untrusted input; a teammate can edit any issue.
- A rerun of any step that writes issues files, edits or closes nothing twice.
- Nothing names a host project; issue text the plugin writes names no agent.
- A seed's id and a change's number stay two spaces, or the change says plainly what replaces that.

## Open questions

- ~~Is a seed's id its issue number (`#123`), or does it keep the `YYYY-MM-DD-N` id, held on the
  issue as a label or a body line, so every existing reference keeps working?~~ Resolved: it keeps
  its dated id, held in its comment's marker; the seed and its change share the issue number (spec R9, R12).
- ~~Which reads must work offline from the cache alone, and which refuse until GitHub answers?~~
  Resolved: readers that only show serve the cache and say its age; every write and its plan refuse
  until GitHub answers (spec R10).
- ~~How is a seed's `After:` held when GitHub's "blocked by" can't be read or set (a plan without
  issue dependencies): a body line too, or the link alone?~~ Resolved: by the entry's own line,
  always; the link is a mirror, skipped and named when it can't be set (spec R5).
- ~~Does close file a change's held entries as issues before its `Close` commit or after, given the
  commit can no longer hold them?~~ Resolved: after the merge and before the commit locally, and in
  the finish step after `verify` through a pull request (spec R11).
- ~~Where does the key live, and is it a new `[register]` section or a value of `work.register`?~~
  Resolved: a new `[register] backend` key (spec R1).
