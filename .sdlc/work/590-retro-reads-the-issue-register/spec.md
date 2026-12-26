---
id: 590
slug: retro-reads-the-issue-register
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 590 — Retro reads the issue register's history · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-26-12

Assumptions this rests on, each checked in the code:

- `bugs_retro()` (`scripts/retro.py`) counts retired bugs and triage verdicts only from the
  `Sdlc-Retired:` and `Sdlc-Triaged:` trailers on first-parent commits. On issues, `inbox-commit`
  makes no commit: `_inbox_commit()` sets `report["commit"] = None` before
  `register_github.write()`. So neither trailer is written there.
- A retirement on issues rewrites the entry's comment as `retired_comment()`: its first line is
  `<!-- sdlc:retired:<id> -->`, then a why line, then the entry's whole text. The why line is
  `→ retired: <word>`, or `→ taken in #N`, or `→ retired: retired` for close's own retirement of a
  shipped entry. A retired or moved mark is read only from a member (`_marked()`, `TRUSTED`).
- A triage verdict on issues is a member's comment headed `<!-- sdlc:verdict -->`
  (`verdict_comment()`). `register_github.verdicts()` keeps no date for it.
- `_close_apart()` archives a drop through the tracker's `archive()`. The issue body is the change
  marker, then `templates/issue.md`. The intent goes in as `_artifact_block()`, run on
  `_body_of()`, which drops the frontmatter. So the `## Dropped` reason is on the issue, as
  `#### Dropped` inside the `intent.md` block (in the body, or in its overflow comment). Its
  `dropped_at:` and `proposed:` values are not on the issue. `_reconcile()` labels it
  `stage: dropped`, and it is closed as not planned.
- A drop that does make a `Drop` commit also archives to its issue when `archive.target` is
  `github`. So a reading of drops from issues must skip those, or it counts them twice.
- `_milestone_verdicts()` also serves `next`, and `dropped_changes()` also serves `vet`'s
  `reworks:` check. Both must stay offline.
- A `Retrospective` commit on issues holds no register path (`register_github.files()` is `{}`).
  Nothing records which seeds it filed.
- `pipeline_counts()` is called for the window's changes in `_pipeline()`, and for each attributed
  bug's introducer in `bugs_retro()`'s `panel_of()`. `tune` calls `_pipeline()` alone.
- `_unmeasured()` already names drops made through a pull request as unmeasured where `[git] land`
  is `"pr"` (`DROPS_UNMEASURED`, `DROPS_UNCOUNTED`).

R1. **Where the register was, span by span.** The retrospective splits its window into spans at
each first-parent commit on the base branch where the backend changes, as `sdlc._config_at()`
reads the config at that commit. A span is on issues when the config there says
`[register] backend = "issues"`; otherwise it is on the file. The JSON gains a `register` block:
- `spans`: each span's `backend`, `from` and `to` dates;
- `switched`: the date of the first commit in the window that put the register on issues, or null.

A test in `tests/test_retro.py` builds a scratch repo that commits the switch mid-window, and
asserts two spans and `switched` set to that commit's date. A retrospective whose window starts
after the switch reads one issues span. One with no switch reads one file span.

R2. **A file register reads as today, offline.** When no span is on issues and `[git] land` isn't
`"pr"`, the retrospective calls `gh` not once. Every figure it gave before is unchanged, and the
report holds no line about where the register was read. A test runs `retro` on a file register
with the fake `gh` failing every call, and asserts that its recorded `calls` are empty. The
existing tests in `tests/test_retro.py` and `tests/test_bugs.py` pass unedited.

R3. **The tracker reads the history.** A new `Tracker.register_history(since)` in
`scripts/trackers/github.py` makes one paginated read of
`repos/{owner}/{repo}/issues/comments?since=<ISO time>`. The pages are parsed as one JSON array
after another, so no `gh` version matters. It returns each comment as
`{issue, id, author, association, body, created, updated}`, or `(None, why)`. It reads nothing
under `.sdlc/` and writes nothing. A test in `tests/test_archive.py`, on the fake `gh`, asserts
that two pages are joined, that `since` is passed through, and that a failure returns its reason.

R4. **The marks read as history.** A new `register_github.history(home, since)` reads R3's comments
and gives:
- `filed`: each id once, with the kind from its entry's tag. Its time is the earliest `created`
  among the entry, retired and moved comments that carry that id, so a nit moved between theme
  issues counts as filed once.
- `retired`: each member's retired mark, with the reason from its why line, its `updated` time,
  and the entry's fields parsed from its text.
- `verdicts`: each member's verdict comment, with its `created` time.
- `texts`: each id's entry text, as its newest mark holds it.

A comment by someone who isn't a member, or with its marker below the first line, counts for
nothing. Tests in `tests/test_register_github.py` cover four cases: a stranger's retired mark and
verdict are not counted; a moved nit is filed once; a retired idea's reason is read; and an entry
filed before `since` and edited after it is not counted as filed in the window.

R5. **A retirement is what a person retired.** Only a why line of `→ retired: <word>`, where the
word is one of `RETIRE_REASONS` for the entry's kind, counts as retired. `→ taken in #N` and
`→ retired: retired` are a shipped entry's marks, just as close's removal on a file register is no
`Retire` commit. A test in `tests/test_register_github.py` asserts that a bug retired by close with
no reason is not in `retired`.

R6. **Bugs on issues come from the issues.** For each span on issues:
- `bugs.retired`, by reason, counts R5's bug retirements made inside the span;
- `bugs.triaged`, by verdict, counts the verdict comments created inside it;
- `bugs.reported` counts each retired bug by its entry's raised date and severity, as an
  `Sdlc-Retired:` line's `reported=` and `severity=` would.

A window that switched adds the trailers from its file span to the marks from its issues span. A
test in `tests/test_bugs.py` sets up a repo on issues where no commit ever held `inbox.md`. The
fake `gh` holds a bug retired `wontfix`, an idea retired `declined`, and verdicts `resolved` and
`wontfix`. The test asserts `retired == {"wontfix": 1}` and `triaged == {"resolved": 1,
"wontfix": 1}`. A second test on a switched repo asserts the two spans are summed.

R7. **The register's own figures.** `register.filed` counts by kind, and `register.retired` by kind
and then reason, over every span:
- On a file span, `filed` is each id whose heading a first-parent commit added to the register
  file when the span's first commit didn't hold it (one `git log -p` of that file).
  `retired` is each `Retire` id, with its reason from `Sdlc-Retired:` for a bug or
  `Reason <id>:` for any other kind.
- On an issues span, both come from R4 and R5.

A test in `tests/test_retro.py` on a switched repo asserts the sums by kind.

R8. **An escaped bug's text on issues.** When the change that fixed a bug closed inside an issues
span, the bug's text comes from R4's `texts`, not from a register file at a commit. A test in
`tests/test_bugs.py` asserts that a finding the bug's text cites is marked `names: true`, never
null.

R9. **The register at a change's base, on issues.** When `_register_at()` is given a base inside an
issues span, it returns the register's entries now, plus R4's `texts` by id. A test asserts that a
change whose `idea:` names a `[bug]` retired at its close is classed `fix` by `bug seed` in
`work_mix`.

R10. **A retrospective on issues records its seeds.** On a register on issues, `retro-commit` adds
the trailer `Sdlc-Seeds: <id>, <id>` to its `Retrospective` commit, on the local way and through a
pull request (`closing._record_commit()`). It names the ids its register write filed, after any
rename. On a file register it adds nothing. `test_retro_commit_on_issues` in
`tests/test_register_github.py` asserts the trailer names the seed it filed. A file-register test
asserts there is no trailer.

R11. **Seed follow-through on issues.** When the last retrospective's commit sits in an issues
span, `_seed_follow()` takes that retrospective's seeds from its `Sdlc-Seeds:` trailer. It classes
each one:
- `done`, as now;
- `dropped`, by an R5 retirement on GitHub since the window started;
- `carried`, when it is in the register now;
- `vanished` otherwise.

A retrospective in an issues span with no trailer gives `seeds: null`, and `missing` names it. A
test in `tests/test_retro.py` asserts a seed retired on GitHub reads `dropped`, never `vanished`.

R12. **Milestones on issues.** `_milestone_verdicts()` takes an optional `retired` set of ids. Retro
passes the ids from git's `Retire` subjects plus every member's retired mark on GitHub, which come
from one `holders(..., every=True)` listing. That listing is read only when a grouped seed has gone
and a span is on issues. `next` passes nothing and stays offline. Tests:
- a milestone seed retired on GitHub reads `dropped` in `retro`;
- `sdlc.py next` on a register on issues makes no `gh api` comments read.

R13. **A drop's stage on its issue.** For a change at `stage: dropped`, `render_issue()` writes a
second line right after the change marker:
`<!-- sdlc:dropped reached=<word> proposed=<I-ids or -> -->`. `reached` is its `dropped_at:`
value, or `unknown` when that value isn't in `REACHED`. `proposed` is its `proposed:` ids, keeping
only those of the shape `I<n>`. So `sync` and close's archive both write the line, and the
template isn't touched. A test in `tests/test_archive.py` asserts:
- a dropped change's body holds the line;
- a shipped change's body doesn't;
- the reader in R14 reads the line back.

R14. **Drops through a pull request are read.** Where `[git] land` is `"pr"` (as `_unmeasured()`
reads it), a new `Tracker.dropped_issues()` lists the closed issues labelled `sdlc` and
`stage: dropped`. Retro builds a dropped record from each one that passes three checks:
- it was closed as not planned;
- its body's first line is a change marker;
- the base branch holds no `Drop` commit for that change.

The record holds:
- `name` and `title`;
- `tier`, from the `tier: N` label;
- `created`, `drop_date` and `drop_at`, from `createdAt` and `closedAt`, and `days_open`;
- `dropped_at` and `proposed`, from R13's line (`unknown` and `[]` without it);
- `reason`, from the `Dropped` section of the issue's `intent.md` block;
- `metrics: null`, `sha: null` and `source: "issue"`.

A test in `tests/test_retro.py` covers three cases: a drop through a pull request is counted; a
drop with a `Drop` commit and also a closed issue is counted once; and an issue closed as completed,
or one with no change marker, is not counted.

R15. **Every reader of drops takes them.** A drop read from an issue reaches each of these:
- the window's dropped count, `dropped_at_counts` and `dropped_cost`, where it is `uncaptured`;
- `_cost`'s coverage, whose `why` is `dropped through a pull request: unrecorded`;
- `_intent_follow()`, where its proposal reads `dropped`;
- `_rework()`'s set of dropped names, read over all time.

`_overrides()` and the size of a dropped branch skip it, and its `files` is null. No reader runs
git with a missing sha. A test asserts three things: its cost is never 0; its proposal reads
`dropped`; and a `reworks:` line naming it raises no problem.

R16. **`DROPS_UNMEASURED` only when the drops are unread.** `_unmeasured()` lists it, and the
report adds `DROPS_UNCOUNTED`, only when R14's listing couldn't be read. When it was read, neither
appears. A test covers both ways.

R17. **The hosts' reading stays offline.** `HOSTS_UNMEASURED` gains an item for the changes a host
dropped through a pull request, which need its GitHub issues. `hosts_figures()` makes no `gh` call.
A test in `tests/test_retro.py` asserts the item, and asserts that no call was recorded.

R18. **An unreadable GitHub is said, never zeroed.** When a GitHub reading fails (no `gh`, signed
out, a non-zero exit):
- each figure that needed it is null: `bugs.retired`, `bugs.triaged`, `bugs.reported`,
  `register.filed` and `register.retired`. That includes the counts from a file span, since a
  part read as the whole is the zero this change exists to stop;
- `register.unmeasured` maps each of those figures to the reason;
- `follow_through.seeds` is null, with a `missing` line;
- an escape's `names` is null;
- the report prints `unmeasured: <why>` where the figure would be.

A test with `FAKE_GH_FAIL` asserts that none of these reads `0` or `{}`.

R19. **Read-only, read once, no names.** A retrospective sends GitHub reads alone. The fake `gh`'s
`calls` hold no `issue create|edit|comment|close` and no `api --method`. Each reading runs at most
once per command. No comment author's login reaches the JSON or the report. A test in
`tests/test_retro.py` asserts all three from one `retro` run.

R20. **One `pipeline_counts()` per change (nit 2026-12-26-12).** `report_figures()` builds one
memo of each closed change's `pipeline_counts()` and hands it to both `_pipeline()` and
`bugs_retro()`'s `panel_of()`. Each function keeps its present call shape, so `tune` and the
existing tests still run. A test in `tests/test_retro.py` puts a stand-in on
`sdlc.run_records.pipeline_counts` and asserts it is called at most once per change during
`retro()`. The existing tests of `_pipeline()` and `by_panel` pass unedited.

R21. **The docs say it.** The change edits four docs:
- `docs/REFERENCE.md` *Retrospectives* says how the window splits into spans, the `switched`
  date, the reading from issues, and the drops read through a pull request;
- `docs/REFERENCE.md` *A drop makes no commit* names R13's line;
- `AGENTS.md` *Dropping* and *Retrospectives* say retro reads drops through a pull request back
  from their issues;
- the `Sdlc-Seeds:` trailer is in REFERENCE.md beside `Sdlc-Counted`.

The check is a `checks.md` section, `## The docs name the issue register's history`, which greps
for each of these.

## Design

**One reading per command.** `_register_history(home, cfg, since)` in `scripts/retro.py` is the one
place the retrospective asks where the register was and what happened to it. It is memoised for
the command in the same way `sdlc.git_memo()` is, cleared when the outermost `_memoised` call ends.
So `bugs_retro()`, `_follow_through()`, `_register_at()`, `_intent_follow()`, `_rework()` and the
milestone readers all ask it, and GitHub is asked once. It returns:
- the spans from R1;
- for the file spans, the commit ranges the existing walks already take (`retired_entries()`,
  the trailer walk in `bugs_retro()`, `_register_at()` by commit, `_bug_texts_at()`), unchanged;
- for the issues spans, `register_github.history()`, read once from the earliest issues span's
  start, then cut by time into each span;
- the drops read through a pull request (R14), or the reason they couldn't be read.

**The window in time.** Git bounds spans by commits; GitHub bounds them by time. An issues span
starts at the commit time of its first commit. When that is the window's start, it uses the
retrospective's `counted_at`, else the commit time of `window_start(since)`, which is the same edge
`hosts_figures()` uses. It ends now. A retirement's time is its mark's `updated` time, the edit
that marked it. A filing's time is its earliest `created`.

**Who owns what.** The tracker lists and returns dicts (R3, `dropped_issues()`, and the existing
`holders()`). `register_github.py` parses its own marks (R4, R5), since it owns their format.
`sdlc.py` owns the drop line it renders (R13), and owns its reader, `issue_drop(issue)`, right
beside `render_issue()`. `retro.py` puts the spans together and feeds the figures. `register_file.py`
is untouched: a file span's history is still read by the walks that exist now.

**What stays offline.** `dropped_changes()` keeps its signature and stays git-only for `vet`. Retro
adds issue drops to its own list. `_milestone_verdicts()` takes `retired` as an optional argument,
so `next` never reaches the network. The hosts' reading stays git-only (R17).

**A retrospective's seeds.** The local commit passes a second `-m` holding the trailer.
`closing._record_commit()` puts `Sdlc-Seeds:` in the same final paragraph as `Sdlc-Counted:`, so
git reads both as trailers. `_seed_follow()` reads the trailer from `since["sha"]` with git's
`%(trailers:key=Sdlc-Seeds,valueonly)`. `metrics.py` is not touched.

**Edge cases the requirements name:**
- An entry filed before the window and retired inside it: its mark's `updated` time falls inside
  the window, so R3's `since` read returns it.
- An entry moved to another theme: it is filed once, at its first comment's time.
- An entry edited by Update: its `created` time is unchanged, so the edit is not a filing.
- A rename from a teammate filing at the same moment (`_renames()`): it edits the comment within
  seconds, and its `created` time is unchanged.
- A drop recorded both ways: the `Drop` commit wins, as R14 says.
- A switch back to the file: it is one more span, read the same way.
- A span on issues whose config can't stand (`backend_problem()`): its figures are unmeasured,
  with that reason.

**The nit.** `report_figures()` makes `counts = _pipeline_memo(home)`, a dict keyed by change name.
`_pipeline(home, changes, previous, counts=None)` and `bugs_retro(..., counts=None)` each build
their own memo when none is given.

## Contracts touched

- **Trackers: core never calls `gh`, and a tracker never reads `.sdlc/`.** The two new reads are
  tracker methods that return dicts. Core parses the marks and the drop line. Nothing new runs `gh`
  from `sdlc.py` or `retro.py`.
- **Retro is read-only but for its report.** It makes no GitHub write (R19) and writes no cache, so
  the five no-WAIT writes `AGENTS.md` lists are still five. `REGISTER_CACHE` is neither read nor
  written by the history reading.
- **An item no record could show is `unmeasured`, never `unused`, and a figure is never a 0 for
  missing data.** R15 and R18 are this rule applied to the new readings.
- **`metrics.py` is pure.** It is not touched. The new trailer is read through git's own trailer
  format.
- **The register is read through `register_of()` alone.** Present reads are unchanged. History
  isn't the register: for each span, the config history picks which backend to read, by the same
  rule `register_backend()` applies to the base branch now. This is a reading of that contract, not
  a change to it. Say so if you read it otherwise.
- **Issue text is untrusted.** Only a member's comment counts (R4). Every value on the drop line is
  checked against `REACHED` and the `I<n>` shape before it is used.
- **What a host already has.** The drop line (R13) and `Sdlc-Seeds:` (R10) are new lines beside the
  old ones. No existing marker, trailer or key changes meaning. They are written inside writes that
  already have their yes: close's archive, `sync`, and `retro-commit`.
- **`[review] sensitive`.** The change touches `scripts/trackers/github.py`,
  `scripts/register_github.py` and `scripts/closing.py`, so the review is the deep one.
- **Windows.** Each new subprocess goes through the tracker's `_gh()`, which is UTF-8 already. The
  times compared come from ISO strings, and no paths are compared.
- **Nothing about a project.** The test data uses neutral entries (`reopen-drafts`).

## Alternatives rejected

- **The issue events API**, which is the intent's word for this. The marks' own `created` and
  `updated` times, and each issue's `closedAt` and `stateReason`, hold every fact these figures
  need. Events would add actors and label history that no figure reads, through a read per issue
  or an unbounded repo-wide stream.
- **`holders(every=True)` for the window too.** `gh issue list` gives no edit time for a comment, and
  retiring a nit closes no issue. So a retirement couldn't be placed in a window. That listing is
  used only for the milestones, which need no time.
- **A cache between runs, as `REGISTER_CACHE` does for the present.** A retrospective runs once
  every couple of releases. A cache would be a sixth write with no WAIT, and could serve stale
  figures. One reading per command is enough.
- **2026-12-24-21's migration commit as the switch.** It isn't built yet, and a repo can start on
  issues without migrating. The config is what decides where the register is (`base_config()`),
  so the config history is where it was.
- **A fifth backend call, `register_file.history()`.** Moving the git walks into a sensitive file
  would churn `next`, `vet` and the retro readers for no new figure. The spans pick the reading
  instead.
- **Reading the drop's stage from the issue's Stage column.** That table is `templates/issue.md`,
  which a host may override. R13's line is core's, and is written before the template.
- **Reading drops from `refs/sdlc/dropped/` in this clone.** Only this clone's drops are there, so
  two clones would give two figures. That is why `DROPS_UNMEASURED` exists.
- **Counting a drop's time and tokens as 0.** That would understate what drops cost. It reads
  `unrecorded`.
- **Reading the host repos' GitHub.** That needs a network call and a `gh` sign-in per host. The
  hosts' reading is by git alone, by its contract.
- **The subtraction: dropping the git walks.** A file register, and the spans before a switch,
  still need them.
- **Guessing a retrospective's seeds by their date or filing time.** Seeds filed by hand on the
  same day would be mixed in. The trailer is exact.

## Verification

The gate, `./check.sh`, runs every requirement's test offline through the fake `gh`. Healthy
output is `tests/test_retro.py`, `tests/test_bugs.py`, `tests/test_register_github.py` and
`tests/test_archive.py` all green, with no tests skipped. `uv run --group dev pytest
tests/test_retro.py tests/test_bugs.py tests/test_register_github.py tests/test_archive.py -q -n
auto --dist worksteal` runs those four alone.

`uv run --quiet --script scripts/sdlc.py retro` in this repo (file register, `land` local) prints a
`register` block with one `file` span, `switched: null` and an empty `unmeasured`, and makes no
`gh` call.

The person's checks, which no gate runs:
- **A real register on issues.** In a repo whose register is on GitHub issues, run
  `sdlc.py retro`. Then compare `register.filed`, `register.retired`, `bugs.retired` and
  `bugs.triaged` with the issues GitHub shows for the window.
- **Signed out.** Run `gh auth logout`, then `sdlc.py retro`. Every figure that needs GitHub reads
  `unmeasured` with the reason, and none reads 0.
- **A drop through a pull request.** In a repo with `land = "pr"`, drop a change through
  `/sdlc:drop` and close. Its issue shows the `sdlc:dropped` line, and the next `retro` counts the
  drop, with its cost `unrecorded`.

