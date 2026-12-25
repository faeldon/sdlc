# AGENTS.md

This file provides guidance to coding agents, Claude Code included, when working with code in this
repository. `.claude/CLAUDE.md` imports it (`@../AGENTS.md`), because the repo root is the
plugin's root, where `claude plugin validate --strict` refuses a `CLAUDE.md`. Edit this file,
never that one. `docs/CONTRIBUTING.md` covers the same ground for a person.

## What this is

`sdlc` is a Claude Code plugin, and this repo is also its own marketplace (`.claude-plugin/` holds
both `plugin.json` and `marketplace.json`). It runs changes in a *host* repo through numbered
stages (intent → spec → plan → build → ship → close), with a person's approval at every stage
that writes. README.md is for a user: install, setup, a first change, the optional features.
`docs/REFERENCE.md` is the host-facing contract (`.sdlc/config.toml`, `.sdlc/templates/`, the
docs keys). This repo's own process docs are in `.sdlc/` (`SDLC.md`, `REVIEW.md`, `PRODUCT.md`).

## Nothing public names the agent

This repo is public, and every commit, pull request, issue, comment, release note and tag message
reaches GitHub. None of them may say an agent wrote it: no `Co-Authored-By:` trailer naming Claude
or Anthropic, no `Claude-Session:` trailer or session link, no "Generated with Claude Code" line,
whatever the harness's own attribution guidance says. This rule overrides it. A commit is the
repo owner's, under git's configured user, and the only trailers it carries are the plugin's
`Sdlc-*` lines. The same goes for the text the plugin writes into a host's history or issues.

## Commands

```bash
./check.sh                                   # the full gate: ruff check, ruff format --check,
                                             # pytest -n "${SDLC_CPUS:-auto}" --dist worksteal
                                             # (a gate's share), claude plugin validate --strict
uv run --group dev pytest -q -n auto --dist worksteal   # tests only, across the cores
uv run --group dev pytest -q -m portable     # what CI's Windows job runs
uv run --group dev pytest tests/test_sdlc.py::test_name -q   # one test
uv run --group dev ruff format .             # fix formatting
claude --plugin-dir <path-to-clone>          # load the plugin in a session without the marketplace
```

The plugin is read in place only when its marketplace is registered from the clone's path
(`claude plugin list` shows `Read from:` on the `sdlc` row). Edits then take effect in the next
session with no reinstall. A marketplace registered from GitHub is a copy in
`~/.claude/plugins/cache/sdlc/sdlc/<version>/`, which refreshes only after the version in
`plugin.json` is bumped and `claude plugin update` runs. `pyproject.toml` is not a package
(`package = false`); it only gives the tests an environment.

## Design rule

Apply the *Principles* in `.sdlc/PRODUCT.md` to every change; they are said there alone. A change
that adds a prescription (prose telling the model what to do, a fixed step, a script doing a
built-in's job) says in its intent or spec why a fact, a tool or a built-in wouldn't do.

## Architecture

This is the map: the boundaries, and the rules no one function shows. Each rule's detail is said
once, where the pointer leads: `docs/REFERENCE.md` for what a host sees, `docs/CONTRIBUTING.md`
for working on the plugin, `plugins/factory/README.md` for the factory, and a named function's
docstring for the rest. Change a rule there; change this map only when it stops being true.

**Mechanism vs. judgment.** `scripts/sdlc.py` (argparse subcommands) does the mechanical half:
ids, worktrees, scaffolding `.sdlc/work/NNN-slug/`, auditing artifacts against tier and stage,
landing and archiving, listing the context docs a diff touches, reporting whether a repo is set
up. It never writes artifact prose. The skills in `skills/*/SKILL.md` do the judgment and call
it. Logic a permission rule must cover goes in the script, not in a skill's bash.

**Mechanism vs. policy.** The plugin knows nothing about what a host builds. Everything
host-specific comes from `.sdlc/config.toml`, read only by `sdlc.py config`, which `load_config()`
resolves once (every doc path included), so no reader has its own. Skills ask `config` rather than
guessing. `guide/` is read in place and never copied, `defaults/` is copied into a host once and is
the host's after, and `templates/` is the shape of each file the plugin writes itself, overridable
in `.sdlc/templates/`. A host's process and review docs are always its answers to the guides, read
block by block (`doc_units()`). REFERENCE.md, *The docs* and *Templates*.

**Modules loaded by path.** The trackers and every other module in `scripts/` are loaded by path,
never imported: `uv run --script` and the tests put different directories on `sys.path`. `retro.py`,
`board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py` (the base branch's CI),
`pr_reading.py` (a proposed change's pull request as GitHub has it), `upstream.py` (a bug filed on
the plugin's repo), `pull_review.py` (a teammate's pull request, reviewed), `register_file.py` and
`register_github.py` (the register as a file or as GitHub issues) are bound to a live view of
`sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's stand-in reaches them;
`board.py` loads only when `board` runs. The factory's `landing.py`, `train.py` and `patch_round.py`
are bound the same way to `factory.py`'s, as `factory.<name>`, and reach each other through it
(`factory.train.<name>`). `metrics.py`, `indicators.py` and `run_records.py` are pure: no subprocess
and no import of `sdlc.py`; the board, close and retro reach `run_records.py` through their binding,
as `sdlc.run_records`. `run_records.py` is the one reader of a factory run's records (495), loaded
by both scripts with nothing bound into it (*The factory*, below). A record is parsed there alone:
no factory script defines a name it defines, but the pairs `tests/test_modules.py` lists in
`KEPT_APART`. `closing.py`, `landing.py` and `train.py` are apart so `[review] sensitive` can name
them: a function lives there when it is close's, the push's, the lock's, a release's through a pull
request, the landing's or the train's, or only code there calls it (`tests/test_modules.py`). Each
module's docstring is its contract.

**The base branch: `git.base`.** `main` in this file means the base branch a host names in
`[git] base`, or that `_resolve_trunk()` detects (`main`, else `origin/HEAD`'s branch). The code
passes it as `trunk`, since `base` already means a boundary or a merge base there. Never write
`main` into a git call: `test_no_git_call_names_main_itself` fails on one, and a host on `master`
would get stuck at that step. A command that writes asks `trunk_refusal()` first.

**Tiers and stages.** Tier 0 gets no folder, Tier 1 an `intent.md`, Tier 2 `intent.md`, `spec.md`
and `plan.md`. `run_records.py`'s `STAGE_LIFECYCLE` declares the stages in order, what moves a
change between them and each step's guard, and `STAGES`, `SPEC_REQUIRED_FROM` and
`PLAN_REQUIRED_FROM` are read from it: with `TIER_ARTIFACTS`, they define what `vet` requires. It
and the tables for a patch round (`PATCH_LIFECYCLE`), a train (`TRAIN_LIFECYCLE`, and
`MEMBER_LIFECYCLE` for each change in it), a deploy (`DEPLOY_LIFECYCLE`), a change's pull request
(`PROPOSAL_LIFECYCLE`) and a release's (`RELEASE_LIFECYCLE`) are where their states, moves and
guards are declared. A guard a table names is read from it, never listed again inline; a command
with none there (`mark-spec`, `write-spec`, `tell`) still compares the stage itself:
CONTRIBUTING.md, *The lifecycle tables*. A file with two or more lines starting with `<` outside a
code fence is an unfilled scaffold. Frontmatter values (`id`, `depends_on:`, issue fields) are read
as text (`frontmatter_list()`), never through YAML, which reads `012` as octal 10 and `1.10` as 1.1.

**`.sdlc/work/` is committed, one folder per branch.** A change's folder lives on its branch, in
its worktree at `.claude/worktrees/NNN-slug`, from `new` until close removes it from `main` in a
`Close NNN-slug` commit: history is the copy. Only `/sdlc:close` and `/sdlc:drop` leave the
worktree. `change_dirs()` finds folders, never the copies a worktree inherits; `main_root()` is
for state, the lock and the worktree list. Every path to the folder, on disk and in git, is built
from `work_rel()`, never a literal (`test_no_literal_work_path_in_the_script`). The old `work/`
is `HISTORY_WORK`, named only where history is read, for good: `CHANGE_FOLDERS`,
`next_entry_ids()` and `checkout_of()`. REFERENCE.md, *`.sdlc/work/` and worktrees*.

**Numbering: `ids_mode()`.** It follows the tracker, and never falls back from one scheme to the
other: two schemes hand out a number twice. A local number is claimed under `_main_lock()`, on a
lock in the git common dir that every worktree shares, never in a tree, and `new` writes
`.sdlc/last-id` in the change's worktree, so the main checkout is never dirty (`claim()`,
`next_id()`, REFERENCE.md *Numbering*). IDs are at least three digits: match them with
`names_change()`, never by prefix or `[:3]`.

**Trackers: `tracker()`.** Each is `scripts/trackers/<name>.py`, loaded only when `archive.target`
names it, or, the GitHub one alone, by `upstream` (`scripts/upstream.py`), to file a host's bug in
the plugin on the plugin's repo, the running manifest's `repository`. Core renders the issue
(`render_issue()`) and hands the tracker a dict; a tracker never reads `.sdlc/` (the change folder
included), and core never calls `gh`. `sync` mirrors an open change and never creates an issue.
`register_github.py` is core's too; `intake()` skips `SEED_LABELS`. The interface: CONTRIBUTING.md,
*Writing a tracker*; what a host sees: REFERENCE.md, *Trackers* and *The project doc*.

**Writes before a WAIT.** Ten, each a named exception to confirm-before-writing: ship's `base` and
`resolve`, which move only the change's own branch and print the undo; the factory's `fresh`, which
is those two, run through `sdlc.py` by its build skill before the spec-writer drafts, and
leaves the worktree as it found it on a conflict; ship's `findings.md`, which decides nothing; the
factory's `cases` (and `cases --skip`), which writes the same `Skill evals:` line of it before
`land`'s WAIT, so the yes approves a failed case it has seen (`cmd_cases()`); and `/sdlc:bug`'s
input file for a bug in the plugin, `UPSTREAM_INPUT` in the git common dir, which `upstream
--render` turns into the exact body the WAIT shows, and which decides nothing and dirties no
checkout. Its record, `UPSTREAM_RECORD`, is written only after the yes, and an upstream number never
enters the host's issue records (`upstream_send()`). And `/sdlc:review-pr`'s workspace in the git
common dir (`REVIEW_DIR`): the pull request as read and the review drafted of it, which sends
nothing and dirties no checkout. And the factory's seed path,
`/sdlc-factory:build <register id> …`, which drafts a seed group's intent, its design notes
(`notes.md`, never committed: `seed` starts it from the ones kept when the seeds were filed, 545,
and `open-seed` moves it to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec
(the spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
command until `open-seed` runs after the yes, refusing a draft, the notes, group or setup command
that changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). And the factory's
`start --for build` on an approving hold that doesn't start for a reason other than still waiting
on its changes (`only_waiting()`), which adds `RELEASED:` to the change's `runs/held.md`,
vouched, before the build question: it only takes the earlier yes away, and never under autopilot
(`cmd_start()`, `spend_hold()`). And autopilot's ranking, `.sdlc/reports/autopilot-ranking.md`
in the main checkout (`RANKING_FILE`), which the skill's session drafts and writes before the
question: ignored by the `.gitignore` in `.sdlc/reports/`, which `--preview` makes sure of when a
ranking is needed or `--seeds` names any, the one thing it writes (`preview()`, 520), it decides
nothing until `--begin` takes it, only by the hash `--preview` showed, and removes it
(`read_ranking()`, `begin_ranking()`, 513). Never a stash (the stack is shared across worktrees),
and never a merge of `main` into the branch, which close would put on `main`'s first-parent line,
where `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`.

**Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()` and `_push()`. Every git
step is one git refuses when something would be lost, and a rerun resumes where a failed step
stopped. A refused push is `push_failed` and a failed cleanup `cleanup_failed`, never a failed
close: the change has landed. The `Close` commit removes the folder and, in the same commit, files
and retires the change's register entries (`_close_commit()`, `register_plan()`), so its first
parent is still the change's commit; on GitHub issues it writes them there first, and through a pull
request in `_step_register()`. Close holds `_main_lock()` from its merge to that commit (reentrant
within a thread; a handoff inherits it until the child's `Close` commit, `_hand_back()`), so no
`File` commit comes between the two, and refuses a branch carrying another change's commits
(`_carries_others()`), which a stopped train leaves. The host's `close_cleanup` is read from the
base branch's config as it was before the merge (`_config_at()`), so a change can't turn on its own,
and runs only behind the question's yes: with `_step_remove_notes()`, all close deletes beyond the
change's folder, worktree and branch. `land_deploy`, read the same way, is the one host command
close runs for a landed change (`_step_deploy()`), once, after the push and before the cleanup,
never retried, nothing read into what it prints but a handover exit's one `command` line: `stopped`
is a report key, never a failed close. Its record, `DEPLOY_RECORD` in the git common dir, moves by
`DEPLOY_LIFECYCLE`, a rerun runs it only holding `DEPLOY_LOCK`, and while the record holds one close
refuses another change (`_open_deploys()`): REFERENCE.md, *Configuration*. In this repo, close hands
itself to `main`'s script and then to the merged one (`_handoff()`), and the commands ship runs from
a change's worktree to the change's own script (`_own_script()`): CONTRIBUTING.md, *When a change
lands*.

**Landing through a pull request: `_close_pr()`,** where the base branch's `[git] land` is `"pr"`
(`_through_pr()`, read as the deploy is). A first run of close pushes the change's own branch with
its `Close` commit and opens a pull request through the tracker's `propose()`; a later one, by
`run_records.proposal_state()`, waits, brings the branch up to date, or finishes it once GitHub
merged it by rebase, checking the shape and committing and pushing nothing. The plugin never merges
one, and close never approves or reviews one: only `/sdlc:review-pr` posts a review, on a
teammate's, with the verdict its yes named (`pull_review.py`). Plain commits a teammate pushed on
top of close's own are folded into the change's commit, credited by `Co-authored-by:`, only behind a
yes naming each (`_read_fixups()`, `_folded()`), so the pull request keeps its one shape; a
rewritten branch, a merge or anything in or replacing `work_rel()` is refused. While it waits, the
`Close` commit is only on the remote branch and under `PROPOSED_REF`, never on the local branch,
whose folder every reader needs. The record, `PROPOSALS` in the git common dir, says how far close
got, and close decides from it and its own reading alone; `status` and the board also say what
GitHub says now (`proposal_said()`), each reading the tracker at most once in `PR_EVERY`
(`scripts/pr_reading.py`), and list teammates' open ones, never as changes here
(`remote_proposals()`). Close writes it, and one command beside it: `sdlc.py checkout`, which makes
a change's worktree on another machine from its remote branch (`cmd_checkout()`), rebuilds it from
the `Close` commit there (`proposed_entry()`, `adopt_proposal()`), never with the pull request's
number, so the first close on that machine asks. `Sdlc-LandedVia` says how many commits to count
back from the `Close` (`_change_base()`), whose author date is the proposal's day (`measured_at`).
One yes covers the later runs unless what it named changed: the script words the question and says
`asks` (`_covered()`, `_question()`), and a run records or runs only the deploy and cleanup a yes
named (`_agreed()`, by the key `--approved` carries). It never finishes over commits the pull
request merged without (`_unmerged()`). A factory train proposes this way, one change at a time
(`landing._pr_propose()`). REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.

**Dropping.** `/sdlc:drop` writes the reason; `sdlc.py drop` stamps `stage: dropped` and commits the
folder on its branch (`cmd_drop()`); close records it on `main` as a `Drop NNN-slug` merge that
keeps `main`'s tree (`_drop_record()`), or, where `land` is `"pr"`, on its issue alone
(`_close_apart()`). A shipped change is dropped only while its pull request hasn't merged
(`_undroppable()`), which close withdraws first. `closed_changes()`, and so release, never sees a
dropped change; `dropped_changes()` gives them to `retro`.

**Releasing: `unreleased()`.** `closed_changes()` is the one walk over landed changes, each
`Close` commit on `main`'s first-parent line. `cmd_release` takes every tracked file it changed
into the release commit, which is safe only because `_release_refusals()` refuses a main checkout
with uncommitted tracked changes: loosen that and the release commit sweeps up unrelated work. A
shim in `sdlc.py`, a `RETIRED_KEYS` entry included, gets an entry in `.sdlc/deprecations.toml`; a
path kept for good (whatever reads what history holds) is not a shim. Where the base branch's `[git]
land` is `"pr"`, or a release is already proposed, `cmd_release()` hands it to
`closing._release_pr()` (534), which pushes `sdlc-release` alone and, by
`run_records.release_state()`, waits, makes the commit again or tags what GitHub merged: only a
commit the remote's base branch holds, merged as it was proposed. A run on another plan than the one
`RELEASE_RECORD` says a yes covered asks first (`_release_agreed()`). REFERENCE.md, *Releases*.

**Retrospectives: `retro()`.** Read-only but for its report, and bounded by the newest
`Retrospective YYYY-MM-DD` commit, which only `cmd_retro_commit` writes (or proposes, where `land`
is `"pr"`: `closing._record_pr()`; its `Sdlc-Counted` commit starts the next window), holding the
direction doc, the register, the product doc and the report, nothing else. It reads the day's
insights draft, `.sdlc/retros/<date>.insights.md`, and its experience draft (`<date>.experience.md`,
the person's rating), which the skill writes after its yes, into the report's `## Insights` and
`## Experience`, and removes each, uncommitted, once the commit is made; the report is from history
but for those answers, each from an `sdlc:insight` agent the skill spawns on one pillar's figures
(`retro --insights`, which runs no host command). It runs the host's `retro.evidence`,
`retro.indicators` and `retro.test_times` (`_evidence()`, the only place they run), and its report
runs `retro.indicators` alone, read back by the next one, so `retro` is not in `READ_ONLY`. Rework
across changes is only what a change declares (`_rework()`); blame's matches are questions, never
counted. Its `surface` is built from the code (`COMMANDS`, `CONFIG_KEYS`, the skill folders), never
a list kept by hand, and an item no record could show is `unmeasured`, never `unused`;
`docs/FEATURES.md` and `docs/PROCESS.md` are the maps of it, checked against the code by
`tests/test_feature_map.py`. In the plugin's own repo alone, with a gitignored `.sdlc/hosts.local`,
it also reads the listed host repos' history, by git reads alone (`read_host()`), into `hosts`:
counts and fixed words only, never a host's name or path, and never pooled with this repo's figures.
The person alone runs `sdlc.py hosts`, which prints paths, to the terminal, and whose `--fetch` is
the one write to a host, its remote-tracking base alone, and `sdlc.py harness`, which writes only
its ignored snapshot and makes a paid call only with `--probe`: neither is in `READ_ONLY` or
`ALLOW_RULES`. `scripts/retro.py`'s docstring; CONTRIBUTING.md, *How a change is made here*;
REFERENCE.md, *Retrospectives*, *The product doc* and *A retrospective's window*.

**The board: `scripts/board.py`.** It writes nothing, `stage:` included, serves `127.0.0.1`
alone, and is in neither `READ_ONLY` nor `ALLOW_RULES`: no model starts a server unasked. A change
built by hand moves across its columns by what it touched, whether ship's review ran, and whether
`sdlc.py gate` left a green record on the build as it stands (`seen_stage()`, `hand_gate()`;
`cmd_gate()` writes `build/gate.md` in `factory.py`'s record shape, its copies pinned by
`tests/test_hand_gate.py`), never by a stage the board stamps; the hand gate also gates a factory
run at `stage: test`, and only there, where its green record clears the approver's `gate`
reasons (`needs_of()`). Its columns name the state of the work, the same for either tool, by
`column()`, which lives in `sdlc.py` beside `needs_of()` and `seen_stage()`, so `status` prints its
sections by the same rule without loading the board. It reads a factory run's files through
`scripts/run_records.py`, as `status`, the hand gate, close and the factory itself do, and the page
builds every node with `textContent`, never from a string of HTML. Its register is one `next_up()`
call, as `status` makes it, reshaped and never ranked again (`register()`), and a seed group the
factory drafts is a card, never a change, so it enters neither `column()` nor `needs_of()`
(`seed_drafts()`). A second `board` calls a port's board its own only when their `repo_id`s match
(`cmd_board()`), and a train card says it runs unattended only while another process holds the
train's run lock, opened read-only and never created (`train_run_held()`, which `status` asks too).
Its docstring; REFERENCE.md, *`.sdlc/work/` and worktrees* (The board).

**The register: `inbox_entries()`.** `.sdlc/work/inbox.md` is the one register of change requests,
or GitHub issues by the base branch's `[register] backend` (558). Every entry is a seed, and its tag
is its kind (`[idea]`, `[bug]` or `[nit]`), so say "seed" for any entry and "idea" for the kind. Ids
come from `next_entry_ids()`, a space of their own, never a change number. A reference is an id,
bare, or a title, quoted (`ref_matches()`, `same_ref()`); titles are read for good, but never match
an entry by title alone. `sdlc.py` reads and changes the current register through one interface,
`register_of()`'s backend (the factory reads it through `register_text()`, and a train's
`drop_entries()` edits the file): a skill reads with `entries` and hands `inbox-commit --from` the
approved text, never opening the file. On issues nothing commits it: a write is recorded first in
`REGISTER_SENDS`, never made twice. `inbox-commit` (`cmd_inbox_commit()`) is the only code that
commits the register alone, always on the base branch in the main checkout, so an entry never rides
on a change's branch, where a drop would lose it and every landing would conflict on it. Release,
publish and measuring never read it (`test_release_publish_and_measuring_never_read_the_register`).
What ship and the factory's landing file or retire is held in the change's `entries.md`
(`held_entries()`, the factory's copies pinned) until close files it (*Closing*); `ship` refuses an
uncommitted register edit, and `drop` a held entry. Design notes are never in it (`FILED_NOTES`,
`test_nothing_else_names_the_notes`). REFERENCE.md, *`.sdlc/work/` and worktrees*.

**Intake: `recorded_issues()`.** Each issue the repo records has exactly one record (an entry's
`Issue:` line, a change's `closes:` line, or an `Sdlc-Triaged:` trailer, on issues a comment,
`_verdicts()`), and `recorded_issues()` is the one reader of all three and decides what each issue
shows; the tracker only sets it. The record is always made before the issue is told, so a rerun
finishes a run that stopped and nothing is filed twice. REFERENCE.md, *`.sdlc/work/` and worktrees*
(Issues people file).

**Metrics: `scripts/metrics.py`.** Close's `measure` step writes a change's numbers as `Sdlc-*`
trailers on its `Close` commit: numbers and names only. The event list and trailer format are a
contract (the module's docstring): extend them, never redefine. Measuring never refuses: a failure
is `Sdlc-Coverage: none: <reason>`. A change's own numbers are printed only with `--metrics`
(`_lean()`), and every summary is built from the full records first. REFERENCE.md, *Metrics*.

**Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/setup.json` each time setup
writes, and `drift` compares three ways (the default now, the recorded hash, the host's text), so a
block the host changed is never proposed. `status`'s setup nudge (`setup_nudge()`) runs `drift` only
when the record is older than the plugin, and shows only while `drift_pending()`, the rule
`complete` shares, so a release that changed nothing leaves no nudge and no record to write.
`breaking` is only what the plugin would now misread: rename or drop a config key, or make the
script read a new template heading, and `RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the
same change. `git.attribution` has no default on purpose: unset is a question setup asks.
`readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false: a wrong
true skips a host's setup without a word. The `setup` case's fixture must stay complete
(`test_the_set_up_fixture_is_complete`). A nudge in `status` is never a problem: `vet --strict`
refuses. Setup's one yes also commits what it wrote, through `setup-commit` (`cmd_setup_commit()`):
one commit on the base branch in the main checkout, or proposed where `land` is `"pr"`
(`closing._record_pr()`), under `_main_lock()`, of the named paths that changed and
`.sdlc/setup.json` alone, staged by literal pathspec, never the tree whole, and only paths
`setup_writable()` allows, never one under `work_rel()` (the register stays `inbox-commit`'s and
close's). Its subject is `SETUP_SUBJECTS`' and its message nothing else, no trailer; every refusal
is found before anything is staged, and a commit git refuses is unstaged again. It never pushes the
base branch and is never in `READ_ONLY`; its `--check`, run before setup's question, writes nothing,
so it is no write before a WAIT. REFERENCE.md, *After an update*; `cmd_record()`, `cmd_readiness()`.

**Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
(`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, which runs
`sdlc.py update --hook` at a session's `startup`. It only advises: one line or nothing, exit 0
always, never an update; the line is the release's, else setup's (`setup_nudge()`). The check
(`scripts/updates.py`) is one `git ls-remote` on the running manifest's `repository` and one
`claude plugin list --json` (`plugin_installs()`, its one reader), at most once a day: the answer is
cached in `sdlc-update.json` in the git common dir (`UPDATE_CACHE`). That cache and the base
branch's CI reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write),
each proposed change's pull request as GitHub has it, `sdlc-pull-requests.json` (`PR_CACHE`, which
`status` writes and the board only reads), and ship's marker of the step a ship by hand is at,
`sdlc-ship.<NNN-slug>.json` (`SHIP_MARKER`, written by ship's steps only with `--shipping`, removed
by `ship`, read by `shipping_of()` for the board and `status`, and holding ship's review rounds,
`review_rounds_of()`), and the issues register's reading, `sdlc-register.json` (`REGISTER_CACHE`,
558), are the five writes made with no WAIT outside the ten above, since each is state like the main
lock, not an artifact, and dirties no checkout; on a deep diff a round also keeps each path's
content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. The factory makes one
more write of that kind: `land-check --asking`, run once in the land skill's Step 2, records what
that question shows in the git common dir (`LAND_SHOWN`, `write_shown()`, 510), so the next question
leads with what changed; it is refused in an agent's session and under autopilot. `status` reads
only the update cache (`update_nudge()`), and reaches the tracker for CI at most once in `CI_EVERY`
per tip, and for pull requests once in `PR_EVERY`; a copy read in place (`in_place()`, its root has
`.git`) is never checked or told. `update` writes and reaches the network, so it is not in
`READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script lists behind its WAIT, and
setup stops on `update --installed`'s `restart_first`. REFERENCE.md, *After an update*.

**Output checks: `artifact_gaps()`.** A plain request is the person's consent to the step it
names, so no hook stands between a model and a skill's step; the script checks what a step
publishes or commits instead, wherever it was written. `sync`, `ship` and `close` (before its
merge, never on a dropped change or a rerun past it) refuse a change whose intent lacks what its
skill writes (`origin:`, `serves:` with a product doc, a filled Problem, Outcome and a Tier 1's
Approach, no template prompt line outside a fence) or whose Tier 2 spec or plan is unwritten, and
`inbox-commit` and close refuse a filed or changed register entry that lacks its kind's lines
(`entry_problems()`), each before its first write and each gap naming the skill step that
supplies it (`GAP_STEPS`, pinned to the skills by `tests/test_output_checks.py`); `vet` reports
the same gaps. Close's `measure` records the stages run outside their skill as `Sdlc-ByHand`
(`metrics.by_hand()`). REFERENCE.md, *Output checks*.

**Ship.** Context docs are checked at ship, not close: `sdlc.py context` lists them, and ship
shows an edit with its findings and commits it with the change; close has no `Edit`. Ship reads a
change through one read-only `preflight` call and asks the question `preflight --question` words
(`ship_question()`), never one worded by hand. A new list ship needs is a new part of
`cmd_preflight()`, not a new command in the skill; what only some runs need is a side file
`preflight`'s `branches` names (`SHIP_BRANCHES`), while the WAIT and every rule that binds each
run stay in `SKILL.md`. Ship, the factory's `carry`, and its `land --close` write `findings.md`,
and `sdlc.py` only reads it (`findings_entries()`); `fix` never reaches a commit. `[review]
sensitive` and `irreversible` are matched by the script (`risk_paths()`), never judged by a skill,
and read from the base branch's config, so a change can't lighten its own review; risk never
changes a tier. The fresh review is `agents/reviewer.md` (`sdlc:reviewer`). The further passes
`preflight`'s `passes` part names (`_passes_report()`, never on a factory run) are four more core
agents, `sdlc:security`, `sdlc:docs`, `sdlc:ui` and `sdlc:ux`, and the behaviour check, ship's own
session running each command behind the person's prompt. Every core agent has `Read`, `Grep` and
`Glob` and nothing that writes. Acceptance checks (`acceptance()`)
run only through `accept`, and are never rerun by a later change. REFERENCE.md, *`.sdlc/work/` and
worktrees* and *Risky paths*.

**The skills' cases: `evals/`.** A `claude plugin eval` suite in this plugin's repo, or a host's
own suite, declared by its base branch's `[cases]` `scope` and `run` (`_cases_report()`, which
takes `evals/` first, `has_cases()`, 313). No command name holds `eval`, which the harness refuses
from a worktree session. Every run is a paid model call (by the host's contract, for a host's), so
`run-cases`, the only caller of a host's `run`, is never in `ALLOW_RULES`, a skill's
`allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from
a fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the
change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which
`land-check` runs the same way (365), the only host commands a read-only reading
(`preflight`, `land-check`, read-only but under `--asking`, *Updates* above) runs, each with no
prompt (`_base_tree()`, 325; REFERENCE.md,
*Your own skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.
`tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that
breaks one fails the gate, not a paid run.
CONTRIBUTING.md, *The skills' cases*.

**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
and `factory.py`'s docstring describe it. `sdlc`'s cached copy carries the folder but never loads it
(`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's `yes, for the
factory`, the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`). `factory.py`
never imports `sdlc.py`, nor `sdlc` runs `factory.py`: each reads the other's files with copies of
its parsing, pinned by tests, and the factory README's *What sdlc reads and writes of the factory's*
lists all `sdlc` touches. A run's records are the exception, read in `scripts/run_records.py` alone,
which both scripts load, the factory through `sdlc_path()`, so every factory command needs the
`sdlc` of its own version beside it. Agents that judge have no Write; only the builder and the
resolver edit (the resolver only the files a train conflict names), no agent commits, and no agent
but the builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent`
is the one place the factory runs `claude`, and `_run_check()` (`gate`, `check`) the one place it
runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and
`land-check`'s `[land] probe`, whose `SDLC-PROBE:` line is a signal alone. Every child gets
`child_env()`, built on `host_env()`, and every git call `git_env()`. `landing.py` is the one place
it commits, through `sdlc`'s own `ship` and `close`, so a host's deploy runs only through close; a
batch lands as a train (`train.py`), which commits nothing and proposes where `land` is `"pr"`, its
`train --run` stopped between steps by `--cancel`. No agent edits an approved spec: `move`, `amend`
and `rewrite` are its only edits, each fixed, on the person's answer; `tell` and `instruct` are the
person's writes, refused in an agent's session. A gate, build or accept record is a verdict only
while the records ledger vouches for it (`vouched()`). The landing's WAIT approves itself only when
no change carries a risk signal, recorded as `Sdlc-Landed: by=auto`, never as the person's. Every
heavy step holds its weight of `[machine] slots`, on locks in the git common dir, never `sdlc.lock`.
The factory's one hook is `SessionStart` on `compact`, which prints the supervisor's
`prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`). The eval and the
review write only under `.sdlc/reports/`, never the register. `landing.py`, `train.py`,
`patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and
`run_state.py` are each loaded by path and bound to `factory.py`'s names, each one's docstring its
rules, and the README's *Mechanism* names each; `STEPS` and the README's table bound every step.

**Autopilot: `scripts/autopilot.py`.** `/sdlc-factory:autopilot` is the one mode whose single WAIT
approves a bounded run in which intents are opened and specs copied and built on unseen. A seed
nobody ranked comes in only when `--seeds` names it, under a ranking the WAIT shows and `--begin`
fixes, the run's own and never written to the register (`candidates()`, 513). Its state
(`AUTOPILOT_STATE`) and run lock (`AUTOPILOT_RUN_LOCK`) are in the git common dir, and each step is
a subprocess told by `AUTOPILOT_RUN_ENV`, which `factory.py` takes out of its own env as it starts
(`take_markers()`), as it does `TRAIN_RUN_ENV`, so no host command, `sdlc.py`, git hook or agent it
starts sees either; only `loop_env()` gives them back, to a loop's own children. `--by autopilot`
is refused to every process but those children (`autopilot_running()`), and no skill but its own
names it (`test_only_autopilot_names_by_autopilot`): a guard against inheriting the marker by
accident, not a boundary against a same-user process that sets it on purpose. Its calls are always
its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and `person` that no reader folds
into either, `→ decided by autopilot:` on the ledger (`DECIDED_AUTOPILOT`, never `DECIDED`), and
`opened_by: autopilot` on an intent. It never upgrades a change, moves, changes or drops a
requirement, runs cases, reasks an agent, starts a session on Fable, opens or steps a patch
round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses.
It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
irreversible` and `sensitive`) or the running plugin's own code whatever `guards` says
(`own_paths()`), and ends a run whose own code changes under it (`code_changed()`). Its budgets,
its limits and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`. Its docstring and
the factory README's *Autopilot* say the rest.

## Invariants the tests enforce

Changing a skill or the script usually means satisfying these, so know them before editing:

- **Skills** (`tests/test_skills.py`): `name` in frontmatter equals the directory name; the
  description is >80 chars and says when *not* to use it; `disable-model-invocation: true` and
  `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
  `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, `review-pr`, and
  the factory's `build`, `eval`, `review`, `land`, `decide` and `instruct`) have exactly one heading
  containing
  `WAIT`, in `SKILL.md`, which asks its literal question in an `AskUserQuestion` dialog (2–4
  answers, publish's and review-pr's `no` first, only a chosen yes approves), its yes options
  carrying what the yes writes as their `preview` (cut past 40 lines to its approving part, naming
  where the rest is;
  the script's own text where a script renders it, as `preflight --preview`, `start`'s and
  `agent`'s `preview` and `land-check`'s `preview`), and as text, right after the preview's text,
  where none can be shown (`test_every_wait_asks_in_a_dialog`,
  `test_every_wait_names_its_preview`); where the script gives `details` beside its `question`,
  the dialog offers `show the details`, which prints them and asks again, approving nothing;
  metrics read a dialog's answer in the WAIT's span as the approval. A skill's side files (any
  other `*.md` in its folder) are part of it: `SKILL.md` names each, none holds frontmatter, a
  WAIT, a commit or `sdlc.py ship`, and the rules below cover their commands too. Every call to a
  script is literally
  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/<script>`, never a host interpreter,
  where `<script>` is the plugin's own: `sdlc.py`, or `factory.py` for `sdlc-factory`. Each skill
  must run its script's `config` and name the config keys listed in `READS_CONFIG`.
- **Only the named steps push** (`tests/test_skills.py::test_only_the_named_steps_push`): no
  skill has a `push` rule or runs `git push`; the core's two git pushes are in `closing.py`.
  `_push()`, never forced, is called only by `cmd_publish`, and through `_push_plan()` by
  `cmd_close`, `cmd_release` and, for the tags of a release its pull request landed, release's
  `_push_tags()`, so each pushes only when `git.push` names it, behind the question it already
  asks. `_push_change()`, the one forced push, is called only for what lands, or was proposed,
  through a pull request: by close's `_propose()`, for the change's own branch alone, and by
  release's `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the
  second deletes: once a release has merged, or, in the local release made after its pull request
  was closed unmerged (`_leave_proposal()`), when `git.push` names release and the question named
  the deletion; and by `_push_record()` and `_drop_record_branch()`, for a retrospective's or a
  setup refresh's own branch alone (`RECORD_BRANCH_RE`), which the second deletes once merged, or
  as a new one replaces one closed unmerged, only while it holds the commit pushed there. Each
  names in its lease the exact commit expected there, and the base branch is always refused. Ship
  never pushes.
- **Narrow `allowed-tools`** (`tests/test_skills.py`): a skill's `allowed-tools` *grants* each tool
  without a prompt for the turn that runs it; it restricts nothing. So no skill lists plain `Bash`:
  each lists a `Bash(...)` rule per command it runs, written exactly as the skill runs it (quotes
  and `${CLAUDE_PLUGIN_ROOT}` included). Tests check every command in a bash block has a rule and
  every rule is used. Keep bash blocks to plain commands joined by `&&`, `||`, `;` or `|`: no
  `if`, loops or brace groups, which rules can't cover precisely; put that logic in `sdlc.py`.
- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`): nothing anywhere in
  the repo, tests and docs included, may cite a project the plugin has been used in (by name, by
  calling it the original host, or by citing a change from its history by folder number), or say
  how the author's machine is laid out (a home directory path; write `<path-to-clone>`).
  `PATTERNS` describe shapes and name nothing, since a name listed there would be the one mention
  left. Specific terms go one regex per line in `.sdlc/terms.local`, gitignored, which the
  test reads from the main checkout when it exists. Test data uses neutral examples
  (`reopen-drafts`), not another repo's domain.
- **One shape for the shipped docs** (`tests/test_defaults.py`): every file in `defaults/` and
  `templates/` (found by glob) runs, top to bottom: frontmatter only where `sdlc.py` reads keys,
  holding keys only (`# key: value` when off, never prose comments); one `# ` title, the doc's
  plain name (`# Process`, `# Review`), or `# NNN — TITLE` in a change template; a `>` note saying
  what the file is for and what the plugin reads from it; then `##` sections, every `<…>` prompt
  inside one. No `---` rules, no skipped heading levels. A doc's note stays in a host's copy, so
  it never says "default". `templates/issue.md` and `templates/changelog.md` are the two exceptions:
  their text is every issue's body and every release's changelog section, rendered verbatim.
- **This repo's process docs hold only its answers** (`tests/test_defaults.py`): `.sdlc/SDLC.md`
  and `.sdlc/REVIEW.md` are this plugin's own answers to `guide/process.md` and `guide/review.md`.
  Every block sits under a heading the guide has, and none restates the guide's word for word. An
  improvement any repo could use goes into the guide; only what is true of this plugin alone
  stays here. Every answer slot in the guide is a block of its own, keyed as the prompt that asks
  for it in `defaults/` (`test_every_prompt_sits_in_a_guide_slot`), and the guide asks nothing
  itself. A change that edits `defaults/` or `guide/` also runs `scripts/sdlc.py record` from its
  own checkout, so `.sdlc/setup.json` matches what it ships: the gate fails while `sdlc.py drift`
  reports anything here.
- **`stamp_shipped` edits frontmatter lines in place.** Do not refactor it to round-trip through
  `frontmatter.dumps()`: that turns `id: 001` into `1`, reorders keys and writes `idea: null`.
  `tests/test_sdlc.py` pins this.
- **Script dependencies** are declared inline (PEP 723 block at the top of `sdlc.py`) and mirrored
  in the `dev` group of `pyproject.toml`; keep the two in step. `tests/test_adoption.py` runs a
  change from `new` to `close` via `uv run --script` in a bare scratch repo (with `VIRTUAL_ENV`
  dropped) to prove a missing dependency or host assumption would fail.
- **The scripts run on Windows** (`tests/test_windows.py`): no module that exists on one platform
  (`fcntl`, `msvcrt`) is imported at the top of a script, only inside the function that needs it;
  every text-mode `subprocess.run` names `encoding="utf-8"` (with `errors="replace"` for a host's
  commands), since the default is the locale's code page; never `shell=True`, but `_sh()`, which
  is `sh -c` everywhere, for a host's commands (`_agent_shell()` runs an agent's own, in the Bash
  tool's bash or zsh; `trackers/command.py`'s copy is pinned to it, as `factory.py`'s
  `_utf8_streams` is to `sdlc.py`'s); every `write_text`, and every `open()` that writes text,
  passes `newline="\n"`; a repo path shown or compared with git's output is `as_posix()`. A test
  that must pass on Windows is marked `portable`: CI's Windows job (`.github/workflows/check.yml`)
  runs only those, since the rest lean on shebang fakes Windows can't run.
- The manifest name must stay `sdlc` (it namespaces every skill), and the license `MIT`,
  matching `LICENSE`.

Tests load `scripts/sdlc.py` by path with `importlib`, since it is not an installed module.
