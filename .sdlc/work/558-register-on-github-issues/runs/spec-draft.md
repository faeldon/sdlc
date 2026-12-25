---
id: 558
slug: register-on-github-issues
kind: spec
created: 2026-12-24
updated: 2026-12-24
---

# 558 — A register on GitHub issues, for repos on the GitHub tracker · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Every test named here that drives GitHub does it through a fake `gh`, the way `tests/test_archive.py` does, so the gate stays offline. `tests/test_register_github.py` is new.

Nits taken in: 2026-12-25-1, 2026-12-25-3, 2026-12-25-4

R1. **The key.** `[register] backend` is a new key with the values `"file"` (the default) and `"issues"`. It is read from the base branch's config (`_config_at()`), so a change can't switch its own register. `register_of()` returns `register_file` unless the base branch says `"issues"` and `archive.target = "github"`. With the key unset, the existing suite passes with no test edited, and `test_an_unset_backend_is_the_file` fails if `register_of()` gives anything else. With `"issues"` and any other target, `config` warns, `vet --strict` refuses, every register write refuses naming the conflict, and readers read no entries. The file is never read in its place. `test_issues_without_the_github_tracker_reads_nothing` checks this.

R2. **The backend.** `scripts/register_github.py` gives `register_file.py`'s four calls (`read`, `plan`, `write`, `files`) with the same contract. It is loaded by path and bound to `sdlc.py`'s live names. `tests/test_modules.py` lists it with the other bound modules. Its `files()` is always `{}`, and `read()` ignores `at`: the register has one state, GitHub's. This repo's `[review] sensitive` names the file: checks.md, *Sensitive path*.

R3. **Same entries, ids and order.** `read()` returns the register as text in the shape `parse_entries()` reads. It holds every open entry's text in id order (date, then number). `test_issues_and_file_read_alike` puts one fixture of ideas, bugs, nits, `After:` lines and priorities in a file register and in fake issues. It fails if `inbox_entries()`, `next_up()`'s output or `entries`' output differ between the two.

R4. **Issue text is untrusted.** An entry is read only from a comment that meets all of these:
- its first line is the marker `<!-- sdlc:entry:<id> -->`;
- it is on an issue carrying a seed label (`sdlc:idea`, `sdlc:bug` or `sdlc:nit`);
- its author is `OWNER`, `MEMBER` or `COLLABORATOR`;
- it is no larger than the cap.

Each such comment gives exactly one entry: the first heading, and only if its id matches the marker's. A second heading, an unclosed fence or text past the cap never reaches another entry. Each comment that fails one of these is reported by `vet` as a problem naming the issue, and is never an entry. `test_a_hostile_comment_changes_no_neighbour` covers every one of those cases.

R5. **Filing commits nothing.** With issues on, `inbox-commit --from` files each new entry as follows:
- An idea or bug gets an issue of its own, titled with the entry's title, labelled `sdlc:<kind>`, plus `theme:<name>` and `priority:<word>` from its `Theme:` and `Priority:` lines. Its body carries the holder marker `<!-- sdlc:seed:<id> -->` and a short summary; the entry is in the issue's first comment, under its marker.
- A nit becomes a comment on its theme's open issue `Nits: <theme>`, labelled `sdlc:nit` and `theme:<name>`. That issue is opened when none is open, and `Nits: other` takes a nit with no theme.
- Each `After:` seed whose holder is an idea's or bug's issue becomes a GitHub "blocked by" link. One that can't be set is skipped and named in the report. The entry's `After:` line is kept as written either way.

The run makes no commit and leaves the main checkout as it found it. Its report gives each issue's URL. `entry_problems()` and every existing refusal are checked before the first GitHub write. `test_filing_on_issues_commits_nothing` asserts the calls, the labels, and that `git log` and `git status` don't change.

R6. **Edits.** An `Update <id>` or `Set <id> <key>: <value>` line edits the entry's comment in place, and the labels follow the new lines. When a `Set` changes a nit's `Theme:`, the nit moves: it is filed on the new theme's issue and marked moved on the old one. `test_an_edit_on_issues_keeps_its_place` checks this.

R7. **Retiring.**
- An idea or bug: its entry comment's marker becomes `<!-- sdlc:retired:<id> -->` with a line saying why (`→ taken in #N`, or `→ retired: <reason>`), its seed label goes, and the issue closes: `completed` when a change took it, `not planned` for the kind's `RETIRE_REASONS`.
- A nit: its comment is marked the same way, the theme issue's body summary is regenerated, and the issue closes once it holds no open nit.

`inbox-commit`'s claims hold as today: a nit an open change takes in, or a seed being built, is still refused. `test_retiring_on_issues` checks this.

R8. **No write twice.** Every GitHub write the backend makes is keyed in `sdlc-register-sends.json` in the git common dir (`REGISTER_SENDS`): `sending` before the call, `done` with its issue or comment number after. On a rerun:
- an op that is `done` is skipped;
- an op left `sending` first looks for its marker on GitHub and writes only if it isn't there.

`test_a_stopped_filing_reruns_once` makes the fake `gh` fail after each write in turn, then reruns. It fails if any issue, comment, edit or close is made twice.

R9. **Ids stay their own space.** `next_entry_ids()` and `next-entry` also count every entry marker on GitHub, on open and closed issues and on retired comments alike. They still count the file and the history they count today, so an id the old file used is never given out again.
- With issues on, `next-entry` exits 1 with the reason when GitHub can't answer, and never guesses.
- If, after a write, an older holder turns out to carry the same id (a teammate filed it at the same moment), the filer gives its own entry the day's next free id and reports `renamed`.

`test_ids_on_issues` checks this.

R10. **The cache.**
- The issues, as read, are kept in `sdlc-register.json` in the git common dir (`REGISTER_CACHE`). Readers that only show (`status`, `next_up()`, `entries`, `nits`, `bugs`, the seed path's drafting) serve that copy for `REGISTER_EVERY` seconds.
- Every write and every write's plan reads GitHub fresh and refuses when GitHub can't answer: `inbox-commit`, close's register step, `retro-commit`, `next-entry`, `new --seed` and `take-notes`.
- A failed read keeps the copy. `status` then says how old it is and why GitHub couldn't be reached; with no copy at all, it says the register couldn't be read.
- The board reads only that copy, never GitHub, and writes nothing.

`test_register_cache` and a test in `tests/test_board.py` check this.

R11. **Close files and retires on issues.**
- Landing locally, close's register step runs under `_main_lock()`, after the merge and before the `Close` commit, and that commit holds no register path.
- Landing through a pull request, the first run files and retires nothing. A `register` step in `_finish_steps()`, after `verify`, does it once GitHub has merged.
- Both cases go through the landing plan, so an entry filed word for word is `skipped` and one already gone is `gone`, and through R8's record, so a rerun after any stop writes nothing twice.
- A held entry whose id another holder took is renamed as `_pr_register()` renames it.
- Close's question names the issue writes instead of a commit holding them.

`test_close_files_on_issues_once` covers both ways of landing, with a stop between each step.

R12. **Building a seed takes its issue.** With issues on, `new --seed <id>` makes the open issue of an idea or bug seed the change's own issue:
- it gives the change that issue's number;
- it adds `sdlc`, `tier:` and `stage:` and the change's body marker;
- it leaves the entry comment, so `sync`'s body rewrite loses nothing.

`new --seed` refuses a seed whose issue is closed, already a change's, or missing. A nit, and the file backend, take `--seed` without changing how the number is chosen. `/sdlc:intent` and the factory's `open-seed` pass the lead seed's id. When the change closes, retiring its lead seed marks the comment retired and leaves closing the issue to the archive's `Closes #N`. `test_a_seed_issue_becomes_the_change_issue` checks this.

R13. **Dropping gives the seed back.** If a change on a seed's issue is dropped, or `new` fails after taking the issue, the change's labels and marker are removed and the issue stays open as the seed. It is never closed as not planned. `test_a_dropped_change_leaves_its_seed_open` checks this.

R14. **Notes on the issue.** `/sdlc:idea` writes the approved notes beside its edit file (in `config`'s `work.edits`) before `inbox-commit --notes <id>`, and drops its "once it is committed" step. Then:
- with the file backend, `inbox-commit` moves the notes to `run_records.FILED_NOTES`, where they are today;
- with issues, it posts them as a comment opening `<!-- sdlc:notes:<id> -->`, under R8's record.

Notes are never part of the text `read()` returns. With issues, `take-notes` and the factory's `seed` read them from the issue (`entries --notes <id>`). With the file backend they read the file as today. `test_notes_go_with_the_entry` and `test_nothing_else_names_the_notes` check this.

R15. **Triage commits nothing.**
- An entry filed from an intake issue goes on GitHub before that issue is marked.
- `recorded_issues()` words its comment as `Filed as <id> ([kind]) in #M`, naming the seed's issue.
- A verdict is recorded on its own issue, as a marker comment holding the verdict and what it rests on. `_verdicts()` reads those comments through the tracker, so `recorded_issues()` stays the one reader.

`test_triage_on_issues` checks this.

R16. **Intake skips seed issues.** The tracker's `intake()` skips every issue carrying a seed label. `test_intake_skips_seed_issues` in `tests/test_intake.py` checks this.

R17. **Retro commits no register.** With issues on, `retro-commit` makes its register edits through the backend's `write()`, under R8's record, and its commit holds no register path. `test_retro_commit_on_issues` checks this.

R18. **The factory reads through `sdlc`.** With issues on, every factory reader of the register reads the text of `sdlc.py entries` through one function. That covers the nit, bug and seed-entry readers in `factory.py` and autopilot's `register_ids()` and `seed_text()`. The factory learns the backend from `sdlc.py config`. With the file backend it reads the file as today. Tests in `tests/test_factory_seed.py` and `tests/test_autopilot.py` check this.

R19. **A leftover file is named.** When issues are on and the base branch's `.sdlc/work/inbox.md` still holds entries, `status` and `vet` say how many and name the move (2026-12-24-21), and never read them as the register. `test_a_leftover_file_is_named` checks this.

R20. **The questions say what happens.** With issues on, `/sdlc:idea`'s, `/sdlc:bug`'s and `/sdlc:triage`'s WAIT questions name the issue or comment the yes writes, and promise no commit. With notes, `/sdlc:idea` says they go on the issue, visible to everyone who can read the repo. Each skill picks its wording from `config`'s `register.backend`, which `READS_CONFIG` lists for all three. `tests/test_skills.py` checks the config reads; checks.md, *Issues-mode questions*, checks the wording.

R21. **No agent named.** Every body and comment the backend renders names no agent. `test_issue_text_names_no_agent` renders each kind and checks it against the attribution patterns.

R22. **The docs.**
- `docs/REFERENCE.md` gets a section on the register on GitHub issues: the key, labels, markers, cache, offline behaviour, and the leftover file.
- `AGENTS.md` updates *The register*, *Intake*, *Trackers*, *Closing*, *Modules loaded by path*, and *Updates*' list of writes made without a WAIT.
- `docs/CONTRIBUTING.md`'s *Writing a tracker* adds the new optional calls.
- The factory README's *What sdlc reads and writes of the factory's* is updated.

checks.md, *The docs name the issues register*.

R23. **(Nit 2026-12-25-1)** `_release_question()` names the leftover it replaces ("in place of `<sha>`") whenever the remote holds a leftover and the record names no pull request. That includes a proposal stopped after its record and before its push. `test_a_stopped_proposal_names_its_leftover`, in `tests/test_release_pull_request.py`, checks this.

R24. **(Nit 2026-12-25-3)** `skills/idea/SKILL.md` Step 4's preview list no longer names a retag. checks.md, *Retag wording gone*.

R25. **(Nit 2026-12-25-4)** `docs/REFERENCE.md`'s ranking section says close takes each nit out, in the `Close` commit (or, with issues, marks it taken in on its issue), not ship. checks.md, *Close deletes each nit*.

## Design

**Assumptions, checked in the code.**
- 553's interface is `read`/`plan`/`write`/`files`, chosen in `register_of()` (`scripts/sdlc.py`). Every reader parses `read()`'s text with `parse_entries()`. Close writes through `register.write()` inside `_close_commit()`, and through `register.files()` into `_pr_tree()`.
- The GitHub tracker already makes "blocked by" links (`_reconcile()`) and parent links (`_set_parent()`), posts comments once by marker (`_comment_once()`), and lists issues (`_issues()`).
- `archive.target = "github"` numbers changes by issue (`ids_mode()`), so with issues on, changes are always GitHub-numbered.
- `sync` rewrites a change issue's whole body (`gh issue edit --body-file`), which is why an entry can't live in the body of an issue a change takes.
- `upstream_send()` is the model for the before-and-after record, and `PR_CACHE` (`scripts/pr_reading.py`) for the cache.

**Where an entry lives.**
- Every entry is one comment, its first line the marker `<!-- sdlc:entry:<id> -->`, then the entry's text exactly as the file would hold it.
- Its holder is an issue carrying a seed label: one issue per idea or bug (body marker `<!-- sdlc:seed:<id> -->`), and one per theme for nits (body marker `<!-- sdlc:nits:<theme> -->`, title `Nits: <theme>`).
- A body is a summary the backend regenerates and never reads.
- A retired entry's comment keeps its text under `<!-- sdlc:retired:<id> -->`, so the issue's history holds it.
- Notes are a separate comment, `<!-- sdlc:notes:<id> -->`.
- Labels mirror the entry's lines for people browsing GitHub. The text decides, and a label edited by hand is put back at the next write.

**The backend (`scripts/register_github.py`).**
- `read()` takes the issues from R10's cache or GitHub, keeps the comments R4 allows, and joins their entries in id order under a fixed heading. `parse_entries()`, `entries`' spans and `next_up()` then work on it unchanged.
- `plan()` runs `register_file.plan()`'s text algorithm on that rendered text, which gives the same `before`, `after`, `file`, `update`, `retire`, `gone`, `skipped`, `clash` and `refusals`. It then lists the GitHub ops that turn `before` into `after`: create a holder, post, edit or mark a comment, set labels or links, close a holder.
- `write()` runs those ops through the tracker, each keyed in `REGISTER_SENDS` (R8). It returns an `undo` that does nothing: a filed issue isn't unfiled, and a rerun's landing plan reads it as `skipped`.
- `files()` returns `{}`, so the `Close` commit and `_pr_tree()` stage no register.

The rendering, the markers, the record and the cache are all core's. The tracker gets dicts and calls `gh`: listing seed holders with their comments (id, author association, created time), opening a holder, posting and editing a comment, setting labels and links, closing, adopting and giving back.

**`inbox-commit` with issues.** It runs the same steps up to the commit: every refusal, `entry_problems()`, claims, reasons. Then it calls `write()` in place of `git commit`, under `_main_lock()`. Its report is shaped as today, but `commit` is null and there is an `issues` list. It makes no commit, so the main checkout needs no base branch and no clean tree.

**Close.**
- Landing locally, the write `_close_commit()` already makes under the lock is the GitHub step. It runs after the merge, so the change is on the base branch, and before the commit. The commit then stages nothing for the register.
- Through a pull request, a `register` step runs after `verify` in `_finish_steps()`.
- This answers the intent's question about timing: the issues are edited once the change's commit is on the base branch, and before the step a rerun can't pass. `_close_commit()` returns early once the folder is gone, so a step after it would never rerun.

**Building a seed.** `new --seed <id>` reads the seed's holder fresh and calls the tracker's `adopt()`, which:
1. checks the issue is open, carries the seed label and marker, and isn't a change's already;
2. adds `sdlc`, `tier: T` and `stage: plan`, and the `<!-- sdlc:<slug> -->` marker `_change_issue()` looks for.

The number is the issue's. The seed's id stays its dated id, so "a seed and the change that takes it share one number" means the issue number, and the id space is untouched (R9). `drop`, `sync` on a dropped change, and `new`'s own failure path call `unadopt()` on an issue that holds a seed entry, never `drop()`.

**Offline.** Readers that show serve the cache and say how old it is. Every write reads GitHub fresh and refuses when it can't, because a plan made on a stale copy could clash or file twice. GitHub numbering has no local fallback for the same reason (`ids_mode()`).

**Edge cases.**
- Two teammates open the first nit of a theme at once: two `Nits: <theme>` issues are made. Both are read, and the next nit goes on the lowest-numbered open one.
- Two teammates take the same id: R9's rename.
- A teammate edits an entry comment by hand: the edit is the entry from then on, checked by `vet`.
- A stranger comments on a public repo's issue: never read (R4).
- The repo switches from the file to issues: R19 names the leftover file, and moving it is 2026-12-24-21's job.

### Boundaries

- **Always:** with the key unset, the file register as today; every GitHub write recorded before and after; issue text read as untrusted; text written that names no agent.
- **Asks first:** each filing, edit and retirement, behind its skill's existing question; close's issue writes, behind close's question.
- **Never:**
  - an issue write before a yes;
  - a fallback to the file when GitHub can't answer;
  - core calling `gh`;
  - a commit of the register with issues on;
  - moving an existing register, triage labels or grilling, or retro reading issue history (2026-12-24-21, -19, -20).

## Contracts touched

- **One register, behind `register_of()`** (*The register*). Kept: the second backend sits behind the same four calls. **This changes the policy:** the register rule says `inbox-commit` "is the only code that commits the register alone, always on the base branch". With issues on, it commits nothing. `AGENTS.md` says so in this change (R22). The rule that the register never rides on a change's branch still holds, and more strongly.
- **Close's `Close` commit files and retires the register entries in the same commit** (*Closing*). **This changes the policy:** with issues on, they are GitHub writes, made under the same `_main_lock()` and kept from running twice by R8's record rather than by the commit. With the file backend nothing changes.
- **Writes made without a WAIT** (*Updates*). **This changes the policy:** `REGISTER_CACHE` is a fifth state write, beside the four caches. It is made by the same read-only readers, lives in the git common dir and dirties no checkout. `REGISTER_SENDS` is written only behind a yes, as `UPSTREAM_RECORD` is. No new write happens before a WAIT.
- **Core never calls `gh`; a tracker never reads `.sdlc/`** (*Trackers*). Kept: the rendering, markers, record and cache are core's (`register_github.py`), and the tracker takes dicts.
- **`recorded_issues()` is the one reader, one record per issue, the record before the issue is told** (*Intake*). Kept: triage files the seed before marking its intake issue, and verdicts are read by `_verdicts()` alone (R15). Seed holders aren't intake records, and intake skips them (R16).
- **Ids from `next_entry_ids()`, never a change number** (*The register*). Kept: seeds keep their dated ids, and a shared issue number is the change's, never the seed's id.
- **Numbering never falls back** (*Numbering*). Kept: `new --seed` only takes a number GitHub already gave, and refuses rather than claiming locally.
- **Output checks** (`artifact_gaps()`, `entry_problems()`, `GAP_STEPS`). Kept: they run before the first GitHub write.
- **Every skill reads `config` and names its keys in `READS_CONFIG`; one WAIT each.** Kept: `register.backend` is added for `idea`, `bug` and `triage`. What their yes approves changes from a commit to issue writes, which is a Tier 2 matter (process doc, *A skill's WAIT step*).
- **Nothing public names the agent.** Kept (R21).
- **The scripts run on Windows.** Every new `subprocess.run` names `encoding="utf-8"`, every write passes `newline="\n"`, and the new module imports no platform-only module at the top.
- **The board writes nothing.** Kept: it reads the cache only (R10).
- **Design notes are never in the register** (`test_nothing_else_names_the_notes`). Kept: notes are a comment of their own, never in `read()`'s text.

## Alternatives rejected

- **An uncommitted register per developer.** The person turned it down on 2026-12-24: it leaves durability, visibility, triage across a team and the team retrospective unsolved.
- **One issue for all follow-ups.** The person turned it down: it never closes, mixes themes, always shows the oldest nit's age, and notifies everyone of everything.
- **One issue per nit.** The person turned it down: the factory files up to five per change.
- **A checklist of nits in the issue body.** Two edits to one body can lose a teammate's nit, while appending a comment can't (the person's reasoning).
- **A seed's id as its issue number, or a nit's id as its comment's id.** Every existing reference is a dated id: `idea:` lines, `Retire <id>:`, `Nits taken in:` in history, `After:`, and `ENTRY_ID_RE` and `ref_matches()` everywhere. Comment ids are long database numbers with no day in them. And changes are GitHub-numbered, so issue numbers would put seed ids in the change number space.
- **The entry in the issue's body.** `sync` rewrites a change issue's body whole, so taking a seed's issue would erase the entry. One rule for all kinds (entry in a comment) also beats two.
- **Labels as the record.** Anyone with triage access can relabel, and a label can't hold a description. Labels mirror the text.
- **Removing the file register (the subtraction).** A repo with no GitHub tracker still needs it, and the intent keeps it.
- **Issues required where `[git] land = "pr"`** (from the design notes). The intent makes the key optional, with the file as the default. A requirement here would break every existing PR-landing repo on upgrade.
- **Close editing issues after its `Close` commit.** A rerun past that commit returns early (`_close_commit()`), so a stop there would lose the edits.
- **Every reader asking GitHub every time.** `status`, the seed path and autopilot read often, so the cache serves them, as `PR_CACHE` does.
- **The board fetching GitHub itself.** The board writes nothing and starts no unasked network work. It shows the copy `status` keeps.
- **GitHub issue types or Projects fields for the kind.** Issue types are an organisation feature and Projects needs a scope. Labels work on every repo.
- **Grilling or alignment at triage** (the person's aside in the notes). Out of scope: it is 2026-12-24-19, and 2026-12-23-13 for grilling at take-up.

## Verification

- `./check.sh`: ruff, format check, the full pytest including `tests/test_register_github.py` and the tests R1–R25 name, and `claude plugin validate --strict`. Healthy is all green with no test skipped beyond today's.
- `uv run --group dev pytest -q tests/test_register_github.py tests/test_register_lands.py tests/test_register_edits.py tests/test_intake.py tests/test_archive.py tests/test_factory_seed.py tests/test_autopilot.py tests/test_board.py tests/test_release_pull_request.py tests/test_modules.py tests/test_skills.py`: all pass. A run that collects nothing is a failure.
- `uv run --group dev pytest -q -m portable`: passes, as CI's Windows job runs it.
- `uv run --quiet --script scripts/sdlc.py config` in this repo: `register.backend` is `file`, with no warning.
- The checks.md sections *Sensitive path*, *Issues-mode questions*, *The docs name the issues register*, *Retag wording gone* and *Close deletes each nit* each exit 0.
- **The person's:** a live round on a scratch GitHub repo with `[register] backend = "issues"`:
  - file an idea with notes, a bug and two nits of one theme;
  - check the labels, the comments and the "blocked by" link;
  - retire a nit;
  - build the idea with `/sdlc:intent <id>` and see the change take its issue's number;
  - close it through a pull request, with a stop between steps;
  - check that nothing was filed twice and the theme issue closed with its last nit.
  This spends real GitHub calls and needs a person's account, so it is no requirement's check.

Questions resolved and left open

Resolved:
- **Seed id: issue number or `YYYY-MM-DD-N`?** It stays the dated id, held in the comment's marker. Every reference and reader uses dated ids (`ENTRY_ID_RE`, `ref_matches()`, `Nits taken in:` lines in history), and a seed and its change share the issue number, not the id. This overrides the design notes' "its id the comment's id", which the person discussed. Please confirm or overturn it.
- **Which reads work offline?** Readers that show serve the cache and say how old it is. Every write and its plan refuse until GitHub answers (R10).
- **How is `After:` held without "blocked by"?** By the entry's own line, always. The link is a mirror, skipped and named when it can't be set (R5).
- **Does close file before or after its `Close` commit?** After the merge and before the commit when landing locally; in the finish step after `verify` when landing through a pull request. A rerun past the `Close` commit returns early in `_close_commit()` (R11).
- **Where does the key live?** In a new `[register] backend`. `work.register` is a path `config` prints (`scripts/sdlc.py`, `config`'s `work` block), not a host key, and `CONFIG_KEYS` has no `[work]` section.

Left for the person:
- **Notes become public.** Today notes "may hold what the public entry can't". On a public repo, a notes comment is as public as the issue. You chose comments; R20 makes the question say so. Is that enough, or should notes stay a local file with issues on? That would keep them private but on one machine, which is the problem the intent names.
- **Triage verdicts on GitHub (R15)** is the riskiest new piece: `_verdicts()` reads marker comments through the tracker. Without it, a verdict-only triage run still commits on a local base that never lands. Keep it here, or split it out?
- **Bug retirements lose their `Sdlc-Retired:` trailer** with issues on, since there is no commit, so retro's counts read nothing until 2026-12-24-20 reads issue history. Is that gap acceptable for now?
- **`/sdlc:idea` now writes notes before `inbox-commit` in both modes (R14).** In file mode the outcome is the same file, but the skill's step order changes. Is that acceptable?
- **Disagreement, notes against intent:** the notes say issues are "required where `[git] land = "pr"`". The intent makes the key optional, defaulting to the file. I followed the intent and added no requirement or warning.
- **Not taken from the notes:** alignment or grilling at triage (2026-12-24-19, 2026-12-23-13). The "starts solo, turns on PRs later" case gets only R19's warning; the move itself is 2026-12-24-21.

Nits:
- **Taken:** 2026-12-25-1 (cost S, `scripts/closing.py` is edited here; R23). It is off-theme and adds the release test file to an already large change, so drop it if you'd rather keep scope tight.
- **Taken:** 2026-12-25-3 (cost S, `skills/idea/SKILL.md` Step 4 is edited; R24).
- **Taken:** 2026-12-25-4 (cost S, `docs/REFERENCE.md` is edited). The sentence is now at about line 1242, not 1230 (R25).
- **Left:** none.

Unread: none. The design notes name no image or file I couldn't read.
