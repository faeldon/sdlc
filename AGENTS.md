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
host-specific comes from `.sdlc/config.toml`, read only by `sdlc.py config`, which
`load_config()` resolves once (every doc path included), so no reader has its own. Skills ask
`config` rather than guessing. `guide/` is read in place and never copied, `defaults/` is copied
into a host once and is the host's after, and `templates/` is the shape of each file the plugin
writes itself, overridable in `.sdlc/templates/`. A host's process and review docs are always its
answers to the guides, read block by block (`doc_units()`). REFERENCE.md, *The docs* and
*Templates*.

**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `updates.py`, `ci_reading.py`,
`upstream.py`, `metrics.py`, `indicators.py`, `run_records.py` and the trackers are loaded by
path, never imported: `uv run --script` and the tests put different directories on `sys.path`.
`retro.py`, `board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py` (the base
branch's CI) and `upstream.py` (a bug filed on the plugin's repo) are bound to a live view of
`sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's stand-in reaches them;
`board.py` loads only when `board` runs. The factory's `landing.py`, `train.py` and
`patch_round.py` are bound the same way to `factory.py`'s, as `factory.<name>`, and reach each
other through it (`factory.train.<name>`). `metrics.py`, `indicators.py` and `run_records.py`
are pure: no subprocess and no import of `sdlc.py`; the board, close and retro reach
`run_records.py` through their binding, as `sdlc.run_records`. `run_records.py` is the one reader
of a factory run's records (495), loaded by both scripts with nothing bound into it: by `sdlc.py`
from beside it, and by `factory.py` from beside the `sdlc.py` of its own version that
`sdlc_path()` names. A record is parsed there alone: no factory script defines a name it defines,
but the pairs `tests/test_modules.py` lists in `KEPT_APART`. `closing.py`, `landing.py` and
`train.py` are apart so `[review] sensitive` can name them: a function lives there when it is
close's, the push's, the lock's, the landing's or the train's, or only code there calls it
(`tests/test_modules.py`). Each module's docstring is its contract.

**The base branch: `git.base`.** `main` in this file means the base branch a host names in
`[git] base`, or that `_resolve_trunk()` detects (`main`, else `origin/HEAD`'s branch). The code
passes it as `trunk`, since `base` already means a boundary or a merge base there. Never write
`main` into a git call: `test_no_git_call_names_main_itself` fails on one, and a host on `master`
would get stuck at that step. A command that writes asks `trunk_refusal()` first.

**Tiers and stages.** Tier 0 gets no folder, Tier 1 an `intent.md`, Tier 2 `intent.md`, `spec.md`
and `plan.md`. `STAGES`, `TIER_ARTIFACTS`, `SPEC_REQUIRED_FROM` and `PLAN_REQUIRED_FROM` define
what `vet` requires. A file with two or more lines starting with `<` is an unfilled scaffold.
Frontmatter values (`id`, `depends_on:`, issue fields) are read as text (`frontmatter_list()`),
never through YAML, which reads `012` as octal 10 and `1.10` as 1.1.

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
included), and core never calls `gh`. `sync` mirrors an open change and never creates an issue. The
interface: CONTRIBUTING.md, *Writing a tracker*; what a host sees: REFERENCE.md, *Trackers* and *The
project doc*.

**Writes before a WAIT.** Eight, each a named exception to confirm-before-writing: ship's `base` and
`resolve`, which move only the change's own branch and print the undo; the factory's `fresh`, which
is those two, run through `sdlc.py` by its build and spec skills before the spec-writer drafts, and
leaves the worktree as it found it on a conflict; ship's `findings.md`, which decides nothing; the
factory's `cases` (and `cases --skip`), which writes the same `Skill evals:` line of it before
`land`'s WAIT, so the yes approves a failed case it has seen (`cmd_cases()`); and `/sdlc:bug`'s
input file for a bug in the plugin, `UPSTREAM_INPUT` in the git common dir, which `upstream
--render` turns into the exact body the WAIT shows, and which decides nothing and dirties no
checkout. Its record, `UPSTREAM_RECORD`, is written only after the yes, and an upstream number never
enters the host's issue records (`upstream_send()`). And the factory's seed path,
`/sdlc-factory:build <register id> …`, which drafts a seed group's intent, the supervisor's
design notes of the discussion it was designed in (`notes.md`, never committed: `open-seed` moves
them to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec (the
spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
command until `open-seed` runs after the yes, refusing a draft, the notes, group or setup command
that changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). And the factory's
`start --for build` on an approving hold that doesn't start for a reason other than still waiting
on its changes (`only_waiting()`), which adds `RELEASED:` to the change's `runs/held.md`,
vouched, before the build question: it only takes the earlier yes away, and never under autopilot
(`cmd_start()`, `spend_hold()`). Never a stash (the stack is shared
across worktrees), and never a merge of `main` into the branch, which close would put on `main`'s
first-parent line, where `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`.

**Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()` and `_push()`. Every
git step is one git refuses when something would be lost, and a rerun resumes where a failed
step stopped. A refused push is `push_failed` and a failed cleanup
`cleanup_failed`, never a failed close: the change has landed. The `Close` commit removes the folder
and, in the same commit, files and retires the change's register entries (`_close_commit()`,
`register_plan()`), so its first parent is still the change's commit. Close holds `_main_lock()`
from its merge to that commit (reentrant within a thread, `_lock_depth()`; a handoff inherits it
through `LOCK_HELD_ENV` until the child's `Close` commit, when the child, asked by
`LOCK_RELEASE_ENV`, says so and the parent lets go, `_hand_back()`), so no `File` commit comes
between the two, and refuses a branch carrying another change's commits (`_carries_others()`),
which a stopped train leaves. The host's
`close_cleanup` is read from the base branch's config as it was before the merge (`_config_at()`),
so a change can't turn on its own, and it is the one thing close deletes beyond the change's own
folder, worktree and branch, only behind the question's yes. The host's `land_deploy`, read the
same way, is the one host command close runs for a landed change (`_step_deploy()`), once, after
the push and before the cleanup, never retried, nothing read into what it prints: `stopped` is a
report key, never a failed close. Its record, `DEPLOY_RECORD` in the git common dir, holds it
`deploying` from the `Close` commit, under the same lock, and `stopped` once it ends any way but
exit 0, until it is done or the person's `deployed`; close holds `DEPLOY_LOCK` for the deploy's
life, which `status` and the board try read-only (`deploy_running()`), and a rerun runs it only
holding that lock with no `started` (`_step_deploy()`). Close refuses another change while the
record holds one (`_open_deploys()`). In this repo, close hands itself to
`main`'s script and then to the merged one (`_handoff()`), and the commands ship runs from a
change's worktree to the change's own script (`_own_script()`): CONTRIBUTING.md, *When a change
lands*.

**Dropping.** `/sdlc:drop` writes the reason; `sdlc.py drop` stamps `stage: dropped` and commits
the folder on its branch (`cmd_drop()`); close records it on `main` as a `Drop NNN-slug` merge
that keeps `main`'s tree (`_drop_record()`). `closed_changes()`, and so release, never sees a
dropped change; `dropped_changes()` gives them to `retro`.

**Releasing: `unreleased()`.** `closed_changes()` is the one walk over landed changes, each
`Close` commit on `main`'s first-parent line. `cmd_release` takes every tracked file it changed
into the release commit, which is safe only because `_release_refusals()` refuses a main checkout
with uncommitted tracked changes: loosen that and the release commit sweeps up unrelated work. A
shim in `sdlc.py`, a `RETIRED_KEYS` entry included, gets an entry in `.sdlc/deprecations.toml`; a
path kept for good (whatever reads what history holds) is not a shim. REFERENCE.md, *Releases*.

**Retrospectives: `retro()`.** Read-only but for its report, and bounded by the newest
`Retrospective YYYY-MM-DD` commit, which only `cmd_retro_commit` writes, holding the direction
doc, the register, the product doc and the report, nothing else. It reads the day's insights
draft, `.sdlc/retros/<date>.insights.md`, and its experience draft (`<date>.experience.md`, the
person's rating), which the skill writes after its yes, into the report's `## Insights` and
`## Experience`, and removes each once the commit is made, never committing it; the report is from
history but for those answers, each from an `sdlc:insight` agent the skill spawns on one pillar's
figures (`retro --insights`, which empties every host command list, so none runs). It runs the
host's `retro.evidence`, `retro.indicators` and `retro.test_times` (`_evidence()`, the only place
they run), and its report runs `retro.indicators` alone, read back by the next one, so `retro` is
not in `READ_ONLY`. Rework across changes is only what a change declares (`_rework()`); blame's
matches are questions, never counted. Its `surface` is built from the code (`COMMANDS`,
`CONFIG_KEYS`, the skill folders), never a list kept by hand, and an item no record could show is
`unmeasured`, never `unused`; `docs/FEATURES.md` and `docs/PROCESS.md` are the maps of it,
checked against the code by `tests/test_feature_map.py`. In the plugin's own repo alone, with a
gitignored `.sdlc/hosts.local`, it also reads the listed host repos' history, by git reads alone,
at the newer of each base branch and its remote-tracking ref (`read_host()`), into `hosts`
(`hosts_figures()`): counts and fixed words only, never a host's name or path, and never pooled
with this repo's figures; `sdlc.py hosts` alone prints paths, to the terminal, and is in neither
`READ_ONLY` nor `ALLOW_RULES`, and the person's `sdlc.py hosts --fetch` is the one write to a host,
its remote-tracking base alone (`fetch_host()`); nor is `sdlc.py harness` (`cmd_harness()`), run
by the person alone, which writes only its ignored snapshot of what this Claude Code install
offers under `.sdlc/reports/` and makes a paid call only with `--probe`, the snapshots `retro`'s
`harness` reads as files (`harness_figures()`). `scripts/retro.py`'s docstring; REFERENCE.md,
*Retrospectives* and *The product doc*.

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
`scripts/run_records.py`, as `status`, the hand gate, close and the factory itself do, and the
page builds every node with `textContent`, never
from a string of HTML. Its register is one `next_up()` call, as `status` makes it, reshaped and
never ranked again (`register()`), and a seed group the factory drafts before any change exists
is a card of its own from its folder under `.sdlc/reports/seeds/` (`seed_drafts()`), never a
change, so it enters neither `column()` nor `needs_of()`. Its `/state.json` names its repo by
`repo_id`, a hash of the main checkout's path, so a second `board` calls a port's board its own only
when the ids match (`cmd_board()`); a train card says it runs unattended only while another process
holds the train's run lock, which the board opens read-only, never creating it, and tries only while
a train is under way, and with it free the card is under Needs you, its loop not running, as
`status` reads it (`train_run_held()`, which both ask). Its docstring; REFERENCE.md,
*`.sdlc/work/` and worktrees* (The board).

**The register: `inbox_entries()`.** `.sdlc/work/inbox.md` is the one register of change requests.
Every entry is a seed, and its tag is its kind (`[idea]`, `[bug]` or `[nit]`), so say "seed" for any
entry and "idea" for the kind. Ids come from `next_entry_ids()`, a space of their own, never a
change number. A reference is an id, bare, or a title, quoted (`ref_matches()`, `same_ref()`);
titles are read for good, but never match an entry by title alone. `inbox-commit`
(`cmd_inbox_commit()`) is the only code that commits the register on its own, always on the base
branch in the main checkout, so an entry never rides on a change's branch, where a drop would lose
it and every landing would conflict on it. What ship and the factory's landing file or retire is
held in the change's `entries.md` (`held_entries()`, the factory's copies pinned), and close commits
it into the register only inside the `Close` commit, under the same `_main_lock()`; `ship` refuses
an uncommitted register edit, and `drop` a held entry. `sdlc.py` only reads nits, and the skills
write them. Release, publish and measuring never read the register
(`test_release_publish_and_measuring_never_read_the_register`). Entries, bugs, nits and their
ranking: REFERENCE.md, *`.sdlc/work/` and worktrees*.

**Intake: `recorded_issues()`.** Each issue the repo records has exactly one record (an entry's
`Issue:` line, a change's `closes:` line, or an `Sdlc-Triaged:` trailer), and `recorded_issues()`
is the one reader of all three and decides what each issue shows; the tracker only sets it. The
record is always committed before the issue is told, so a rerun finishes a run that stopped and
nothing is filed twice. REFERENCE.md, *`.sdlc/work/` and worktrees* (Issues people file).

**Metrics: `scripts/metrics.py`.** Close's `measure` step writes a change's numbers as `Sdlc-*`
trailers on its `Close` commit: numbers and names only. The event list and trailer format are a
contract (the module's docstring): extend them, never redefine. Measuring never refuses: a
failure is `Sdlc-Coverage: none: <reason>`. A change's own numbers are printed only with
`--metrics` (`_lean()`), and every summary is built from the full records first. REFERENCE.md,
*Metrics*.

**Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/setup.json` each time setup
writes, and `drift` compares three ways (the default now, the recorded hash, the host's text), so
a block the host changed is never proposed. `status`'s setup nudge (`setup_nudge()`) runs `drift`
only when the record is older than the plugin, and shows only while `drift_pending()`, the rule
`complete` shares, so a release that changed nothing leaves no nudge and no record to write.
`breaking` is only what the plugin would now misread: rename or drop a config key, or make the
script read a new template heading, and `RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the
same change. `git.attribution` has no default on purpose: unset is a question setup asks.
`readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false: a wrong
true skips a host's setup without a word. The `setup` case's fixture must stay complete
(`test_the_set_up_fixture_is_complete`). A nudge in `status` is never a problem: `vet --strict`
refuses. Setup's one yes also commits what it wrote, through `setup-commit`
(`cmd_setup_commit()`): one commit on the base branch in the main checkout, under `_main_lock()`,
of the named paths that changed and `.sdlc/setup.json` alone, staged by literal pathspec, never
the tree whole, and only paths `setup_writable()` allows, never one under `work_rel()` (the
register stays `inbox-commit`'s and close's). Its subject is `SETUP_SUBJECTS`' and its message
nothing else, no trailer; every refusal is found before anything is staged, and a commit git
refuses is unstaged again. It never pushes and is never in `READ_ONLY`; its `--check`, run before
setup's question, writes nothing, so it is no write before a WAIT. REFERENCE.md, *After an
update*; `cmd_record()`, `cmd_readiness()`.

**Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
(`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, which runs
`sdlc.py update --hook` at a session's `startup`. It only advises: one line or nothing, exit 0
always, never an update; the line is the release's, else setup's (`setup_nudge()`). The check
(`scripts/updates.py`) is one `git ls-remote` on the running manifest's `repository` and one
`claude plugin list --json`
(`plugin_installs()`, its one reader), at most once a day: the answer is cached in
`sdlc-update.json` in the git common dir (`UPDATE_CACHE`). That cache and the base branch's CI
reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write), and
ship's marker of the step a ship by hand is at, `sdlc-ship.<NNN-slug>.json` (`SHIP_MARKER`,
written by `base`, `resolve`, `preflight`, `accept` and `findings` only with `--shipping`, removed
by `ship`, read by `shipping_of()` for the board and `status`, and holding ship's review rounds,
which `findings --shipping` records and `preflight --fixes` and the question read,
`review_rounds_of()`), are the three writes made with no WAIT outside the eight above, since each is
state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes.
`status` reads only the update cache (`update_nudge()`),
and reaches the tracker for CI at most once in `CI_EVERY` per tip; a copy read in place
(`in_place()`, its root has `.git`) is never checked or told. `update` writes and reaches the
network, so it is not in `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script
lists behind its WAIT, and setup stops on `update --installed`'s `restart_first`.
REFERENCE.md, *After an update*.

**Output checks: `artifact_gaps()`.** A plain request is the person's consent to the step it
names, so no hook stands between a model and a skill's step; the script checks what a step
publishes or commits instead, wherever it was written. `sync`, `ship` and `close` (before its
merge, never on a dropped change or a rerun past it) refuse a change whose intent lacks what its
skill writes (`origin:`, `serves:` with a product doc, a filled Problem, Outcome and a Tier 1's
Approach, no template prompt line) or whose Tier 2 spec or plan is unwritten, and `inbox-commit`
and close refuse a filed or changed register entry that lacks its kind's lines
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
(`preflight`, `land-check`) runs, each with no prompt (`_base_tree()`, 325; REFERENCE.md,
*Your own skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.
`tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that
breaks one fails the gate, not a paid run.
CONTRIBUTING.md, *The skills' cases*.

**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
and `factory.py`'s docstring describe it. `sdlc`'s cached copy carries the folder but never loads it
(`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
`yes, for the factory` and the hand gate. `factory.py` never imports `sdlc.py`, and `sdlc` only
reads the files a run leaves in a change's folder, the base branch's `[machine] slots` (never
`gate_jobs`, which is no longer read: `[machine] slots` replaces it) and the machine slots' lock
files, for the hand gate (`_machine_at()`, `_hand_slot()`), the base branch's `factory.toml` for
setup's drift of the keys the factory is dropping or has dropped (`FACTORY_KEYS`,
`_factory_drift()`, pinned to its `REMOVED_KEYS`, and its copy of `key_line()`, pinned), and
appends the hand gate's line to the factory's records ledger in the git common dir (`_vouch()`,
its line `run_records.ledger_line()`, the factory's own), writes the hand gate's ticket in the
gate queue there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold
there while it holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
writes for the factory to read, their names and readers `run_records.py`'s, and reads the
queue's tickets and the person's urgent marks, for the hand gate, `status` and the board
(`gate_queue()`), and the holds of the steps holding slots and the last memory reading
(`HOLD_NAME`, `MACHINE_READING`), for the board's strip and `status`'s `Machine` line
(`machine_use()`, 359, 366), and the `claude` version the newest per-command session ran under
(`CLAUDE_SEEN`), for `status`'s newer-`claude` note (425), and the owed record each factory command
leaves as it ends (`runs/owed.md`) and the busy locks each `agent`, `gate`, `check` and `precheck`
holds there for its life (`BUSY_GLOB`, tried read-only), for `status`'s and the board's Stalled
(`stalled_of()`, `busy_held()`, 435), never removing one but the hand
gate's own, and, at ship's yes alone, ticks a run's open
defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and reads
the train's run lock, for the board and `status` (`train_run_held()`), the train state
(`TRAIN_STATE`), for a landed change's deploy's way on, whether its `order` names the change
(`deploys_of()`, 463), the train log in the git common dir (`TRAIN_LOG`), for
close's split of `ready_wait` by cause (`_ready_split()`, 308), the supervisor ledger in the git
common dir (`SUPERVISOR_LEDGER`), for `status`'s and the board's *Your instructions*
(`instructions()`, 434), autopilot's state and run lock in
the git common dir (`AUTOPILOT_STATE`, `AUTOPILOT_RUN_LOCK`) and its run's report folder,
`.sdlc/reports/autopilot/<id>/` (its costs,
`escalations.md` and `summary.md`), for the board's band (`autopilot_band()`), a seed group's
private folder, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards (`seed_drafts()`), and
the base branch's `[ui]` and the screenshot sets under
`.sdlc/reports/shots/<change>/`, for ship's UI review (`_ui_at()`, `_current_shots()`), and its
skill folders' names and `factory.py`'s `@command` names, as text, for the retrospective's `surface`
(`COMMAND_RE`), never running `factory.py`: each reads the other's files with copies of its parsing
(`risk_paths()` and the regexes included), pinned by tests, but for a run's records: those are
read in `scripts/run_records.py` alone, which both scripts load, the factory through
`sdlc_path()`, so every factory command, not only `fresh`, `upgrade` and the landing, needs the
`sdlc` of its own version beside it and runs no command without it; and no other core file names a
record (`tests/test_modules.py`). Agents that judge have no Write; only the builder and the resolver
edit (the builder's sub-agents only `Agent(Explore, Plan)`; the resolver, a train conflict's own
agent, only the files the conflict names, which `resolve --continue` checks), and no agent commits.
`factory.py agent` is the one place the factory runs `claude`, and `factory.py gate` and `check`,
through one function (`_run_check()`), the only places it runs a host's command, the base branch's
`[commands] check` (or its `round_check` for a build round's gate, told `SDLC_CHANGED` and
`SDLC_FORK`, which `child_env()` strips from every other child), and `[commands] build` for
`gate --land --build`, once at a train's tip when a change calls for it (`build_due()`); but for
`open-seed`, which runs the base branch's `[commands] worktree_setup` once, after build's yes
alone, the question naming it, and never under autopilot (`_run_setup()`), and `shots`, which
starts the base branch's `[ui] serve` and runs its `[ui] shoot` for a UI reviewer's screenshots
(`shots()`), and `land-check`, which runs the base branch's `[land] probe` for each change from
a fresh base tree, read-only and with no prompt, reading its `SDLC-PROBE:` last line into a
`probe` signal, never an exclusion (`run_probe()`, 365). Landing, in `scripts/landing.py`, is the
one place it commits,
through `sdlc`'s own `ship` and `close` of its own version (`sdlc_path()`), so `land --close` runs
the host's deploy through `sdlc`'s close, never a deploy of its own, and the loop stops after a
close whose deploy stopped (`_deploy_stop()`): a batch lands as a train, whose code, `resolve`
included, lives in `plugins/factory/scripts/train.py`, its docstring its rules, loaded and bound
as `landing.py` is, committing nothing itself (500)
(`cmd_train()`, its state `TRAIN_STATE` in the git common dir, never in a tree), each change
committed by `land` (which no longer runs `base`), stacked on the one before it by the factory's own
rebase (`resolve --onto`), the gate run once at the tip, but reused for a change alone on the base
whose round gate passed on the tree that lands, or run as `[commands] land_rest`, what its round
check left out (`reusable_gate()`, the one rule, 484; `gate=` on its `Sdlc-Landed:`), and a red
tip bisected by prefix, the change
at fault ejected back to its pre-train commit (`--eject`, `reset --keep`), and each closed in order
by `land --close`, which rebases it onto the base past the `Close` commits before it and past a
move of the register alone, never gated again (`register_only()`); after the yes, `train --run`
takes those steps itself (`_run_loop()`, each a subprocess of the script, `RUN_STEPS`
and no other command), ejecting only a gate's fault and stopping at every other ejection, a red
build, `accept` only for checks not cleared (`checks.md` changed since the yes and not cleared by
the approver and the read-only list together, `checks_clearance()`) and a refused push, under a run
lock (`TRAIN_RUN_LOCK` in the git common dir, passed to its children by `TRAIN_RUN_ENV`) that a
second `--run`, `--begin`, `--eject` and `--stop` refuse while held, and `--cancel` stops it between
steps; `fresh` moves a change's branch onto the base before a build or a spec, through `sdlc`'s own
`base` and `resolve`; `upgrade` makes a Tier 1 change Tier 2 mid-run, only on the person's blocking
answer starting `upgrade to Tier 2`, through `sdlc`'s own `upgrade`, once, its round counted as a
restart's (`read_upgrade()`); `move` moves a Tier 2 requirement to the spec's Verification by one
fixed edit of `spec.md`, only on the person's blocking answer starting `move R<n> to Verification`,
the spec itself its record (`move_spec()`), and `amend`, the second fixed edit, adds one numbered
requirement, only on the person's blocking answer starting `add a requirement:`, marked `(added by
D<n>)` (`amend_spec()`), so no agent edits an approved spec; `tell` is the person's write of
`decisions.md` mid-run (a direction, or a finding's answer), which records a person's-write row in
the records ledger first, so `session_edits()` reads a change chaining through those rows as the
person's, never the agent's, and refuses inside an agent's session (`AGENT_SESSION_ENV`);
`instruct` is the person's write about the queue, their words from a file as a line of the
supervisor ledger in the git common dir, with an optional rank and how-to-check words, which
`--set` changes by a row of its own (`SUPERVISOR_LEDGER`, `cmd_instruct()`, 434, 485), refused
there too, a record that never acts and decides nothing, so no write before a WAIT; the one hook
in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs
`instruct --hook`, which points a session back to the supervisor's `prompts/orienting.md`
(`SESSION_PROMPTS`, never sent to an agent) and the open lines after a context summary, writes
nothing and prints nothing in an agent's session; every heavy step (a gate, `check`, `precheck`,
`accept`, or an agent's each Bash call, per command by default, through the
`CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and `command-run`, a call's own
timeout raised by its wait by a `PreToolUse` hook, `command-timeout`, the session whole wherever
that can't be relied on, `command_slots()`, 363, 374) holds
its measured fit weight, capped by its plugin-defined weight and falling back to that weight with
no history or CPU reading (`sdlc-factory-machine-history.jsonl`, `measured_cores()`, 366), of the
base branch's `[machine] slots` (`step_weight()`, `machine_slots()`), locks in the git common dir,
never `sdlc.lock`, given in the gate queue's order (`queue_order()`: landings, then urgent, then
dependents and the longest wait; `take_plan()`), and is told its share in `SDLC_CPUS`; a gate,
build or accept
record is read as a verdict only while the records ledger in the git common dir vouches for it
(`vouched()`, `RECORDS_LEDGER`), which its writer
appends to before it writes, so a record written in a worktree is never one; its WAIT approves
itself only when no change carries a risk signal, recorded as `Sdlc-Landed: by=auto` (never a
bare word, which `parse_trailers` drops), never as the person's. Autopilot
(`/sdlc-factory:autopilot`, `scripts/autopilot.py`, loaded and bound as `landing.py` is) is the
one mode whose single WAIT approves a bounded run in which intents are opened and specs copied and
built on unseen: its state `AUTOPILOT_STATE` is in the git common dir, its loop runs under
`AUTOPILOT_RUN_LOCK`, each step a subprocess told by `AUTOPILOT_RUN_ENV` (which `factory.py`
takes out of its own env as it starts, `take_markers()`, as it does `TRAIN_RUN_ENV`, so no host
command, `sdlc.py`, git hook or agent it starts sees either; only `loop_env()` gives them back,
to a loop's own children), and `--by autopilot`
(`land`, `train --begin`, `answer`, `write-spec`) is refused to every process but those children
(`autopilot_running()`), so no skill but its own names it
(`test_only_autopilot_names_by_autopilot`): a guard against inheriting the marker by accident, not
a boundary against a same-user process that sets it on purpose, which no check in the run can
tell from its child.
Its calls are always its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and
`person` that no reader folds into either, `→ decided by autopilot:` on the ledger
(`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a
change, moves a requirement, runs cases, reasks an agent, starts a session on Fable, opens or
steps a patch round (`NO_PATCH_AUTOPILOT`), marks a change urgent in the gate queue
(`cmd_urgent()`), or runs a check the read-only list refuses, and
it holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
irreversible` and `sensitive`), the running plugin's own code whatever `guards` says
(`own_paths()`), or a reply's `- CONTRACT:`/`- RELAX:` line, ends a run whose own code changes
under it (`code_changed()`, against digests `--begin` keeps in its state), and takes a seed with an
`Issue:`
line only when `--seeds` names it, opened with its `closes:`. Its budgets, its limits
and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`; it runs `sdlc.py`'s own
`new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
`verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
`runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
session changed `decisions.md`, `spec.md`, `runs/unrecorded` or `runs/unrun`, a stop
(`session_edits()`), the
vouched `runs/unrecorded`, a reply whose evidence record couldn't be written
(`evidence_problems()`), the vouched `runs/unrun`, a reviewer reply whose session's commands were
refused for the machine's room, never counted and mended under a whole-session hold
(`unrun_reply()`, 419), the vouched `build/land-accept.md` and whether `checks.md` exists
(`prechecked()`, so it names `precheck` before `handback`), and the vouched answered and directed
round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the clock only
for a park (`now`, which its caller may give): a host's check exiting the base branch's
`[park] exit` parks the change on the resource it names until a retry,
with a deadline from the base branch alone, past which it stops, and an agent step parks it the
same way (`PARKED: agent`, 468) rather than start a session into memory pressure from outside
the factory (`outside_pressure()`, the reading's one rule), by the rules
`plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
`ready`'s list; what a build waits on and the hold (`runs/held.md`, `hold`) live in
`plugins/factory/scripts/holding.py`, its docstring their rules, loaded and bound the same way;
the machine's pool (its slots, weights, queue, holds, readings and pressure) lives in
`plugins/factory/scripts/machine_pool.py`, its docstring their rules, loaded and bound the same
way, the names of its records read in `run_records.py` (491); the patch round's commands and
their own readers live in `plugins/factory/scripts/patch_round.py`, its docstring their rules,
loaded and bound the same way, its constants and record readers left in `factory.py` for core's
pins (500);
every host command and agent session the factory starts gets its environment
from `child_env()`, which leaves out the loops' markers and starts from `host_env()`, the
environment without the plugin's own virtual environment that core's host commands get too (332),
and every git call either script makes gets `git_env()`, `host_env()` with the call's own values
over it, so a hook git fires finds the person's `python` (333);
`STEPS` and the factory README's
table bound every step. A builder report and a behaviour check end with `## Evidence`, citing
the commands their claims rest on, which `evidence_problems()` alone judges against the record
`agent` writes from the session's own stream (`build/*.evidence.md`, vouched), never the reply's
own `exit:` lines, by the rules `plugins/factory/scripts/evidence.py`'s docstring states, loaded
and bound as `landing.py` is; a reply whose evidence fails,
holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
`decision_preamble()`), or none at all (`unanswered()`), a READY decision
that leaves an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no
reason the script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of
backticks is read unwrapped, `unwrapped()`, in `run_records.py`), or a
`verified.md` the script can't read, is the one stop a run mends, once a round for each role, a
landing round counting as its own (`agent --task mend` or
`--task land-mend`, recorded in `runs/mended`); a reply still unread after its mend is a `reask`
stop, one fresh session of that role a round, the landing's counted apart, run only behind the
person's yes (`--task reask` or `--task land-reask`, recorded there too, `reasked()`), and after it
`hand`, shipped by hand. No agent but the builder runs `checks.md`
(`test_no_agent_but_the_builder_runs_checks`); the build's own `precheck` step runs them under the
build's yes, before `stage: test`, only when every command passes the read-only list (autopilot's
bar), else records a held attempt, and never a landing step (`cmd_precheck()`, in `landing.py`), so
the landing's question shows them passed and `land-check` gives no risk signal for them (D3);
`accept` stays never pre-approved. Only the current
`decision.md` is ever a run's decision: an ESCALATE sent back for another build (`restart_state()`,
`cmd_restart()`) is kept as
`decision-<n>.md`, never written over, and its new run counts its rounds from the round its
`build/round-<R>.restart.md` names. The eval and the review write only under `.sdlc/reports/`, and
never the register.

## Invariants the tests enforce

Changing a skill or the script usually means satisfying these, so know them before editing:

- **Skills** (`tests/test_skills.py`): `name` in frontmatter equals the directory name; the
  description is >80 chars and says when *not* to use it; `disable-model-invocation: true` and
  `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
  `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, and the factory's
  `spec`, `build`, `eval`, `review`, `land` and `decide`) have exactly one heading containing
  `WAIT`, in `SKILL.md`, which asks its literal question in an `AskUserQuestion` dialog (2–4
  answers, publish's `no` first, only a chosen yes approves), its yes options carrying what the yes
  writes as their `preview` (cut past 40 lines to its approving part, naming where the rest is;
  the script's own text where a script renders it, as `preflight --preview`, `start`'s and
  `agent`'s `preview` and `land-check`'s `shown`), and as text, right after the preview's text,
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
  skill has a `push` rule or runs `git push`; the core's one git push is in `closing.py`'s
  `_push()`, never forced, called only by `cmd_publish`, and by `cmd_close` and `cmd_release`
  through `_push_plan()`, so each pushes only when `git.push` names it, behind the question it
  already asks. Ship never pushes.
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
