# sdlc reference

What a repo using the plugin can set, and how the plugin behaves in it. The
[README](../README.md) is the place to start; this is the place to look things up.
`sdlc.py config` shows every setting as your repo resolves it, and `sdlc.py readiness` whether
the repo is set up: `complete` when `/sdlc:setup` has nothing to draft, with the commands left
unset by choice in `unset`.

- [Configuration: `.sdlc/config.toml`](#configuration-sdlcconfigtoml)
- [The docs](#the-docs)
- [Templates: `.sdlc/templates/`](#templates-sdlctemplates)
- [After an update: refresh, reset, uninstall](#after-an-update-refresh-reset-uninstall)
- [`.sdlc/work/` and worktrees](#sdlcwork-and-worktrees)
- [Numbering](#numbering)
- [Trackers](#trackers)
- [The project doc](#the-project-doc)
- [The product doc](#the-product-doc)
- [Releases](#releases)
- [Retrospectives](#retrospectives)
- [Metrics](#metrics)

## Configuration: `.sdlc/config.toml`

Every key is optional, and `/sdlc:setup` writes only the ones that differ from their defaults. A
command left out is null, and the skill that would run it says there is nothing configured rather
than guessing. An unknown key is a warning, so a typo never passes for a setting.

```toml
[commands]
check = "make check"                        # the gate /sdlc:ship runs on this diff; pass or fail
round_check = "make quick"                  # the factory's build-round gate, in check's place
round_remote = "make quick-remote"          # round_check run elsewhere, first when it pays; exit 75 runs round_check here
land_remote = "make check-remote"           # a landing's check run elsewhere, first when it pays; exit 75 runs check here
land_rest = "make rest"                     # what round_check leaves out, for a reused landing gate
bisect_check = "make failed"                # a red landing train's bisected prefixes, told the red
bisect_remote = "make failed-remote"        # bisect_check run elsewhere, first when it pays; exit 75 runs bisect_check here
pr_rest = "make rest-pr"                    # with git.pr_checks: what your CI leaves out, run once at a factory landing's tip
build = "make integration"                  # the slow gate, run when a changed path matches:
build_when = "^src/"                        #   a regex over `git diff --name-only`
scan = "make scan"                          # drift across the whole repo; /sdlc:health runs it
worktree_setup = "make setup {worktree}"    # after /sdlc:intent, /sdlc-factory:build or sdlc.py checkout makes a worktree, from the main checkout
close_list = "ls /tmp/cache-{suffix}"       # read-only: what a closed change left outside git
close_cleanup = "! make drop {id}"          # handed to the human by /sdlc:close; never run by a skill
close_cleanup_runs = false                  # true: close runs close_cleanup itself, last, behind its question
land_deploy = "make deploy {id}"            # unset by default: close runs it from the main checkout after a change lands
land_deploy_handover = [77]                 # [] by default: exits of land_deploy that hand the rest to you, recorded waiting

[docs]
process = ".sdlc/SDLC.md"                   # the default: your answers to the plugin's process guide
review = ".sdlc/REVIEW.md"                  # the default: what you add to its review guide; without one, the guide alone
policy = "CLAUDE.md"                        # the default (AGENTS.md when that's the only one): the invariants /sdlc:spec designs inside
read_before_design = ["docs/conventions.md"]
explore = "/db:explore"                     # a skill or command for looking at the system itself
health = ".sdlc/HEALTH.md"                  # the default: each scan finding's meaning and response tier; off while absent
context = ["CLAUDE.md", ".claude/CLAUDE.md", "AGENTS.md"]  # the default: what gives a session its context
reviewed = ["site/"]                        # unset by default: further docs the docs review reads
direction = ".sdlc/DIRECTION.md"            # the default: goals and milestones, rewritten by /sdlc:retro
project = ".sdlc/PROJECT.md"                # the default: which issue fields to fill; off while absent
product = ".sdlc/PRODUCT.md"                # the default: users and outcomes every intent serves; off while absent
insights = ".sdlc/INSIGHTS.md"              # the default: your own synthesis questions for /sdlc:retro; off while absent
guide_passage = true                        # the default: setup offers the guide passage; false = you said no, never offered again

[archive]
target = "github"                           # a module in scripts/trackers/; "none", the default, numbers locally
command = "my-tracker save {dir} {id}"      # target = "command": archive {dir}, print where it went

[register]
backend = "file"                            # the default: .sdlc/work/inbox.md; "issues" = GitHub issues, with target = "github"
groom_after_changes = 10                    # the default: changes closed since the last groom before status says Groom due; 0 = off

[release]
version_files = ["package.json"]            # each with one `version` line, edited in place; unset = no releases
tag = "v{version}"                          # the default: the release tag, and the next release's boundary
changelog = "CHANGELOG.md"                  # optional: the notes are added after its <!-- sdlc:releases --> line, else to the top
after_bump = "uv lock"                      # optional: run by /sdlc:release after the bump; the tracked files it changes are committed too; {version}, {tag}
prepare = "npm pack"                        # optional: run by /sdlc:release after after_bump; builds into untracked or ignored paths only; what it prints is shown at /sdlc:publish; {version}, {tag}
remote = "origin"                           # the default: where publish, and close and release by `[git] push`, push main and the tag
publish = "npm publish"                     # optional: run by /sdlc:publish after the push, with no terminal and stdin closed; {version}, {tag}
deprecations = ".sdlc/deprecations.toml"    # the default: each shim and the version that removes it; off while absent
due_after_changes = 5                       # the default: minor-or-higher changes before status says Release due; 0 = off
due_after_days = 14                         # the default: days since the oldest unreleased close before it's due; 0 = off

[[release.unit]]                            # optional, in place of version_files: a part of the repo released on its own version
name = "reader"                             # [A-Za-z0-9._-]+, unique
paths = ["reader/"]                         # a change belongs to the unit when its landed diff touches these: `dir/` prefixes or globs
version_files = ["reader/package.json"]     # its own, shared with no other unit
tag = "{name}/v{version}"                   # optional: else [release]'s; changelog, after_bump, prepare and publish too, each with {name}

[retro]
after_releases = 2                          # the default: releases before status says Retro due; 0 = only a major one
evidence = ["./scripts/usage-summary.sh"]   # optional: what users did, printed for the product pass; only with a product doc
indicators = ["./scripts/complexity.sh"]    # optional: measures only a language can tell, as JSON rows; a table in the report
test_times = ["cat build/junit.xml"]        # optional: each prints a JUnit XML report on stdout, for the report's Tests table
guards = ["tests.test_drafts::test_keeps_one"]  # optional: guard tests, by case id or its start; when each last failed in a gate
test_paths = ["checks/"]                    # optional: the paths that are tests, replacing the conventions; `dir/` prefixes or globs
doc_paths = ["handbook/"]                   # optional: the paths that are docs, replacing the conventions

[metrics]
transcripts = true                          # the default: close reads this repo's transcripts, numbers only
idle_minutes = 30                           # the default: a longer wait is the person away, not answering
stop_allowance = 1                          # the default: stops beyond a change's approvals its person should expect

[review]
sensitive = [".github/workflows/", "scripts/release*"]  # optional: paths whose changes get ship's deep review
irreversible = ["migrations/"]              # optional: paths a revert doesn't undo; ship's commit says how to recover

[git]
base = "master"                             # optional: the branch changes start from and land on; unset = detected
attribution = false                         # unset until setup asks: false hides the agent's lines, true keeps them
land = "local"                              # the default: close and release land on the local base branch; "pr" = through a pull request; setup asks on GitHub
direct = "admin"                            # optional, with land = "pr": the lowest GitHub role close also offers "yes, land it directly"; "none" or unset = nobody
pr_checks = ["check"]                       # optional, with land = "pr": the CI checks that gate a factory landing's pull requests in place of a local check
push = ["close", "release"]                 # optional: the steps that push main, inside their own approval; unset = both with archive.target github, else []
nudge_after_changes = 1                     # the default: status says Unpushed once this many closed changes aren't on the remote; 0 = off

[checks]
timeout = 300                               # the default: seconds one acceptance check may run, 1 to 1800; read from the base branch

[cases]
scope = "./cases scope {base} {checkout}"   # optional, with run: offline and free, the cases a change's diff calls for, as JSON
run = "./cases run {base} {checkout} {out}" # optional, with scope: paid, behind run-cases' prompt; ends with its Skill evals note
```

The placeholders:

- `archive.command`: `{dir}` is the shipped folder's path, `{id}` and `{slug}` the change's, and
  `{sha}` the commit it landed as. It must exit 0 and print where the change went, or close stops
  before removing the folder.
- `commands.worktree_setup`: `{worktree}` is the new worktree's path, and `{main}` the main
  checkout's, where it runs: a setup that links untracked data into the worktree names both.
- `commands.close_list`: `{suffix}` is the change's branch name with `-` as `_`.
- `commands.close_cleanup`: `{id}` is the change's number. A leading `!`, the prompt's prefix for
  a command the human types, is dropped when close runs it, since `sh` would read it as "not".
- `cases.scope` and `cases.run`: `{base}` is the merge base of the change's branch with the base
  branch, the commit its diff is taken from, `{checkout}` the absolute path of the change's
  checkout, and `{out}` the absolute path of a fresh folder under `.sdlc/reports/` that `run`
  writes into. It already holds `run-cases`' own `scope.json` and nothing else, which `run`
  leaves in place and never counts as an earlier run. All are filled in quoted for `sh`. Both
  commands run from a fresh checkout of the base branch's tracked files at its tip, made in the
  system's temp folder for that one run and removed after it, with nothing installed in it: a
  runner uses only what is on `PATH`, and reaches the change through `{checkout}`: its diff is
  `git -C {checkout} diff --name-only {base}` together with the untracked files,
  `git -C {checkout} ls-files --others --exclude-standard`, since `scope` runs before the change
  is committed.

The commands `sdlc.py` runs itself (`release.after_bump`, `release.prepare`, `release.publish`,
`retro.evidence`, `retro.indicators`, `retro.test_times`, a project field's `command` lookup,
`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, `commands.land_deploy`,
`commands.worktree_setup` under `sdlc.py checkout`, each acceptance check, and
`cases.scope` and `cases.run`, from a checkout of the base branch) run as `sh -c "<command>"` from
the repo root on every platform: `/bin/sh` on macOS and Linux, and on Windows the `sh` on `PATH`,
Git for Windows', never `cmd.exe`. So one config means the same thing in every session, whichever
shell Claude Code runs its own commands in there, PowerShell or Git Bash: the commands a host
configures still run through Git for Windows' `sh`. With no `sh` on Windows the command is
refused, saying so. Their output is read
as UTF-8, with any byte that isn't UTF-8 replaced.

With `commands.close_cleanup_runs = true`, `/sdlc:close` names the cleanup in its question, and a
yes has `sdlc.py close` run it as its last step: after the merge, the `Close` (or `Drop`) commit,
the worktree's and branch's removal and the push, for a shipped or a dropped change alike, whatever
`close_list` found, with ten minutes to finish. Both keys are read from the base branch's config as
it was before the merge, so a change that turns the switch on, or edits the command, takes effect
from the next close. A cleanup that fails or times out is reported as `cleanup_failed` and handed to
the human; the close has landed all the same, and won't run it again. The factory's landing
question names the cleanup too, beside the deploy, for each change it closes, as autopilot's
question does for each change it lands; it is never a signal. A change whose own config sets,
changes or removes a key a close reads for what it runs (these two, `land_deploy`,
`land_deploy_handover`, which decides how the deploy's exit is read, `archive.target`,
`archive.command`, `git.push` and `release.remote`, where it pushes, `git.land`, whether it
lands here at all, and `git.direct`, who may land one directly) carries a `commands` signal at the factory's landing instead, naming each key with its value on the base and once it lands,
since a later close reads it.

`commands.land_deploy` names a landed change's deploy, `{id}` its number. Unset by default, and
then close does nothing new. When the base branch's config from before the merge names it (so a
change that adds or edits it takes effect from the next close, as the cleanup's keys do), `sdlc.py
close` runs it once for a shipped change, from the main checkout, after the push (or the nudge)
and before the cleanup, with thirty minutes to finish, and `/sdlc:close`'s question names it.
Through a pull request (`[git] land = "pr"`), that is after GitHub's merge, in the close that finds
it merged, which pushes nothing. A
dropped change lands nothing, so it deploys nothing. Close reads nothing into what the deploy
prints: the deploy's own output says what it means, to the person reading it. The one exception
is a handover. `commands.land_deploy_handover`, `[]` by default, lists the exits (whole numbers
from 2 to 125; anything else is a `config` warning, read as `[]`) with which your deploy says it
ran its own steps and hands the rest to you. It is read from the same base config as
`land_deploy`, so a change that sets it takes effect from the next close. Its record, in
`sdlc-deploy.json` in the git common dir (state like the caches, in no checkout), holds facts in
three states:

- `deploying`, from the `Close` commit, written under the main lock close holds for that commit,
  until the command returns, with its `command` and when (`at`). Through a pull request the `Close`
  commit is made when the change is proposed, and the record only once it has merged, by the close
  that finishes it (`record landing`). Close holds a lock of its own for the deploy's whole life,
  `sdlc-deploy.<NNN-slug>.lock` in the git common dir. `status` and the board try it read-only,
  never creating it: held is a deploy still running; free, with no outcome written, is a close that
  stopped before its deploy finished, and the way on is to rerun `/sdlc:close <NNN>`. No clock
  decides which.
- `stopped`: it ended any way but exit 0, or never ran. It keeps its `command`, its `exit` (null
  when there is none: a timeout, or a deploy that never ran), its last line (`line`: the last
  non-empty line of stderr, else of stdout) and the tail of what it printed: the last 20
  non-empty lines of stdout and of stderr, kept apart, each cut to 300 characters, exactly as
  printed. One that never ran says `why` instead: a refused push, a base config from before the
  merge that can't be read, a command that can't start.
- `waiting`: it exited with a code `land_deploy_handover` lists. It keeps what a stopped deploy
  keeps, and, when its kept output holds one, `person_command`: the newest line of stdout's kept
  tail, then of stderr's, that parses as a JSON object whose `command` is a non-empty string
  (`{"command": "! make deploy -- 7"}`), stripped. No other key, and no line outside the kept
  tails, is read, and only a `waiting` deploy reads anything. The command is shown, never run.
  A timeout, or a deploy that never ran, is `stopped` whatever the list holds.

Exit 0 removes the entry, and close reports `deploy: {state: done}`. Either way the change has
landed and close exits 0. A deploy past thirty minutes is killed with its whole process group,
never its shell alone, and is stopped. A host's `SDLC-OWED:` lines are no longer read; they show as printed, like any other line.

Close never retries a deploy, a rerun of close included: a deploy has effects outside the repo.
Close writes `started` just before it starts the command, and a rerun runs the deploy only when
it takes the lock itself and finds the entry `deploying` with no `started`. An entry with
`started` and its lock free is a close that ended mid-deploy: the rerun records it as stopped,
with why, and runs nothing, since it may have run. A rerun beside a close still running it runs
nothing and writes nothing. An entry in any other state, which only an earlier plugin wrote, is
read as it was written: close never runs it, it refuses every other close as any state does,
`status` and the board show it among what needs you, and `sdlc.py deployed <NNN>` removes it.

While any entry is there for another change, in any state, a running one included, close
refuses the next change (and `--check` says so), with the entry's line, which says only what
happened. `status` shows a running deploy under Landing, with its command and since when, and
every other entry under Needs you, a stopped or waiting one followed by its kept lines, stdout's
then stderr's. A waiting one's line says `<change>'s deploy is waiting on you (exit <n>):`, then
the person's command, else its last line. Once the person has done what a stopped deploy's output
says, or the step a waiting one handed them, `sdlc.py deployed <NNN>`, their word that it is
done, removes the entry and runs nothing; it refuses while the deploy runs. `/sdlc-factory:land`
follows it in the line while a landing train holds the change. On the board a running deploy is a
card in Landing (`deploy · deploying`), and every other is a card in the attention band (`deploy ·
stopped`, or `deploy · waiting on you`), whose drawer shows the command, how it ended (`exited
<n>`, `never ran: <why>`, `timed out`, or `handed to you (exited <n>)`), each stream's last lines,
and the way on to copy: a waiting one's person's command first, when it printed one. The
factory's landing train stops after a close whose deploy stopped or is waiting, with that change
landed (*The factory*, `plugins/factory/README.md`).

A version line is `"version": "1.2.0"` (JSON) or `version = "1.2.0"` (TOML). A file with none,
or more than one, is refused rather than guessed at.

A `[docs]` path under `.sdlc/work/` is read like any other, from the checkout `config` runs in.

### Your own skills' cases: `[cases]`

A host whose own skills have an eval suite sets `[cases]`, both keys or neither (one alone warns
and neither is read). Both are read from the base branch's config, never the change's, so a change
can't add, drop or reword its own. With no `[cases]`, nothing below runs. In this plugin's own
repo, its `evals/` suite runs as it always has, and `[cases]` is not read.

- `scope` runs for a change, from the base branch's tree, inside `sdlc.py preflight` (which setup
  allows without a prompt) and the factory's `land-check`, and again in `ship`, `cases <NNN>` and
  `run-cases`, so it must be offline and free: it costs nothing and reaches no model. It has 60
  seconds, and a timeout ends it with everything it started. It prints one JSON object,
  `{"skills": [...], "cases": [{"name": ..., "suite": ..., "allowance": ...}], "cap_usd": N}`:
  the skills the diff touches, the cases they call for, in order, and the ceiling in dollars,
  which ship and the landing show before the run and never enforce. A `scope` that exits non-zero,
  times out or prints anything else is shown as unread, with why, and ship still asks for the note.
  The code it runs, and everything that code imports or reads from the repo, is the base
  branch's, so a change that edits the runner, a module it imports or a map it reads can't decide
  its own scope or cap: those edits take effect from the next change. A `scope` that names no
  `{checkout}` can't see the change, so it is unread, saying so, and runs nothing. Only a path the
  host builds on `{checkout}` (`{checkout}/tools/cases`) runs the change's own code, by the host's
  choice.
- `run` runs only inside `sdlc.py run-cases <NNN>`, never pre-approved: each run is paid, and the
  harness asks first. Its last non-empty line on stdout must be the note ship writes,
  `Skill evals: ran, <passed> of <cases>`, then each of `failed: a, b`, `environment: c` and
  `passed on rerun: d` that has a case (an empty list is left out, never `none`), joined by `; `.
  `run-cases` adds `; run: <its folder>` unless the note has a `run:` of its own, and always
  after an inconclusive run, whose verdict only its folder records (the last `run:` is the one
  read). A `Skill evals: skipped, <why>` line is a skip with that why. It exits 0 when every case
  passed, 1 on a failed case (or, with none failed, an inconclusive run, which ship and the landing show as
  its own finding and signal), and 2 when `{out}` already held an earlier run; any other exit,
  or a last line that isn't the note, is a skip, never a pass, its last line quoted in the why.
  It runs from the base branch's tree too, so the runner and all it imports decide the verdict as
  the base branch has them, never as the change edits them; it reaches the change's skills
  through `{checkout}`. A `run` that names no `{checkout}` is a skip, saying so, and runs nothing.

### Risky paths: `[review]`

`sensitive` and `irreversible` each list repo-relative paths: an entry ending in `/` names every
path under it, any other is an fnmatch glob (`*` crosses `/`), and a renamed file counts by both its
names. `sdlc.py preflight NNN` reports what the change's diff touches of each as its `risk` part,
read from the base branch's checkout, so a change can't lighten its own review by editing them. A
diff touching a `sensitive` path is `deep`: `/sdlc:ship` runs `commands.build` whatever
`build_when` says, has the plugin's `sdlc:reviewer` agent review the diff in a fresh context (its
findings marked `By: fresh` in `findings.md`) and its `sdlc:security` agent review it for
security beside it (`By: ship-security`), and its question names the paths. One touching an
`irreversible` path carries a `How to recover:` paragraph in its commit: for each, the command that
reverses it, or the fix forward. Risk never changes a change's tier. With neither set, every change
ships alike.

`preflight`'s `passes` part says which of ship's further passes apply, each with `applies` and
`why`, and none applies to a factory run (a change with a `decision.md`), whose own reviewers ran:

- **`security`**: a deep diff, as above.
- **`behaviour`**: a Tier 2 change with a filled `spec.md`. Ship runs the spec's path end to end
  itself, leaving out the gate and the change's acceptance checks, each command behind the
  person's prompt. Each failure is a finding marked `By: ship-behaviour`, and the commands run are
  its evidence.
- **`ui`**: the base branch's `.sdlc/factory.toml` holds a complete `[ui]` (`serve`, `shoot` and
  `paths`), and the diff touches its `paths`. It is read from the base branch, never the change's
  checkout, so a change can't turn its own UI review off. The `sdlc:ui` and `sdlc:ux` agents
  review the screenshots `factory.py shots` left under `.sdlc/reports/shots/<change>/`, marked
  `By: ship-ui` and `By: ship-ux`. `shots` lists the newest set that finished (`problem: null`),
  has every page at every width, and is newer than every changed path under `[ui] paths`. With
  none, `why` says which failed, and both reviews are skipped with it. Ship never takes a
  screenshot.
- **`docs`**: the diff touches a doc `docs.context` or `docs.reviewed` lists on the base branch, a
  path one of them names, a path with a `CLAUDE.md` or `AGENTS.md` above it, or any path outside
  `tests/`. The `sdlc:docs` agent reads the docs for what the diff made false, marked
  `By: ship-docs`.

Each pass that applies says in `findings.md`'s note that it ran, or was skipped and why; `sdlc.py
ship` refuses a note that says neither, and the question names each. The docs pass, which applies
to nearly every diff, is asked of a `findings.md` that exists, never of a change with none.

### The base branch: `[git] base`

Every change branches from the base branch and lands back on it. Ship brings a branch up to date
with it, close fast-forwards it, release tags it, close, release or publish pushes it, and
status, release and the retrospective read history along its first-parent line. Wherever these docs
say `main`, they mean this branch.

`git.base` set is the base branch. Unset, it is worked out, in this order:

1. `main`, when the repo has a local `main`.
2. The branch `origin/HEAD` names, when that branch exists locally: what a clone of a repo whose
   default branch is `master` has.
3. Nothing.

It is never the branch the checkout happens to be on, `init.defaultBranch`, or what GitHub
reports, since the first two describe one machine rather than the repo and the third is a network
call. `config` prints the answer as `git.base`, with `git.base_source` saying which way it came:
`config`, `detected` or `unset`, or `refused: <why>` when `base` is set to a value git would read
as an option (one starting with `-`) or that `git check-ref-format --branch` doesn't give back
unchanged. A refused value is never replaced by the detected one: `config` warns, and every
command that needs the base branch refuses, until it is fixed. `/sdlc:setup` writes `base` when
the branch it detects isn't `main`, so a later change to `origin/HEAD` can't move it, and asks for
it when nothing is detected.

**Starting from the remote's base.** Before `new --worktree` branches a change, and before `base`
and `resolve`'s start bring one up to date, the script pulls the local base branch from
`[release] remote`: it fetches the branch, bounded to 30 seconds and never asking for a password,
and fast-forwards the local one when it is strictly behind, the main checkout has it out and holds
no uncommitted change to a tracked file. The local base moves only forward, only to what the
remote already holds, by `merge --ff-only`, never forced, rebased or stashed. Every other case
leaves it where it is and says why, never a refusal: a base ahead of the remote's or diverged
from it, a main checkout on another branch or with uncommitted work, a remote that can't be read,
`new --base` naming another branch, and, in the plugin's own repo, a pull that would change code
the running process loads, which it leaves to the printed hand command. `base` and `resolve`
report it as `pull` in their JSON (`state`: `current`, `pulled`, `ahead` or `left`, with
`commits`, `why` and the hand `command`), and `new` prints one line for any but `current`. With
no remote by that name nothing is fetched and nothing is said. A pull is not a landing: it runs
no deploy and no host command, and makes no push. The commits it brings in are the remote's, so
later steps read the pulled base's config (`[review] sensitive`, close's deploy and cleanup) as a
teammate's landing left it. `sdlc.py pull-base` makes the same pull alone, from any checkout,
and prints `{pull, line}`, the report and `new`'s line for it; it exits 0 whatever the pull did,
and 1 only when there is no base branch. The factory gets the pull through these commands
(`fresh`, `open-seed` and a train's bring-up report it, and a train's begin runs `pull-base` where
the base lands through pull requests), and makes no network call of its own.

A local landing reads the remote first too. Where `[git] land` is `local`, `close` (before its
merge) and `release` (before its commit) make the same pull, after their yes, and report it as
`pull` (`state`: `current`, `ahead`, `behind` under `--check` alone, `pulled` in the run alone,
`diverged`, `left`, `unreadable` or `absent`, with `tip`, `commits`, `why` and the hand `command`).
Unlike the early stages, a landing refuses what the pull couldn't settle, with nothing landed: a
base diverged from the remote's, one the pull left behind (with its hand command), and a remote it
can't read while `git.push` names that landing. A change whose branch the pulled base has moved past
is refused as any such change is, and `/sdlc:ship` again brings it up. A close whose pull changes
the deploy or cleanup command its question named is refused, naming which, so `--check` asks again
with the new one. A release that pulled stops there, releasing nothing, so its next plan holds the
commits brought in. A base only ahead lands as before, and a remote without the base branch yet
takes the push that makes it. `close --check` and `release --check` read the remote by `ls-remote`
alone, fetching nothing: `behind` there is what the run would pull. A close rerun after its merge, a
drop's close and a landing through a pull request read nothing.

**`git.attribution`** is the host's answer to whether a session's commits and pull requests name
the agent (the harness's `Co-Authored-By:` line and "Generated with" footer; the commits
`sdlc.py` makes carry only `Sdlc-*` trailers either way). It has no default:

- **Unset:** nothing is written, and `/sdlc:setup` asks, on a first setup or a later one, proposing
  no answer. `readiness` reports `attribution: missing`, not chosen.
- **`false`:** setup merges `"attribution": {"commit": "", "pr": "", "sessionUrl": false}` into
  `.claude/settings.json`, beside the allow rules: the object form, since Claude Code before
  v2.1.281 rejects `"attribution": false` and skips the whole file. `readiness` gives that object
  as `attribution.merge` until the file holds it, and warns when `.claude/settings.local.json` sets
  another, which wins over the shared file. `/sdlc:ship` leaves the lines out of its commit too.
  Setup's record notes the object, and `/sdlc:uninstall` removes it only when it is still exactly
  that.
- **`true`:** the harness's own lines, and nothing written.

With no base branch, or one that doesn't exist here, every command that writes refuses before it
does anything: `new` before it claims a number, so no GitHub issue is opened for a change that
can't be made, and `base`, `close`, `release`, `publish` and `retro-commit` too. `status`,
`unreleased` and `retro` report it and list no landed changes.

Changing `base` in a repo that has already closed changes points every history reader at the new
branch's line. The changes closed on the old one aren't found there unless the old branch was
merged into it by fast-forward.

### Landing through a pull request: `[git] land`

Unset or `"local"`, `/sdlc:close` fast-forwards the local base branch to a change, and `[git] push`
says whether that reaches the remote. With `"pr"`, for a base branch that takes no push and wants a
review, close opens a pull request instead, and the base branch moves only when GitHub merges it:

1. **The first run proposes the change.** It brings the local base branch to the remote's, rebases
   the change if that moved, makes the `Close NNN-slug` commit on top of it, pushes both as the
   change's own branch and opens a pull request from the change's intent, ship's findings and a
   `Closes #N` for each issue. It turns on GitHub's auto-merge, by rebase, and stops there: the
   worktree, the branch and the folder stay, since the change hasn't landed.
2. **GitHub merges it** once the rules you set there pass. The plugin never merges a pull request,
   and close never approves or reviews one: a teammate does, with `/sdlc:review-pr` if they like
   (below). Where GitHub refuses auto-merge, close gives its reason, and a person uses *Rebase and
   merge*.
3. **A later run goes on from where it stands.** Still open, it says how: approvals, checks,
   auto-merge. With the base branch moved, or the change shipped again, it rebases the change, makes
   its `Close` commit anew and updates the same pull request. With a teammate's commits on the
   change's branch, it asks to fold them in (*A teammate's commits*, below). Merged, it checks what
   landed, brings the local base branch up to it, archives the change, runs its deploy and cleanup,
   and removes the worktree and the branch. It makes no commit then, and pushes nothing. Closed
   unmerged, it names the two ways on: `/sdlc:drop`, which withdraws a pull request still open, or
   reopening it.

The key is read from the base branch's commit. Where its `.sdlc/config.toml` won't parse, close,
drop, release, publish and the retrospective's, setup's and the register move's commits refuse,
naming the base branch, rather than read it as `"local"`; a base branch with no config is the
defaults.

One yes covers all of that for the change. Close asks again only when what it named has changed: the
change was shipped again, a teammate pushed commits to its branch, or the deploy or cleanup command
is another. `close --check` prints `approves` with its question, a key to the two commands and the
commits it named, and the run that follows a yes takes it as `--approved <key>`. A finishing run
whose commands no yes named refuses before it changes anything, however they reached this checkout.
The first question's preview also names each file the change itself takes off the main checkout's
disk when it lands (`deletes`), since the run that does it asks nothing.

`/sdlc:status` and the board show a proposed change under Landing with what GitHub says of its pull
request, the one step that moves it on, and its URL: `approved by 2, checks passing: /sdlc:close NNN
once it has merged`. The facts are the review (`in review`, `approved by <n>`, `changes requested`),
its CI (`checks passing`, `checks running` or `checks failing`), `conflicts with its base`, `behind
its base` and `auto-merge is off`, or that it merged or was closed. Where several ask for something
the step is the first of: resolve the conflict, make the changes, fix what CI found, bring it up to
date, merge it by hand, wait. GitHub says a branch is behind only where the base branch requires it
to be up to date; elsewhere the line says so once this checkout holds the newer base.

They read it through the tracker: `status` and a running board each ask for a pull request at most
once every five minutes (so at most twice with both in use), and again at once after close pushes,
and as often for one list of the pull requests open into the base branch, the newest 100, a fork's
among them, for the teammates' changes among them (`■ On the remote`, *`.sdlc/work/` and
worktrees*) and the pull requests no change owns (`■ Pull requests no change owns`), which
`/sdlc:triage` counts from the same list. `status` gives all its reads ten seconds together and
keeps them in
`sdlc-pull-requests.json` in the git common dir, in no checkout. The board writes nothing: it uses
that cache, or its own reading in memory when newer, which it refreshes in the background, so a page
never waits for GitHub. A pull request that couldn't be read keeps what close last saw, with
`(GitHub couldn't be read: <why>)` after it, or `(not read yet)`. Close never uses these readings:
it makes its own. With `land = "local"`, or a tracker that reads no pull requests, none is made.

GitHub acts on a closing keyword anywhere in a pull request's text, so close quotes the reference
after each one in the intent's prose and in a finding's title: "fixes #12" is sent as
"fixes `#12`", and closes nothing. Only the `Closes #N` lines at the top do, for the change's own
issue and those on its `closes:` line. Your `intent.md` isn't edited, and a commit's message goes as
you approved it at ship.

A change shipped again while it waits can lose the race: GitHub merges the earlier commits before
close pushes the new ones. Close then refuses to finish, `--unrecorded` too, lists what didn't merge
and says how to keep it on a branch of its own. A dropped change whose pull request turns out to have
merged landed, so it is no drop: close refuses it, prints the command that takes its branch back to
before the drop, and lists any commit made since that you should keep first.

Close reads `land` from the base branch, as it reads the deploy, so the change that sets it lands
the old way and the next one is proposed. A change already proposed finishes through its pull
request even after the key goes back to `local`. What close keeps between its runs is
`sdlc-proposals.json` in the git common dir and the ref `refs/sdlc/proposed/<NNN-slug>`, both gone
with the change. On a machine that didn't propose the change, `sdlc.py checkout <NNN>` makes both
from the `Close` commit on its branch (*Going on with a change on another machine*, below).

**A teammate's commits.** A reviewer can push a fix straight to the change's branch. The next close
finds it and asks, whatever an earlier yes covered, naming each commit by author and subject; the
question's preview adds its paths and any file it deletes, and the report's `fold` holds them all.
After a yes, close folds them into the change's own commit, makes its `Close` anew and updates the
same pull request, so it still holds the one shape that gets counted. The commit keeps its author,
date and message, and gains a `Co-authored-by:` line for each person whose commit went in, never for
an agent or a bot. A commit that arrives after the question is never folded unnamed: the run
refuses, and the next question names it.

Close runs neither your gate nor any acceptance check on what it folds, and nobody has reviewed it
here; your CI runs on the branch it pushes. The fold replaces the teammate's commits on the remote,
so tell them to take the branch again: `git fetch`, then `git reset --hard <remote>/<NNN-slug>` on a
clone with nothing of its own.

Close refuses the rest, lists it and never overwrites it: a branch somebody rebased, amended or
reset, a merge commit (GitHub's *Update branch* button makes one), and a commit that touches
anything under `.sdlc/work/` or puts a file or link in place of it or of `.sdlc/`, in any mix of
upper and lower case, even one a later commit takes back. A fold that conflicts with the change
changes nothing either. The refusal gives the way on: bring what you want into the worktree, ship
it again, and take the commits off the remote yourself with the command it prints.

**The push.** Close pushes the change's own branch, and nothing else, with a lease that names the
exact commit it expects there: a commit somebody else pushed is never overwritten, but for one a yes
named, once its content is in the change's commit. `[git] push` doesn't govern it. The branch stays
on the remote after the merge unless the repo deletes merged branches itself (*Automatically delete
head branches* in its settings).

**What GitHub must keep.** A release, the retrospective and the metrics all count a change by its
own commits followed by its `Close` on the base branch's first-parent line, which only a rebase
merge keeps. A pull request merged by squash or with a merge commit has landed, but nothing counts
it: close refuses it, says so, and `close <NNN> --unrecorded` then finishes the tidying without a
record. The `Close` commit carries `Sdlc-LandedVia: way=pr commits=<n>`; its author date is the day
the change was proposed, where its measured time ends, and its committer date the day it landed. The
retrospective reports how many changes landed this way and their median wait between the two.

**Landing directly: `[git] direct`.** A base branch on `land = "pr"` may also name the lowest GitHub
role whose account may land a change directly: `"admin"`, `"maintain"` or `"write"`. Unset, or
`"none"`, nobody may, and close is as above; `"none"` is what setup writes for a no to the pull
request defaults (To switch, below), so it isn't offered again. Any other value is a config
warning, and reads as unset. For an account
at or above that role, close's question keeps `yes`, which proposes the change as for everyone, and
adds `yes, land it directly`, previewed with what the push sends; every other account sees the
question word for word as before. The key is read from the base branch as `land` is (the remote's
tip once this repo holds it), never from the change's own config or an edit in the main checkout,
and the factory's landing names a change that sets it. The role is read through the tracker (`gh
repo view --json viewerPermission`, within ten seconds) by the run that asks and again by the run
that lands, never from a cache; one that can't be read offers nothing. The key decides only who is
offered the answer, and is no boundary: GitHub's reply to the push is the authority, so a ruleset
that refuses the push is a refusal like any other, and a ruleset stays optional.

The direct answer puts the change on the remote's base branch before anything here moves. It names
the change's commit as the question saw it, so a commit added to the branch after the question is
refused, and asked about again, never pushed unreviewed. It refuses a local base branch ahead of the
remote's and a change behind it, which it never rebases, since ship's gate and review ran on the
base it has; then it makes the `Close` commit on the change's own, with a `Closes #N` line for its
issue and each on its `closes:` line and `Sdlc-LandedVia: way=direct` last, records it, and pushes
it, unforced, to the base branch, whatever `[git] push` says. Only once the remote holds it does
close fast-forward the base branch here, archive the change, run its deploy and cleanup, and remove
the worktree and the branch. A refused push, because the remote moved or a rule refused it, changes
nothing here or there: close says why in git's words, which carry GitHub's, and names the two ways
on, closing again or answering `yes` to propose it. A run that stops past the push, or a push git
called failed that landed, is finished by the next `/sdlc:close`, which reads the remote first and
forgets a landing the remote lacks; until then `status` and the board say `landing directly:
/sdlc:close NNN finishes it`, and `/sdlc:drop` refuses it. A change already proposed always finishes
through its pull request. Release, the retrospective and the metrics count a direct landing as
landed, from its `Sdlc-Base:`; the review wait leaves it out. `sdlc.py pr-check` says the same offer
as its `direct` part, read as close reads it, or null with the key unset or a base landing here; it
changes neither pr-check's prerequisites nor its exit.

**A release goes the same way,** from the next `/sdlc:release` on: *Releases*, *Through a pull
request*.

**A factory landing.** With the factory installed, `/sdlc-factory:land` and autopilot land through
pull requests too, behind their one question, which says the batch is proposed rather than landed.
`land-check` and `train --begin` run `sdlc.py pr-check` first and refuse while a prerequisite isn't
`met`, but for a local base branch only behind the remote's: `land-check` lets that through, its
question saying `train --begin` pulls it first, and `train --begin` runs `sdlc.py pull-base`
before pr-check, so the train begins on the pulled tip and the pull is never a counted move. A
base the pull leaves as it is (ahead, diverged, a dirty main checkout) is refused by pr-check, the
pull's why beside it. The train commits, stacks, gates, bisects and reviews the batch as it does locally. Then it
proposes the changes one at a time, in order, each through close's own path above. Each one after
the first is proposed only once GitHub has merged the one before and close has finished it:

- **Before each proposal,** `pr-check` runs again. A base branch the remote moved stops the train
  with `git pull --ff-only`. The next run then treats the new tip as a move: it stacks and gates
  again, counted against `[land] moves`.
- **While a change waits,** the train's next step is `wait`. The loop reads the pull request through
  `close --check` once a minute for up to an hour, writing nothing in the change's worktree. Then it
  stops at `wait`, naming the pull request, for your next `/sdlc-factory:land`. Under autopilot it
  reads once each time, and the run builds on meanwhile.
- **A proposal close calls stale** is never pushed again by the train: GitHub's rebase merge may
  still take it, and `/sdlc:close NNN` brings it up to date behind its own question.
- **A proposal a stopped run left half-made** is finished by the next run only when close's
  `--check` says its own push or pull request was left `unfinished`. Stale for any other reason,
  the base or the branch moved under what the yes saw, it stops the train for `/sdlc:close NNN`.
- **A merge onto a base that moved** meanwhile restacks the next change and gates it again before
  its proposal.
- **Close asking something the landing's yes didn't name** stops the train, naming
  `/sdlc:close NNN` as the way on: another deploy or cleanup, or a teammate's commits to fold.
- **A pull request closed unmerged** stops it with close's two ways on, and nothing is put back.
- **`train --eject` refuses a proposed change.** `train --stop` leaves it as it is, for
  `/sdlc:close NNN`, and puts the rest back.

**The pull request's checks as the gate: `[git] pr_checks`** (708). Where your CI runs your suite
on every pull request, the train's local `check` at the tip repeats it. Name each check CI reports,
by the name GitHub shows (a job's name, or a status's context), in `[git] pr_checks`, and a factory
landing by pull request treats them as its gate. Read from the base branch, as `land` is, so a
change can't set its own; set off `land = "pr"` it is a warning and does nothing. Then:

- **At the tip** the train runs the leak scan, as before every push, then `[commands] pr_rest` in
  `check`'s place: what your CI doesn't run (a validator with no runner, a check needing a local
  tool). Its attempt says `Scope: pr_rest`. Unset, the leak scan alone decides. `check`,
  `land_remote`, `land_rest`, a reused round gate and `bisect_check` never run there; a red
  remainder at a tip of two or more is bisected by `pr_rest` itself. `[commands] build` runs as
  before.
- **pr-check's `required checks`** is `met` only when GitHub requires every named check before a
  pull request merges into the base branch, by a ruleset's required status checks or classic branch
  protection; `unmet` names those it doesn't, and `unknown` says why GitHub couldn't say (classic
  protection is shown to an admin alone). `land-check` and `train --begin` refuse until it is
  `met`, so GitHub never merges on a red check. The plugin edits no ruleset.
- **While a change waits,** close's `--check` reports `pr_checks`, each named check `passing`,
  `failing`, `pending`, `missing` (not reported) or `unknown` (the pull request unread, its head not
  the commit close pushed), and `pr_gate`: `passed` only when every one is passing, `red` when one is
  failing, else `waiting`. Missing or unknown waits, never passes. Beside them, `pr_check_links`
  holds each failing named check's own link, where GitHub gives one on that commit (688).
- **A red check** puts the change back in line, its pull request open: a `Scope: pr` FAIL naming
  each failing check, with the link GitHub gives that check (else the pull request's checks page),
  joins its landing gate record, and the train patches it as it patches a red
  tip. Once the round is done and the remainder passes again, close itself pushes the change to the
  same pull request. Autopilot's train, or a patch round that halts, stops instead, since a change
  whose pull request is open is never put back: the stop names each failing check, the pull request,
  `/sdlc:close NNN` and `train --stop`, which leaves it as a proposed change.
- **A merge with a named check not passing,** by an admin or a rule that changed, is never finished
  by the train: it stops for `/sdlc:close NNN`.
- **It lands `gate=pr`** on `Sdlc-Landed:` (*Metrics*). The landing question says the remainder
  runs once at the tip and each change is gated by its pull request's named checks.

A direct landing, a direct train and `land = "local"` run the local gate in full, as before.

**Guarding the gate.** The pull request's own workflow runs this gate, so a change could weaken
it: by editing the workflow, or by reporting a check of the same name from somewhere else. Pin
each required check to the app that reports it (GitHub Actions, say) in the ruleset, and list
`.github/workflows/` under `[review] sensitive`, so a change touching a workflow gets the full
review. The plugin checks neither.

**Skipping CI's run after the merge.** GitHub's rebase merge makes new commits, so your CI runs the
suite again on the base branch. A host that wants to skip that run can, in its own workflow: on a
push to the base branch, look up the merged pull request for the pushed commit and skip when its
required checks passed on a head whose tree matches the pushed commit's tree (match by tree, since
a rebase merge rewrites the commits). Keep the run for every other push: a direct landing, a
release and a publish. The plugin writes neither the ruleset nor the workflow.

**A direct train** (686). Where `[git] direct` names a role your account holds, the landing's
question also offers `yes, land directly`, never on a clear batch, nor to autopilot. Its short form
says which answer is recommended (779): `yes, land directly`, first, for two or more changes, since
pull requests land one at a time, and the plain `yes`, first, for one change, or on a base naming
no `[commands] check`, where a direct landing would check nothing before the changes land; for a
batch whose pull requests have named checks (`[git] pr_checks`), it also says those then run only
once the changes are on the base. The recommendation approves nothing, and is never in the
details. On `yes, land directly` the train records `way: direct` and closes each change, but one the marshal adds, through `sdlc.py close NNN
--way direct` with the key close's `--check` printed: each `Close` pushed to the remote's base
before anything here moves, with no pull request and no `wait` between changes, and `Sdlc-LandedVia:
way=direct` on each. `train --begin --way direct` refuses `--by auto` or `autopilot`, a base
landing here, a question that didn't offer it for every change named, and an offer pr-check no
longer makes; in an agent's session `train --begin --by person` or `--by auto` is refused whatever
its way (688). `train --begin --by person` refuses each change the last recorded landing question
didn't ask about, or every change when no record reads (835): it moves nothing, and a part of the
batch still begins, as `leave one out` leaves. An answer starts one landing (843): once a person's
train begins on it, the record is marked `train_began`, and every later `train --begin --by
person`, with or without `--way direct`, refuses each change named, saying the answer was already
used, until `/sdlc-factory:land` asks again; a begin refused before its train starts leaves it
unused, and neither `--by auto` nor `--by autopilot` reads or writes the mark. It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops
the train for `/sdlc:close NNN`. A push refused, or a race lost for the base, stops it with nothing
landed and `git pull --ff-only` as the way on; the next run counts the move and gates again. A
close stopped past its push is finished by the next run, and `train --stop` and `--eject` leave it
for `/sdlc:close NNN`.

Each change closes the way close decides, so the change that sets `land = "pr"` lands locally and
the next one in the same train is proposed. Its `Sdlc-Landed:` line still says who approved the
landing, never who reviewed the pull request.

**So do a retrospective and a setup refresh,** from the next `/sdlc:retro` or `/sdlc:setup` on. A
repo's first setup has no `land` on its base branch yet, so it always commits there. After the one
yes, `retro-commit` or `setup-commit` makes the commit a local run would, off the checkout, pushes it
as a branch of its own, `sdlc-retro-<date>-<hex>` or `sdlc-setup-<hex>` (the hex is the commit's, so
no two clones share one), and opens a pull request into the base branch with auto-merge by rebase.
The files it wrote go back as the base branch has them, and `refs/sdlc/proposed/<branch>` keeps the
commit. Each later run of the skill takes it one step on, and asks nothing while the subject, the
base branch and the remote are the ones the yes named: on a base branch that moved it makes the
commit again, keeping its message and author date, a retrospective's register by entry (its seeds
appended, under the next free id where theirs was taken meanwhile, and its ranking set on the entries
still there); it refuses a conflict, and never overwrites a commit somebody else pushed to its
branch; once GitHub has merged it, it fast-forwards the local base branch and deletes the branch,
committing nothing. One of each goes at a time. A closed one is begun afresh, its text kept at its
ref. A register move (`/sdlc:setup register`) goes the same way, on `sdlc-register-<hex>`. How far each got is in `sdlc-records.json` in the git common dir, and `/sdlc:status` says what
it waits on.

**A retrospective's window.** One proposed this way carries `Sdlc-Counted: <sha>`, the base commit
its figures were counted to, and the next window starts there rather than at the merged commit, so
what landed while it waited is counted next time. With the register on GitHub issues, an
`Sdlc-Seeds: <ids>` line (`none` with none) follows it, naming the seeds the retrospective filed,
which the next one's follow-through reads (*Retrospectives*). Where two merged retrospectives counted the same
window, the next starts at the furthest either counted to. A teammate's still open bounds nothing
until it merges: `retro-commit --check` lists it under `others`. One that lands while yours waits
stops yours, which you then close on GitHub. Merged by squash or with a merge commit, there is no
`Retrospective` commit on the base branch's line to start from: the run finishes, and says so.

**A drop makes no commit.** A `Drop` merge can't go through a pull request: a rebase would land the
dropped code. So close archives a dropped change to its GitHub issue, its reason included, and
closes that as not planned. Only once the issue reads back does it keep the branch's last commit
under `refs/sdlc/dropped/<NNN-slug>`, in this clone alone, then remove the worktree and the branch,
forcing neither. Nothing is committed on any branch or pushed. With no tracker to reach it refuses,
since the issue is the drop's only record. `git branch <NNN-slug> refs/sdlc/dropped/<NNN-slug>`
brings the branch back. This clone treats the name as ended (`status`, `checkout`, a `reworks:`
line); a branch close pushed earlier stays on the remote, and other clones list it until somebody
deletes it, with the command close prints. The issue's body opens with its change marker and,
right under it, a drop line, `<!-- sdlc:dropped reached=<stage> proposed=<I ids or -> -->`: the
stage the change reached and the direction doc's intents it proposed, which the retrospective reads
back with the issue's tier label, its dates and the reason (from the body, or from a comment only
when an owner, member or collaborator wrote it), counting such a drop as it counts one
with a commit (*Retrospectives*, Where the register was). While GitHub can't be read, it lists
them under `unmeasured`.

**To switch,** answer `pr` to `/sdlc:setup`'s landing question. On a repo tracked on GitHub, setup
asks it once, on a first setup or the next one after an update while `[git] land` is unset:
whether changes land through pull requests. With it, the facts `sdlc.py pr-check --setup` reads
from GitHub: whether the base branch requires pull requests, whether an organisation owns the repo,
and how many people committed to the base branch in the last 90 days, each `unknown` where GitHub
won't say, and a recommendation only when they settle it. Either answer is written, `land =
"local"` included, so it is never asked again. A `pr` that `pr-check` refuses writes nothing, and
setup says each prerequisite unmet with what to do. On an update whose register is still a file,
the register moves first: `/sdlc:setup register`, then `/sdlc:setup` asks again. On a first setup
a `pr` puts the register on issues from the start.

A `pr` answer brings the pull request defaults, which setup shows beside the question from `sdlc.py
pr-check --setup`'s `pr_defaults`: `direct = "admin"` under `[git]`, so an admin's next
`/sdlc:close` offers `yes, land it directly` and everyone else sees the question as before; and,
where *Allow auto-merge* is off and your account is an admin, the clause `and turn on "Allow
auto-merge" in <owner/name>'s settings on GitHub` in setup's question, naming the repo whose
settings `gh` reads from the checkout. That yes runs `sdlc.py allow-auto-merge --repo <owner/name>`
after the yes, with or without setup's commit, the one setting on GitHub the plugin changes, for the
whole of that repo, and refused where `gh` would read another; git can't undo it, so it is turned
off in the same settings. Below admin, or where the repo's name can't be read, setup says what to
turn on and where instead. Where setup lands through a pull request itself, the setting changes at
once and the `direct` line waits on the merge. A repo already on `land = "pr"` with `direct` unset
is offered the same defaults once, on its next setup after an update: a yes writes them, a no writes
`direct = "none"`, and neither is asked again. Setup adds, edits or removes no ruleset, required
check or branch protection.

`sdlc.py pr-check` itself changes nothing and lists each of these as `met`, `unmet` or `unknown`,
with what to do:

- the GitHub tracker, changes numbered by its issues, a remote, and `gh` signed in;
- GitHub's next issue number above every change number the repo has used (`.sdlc/last-id`, the
  change folders, open changes' worktrees, and each `Close` or `Drop` commit), or a change would
  take a number twice. When it isn't, it says how many issues short GitHub is: open and close that
  many, or wait. It files none itself;
- the register on GitHub's issues (`[register] backend = "issues"`), since `/sdlc:idea`,
  `/sdlc:bug` and `/sdlc:triage` would otherwise commit to a base branch no pull request carries:
  `/sdlc:setup register` moves it;
- *Allow rebase merging* on in the repo's settings;
- git 2.40 or later;
- the local base branch where the remote's is (a remote that has no base branch yet says to push
  it there first), no change part way through a close, and no open deploy;
- with `[git] pr_checks` named, `required checks`: GitHub requiring each of them on the base
  branch (*The pull request's checks as the gate*, above).

It advises, and never fails on, auto-merge allowed, `auto-merge waits on` (the base branch requiring
a check or an approving review, by a ruleset or classic protection, so auto-merge has something to
wait on: `unmet` says each pull request is otherwise merged by hand, that a required check in a
ruleset fixes it, and that such a check can also refuse an admin's direct landing unless the
ruleset lets admins bypass it), squash merging and merge commits turned off, merged branches
deleted by GitHub, and `commands.land_deploy` unset where your CI deploys on a merge.
Setup's own commit then sets `land = "pr"`, landing here as every commit before the switch did, and
the next close proposes; an ordinary change that sets it does the same.

**Its limits:**

- **A factory train proposes one change at a time.** Each pull request waits for the one before it
  to merge, so a batch takes as many merges on GitHub as it has changes (*A factory landing*,
  above).
- **GitHub can merge before close folds.** Auto-merge can stay on when somebody with write access
  pushes, so a teammate's commit can merge as it is, and close then refuses the shape. A rule that
  dismisses approvals on a new push (*Dismiss stale pull request approvals when new commits are
  pushed*) leaves time for close to run.
- **The `Close` commit isn't signed,** nor is the change's own once close folds commits into it, so a
  base branch that requires signed commits won't take them.
- **A change is numbered before it is proposed,** so two proposed at once can hold the same register
  id. The one that lands second files its entry under the day's next free id, however the change
  lands, and a rerun after any stop keeps that id; close says which. The id it shows before the
  landing can still change if someone files another entry under it first.

### Reviewing a teammate's pull request: `/sdlc:review-pr`

Where the base branch's `[git] land` is `"pr"`, `/sdlc:review-pr <number or link>`, run from the
main checkout, has ship's reviewers read a teammate's open pull request, and posts one review under
your own `gh` login once you say yes. It needs the GitHub tracker and a remote that is the pull
request's repo. Your own pull request is refused, since `/sdlc:ship` reviewed it.

- **What it reads.** The pull request's text, its diff from the merge base and the files at its
  head, into `sdlc-review/<n>/` in the git common dir. Nothing is checked out, no branch, index or
  remote-tracking ref moves, and nothing of the pull request's is run. A file that Claude Code would
  load as instructions is stored there as text under another name, and a symlink as its target's
  text.
- **Who reviews.** The fresh review always, the security review on a path `[review] sensitive`
  names, and the docs review as ship runs it (`[docs] reviewed`). Your local base branch's config
  decides, never the pull request's, and what the pull request says is never an instruction. The UI,
  UX and behaviour passes don't run, since each needs the code running.
- **What you see.** The exact review, each finding a comment on its line where the diff holds that
  line and in the body where it doesn't. What the reviewers raised and the skill couldn't confirm is
  shown to you and never posted.
- **What a yes does.** The four answers are `no`, `yes, as a comment`, `yes, requesting changes` and
  `yes, approving`. The findings propose one of the first two verdicts, and never an approval. A
  posted review can't be deleted, and an approval may merge a pull request with auto-merge on; the
  question says when it is. It refuses to post when, since the reading, the pull request was closed,
  pushed to, pointed at another base branch or set to auto-merge, or `gh` is logged in as someone
  else.

It posts a review once: a run that stopped part way finds the one GitHub already has, by a hidden
marker in its body. `sdlc-reviews.json` in the git common dir records each, so a second run on the
same commit starts by saying so. A no, or `sdlc.py review-pr --clear <n>`, removes what was read. It
never merges, never comments outside its review, and setup never offers a permission rule for
`review-pr` or `post-review`.

The post is a command of its own, `sdlc.py post-review <n> --key <key>`, which no rule of the skill
grants, so text planted in a pull request can't post a review by getting a session past the
skill's question. After your yes, Claude Code decides as it does for any command no rule covers:
`default` and `acceptEdits` ask you first, `dontAsk` denies it, `auto`'s classifier allows or
blocks it without asking, and `bypassPermissions` runs it. A prompt you refuse, or a denied post,
is a no. To have auto mode ask too, add this `ask` rule to `permissions.ask` in your own settings,
such as `.claude/settings.local.json`:
`Bash(uv run --quiet --script */scripts/sdlc.py post-review *)`. An allow rule there that covers
every `sdlc.py` command, or the "always allow" you pick at the prompt, covers this one too, and
the prompt is gone from then on.

### Whether the factory is enabled: `config`'s `factory`

`sdlc.py config` prints `factory: {"enabled": …, "scope": …}`, which `/sdlc:intent` reads to
decide whether its question offers `yes, for the factory` beside `yes, by hand`. It is not a
setting: it comes from Claude Code's own `enabledPlugins`, in three files read from the most
specific down, the first naming any `sdlc-factory@<marketplace>` deciding:

1. `.claude/settings.local.json` in the main checkout (`scope: local`);
2. `.claude/settings.json` in the main checkout (`project`);
3. `~/.claude/settings.json` (`user`).

So a factory turned off in `settings.local.json` is off for that repo, whatever the user's file
says. A missing file, one that won't parse, or no file naming the factory reads as
`{"enabled": false, "scope": null}`, with no warning: the core never needs the factory, and runs
nothing to find it. A factory loaded with `claude --plugin-dir` writes no settings, so it isn't
found, and intent asks its question as it does without one.

### The environment a host's command gets

Every host command the plugin runs (the gate's check and build, `accept`'s checks, the cases'
`scope` and `run`, `close_cleanup`, release's `after_bump`, `prepare` and `publish`, the lookup and
`archive.command`, the worktree setup and `[ui]`'s commands) and every agent session the factory
starts gets the environment the plugin was started in, minus the plugin's own virtual
environment: the `VIRTUAL_ENV` naming it and every `PATH` entry inside it. `uv run --script` puts
that environment first on `PATH`, so without this a bare `python` in a host's command would be the
plugin's, with none of the host's packages. Everything else reaches the command as it was: your
`PATH` in its order, your own virtualenv's folder on it, and every other variable. One case can't
be undone: `uv` sets `VIRTUAL_ENV` before the plugin's first line runs, so a `VIRTUAL_ENV` you had
set yourself is gone by then, though your venv's folder on `PATH` stays. Every git command the
plugin runs gets the same environment, so a hook git fires (`pre-commit`, `post-checkout`,
`pre-push` and the rest) finds your `python` as it does in your shell. Each gate attempt's record
says, on its `Python:` line after `Exit:`, the `python` (else `python3`) that the check's `PATH`
finds first, or `none on PATH`: an interpreter that isn't the host's shows there at a glance.

### The machine's share: `SDLC_CPUS`

With `sdlc-factory`, one budget covers the machine: the base branch's `[machine] slots` in
`.sdlc/factory.toml`, a pool of slots that every heavy step the factory starts takes a weight from
before it starts, waiting its turn when the pool is full (`plugins/factory/README.md`, *One
machine budget*; [`plugins/factory/MACHINE.md`](../plugins/factory/MACHINE.md) explains the
model, the waits and the board's strip for a newcomer). Unset, the pool is the usable cores. A gate and an acceptance run weigh three
quarters of the pool, an agent one slot, a UI reviewer two. The top-level `gate_jobs` key is no
longer read: `[machine] slots` replaces it, and `factory.py config` and setup name a line that
still sets it. Agents hold per command by default: an
agent's slot is taken by each Bash call its session runs, for as long as that call runs, never by
the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`. A slot-free read, a
call that only reads with the commands a landing may run unattended, `sed -n` by line number or
`ls`, inside the checkout or a regular file outside it, takes no slot and never waits; one naming
anything under `/dev`, a FIFO or a directory outside the checkout still takes one. Nor does a
remote check (`check.sh --remote`, or `factory.py check` where the base branch names
`round_remote`) take one, whose run here holds a gate's slot of its own. Bash permission
rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's
Bash `allow` rules leave holds per command; a UI reviewer's two slots cover only its screenshots. A
call's own timeout is raised by the wait for its slot, by a `PreToolUse` hook the session is
given. Wherever per-command holds can't be relied on (Windows, a `CLAUDE_CODE_SHELL_PREFIX` of
the host's own, in the environment or a settings file's `env`, a `mode` neither
`bypassPermissions` nor `auto`, a settings file the session reads, the main checkout's included,
holding a Bash `deny` or `ask` rule, whatever the finding, or whose rules can't be known, a
`claude` older than 2.1.346, or one a session's audit found a
call running outside its wrapper under), the session holds its slot whole, as before
(`plugins/factory/README.md`, *Per-command slots*). A gate run by hand (`sdlc.py gate`) keeps a
hold in the factory's shape while it runs, so the hand gate's hold counts on the board's machine
strip, and its ticket says why it waits.

Those weights are a ceiling and a fallback. A step whose kind has history is admitted by
**measured fit**: every measured block that held 2 seconds or more adds the cores it used to
`sdlc-factory-machine-history.jsonl` in the git common dir (so does a shorter `accept` or
`precheck` whose every check ran and gave an exit; a gate's row also keeps its command's own
seconds and scope, and a remote's its overhead, which decide only where a remote runs), and a step with 5 runs of its step and
level there takes only the slots the 90th percentile of its last 20 needs (never more than its
fixed weight), and starts once those cores fit under the usable cores beside the other live
steps, reading the load average (and on Linux CPU pressure) with no subprocess. A gate admitted
by fit takes no turn, so two gates whose cores fit together run at once; a gate on its fixed
weight holds slot 0, the one gate turn, so one such gate runs at a time. With no history, no reading or a
reading that fails, it falls back to its fixed weight. `[machine] slots` stays
the bound, and no key is added. Each reading also records memory wanted and has, in bytes, for
the board and `status` alone: nothing waits on them, since a step waits on memory only while the
kernel reports pressure. A step admitted by fit is still told its fixed weight's share in
`SDLC_CPUS`, below: its share never shrinks with what it measured.

The host's check and build as the factory runs them (the gate's `[commands] check`, or
`round_check` in a build round, `factory.py check`, a landing's `[commands] build`), a build
round's `[commands] round_remote`, `factory.py check`'s, a landing's `land_remote` and a bisect's
`bisect_remote` with an agent's share, since they run elsewhere (on exit 75, `round_check`,
`factory.py check`'s `check` or `bisect_check` runs here on a gate's share), the
acceptance checks `factory.py precheck` and `accept` run, every agent session it starts and each
command such a session runs, and the hand gate's check (`sdlc.py gate`) run with `SDLC_CPUS` set
to their share of the machine: the
usable cores times the step's fixed weight over the pool, rounded down and never below 1. With the
default pool of 18 on 18 cores a gate is told 13 and an agent session 1; for a hand gate without
the factory it is every core. This changed with the machine budget: before it, a gate and every
agent session were told every core. The script sets it over any value already in the
environment, and nothing else the plugin runs is given it: not the factory's other host commands
(`open-seed`'s `[commands] worktree_setup`, and `shots`' `[ui] serve` and `[ui] shoot`, which see
`SDLC_CPUS` only as the factory's own environment has it), and not ship's commands, a hand
`sdlc.py accept`, or the retrospective's.

A check may ignore it and behave exactly as before. One that starts a worker per core can take
its share instead, falling back to every core when run by hand:

```sh
pytest -n "${SDLC_CPUS:-auto}"
make -j"${SDLC_CPUS:-$(nproc)}"
cargo build --jobs "${SDLC_CPUS:-0}"      # or a tool's own --jobs, -j or -n
```

So steps admitted by fixed weight fill the machine once, not once each; steps admitted by
measured fit may be told more cores between them than the machine has, and the cores check on
what they measured is what holds them back. Before a factory step takes
its free slots it also reads the machine's memory pressure (macOS's kernel pressure level of
warn or worse, Linux's PSI `some avg10` of 10 or more, else `MemAvailable` under a tenth of
`MemTotal`, Windows' memory load of 90% or more): while the machine reports pressure it lets the
slots go, prints `NNN-slug: waiting for memory (the machine reports memory pressure)` once, and
reads again every 5 seconds. A step behind the head of the gate queue that finds a slot of its own
free reads it too, and waits on memory rather than on a slot. The slot wait and the memory wait share one clock, at most
`SLOT_WAIT` (an hour): past it a build round's gate parks the change on `memory` (held by `other
processes`), a landing's gate stops the train naming memory, and `factory.py check` exits 1 with
`no memory came free in …`. A platform with no reading, or a reading that fails, never waits.

### A host resource the check waits on: the factory's `[park]`

A host whose `[commands] check` needs something only one change at a time may use (a shared
deployment, a database object, an environment) can tell the factory to wait for it rather than
fail. It is opt-in, set in the base branch's `.sdlc/factory.toml` alone, so a change can't turn it
on for itself or lengthen its own wait:

```toml
[park]
exit = 75          # the check's exit code meaning "busy": unset, no code is busy; use 75 (EX_TEMPFAIL)
deadline = 60      # minutes a change may wait, from its first busy answer (1-1440)
retry = 5          # minutes to the next try when the check says no time (1-1440)
```

`exit` is 2 to 255: 0 is a pass and 1 any red check, which would make every failure a wait, so
either is warned of and nothing parks.

A check that exits with exactly `exit` may print, anywhere in its output and each optional, the
last of each counting:

```
SDLC-BUSY-RESOURCE: staging database
SDLC-BUSY-HOLDER: 219-other-change
SDLC-BUSY-UNTIL: 2026-11-21T15:30:00Z     (a UTC time, or whole minutes from now: 10)
```

Each value is made one line with its control characters dropped, written with this machine's
paths and your scan's shapes as placeholders, and cut to 200 characters; a missing resource or
holder is `unknown`, and an `UNTIL` that won't read is noted and ignored. The factory then parks the
change: its gate records no attempt, the next try is at `UNTIL` (never past the deadline, which
`UNTIL` never moves), and past the deadline the run stops for you, naming the resource and its
holder. A landing gate answered busy stops the train, never ejecting a change. `factory.py check`
returns the code unchanged with a `busy:` line on stderr. The plugin keeps no model of your
resources: which exist, how they are locked and what conflicts with what stay your check's to know,
and the plugin learns only "busy, until". With `exit` unset, a check that exits 75 is a red gate
like any other, and so is a busy answer from a check that changed the change's files: a gate parks
only a tree the check left as it found it.

## The docs

The process's own docs live in `.sdlc/`, beside its config, so `docs/` is left to your project.

- **`docs.process`** (`.sdlc/SDLC.md`) holds your answers to the plugin's process guide
  (`guide/process.md`, which `config` names as `docs.process.guide`): the failure your process
  stops, what is always Tier 2 here, your gate, how a commit reaches your users. The guide holds
  the rest, the tiers and what each stage means, and is read in place from the installed plugin,
  so an update reaches you without a setup diff. Setup starts your file from `defaults/SDLC.md`.
- **`docs.review`** (`.sdlc/REVIEW.md`) holds what you add to the plugin's review guide
  (`guide/review.md`, `docs.review.guide`): the ways your code has failed. Without one,
  `/sdlc:ship` works through the guide alone and says so.
- **How the two are read.** Each file is cut into blocks at each heading and each `- **lead**`
  bullet. A block of yours with the same heading path, or lead, as one of the guide's stands in
  for it when it holds text of its own; any other is read after its parent's block in the guide;
  a heading with nothing under it only places what follows. To change something the guide says,
  copy its block into your file and edit it there.
- **A whole copy, from before 1.5.0.** A repo set up earlier has the whole guide copied into
  `.sdlc/SDLC.md` and `.sdlc/REVIEW.md`. From 1.5.0 every process and review doc is read as
  answers (`layout: answers`), after the guide, so a whole copy has the skills read each rule
  twice. Run `/sdlc:setup reset process` (and `review`): it shows the doc against the answers
  template, behind its one approval, and you carry over only what you changed. `drift` then notes
  only when the plugin's guide changed (`guide-changed`).
- **`docs.policy`** holds the invariants a design has to stay inside: `CLAUDE.md`, or `AGENTS.md`
  when the repo has no `CLAUDE.md`. Set it to name another file.
- **`docs.health`** (`.sdlc/HEALTH.md`) holds what each finding your scan can report
  means, and the response tier it usually gets. Off while absent; `/sdlc:setup` drafts it from
  `defaults/HEALTH.md` once `commands.scan` is set.
- **`docs.insights`** (`.sdlc/INSIGHTS.md`) holds your own synthesis questions for the
  retrospective's *Insights*, read after the plugin's `guide/insights.md` (`docs.insights.guide`),
  block by block: a pillar's `##` (Value, Speed, Quality, Autonomy, Cost, Simplicity, Tradeoffs)
  holding text replaces its question, one with nothing under it only places what follows, a `###`
  under a pillar's `##` adds a question on that pillar's figures, and any other `##` adds one on
  the Tradeoffs figures. A title asked twice is a problem, and the second is dropped. Off while
  absent; setup never copies or drifts it.
- A missing doc is reported, never silently replaced (except the review).

**Three commands, three questions.** `commands.check` is the gate `/sdlc:ship` runs on this diff:
is it correct, pass or fail. `commands.round_check`, when you set it beside `check`, is the factory
build round's gate in `check`'s place: a narrower check of what the round changed, run with the
round's changed paths in `SDLC_CHANGED` (one a line) and the merge base in `SDLC_FORK`, falling
back to `check` when a path holds a newline, the list passes 16 KB, or there is no merge base.
`commands.round_remote`, when you set it beside `round_check`, is that round check run somewhere
else, on CI say, and runs first wherever `round_check` would when it pays (below), told the
same: it holds one agent
slot of the machine's pool while it pushes and waits, not a gate's share, and its exit decides
the attempt, but for exit 75, which says it couldn't run. Then `round_check` runs here in the same
attempt, on a gate's share, waiting its turn as any gate does; the attempt's `Command:` and
`Exit:` are `round_check`'s, its time and wait the two runs' together, its output both. It is your
contract that `round_remote` checks what `round_check` does, and never exits 75 having judged the
build. They are read from the base branch alone, and ship and the hand gate still run `check`.
`factory.py check`, a builder's full run, tries `round_remote` first wherever a round gate would,
when it pays by `check`'s own time, holding no more than its session's agent slot, and on its exit 75 runs `check` here. A green
`factory.py check` with no code edited since (an edit in the change's own folder doesn't count)
stands for the round's gate, whichever of the two it would run, its attempt marked `From: check`,
and `Scope: round` when `round_remote` passed it; and a `check` on code that such a check or the
round's gate already passed runs nothing. A factory landing's gate runs
`check` too, but for a change alone on the base whose
round gate passed on the tree that lands, but for the register and its own folder (the base moved
by the register alone, no conflict resolved while stacking, no `[commands] build` due, and no path
outside the change folders untracked as the round ran, since a check reading `git ls-files`
never saw it): that gate is
reused and nothing runs, or, where the round ran `round_check` (or passed on `round_remote`),
`commands.land_rest` runs in
`check`'s place, told the same `SDLC_CHANGED` (checked by digest) and `SDLC_FORK`. `land_rest` is
your contract that `round_check` and `land_rest` together check what `check` does, on the same tree
and paths; without it a round check's gate is never reused. So nothing lands unless `check`, or
`round_check` and `land_rest`, passed on its tree as it lands. Every factory landing gate, a
reused one included, first scans the change folders it covers for a home path, a change cited by
its bare number and a term in the main checkout's `.sdlc/terms.local`, and every tracked file
the landing adds or changes outside them for a term, in the text its commit holds (a symlink's
target as git stores it) and in the working tree's, so a gate run where the terms aren't (a
remote one) can't push one, and is red on a hit, with nothing run (`Exit: leak`).
`commands.bisect_check`, when you set it beside `check`, narrows a factory landing train's
bisect: when the tip's `check` is red, each prefix below it that the reuse rules don't settle runs
it in `check`'s place, told the absolute path of the tip's red gate record
in `SDLC_RED_GATE` and the red attempt's number in `SDLC_RED_ATTEMPT`, its attempt marked
`Scope: bisect`. It is your contract to run what failed there, or all of `check` when it can't
tell. Read from the base branch alone, a bisect's pass settles only which change is at fault and
never lands one: the tip, and the new tip after an ejection, is gated by `check` (or the reuse
above). `commands.land_remote` and `commands.bisect_remote` are `check` and `bisect_check` run
somewhere else, as `round_remote` is `round_check`: where a landing's gate would run `check` in
full (no reuse, no `land_rest`, no bisect, no leak), `land_remote` runs first, and where a prefix
would run `bisect_check`, `bisect_remote` runs first, told the same red record; neither runs
anywhere else, nor `round_remote` at a landing. Each holds one agent slot at the landing's place
in line, and its exit decides, but for 75, on which its local command runs here in the same
attempt, on a gate's share. An attempt a remote decided says so, after its `Scope:` and
`Bisects:` lines and right before `Build:`, in a line of its own, `Remote: round_remote`,
`Remote: land_remote` or `Remote: bisect_remote`; a fallback's says none, and in its place
`Fallback: <why>`, the text after `The remote gate couldn't run: ` on the last such line your
remote printed (up to ` The gate to run here`), or `no reason printed`. A `land_remote` pass is
all of `check`, so the change lands `gate=full`. It is your contract that each checks what its
local command does, and never exits 75 having judged the build; with all three set, nothing runs
the whole of `check` on your own machine before a change lands, unless a remote can't run.
Each remote runs first only when it pays: not where the step's own history shows it short (575).
The factory keeps each local gate command's own seconds, by step and scope (a round
check, a landing's `check`, a bisect, `factory.py check`), in the machine history in the git
common dir, and each remote's overhead: its whole time by the factory's clock, less the seconds
its check took, which your remote command may print on a line of its own, `SDLC-REMOTE-CHECK:
<seconds>`, the last one counting, on a run that decided (never on 75). The line is optional:
without it the remote has no overhead figure and always runs first. Where a step's local time
(the 90th percentile of its last 20 runs) is under twice the remote's overhead (the median of its
last 20), the remote doesn't run: the local command runs here at once, on a gate's share, and the
attempt says `Weighed: <local key> <seconds>s here, <remote key> <seconds>s overhead, so here`,
after its other lines and where `Remote:` would stand, with a `why`; one the rule sent to the
remote says `…, so remote` before its `Remote:` line. With fewer than 5 of either figure, the
remote runs first, as it would without the rule. No key turns the rule off or sets its factor:
the remote keys are each step's switch.
Your remote may also warn you of something before it bites, such as its paid minutes running out,
on a line of its own, `SDLC-REMOTE-WARN: <text>`, the last one counting (602). It is a signal
alone: it never changes a gate's verdict, exit or record lines. The factory keeps its text, cut to
300 characters with control characters dropped, until a later run of a remote ends without one;
the gate's output names it as `remote_warning`, `factory.py check` says it on stderr, and
`sdlc.py status` shows it, with its age, under `■ Machine` as `⚠  [commands] <key> warns: <text>`.
It is printed as given, so put nothing in it you wouldn't commit: the line stays in the gate
record's tail.
`commands.build` is the slow
gate, run when a changed path matches `build_when`; a suite that pays for model calls goes in
`[cases]` instead (*Your own skills' cases*), which asks before each run. A factory landing
reuses its own earlier green build when a patch round's paths, amended in, are all that changed since and touch no
`build_when` or `[review] sensitive` path, on the same base with the same changes; `check` always
runs. `commands.scan` looks for drift across the
whole repo: `/sdlc:health` runs it,
and it produces findings rather than a pass or fail. A task of your own named `doctor` or `health`
is usually your scan; setup proposes it for `commands.scan`. It is unrelated to the plugin's
`sdlc.py readiness`, which only says whether the repo is set up for the plugin.

**`guide/`, `defaults/` and `templates/`.** A file in the plugin's `guide/` is read in place and
never copied: the process, review and insights guides. A file in `defaults/` is a doc `/sdlc:setup`
copies into your repo once; from then on it's yours, and the plugin only reads it. A file in
`templates/` is the shape of a file the plugin writes itself, each time it creates or rewrites one,
and a same-named file in `.sdlc/templates/` replaces it.

**AGENTS.md.** `AGENTS.md` is the instructions file other coding agents read, and Claude Code
reads it too when there's no `CLAUDE.md`. To give every agent and every Claude Code version the
same guide, keep it in `AGENTS.md` and make `CLAUDE.md` one line, `@AGENTS.md`; that's what
`/sdlc:setup` writes in a repo with neither. Then set `docs.policy = "AGENTS.md"`, since the
`CLAUDE.md` holds no invariants of its own.

**The guide passage.** Setup also drafts a short section into the guide, so a session (Claude
Code or another agent) knows changes here go through the process before it is asked for one. With
your process doc named by the path `docs.process` gives, it reads:

```markdown
## Changes go through sdlc

A change to this repo's code, config or tooling starts with `/sdlc:intent`, which sizes it and
opens it as a change. Only a Tier 0 change (a typo, a comment, formatting) goes without, and
`.sdlc/SDLC.md` has the tiers. Asked for work with no word about the process, offer `/sdlc:intent`
first, and go without it only when told to.
```

It goes in one file, the one that holds the guide: `docs.policy` when a session loads it, else
`AGENTS.md`, `CLAUDE.md` or `.claude/CLAUDE.md`, whichever first holds more than `@path` imports,
else the file an import-only one names, else the `AGENTS.md` setup creates. Never also in a
`CLAUDE.md` that only imports it. In a repo with no guide file it is a section of the new
`AGENTS.md`; in one with a guide it is a proposed addition, shown as a diff, which you accept,
reword or leave out. A guide has it when any line of `docs.policy`, `CLAUDE.md`,
`.claude/CLAUDE.md` or `AGENTS.md` names `/sdlc:intent`, in any words, or a line of a file one of
them only imports, read from that file's folder and never outside the repo; a guide that only
names the process doc's path doesn't count, and nor does a README in `docs.context`. `readiness`
reports it as its `passage` item: `ok` with the file that has it, `missing` with where setup would
put it, which keeps setup from `complete`, or `ok` when you said no. A no is written as
`docs.guide_passage = false` under `[docs]`, so neither a later setup nor an update offers it
again; a passage you reworded, still naming `/sdlc:intent`, is never proposed back. A repo set up
before the passage existed is offered it on its next `/sdlc:setup`, and `/sdlc:status` points there
once, with the setup line it shows after an update.

**`docs.context`** lists the docs that give a session its context; the default is `CLAUDE.md`,
`.claude/CLAUDE.md` and `AGENTS.md`. `/sdlc:ship` runs a review pass of its own over them, and
over any `CLAUDE.md` or `AGENTS.md` above a changed path, whatever review the repo has: does the
diff make one say something false, or add something a future session needs and couldn't find
quickly? And is that already said in another context doc or a docstring? Then it proposes a
pointer there, not the line again. A proposed edit is shown with the findings, approved with the
commit, and lands in it. `sdlc.py context` does the listing, and flags their lines naming a path
the diff deletes or renames.

**`docs.reviewed`** lists further docs the docs review reads for what a diff made false, beside
`docs.context`: a user guide, or a documentation site's source folder. An entry ending in `/`
names every file under it; any other is a glob. Unset, the docs review reads `docs.context`
alone. Both lists are read from the base branch's config, with any entries the checkout's adds, so
a change can't take its own docs out of review. The docs review is `sdlc:docs` at `/sdlc:ship` and the factory's
`reviewer-docs`, and it runs on a diff that touches a listed doc, a path one of them names, a path
with a `CLAUDE.md` or `AGENTS.md` above it, or any path outside `tests/`. With it running, ship's
own context pass leaves "does it now say something false?" to it.

## Templates: `.sdlc/templates/`

`intent.md`, `spec.md` and `plan.md` here replace the plugin's own (`templates/`), file by file,
and so does `direction.md`, the sections `/sdlc:retro` fills, whose `## Next major release` heading
an override keeps, since `release --check` reads it. The plugin's are generic. A repo's
own can add the sections its domain needs and prompts in its own words; keep the placeholders
(`NNN`, `SLUG`, `TITLE`, `YYYY-MM-DD`) and the frontmatter, which `sdlc.py` reads. Prompt lines
start with `<`: two or more left in a file, outside any code fence, is how `sdlc.py status` tells a
scaffold nobody has written from a real artifact. In `checks.md` a prompt inside the fence counts
too, since the fence is the check itself.

The intent's `## Adds or removes` asks what a change adds or patches, and whether removing or
changing something underneath would do it instead (`guide/process.md`, *What a change could remove
instead*). It is optional: nothing reads it, so an intent written before it, or an override
without it, reads as before. The spec's *Alternatives rejected* prompt weighs the same subtraction
whenever the intent names an addition.

`inbox.md` here replaces what `.sdlc/work/inbox.md` starts as, when `inbox-commit --from` or
`retro-commit --from` files the first entry in a repo with none (close, filing a change's held
entries, starts it with no template), and `notes.md` what a change's `notes.md` starts as, when a
skill or the factory first writes one. None has prompts: its note carries the rules. `checks.md` is
what a change's acceptance checks start as; its one example section's prompts make an untouched copy
a scaffold, which `sdlc.py vet` reports rather than runs. `findings.md` is the shape of the file
`/sdlc:ship` writes its review's findings into; an override keeps its `## F<n>. [rank] [pass] title`
headings and `Evidence:`, `Class:`, `Disposition:` and `Reason:` lines, which `sdlc.py` counts.

`changelog.md` here replaces the section `/sdlc:release` adds to `release.changelog`. Its
placeholders are `{{version}}`, `{{date}}` and `{{notes}}`, filled as plain text, so a brace in a
note is kept as written. An override must keep `{{version}}` and `{{notes}}`. Like `issue.md`, its
text is rendered as it stands, so it has no title or note.

`issue.md` here replaces the layout of the change's issue. Its placeholders are `{{title}}`,
`{{name}}`, `{{tier}}`, `{{stage}}`, `{{impact}}`, `{{branch}}`, `{{commit}}`, `{{depends_on}}`,
`{{updated}}`, `{{problem}}`, `{{outcome}}` and `{{artifacts}}`. The marker line that ties the
issue to its change is written above it by `sdlc.py`, so no template can lose it.

## After an update: refresh, reset, uninstall

The docs setup copies from the plugin's defaults are yours once copied, so updating the plugin
never touches them. Rerun `/sdlc:setup` after `claude plugin update`: it shows what the new version
changed under them, and drafts the changes you haven't made yourself, behind its one approval. On a
repo tracked on GitHub with `[git] land` unset, it also asks the landing question once, whether
changes land through pull requests, and on one with `land = "pr"` and `[git] direct` unset, the
`direct` question once, whether an admin may land directly and auto-merge be turned on (*Landing
through a pull request*, To switch), and on any repo whose guide doesn't have it and that never
said no, the guide passage once (*The docs*, The guide passage), so that repo's setup nudge shows
after an update even when the release changed nothing under its docs.

**Taking a release** is five steps, which `sdlc.py update` prints for this repo and
`/sdlc:update` runs the first of, behind one approval, from the main checkout:

1. `claude plugin marketplace update sdlc`, so the marketplace's copy knows the release;
2. `claude plugin update sdlc@sdlc --scope <scope>`, once for each install that applies to this
   repo and is older than the release (user scope, and this repo's project and local scope), then
   `claude plugin update sdlc-factory@sdlc --scope <scope>` for each of the factory's;
3. restart Claude Code: every running session keeps the copy it started with;
4. `/sdlc:setup`, which refreshes what the release changed under your docs;
5. setup commits what it wrote behind the same yes, through `sdlc.py setup-commit`, as
   `Refresh the sdlc setup for <plugin version>`, on the base branch and never pushed, or, where
   `[git] land` is `"pr"`, through a pull request of its own (*Landing through a pull request*,
   `[git] land`). A refused
   commit (the main checkout off the base branch, a path already staged) prints the line instead,
   `git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"`, from
   `readiness`'s `uncommitted` (the paths setup owns with uncommitted changes).

**How a release is noticed.** The plugin ships one hook, in `hooks/hooks.json`: the update
check, this one. No hook runs before a shell call: see *Output checks*, below. At a session's
`startup` it runs `sdlc.py update --hook`, which prints one line when a newer release is out,
`sdlc 1.11.0 is out (this session runs 1.10.0): /sdlc:update`, or, when this session is current
but an install here isn't, `sdlc 1.11.0 is out (sdlc-factory 1.10.0 at project scope):
/sdlc:update`. `sdlc.py status` repeats the line, read from the day's check alone. When there is
no release line, the hook prints setup's instead, the line `status` shows as `■ Setup`, when this
repo's setup has something to draft:
`sdlc setup: set up with 1.10.0, the plugin is 1.11.0  /sdlc:setup`. Never both: the release's
steps already end with `/sdlc:setup`. The check is one
`git ls-remote --tags --refs` on the running manifest's `repository` (the newest `vX.Y.Z` tag) and
one `claude plugin list --json`, at most once a day: the answer is cached in `sdlc-update.json` in
the repo's git common dir, shared by its worktrees and in no checkout. The hook never updates,
never blocks a session and exits 0 every time; it prints nothing offline (a failed check is cached
too, and retried the next day), without `claude` on PATH, outside a git repo, when the install here
is read from a folder, or when the plugin itself is a clone read in place, which is never told to
update and never checked. Other repos' project and local installs are listed in `update`'s
`elsewhere`, never updated from here. `update` is not in the read-only allowlist: it writes the
cache and reaches the network.

**Output checks.** A plain request is your consent to the step it names: a model that runs
`sdlc.py new` because you asked it to open a change, rather than through `/sdlc:intent`, does what
you asked. What it can skip is what the skill would have written, so the script checks what each
step publishes or commits, wherever it was written, and refuses before writing anything, each gap
on a line of its own naming the skill step that supplies it:

- **`sync`**, before any tracker is reached, with a tracker or without one, and **`ship`**, before
  it stamps or stages anything: the intent's `origin:` (`host` or `self`), its `serves:` when the
  repo has a product doc, a filled `## Problem` and `## Outcome`, a Tier 1's `## Approach`, and no
  line of the intent template's `<…>` prompts left in it outside a code fence. A Tier 2's
  `spec.md` once its stage owes one (from `design`), and always at ship: written, no template
  prompt line outside a fence, and at least one numbered requirement under `## Requirements`; its
  `plan.md` once its stage owes one (from `build`), and always at ship, written, for a change built
  by hand. A factory build's plan is its builder's choice, owed by no stage: once a builder session
  is recorded (`runs/builder.sessions`), a missing or unfilled plan is no gap, and `status` and the
  board leave an unfilled one out.
- **`close`**, the same at ship's bar, and each entry the change's `entries.md` holds, only before
  its merge: a rerun past the merge finishes, and a dropped change is never checked.
- **`inbox-commit`**, each entry it files or changes: a `[bug]`'s `Severity:` (one of the process
  doc's words), a `[nit]`'s `Theme:`, `Raised by:`, `Paths:`, `Cost:` and `Value:`, a valid
  `Priority:` and `Issue:`, an id used once, and a line of description. An older entry it doesn't
  touch never refuses.

For example: `⚠  042-keep-drafts/intent.md: serves: missing, and the repo has a product doc.
/sdlc:intent Step 1 — Interview (What it serves) supplies it.` A model that wrote the change
itself either fixes the field or asks you to start the skill named. `vet` reports the same gaps,
so `vet --strict` fails on them. Close's `measure` step records the stages a change ran outside
their skill (`new` outside `/sdlc:intent`, `mark-spec` outside a spec skill, `ship` and `close`
outside theirs or the factory's landing) as an `Sdlc-ByHand` trailer, and the retrospective
counts them and their escapes against skill-run ones. Setup can also write one Claude Code `ask`
rule on `sdlc.py new`, offered as its own question, default no: with it, Claude Code asks before
every change it opens, even inside `/sdlc:intent`.

**Setup refuses a stale session.** Its Step 0 runs `sdlc.py update --installed`, which compares
the running copy with the sdlc install that applies here at the most specific scope (`local`,
then `project`, then `user`), without the network. When the installed one is newer, setup says
`restart first: this session runs <running>, <installed> is installed` and drafts nothing. When it
can't tell (`restart_first: null`), setup goes on.

**`.sdlc/setup.json`** is setup's record, written by `sdlc.py record` each time setup writes, and
committed with the rest. It holds the plugin version, the config keys that version knew, a hash
of each block of each default behind one of your docs (`process`, `review`, `health`, `product`,
`project`), a hash of each plugin template, the files setup created, and whether it added the
`.claude/worktrees/` line to `.gitignore`. A block is a `##`, `###` or `####` section, or a
`- **lead**` bullet. Nothing else reads it, and `sdlc.py status` names it when it is missing or
won't read, or when it is older than the plugin and `drift` finds something setup would draft, or,
on a repo tracked on GitHub with `[git] land` unset, the landing question is still unasked, or,
with `land = "pr"` and `[git] direct` unset, the `direct` question (*Landing through a pull
request*, To switch), or no guide file has the guide passage and `docs.guide_passage` isn't
`false`: the same rule that makes `readiness` say `complete: false`. So after a release that
changed nothing under your setup, with both questions answered or the repo tracked locally, and
with the passage in a guide or declined, there is no nudge, and the record keeps the version setup
last wrote at: setup stops at `complete` and writes nothing.

**`sdlc.py setup-commit`** is how setup commits what it wrote, behind its one yes: one commit on
the base branch, in the main checkout, of exactly the paths that run wrote and `.sdlc/setup.json`,
never another path in the checkout, never pushed. It refuses, committing and staging nothing, from
a change's worktree, with no base branch or the main checkout off it, for a path that isn't
setup's (anything under `.sdlc/work/` included) or that holds staged changes, and when nothing
named changed. `setup-commit --check`, run before the question, writes nothing and names the
subject, any reason it would refuse, and each named path's edits already uncommitted, which the
question shows. Where the base branch's `[git] land` is `"pr"`, the same commit is made off the
checkout and proposed instead, and nothing is committed on the base branch here (*Landing through a
pull request*).

**`sdlc.py drift`** (read-only, JSON) compares each block of your doc with the default now and the
recorded hash, and sorts what it finds:

| Found | Means | Setup |
|---|---|---|
| `added`, `refreshed`, `removed` | the plugin changed a block you never touched | drafts it, in `refresh` |
| `conflict` | you both changed it | shows both, in `report`; you merge it |
| `differs` | no record to say who changed it (set up before the record existed) | shows both, in `report` |
| `own`, `edited`, `host-removed` | yours: written, reworded or taken out | leaves it |
| `current` | the same | nothing |
| `deprecated` | a factory key the base branch's `.sdlc/factory.toml` sets, still read until a later release | drafts removing its line, in `report` |

Whitespace alone is never drift. `breaking` is kept apart from all of that: what the plugin would
now misread. That is a config key a release retired (`RETIRED_KEYS` in `sdlc.py` names its
replacement, until the release that drops the note; after it, the key is reported as one the
plugin doesn't read), a template override lacking a heading, frontmatter key or placeholder the
script reads (`TEMPLATE_READS`), or a project or product doc it can't parse: an override of
`retro.md` needs its `## Scorecard` and `## Indicators` sections and `{{scorecard}}` and
`{{indicators}}`, or the next retrospective has no table to compare its scorecard and indicators
with. `report` also lists config
keys the plugin doesn't read, keys new since the record (with their default; this page says what
each does), and plugin templates that changed under one of your overrides.

**A factory key on its way out.** `drift` also reads the base branch's committed
`.sdlc/factory.toml`, never a change's own, for the top-level keys the factory is dropping or has
dropped (`FACTORY_KEYS` in `sdlc.py`; today `gate_jobs`, which the factory no longer reads, its
`REMOVED_KEYS`: `[machine] slots` replaces it). Each it sets
is one entry, `what: "factory"`, with its `line` and `text`, what replaces it (`now`), the release
that stops reading it (`until`) and a `fix`: in `report` as `deprecated` while the plugin still
reads it, in `breaking` from that release on. Run from a checkout on the base branch, the entry
carries `proposed`, the file less that one line with every other line as written, which setup
drafts behind its one question; from a change's worktree, or for a key that isn't a plain
`key = value` line before the first table, its `fix` says what to do instead. Once the line is
gone and not yet committed, `drift` reports nothing for it and `readiness`'s `uncommitted` names
`.sdlc/factory.toml`, but only while the file is the committed one less exactly such lines. A
repo with no `factory.toml`, or one setting none of the keys, sees nothing. The factory's own
warning (`factory.py config`) names the file, the base branch and the line too, or this
checkout's file when only it sets the key.

**`sdlc.py check` is now `sdlc.py vet`.** The command that checks each change folder against its
tier and stage was renamed with no alias: `sdlc.py check` is gone, and argparse refuses it. A
host's CI that runs `sdlc.py check --strict` must run `sdlc.py vet --strict` instead. The skills
call `vet`, so the read-only allow rule `Bash(uv run --quiet --script */scripts/sdlc.py vet *)` is
missing from a settings file written before: readiness reports it under `permissions.missing`, and
setup proposes it on its next run. The old `check` rule allows nothing that exists, and setup
leaves it. The factory's agent that weighs each round's findings is now the arbiter, and
`[models] verifier` is now `[models] arbiter`, with no shim: the old line is an unknown role,
warned about, and the arbiter runs on `[models] arbiter` or its default, `sonnet`.

**`/sdlc:setup reset <doc | template | all>`** puts the default back: a doc with its prompts
filled as a first setup fills them, after a diff of every block of yours it loses; a template
override by deleting it (`sdlc.py reset <name>`, which refuses any other path, and an override with
uncommitted edits).

**`/sdlc:uninstall`** removes what setup wrote: the committed files in `.sdlc/`, the plugin's
allow rules in `.claude/settings.json` (every other key and rule kept), and the
`.claude/worktrees/` line when the record says setup added it. It refuses while a change is open,
stands in a worktree, or is shipped and not closed, and while anything it would remove has
uncommitted edits, so history keeps everything it removes. It leaves `.sdlc/work/`, `AGENTS.md` and
`CLAUDE.md` (listing their lines that name the plugin, the passage's lines among them, *The guide
passage*, and the passage's lines in a guide they only import), the tracker's issues, tags and history, and commits nothing. A later setup numbers on from that history.

### Fitting the settings to your history: `/sdlc:setup tune`

The keys that make changes faster (`round_check` with `land_rest`, the `[review]` lists that decide
depth) help only where your changes spend their time. **`sdlc.py tune`** (read-only, JSON) sets each
config key beside what your history holds for it: the last 30 closed changes, across
retrospectives, and the last retrospective's report. It makes git reads alone: it runs none of your
commands, reaches no network, and never prints a change's own numbers.

- **`window`**: how many changes were read (`changes`, at most `of`), how many the factory built and
  how many were built by hand, and the first and last by name.
- **`keys`**: every key, with its `value` as resolved, its `default`, whether your file `set`s it,
  `guards_review` (changing it can change what a review or a gate checks) and its `figures`. A
  `note` appears in two cases: `commands.land_rest` while `round_check` is set and it isn't, since a
  round check's gate is then never reused at a landing; and `review.sensitive` while it is empty
  and the factory is enabled, since every run then reviews at full depth and a first entry gives
  each run that misses it the light one.
- **`overall`**: what no one key decides: lead time and its shares, what idle and ready time waited
  on, waits for the machine, red round gates, prompts, stops, and rework within a change.

A figure is measured, `{figure, value, n, of}`, `n` counting what it was taken over (`attempts`,
`changes`, `landings` or `rows`), or `{figure, value: null, n: 0, unmeasured}`, saying why: unknown,
never zero. Four are always unmeasured, since no record holds them: a builder's own check runs,
ship's own runs of `check` and `build`, and slot waits per command. A key with `figures: []` is one
this version has no figure for. `retro.evidence`, `retro.indicators` and `retro.test_times` run only
in a retrospective: `tune` shows the indicator rows its last report holds, each
`[name, unit, value]`, and no output of the other two. The factory's own settings,
`[machine] slots` among them, aren't in it.

With a config that won't parse, `tune` says why and exits 1.

**`/sdlc:setup tune`** reads that and proposes three kinds of change, each citing its figure and
`n`: a config edit that works on its own; a seed for a change to your code, which carries any key
that needs that code, so a gate is never pointed at a command that isn't there yet; and a gap in the
plugin, as a `/sdlc:bug` line for you to type. One that would make a review check less is marked
`lightens review:`, with what is no longer checked. Its one question names each path and each seed.
After a yes the seeds are committed first (`File <ids>`, by `inbox-commit`), then the config
(`Refresh the sdlc setup for <plugin version>`, by `setup-commit`): two commits, neither pushed.
With nothing worth changing it says so, asks nothing and writes nothing. A retrospective whose
figures argue against a setting's value names the key, its value and the figure, and ends its
report by pointing here, or, for a `.sdlc/factory.toml` value, to `/sdlc-factory:tune`; it never
proposes the value itself. `/sdlc-factory:tune` points here in turn for the core keys whose
figures shape a factory run.

## `.sdlc/work/` and worktrees

**The change folder** is `.sdlc/work/`, beside the rest of what the plugin keeps, so adopting it
adds no top-level folder. Its path is fixed. A repo set up before 1.4.0 has the old `work/` at
its root, which 1.5.0 no longer reads: move it once by hand, from the main checkout on the base
branch with no change open and, if you release, after `/sdlc:release`, as
`git mv work .sdlc/work` in a commit of its own (`Move work to .sdlc/work`). History isn't
rewritten, so release, retro and `bugs --introduced` read only `.sdlc/work/` from then on;
change numbers and register ids keep counting across the move, since they read history at both
names. Moving the folder again isn't supported.

`.sdlc/work/` is committed. A change's folder, `.sdlc/work/NNN-slug/`, lives on its own branch, in
its own worktree (`.claude/worktrees/NNN-slug`), so the session working on it writes its artifacts
where it works, and `/sdlc:ship` commits them with the code: the review reads the spec next to what
was built. The factory's spike on a seed keeps a throwaway checkout there too,
`.claude/worktrees/spike-<id>` on `sdlc-spike/<id>`, which no reader takes for a change and
numbering never counts.

**Beside `claude --worktree`** (697). Claude Code's `--worktree <name>` makes a worktree in the
same folder, on a branch `worktree-<name>` from the remote's default branch, and removes a clean
one when its session ends: a session's own scratch tree. Use it for work that isn't a change. A
change's worktree is the change's: numbered and branched as `NNN-slug` from `git.base`, set up by
`commands.worktree_setup`, kept across every session and agent that works on it until close or
drop removes it after your yes, and checked out elsewhere by `sdlc.py checkout`. `/sdlc:intent`
moves the session in with Claude Code's own `EnterWorktree`. Two things the plugin doesn't read:
`.worktreeinclude`, so say what it copies again in `worktree_setup`; and `cleanupPeriodDays`,
whose sweep of old worktrees Claude made may or may not reach a change's, which the docs don't
settle. So `new` and `checkout` lock a change's worktree (`git worktree lock`), with a reason that
names the change and says close or drop removes it, a lock the sweep never releases; `git worktree
list` shows it `locked`. Close and drop unlock only that lock as they remove the worktree, never
one you set, and lock it again when git refuses the removal. A lock that can't be set is said and
stops nothing. To remove a change's worktree by hand, run `git worktree unlock <path>` first; for
one whose folder is gone, unlock it before `git worktree prune`, which leaves a locked one listed.

`sdlc.py status` lists the open changes in every worktree, from any of them, and marks
one whose branch lacks commits `main` has (`behind main by N`). Since close only fast-forwards,
`/sdlc:ship` brings such a branch up to date before the gate runs (`sdlc.py base`): a
fast-forward that carries the uncommitted work, or a rebase of the branch's own commits from a
clean tree, reported with the command that undoes it. When that would conflict, ship resolves it
in the same run (`sdlc.py resolve`): the uncommitted work is set aside as a commit kept under
`refs/sdlc/aside/<branch>`, the branch rebases, the agent merges each conflicted file so both
sides survive, and the work comes back uncommitted on the new base. A tracked file the agent
edits beside the conflicted ones is staged with them as part of the resolution. The files
resolved, those included, are recorded in the change's `conflicts.md` and named in ship's question,
and `sdlc.py resolve <NNN> --abort` puts the worktree back until ship commits. Anything else `base`
refuses stops ship, untouched, for the person. A Tier 1 change that turns out to need a spec is
upgraded in place with `sdlc.py upgrade <NNN>`, from its own worktree, at `stage: plan` or `build`:
it sets `tier: 2` and `stage: plan` by editing those lines, scaffolds `spec.md` alone from your
template where it is missing (a `spec.md` or `plan.md` there already is kept), and refuses on the
base branch, at any other stage, or for a change already at Tier 2. It is one-way: there is no
downgrade. The factory runs it when the person's answer to a blocking decision starts `upgrade
to Tier 2` (`plugins/factory/README.md`). Once a change
lands, `/sdlc:close` takes its folder off `main` in a commit of its own, so `.sdlc/work/` never
fills up with finished changes: the change's commit keeps them in history. `.sdlc/work/inbox.md` is
committed too; a closed seed is deleted from it, history keeping that as well. A change's branch
never edits it, so no landing conflicts on it: what `/sdlc:ship` or the factory's landing files
(carried seeds, bugs, nits, a seed split off an issue) and each nit it retires (a `Retire <id>:
<reason>` line) is held in the change's own `.sdlc/work/NNN-slug/entries.md`, committed with it, and
`/sdlc:close` files those entries and deletes the seed the intent's `idea:` names, the bugs its
`fixes:` names and the retired nits in the change's `Close` commit, under the lock `inbox-commit`
takes. It makes those edits to the register the base branch has committed, so an entry another
session has written in the main checkout and not yet committed never lands in a `Close` commit: it
stays uncommitted, close's edits beside it, for that session's `inbox-commit` (or, where close's
edits can't be made beside it, left as it was, which close's report says under `register_left`).
Close checks the file before it merges, and refuses one it can't read. A held entry whose id the
register has given to another entry meanwhile is filed under the day's next free id however the
change lands, what the change's other held entries say of it following. Close's report names both
ids, and so does the `Close` commit wherever it is made once the id is final: a local close's, and
any with the register in a file. A rerun keeps that id, and files nothing twice. `ship` refuses
while the register has uncommitted edits, and `/sdlc:drop` while `entries.md` holds an entry,
which a drop would never file.
Every entry there is a seed, and its tag is its kind: `[idea]`, `[bug]` or `[nit]` (the
process doc's "Seeds, and the changes they become" says what each is, and the change types they grow
into). Any other tag reads as an idea, and `[seed]`, what ideas were tagged before they had their
own, does so for good. It was `.sdlc/work/ideas.md` before 1.2.0; since 1.4.0 that file, and a host
template `.sdlc/templates/ideas.md`, are not read at all. `sdlc.py config`'s `work.register` names
the inbox. No skill opens it: `sdlc.py entries` prints it, and `sdlc.py inbox-commit --from` files,
changes and retires what it holds (below). The findings `/sdlc:ship`, or the factory's landing,
approved unfixed are entries there too, tagged `[nit]`, each with `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by: NNN-slug (pass)`
lines under the process doc's rubric, offered by `/sdlc:intent` and `/sdlc:spec` to a change on
the same paths, retired by the ship whose diff fixes it, and counted by theme and age by
`/sdlc:retro`. A factory approver's undone note filed as a nit has a bare `Raised by: NNN-slug`,
with no pass, since the approver runs none, and the factory offers open nits to its own drafts on
the same paths too.
`sdlc.py nits` lists them (`--change NNN` or `--touching <path>…` to narrow), and `vet` reports
an entry it can't read.

**Bugs** are entries there too: something shipped and broken, tagged `[bug]`, with `Severity:`,
`Paths:` and, once someone confirms it, `Introduced by: NNN-slug` lines. The severity words are the
process doc's, from the `- **severity:**` bullet in its section headed `Bugs…`, most severe first
(`high` · `med` · `low` when it has none). `/sdlc:bug` files one, retires one that needs no fix
(`duplicate`, `not-a-bug`, `wontfix` or `cant-reproduce`) or retags one filed as the wrong kind, or,
given the path of a report `/sdlc-factory:review` wrote, files the proposed bugs the person picks
from it, each with its own id, behind one approval. A retired bug's `Sdlc-Retired:` trailer says
why. `/sdlc:idea` files, edits or retires an idea the same way, its reasons `duplicate`,
`superseded` or `declined`, written as a `Reason <id>:` line. `/sdlc:idea` also retires a nit, as
`duplicate`, `stale` or `wontfix`, written as a `Reason <id>:` line, but never one an open change
takes in (by id on its `Nits taken in:` line, or on a `Retire` line of its `entries.md`), which its
change's close retires. An entry an open change builds or fixes (its `idea:` or `fixes:` line) is
never retired this way.
`sdlc.py bugs` lists them (`--touching <path>…` to narrow), and `--introduced <path>…` names the
closed change that last touched each path, a candidate for `Introduced by:` and never written
without a person's word. `vet` reports a bug with no id, a severity outside the words, or an
`Introduced by:` that names no change, and `status` prints a `■ Bugs` line. A change that fixes one
names it on a `fixes: [<id>]` line in its intent (`/sdlc:intent <id>` writes it); `status` leaves
it out while the change is open, and `/sdlc:close` deletes it in the `Close` commit, with an
`Sdlc-Fixes:` trailer for it.

Either skill retires an entry straight away, with no other question, given
`--retire <id> <reason> [why]`: `/sdlc:idea --retire` for an idea or a nit, `/sdlc:bug --retire`
for a bug, each taking only its own kind's reasons. `/sdlc:bug --retag <id> <tag>` retags a bug as
an `idea`, or an idea as a `bug`, the same way, asking only for a new bug's severity; a nit is
never retagged. A bare id still asks whether to edit (or retag) or retire it.

**Grooming the register: `/sdlc:idea --groom`.** A seed is written against the code as it was the
day it was filed. `sdlc.py groom` prints, as JSON and writing nothing, each open entry's facts: what
it cites (its `Paths:` line, each backticked path, and each backticked `name()`), its baseline (the
newest of the last commit before the day in its id, the newest register commit filing or updating
it, and the last groom), the changes closed since that touched what it cites, the cited names their
diff changed, what the base branch no longer holds, the changes whose intent names it, and the open
change that takes it; beside them, `themeless`, `themes` with their counts, `unranked` and
`open_milestones`. `groom --group "<id> <id>"` adds the command that builds those seeds as one
change, as `status` words it. `/sdlc:idea --groom` has Explore agents check only the seeds that
moved, and proposes, behind one yes, keeping, rewording (an idea alone), retiring (with its kind's
reason) or retagging each (the retag is shown as its `/sdlc:bug --retag` command, never written),
and which seeds to build together, writing only an `After:` line where one must wait. It also
proposes a theme for every idea and bug with none, moved or not, and lists the seeds status puts
under *Needs a decision* that have no `Priority:` line, with their milestone, cost, value and age,
for the person to rank at `edit a row`; it never ranks one itself, and writes a `Priority:` line
only where the person gave it.
`inbox-commit --groomed` records it with its edits, or alone as an empty commit, from any checkout:
`Groom register` joins the subject and an `Sdlc-Groomed: open=<n> updated=<n> retired=<n>` trailer
the message, and it refuses to change an entry an open change takes, a nit, any line of a bug but
its `Theme:` and `Priority:` (`RERANK_KEYS`, as a retrospective's re-rank), or any entry's kind. With the register on GitHub issues, the groom is recorded instead in
`GROOM_RECORD`, `sdlc-groomed.json` in the git common dir, once every write is done; only that
clone reads it, and one that hasn't groomed counts from its oldest open seed.

`sdlc.py status` says **■ Groom due: <why>  /sdlc:idea --groom** once `[register]
groom_after_changes` changes (10 by default; 0 turns it off) have closed since the last groom, or,
with none yet, since the day of the oldest open seed, and an open seed no change takes cites a path
a landed change touched after its baseline, or a path or name the base branch no longer holds. It
reads history alone, never the seeds' text against the code, and is never a problem.

**Filing, changing and retiring an entry.** `sdlc.py entries [<id>…]` prints the main checkout's
entries exactly as written, all or those named, from any checkout, and exits 1 for an id that isn't
there. `sdlc.py inbox-commit --from <file>` makes the edits in one file and commits the inbox alone,
on the base branch in the main checkout, as one commit: `File <id>`, `Update <id>`, `Retire <id>`,
or a mix. It gives the same commit from a change's worktree, whose own copy of the inbox it never
touches and which gets the entry when it next comes up to date. An edit file holds, in this order:

```
Retire 2026-10-02-1: duplicate
Set 2026-10-03-1 Priority: high
Set 2026-10-03-2 Theme:
Update 2026-10-04-1

## [2026-10-04-1] [idea] The entry as it becomes

Its whole text.

## [2026-10-05-1] [idea] A new entry

Its whole text.
```

| Line or block | What it does |
|---|---|
| `Retire <id>: <reason>` | deletes the entry, for one of its kind's reasons |
| `Set <id> <key>: <value>` | puts one `Priority:`, `Theme:` or `Issue:` line in place of the entry's own, or adds it; with no value it removes a `Priority:` or `Theme:` line |
| `Update <id>`, with an entry of that id below | replaces the whole entry where it stands: an edit or a retag |
| an entry block with no `Update` line | files it, after the last one there |

An entry is copied as it stands, so what a skill's question showed is what is committed. The first
entry in a repo with no inbox starts it from the `inbox.md` template. Every refusal comes before
anything is written: an id filed twice, or one changed or retired that isn't there; an edit that
changes nothing; two operations on one id; a line that is none of these, or a `Retire`, `Set` or
`Update` line below the first entry, where it would be that entry's text; an entry that wouldn't
read back whole (a line starting with `#` or a key line given twice, outside a fence, or a fence
left open); what *Output checks* refuses; and a main checkout with anything uncommitted, the inbox
included. When git refuses the commit, the inbox is put back and the file stays for a rerun.

The filing skills write their file, after the yes, in the folder `sdlc.py config`'s `work.edits`
names: `.sdlc/reports/register/` in the main checkout, which git ignores, and where the file is
removed once its commit is made. Without `--from`, `inbox-commit` records an edit you made to the
inbox by hand, in the main checkout alone, an entry you deleted needing `--reason <id>=<reason>`;
from a change's worktree it refuses. `sdlc.py` reaches the inbox through one interface,
`register_of()`, whose backends are `scripts/register_file.py`, the file, and
`scripts/register_github.py`, GitHub issues (below). The factory's scripts read the file
themselves, or, with the register on GitHub issues, what `sdlc.py entries` prints; a train's
`drop_entries()` edits a checkout's copy of the file.

**The register on GitHub issues: `[register] backend`.** Set `backend = "issues"` under
`[register]` on the base branch, with `archive.target = "github"`, and the register is kept on
GitHub instead of in `.sdlc/work/inbox.md`, so filing a seed commits nothing and a teammate's filing
never conflicts with yours. Unset, or `"file"`, it is the file, as before. `"issues"` without the
GitHub tracker reads no entries, and every register write refuses, until one of the two is changed;
`config`'s `register` gives the `backend` and that `conflict`, and `vet` reports it.

| On GitHub | What it holds |
|---|---|
| An issue labelled `sdlc:idea` or `sdlc:bug` | one idea or bug: its first comment, opening `<!-- sdlc:entry:<id> -->`, is the entry, word for word. One the plugin opened has a body opening `<!-- sdlc:seed:<id> -->`, a summary never read back. An idea or a bug filed from an issue is held on that issue itself, labelled with its kind, and no second issue is opened: its seed's id is read from the entry, its body is never read, and once a change takes it, its filer's body is kept below `<!-- sdlc:filed -->` |
| An issue labelled `sdlc:nit`, titled `Nits: <theme>` | one theme's open nits, a comment each; the body opens `<!-- sdlc:nits:<theme> -->` and lists them |
| `theme:<theme>` and `priority:<word>` labels | mirrored from the entry's lines; the comment decides |
| A comment opening `<!-- sdlc:retired:<id> -->` or `<!-- sdlc:moved:<id> -->` | an entry retired, with why, or a nit moved to another theme's issue; read as no entry |
| A comment opening `<!-- sdlc:notes:<id> -->` | the seed's design notes, never part of the entry |
| A comment opening `<!-- sdlc:verdict -->` | triage's verdict on that issue, `Triaged: verdict=<word> ref=<ref>`, in place of the `Sdlc-Triaged:` trailer |

Only a comment by the repo's owner, a member or a collaborator is read, and one entry a comment: a
comment anyone else wrote, an entry past 20,000 characters, a second entry in one comment or an id
two comments hold are `vet` problems, never entries. `entries`, `inbox-commit`, `status`, the
board, ship, close, triage and the retrospective all read and write through it, and so do the
factory's readers. Filing an idea or a bug opens its issue; a nit goes on its theme's open issue,
opened if there is none. An idea or a bug whose `Issue:` line's first issue someone filed (open,
carrying none of the register's labels, `sdlc` or `landed`, and holding no entry) is held on that
issue itself instead: labelled first, then its entry posted, so no second issue is opened. An edit
edits the comment in place, and the labels follow; an idea or a bug left under another title or
kind has its issue's title and summary rewritten too, except on an issue someone filed or one a
change has taken, whose words are theirs. Retiring marks the comment retired, takes the seed label
off for `sdlc:retired`, and closes an idea's or a bug's issue (a theme's once it holds no nit).
Ids are still `YYYY-MM-DD-N`, the next one counted over every comment GitHub holds, a retired or
closed one's included; an id a teammate filed at the same moment is renamed to the next free
one, and the report's `renamed` says so. An idea's or a bug's own issue then carries the new id,
and its title follows the entry from then on; a rename stopped part way is finished by running
the same edit again, under the same new id. Close files and retires a change's entries on GitHub in
its `Close` step, which then holds no register path, and `/sdlc:intent <id>` (or the factory's
`open-seed`) passes `new --seed <id>`, so an idea's or a bug's own issue becomes the change's,
numbering it; a change dropped from one gives the issue back, open, as the seed.

Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending` and
then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A write
recorded as sent is skipped only when its issue shows it: the listing first, and the issue read
directly when the listing disagrees, as it does while GitHub's listing lags a write. So an edit
another clone or someone on GitHub made since is written over, a label taken off by hand is put
back, and notes or a verdict set back to earlier text are posted again. When that issue can't be
read, the write fails, saying which and why, and a rerun finishes it. With nothing in dispute, a
run's checks read no issue more. A value an edit replaced is no longer recorded as sent, so setting
an entry back to it writes it again. A move posts the entry on its new issue before it marks the old
comment moved, so a move stopped between the two and run again ends on one issue; an entry an
earlier stop left held twice with the same text is cleared by one retire. Each id close gives a held
entry in place of its own is recorded there too, before its first write, so a rerun files under that
id and `next-entry` never gives it again; a rerun on a clone without the record finds the entry by
its text.
A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers
that only show read GitHub again at most every five minutes, and the board never asks, showing the
copy as `status` last read it. An entry just written shows at once all the same: for five minutes
after a write, each reading reads the issues it touched directly, past a listing that lags, until
the listing shows each as it read; an issue that can't be read keeps what the listing said. Two
sessions updating the copy at once each keep the other's, under `sdlc-register.lock` beside it,
held only while the copy is saved, never while GitHub is asked, and of two readings the copy keeps
the one that asked GitHub later, whichever saves last. Offline,
`status` says how old the copy it shows is and why GitHub couldn't be reached, a write refuses,
writing nothing, and `next-entry` gives no id. The issues filed this way are the register's, never
intake's: triage passes over every one. When the base branch's `.sdlc/work/inbox.md` still holds
entries, `status` and `vet` say how many and the way on, a move: set `backend` back to `"file"`
there, then run `/sdlc:setup register`. They are never read as the register.

**Moving a register to GitHub issues: `/sdlc:setup register`.** A repo whose register is the file
moves it with one yes. The question's preview names the repo the issues go on and lists every
entry, where it goes and what is done with it, and says that each entry's text becomes a comment
there, readable by anyone who can see the repo. `sdlc.py register --to github` then files every
entry under its own id, so no `After:`, `Groups:`, `idea:`, `fixes:` or `entries.md` line changes,
and makes the move's one commit on the base branch, `Move the register to GitHub issues`: the
config's `[register] backend = "issues"`, its one line, and the file's removal, nothing else. The
file and the setting never disagree there, and history keeps the file as it was. A move stopped
part way commits nothing, and a rerun on the same yes files nothing twice. It refuses, before
filing anything, a tracker that isn't GitHub, a register already on issues, a main checkout that
isn't clean or on the base branch, an id GitHub holds with other text and an entry that wouldn't
read back; and it never renames an entry. Where the base branch's `[git] land` is `"pr"`, the
commit goes on a branch of its own, `sdlc-register-<hex7>`, through a pull request, and a later
`/sdlc:setup register` brings it in once merged. While it waits, an entry the base branch gains,
changes or loses is filed, updated or retired on GitHub after the question is asked again, and
the commit is made again on that base. A seed's design notes kept in
`.sdlc/reports/notes/<id>.md` stay local: the move posts none, and `entries --notes` reads that
file when the seed's issue holds no notes.

**Design notes, kept when an entry is filed.** An entry is short and committed; the discussion
behind it is neither. When there is more than the entry says, `/sdlc:idea` and `/sdlc:bug` draft
design notes with it: what was decided and turned down, and why, or the supervisor's own reading
where nothing was discussed, a line under the heading saying which. After a grilling, which
`/sdlc:idea` offers for an unclear idea nobody discussed, the notes keep three kinds of line
apart: each decision the person settled is the person's, each fact an Explore agent found is
marked as looked up, with its path, and each decision still open is marked open, its
recommendation never written as the person's. One only trying could settle opens its bullet with
`(needs a spike: <what would settle it>)`; one that decides whether the idea is worth filing at all
stops the grilling, and nothing is filed. The filing question shows them
whole, and after the yes the skill writes them as `<id>.notes.md` beside its edit file, which
`inbox-commit` moves to `.sdlc/reports/notes/<id>.md` in the main checkout, the folder `sdlc.py
config`'s `work.notes` names. They are never committed, and read by neither `status`, the board
nor the retrospective, so they stay on the machine that filed them. With the register on GitHub
issues they are posted instead, as a comment on the entry's issue that everyone who can read the
repo sees, and read from there; `sdlc.py entries --notes <id>` prints a seed's notes wherever they
are kept.

| When | The notes |
|---|---|
| Filing: `inbox-commit --notes <id>`, once for each entry with notes | after its commit, moves each from beside the edit file to its filed path, or posts it on the issue, and reports under `notes` its `path` (or `url`); a null one with its `why` where git wouldn't ignore it or GitHub refused it. With none beside the file, it makes the ignored folder and gives the `path` to write them to, as before. Refused for an id the commit doesn't file |
| Retiring an entry | removed once the `Retire` commit is made, named in `notes_removed`, or in `notes_failed` when the file couldn't be removed |
| `/sdlc-factory:spike <id>` ends with a yes | its findings appended as one `## From a spike, <day>` section, made into the ignored file when there was none; with the register on GitHub issues the spike is refused |
| `/sdlc:intent` takes the seed: `sdlc.py take-notes <NNN>` | the notes of every id on the change's `idea:` and `fixes:` lines move to `.sdlc/reports/notes.md` in the change's worktree, joined, after any already there; `/sdlc:spec` reads them |
| `/sdlc-factory:build <id>` takes it | copied into the seed folder's `notes.md`, added to there, and moved to the same place in the worktree by `open-seed`, which removes the filed ones; a no leaves them. A `(needs a spike: …)` line no `## From a spike` section after it answers stops `seed` before the folder: it writes nothing and offers `/sdlc-factory:spike <id>`, and `go on` or `--without-spike` builds without it. The build question names each spike's findings, and each mark left unanswered |
| The change is dropped | put back for each of its seeds the register still holds, which `drop --check` and `drop` name in `notes` |
| The change lands | any still filed for an entry its `Close` took out of the register are removed: `notes_removed`, `notes_failed`, never a failed close |

An edit or a retag leaves them as they are. `take-notes` refuses an id that names no single open
change, a shipped or dropped change and a checkout whose git doesn't ignore the path; rerun, it
changes no text.

**Where a change came from.** An intent may say on an `origin:` line where its finding came
from: `origin: host`, found using what the repo makes in another repo, or `origin: self`, found
working on this one, a retrospective, a review finding or a nit included. The line names a class,
never which repo. `/sdlc:intent` proposes it, from an entry's `Origin: host` line first, and names
it in its question; `vet` reports any other word, or more than one, and a missing line is
unknown, never a problem and never read as `self`. `/sdlc:close` writes it as an `Sdlc-Origin:`
trailer, and `sdlc.py retro` counts the window's changes by it (`origins`).

**Issues people file.** With `archive.target = "github"`, anyone can file an issue, and
`/sdlc:triage` reads the open ones that carry neither `sdlc` (a change's own) nor `triaged` nor
`landed`, nor, with the register on GitHub issues, a seed label, through `sdlc.py intake`. It
checks each against the code and the closed changes, and after one approval records each issue
once, in one of three ways:

- **An entry** carrying an `Issue: #12, #15` line: the issues it was filed from, the first the
  parent of the rest, so a duplicate follows the original. `vet` reports a value that isn't
  `#N` and an issue on two entries.
- **A change's `closes: [12]` line**, in its intent, for an issue an open change already covers,
  whatever its kind. `/sdlc:intent` copies an entry's `Issue:` numbers onto the new change's
  `closes:`. `vet` reports a value that isn't a bare number, the change's own number, and one
  issue on two open changes' lines. `sync` makes the change's issue the parent of each, and
  `/sdlc:ship` asks about each one before it lands: one the change didn't resolve comes off the line
  and becomes a new seed carrying its `Issue:` and a `Split from NNN-slug:` line. `/sdlc:close`
  closes the rest: a `Closes #N` line on the `Close` commit, or closed at once where no push would,
  and a failure listed under `archive.closes_errors`, never a refusal. A dropped change's issues
  lose their `triaged` label and parent and go back to triage.
- **A verdict that closes it now**, when nothing more will be done: `resolved` (naming the change
  or commit that did it), `wontfix`, `not-a-bug` or `duplicate`. `inbox-commit
  --triaged <N>=<verdict>[:<ref>] --why <N>=<reason>` records each as an `Sdlc-Triaged: #N
  verdict=… ref=…` trailer, on an empty `Triage #N` commit when nothing else changed, and retro
  counts them under `bugs.triaged`.

With the register on GitHub issues, an idea or a bug filed from an issue is held on that issue
itself, labelled with its kind, and no second issue is opened: `mark-triaged` tells it once that the
change taking it up will close it, with no `triaged` label and no parent, and the change `new
--seed` opens takes it as its own issue. What it files is the member's entry: the issue's body is
never read for it. Once a change takes it, the change's text goes above a `<!-- sdlc:filed -->` line
and the filer's body is kept below it, never retitled, `sync` and close rewriting only the text
above, and a dropped change gives the body back as filed. Such a change's own number is never on its
`closes:` line, and `preflight` names it as `filed`. The member's entry decides, its `Issue:` naming
its own issue, so a filer editing their body can't clear it; the body's `<!-- sdlc:filed -->` line
only adds to it. When the register can't be read, or the change takes a seed and its own issue isn't
open in it, as when its filer closed it, `preflight` reports `filed_unread` with the reason instead.
The factory's landing reads either as its `issue` signal, and the records ledger keeps the number:
when `open-seed` or autopilot opens the change, and for one opened by hand at `start` or its first
agent run, where `closes` says `filed`, or `filed_unread` because the issue isn't open, so the
signal never rests on an `idea:` line a branch could edit out later.

An issue that opens with `<!-- sdlc:host-bug:` was filed by `/sdlc:bug` in another repo (see
*Trackers*): `intake` flags it `from_host`, and the entry triage files from it carries
`Origin: host`.

An issue too thin to judge gets its author asked, by `sdlc.py needs-info`, and the `needs-info`
label; `intake` leaves it out until the author comments. Then `sdlc.py mark-triaged`, from the
main checkout, tells each open issue the repo records where it stands: one comment each, the
`triaged` label (but on an issue holding its own entry, above), and its parent (the entry's first
issue, or the change's issue), closing those a verdict closed. It reads only what is committed on the base branch and the open changes, so a run
that stops halfway is finished by the next. `/sdlc:close` reruns the marking once the change's
entries are on the base branch. An issue the marking labelled whose record went (an entry's
`Issue:` line removed by hand) goes back to triage, with a comment saying so, unless a commit
the base branch hasn't pushed closes it (every commit on it, with no remote-tracking ref): that
one is left for the push. `intake` lists as `dangling` an issue labelled `triaged` that nothing
records anymore, which includes one whose send-back failed, or that waits on that push, flagged
`waits_on_push` so triage leaves it be (null for each, with `dangling_unread`, when the unpushed
commits can't be read, and triage offers none). It also gives `pull_requests`, the counts of the
open pull requests no change owns (`■ Pull requests no change owns`), which triage reports and
gives no verdict on. `sdlc.py sync` marks a change's own `closes:` issues as soon as its intent names them, so a filer hears
the change took the issue on, and sends one that left the line back to triage, with a comment saying
so, unless another record holds it now.

**Your instructions.** With `sdlc-factory`'s supervisor ledger holding open lines, `sdlc.py status`
prints `■ Your instructions` after `■ Next up`, the ranked lines first, by rank: each line's id,
`#<rank>` when ranked, its name, or with none the person's words (each further line of the words,
every line under a name, indented beneath), what it names, an older line's condition and pointers,
each only when present, a clarified line's `clarified from:` words (the person's own, *A factory
run's words mid-run*), and its how-to-check words on a line of their own, a section of its own,
never under *Needs you* (`plugins/factory/README.md`, *Your instructions about the queue*).

**What comes next.** `sdlc.py status` ends with a `■ Next up` section: what to start once the open
changes are done, from the main checkout's `.sdlc/work/inbox.md` and direction doc. A
missing file adds nothing. Each entry's heading starts with its id, `## [2026-10-25-3] [idea]
Title`: the day it came in and a count, from `sdlc.py next-entry`, which counts every checkout's
register and every change's `entries.md`, and every commit that ever held either, so an id is never
handed out twice. A heading without its
count, a bare date, is not an entry. An `idea:`, `After:` or `Groups:` line names an
entry by its id, written bare, or by its title, quoted, and titles are read for good, since the
intents in history name seeds by them; `vet` reports an id used twice. Two optional forms in
`.sdlc/work/inbox.md` feed it: `[bug]` in place of `[idea]` marks something already broken, and an
`After: <id>, <id>` line in a seed's body makes it wait while any seed it names is still in the
register and not being built (a change at `stage: dropped` builds nothing). Once every seed it
names is taken by an open change, it can be opened, by `/sdlc-factory:build <id>` or
`/sdlc:intent <id>`, with those changes' numbers on its `depends_on:`, and the factory offers to
hold it until they land. `status --json` gives each idea's and bug's standing as `next_up.seeds`,
by id: its `state` (`ready`, `waiting` or `building`), the `change` taking it, each `After:` seed
with its `id`, `title`, whether it is still `open` and the `change` taking it, and `depends_on`,
those changes' numbers; beside it, `next_up.not_started` counts the open entries no seed draft
and no change holds, a waiting one included, and `next_up.in_progress` the rest, the numbers the
board's Seeds button and `status`'s `Not started` line show; and `next_up.drafts` gives each live
seed draft by its lead, the ids it still `holds` and each `gone` one with the change that took it,
or null for one that left the register, which the factory's seed path reads. An idea or a bug may also carry a
`Theme:` line, as every nit does, a `Priority: high|med|low` line (`vet` reports any other word,
and a `Priority:` on a nit, whose `Cost:` and `Value:` rank it), and an `Origin: host` line when it was found using the
plugin in another repo, never naming which; `/sdlc:intent` proposes it as the change's `origin:`.
Each line's command is the one that starts it: `/sdlc-factory:build <id>` when the factory is
enabled (`factory_enabled()`, the settings files alone), which opens and builds it behind one
question, else `/sdlc:intent <id>`; a seed neither can open names its fix instead, `/sdlc:setup`
while `.sdlc/work/`, or part of a change's folder, is ignored, and the entry to fix while its `Issue:` line isn't `#N`, and a nits
line stays `/sdlc:intent pay down the [<theme>] nits`. A seed another lead's draft folder holds
(under `.sdlc/reports/seeds/`, where `/sdlc-factory:build <id> …` drafts a group before the change
exists) names that draft, `held by seed <lead>'s draft`, never a command build would refuse, and
a draft's lead names build for the draft's whole group. A seed being built is never listed: one an
open change names on its `idea:` or `fixes:` line, which is all intent writes for it (the register
is never edited on the change's branch, so an inbox commit on the base branch never conflicts with
it), or one carrying the `[building]` tag older versions wrote. A change that has shipped holds its
seeds and nits the same way until its close takes them out of the register; a dropped one holds
none. `status` counts them, `status --all`
lists each with its change (or `tagged [building]`), and `sdlc.py bugs` and `sdlc.py nits` give each
entry a `building` key, the open change's folder name or null. `nits` also gives each a `taken_by`
key, the open change that takes it on a `Nits taken in:` line or a held `Retire` line, else null.
Candidates come in this order, each once, under the first rule it meets:

1. ideas and bugs marked `Priority: high`, bugs most severe first, then oldest (`priority high`);
2. `[bug]` entries, most severe first, then oldest;
3. each open milestone's first `Groups:` seed that is ready, in the doc's order;
4. a seed whose `After:` seeds have all left the register, the next in its series;
5. nits of cost `S`, one line per theme, oldest theme first;
6. every other ready idea, oldest first (`idea`);
7. ideas and bugs marked `Priority: low`, oldest first (`priority low`).

Status's first line under `■ Next up` says where the open entries have got to, `Not started: 3 ·
In progress: 2`: every idea, bug and nit no seed draft and no open change holds, a waiting one
included, then the rest, the same count as the board's Seeds button.
An entry with no `Priority:` line, or `med`, ranks as it would with none. The first five rules are
**Ready to build**, what a person or a review already weighed, and the last two **Needs a
decision**, the seeds no one has ranked, with its `Priority: low` ones counted; status prints them
under those two headers, ready first. Ten are shown across both, each with
its `[theme]`, then a count, and `status --all` lists every candidate, grouped by theme, with
`/sdlc:intent <id> <id> …` (or `/sdlc-factory:build <id> <id> …`, by the same rule) under a theme
holding two or more entries, one of them an idea or a bug: its ideas and bugs as ranked, then its
nits, leaving out any a draft holds and a nit an open change takes in. One change that takes them
all writes every idea's and bug's id on its `idea:` line, `idea: [2026-10-24-4, 2026-11-12-2]`, and
each nit's on its `Nits taken in:` line, and close takes each out of the register in the change's
`Close` commit (with the register on GitHub issues, it marks each taken in on its issue), not ship.
Several changes open from one run as a batch, its groups separated by `;`, each `<id> … as <slug>
tier <1|2>`, with `after <slug>` for one that waits on another group and `— <words>` for the
person's own: `/sdlc:intent 2026-10-24-4 2026-11-12-2 as keep-drafts tier 1; 2026-11-14-1 as
reopen-drafts tier 2 after keep-drafts`. `sdlc.py groups`, which writes nothing, reads the groups
against the register and the open changes, refuses an unknown or taken id, a shared slug, an
`after` naming no group and a cycle, and gives the creation order; intent drafts every change,
asks one question for all, and creates them in that order, each `depends_on:` the number `new`
gave the change it waits on. The session stays where it started, and the same command run again
after a stop makes only what it didn't.
Below
them, `Themes:` counts each theme's open entries by kind (nits of every cost included), the theme
with the best-ranked line first and `(no theme)` last, then how many seeds wait on an `After:`,
which `status --all` names, each `<id> <title> — waits on <ids>`.
An open milestone whose grouped changes and seeds are all closed says so, for `/sdlc:retro` to
settle, and an `After:` line that can never be met (it names nothing, or seeds that wait on each
other) is a `⚠`, never a `vet` problem.

Each open change's line ends with when it was last touched: its branch's own last commit, or the
newest file its worktree has changed. One untouched for a day is `quiet`, and `/sdlc:status`
gives an open change as a step only once it is, or once the change is ready to land, needs the
person or has stalled: any other touched since has a session on it. A
factory run its supervisor stopped (`runs/stopped.md`, at `stage: build`) reads `stopped` in place
of `quiet`, with each problem on a `⚠` line and the step that moves it on, ship it by hand or rerun
`/sdlc-factory:build NNN`, on a `→` line under its title; once a role's reply has used its mend and
its fresh session too, the only step is `/sdlc:ship NNN`. A `mend` or `reask` stop its supervisor
is answering (`agent --task mend` or `--task reask` has recorded it in `runs/step.md` as a mend)
reads `mending` instead, with no `⚠` lines and, for either, `→ the factory is mending the <role>:
wait for it`, and stays off Needs you until the agent replies or runs past its 3-hour timeout. A
run whose builder is acting on your answer (`agent --task decided` or `--task direct`, while its
session runs) reads `answering`, with `→ the factory's builder is acting on your answer to D<n>:
wait for it` (`on your direction` for a direction), and the board shows the builder's step
running, labelled `decided D<n>` or `directed`. A
factory run parked on a host resource (`runs/parked.md`, the factory's `[park]`, above) stays under
Building with a `⏸ parked on
<resource>, held by <holder>;` line and, under it, its next retry and its deadline. A gate parked
because its own wait for the machine ran out says so apart, `⏸ waited past the limit for the
machine: slots;` (or `memory;`), the same on the board's card. An agent step that finds the
machine short of memory because of a process outside the factory parks the same way and says
`memory held outside the factory`, with the retry and deadline.

`status` groups the open changes by the board's columns (below), in its order, by the same rule
(`column()` in `sdlc.py`, which the board calls): `■ Planned`, `■ Designing`, `■ Building`, `■
Ready` and `■ Landing`, each with its count, and one with nothing under it printed alone. `Landing`
lists each shipped or dropped change waiting on close, a stopped rebase's included, on a `→
/sdlc:close NNN` line, but `→ /sdlc-factory:land NNN` for one a stopped train put back (its
landing commit on its branch, no `Close` commit for it on the base), which lands again through the
train's gate, and a factory landing in flight on its change's line. One whose `Close` is on the
base branch while its worktree stands, its close stopped part way, says `landed on <base>, its close
unfinished: /sdlc:close NNN finishes it`, and `status --json` marks it `unfinished: true` in its
`ready` list (`change`, `kind`, `unfinished`), each change waiting on close (792). A shipped
change with a pull request recorded says what it waits on instead, with its next step and its URL
(*Landing through a pull request*). While a patch round runs on a
put-back change, its line is the wait instead, `→ the factory is patching it, in patch round <k>:
wait for it, or /sdlc-factory:build NNN if its session ended`, with no mark to rebase, under
Building, unless its landing is under way, when it stays under Landing; once the round is done it
is under Ready, naming the landing again, and once it stopped under Needs you, naming the round
and why. The board's next step says the same, and waits for a patch round at `test` too.

`■ Factory: enabled`, on `status`'s second line, says the factory is enabled for this repo
(`enabledPlugins` in Claude Code's settings files, as `config`'s `factory.enabled` reads them):
`/sdlc:status` then reads its side file `factory.md`, and adds to its report when to land and what
overlaps. Without it nothing is printed, and the skill reads nothing more.

`■ Train`, after those states and printed only while a factory's landing train is under way, lists
its changes in the train's order, each `landed` (`landed, its close unfinished` while its worktree
stands, and the land command then names it first), `put back` or at its own landing step (`at gate`,
`at wait: stack on 012-sort-drafts`, `stopped at review`; `no step recorded` before its first), then
`its loop is running`, or `no loop runs it: /sdlc-factory:land NNN`, for the first change still to
land. `status --json` gives the same as `train`: `changes` (`change`, `state`, `step`, `after`,
`waits`, and `unfinished` on a landed one), `running` and `command`, or null with no train, or one
whose state won't read.

`■ On the remote`, after that and printed only when it holds a change or a reason below, lists each
change whose branch is on the remote with no checkout here and no `Close` or `Drop` on the base
branch, and whose number no other change here or on the base branch holds, as `NNN-slug →
sdlc.py checkout NNN`. It reads what was last fetched and never fetches, so a
branch pushed since shows after a `git fetch`. Where `[git] land = "pr"`, a branch whose pull request
is open also has what GitHub says of it and its link, `NNN-slug  approved by 1, checks passing →
sdlc.py checkout NNN  <link>`, one never fetched included, but none whose change has a folder here.
The board shows those with a pull request, a card each with its title, in a section of its own under
the flow, `On the remote`. None is counted as open work here, in either place. When the list of pull
requests couldn't be read, isn't read yet or was cut at the newest 100, the section says so, so a
missing one is never taken for none (*Landing through a pull request* says how often it is read).

`■ Pull requests no change owns`, right after it and printed only where `[git] land = "pr"` and it
lists or counts one, holds each open pull request into the base branch that no change owns: a
dependency bot's, an outside contributor's from a fork, or a teammate's that didn't start as a
change. One is owned when it is the repo's own, never a fork's, on the branch of a change with a
folder here or of a teammate's change On the remote lists, `sdlc-release` or a record's branch (a
retrospective's, setup's or the register's), and is never listed. A branch only named like a
change, its change closed or dropped, or its number another change's here or on the base branch
(`120-hotfix` beside `120-sort-drafts`), is listed. Each line is `#N  <title>  <author>[ (bot)| (fork)]  <what GitHub says> → <step>  <link>`,
the title cut to 60 characters and the author to 40, each on one line with anything unprintable
dropped, and no branch named. The step is by who wrote it and what stops it, and the person's
are listed first. One that conflicts, has changes requested or has checks failing is the
person's only when a bot wrote it (`fix or close it on GitHub`); a fork's or anyone else's then
`waits on its author`. Otherwise a bot's and a fork's are the person's: `/sdlc:review-pr N` until
it is approved, then `merge it on GitHub` with auto-merge off, or `update its branch on GitHub`
when it is behind. The person's own from a fork `waits on review` until it is approved, since
review-pr refuses it; the login is the one `gh` keeps on this machine, read with no request to
GitHub, and with a token in the environment, no login kept or a read that fails it is unknown,
and the fork's is given the step above. Anyone else's in the repo, the person's own included, is information alone:
`waits on review`, `waits on its author to merge it` or `waits on its author`. One that needs
nobody yet, a draft, one whose checks are running or one merging
itself, is counted in a last line, `3 more need nobody yet: 1 merging itself, 1 with checks running,
1 draft`. The board shows the same in a section of its own after On the remote, never as a
change's card, and `sdlc.py intake` gives the counts as `pull_requests`, which `/sdlc:triage`
reports. All three read the one listing, so GitHub is asked no more often, and why some may be
missing is On the remote's note alone.

`■ Stalled`, just above Needs you and printed only when it holds a change, lists each factory
change at `build` left idle at a step only its supervisor takes: its line, and under it `stalled at
<step> for 25 minutes: /sdlc-factory:build NNN`, how long it has sat (in hours past the hour,
days past the day) and the command that reads the run again and takes
the step. A change is stalled when the last factory command to end on it (`runs/owed.md`, which
each `agent`, `gate`, `check`, `precheck`, `tell`, `move`, `amend`, `rewrite`, `upgrade`,
`restart`, `park` and `verdicts --record` writes as it ends) named a step that is the supervisor's (never a decision,
a written spec awaiting its yes, a park, or a stop already recorded for the person), no `agent`,
`gate`, `check` or `precheck` holds its busy lock in the git common dir, and more than ten minutes
have passed since that record. A READY decision never handed back is stalled at `handback`. A run
that ended before it left its first record is stalled too, at the step `runs/step.md` names, else at
`build`, once nothing has touched the change for more than ten minutes, nothing holds its busy lock
and it recorded no stop or park. A live
step is never stalled: what can't be told (no git common dir, or no last touch) is left under
Building. A change
autopilot opened is its loop's while that loop runs, and never stalled then. `status --json` gives
every open change, under `changes`, its `change`, `stage` and `stalled`: an object (`step`,
`round`, `since`, `by`, null for a run with no record, `command`) or null. `status` reads the record and tries the locks
read-only, writing nothing and running no `factory.py`.

`status` ends with `■ Needs you`, which on the board leads the attention band at the top of the
page: each change waiting on the person, its
line, and under it a `needs you:` line saying what it waits for, or `nothing` when none is. Each
open deploy its close isn't running comes first, a line of its own and not a change, in close's
words for it (`land_deploy`, in *Configuration*), a stopped or waiting one followed by its kept
lines, and
counts in the section's total; one still running is under Landing instead. The
texts are the board's (below), read by the same rules: `fix:` and
each problem, at any stage; at `build`, a stop's way on in plain words (`stopped: fix its cause and
rerun`, `stopped: rerun to ask an agent again` for a mend whose reply still has to be read,
`stopped: rerun to ask an agent afresh` once that mend is used, the rerun whose yes starts one
fresh paid session of the role, `stopped: ship it by hand` once that is used too, `stopped:
review an agent's commit`, or `stopped:
read runs/stopped.md` for a record that won't read, `stopped: free what it waits on and rerun`
for a park past its deadline, and `stopped: mending the <role> since HH:MM with no reply: rerun
/sdlc-factory:build NNN if no session runs it` for a mend or a reask past the agent's timeout),
`parked past its deadline: free <resource>` for a park past its
deadline that no stop has recorded yet, and `decide D<n>` for each unticked blocking decision; for
an ESCALATE at `test`, `decide D<n>`, `confirm N defaults`, `reconsider the
approach` (its `decision.md` holds that section, until the person answers the blocking line it is
filed as, `(approver round <R>, blocking): reconsider the approach — <the section's first
sentence>`, `restart` or `keep as built`; answered `restart`, the change needs `restart it:
/sdlc-factory:build NNN`, which sends it back for another build from its spec, never a patch
round), `decide D<n>` for each `look` the approver escalated for (`- ESCALATED: look: <what to
look at> — <why>`, its risk under it, `  - RISK: <critical|high|medium|low>: <what breaks if it
is wrong>`, filed in the ledger as `(approver round <R>, look)` with that `RISK` line, its decide
question quoting the target before ` — ` and its risk, and offering `accept as built`, recorded
`accepted as built`, `file it`, recorded `file as seed: <title>` or `file as bug: <severity>:
<path>[, <path>…]: <title>`, which the landing holds in the change's `entries.md` for close to
file, or `fix it`, recorded `fix: <words>`, which a patch round builds; a look answered `seen`
before these choices still reads as answered),
`gate it green` while a `gate` reason (`- ESCALATED: gate: <why>`) has no green hand gate on the
change as it stands (below), and, with no such reason, no decision line at all in its ledger and
not every `D<n>` its `- ESCALATED: D<n>:` reasons name answered (ticked, `→ decided:`),
`read the escalation` (a default the approver settled, `→ settled by the approver:`, is no decision
line here and never counted as an answer, nor as a default to confirm), the line ending with
`/sdlc-factory:decide NNN`, where the person answers them one at a time, while it holds a
decision, a default or a look; `landing stopped at <step>` for a factory landing that stopped
(`runs/land-step.md`), at `test` before its commit or on a shipped change, whose Landing card says
so too, and `landing stopped at begin: <why>: <the way on>` for one a train's begin left out;
and `approve its spec` for a Tier 2 at `plan` whose `spec.md` is written but whose stage never
moved. An open finding is never among them: it asks nothing, so a change
whose only open lines are findings is where its work puts it, and the landing lists each for its
yes (below, *A factory run's words mid-run*). `status` reads the board's reading of a landing (`runs/land-step.md`,
whether it is in flight and whether its record reads), but no more, so a problem only the board
finds (a reply that isn't a review, a findings file that won't read) is on the board alone, and
that change is under its stage's state in `status`.

**The board.** `/sdlc:dashboard` runs `sdlc.py board [--port N]` (5170 unless named), which serves
the same open changes as a live page on `127.0.0.1` until it is stopped, in columns that name the
state of the work, the same for a change built by hand or by the factory: **Planned** (an intent,
nothing built), **Designing** (a Tier 2's spec, a factory change at `stage: plan` included while
its spec-writer runs or its draft waits for the yes, its `stage:` untouched), **Building** (code
being written, by hand or in the factory's rounds, or a patch round opened since a stopped landing
or since a train put the change back), **Ready** (built and checked, waiting for its landing: a
factory change the approver called READY or whose escalation is answered, one whose patch round
opened since a stopped or put-back landing is done, or a change built by hand whose review is
written or whose gate is green), **Landing** (being shipped by hand, or
committed and on its way to the base branch: shipped or dropped and waiting on close, or a factory
landing or train in flight), **Stalled** (a factory change at `build` idle more than ten minutes at
a step its supervisor owes, with nothing running on it, its card's row naming the step and its
drawer `/sdlc-factory:build NNN`, by the rule `■ Stalled` reads, above), and **Needs you** for one with a
file that won't read, at any stage, or
whatever else it needs from the person (the texts `/sdlc:status`'s `■ Needs you` gives, above): a
run that stopped or a blocking decision at `build`, an ESCALATE at `test` while its ledger holds an
unticked line, a look is undecided, its reconsider line unanswered or answered `restart`, a gate
reason isn't green, or it holds no decision at all,
a landing that stopped, before its commit or after, until a patch round opened since it answers it
(a stop counts the rounds before it, on its record's `PATCH-ROUNDS:` line, so a round numbered
above that came after it; one from before that line stays under Needs you), a patch round that
stopped since, named with why, and a written spec waiting on its approval. A landing in flight is
under Landing whatever its patch rounds say, a train's own round on it included.
An open finding moves no card: a READY change holding one is in Ready, its card's `open finding`
line counting it, and the landing lists it.
A card that waits on the person (under Needs you, Stalled or Ready) says so in one action row
under its title, and no card shows one while the factory or a session works on it. A stopped
landing's row lasts only until a patch round opened after it: while that round runs the card is
under Building, with no row. The row is a state
icon, the words, left-aligned and wrapping, and an approval-path badge at its right end, in the
colour of the card's stripe, its hover one sentence on why. Its states, the first that holds:
a stopped landing (`Landing stopped at gate · fix it, then land again`, or, while a patch round it
can't be told came after runs on it, `Landing stopped at gate · patch round 1 is fixing it,
wait`), a patch round done since a stopped or put-back landing (`Fixed in patch round 1 · land
it`, its next step `/sdlc-factory:land NNN`), an open escalation
(`Escalated · answer D2, D3`, with its other needs), answers not built (`Answers not built · build
it first`), an answered escalation (`Escalated, answered · land it`), an approved READY (`Approved ·
land it`), a stall (`Stalled at arbitrate for 25 minutes`), a Ready built by hand (`Ready · ship
it`), and any other need in `/sdlc:status`'s own words, a card's problems counted as one (`fix its
2 problems`); a need the row's words leave out is counted (`· 1 more`). The badge is a straight
arrow for a factory run's READY with nothing escalated and every answer built (defaults carried to
the landing's yes still count), a detour arrow for an escalation, open or answered, or answers not
built, and none on a stopped landing or a change built by hand. `board.py` decides the row once a
card (`yours` on `/state.json`, which `status --json` never carries), and the card and its drawer
both read it. A click on the row opens the drawer at its Yours section: the row's needs in full,
each pending decision, each answer not built, the problems that put the card there (a file that
won't read, a stop's, a stopped landing's), each in the record's words, a long command cut to its
first words, whole on hover, and the command to run next, the step `/sdlc:status` names, with a
copy button.
Needs you and Stalled lead the page at every width, as its attention band, above a
`Workflow · N in flow` divider and the five columns of the flow: one section headed `Needs you 2 ·
Stalled 1`, holding the deploys waiting on the person, then Needs you cards, then Stalled cards, and only that heading,
quiet, while both are 0. An empty column of the flow shows an empty-card icon, no sentence. A
card's column is said by its left stripe alone (red under Needs you, the stall colour under
Stalled, the accent in Ready, the gate's in Landing). The header holds, in order, a Seeds button
counting the seeds not started (below), the repo with its open changes (`12 open`) and the
live status line, a link per state, each with its count, that jumps to its column (both Needs you
and Stalled to the band), and two switches. The collapse switch folds every card to its top row,
its title, its action row and one line: a pill (its live step, else its first badge), then its
run's clock and cost. A
card's own chevron, beside it, opens or folds that card alone until the switch next changes. Cards
start expanded. The theme switch picks light or dark, which otherwise follows the system. The
browser keeps both choices (`localStorage`), the collapse switch's for each repo.
An escalation whose every reason is cleared (each ledger line ticked, each look decided in
`/sdlc-factory:decide`, each gate reason by a current green hand gate) moves to Ready, its row
`Escalated, answered · land it`, its `decision.md` never rewritten: the landing still asks, and shows how
each reason was cleared; an open `- [ ]` line the ledger can't read is a problem, so it never
counts as an answer. The stage is the only mark that the person has answered a stop or a blocking
decision, so a change they shipped, dropped or put back to `build` leaves Needs you for the column
that answer leads to, whatever the run's files still say; one sent back to the factory keeps its old
decision as `decision-<n>.md`, a file of its folder, and is in Building again. A change built by
hand moves on from its `stage:` line by what it has touched: to Building once its branch or worktree
changes a path outside `.sdlc/work/`, to Ready once ship's review has written its `findings.md` or
its gate run by hand is green on the build as it stands (below), never while that record is current
and red, with a `gate green` or `gate red` badge while it is current, and beside it what the gate
ran and how it ended, from the record: its command, the last line of its output holding a test
runner's count (on red with none, its last line), and its exit, as `./check.sh: 3309 passed, exit
0`. A card with acceptance checks says how many (`acceptance: 2`), and once the factory has run them
(its build's `precheck` or its landing), how its last run went (`acceptance: 2, passed`); a held
`precheck`, which ran nothing, has no verdict, so the card shows the count alone.
A change `/sdlc:ship` is working on sits under Landing, its card saying `shipping: <step>`
(`rebase`, `gate` or `review`), and moves to Needs you only while ship's question is open
(`asking`, its need `answer ship's question`); `/sdlc:status` places it and names the step alike.
Ship's own script steps write the marker with `--shipping`, as `sdlc-ship.<NNN-slug>.json` in the
git common dir, never in a checkout; `ship` removes it, and one an interrupted ship left stops
counting after three hours.
A change whose worktree is stopped mid-rebase (by `resolve`, or a landing) keeps its card, shipped
or not, with a
`rebasing` badge, its branch read from the rebase's own record, and `sdlc.py resolve`'s
`--continue` or `--abort` as its next step, saying that `--abort` keeps the resolved work under
`refs/sdlc/end/<branch>`; a factory landing whose agent is resolving the conflict says so, its
next step to wait for it, or `/sdlc-factory:land NNN` if its session ended. A card with a file
that won't read names that as its next step, at any
stage. Its next step follows what it needs: a decision still to make (`decide D<n>`) is
named first, before the problem a card also has; on an escalation at `test`, a decision or
default to confirm makes it `/sdlc-factory:decide NNN for D2 and 1 default`, then `/sdlc:ship`; a
blocking decision at `build` names the session running `/sdlc-factory:build NNN`, which asks it
again when rerun. A stop record that won't read is a stop, its next step `read runs/stopped.md`, on
the board as in `/sdlc:status`.
Each card gives the change's
size, open questions, undone notes, findings, and how far behind `main` it is. Its size is a line
of icons, each spelled out on hover and to a screen reader: its tier
(`T2`), its requirements (a Tier 2's numbered in a filled `spec.md`, a Tier 1's top-level
`## Outcome` bullets), and on a factory run its review depth (`runs/step.md`'s `DEPTH:`) and its
builder's model (the newest builder row of `runs/session-start.jsonl`, else of `runs/costs.jsonl`,
its effort on hover), a part not known yet reading `–`. Its foot says when it was opened (`opened
3d`, from the intent's `opened:` stamp, else its `created:` date), and, on a factory run, its run's
clock (`run 2h 14m`: from its first agent session to the approver's decision before its landing,
or to now while it runs), while it lands how long its landing has taken (`landing <dur>`, such
as `landing 1h 30m`: from its first landing step, in `runs/land-times.jsonl`, else the step under
way, to now, stops and restarts included), and what its agents cost (`$4.12`, the API-equivalent
figure and the minutes on hover, which say a landing's sessions are in it), then `quiet 2d` once
nothing has touched it for as long as `/sdlc:status` calls a change quiet (`quiet` alone if
nothing ever has). A change the factory ran on (its folder holds `runs/`) adds its rounds as one
block of rows, each build round `B<n>`, then each patch round `P<k>`, then each landing round
`L<n>`, each step's state said in its words (`✓`, `✗`, `now:`, `stopped:`, or nothing for a step
still to come), and a `→ now: <step>` line under them. A finished row draws only the steps that
ran: a build round's build (with its report), its gate always (`✓ gate` on a vouched pass,
`✗ gate` on a vouched fail, `gate –` with no vouched record), `reviews <n>` with a reply (each
reviewer's verdict on hover), `arbitrate` with the arbiter's record, and `✓ rework` when a later
round exists; a landing round's gate, reviews and arbitrate each only on its record, and no row
at all with none. The round under way keeps the track's own steps, its live one marked and those
still to come (`reviews <k>/<n>`, and `reviews <k>/<n>, builder skipped <reviewers>` when the
run's builder left reviewers out of its light panel, each skip's reason on hover), but ticks
`arbitrate` only on its arbiter's record and `rework` only on a later round's builder report, and
draws neither without it. A failed gate reads `✗ gate` in orange with no tick, on build, patch
and landing rows, its hover and label saying it failed (a landing gate's, that it ran on the
stack, never which change caused it), and `✗ gate, then P<k>` once a done patch round opened for
that red, at its last attempt, answered it. A round that sent work back keeps its `✓` and says
why in words, in orange: `reviews <n> · <k> asked for changes`, `arbiter kept <k>`; a clean round
stays green. A patch round's row draws build with its report, gate with a vouched record,
`reviews <n>` with a reply, else `no review`, muted, on a done round with none, and its end always,
`✓ done`, `stopped` or `set aside`, its why on hover; a running one keeps its steps still to
come. A stopped round is red only while it is the newest and the card needs the person, and
orange, still `stopped`, otherwise. While the newest one runs, at `test` or on a change a train
put back, its step under way is read from its own records alone (no report: build; no gate yet:
gate; a red gate: `fixing`; a green one: `reviews <n>`), the line reads `→ now: patching ·
<step>`, and one more line names what it builds, by id alone (`P1 builds: D6, R1, land-1 code`);
its drawer adds a table of the rounds against the gate (a `FAIL` in orange), each reviewer and the
arbiter, a `P<k>` row for each patch round between the `B<n>` and `L<n>` rows and, with any patch
round, an `end` column (`done`, `stopped: <why>`, `set aside: <why>` or `running`). The round
under way (build, gate, reviews *n/m*, arbitrate, rework, approve) is read from the
`runs/step.md` its supervisor's `verdicts --record` writes (and `agent --task mend` as it starts:
a stop being mended stays under Building, its step `mending <role>`, until its reply, or Needs
you past the agent's 3-hour timeout). A stop says what it needs in one line: one being mended a
line not in red, `mending the <role>: asking it again for round <n>'s reply`, and any other its
action row, its problems and its way on in the drawer's Yours section. Red is kept for what needs
the person. A run that stopped early
reads `approve (stuck)` or `(untestable)` there, and, since the approver weighs it first, a line not
in red: one reason in full, more counted (`stopped early, for the approver: 2 reasons`) and folded
under the card. The current step shows how long it has
run against the median time that step took at that tier, and at that review depth when 3 or more
of them had it, in the last 20 closed factory changes (`12m · ~20m typical`, the median's basis on
hover), over a bar that never fills past 95%, or its elapsed time alone with fewer than 3 of
them; a Tier 2's card adds how many of the files `plan.md`'s `## Files to change` names its branch
has touched (so an overriding `.sdlc/templates/plan.md` keeps that heading). A change the factory
is landing shows the landing's track instead (its acceptance checks or cases, then ship, rebase,
resolving, stacking or waiting, gate, slow gate or patching (a patch round the train opened on
it), acceptance run again after the commit, review,
arbitrate, close; while a train gates or builds at its tip, or at a bisected prefix, each change
under it shows that step too), from the
`runs/land-step.md` each landing command writes as it starts its step: the landing round, how
often the base branch has moved out of `[land] moves`, register-only moves aside, a change's
place in a train (`2 of 3`) and
what it waits on there, said once, on the `→ now:` line (`→ now: landing L1 · waiting to stack on
140`, or after its step, `· waiting on #12`, but for a pull request the card's proposal line
already names), the current step timed against closed
changes' landings (each step's time is kept in `runs/land-times.jsonl` as the next replaces it),
or, for a step with no history or one that is open-ended (a conflict, a mend, a paid case
run, a turn in a train), its elapsed time, and `running` unless the card waits, on its track or
for the machine, never a made-up bar; and a stopped
landing marked at its step with why, in Landing before its commit and after. Its current row, the
landing round its track names, else its newest, else a row of its own, marks the step under way,
whichever it is, in its place on the track (`now: ship` before the gate, `now: acceptance`
between the gate and the reviews, `now: close` after the arbiter, in the gate's, reviews' or
arbiter's place for those steps, beside the gate as recorded for `patching`), and a stop there
as `stopped: <step>`, red only while the card needs the person. Its next step names the
landing, not `/sdlc:close` or `/sdlc:ship`, while it runs; once it stops, the card is in Needs you
(`landing stopped at <step>`), its reasons in the drawer's Yours section, and names the way
on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and
`/sdlc:close` after; a change `train --begin` left out, whose branch is behind, names instead the
stop's own reason and way on, then `/sdlc-factory:land`. After the landing's yes no session acts on it: `factory.py train --run`,
started in the background by `/sdlc-factory:land`, takes each step itself and lands the batch. The
train patches in place: the landing's scripts never edit code, but under the person's yes, or an
auto batch's, a change the gate found at fault, or whose landing review kept changes, keeps its
place, and the train opens a patch round on it (`build/patch-<k>.ask.md`, `OPENED-BY: train`): its
builder patches it, its gate and the reviewers whose kept lines it builds (and security on a
`[review] sensitive` path) run together, and the done round is amended into its landing commit
before the train moves on; the tip is gated again. Up to 3
rounds a change; a fourth, a loop (the same failure again, a finding kept again, a round undoing
another) or a round that changes the terms the landing showed stops the train for the person, an
ejection with `cause` `patch`. Two changes the marshal's `FAULT` proves at fault in one red are
patched side by side in paired rounds (`build/patch-<k>.ask.md`'s `PAIRED-ABOVE:` and
`PAIRED-BELOW:`), the tip gated once after both; an upper round sharing a path with the lower's is
set aside (`build/patch-<k>.aside.md`) and runs again. A put-back keeps the rounds' code. Autopilot's train ejects a
change the gate found at fault and lands the rest. The loop stops at any other ejection, a train
stop, checks to run again as stacked (its own run of them ran out of time, or they changed since
the yes) or a refused push, recording the stop and the way on in the change's
`runs/land-step.md`. A change put back with kept changes, or
whose build doesn't follow an answer yet (the card's `Answers not built` row, an `unbuilt` signal at the
landing, as a running patch round is), goes back to `/sdlc-factory:build NNN`, whose patch round
builds them on its branch behind the person's yes, its decision standing, and lands after. One loop runs at a time, under a run lock in the git common dir
(`sdlc-factory-train-run.lock`), and `train --cancel` stops it after the step in flight. While
a loop holds that lock, each train card not stopped ends its `→ now:` line `· unattended`; the
board reads the lock only while a train card is under way, opening it read-only
and never creating it, and `runs/land-step.md` alone never claims a live loop: a train card
whose step is in flight while no loop holds the lock is under Needs you, in `/sdlc:status` too,
saying the landing loop isn't running and that `/sdlc-factory:land` takes it from its last step.
While
`/sdlc-factory:autopilot` runs, the page has a red border and a band at the top: its time used and
left, its cost against its cap, its review debt and change risk against their limits, the wave
under way, the changes it opened, built, landed and parked, and its calls waiting for review,
linked to the run's `escalations.md`. It is read from autopilot's state and run lock in the git
common dir, opened read-only and never created, the lock tried only when the state exists. Once
the run ends, the band says when and why, with a link to its `summary.md`, for a day; a run whose
loop died says it was interrupted. A card autopilot opened carries an `autopilot` mark. The
header's Seeds button counts the seeds not started (each idea, bug and nit in the register that
no seed draft and no change holds, whether open or shipped and not yet closed, a seed waiting on
another included: `status --json`'s `next_up.not_started`, the number `/sdlc:status` prints on
its `Not started` line), and a click on it opens the register in a
drawer from the left as `status --all` ranks and groups it, never ranked again. Its three filters
ask one question, where each seed has got to, each with its count: `Not started`, where it opens,
the seeds the button counts (when a change or a draft holds every open seed, it says nothing is
left to start and points to `In progress`); `In progress`, each seed a seed draft or a change
holds (`nothing in progress` when none is); and `All`, the two together.
The filter you pick holds until the page reloads. The one `status` recommends next is named at
the top, its command with a copy button. Under them come each theme's seeds, the theme's heading
counting those the filter shows, each seed led by its kind (`bug · high`, `idea`, `nit`, each in
its own tint), then its id, an `unranked` tag on a seed no one has ranked (one `status` puts under
*Needs a decision* with no `Priority:` line), its cost, priority, age, `Issue:` and `After:` lines
and the command that starts it with a copy button; a seed waiting on another sits in its theme
with `waits on` the seeds it waits on, and a seed a change or a seed draft holds says `held by`
what holds it, both with nothing to copy. The one recommended is marked, and the command that
takes a theme as one change follows its seeds, but under `In progress`. A seed group `/sdlc-factory:build <register id>` is drafting before
any change exists (its folder under `.sdlc/reports/seeds/`) is a card of its own in Designing, by
its ids and title, saying whether it is drafting its intent, its spec-writer is running (and for
how long, until the agent's 3-hour timeout), its draft waits for your yes, or a Tier 2 has no
spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card
takes its place, or `seed --discard` removes the folder. A seed of the group that has left the
register, retired or dropped, or that an open change takes, is gone from it: the card names each
(`<id> left the register`, `<id> taken by <change>`), the group no longer holds it, and once its
lead has gone the draft holds no seed at all, so the rest are each free to build. A draft whose
seeds have all gone shows no card, though its folder stays until `seed --discard`; and when the
register can't be read, every draft's card stays. A change whose `depends_on:` names an
open change (one in `/sdlc:status`'s open or Landing lists, not dropped) carries `waits on 288,
290` on its `/sdlc:status` line and its card. A change `/sdlc-factory:build` held until those land
(its `runs/held.md`, at `plan` or `design`) stays in Planned or Designing, never Needs you. Its
next step, on hover over its Waiting on others row and as `/sdlc:status`'s `→` line, is `waits on 288, 290 to land, then
/sdlc-factory:build NNN` while any is open, and `/sdlc-factory:build NNN` once none is. A hold
whose yes approved the run (its record's `APPROVES:` line, not yet released) reads `waits on 288,
290 to land, then builds on its approved run`, and then `/sdlc-factory:build NNN starts its
approved run, with no question`. A
click on a card opens its drawer, headed by the change's number with two plain pills, `factory`
or `by hand` and its column (`needs you`), then its title, then the card's own action row, only
while it waits on the person, its size line and foot; beside `Raw`, a `GitHub issue #14` button
opens the change's issue in a new tab when it has one. Under the head come the Yours section and
a factory run's rounds table. Its files are grouped: Documents, Build,
the latest review round, earlier rounds folded under `Earlier rounds (N)`, Landing, Runs. Each
file carries a note read from it, a dot coloured by its tone: a review's verdict (`PASS`,
`CHANGES 2`, `UNRUN`), the arbiter's `kept 1 · dropped 0`, a decision's `READY` or `ESCALATE`, a
gate record's attempts (`FAIL→PASS`, or `unvouched` for one the records ledger doesn't vouch for),
the open decisions, the undone notes and the findings by disposition. A click opens
any file in the change's folder, a markdown file rendered (its text never parsed as HTML; a link
followed only to the web, in a new tab, or to another file of the change) with a `Raw` toggle for
its exact text. It writes nothing, answers only `GET` for the page, `/state.json`,
`/file` (one file inside the folder of a change it shows) and `/autopilot` (the current run's
`escalations.md` or `summary.md`), refuses a request naming another host,
and a second `board` on a port this repo's board holds says so rather than starting again (each
board's `/state.json` names its repo by a hash of the main checkout's path, never the path);
another repo's board on the port, or anything else, is a refusal naming the port. `--port 0` takes
a port the OS picks, and prints it. A running board serves `board.py` and `sdlc.py` as they are
on disk, loading the pair afresh when either (or a module beside them) changes, so a change that
lands needs no restart; a file that won't load leaves it serving the pair it had, and the page
says it is stale and to restart the board. The page polls every two
seconds but rebuilds only when what it shows has changed, and puts focus back on the card that
held it when it does; its one live region is the status line (`live`, `live · N need you`, or that
the board isn't answering), with the time of the last poll beside it.

**The gate, run by hand.** `sdlc.py gate NNN` runs the base branch's `[commands] check` (never the
checkout's, so a change can't edit the gate that judges it) from the change's checkout, for up to
30 minutes, and adds the attempt to `.sdlc/work/NNN-slug/build/gate.md` in the factory's gate
record's shape: a first line `GATE: PASS` or `GATE: FAIL` for the latest attempt, then one
`## Attempt <k>` section each with its `Verdict:`, `Command:`, `Build:`, `Exit:`, `Python:`,
`Seconds:`, `Waited:` and `Tree:` lines and the last 80 lines of its output, each credential (a
private key, a token, an `Authorization:` or bearer value, a `NAME=value` whose name holds a
secret's word) and each match of the base branch's `.sdlc/factory.toml` `[evidence] redact`
written `<redacted>`, whether or not the factory is enabled, all of the output cleaned before it is
cut; the main checkout and the change's checkout
written `<path-to-clone>`, the home directory `<home>` and the temp directory `<tmp>`, and the login
name `<user>` inside any such path (pytest's `<tmp>/pytest-of-<user>/…`), never in prose. PASS only
on exit 0, in time, with every path
the build covers as it was. `Build:` is a hash of where the branch left the base branch and the
content of every path it changed since (committed, uncommitted or untracked, outside `.sdlc/work/`),
as git would store it, so committing the same work, or a checkout that only rewrites line endings
(`core.autocrlf`), keeps a record current, and any other edit, or a rebase onto a moved base, makes
it stale. It prints a JSON summary and exits 0 on PASS, 1 otherwise, and refuses a
factory run still building (its folder holds `runs/`, at `design` or `build`; `factory.py gate`
gates it), a checkout not on the change's branch, and a base branch with no check. A factory run at
`stage: test` it gates like any change: its record is no round's, never counted as the factory's
gate, and while it is current and green it clears the approver's `gate` reasons. Each version of
the record is vouched for first in the factory's records ledger, `sdlc-factory-records.jsonl` in the
git common dir, outside every worktree, and the factory reads a green hand gate only while a line
there vouches for it, so a `build/gate.md` written by hand clears nothing; `sdlc.py gate` refuses
to add to a record the ledger doesn't vouch for (remove it and run the gate again). The ledger
protects against an agent's Edit and Write tools, which work in the change's worktree, not against
a shell command that can reach the git common dir. It is the person's step after building, never
pre-approved, since it runs a command: no skill runs it, and ship's own gate is unchanged. The board
and `/sdlc:status` read the record (`· gate green` or `· gate red` on the change's line) only while
it is current, and ship commits it with the change's folder. While `sdlc-factory` is enabled,
the hand gate takes a gate's weight from the factory's pool of machine slots (`[machine] slots`,
read from the base branch's `.sdlc/factory.toml`, *The machine's share*; `gate_jobs` is no longer
read, and `[machine] slots` replaces it), as the factory's own gate does. A hand gate that finds too few slots free prints `NNN-slug: waiting for 7
gate slots (9 of 10 in use), up to 30 minutes`, and its wait is not in its `Seconds:`; when its
weight doesn't come free in 30 minutes it refuses with `no 7 gate slots came free in 30 minutes
(a pool of 10): nothing was judged, run it again`, exits 1, and leaves the record as it was. Like the factory's gate, it waits out
memory pressure before it takes a free slot (*The machine's share*), printing `NNN-slug: waiting
for memory (the machine reports memory pressure), up to 30 minutes` once, on the same 30-minute
clock as its slot wait: still short of memory at its end, it refuses with `the machine stayed short
of memory for 30 minutes: nothing was judged, run it again`, exits 1, and leaves the record as it
was. Its check runs with `SDLC_CPUS`, a gate's share of the machine. Without the factory it takes
no slot, reads no memory and is told every core. With it, the hand gate waits its turn in the factory's gate queue as a
`normal` gate, ranked by the open changes waiting on its change and by how long it has waited,
behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
whole line under `Gate queue`, each step's kind, weight and step with it (`round check`, the
`fallback` after a remote, `hand gate` …), `urgent (marked)` or `urgent (aged)` for an urgent one,
and which wait it is: `deciding` before its first check, then the kind of wait with who holds it
up, such as `gates' turn held by 657's round check`, `behind 661 in line`, `memory pressure (whose
can't be read)` or `cores booked: needs 10.2, 660's remote check holds 10.2 of 18 (load 3.0)`;
a step from an older writer says only its cause (`slots full`, `memory pressure`, `cores
reserved`, or `cause unknown`), while any step waits (`plugins/factory/README.md`, *The gate
queue*; `plugins/factory/MACHINE.md`, *Which wait it is*). While any step holds
slots, `status` also prints `Machine: <used> of <slots> slots in use (…); agents <n> of <n>; slots by
measured fit <n>, by fixed weight <n>`, the agents' room (the slots agent holds take inside it, and
its size), with `, small commands <n> of <n>` after it where the base branch names both
`[commands] round_check` and `round_remote`, so an agent's `small` command may take the wide room,
every slot but the gate turn (`plugins/factory/README.md`, *One machine budget*); ending with the last reading's figures, each only when read, then its age:
`· cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago`, with `, stalled`,
`, pressure` or `, critical` inside the brackets while the reading says so. While the last reading
says pressure and names the largest process outside the factory, `status` prints `Machine`, its
age included, even with no slot held, and under it `memory held by <name>, <x> GB; the factory's
own steps hold <y> GB`; the board's strip says the same on a line of its own under the meter and
bar, muted once the reading is stale (`plugins/factory/README.md`, *Parked under memory held
outside the factory*). The board's Machine
strip, one row under its header, shows three parts. Machine is one heading line, `Machine cpu
1.2× · mem 1.1×`, each figure wanted over has: the load average over the cores, and memory wanted
(on macOS wired, anonymous and compressed pages plus swap used; on Linux what's not available
plus swap; on Windows the commit charge) over the memory the machine has, `mem –` with no
figures. Each is muted at or under 1× and in the wait colour past it, memory's also while the
kernel reports pressure and in the stop colour at its critical level; each hover gives its units
and parts (`42.7 threads runnable on 10 cores`, `36.0 GB wanted of 32: 16.5 in use, 19.3
compressed into 10.5, 0.2 swapped`) and when it was read. A fresh reading shows no age; past five
minutes old the figures read `cpu stale · mem stale · 2h 0m ago`, muted, with no ratio and no
bar. `cpu` shows only when the reading holds both its figures: a step admitted by its fixed
weight, on Windows, or with `SDLC_NO_CPU_READING=1` takes none. Under it, a meter of the pool's
slots, each filled by the kind of step holding it, from the holds the running steps keep, a hand
gate's among them, read as `8 of 10 slots used`, the split by measured fit and fixed weight on
hover; one bar exactly as wide as the meter, filled to the higher ratio and coloured by the
resource that binds, its hover saying the meter is what the factory handed out and the bar what
the machine carries; and a legend of the kinds holding slots (`gate 7`, `agent 1`), then the agents' room as `status` words it (`agents 1 of 4`). Gate queue is one line per waiting step, `1. 003 gate · memory pressure · waited 2m`:
its place, change number, kind and step, which wait it is and how long it has waited, its weight,
level (with why it is urgent), dependents and folder on hover.
Waiting on others, shown only while a change waits on another, is one row per such change: `018
waits on 005`, then why in plain words (`paused · starts when they land` for a build held on an
approving yes, `paused · asks when they land` for any other hold, `lands after` for a
`depends_on:` alone), then how long it has waited, since its hold, else since it was opened. A
card whose change has a step in the line says so on one line, an hourglass, `#2 · 1 slot ·`,
the cause's icon and the wait, its hover `waiting for the machine: place 2 · agent · 3m · slots
full`, which wait it is in the cause's place where the ticket says. The board and `status` only read the queue, the
holds and the reading: they make, take or remove none.

A change may keep its **acceptance checks** in `.sdlc/work/NNN-slug/checks.md`: proof that only a
deliberate revert could break, which the suite shouldn't carry forever. Each `## ` section is one
check holding one `sh` block, which passes when it exits 0 within its time limit and leaves the
working tree as it found it. `sdlc.py checks NNN` lists them and runs nothing; `sdlc.py accept NNN`
runs each from the change's checkout root, under errexit (`set -e`): a check fails when any command
in it fails, not only its last, while a command in an `if` or `while` test, before `||` or `&&`,
after `!`, or in a pipeline's earlier stages fails nothing, as POSIX `sh` has it. Only checks run
this way; a host's other commands run as written. The limit is `[checks] timeout`, whole seconds from 1 to
1800, 300 when unset, read from the base branch's committed config, so a change can't raise the
default it is judged under. A check sets its own, longer or shorter, with one line of its section
outside any fence, `Timeout: 600`, in the same range; any other value, or a second such line, is a
problem in the file, and the limit is never off. `checks`, `accept` and `preflight` give each
check's `timeout` and whether its own line set it (`timeout_set`). A check past its limit is
stopped with everything it started and is never a pass, but it isn't a failure either: `accept`
marks it `timed_out`, and the whole run too when nothing but timeouts kept it from passing. The
factory's record, `build/land-accept.md`, where each check's line ends with its seconds
(`- <name>: exit 0, passed, 0.7s`), then says `Verdict: FAIL` with a `Timed out: <name>
(<n>s)` line under it, and a train that meets one as stacked stops, asking you to run it again or
raise the limit. Every check `accept` runs is told `SDLC_BASE`, the
commit the change's own work sits on: its merge base with the base branch, or, while a landing
train has it stacked, the commit below its own, which the factory passes as
`accept --base <commit>` (refused unless it is an ancestor of `HEAD`). With no base found the
variable is unset. A check that compares with where the change began names `"$SDLC_BASE"`; one
whose command names `merge-base` is warned about (the `warnings` of `checks`, `accept` and the
landing's question) and runs as before, as is one that greps a phrase of two or more words in a
`.md` file line by line, which a rewrap fails or, negated, can't fail: grep the file whole, its
whitespace a class, `grep -qzE 'a[[:space:]]+b' <file>`. `/sdlc:ship` lists them after the gate, shows each
command, then runs `accept`, which no skill and no setup allow rule ever pre-approves: an agent may
have written them, so a person sees them and answers the prompt. A factory build differs: its
`precheck` runs a change's acceptance checks under the build's yes, only when every command is on the
read-only list, and holds them for the landing otherwise (`plugins/factory/README.md`); a check
off the list, but one naming `"$SDLC_BASE"`, is first sent back to its builder in the round, to
rewrite in a shape the list passes, as `templates/checks.md` prescribes. Checks
that passed there, on the build as it stands, are no risk signal at the landing, so they alone
never keep a batch from approving itself; the train still runs them again as stacked. A failing
check stops ship like a failing gate. The file reaches history and the change's issue with the folder; a check that can't
run (looking at a rendered page) is written in `notes.md` instead.

Ship's review writes what it found to `.sdlc/work/NNN-slug/findings.md`, after every run, one
that stops on an Important finding included: the one file, besides bringing the branch up to date,
ship writes before it asks, since it holds no decision and the next run rewrites it. Each finding
is a `## F<n>. [rank] [pass] title` section, its rank `important`, `nit` or `pre-existing` (a fault
in lines the diff didn't touch, which never blocks the change and is filed as a `[bug]`), with
its `Evidence:` (`path:line`), `Class:` and `Disposition:`: `open` until it is answered, `fix`
when ship recommends fixing it before the commit (a change of cost S in files the diff already
touches, said on a `Fix:` line), then `fixed`, `recorded` (as a nit or a bug), or `wrong`,
`intentional` or `minor` with a `Reason:`. A rerun keeps each id, marks one the diff no longer
shows `fixed`, and never raises again one the person dismissed. On a diff that touches a sensitive
path, the file's note says `Fresh review: ran` or `Fresh review: skipped, <why>`. Each of ship's
further passes that applies (*Risky paths*) adds its own line, `ran` or `skipped, <why>`:
`Security review:`, `Behaviour check:`, `UI review:` and `UX review:`. A behaviour check that ran
ends the file with an `## Evidence` section: each command on a `$ ` line, then the tail of its
output, with no `exit:` line. `sdlc.py findings` reads it as evidence, never as a finding, and
reports `Behaviour check: ran` with no command. A finding's `By:` line names
who raised it: none on ship's own, `fresh` for the fresh-context reviewer, `ship-security`,
`ship-behaviour`, `ship-ui` or `ship-ux` for ship's further passes, or a factory role (`code`,
`security`, `test`, `behaviour`, `ui`, `ux`). A factory run writes its agents'
findings into the same file (`factory.py carry`, at its approve step, and its landing's review
rounds at `land --close`), each with its role's `By:`, and ship keeps those sections as they are
and numbers its own after them. `sdlc.py findings NNN`
reads it and prints the counts of ship's own, the agents' as `agents`, and the `Sdlc-Findings`
line the commit carries; `sdlc.py ship` refuses while a finding is `open` or `fix`, a deep
diff whose note says neither, and a pass that applies whose line is missing. The file reaches
history and the change's issue with the folder.

The guide's *Review dimensions* list what a review covers and who covers each in a ship and in a
factory run, a way that leaves one uncovered saying so.

Ship's question leads with its recommendation, so `yes` always takes it. `sdlc.py preflight NNN
--question` words it from `findings.md`: `Commit this, …? (yes / edit the message)` when nothing is
proposed; `Fix F2 and F4, then commit this, …? (yes / fix all 5 first / commit without fixing,
recording F2 and F4 as nits / edit the message)` when some are, a yes making those fixes, rerunning
the gate and the review, and committing only when `sdlc.py ship NNN --fixed F2,F4 --through F5`
finds each `fixed` and nothing new; and `Fix F1, then review again? (yes / fix all 3 first / edit
the findings)` while one is `open`, which commits nothing. `fix all N first` is there only when more
could be fixed than ship recommends, and fixes them all, then asks again; `commit without fixing`
only when every `fix` finding is a nit. Each `sdlc.py findings NNN --shipping` records the review
round in ship's marker, so the loop ends: from round 2, when every `fix` finding is a nit and the
round raised no important one, or from round 3 whatever it raised, the question winds down to
`Commit this after review round 2, filing F5 as a nit, …? (yes / fix F5 first / edit the
message)`. On a deep diff, a fix round's fresh review reads only the fixes since the last round and
the findings they answer (`sdlc.py preflight NNN --fixes` prints them), and reads the whole diff
again when a fix touches a path no earlier round read, when `HEAD` has moved, or when the last
round's content is gone; its note line then reads `Fresh review: ran, on the fixes since round 1`.

Ship asks it, as every skill asks its approval, in an `AskUserQuestion` dialog: the text before the
parentheses is the question and each answer in them an option, in order (publish's put `no`
first). Only a chosen `yes`, or a yes typed in Other, approves; a dialog dismissed or timed out
writes nothing. Where no dialog can be shown, as in a non-interactive run, the same question is
asked as text.

`/sdlc:ship` reads all of this in one call, `sdlc.py preflight NNN`: the change's undone notes,
the nits its diff touches, the issues on its `closes:` line, its acceptance checks, its earlier
findings and the context docs its diff could have made wrong, each part as `undone`,
`nits --change`, `closes`, `checks`, `findings` and `context` give it, then `branches`, the files
beside ship's skill those parts call for, which ship reads and no others, `untracked`, each
untracked file outside the change's folder and `.sdlc/last-id`, and `decisions`, a factory run's
open `decisions.md` lines: each assumed default with its alternatives, and each blocking line,
which stops ship until the person answers it. A run that stopped before its approver can leave
such a default, so ship shows each one, its question confirms each as shown (`--changed D<n>`
for one the person changed), and `sdlc.py ship NNN --confirmed D2,D3` ticks the confirmed ones
in the landing's own form, refusing while any default or blocking line is still open. `sdlc.py ship`
stages the change's tracked edits and its own folder, but refuses while an untracked file outside
them is named by neither `--add PATH` (commit it with the change) nor `--leave PATH` (keep it out),
so a file a tool left behind never rides along unseen. `preflight` writes nothing, and setup's
read-only rules allow it, `nits` and `findings` too.
`preflight NNN --question` words ship's approval question from what its review decided
(`--context`, `--nits`, and each issue on `closes:` once as `--closing N` or `--split N`), and
refuses an issue left out. `preflight NNN --preview` prints what goes under the commit message in
the question's dialog preview: each finding's id, rank and disposition, each assumed decision as
confirmed or changed (it takes `--changed` too), every path the diff touches, and the stamp line,
cut past 40 lines. It writes nothing, and refuses a `findings.md` that won't
read as `--question` does.

`.claude/worktrees/` belongs in `.gitignore`, and `.sdlc/work/` must not be in it: `sdlc.py new`
refuses an ignored `.sdlc/work/`, and `sdlc.py vet` flags it. Nor may any rule ignore part of a
change's folder (a bare `runs/` or `build/` meant for a folder of the host's own matches every
change's too): `new` refuses, and `config` (`work.ignores`), `vet`, `status` and `readiness` name
each such rule by its file, line and pattern, from `git check-ignore -v`. `sdlc.py ship`, and so
the factory's landing, refuses to stage a folder holding a plugin file git would skip, or one a
rule would catch later, naming each; a host's own dotfile there (`.DS_Store`) is never asked
about. The fix is the host's: narrow the rule. The main checkout stays on `main`:
close fast-forwards it there, and refuses while it is on another branch or has uncommitted changes.

### Going on with a change on another machine: `sdlc.py checkout`

`sdlc.py checkout <NNN>` picks a change up from its branch on the remote (`release.remote`), yours
from another machine or a teammate's. It fetches that one branch, checks that it holds the change it
is named for, and makes the worktree at `.claude/worktrees/NNN-slug`, where every later step finds
it as one `new` made. Then it runs the base branch's `commands.worktree_setup`, and says so when that
goes wrong, leaving the worktree. It asks nothing, since it only makes a local worktree: it never
pushes, never moves a branch you have, and claims no number. It works for a branch you pushed by
hand and for a change waiting on its pull request:

- **A change waiting on its pull request** has its `Close` commit at the tip of its branch, which
  takes the change's folder away. The local branch is made one commit before it, and close's record
  of the proposal is made from it, so `/sdlc:close <NNN>` here waits on, refreshes or finishes the
  same pull request. A yes given on the other machine doesn't carry over: the first close here asks.
- **The local branch has no upstream,** on purpose: a `git pull` in the worktree would bring in the
  `Close` commit and delete the folder, and close couldn't remove the branch at the end.

It refuses, changing nothing but what git fetched, when the remote has no such branch or can't be
read, when the branch holds another change or none, when the change is checked out here already or
its number is another open change's, when something else is at the worktree's path, and when you have
a local branch of that name at another commit.

**Its limits:**

- **One machine at a time.** Once one refreshes a pull request, close on the other refuses.
- **The branch must still be on the remote.** A change whose branch was deleted when it merged is
  finished on the machine that proposed it.
- **A teammate's commits on top of the `Close` aren't read yet:** `checkout` refuses such a branch,
  saying it holds no `intent.md`, though it is the change's. Run `/sdlc:close <NNN>` on the machine
  that proposed it, which folds them in (*A teammate's commits*, above), then check it out.
- **Finishing a merged change commits nothing,** so git can't show that another machine did it. When
  the base branch holds the change's `Close` already, `checkout` warns that closing it here archives
  it and runs its deploy again.
- **A factory run's records are trusted only on the machine that made them.** The factory finds the
  change, and takes no earlier gate or build record of it as passed.
- **With `[git] land = "pr"`, close refuses a branch pushed by hand and never proposed,** wherever it
  runs. `checkout` says so when it makes such a worktree, with the command that takes the branch off
  the remote, for you to run before you close.

## Numbering

`/sdlc:intent` settles a change's number before its folder, worktree and branch exist, all named
after it.

- **From GitHub**, when `archive.target = "github"`: the change's number is the issue
  `/sdlc:intent` opens for it, labelled `sdlc`. GitHub hands each number out once, so two people
  or two machines can never collide. Issues and pull requests share the sequence, so numbers run
  `142`, `157`, `1203` rather than one after another. Never a local number instead when GitHub
  can't be reached: `new` refuses.
- **From a counter**, otherwise: `.sdlc/last-id` holds the last number handed out, and is
  committed. `new` writes it in the change's own worktree, so it reaches `main` with the change's
  commit. Until then `main`'s counter trails what is open, so a number is one past the highest of
  the counter, the folders in `.sdlc/work/` and the open change worktrees, claimed under a lock
  (`sdlc.lock` in the repo's git dir, which every worktree shares and `git status` never shows). A
  change removed by hand before it reaches `main` frees its number; one dropped with `/sdlc:drop`
  keeps it, since its `Drop` commit brings the counter to `main`. A fresh clone carries on from the
  committed counter. Two changes open at once both edit it; the second to close rebases and keeps
  the higher number. This only numbers safely on one machine: two machines that take the same
  number offline write the same line, which merges without a conflict. `sdlc.py checkout` takes
  no number: the worktree keeps its branch's own counter, raised to the change's number only where
  it is missing or lower, for `/sdlc:ship` to commit.

The tracker decides: GitHub numbers its changes, and every other target (`none`, the default, and
`command`) numbers them from the counter. An issue whose number a local folder already holds is
refused. IDs are at least three digits.

## Trackers

The change's own commit is the copy that counts; a tracker is where people read it, and it is
optional. `archive.target` chooses one, loaded only then: with `none`, no tracker code runs and
nothing needs `gh`. Only Tier 1 and 2 changes reach one: Tier 0 has no folder and no issue.

- **`github`**: it needs `gh` and a remote on github.com. Without either, close refuses before
  it writes anything, rather than land the change with its issue left open; a rerun once both
  are there lands it archived. A remote whose host is an SSH alias from
  your `~/.ssh/config` (`git@github-work:o/r.git`) counts when `ssh -G` gives its `hostname` as
  `github.com` or `ssh.github.com`, GitHub's port-443 host; that reads your configuration and
  connects to nothing. The board links each change's issue by the same rule. One issue per change,
  labelled `sdlc`, `tier: N`, `stage: <stage>`
  and, once ship settles it, `impact: <impact>`, and assigned to whoever opened it. The body is
  rendered from `templates/issue.md`: a table of the frontmatter, the intent's Problem and Outcome,
  then each artifact in its own collapsed section. It is rewritten after the approvals of
  `/sdlc:intent`, `/sdlc:spec` and `/sdlc:ship`, so it shows the change as it is, its title the
  intent's heading without the number; edit the artifacts, never the issue, which the next sync
  overwrites. A change listed in the intent's
  `depends_on:` line shows as blocking it. `/sdlc:close` renders it a last time, labels it
  `landed` and reads it back before it removes the folder. The issue stays open until the change is
  on GitHub: the `Close` commit says `Closes #N`, so GitHub closes it when that commit reaches the
  default branch, by close's own push (`[git] push`, on by default with GitHub), `/sdlc:publish`, a
  push of your own, or a merged pull request. Where the default branch isn't
  `main`, close closes the issue itself and says why. An issue GitHub already closed, as a direct
  landing's push or a merged pull request closes it, counts as archived only once it holds the
  landed text and labels: otherwise close writes the landed text and labels over it, and closes or
  comments nothing twice (792). An artifact too long for the body becomes a comment. A dropped
  change's issue is closed as not planned. Each issue on the intent's
  `closes:` line is a sub-issue of the change's, so the person who filed it follows the change;
  one triage recorded that leaves the line is let go, and one a person added stays. The labels
  `triaged` and `needs-info` are triage's, never removed by sync. Setup offers a repo on GitHub
  two issue forms, `.github/ISSUE_TEMPLATE/sdlc-bug.yml` (with a severity dropdown from the
  process doc's words) and `sdlc-request.yml`, which are the repo's once written.
- **`command`**: the repo's own command (`archive.command`) archives the folder at close. It has no
  live view.

**CI on the base branch.** With `github`, CI on the base branch's tip, the commit its
remote-tracking ref (`<release.remote>/<git.base>`) names, is read through the tracker: one
`gh run list` for that commit's workflow runs. When a run on it concluded `failure`, `timed_out`
or `startup_failure`, `/sdlc:status` names it under Problems, `origin/main: CI is red at <sha>
(<workflows>): <run's link>`; ship's question adds `on a base whose CI is red at <sha> (<link>)`;
and the factory's landing makes it a signal, so its gate never passes itself. Green, still
running, cancelled, or a CI it couldn't read says nothing, and `vet` never reads it. The reading
is cached in `sdlc-ci.json` in the git common dir, in no checkout: `status` reads again at most
every ten minutes for the same tip, ship and a landing every minute, and the call is given ten
seconds. With `command`, `none`, no tracking ref, or no workflows, nothing new is shown.

Whatever `archive.target` says, `/sdlc:bug` in a host can file a bug in the plugin itself on the
plugin's repo, the `repository` in the running plugin's manifest, through the GitHub tracker
(`sdlc.py upstream`), under your own `gh` login. Nothing is sent unasked: the skill writes your
words to `sdlc-upstream-input.md` in the git common dir, `upstream --render` builds the issue
from an allowlist (the title, what happens, what should happen, how to see it, the failing
command, its exit and its last 40 lines of output, then the sdlc and sdlc-factory versions and
scopes, the Claude Code, OS and `uv` versions, and the names of the config keys you set, never
their values), and the exact body is shown before one WAIT that says the issue is public. Every
path outside the plugin's own layout, and every name the plugin can see that would identify the
repo (its folder, remotes, branches, changes, entries, git user, config values), is cut to a
placeholder, and a field that still names it is left out, saying so. The issue sets no label,
assignee or milestone, which GitHub drops for anyone without push access, and opens with
`<!-- sdlc:host-bug:<key> -->`. `upstream --send --key <key>` files only the body shown under that
key, and records it in `sdlc-upstream.json` in the git common dir, so a rerun never files it
twice; its number is never one of the repo's own issue records. Without `gh` or a login it files
nothing, and the skill shows the body to paste on the repo's new-issue page. In the plugin's own
repo, a bug is filed in the register as any other.
- **`none`**: nothing is mirrored, and the folder still goes: history has it.

## The project doc

`docs.project` (`.sdlc/PROJECT.md`) is for a repo whose issues follow its own project
management. While it doesn't exist, a change's issue gets the plugin's labels and its opener as
assignee, nothing more. Its frontmatter turns on the fields it names, and says where each one's
values come from:

```yaml
---
milestone: tracker               # the tracker's own list: GitHub's open milestones
project: [Roadmap, Ops]          # a fixed list: only these
assignees: ./scripts/team.sh     # a command, run from the repo root, printing one per line; {field}
---
```

Its body is prose on how to choose: which milestone a change goes in, who owns what.
`/sdlc:intent` reads it, offers only the values `sdlc.py lookup` lists, and writes the answers
into the intent's frontmatter (`milestone:`, `project:`, `assignees:`). `/sdlc:spec` may revise
them. `sdlc.py vet` reports a field the doc doesn't turn on, and a value outside a fixed list;
it never asks the tracker, since the gate is offline.

A field the doc turns on is mirrored **exactly**: the intent decides it, and the issue is made to
match, so a person the intent doesn't list is unassigned, its opener included. A field it doesn't
turn on is never read or written. Each field is set in an edit of its own, so one GitHub refuses
(projects need the `project` scope, listing them `read:project`) is reported and the rest still
land. `/sdlc:setup` drafts the doc from `defaults/PROJECT.md` when you say a team runs the repo and
tracks changes on GitHub, with `assignees: tracker` on and the other fields asked about; one
person, or a repo tracked locally, gets none. `/sdlc:setup project` drafts it later.

## The product doc

`docs.product` (`.sdlc/PRODUCT.md`) is for a repo that wants its retrospectives to ask whether the
work is the right work, not only whether it was done well. While it doesn't exist nothing below
applies. It says who the users are, the problem the product solves for them, the bets it rests on,
its **Horizon**, and its **outcomes**, each with how it is measured:

```markdown
- O1. **Unaided setup.** A new user finishes setup without asking for help. Measured by: setups finished / started
- ~~O2. Exports open in a spreadsheet~~ Done: no failed-export reports since 1.4.0
```

The plugin reads only those ids and the short name in bold after each, the way it reads the
direction doc's goals and milestones: an outcome ends struck as `Done`, `Dropped: <reason>` or
`Revised → O5: <reason>`, never silently gone. Every open outcome needs a name, two or three words
a person remembers: the skills show it beside the id, `O1 (Unaided setup)`, and `sdlc.py config`
reports an open outcome without one. The rest of the doc is prose for people.

The **Horizon**, after the bets, holds what you see coming but won't build soon: a concept, or a
stage of a roadmap, a short paragraph each, with no ids, priorities or themes. It is there so a
long-term idea needn't sit in the register, where every entry is work to rank and `status` counts
it. Nothing in the plugin parses it: no `status` line, no `vet` problem, no figure in `retro`, and
a doc without one is as valid as one with. An idea leaves it as a seed for its first buildable
piece, filed with `/sdlc:idea`, or as a seed or milestone the retrospective proposes once the
evidence or its goals make it due; the retrospective reads it but never edits it, and the idea
stays until you take it out.

With a product doc, an open change's intent says what it serves: `serves: [O1]`, or
`serves: none` for a change that serves no outcome on purpose (a refactor, process work).
`sdlc.py vet` reports an id the doc doesn't have; a change with no line reads as serving no
outcome, as the factory's build question words it, and `retro` counts it apart from `none`, in
`unlinked`. An empty `serves: []`, or a bare `serves:`, is read as no line everywhere, never as
`none`: ship, sync and close still refuse it as missing. Each change is held to the product doc on its own branch, so a line on a change opened
before the doc landed is checked against it only once the change rebases onto it. `/sdlc:intent` proposes the line in its draft, from the open outcomes only, and
names them in its question, so the yes is the person's choice. Each one served gets a line in the
intent's Outcome saying what should change for users if it works:
`- **Moves O1:** setups finished rises above half`.

`retro.evidence` names commands, run from the repo root by `sdlc.py retro` only (never by
`vet`), that print what users did: counts and summaries, never anyone's personal data. Each gets
60 seconds and its first 20,000 characters are kept; one that fails is reported, never fatal. The
retrospective's product pass reads them beside what each change served and should have moved, and
which release first held it, scores every open outcome, and its one approval covers the product
doc's outcome lines as well as the direction doc; it never edits the doc's prose.
`/sdlc:setup` drafts the doc when you say the repo is a product: it interviews you for the users,
the problem and the outcomes, proposing each from the repo, then asks for the evidence commands.
A lightweight repo gets none. `/sdlc:setup product` drafts it later.

## Releases

The change loop runs once per change; the release loop runs after a batch of them, from the main
checkout. Each change settles an `impact:` at ship, as seen by someone holding the previous
release:

| `impact:` | The person holding the previous release… |
|---|---|
| `breaking` | has to change what they do: something renamed, removed or moved |
| `minor` | can do something new |
| `patch` | does the same things, working or described better |
| `none` | receives nothing different: tests, tooling, anything outside what is released |

The highest impact in the batch decides the version, `none` counting for nothing and `breaking` as
`minor`. A major version, 1.0.0 included, is only ever the one a person names, with
`/sdlc:release X.0.0` or `--version`. An `impact: major` in history, from before `breaking`, is read
as `breaking` for good.

**When one is due.** `sdlc.py status` shows **Release due** once the unreleased batch holds a
`breaking` change, `release.due_after_changes` changes of impact `minor` or higher (5 by default), or
a change closed `release.due_after_days` days ago or more (14 by default); 0 turns either count
off. Below that, *Unreleased* lists the batch and says how far it is from due, and
`/sdlc:status` recommends what's next instead. It is a nudge: `/sdlc:release` runs whenever you
choose. A host reading the plugin from a clone has every landed change already, so the release is
for everyone else and for the version's record.

`sdlc.py unreleased` reads them back from history: every `Close NNN-slug` commit since the tag of
the version the repo is on, and the change's own commit before it. `/sdlc:release` proposes the
version they add up to, each `breaking` change first in its notes under **Breaking changes**, and
shows beside it what the direction doc plans for the next major one: `next_major` in
`release --check`'s output, the doc's `path` and the `text` of its *Next major release* as written,
or `null` with nothing there. After one approval it sets the version in `release.version_files`, adds the notes to `release.changelog` if
set, runs `release.after_bump` if set (a lock file regenerated from the new version, which can't
be a version file when it holds a `version` line per package), commits `Release X.Y.Z` with
every tracked file that changed, and tags it, all locally. The command must leave committing and
pushing to the plugin; a new untracked file it makes is listed, never committed. Then it runs
`release.prepare` if set: a build of what publish will upload, which must change no tracked file
(one it changes is put back and the release refused), and the end of whose output is kept on the
tag as a git note (`refs/notes/sdlc-prepared`). Until it is
published, `git tag -d <tag> && git reset --keep HEAD~1` takes it back. `/sdlc:publish`, behind an
approval of its own, pushes `main` and the tag release didn't, never forced, and runs
`release.publish` if the repo has one, showing at that approval what `release.prepare` built. Every
command release and publish run (`after_bump`, `prepare`, `publish`) runs non-interactively, with no
terminal, stdin closed and its output captured: one that asks a question fails at once, so give it
its non-interactive flag, or build in `prepare` and keep `publish` to the upload. Once the tag is on
the remote, publish pushes what landed on `main` since, alone. A repo without a tag for its current
version is told the `git tag -a` command that makes one; a repo with no `version_files` gets the
listing and nothing else, and its `/sdlc:publish` pushes `main` alone, never forced, with no tag or
`release.publish` to run. Dropped changes are never released.

**Version files.** Each holds exactly one version line, the key opening the line: JSON's
`"version": "1.2.0"`, TOML's `version = "1.2.0"`, or Python's `__version__ = "1.2.0"`. Release
changes only the value and keeps every other byte. When no tag exists for the current version, the
`git tag -a` hint names the last commit that changed the version files. If the plugin was adopted
after that commit, it names the adoption commit instead: the first commit to add
`.sdlc/config.toml`. That way the first release doesn't take in every change closed before the
repo used the plugin. Only a tag that `release.tag` makes from a version is read. A tag outside
that pattern is outside the loop: it is never a boundary, and nothing since it is counted by it.

**The changelog.** By default each release's section goes at the top of `release.changelog`,
under its `# ` title when it has one. A changelog that opens with prose, a table or a Keep a
Changelog `## [Unreleased]` section marks where releases go with a line of its own:

```markdown
<!-- sdlc:releases -->
```

Release puts each new section right after the first such line, with one blank line on either side.
Everything above the marker, and the marker itself, is kept byte for byte. The section is rendered
from the `changelog.md` template (*Templates*), so `## [{{version}}] - {{date}}` there gives Keep a
Changelog's heading.

**Publishing.** The tag's message holds the release's notes, so
`publish = "gh release create {tag} --notes-from-tag"` makes a GitHub release that carries them.
`release.prepare` can also show what a push will upload without building anything:
`prepare = "git lfs push --dry-run origin {tag}"` lists the large files, and publish's approval
shows that list.

Publish marks a tag `published` in `refs/notes/sdlc` once `release.publish` succeeds, so a rerun
skips the upload. After that mark, publish pushes the notes ref to `release.remote`, never forced,
and reports it as `push notes`. Before its steps run, publish fetches the remote's notes into
`refs/notes/sdlc-remote` and merges them into its own. So a second clone skips an upload another
clone already made. A refused notes push (`notes_push_failed`) doesn't fail the publish, but until
it succeeds, another clone may run the upload again. A failed fetch (`notes_fetch_failed`) leaves
publish with this clone's notes alone. Without `release.publish`, no notes move.

**Units: `[[release.unit]]`.** A repo holding several things released apart (libraries, skills)
names each as a unit, with its `name`, its `paths` and its own `version_files`, in place of
`release.version_files`:

```toml
[release]
tag = "{name}/v{version}"           # every unit's, unless it names its own
changelog = "CHANGELOG.md"

[[release.unit]]
name = "reader"
paths = ["reader/"]
version_files = ["reader/package.json"]

[[release.unit]]
name = "writer"
paths = ["writer/", "shared/*.py"]
version_files = ["writer/pyproject.toml"]
publish = "uv publish --directory writer"
```

A unit that leaves out `tag`, `changelog`, `after_bump`, `prepare` or `publish` takes
`[release]`'s, and each of them may hold `{name}` beside `{version}` (and `{tag}` in a command). A
landed change belongs to every unit whose `paths` its diff touches (a `dir/` prefix or a glob, as
`[review] sensitive` reads them), the diff from where the change started to its own commit, read
from history: a change needs no new line, and its one `impact:` applies to each unit it touches.
Each unit then has its own boundary (its newest tag), bump, due rule and changelog section.
`status` gives each unit its own *Unreleased* line, and lists a change that touches no unit under
`releases nothing:`, where it blocks nothing. `/sdlc:release` releases every unit with something
to release in one commit, `Release reader 1.3.0, writer 0.4.1`, with one tag each, behind its one
question, and `/sdlc:release <unit>` (`release --unit <name>`) releases one alone. `--version`
needs a unit. A unit held by its own problem (a bad `impact:` among its changes, its tag missing)
is named, and the others still release. In a changelog two units share, each unit's section is
headed `<name> <version>`, in config order; a `changelog` holding `{name}`, such as
`CHANGELOG-{name}.md`, is each unit's own file. A changelog that can't be written, one in a folder
that isn't there, fails the release with the reason and puts every file back. `/sdlc:publish` pushes each unit's current tag and runs
each unit's `publish`. A tag the remote lacks may have only `Release …` commits after it, another
unit's release (with `[git] land = "pr"`, landed work may follow it too: *Through a pull request*,
below). `config` warns of a unit with no `name` or one used twice, no `paths` or
`version_files`, a version file two units name, a `tag` without `{version}` or with a placeholder
other than `{version}` and `{name}`, two units whose tags could match one another's, and
`release.version_files` set beside units, and `release` and `publish` refuse until it is fixed.
Without `[[release.unit]]`, the repo is one unit read from the keys above, as it always was.

**Shims: `release.deprecations`.** A shim is code kept working for something older: an old key
still read, an old name still accepted. Each one the repo keeps is a `[[shim]]` in
`.sdlc/deprecations.toml`, with the release that drops it:

```toml
[[shim]]
name = "old-flag"                                  # unique
remove_in = "2.0.0"                                # quoted X.Y.Z
where = "src/config.py"                            # where the shim is
test = "tests/test_config.py::test_old_flag_reads" # optional: the compatibility test that goes with it
```

`sdlc.py unreleased` lists each shim as `overdue` (the current version still carries it), `due`
(the next release would) or `unversioned` (no `version_files` to compare with). `/sdlc:release`
refuses to cut any version at or past a shim's `remove_in`, a `--version` included, until the shim
and its test are gone and the entry with them. `/sdlc:status` shows the overdue and due ones under
*Unreleased*; it never counts them as problems, so `vet --strict` still refuses only on the change
in hand. A bad entry is reported, and blocks a release, rather than raised. Without the file nothing
changes. In a repo with units, each shim names the unit whose version removes it, `unit =
"reader"`, and is due against that unit's version alone; one with no `unit`, or naming no unit,
is a problem that holds every unit, and `unit =` in a repo without units is a problem too. A path kept for good (the no-manifest drift, and whatever reads what history holds,
which never migrates) is not a shim and has no entry.

**Through a pull request: `[git] land = "pr"`.** Where changes land that way, so does a release, and
no run of it pushes the base branch:

1. **The first run proposes it.** It sets the files and runs `after_bump` and `prepare` in the main
   checkout as above, makes the `Release X.Y.Z` commit on the remote's tip without moving a branch,
   and puts the checkout back. It pushes that commit as `sdlc-release` and opens a pull request,
   with the notes, that GitHub merges by rebase once its rules pass. No tag is made yet. The local
   base branch must be where the remote's is: behind, release names the `git pull --ff-only`; with
   commits of its own, it lists them.
2. **While it waits,** a run says how the pull request stands. With the base branch moved and the
   plan the same, it makes the commit again, running those commands again, and updates the same
   pull request, asking nothing. With another version, unit or landed change, `release --check`
   asks again. A bare run keeps the `--version` and `--unit` the release was proposed with.
3. **Once GitHub has merged it,** the next run brings the local base branch to the remote's, tags
   the merged commit with the approved notes, pushes the tag when `git.push` names `release`,
   deletes `sdlc-release` from the remote, and runs none of the host's commands.

One question covers all three. `release --check` words it, writing and fetching nothing, and prints
`approves`, a key to the plan it named, which the run after a yes takes as `--approved <key>`.

- **A change that lands after the proposal and before the merge** isn't in the changelog. Release
  finds it, tags nothing, and asks once more, naming it with its impact; after that yes the tag's
  notes list it too.
- **Merged by squash, with a merge commit or with another commit as its head,** nothing is tagged.
  The refusal gives the `git tag -a` command for the merged commit, and once that tag is made,
  release does the rest.
- **Closed unmerged,** it counts as no release: the next run asks to propose it afresh, or makes a
  local one if the key is back at `local`. That local release also deletes the `sdlc-release` its
  pull request left on the remote. `release --check` reports it as `leftover`, whose `deletes` the
  question names and whose `approves` the run takes as `--approved <key>`. The branch stays, and
  `branch_left` says why and gives the one command that removes it, when no yes named the deletion,
  `git.push` doesn't name `release`, somebody else pushed to the branch, no pull request of the
  release is known to be closed, or the remote refuses. The release is made either way, and the
  next one through a pull request replaces the commit release left there, naming it in its question.
- **A commit on `sdlc-release` that release didn't push** is listed and never overwritten.
- **A file only your disk has** is never proposed: a changelog or version file nobody committed is
  refused first, and so is a file that was untracked before the release and `after_bump` staged.
- **What `prepare` built** is noted on the tag only when the merged commit holds the files it was
  built from. Otherwise `prepared_stale` says so, and publish shows nothing prepared.

There is no `undo`. `/sdlc:status` shows the release in place of the next one's line, and says no
release due for what it carries, from what release last saw, never asking GitHub. What release keeps between its runs is `sdlc-release.json` in
the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, but
for the ref when a local release leaves a closed one's branch on the remote: it stays until the next
proposal, which knows the branch's commit by it, in this clone alone. A release already proposed
finishes this way even after the key goes back to `local`. As the base branch moves without you
here, publish pushes a tag the remote lacks although landed work follows it, once the remote's base
branch is where yours is.

## Retrospectives

`sdlc.py status` says **Retro due** after `retro.after_releases` releases since the last one (2
by default), or after any major release, and never runs it for you. `sdlc.py retro` counts, from
history, everything since the last `Retrospective YYYY-MM-DD` commit, or since the commit its
`Sdlc-Counted` line names (*Landing through a pull request*, *A retrospective's window*): the
changes closed and dropped (tier, impact, size, days open, the first paragraph of each problem,
what they cost), rework (each change that fixed an earlier one, as declared on its intent's
`reworks: [041]` line or by a fixed bug's `Introduced by:`, with `rework_questions` beside it: lines
an earlier change wrote that a later one replaced, found by blame and asked about, never counted;
`process.rework` splits the links by the reworked change, `by_approval` over each approval class's
closed changes in the window, and `by_version` over every declared link in history within 28 days of
the reworked change's close, by the plugin version it closed with, a version `shown` or `not_yet` as
`rate.by_version`'s), open changes and
seeds, release tags, the size of each skill, and what each change cost, from its `Close` commit's
trailers. Its `origins` count the window's closed changes by their intent's `origin:` line, each a
list of names: `host`, `self`, and `unknown` for a change with no line (every change closed before
the line existed), with `n` the changes closed; the skill reads the `host` ones as evidence from
use in another repo, and says nothing of origins when every change is `unknown`. Its `bugs` are
the bugs reported, fixed and retired in the window, by severity and
reason, the issues triage closed without a change by verdict (`triaged`), the days from report
to fix, the open ones by age, and the escapes: each introducing change with its tier, its `way`
of building (`unknown` when history doesn't hold it), its bugs
and their paths (`escaped`), and the review it got (`review`): `state` is `file` when its
`findings.md` is in history, each finding marked `names` when the bug's text cites it (its id
beside the introducing change's number or slug, or its `Class:` whole) or it holds the bug's id,
null when the bug's text couldn't be read (a fixed bug's is read as its fixing change's own
commit held the register), and `on_paths` when its `Evidence:` shares a file with a bug's paths
(null when they weren't recorded), which says only that it shares a file, never that the review
saw the bug; each escape's `named` counts the findings that name it. `state` is `trailer` when
only the `Sdlc-Findings` counts are, and `unknown`, never a clean review, when neither is. Then
how many no one tied to a change (`unattributed`); with the register on issues,
`unknown_details`, the window's fixed bugs whose `Sdlc-Fixes:` line held an `unknown` that no
entry on GitHub could fill (`count`) and `why`, beside which the bugs reported, the days to fix,
the escapes and the declared rework are lower bounds; `rate`, the escapes per closed change in this
window (with `window.by_way`, the same rate for each way: the bugs whose introducing change was
built that way, over that way's changes closed in the window, null with none, and
`window.by_approval`, the same for who approved the introducing change's landing, from its
`Sdlc-Landed: by=`: `person`, `auto`, `autopilot`, `shipped` when its commit has no
`Sdlc-Landed`, or `unrecorded` when history holds no `Close` for it, never folded together, and
`window.by_panel`, the same for the review panel the introducing change ran under, from its
commit's factory records: `chosen` for a light run whose builder skipped a reviewer and the skip
stood, `light` for one without, `full`, `by hand` with no factory run, or `unrecorded` for a run
with no depth recorded or a change history doesn't hold) and
the one
between the two retrospectives before it, by the bugs' reported dates, with a `trend` of `up`,
`down`, `flat`, or `unknown` when either window has fewer than five closed changes, and
`window.older` and `window.unplaced`, how many of this window's came from changes closed before
it or from no closed change; `rate.by_close`, the same bugs counted by the window their
introducing change closed in, whenever reported, for this window and the one before, and
`previous_at_end`, the one before as it stood when it ended, its bugs reported before then alone;
and
`rate.by_version`, by the plugin version each change closed with, the bugs reported within
`horizon_days` (28) of their change's close, a version `shown` only once its newest change closed
that long ago, else `not_yet` with the day it will be, never a rate. The report labels the table's
rate as by report date and gives the other two beneath it, comparing this window with the one
before as it ended, then saying what that one reads with every bug reported since. And `important`, the window's
Important findings with their class, beside `important_unknown`, the changes with no
`findings.md`, or one that no longer parses, whose review's `problems` say which sections, each
with its `by`. `review_sources` compares the two ways of building from the one record: for each
source (`ship`, `fresh`, then each factory role) the findings by rank, those answered `wrong`, and
the changes it reviewed, counted from every `findings.md` in the window; a change with none read
is in `review_unknown`, never a review that found nothing. The report gives one line per source.
`landing_catches` says how often a factory change's landing caught what its build rounds passed:
`reviewed`, the window's changes with any finding a factory role raised, and `caught`, those of
them with an Important finding a landing round raised, fixed or recorded, each change once. The
report gives it as `Landing catches: <caught> of <reviewed> factory-reviewed changes`.

`process.lead` is lead time from each change's `Sdlc-Lead` (see *Metrics*): per tier and way of
building, the changes, the median and the 85th percentile (nearest rank); each part's `share`,
its sum over the changes that recorded it against their leads' sum, with how many `changes` that
is; and `measured` and `unmeasured`, the changes with and without the line, which move no figure.
`ways` gives the count, median and 85th percentile for each way alone, over every tier. It sits
beside `process.cycle`'s `elapsed`, which is unchanged, and the report shows it under the *Cycle
time* table. Each week of `process.throughput` counts its changes by tier, by way (`ways`) and by
work class (`classes`, `unclassed` for a change no rule classed), every key given with its 0, and
the report's throughput table shows the last two beside *Tiers*.

`since` is the last retrospective's date, null when none bounds the window, which is then the whole
history. Each row of `changes` carries its `lines` over every commit on its branch, null with a
problem when its start can't be found; its `release`, the first release tag holding it, null while
none does, since its users haven't had it yet; its `serves`, the outcomes its intent named, `none`,
or null with no line; and its `moves`, its `**Moves O1:**` lines. The rest of `process`: `cycle`
gives per tier the median and longest `elapsed` and the median `agent` time and days open; `time`
the median clocks per tier and, over the window, their sums and `agent_share` (agent against
agent, response and away); `wip` takes each change's span as its `Close` commit's time less its
`elapsed` and gives the median and most that ran at once; and `capacity` groups the changes by how
many ran at once (`1`, `2`, `3+`), each with its `n` and medians. These four rest on the
`measured` changes alone, and are null with none. `report` is the path `retro-commit` writes the
report to. `metrics.uncaptured` counts the changes close couldn't measure, which no median holds,
and `metrics.in_change` is the rework inside each change (`first_time` per stage, `all_first` for
whole changes, and each `Sdlc-Rework` count's median), never the follow-up `rework` between
changes. A hotspot whose `lines` is null is a binary or empty file, or, with `gone` true, a deleted
one. `prose` gives each skill's `bytes` and `est_tokens`, a quarter of its bytes.

`by_way` compares the factory's changes with the person's. A change's way is its `Close` commit's
`Sdlc-Mode` alone: `factory`, `manual`, or `unknown` when it records none, never guessed from its
folder; so a change the factory built and the person shipped by hand is `factory`. Each of
`changes`, `lead` (`process.lead.ways`), `throughput` (each way's `closed`, the window's `weeks`
from `since`, or the first close, to today, and `per_week`, null with `why` `window under a week`
when the window spans fewer than seven days, where a day's changes would read as a week's), `cost`
and `escapes`
(`bugs.rate.window.by_way`) gives all three ways. `cost` gives each way `tokens`, the median of
`in + cache_read + out` over its changes whose totals came from transcripts, and `usd`, the median
dollars over its landed changes with `costs.jsonl` dollars, each with its `n` and
`missing_because`: a hand-built change has no dollars and is counted `built by hand`, never $0.
Tokens are measured the same way on both sides; dollars are never priced from tokens. The report's
*Speed* section holds a *By way of building* table of these, columns *Factory*, *By hand* and
*Unknown*, each figure followed by its `n` in brackets and `–` where it is null.

Three figures say whether the work was aimed right, each with its `n` and what it left out,
never a zero for missing data, and the report gives one sentence each, opening its *Scorecard*
(the Value band), from the
same function as the JSON. `work_mix` classes each closed change once, as its record's `work`
(`class`, the signal it was classed `by`, and `also`, the other classes whose rules applied):
`fix` when its intent's `fixes:` names a bug, its `reworks:` names a change, or a seed its `idea:`
names was a `[bug]` in the register at its base; else `capability` for `impact: breaking|minor`;
else `process` when every path it touched, past the change folders and the register, is under
`.sdlc/` (setup's `.sdlc/setup.json` included) or is the configured process, review or policy
doc; else
`debt` for a seed that was a `[nit]` or has a theme among the guide's nit themes (`docs`,
`refactor`, `robustness`, `tests`, `style`), or `impact: patch|none`. It counts each class and its
share of `n`, the changes classed; `unmeasured` are those no rule classes (an unreadable impact
and nothing else), in no share, and `mixed` those with an `also`. `time_to_users` is the median
days, to one place, from each change's `Close` commit to the creation of the first release tag
holding it, over the `n` released; a change no release holds yet is counted under `why` as
`unreleased`, one whose tag has no readable date as `no date`, and `releases` is the window's
release tags. `follow_through` scores the last retrospective's plans: the seeds its commit added
to the register, each `done` (a change in the window names it on `idea:` or `fixes:`), `dropped`
(an `inbox-commit` subject since says `Retire` with its id), `carried` (still in the register) or
`vanished` (gone with neither); and the milestones open in its direction doc, `done` when struck
Done or when every change and seed they group has closed, shipped or been dropped with at least
one closed or shipped, `dropped` when struck Dropped or Revised or when every row they group was
dropped, `vanished` when gone from the doc, unmeasured when a grouped change is
unknown, and `carried` otherwise; and the intents it proposed, each `- I<n>.` line open in its
direction doc (`intents`): `done` with the `change` when a change closed in the window or open now
names it on its intent's `proposed:` line, `dropped` with the `change` when only a dropped one
does, then `done` when struck Done, `dropped` when struck Dropped or Revised, `vanished` when gone
from the doc, and `carried` otherwise. A change whose title matches a proposal's but whose
`proposed:` doesn't name it never counts: it is named under the row's `same_title`, a question for
the person. `share` is done and dropped over the `n` scored, all three kinds together. `missing`
names each source that couldn't be read; a retrospective whose direction doc has neither a
`## Proposed intents` heading nor an `I` line recorded no intent titles, so its `intents` is null
and `missing` says so once. With no earlier retrospective `since`, `share`, `seeds`, `milestones`
and `intents` are null.

**Where the register was.** The register's history is read from where the register was each day.
The window splits into spans at each first-parent commit whose `.sdlc/config.toml` moves the
register between the file and GitHub issues (`[register] backend`), and the JSON's `register`
block gives each span's `backend`, `from` and `to`, and `switched`, the date of the first commit
in the window that put the register on issues, or null. A file span is read from git as it always
was. An issues span is read from the register's marks on GitHub, in one reading of the issue
comments a command: only a member's mark counts, and a seed counts as retired only by a
`→ retired: <reason>` line. `register.filed` counts the window's new seeds by kind, and
`register.retired` the retired ones by kind then reason, the two kinds of span summed; the bugs'
`retired`, `triaged` and `reported` are read the same way. On issues, a retrospective's commit
names its seeds on an `Sdlc-Seeds:` line, beside `Sdlc-Counted` where it is proposed, since the
commit no longer holds the register; the next follow-through reads them from that line, a seed
retired on GitHub since reading `dropped`, and with no line `seeds` is null and `missing` says
why. A milestone's seed retired on GitHub reads `dropped` too. Where changes land through a pull
request, a drop makes no commit, so `retro` reads the drops back from their closed GitHub issues
(*A drop makes no commit*): each with its tier, reason and dates, its cost counted as unrecorded,
and in rework and follow-through like any drop. Drops are listed under `unmeasured` only while
GitHub doesn't answer. When GitHub can't be read, every figure that needed it is null, never 0:
`register.unmeasured` gives each one's reason, and the report prints `unmeasured: <why>` where the
figure would be. `retro` only reads GitHub, and keeps no commenter's login. A file register that
lands locally calls `gh` not once.

Each headline says how far it can be trusted. `process.lead`, `process.escapes`, `metrics` (the
person's response and stops) and `spend` each carry `coverage: {measured, of, greyed}` (`of` being
the window's closed changes) and `missing_because`, the rest by reason, whose counts sum to
`of - measured`. The reasons are fixed words, read from what each `Close` commit carries:

- **Lead time:** `not measured at close` (no `Sdlc-*` at all), `no opened: line`, `opened:
  unreadable`, `timing failed` (` lead=none`, ` lead=bad-opened`, ` lead=failed`), or `closed
  before lead time was recorded`.
- **The person's minutes:** `not measured at close`, or the reason a `Sdlc-Coverage: none:` gives
  (`no transcripts for this repo`, `metrics.transcripts is off`). `process.response` gives the
  same per tier, over every change of that tier, so the scorecard's median response says why it
  is null even when no change was measured.
- **Spend:** its `why`.
- **Escape rate:** none; it rests on every closed change.

`greyed` is true when fewer than half the window's changes are measured. The report's Trust band,
after the pillar table in *Scorecard*, gives one *Coverage* line per headline, giving the changes it
rests on and why the rest are missing. A greyed line is in italics and ends `a hint: under half the
changes`.

`process.underneath` is what the changes ran on, from their `Sdlc-Runtime` (see *Metrics*), for
this window (`window`) and the last one (`previous`): each of `claude`, `models` and `plugin` as
`{value: changes}`, and how many changes `recorded` the line and how many didn't (`unrecorded`). A
change closed before the line gives its models from its `Sdlc-Role` `model=`, and counts as
unrecorded. `changed` says, per dimension, whether the values differ, and is null when either side
recorded none. The last window runs from the retrospective before this window's boundary (the
start of history with only one) to it; with no retrospective `previous` is null. The report's
*What changed underneath* line, after the coverage lines, gives each dimension against the last
window and says which changed. It is read from history alone: retro reads no transcript and runs
no `claude`.

`process.window.factory` counts the window's changes with `Sdlc-Mode: factory`, and
`mode_unknown` those with no `Sdlc-Mode`. With no factory change, `process.landing_catches` is
null and the report says `No factory changes in this window.` in place of the catches line,
naming the changes with no way recorded. In a host without `[cases]`, neither `retro` nor its
report mentions the skills' cases, which belong to a repo with a suite (this plugin's own, or a
host's `[cases]`); `prose` leaves out ship's branch for them there. Where the factory is in play
(enabled for the repo, or the plugin's own), `prose.factory_skills` sizes the factory's skills the
same way, each `SKILL.md` and its `branches`, its `script_calls` counting `factory.py`'s.

Its `surface` is how much of the plugin the window used, read-only like the rest. `items` lists
every skill, every `sdlc.py` command and every config key, built from the code as it runs, never
from a list kept by hand, with the factory's skills and `factory.py` commands (`plugin:
"sdlc-factory"`) when the factory is enabled or the repo is the plugin's own. Each item has its
`uses` and a `state`: `used`; `unused`, only where a record could have shown it; or `unmeasured`,
with its `why`, where none could: a skill that runs outside a change's sessions (`/sdlc:idea`,
`/sdlc:status`, `/sdlc:release` and the rest, whose sessions no `Close` commit measures), and a
command only such skills run (`runs outside a change's sessions`); a command no skill's bash runs
(`no skill runs it`); or a skill or command when no change in the window recorded its kind of
line (`no change recorded it`). A command's call sites are its skills' files, and a side file
that runs apart from its skill is a site of its own: `/sdlc:intent`'s `batch.md` never enters a
worktree, so a command only a batch runs is unmeasured even when `/sdlc:intent` was recorded. A
command nothing called is `unused` only when one of its own callers that records its calls, a
skill that runs in a change's sessions and whose bash runs the command, ran in the window; when
none of them ran it is `unmeasured` (`no skill that records its calls ran`), and in a window
whose changes carry no
`Sdlc-Skill` line, where no one can tell whether one ran, `no change recorded it`. The skill
itself is still measured by its own runs. A skill's use is the runs on its `Sdlc-Skill` lines, a
command's the calls on the `Sdlc-Tool` lines naming it (`Bash:sdlc.py:<command>`, or
`PowerShell:sdlc.py:<command>` where Windows gave a session that shell), never `Sdlc-Calls` on
top. A key's use is
the base branch's `.sdlc/config.toml` setting it, a default alone being no setting, and its
readers' uses: each `sdlc.py` command that reads it by name, through every function it calls
(`load_config()` included, so `git.base` and `git.push` are read by every command that loads the
config), and each skill whose files name it as `section.key`. A key a command reads carries
`read_on`: `every run` when some command reads it at a site no branch, loop, handler, later
`and`/`or` operand, comprehension or lambda holds, before any exit, in a function the command
reaches by calls made the same way; `branch` when its commands read it only otherwise (a function
reached only by being mentioned, a callback or a dispatch table, included). The report's
*Simplicity* counts each. A key is `unused` when a reader a
record could show didn't run, or nothing reads it; `unmeasured` when every reader runs where no
record shows it (`read only where no record shows it`), or no change recorded a reader, or no
recorded caller of its commands ran, each with that reader's why. The
factory's supervisor keeps a change's typed `/sdlc-factory:build` or `land` but none of its calls,
so a command only those skills run is unmeasured; one an agent ran is still used. `share` is used
over used and unused, per kind (`skills`, `commands`, `keys`) and `overall`, the unmeasured in
neither, beside `coverage` and `missing_because`: the window's changes whose `Close` carries
`Sdlc-Skill` or `Sdlc-Tool` lines. `retire` names each item unused in each of the last
`RETIRE_AFTER` (3) windows that measured it, the current one first: a window that couldn't
measure it (`no change recorded it`, `no skill that records its calls ran`) is passed over, an
item whose use no record ever shows is never named, and the walk back stops for a kind at a
window closed before that kind was counted. Its `windows` says how many windows the answer
rests on, the windows actually read:
below `RETIRE_AFTER` when every item was decided early (each used, or never a candidate), and no
candidate is hidden then; with fewer than three measured, it names nothing. `footprint` is what
setup left: the paths `.sdlc/setup.json`'s
`created` names, the keys the config sets, and the lines of the tracked files under `.sdlc/` but
the change folders, `retros/` and `reports/`, all on the base branch; with no `setup.json` it is
null and `why.footprint` says so. `growth`, in the plugin's own repo only (null elsewhere, with
`why.growth`), is one row per release tag in the window and the tag before the first: `skills`,
`commands`, `keys` (from that tag's `setup.json`) and `doc_lines`, each read at the tag and null
where it can't be, their `change` since the row before, and `capability`, the `breaking` and `minor`
changes between the two tags. `docs/FEATURES.md` maps the features these count.

Its `architecture` is where the code is going, from git alone, for any language. Each closed
change carries `added`, `deleted` and `by_kind`: its lines and files as `code`, `tests` or `docs`.
A path is tests when a directory in it is `test`, `tests`, `spec` or `__tests__`, or its name
matches `test_*`, `*_test.*`, `*.test.*` or `*.spec.*`; docs when it ends `.md`, `.rst`, `.adoc` or
`.txt` or sits under `docs/`; code otherwise. `retro.test_paths` and `retro.doc_paths` replace
either rule, and `kinds` says which held. `size` is each tier's medians over the window.
`hotspots` (the files the most changes touched, with the lines changed and the file's size) and
`co_change` (pairs of files three or more changes touched together, leaving out a change of more
than 50 files) read the last 30 closed changes, past the retrospective (`lookback`), since one
window is too few to show structure. Each is ranked apart per kind, ten to a list, so docs and
tests never crowd code out: `hotspots` under `code`, `tests` and `docs`, and `co_change` under the
kind both files of a pair share, or `mixed` for a pair across kinds, such as a code file and its
test. `largest` is the ten largest text files and `totals` each
kind's files and lines, each now and at the last retrospective, with the growth between. Nothing
times the gate: a host that wants it, or complexity or dependency cycles, names a command in
`retro.indicators`, run as `retro.evidence` is (with or without a product doc, stopped after 60
seconds, kept up to 20,000 characters), one row each in `host`, in config order.

An indicator's output is read as rows when every non-blank line of its stdout is one JSON object
(JSON Lines) with a `name` (a non-empty string on one line, at most 200 characters), a `value` (a
finite number, never a boolean) and, if it likes, a `unit` (a string on one line, at most 40
characters, or null, never `—`, which the report writes for none); neither the name nor the unit
may start or end with a space, or it would read back from the report as another row. Any other key
is kept as `extra` and never rendered, and a row is known by
its `name` and `unit` (a missing unit is `""`). For example
`{"name": "src/drafts.py::save", "value": 3, "unit": "commits"}`. Its `host` row then holds
`rows`, each with its `name`, `unit`, `value`, `extra`, `last` (the same row's value in the last
retrospective's committed report, read back from its `## Indicators` table, null with no
retrospective, no report, no such row or the row twice) and `change` (`value − last`, to three
decimal places, null with no `last`), with `output` null and `not_rows` null. Anything else
passes through as before, `output`, `exit`, `error` and `truncated` kept, with `rows` null and
`not_rows` saying why: a line that isn't such an object, no line at all, a row twice, an output
cut at the limit, a non-zero exit (`failed: exited N`) or a timeout (`timed out`). Plain text
never breaks: it just stays out of the report.

Its `tests` is what the report's Tests table and `/sdlc:retro`'s survey line read. `times` comes
from `retro.test_times`: commands each printing a JUnit XML report of the suite on stdout, the
format nearly every runner can write (pytest's `--junitxml`, jest-junit, go-junit-report,
Surefire, Gradle, cargo-nextest), so the plugin never learns which runner a host uses. A command
may run the suite, `cat` a report the gate left, or fetch CI's. Each runs as `retro.evidence` does, but stopped after 600 seconds rather
than 60 and kept up to 5,000,000 characters rather than 20,000; a report cut at that limit is a
failure, never read in part. Every `<testcase>` is read at any depth, its id `classname::name` (or
`file::name`), its `time` in seconds (a missing, unreadable or zero `time` is `untimed`), and a
`<skipped>` child counted apart and never timed. The cases of every command are pooled. `state` is
`unset` with no command, `failed` when no command gave a test case (each row in `commands` says
why: its exit, a timeout, a cut report, or XML that doesn't parse), and `ok` otherwise, with the
counts, the total `seconds`, the `median`, the ten `slowest` with each one's share of the total,
`slow`: those at least ten times the median and at least a second, and `files`: the ten files by
seconds, each case summed under its `file` attribute, else its `classname` as the report gives it,
never turned into a path, with the file's `cases` (skipped ones counted), `seconds` and `share` of
the total. No command's output is kept. `drifted` reads the same 30 changes as `architecture`: a test file still on the base branch
whose last change also touched code files it loads, which three or more later changes moved
without it, with that change, the code and how many `later` (null with no base branch). A test
loads the files its text on the base branch names (`sdlc.py`), and those whose stem an import
line names (an `import`, `from … import`, `require(…)`, `use` or `#include`), and through each
test helper it loads, that helper's. A data file under the tests (a golden, a fixture, a prompt:
`.json`, `.txt`, `.md`, `.yaml` and the like) loads nothing and never drifts, since an exact test
against it fails when its code's output moves. `due` is true when any test is `slow` or
`drifted`, and `/sdlc:retro` then ends with a line pointing at `/sdlc:survey`, which reads the
tests and the code they pay for (*A survey of tests and structure*, below). The retrospective
never edits or deletes a test; pruning is a later change, reviewed at ship. A test a newer one
repeats, or one that passes for the wrong reason, is in `unmeasured`: it needs per-test coverage
or mutation results no host records here.

`sdlc.py retro`'s JSON run also keeps that reading in the git common dir
(`sdlc-retro-tests.json`, state like the CI cache, never in a tree): its day, `state`, `tests`,
`seconds`, `files` and, for each command that failed, only its kind of failure (`exited N`,
`timed out`, `could not start`, `truncated` or `not JUnit XML`), never its output, its stderr or
a test's id. With `retro.test_times` unset it keeps nothing. The report's `## Tests` section
renders that reading when it is the report's own day, as a table headed
`| Test figure | Value | Last retrospective | Change |`: `Cases`, `Seconds`, then `Seconds: <file>`
and `Share: <file>` for each of `files`, each against the last retrospective's report, which the
next one reads back.
With `retro.test_times` unset, no reading kept that day, or a failed one, the section is one
sentence, a failure's naming each command's kind of failure alone, and never an old figure: run
`sdlc.py retro` on the day of the report.

`tests.failures` says when each of the ten `slowest` tests, and each guard test `retro.guards`
names, last failed in a recorded gate. The JSON run also keeps the reading's test cases, each
case's id, file, seconds and whether it was skipped, with the day, in `sdlc-retro-cases.json` in
the git common dir (state like the CI cache, never in a tree); a `failed` or `unset` reading
leaves the kept one as it was. A guard entry names a case when it is the case's id, or the start
of the id with `::` or `[` right after it (`tests.test_drafts` names every case of that class;
`tests.test_drafts::test_keeps_one` that case and each of its parameters). A failed gate attempt
names a case when the case's name and its file's stem, or its classname's last part where the case
names no file, both stand as whole words on one kept line of the attempt's output. Each row gives
the `test`, its `file`, whether it is a `guard`, `failed`, the recorded gate attempts naming it,
and `last`, the change holding the newest of them, its close day and the `claude` and `models` it
ran on (null with none). A guard no kept case matches is a row with `state: unmatched`. `coverage`
counts the gate attempts recorded, those failed and those naming a test, and `note` says the
figures undercount: a failure fixed before a gate, or found outside one, leaves no record, a gate
keeps only the last lines of its output, and a test another test's output names is counted too. A
test with no recorded failure is never called useless, and the list never holds every test that
never failed. `state` is `unset` without `retro.test_times`, `none` with no gate attempt
recorded, else `ok`. The report's `## Tests` section renders these after the times, as a table
headed `| Test | Guard | Recorded gates failed | Last failed | Claude Code | Models |`, over the
cases kept on the report's day, then the coverage and the note. Both read the change records'
file (`sdlc.py records`), rebuilt first when stale; with `retro.test_times` unset, no cases kept
that day, or no gate attempt, one "Nothing recorded" sentence.

A suite that runs near the 600-second limit is better read from a report it already left: name a
command that prints a kept report (a by-hand run's, the gate's or CI's) rather than one that runs
the suite. That command should exit non-zero when the report is missing or stale, so the reading
is `failed` and never old figures. A trend across reports means something only between reports
from the same kind of run: a full local run, a gate's run under coverage and a CI run on other
hardware each time the suite differently.

Its `spend` sets what each closed change in the window spent beside its size. Each change's row
(printed only with `--metrics`) holds its tier, its added code lines, how many of them are line
comments, its agent `out` tokens, the person's `words` per stage, and its tool calls and their
errors. A comment is told by line alone: an added line in a code file whose text starts with its
suffix's marker (`#` for `.py .sh .toml .yaml .yml .rb`, `//` for `.js .ts .go .rs .java .c .h
.cpp .swift .kt`, `--` for `.sql .lua`, `<!--` for `.html`), never parsed, so a docstring is code
and a `#` line inside a string is a comment; prose is never counted, and a suffix with no marker
is counted as `unknown_lines`. `tiers` gives each tier's median comment share, `out` tokens per
added code line and tool calls per added code line, over the changes that have each, and none
for a tier with fewer than three; `outliers` names each change more than twice its tier's median
on any of them, with by how much. `tools` ranks the window's tool names by calls and by errors,
each with its error share and the changes it was called in. A change whose `Close` commit carries
no `tools=` or `words=` (closed before they were counted, or measured from history alone, with
`metrics.transcripts` off) is `recorded: false`, counted in `unrecorded` with its reason in `why`,
and is in no call figure: its comment lines still count, since git gives them.

Its `autonomy` is how often the factory needed the person, read from the records each factory
run left in its change's own commit (`decision.md`, each `decision-<n>.md` a restart kept,
`decisions.md` and `runs/mended`), never from a trailer, so it counts every factory change in the
window, however long ago it landed. `factory` and `by_hand` say how many of each closed; a change
built by hand (no `decision.md`) is in no other figure, never a zero. Every figure carries `n`, the
count it is over, and a rate or per-change figure is null when `n` is 0. `escalations`: the
`DECISION: ESCALATE`s, current and archived (`total`), the changes with any, and `per_change`; a
decision file no answer reads leaves its change out of `n` and is a problem naming the change and
the file. `asked`: the questions the person answered, `blocking` decisions, `default`s they kept
or changed and `look`s they cleared, and `per_change`; `questions`, their sum, split three ways,
each summing to it, commonest first: `by_role`, the agent that raised each, from its ledger
line's source; `by_round`, `first` for round 1 and `later` after it; and `by_reason`, the word an
agent gave inside its line's brackets (`spec`, `policy`, `scope`, `version`, or `other`), `look`
for a look, and `unknown` for a line with none, as every line filed before reasons were kept has.
`kept_default`: `rate` is kept over kept
and changed; `confirmed`, the defaults the landing's one yes confirmed, and `settled`, those the
approver settled, sit beside it and never enter it. `auto_landed`: from each change's own
`Sdlc-Landed`, `auto` (the landing's WAIT approved itself), `person`, `autopilot` (the factory's
autopilot landed it while the person was away), or `shipped` (no line: shipped by hand), with
`share`, auto over `n`; a ledger line autopilot answered (`→ decided by autopilot:`) is counted
apart as `autopilot` in each of the ledger's counts, never as asked, kept or changed.
`spurious_stops`: the mends, the one stop a run clears
without the person, a build's (`build`) apart from a landing's (`landing`), the changes with any,
and `per_change`; then `by_cause`, the mends by the cause the factory recorded for each in
`runs/mend-causes` (a session that ran nothing, a record that can't be trusted, verdict or
decision lines, an arbiter's unread answers and the rest), a mend with two causes counted under
each and a mend recorded before causes were (no line) as `unknown`, and `by_role`, the same mends
by the role mended; each commonest first. The causes a judged citation gave (`read-cited`,
`never-run`, `no-exit`, `red-run`, `part-run`, `refused`, `hook-refused`, and `copied`, a reply
that repeated the one it replaced) come only from changes built before 642, when the factory still
judged a report's citations. Then `never_ran`, from those changes alone, the mends a citation
never run stopped: `mends`, `by_role` (from
`runs/mend-causes`, so a change from before counts too), `by_shape`, their refused citations by the
shape the factory recorded for each in `runs/never-ran.jsonl` (`inside` a call the script couldn't
read, `pipe`, `chain`, `cd`, `alike` a command it ran with other arguments, `unseen` none of these,
`other` a name it doesn't know), each commonest first, and `unshaped`, the never-run mends with no
line there, as every mend from
before the file was kept has. `record_findings`, beside them: `count`, the reviewers' `- CHANGE:`
lines (in each `reviews/<round>/<role>.md`, never the arbiter's `verified.md`) that name an
evidence record (a path ending `.evidence.md`), where a report's false claim is caught now; the
`changes` holding any, and `n`, the factory changes read, a change with none counted 0. `looks`: `seen` (answered `seen`,
the answer before 465), `checked` (words of the person's own), `accepted` (`accepted as built`),
`filed` (`file as …`), `fixed` (`fix: …`), `open` and `autopilot` (a look autopilot answered
before it stopped answering any), with `seen_share`, over every answer but `open` and
`autopilot`. `overturned` counts the approver's settled calls the person overturned, out of
those they saw: `n` is every ledger line marked `- SHOWN AT LANDING` (a settled call the landing
showed them, marked when they land it) or `- OVERTURNED:` (one they overturned with
`/sdlc-factory:decide NNN D<n>`), `count` the overturned, and `rate` the share. A window with
neither mark, every change from before the marks were kept, has `count` and `rate` null and its
`unmeasured` set, never zero, and is in `unmeasured`, as a factory stop that cleared with nothing
changed is.
`autopilot_overturned` counts autopilot's calls, each `D<n>` its change's `runs/autopilot.md`
records as `decided by autopilot:` (the last line for an id), by the landed ledger's line for it:
`stood` while it still reads `→ decided by autopilot:` or the person's `→ decided:` with the same
answer, `overturned` by the person's `→ decided:` with another, and `unread` for anything else (the
line gone, open, or another mark); `rate` is overturned over `n`, stood and overturned, and
`missing` names what it can't see, a later change's reversal of a landed call. The report's
*Autonomy* section shows each, with its `n`.

Its `spec` is where the window's Tier 2 specs failed: each closed Tier 2 change's `Sdlc-Spec`
(`source: trailer`), or, for a change closed before the line, the same figures worked out from its
own commit by close's own reading (`source: history`), a hand spec's `spec_hash:` drift included. A
change whose commit holds no `spec.md` is
counted under `missing_because`, never as a 0. `n` and `from_history` say what it rests on.
`where` counts the changes that failed `at_yes` (revised), `in_build` (an untestable requirement,
or an escalation or restart citing one) and `after_yes` (drifted). `by_tier`, `by_band` (by
requirement count: `0`, `1-5`, `6-10`, `11-20`, `21+`) and `by_model` each give a group's `n`, and
`revised`, `drifted`, `untestable`, `escalated` and `restarted` as a share with its own `n`, the
changes in the group that recorded that field, and `drift_median`; each is null when its `n` is 0.
Each change's own row, `changes`, is printed only with `--metrics`. The report's *Quality* section
shows it as *Specs*.

Its `cost` is what the window's factory runs cost, read from each closed change's own commit and
each dropped change's tip (`runs/costs.jsonl`, and `runs/ejections.jsonl`, which a landing train
writes in each change it puts back). Every row a factory run writes names what it was for, its
`purpose`: `spec`, `build`, `rework` (a round after the run's first), `gate-fix`, `mend`,
`rerun` (the same step for the same agent in the same round, again) or `land`. A row's dollars are
the change in its session's running total, so a resumed builder counts once. Each row lands in one
part: `untagged` (a row from before purposes, never waste), `dropped` (any row of a dropped
change), `ejected` (a landing's run that ended by an ejection), or its purpose; `rework`,
`gate-fix`, `mend`, `rerun`, `ejected` and `dropped` are waste. `per_change` gives each tier's
`n`, and the median and total of `usd` and `minutes`, over the landed changes that report
dollars. `per_version` splits the same changes by tier and then by the plugin version each was
closed with, its `Sdlc-Runtime` `plugin=` (see *Metrics*), each group in `per_change`'s shape.
That is the version at close alone, so a change that spanned an upgrade counts under the later
one. A line naming more than one version, which close doesn't write, is `mixed`, and a change
that recorded none is `unrecorded`. `waste` gives the waste's `usd` and `minutes`, what they are
of, their `share` and `minutes_share` (null with nothing to divide by), `n`, and every part's
`usd`, `minutes` and `runs`, over the changes, landed and dropped, with dollars and no untagged
row. `by_role` and `by_model` split every run's dollars and minutes; `unknown` counts the rows
with no dollars and `untagged` the rows with no purpose. A change with no dollars is in no
figure, never a $0: `cost` and `waste` each carry `coverage` and `missing_because`, under `built by hand`, `no agent runs
recorded`, `no cost reported`, and, for `waste`, `runs recorded before purposes`.
`waste.rework_causes` splits the `rework` part by what sent the build back, from the records alone:
a `rework` run is shared among the reviewer roles of its round's `- KEPT:` lines in
`reviews/round-<N>/verified.md`, by line count (`- DROPPED:` lines never count, and a role no
reviewer has is `other`); a later round's `decided` run is wholly `answer` (a ledger answer, the
person's or autopilot's) and its `direct` run `direction`; and a later round's `build`, `review`
and `arbitrate` runs are shared equally among the `rework`, `decided` and `direct` runs that sent
the round before back. What the records can't say is `unattributed`, never dropped. Shares are
whole micro-dollars and ten-thousandths of a minute, leftovers to the largest remainders, so they
sum to the run. Its `causes` give each cause's `usd` (to six places, so they add up to the
`rework` part), `minutes`, `runs`, `rounds` (each change's round sent back that gave it a share;
a share no round sent back counts in none) and `changes`, over the same changes as `waste`; its
`n` is those with a rework run, and a change is measured when none of its rework is
`unattributed`, else
missing under `runs recorded before rounds`, `no arbiter record` or `no round sent it back`.
`changes`, each change's own figures, is printed only with `--metrics`. The report's *Coverage*
lines say how far `cost per landed change`, `waste share` and `rework by cause` rest, and its
*Cost* section shows the figures: the split by plugin version at close as a table after the
tier's, or a line when no change recorded its version, and a `Rework by cause:` line after the
waste share.

Its `pipeline` is where the factory's pipeline spends time and takes risks, read from the records
each factory run left in its change's own commit (the gate records `build/round-<N>.gate.md`,
`build/land-<n>.gate.md`, `build/patch-<k>.gate.md` and `build/land-<n>.build.md`, `runs/step.md`, `runs/land-step.md`, `runs/land-train.md`,
`runs/land-times.jsonl`, `runs/ejections.jsonl`, `runs/machine-waits.jsonl`,
`runs/machine-use.jsonl`, `build/land-accept.md` and `conflicts.md`) and from its `Sdlc-Landed`. `factory` and `by_hand` are as in `autonomy`; a change built by hand is in
no other figure but `classes` and `unknown`, which count every change. Every figure carries `n`, and a rate, share, median or percentile is null when
`n` is 0. `gates.window` and `gates.previous` (the window before this one; null with no
retrospective before it) give the `round` and `land` gates' attempts, each its `seconds` and
`wait` (the slot wait and any memory wait before it, each attempt's `Waited:` line) as `n`, `median`
and nearest-rank `p85`, and `round_check` the same over the round attempts that ran
`commands.round_check`, or `commands.round_remote` (their `Scope: round` line; where it ran is
the `Remote:` line's, since 572); an attempt from before `Waited:` counts in
`seconds` alone, and the hand gate's `build/gate.md` is in neither. `patch` gives the same over
a patch round's gate attempts (`build/patch-<k>.gate.md`), and `build` over the slow gate's, the
base branch's `[commands] build` run at a train's tip (`build/land-<n>.build.md`), each apart
from `round` and `land`. The round gates' `from_check`
counts the attempts taken from a `factory.py check` (their `From: check` line, *Configuration*),
which are in neither `seconds` nor `wait`: that run's time is the builder's own. `accepts` is the
acceptance checks' times: `seconds`, over each check's line in `build/land-accept.md` that kept
its seconds; `untimed`, the lines written before they were, in no figure; `step`, the landing's
`checks` steps in `runs/land-times.jsonl`; and `slowest`, the ten checks with the highest median,
each its `change`, `name`, `median` and `n`. `machine` is those changes'
waits for the machine, by step and by cause, from `runs/machine-waits.jsonl`, and `use` what
each kind of step used against the share it was given, from `runs/machine-use.jsonl` (*Metrics*),
each step's `cpu_per_run` its CPU seconds over its runs. Each change's machine is its `Close`
commit's `Sdlc-Machine` class: `classes` lists the window's, each with its `cores`, `mem_gb`,
`arch` and `changes`, and `unknown` counts the changes with none (closed before the line, or read
only in part), never folded into a class. Each gate kind gains `core_seconds`, its attempts'
seconds times their change's cores, over the attempts whose cores are known, and the gates, the
waits and the use gain `by_class`, the same figure per class and `unknown`, only when their rows
span two or more. `gates.mix` holds a note per gate kind whose median moved 20% or more since the
last window while either spans two or more groups: the move, each class's own move, and `mix`:
true when no class moved as far the same way (a trend the machine mix made rather than the
process), null when no class ran in both windows (whether the mix made it can't be told), else
false. Every note carries each window's `shares`, which the report prints unless `mix` is false.
`round_check`, over the landed
changes whose round gate ran a round check (`changes`, `n`): those a landing's gate then ejected
(`missed`), their gate ejections (`ejections`) and `rate`. It is an upper bound on the round
check's misses: a train's prefix can fail on two changes meeting as well as on a test it skipped.
`red_gate`: the round gate files (`builds`), those with any
failed attempt (`red`), and `rate`. `landing` is over the factory changes a factory landing made
(with a `runs/land-step.md`), its `coverage` and `missing_because` under `built by hand` or `no
landing record`: the landing gates' attempts (`gates`, `total` and `per_change`); `ejections` by
cause (`gate`, `review`, `refusal`, `stop`, `patch`, `marshal`), with a `total` and the changes
with any;
`bisections`,
the distinct red gates over a prefix of more than one change, which a train must bisect, counted
once though every change in the prefix names it, with `per_change`; `base_moves`, each change's last
`MOVES:` (a train change's is its train's: the moves seen while landing, not a train total), with
`per_change` and the changes with any; `accept_stops`, the attempts in `build/land-accept.md` a
person ran (at the landing's Step 3, behind a train's `accept` stop, or after a check that ran out
of time as stacked), each a stop for the
person, with `per_change` and the changes with any (an attempt run unasked isn't counted: the
build's `precheck`'s, run or held, marked `By: precheck`; the train loop's, on a change as stacked,
`By: train`; autopilot's, after its train begins, `By: autopilot`; a loop's attempt recorded before its
`By:` line existed can't be told from a person's, and is counted); and `conflicts`, the landing's
resolved conflicts (`landing`) and the files ship's `conflicts.md` names (`ship`); and `gated`,
how the landings were gated (484): `kinds`, each `Sdlc-Landed` `gate=` (`full`, a `land_remote`
pass included, `reused`, `rest`, `train`, `pr`, `none`) over the factory's landings, and `unknown` for a
line without it, every landing from before; `alone`, the landed changes in a train of one
(`TRAIN: 1 of 1`) of those with a train line, a train of two whose mate was ejected reading
`1 of 2` and not counted (a known undercount); `seconds`, the median seconds of the landing gate
attempts that ran, `check`'s and `land_rest`'s apart, each over attempts run here alone, and
`land_remote`'s, the full attempts a `land_remote` decided (their `Remote: land_remote` line,
572), whose time is mostly a wait on the remote and so moves neither the others nor the estimate
(a reused gate ran nothing and adds none, and a bisected prefix's `bisect_check` or
`bisect_remote`, or a pull request gate's `pr_rest`, counts in none); `saved_s`, an `estimate`: `reused` times
`check`'s median, plus `rest` times `check`'s less `land_rest`'s, null when a median it needs is
unknown; and `ready_wait`, the median `Sdlc-Lead` `ready_wait` for the changes that landed alone
and in trains of two or more, so a later retrospective can say how often the reuse fired, the gate
time it saved, and whether changes landed alone sooner; and `signals`, what made those landings
ask (817), from each `Sdlc-Landed` `signals=`: `raised`, each signal kind by how many changes
recorded it (`cases` only in a repo with skills' cases); `clearing`, the running count of what would have had nothing left to ask as kinds
are removed one after another, each step the kind whose removal clears the most changes that
raised any, a tie going to the kind earlier in the factory's order, or, where no one kind clears
another, the pair that clears the most (an assumed default raises `open` and `assumed` together),
each step its `kinds` and the running total `cleared`, for at most seven steps; `none`, those
recorded with no signal; and `unrecorded`, a line without the field or with `unknown`, every
landing from before among them, never none; the report says it on its `Landing signals:` line,
after `Landings gated:`. `depth`: the runs whose last `runs/step.md` says `DEPTH: full` or `light`, with
`share`, full over both; a run never lightens, so its last reading is its deepest, and a run from
before the line is in `missing_because` as `depth not recorded`, never light. `unreviewed`: over
the landings `Sdlc-Landed` says were the factory's (`auto`, `person` or `autopilot`), those whose
`unreviewed=` is a count above 0 (`with_paths`, and `paths`, their sum), `unknown`, or 0
(`none`); a landing from before the field is missing, `unreviewed not recorded`. Mends aren't
counted here: `autonomy.spurious_stops` gives them, a build's apart from a landing's. `changes`,
each change's own figures, is printed only with `--metrics`. The report's *Speed* section shows the
gates, the landing and the waits for the machine, and its *Quality* section the red gates, depth and unreviewed landings, with
no factory change a sentence saying so.

Its `simplicity.workarounds` counts what the process didn't plan for, from history alone, so
nobody logs a workaround by hand. Every first-parent commit on the base branch in the window (from
the last retrospective, else the commit that first added `.sdlc/config.toml`, to the tip) is a
closed change's own (from where it started to its commit), a command's (`Close`, `Drop`, a
register commit whose every `; ` part is `File`, `Retire`, `Update` or `Triage`, `Release X.Y.Z`,
`Retrospective YYYY-MM-DD`, or setup's and uninstall's own subjects), or outside the loop:
`hand_record` when it touches a record (a change folder or the register, a retrospective's report,
`.sdlc/setup.json` or `.sdlc/last-id`), `outside` when not, each listed by its short sha and
subject over `n`, the window's commits. `restored` lists each register entry a commit in the
window added back after an earlier commit removed it, over the entries the window added. A closed
change whose start can't be found claims only its own commit, and the commits before it back to
the last `Close` or `Drop` are `unknown`, never outside, with a problem naming the change; each
of the three counts is over `n`, and null with its reason when the window has no commit.
`overrides` is read from each closed change's own commit and each dropped change's tip, over the
changes a factory run built (`n`): `ejections`, the landing train's ejections by `cause` (`gate`,
`review`, `refusal` or `patch`; a `gate` one is a fault the train found, not the person's call,
and a `patch` one the train's patch rounds stopping for the person), `stops`,
the trains stopped, each once by the `train` its rows name (a row from before rows named their
train counts once per change), and `fixes`, the fixes the person asked for at landing
(`build/land-<n>.ask.md`, which a landing from before the patch round wrote; the landing no longer
edits code, so a change since counts none there). A stop before any change was committed records nothing. Each count is
null, never 0, when its `n` is 0. It is a reading, not a guard: a hand commit worded as a
command's counts as the command's, and an edit to a change's own records on its branch is the
change's, which `unmeasured` names.

Its `simplicity.subtraction` asks what could go, from history alone. `repeats` lists each path
that 3 or more of the window's closed changes touched with close dates at most 7 days apart, as
`{path, changes, days}`, leaving out records, the register, `.sdlc/setup.json`, tests and, once
the window has 6 or more changes, any path more than a third of them touched (a hotspot's); its
count is over `n`, the window's closed changes, and null under 3. `chains` lists each run of two
or more declared rework links (C `reworks` B, which `reworks` A), oldest first; blame's questions
are never one. `rules` gives `{kind, at_start, at_end, added, removed, missing_at}` for
`review_bullets` (the review doc's `- **lead**` bullets), `host_rules` (the policy and process
docs') and `required_fields` (the `<…>` prompts in `.sdlc/templates/`' `intent.md`, `spec.md` and
`plan.md`), counted at the window's start (the last retrospective, else the commit that first
added `.sdlc/config.toml`) and at the base branch's tip by `git show`, each item added or removed
named. A file missing at one end counts 0 there, and with no start `at_start` is null with its
reason. In the plugin's own repo, the guides and `templates/` are counted too. Which rule caused a
stop, and which of `start`'s refusals fired, no record says: both are in `unmeasured`.

`/sdlc:retro` makes five passes over that (cost, architecture, process, product, direction),
turns every finding into a seed, an intent title or a reason for dropping it, and after one
approval rewrites the direction doc (`docs.direction`), the product doc's outcome lines when there
is one, and appends the seeds. It also re-ranks the register for the new direction: the same
approval sets `Priority: high` or `low`, removes a `Priority:` that no longer holds, and gives an
unthemed entry a `Theme:`, on open ideas and bugs only (never a nit, or an entry being built), and
names the seeds it judges no longer wanted for you to retire with `/sdlc:idea`. `sdlc.py
retro-commit` commits those files and nothing else, as the next retrospective's boundary (where
`land` is `"pr"`, it proposes them: *Landing through a pull request*, *A retrospective's window*).
`retro-commit --from <file>` makes the seeds' and the re-rank's edits itself, from an edit file
(*Filing, changing and retiring an entry*, above), and removes the file. Either way it refuses a
register entry removed or changed beyond those two lines. With them it commits a report it writes
itself, `.sdlc/retros/<date>.md`, rendered from `templates/retro.md`: its figures from history, and
its *Insights* from the answers approved at the retrospective's question.
After the window's sentence it opens with the scorecard (`## Scorecard`): the Value band (work mix,
time to users, follow-through), the pillar table, and the Trust band (the *Coverage* lines, *What
changed underneath*, and the signals no record holds). Then `## Insights` (below). Each pillar's
figures then follow in a
section of its own: *Speed* (cycle time per tier, changes closed per week, where the time went, how
many changes ran at once and what that did to them, the *By way of building* table and the
pipeline's gates and landing), *Quality* (escapes, who found what, rework, and the pipeline's red
gates, depth and unreviewed landings), the host's *Indicators*, *Autonomy*, *Cost*, *Spend* and
*Simplicity* (the workarounds; in the plugin's own repo, its surface's share, retire candidates,
footprint and growth too, never in a host's), and last `## Hosts`, which in your repo is one line
saying other repos are read only in the plugin's own repo. An override of `templates/retro.md`
without `{{hosts}}` renders as before.

`sdlc.py retro`'s `hosts` is `{"state": "unmeasured", "why": "read only in the plugin's own repo"}`
in every repo but the plugin's own, which reads no other repo. There, with a host list (below),
it holds the counts from the listed repos' history, apart from every other figure; with no list it
is `unmeasured`, `why` `no host list`. Its `versions.setup_recorded` counts the hosts by the
version their `.sdlc/setup.json` last recorded, which is not the version a host runs (one reading
the plugin in place runs the clone's), so no host is called behind on it. Each host is read at the
newer of its base branch and that branch's remote-tracking ref: `hosts.read.at` counts the hosts
read at each (`remote`, `local`), and `hosts.read.local_why` the local reads by why (`ahead`, the
local base has commits the remote lacks; `no-tracking`, it has no remote-tracking ref).
`hosts.read.unlisted` counts the installed repos the list doesn't name, and `hosts.busiest` gives
the host with the most closes and its medians by way, never its name. The scan
never fetches; `sdlc.py hosts --fetch`, run by you alone, first fetches each host's base branch
into its remote-tracking ref, nothing else, so the next retrospective reads it as its remote has
it.

**What Claude Code offers: `sdlc.py harness`.** Run by you alone, never by a skill, the
retrospective, the gate or CI, and in neither the read-only list nor the allow rules: it writes
`.sdlc/reports/harness-<YYYY-MM-DD>.json` in the main checkout, under the folder's own `*`
`.gitignore`, so a snapshot is never committed. It holds `schema` (1), `taken`, `claude` (the
version `claude --version` prints), `cli` (the subcommands under `claude --help`'s `Commands:`),
`flags` (the long flags under its `Options:`), `plugins` (each `claude plugin list --json` row as
`name`, `marketplace`, `version` and `enabled` alone, never a path), `session` and `why`. A part
it can't read is `null`, never `[]`, with its reason under `why`; with no `claude` on `PATH` it
writes nothing and exits 1. A bare run reaches no model. `sdlc.py harness --probe` adds one paid
`claude -p` (`--output-format stream-json --verbose --max-turns 1 --strict-mcp-config`, from an
empty scratch directory, with a timeout) and fills `session` from its init event: `probed`,
`tools`, `commands` (slash commands and skills together) and `agents`, built-ins alone: a name
holding `:` (a plugin's), starting `mcp__` (a connector's), or one of your own commands, skills or
agents in the Claude config directory (`CLAUDE_CONFIG_DIR`, else `~/.claude`) is dropped. The
event's session id, `cwd`, model, MCP servers and plugins are never read. One file a day: a rerun
replaces it, and a bare rerun keeps the day's `session`, so a paid probe is never lost.

`sdlc.py retro`'s `harness` reads those files alone and never runs `claude`. With none it is
`{"state": "unmeasured", "why": "no snapshot: run sdlc.py harness"}`. Otherwise it gives `newest`
and `before` (dates, `before` null with one snapshot), `probed` (the same for the snapshots with a
`session`), `claude` (`from`, `to`), and `appeared` and `disappeared` per kind (`cli`, `flags`,
`tools`, `commands`, `agents`): `cli` and `flags` compare the two newest snapshots, the session
kinds the two newest with a `session`. A kind null on either side is under `unmeasured`, never all
appeared or gone; a file that won't parse is skipped with a problem. The report's Trust band
carries it as *What Claude Code offers*, right after *What changed underneath*, naming built-ins
and never a plugin. In the plugin's own repo alone, `overlaps` lists each overlap marker in
`docs/FEATURES.md`, an entry's ``Overlaps: `<kind>:<name>` (<state>)`` just before its
`Specified:` (kind `cli`, `flag`, `tool`, `command` or `agent`; state `unevaluated`, `keep` or
`wrap`), with its `feature`, `built_in`, `state` and `present` (null when the newest snapshot has
no such kind), and `propose: "Evaluate <kind>:<name> against <feature>"` for each `unevaluated`
one present that no register entry's `Evaluates: <kind>:<name> against <feature>` line already
names; `wraps` lists each `wrap` with `present` here and `elsewhere: unmeasured`. In every other
repo both are `unmeasured`.

`sdlc.py retro`'s `scorecard` is that table: `rows`, each with its `pillar` (Speed, Quality,
Autonomy, Cost, Simplicity), `role` (`headline` or `guardrail`), `figure`, `unit`, `value`, `n`,
`last`, `trend` and `note`, and `since`. Each row's value is a figure another block already gives,
one row a way or tier present where that block gives it only that way: lead time's median by way,
rework links per closed change, the escape rate, the escape rate by closing window, the person's
median response by tier, questions answered per factory change, the escape rate by way, the
median dollars per landed change by tier, the surface's share used (the plugin's own repo alone),
and the commits outside the loop, records edited by hand and register entries restored. A null value reads `—`, with its block's most
counted `missing_because` reason (`none in the window` without one) as its note, never 0: the
person's response by `process.response`, a question answered per factory change `built by hand`,
the escape rate and lead time by way `no <way> change in the window`, the commits outside the
loop and records edited by hand `no commit on the base branch in the window`, and the entries
restored `no register entry added in the window`. A greyed block's note says
`a hint: under half the changes`. Minutes are written to one decimal place, so a short median
response isn't flattened to a whole minute; the first retrospective after 189 compares against its
predecessor's whole-minute values, so a response row's trend there can move by rounding alone.
The escape rate and the escape rate by way count by report date, and their notes say so, with
how many of the escapes came from changes closed earlier (`by report date; 2 of 3 from changes
closed earlier`), or `by report date` alone with none. `Escape rate, by closing window` counts the
same bugs by the window their change closed in (`rate.by_close`): its `last` is the window before
as it stood when it ended (`previous_at_end`) and its trend is against that, so an older window is
never read as worse only for having had longer to show its bugs; its note gives what the window
before has come to since, when that differs.
`last` is the same row's value in the last retrospective's committed report, read back from its
table as the indicators are (the escape rate keeps `process.escapes`' own `previous` and `trend`),
and `trend` is `up`, `down` or `flat` against it, the value compared as the table writes it,
`unknown` with no `last` or when either side rests on fewer than five changes. The report and the
JSON come from one function, so they never disagree.

**Insights.** `## Insights` answers the synthesis questions: one per pillar from the plugin's
`guide/insights.md`, Value, Speed, Quality, Autonomy, Cost, Simplicity and Tradeoffs, and any your
`docs.insights` adds. `sdlc.py retro --insights` prints each question (`title`, `pillar`,
`question`) with its `data`: only the figures of `retro`'s output that pillar is given, its
scorecard rows (every row for Tradeoffs, and for Autonomy the escape rate by closing window too),
`process.window`, `process.underneath` and
`hosts.read` (with `hosts.state`, or `hosts.why` when unmeasured), and
`problems`, your question doc's. It writes nothing and runs no host command: the figures are
counted with `retro.evidence`, `retro.indicators` and `retro.test_times` emptied, and no bundle
holds their output. `/sdlc:retro` gives each question to its own `sdlc:insight` agent at once
(`Read`, `Grep` and `Glob` alone), which returns one shape, fixed by the script and never by a
question doc:

```
Headline: <one sentence>
Evidence: <the figures, each with its n>
Recommendation: <one thing to do, or nothing>
Disposition: seed <entry id> | intent: <title> | dropped: <reason> | none: <why>
```

"Nothing to act on this window" is a valid `none`. After the retrospective's yes the skill writes
the answers to `.sdlc/retros/<date>.insights.md`, one `## <title>` block per question, and
`retro-commit` refuses, before writing anything, a draft that misses a question or a field,
answers an unknown title or one twice, gives a Disposition of no known kind, or names a seed the
register doesn't hold. It renders each answer as `### <title>: <headline>`, the question, and the
Evidence, Recommendation and Disposition, and removes the draft once its commit is made: the draft
is never committed. With no draft the section says `Not answered: this report was written without
the retrospective's insights.` `sdlc.py retro --report` renders a draft that is there, and writes
nothing.

**Experience.** `## Experience` records how working with the process felt to the person who lives
in it. The retrospective's one dialog asks it second, after the approval: a rating from 1 to 4 (4
smooth, 3 fine, 2 rough, 1 in the way), with a line typed in Other beside the number if they want
to say more. Only the approval approves: a dismissed or empty rating is no rating, never a
default. After the yes the skill writes the answer verbatim to
`.sdlc/retros/<date>.experience.md`, as `Answer: <the answer>`, and `retro-commit` reads the
rating and the line out of it (a leading 1 to 4 is the rating, the rest the line; anything else is
a line with no rating), refuses a draft with no `Answer:` line before writing anything, renders
it, and removes the draft once its commit is made: like the insights draft, it is never committed.
The section is a table headed `| Figure | Value | Last retrospective | Trend |` with the one row
`How working with the process felt (1 to 4)`, then `Their line: <line>` or `No line given.`; with
no draft, the row's value is `—` and the line says `Not rated: the person gave no rating at this
retrospective's question.` The next retrospective reads the row back: `sdlc.py retro`'s
`experience` gives `last`, the last report's `date`, `rating` (null for `—`) and `line`, null with
no earlier retrospective or a report without the table, and the row's trend is `up`, `down` or
`flat` against it, `unknown` without both, with no minimum count, since it is one person's answer.

Override the template in `.sdlc/templates/`: an override without its `## Scorecard`, `## Spend` or
`## Indicators` section and their `{{scorecard}}`, `{{spend}}` and `{{indicators}}` is reported as
breaking after an update, since the next retrospective reads the scorecard and indicator tables
back. The pillar sections (`{{speed}}`, `{{quality}}`, `{{autonomy}}`, `{{cost}}`,
`{{simplicity}}`), `{{insights}}`, `{{experience}}`, `{{questions}}` and `{{tests}}` are optional: an override
without one just doesn't show it. An override without `{{scorecard}}` renders as before, its `{{window}}` holding the
Value band, the coverage lines and the *By way of building* table, and every older placeholder
(`{{cycle}}`, `{{throughput}}`, `{{time}}`, `{{capacity}}`, `{{rework}}`, `{{escapes}}`) still
filled. Its figures are `sdlc.py retro`'s, which counts changes close couldn't measure but never
reads them as zero. The report runs one host command, `retro.indicators`, as `retro` does, and never
`retro.evidence` or `retro.test_times`, whose figures `## Tests` takes from the reading `retro`
kept: `## Indicators` names each command in a code span, then its
rows as a table headed `| Indicator | Unit | Value | Last retrospective | Change |` (a `|` in a cell
escaped as `\|`, a missing figure `—`, a change signed `+3` or `−2`), or one sentence saying it
failed, timed out, or printed output that isn't rows, which is in `retro`'s output only; a command's
raw output or stderr is never written there. With `retro.indicators` empty it says no indicators are
set. `sdlc.py retro --report` prints it without writing anything. It never edits code, skills, the
process doc, the review doc or `.sdlc/config.toml`: a lesson an escape holds for the review (a
failure class for the review doc, a path for `[review]`) is a seed with the exact text, made by a
change that ship reviews.

Goals and milestones in the direction doc keep ids across retrospectives (`- G1. …`, `### M1. …`
with a `Groups:` line naming its changes and seeds), and each one ends struck through as `Done`,
`Dropped: <reason>` or `Revised → M5: <reason>`, never silently gone. So does each intent title a
retrospective proposes, `- I1. …` under `## Proposed intents`. `/sdlc:intent I1` opens it, writing
`proposed: [I1]` on the change's intent, but the line stays open until a retrospective strikes it:
`Done: <change>` once follow-through scores it done, else `Dropped:` or `Revised →`. Until then
`status --json` lists it under `direction.intents`, and `retro-commit` refuses a doc that drops it.
`retro` reports what each
milestone's seeds and changes became (`direction.milestones`: a change `closed`, `open` or
`unknown`; a seed `shipped` (a closed change names it on `idea:`, or, by id alone, fixed it,
on its intent's `fixes:` or its `Close` commit's `Sdlc-Fixes:`), `open`, `dropped` when it left
the register in an `inbox-commit` `Retire`, matched by id or by its title as the register held it, or `vanished` with none of
these), and `retro-commit` refuses a doc that drops an open id. `status` says a milestone has
nothing left in its groups when every row is `closed`, `shipped`, `dropped` or `vanished`.
A goal ends with the outcomes in the product doc it answers to (`- G1. … (O1, O3)`), and a
milestone has a `Serves:` line beside `Groups:` naming its goal, its outcomes or both
(`Serves: G1, O4`). With a product doc, `retro`'s `product.uncited` reports each open goal or
milestone that reaches no open outcome, and `product.none_themes` groups the changes serving
`none` by their seeds' themes; an uncited item is reported, never refused. Each uncited item gives
what it `reaches` and `why`: `none` when it reaches no outcome, `closed` when it reaches only
struck ones, and `unknown` when it names an id neither doc holds. A theme in `none_themes` is
`recurring` at three or more changes, and `(no theme)` never recurs.

### A survey of tests and structure: `/sdlc:survey`

`/sdlc:survey` reads the costliest test files and the code units they pay for, then has a second
reader try to refute each finding. It runs when the retrospective's end line says tests are due a
look, or when you choose. Its reading list is `sdlc.py survey`, which reads the last committed
retrospective report, git at the base branch and the test cases `sdlc.py retro` kept, and runs
no host command: never
`retro.evidence`, `retro.indicators` or `retro.test_times`, and never the suite. It writes
nothing. Its JSON:

- `report`: that report's `date`, its `age` in days and its `path`; null when no retrospective
  has committed one.
- `tests`: the test files, at most `--tests` (3). With a Tests table in the report, its files by
  `Seconds:`, each with its `seconds` and `share`, `path` (false for a name the runner gave that
  is no path on the base branch) and the code files it `loads`. Without one, the drifted tests.
  Each has `failures`: over the cases `sdlc.py retro` last kept whose file, or classname where a
  case names none, is that file, the recorded gate attempts naming any of them, each counted once
  (`failed`), and the `last` one, as `tests.failures` gives them; null with no cases kept, no gate
  attempt recorded or no kept case of the file. The preview says `failed in <n> recorded gates,
  last <date>` or `nothing recorded`, and that these come from gate records alone, a minimum.
- `harness`: whether a reader reads the test harness, the shared setup the files use: true when
  there is a test file to read.
- `code`: the code units, at most `--code` (3), ranked by value under the unit `--unit` names. A
  unit is an indicator row named `<path>::<symbol>`, `<path>` a code file on the base branch;
  never a whole file. Each is joined by path with the lookback's `changes` and `lines_changed`
  there, its file's `lines`, the files `co_change` pairs it with, and the test files that load
  it (`paid_by`). `ranked_by` is the unit; `units` lists each unit with its rows.
- `other`: the rows naming no unit (a directory, a label, a file); `unread`: those whose path the
  base branch no longer holds, each with `why`; `drifted`: the drifted tests.
- `cost`: for `tests` and for `code`, `rows`, or a sentence saying why it is unmeasured, naming
  `retro.test_times` or `retro.indicators`. With no unit named, or none with such rows, `code` is
  empty.
- `runs`: a reader and a checker for each test file, unit and the harness; `question` and
  `preview`, the skill's one question and what it shows, worded by the script; `why`, when
  `question` is null: nothing to read, or no base branch.

`--paths <path>…` keeps the test files and units under those paths, matched as `[review]` lists
are; a bare path is taken the same way, joined to any `--paths` names. `survey-report` makes `.sdlc/reports/`, ignoring itself, and prints a fresh
`.sdlc/reports/survey-<date>-<n>.md` for the report, writing none. The skill runs it after its
yes, then writes its report there: a `## Tests` and a `## Code` list, each finding with its
verdict and corrected figure, and the themes, each printed as an `/sdlc:idea` line for you to
type. It files and commits nothing, and neither command is in the allow list a setup proposes.

### The change records: `sdlc.py records`

`sdlc.py records '<query>'` runs the one query on `sdlc-records.sqlite` in the git common dir and
prints the file's `path`, whether it was `rebuilt` for this query, the rows each table holds
(`tables`), the day of the test names it matched by (`names`, null with none kept), and the
query's `columns`, `rows` (at most 200) and `more`, the number left out. `--schema` prints each
table's `CREATE` statement.

The file is reused until something it was built from changes, then rebuilt whole from history:
the base branch's latest commit, the test names kept, the plugin's version, the plugin's scripts,
the resolved `.sdlc/config.toml`, and, in the plugin's own repo with a host list, the list, each
host's state and the commit it would be read at. The file keeps a digest of all of these, and a
query that works out the same digest runs on the file as it is (`"rebuilt": false`). Where one of
them can't be read (a base branch that doesn't resolve, a host that failed, a script that can't
be read), or the file holds no digest or isn't SQLite, every query rebuilds: a stale answer is
worse than a slow one. A rebuild writes under a temporary name and puts the file in place whole,
so one that fails leaves the old file. The file is never committed and never in a checkout, and
deleting it loses nothing. `/sdlc:retro`'s failure figures and its saved questions read the same
file, rebuilding it when stale, and `/sdlc:survey` reads it only while it is current, building its figures in memory
otherwise, so the survey still writes nothing. Nothing refreshes it when a change closes, since a
teammate's changes arrive by a pull.

The tables:

- `change`: each closed change's `name`, `host` (null for this repo), `sha`, `close_sha`,
  `close_at`, `tier`, `way` (`factory`, `manual` or `unknown`), and the `claude`, `models` and
  `plugin` it ran on, from `Sdlc-Runtime` (models from `Sdlc-Role` for a change closed before it).
- `session`: each agent session a factory run recorded in `runs/costs.jsonl`: its `change`,
  `session`, `role`, `model`, `round`, `usd`, `ms` and `ended`, from its last line reporting a
  total.
- `gate_attempt`: each attempt of each gate record in a change's `build/`: its `id`, `change`,
  `record`, `kind` (`round`, `land`, `patch`, `build`, or `hand` for `sdlc.py gate`'s), `n`, the
  number in the record's name, `attempt`, `verdict`, `exit`, `seconds`, `waited`, `scope`, `remote`
  and `source`.
- `failed_line`: each kept output line of a failed attempt, by `attempt` and line `n`.
- `failed_test`: each kept test case a failed attempt's lines name, by `attempt`, `test` and
  `file`, matched as `tests.failures` matches them; empty with no cases kept.

The next four are filled from what closing any change writes, by hand or by the factory, so they
answer in any repo. A figure the change's commits don't record (a line written before the field
was added, a change with no review recorded) is null, never 0.

- `stage`: each `Sdlc-Stage` line on a change's `Close` commit: its `change` and `stage`, the
  minutes `elapsed`, `agent`, `response`, `away` and `blocked`, the counts `gate`, `question`,
  `extra`, `stops` (the three added up, null when any is), `prompts` and `words`, and the tokens
  `tokens_in`, `tokens_cache_create`, `tokens_cache_read` and `tokens_out`.
- `review`: one row a change: its `state`, `file` when its own commit holds `findings.md`,
  `trailer` with only the `Sdlc-Findings` counts, `unknown` with neither; and that trailer's
  `important`, `nit`, `preexisting`, `fresh`, `fresh_wrong` and `agents`.
- `finding`: each finding in the change's `findings.md`: its `change`, `id`, `rank`, `pass`,
  `disposition`, `by` (the reviewer's role as written, null for ship's own review), `title`,
  `class`, `evidence` and `reason`. A section that doesn't parse gives no row.
- `fixed_bug`: each bug a change fixed, from its intent's `fixes:` and its `Close` commit's
  `Sdlc-Fixes:` lines: its `change`, `bug`, `severity`, `reported`, `paths` and `introduced_by`
  as the line records them (`unknown` is null, and a bug with no line has every detail null), and
  `introducer`, the closed change `introduced_by` names, or null. GitHub is never asked, even with
  the register on issues. "What did review find, and what got through?" joins `finding` to
  `fixed_bug` on `introducer`.

The query can change nothing and reach nothing else: the file is opened read-only, and only reads,
selects and functions other than `load_extension` are allowed. A write, an `ATTACH`, a pragma, an
extension or a second statement is refused, exit 1, with SQLite's reason. In the plugin's own
repo with a host list, the listed hosts' changes and gate attempts are rows too, labelled
`host-<k>` by the list's order, each change `host-<k>:<n>`, holding numbers and fixed words, and
the change's `close_at`, `claude`, `models` and `plugin`, each kept only when shaped as a date, a
version or a Claude model name (`claude-…`, or `opus`, `sonnet`, `haiku` or `fable`), else null:
no title, path, test name, commit id or output line, and no session, line or test row. Their
`stage` rows hold numbers alone; `review` its state and counts; `finding` only its `rank`, `pass`,
`disposition` and `by`, never its id or text; and `fixed_bug` only a `severity` that is one of the
guide's words, a `reported` shaped as a date and its `introducer` as `host-<k>:<n>`, never the bug
id, `introduced_by` or paths. The file keeps a digest of what it was built from, never a host's
commit id or path. `records` is in neither `READ_ONLY` nor a setup's allow list, and no skill runs
it: the harness asks each time.

### Your own questions: `.sdlc/questions/`

A question the repo wants answered at every retrospective is saved once, as a file, and `sdlc.py
retro` runs it on the change records and gives the answer in its `questions`, which the report
shows under `## Questions`, after the indicators. Each file is `<name>.sql`, its name of the shape
`[a-z0-9][a-z0-9-]*`: its first line is `-- <what it answers>`, and the rest is one query. The
plugin ships two in its own `questions/`, read in place: a repo file of the same name replaces
one, and a file holding no statement (only comments and blank lines) turns its name off. A
repo's files are read from the base branch's commit, never the checkout, so a question counts
once it lands; with no base branch they aren't read, and the problems say so.

Each query is given three named parameters: `:window`, a JSON array of the names of the changes
closed since the last retrospective, exactly those `retro` counts, read with `json_each(:window)`;
`:since`, the last retrospective's date, or null; and `:today`. It runs under the guard `records`
has, with one more refusal and one more allowance: no read of `failed_line`, whose lines hold
whatever a test printed, since the report is committed; and a recursive query (`WITH
RECURSIVE`), which the time limit bounds. A question past 10 seconds is stopped. It sees this
repo's changes alone: each run copies its one reading of the file into memory and removes every
other repo's row, so the answer is the same whether the file was reused, rebuilt or built in
memory. At most 20 rows are kept, the rest counted in `more`, and a question whose columns are a
header the next retrospective reads back (the scorecard's, the indicators', the tests', the
failures' or the experience's) is refused.

Each entry in `questions` holds its `name`, `asks`, `source` (`plugin` or `repo`), `state` (`ok`,
`failed`, `timed_out` or `off`), `columns`, `rows`, `more` and `why`, null unless it failed or
timed out; an `off` one holds only its name, source and state. A question that doesn't read,
fails or runs too long says why in its place, and the retrospective goes on. The report's section
needs `{{questions}}` in the template: an override of `retro.md` without it renders as before.

The two the plugin ships suit any repo, built by hand or by the factory, and read the window:

- `stops-by-stage`: per stage, the changes `measured`, the person's `stops` and the
  `response_minutes` and `away_minutes`, each summed leaving a null out, in the order the `Close`
  commits first record the stages.
- `bugs-past-review`: per severity, over the bugs the window's changes fixed, how many were
  `fixed`, how many are `traced` to a closed change, how many of those had that change's review
  `reviewed` on file, and how many of those reviews `left_unfixed` a finding (marked `minor`,
  `wrong`, `intentional` or `recorded`). It never says which finding concerned which bug: no
  table holds that.

## Metrics

`/sdlc:close` measures the change it lands and writes the numbers as `Sdlc-*` trailers on its
`Close` commit (a dropped change's on its `Drop` commit), so history keeps them after the
transcripts are gone. By default it reads this repo's Claude Code session transcripts on the
machine, for numbers only: never message text, a path or a session id
(`metrics.transcripts = false` turns it off). Per stage it records four clocks:

- **elapsed**: calendar time, never effort;
- **agent**: the time the agent was working;
- **response**: time waiting on the person, up to `metrics.idle_minutes`;
- **away**: waits longer than that.

Waits while a `depends_on:` change is still open count as **blocked**. It also records the stops
(approvals, questions and anything else that waited on the person) against the approvals the way of
running requires (by hand or by the factory) plus `metrics.stop_allowance`, and tokens per stage and
per sub-agent role. A factory change owes `intent`, `run`, `ship` and `close`, and `spec` too when
its spec was approved at a stage of its own. The factory's supervisor is a session in the main
checkout carrying several changes: a change counts of it only the `/sdlc-factory:build` naming it
and the dialogs whose question names its `NNN-slug`. Each agent the factory ran as a session of its
own (`runs/<agent>.sessions` in the change's folder; its permission mode is `.sdlc/factory.toml`'s
`mode`, read from the base branch, see the factory's README) counts as a run of that role, its own
read-only sub-agents as runs of theirs, never as the person's stages. The agents a workflow started
(Claude Code's `Workflow` tool) count as runs of their own types, `workflow-subagent` unless the
workflow named another, when the call that launched it is one of the change's entries. A change `/sdlc-factory:land`
landed owes `land` in place of `ship` and `close`: one approval per batch, which approves itself on
a batch with no risk signal (`[land] auto` in `.sdlc/factory.toml`, read from the base branch,
default on; `[land] batch`, default 5; `[land] behind`, default 20, the commits a change's branch
may be behind the base branch before `land-check` signals it and `train --begin` brings it up to
date before its first stack; `[land] probe`, unset by default,
the host's own check of each change before the question). `land-check` runs the base branch's
`[land] probe` once for each change, with no prompt, from a fresh checkout of the base branch's
tip, `{checkout}` the change's worktree and `{base}` its merge base, each quoted, within 60
seconds; offline and free by the host's contract, as `[cases] scope` is, holding no machine slot.
On exit 0 its last non-empty line is read: `SDLC-PROBE: pass` is no signal, and
`SDLC-PROBE: refuse: <reason>` is a `probe` signal quoting the host's reason; a non-zero exit, a
timeout, a probe naming no `{checkout}` or any other last line is a `probe` signal that it didn't
read, never a pass. A signal only: it never ejects, drops or reorders a change, `land --by auto`
runs it again, and autopilot holds a change it flags. The batch lands as a train: stacked
in order, the base branch's check run once at the tip (a change alone on the base whose round
gate passed on the tree that lands reusing it, as *Three commands, three questions* says), each
change closed in order by close's
fast-forward, so the base branch's first-parent line reads as it does for changes landed one at a
time. Its commit says who passed it, `Sdlc-Landed: by=person|auto|autopilot`; a pass
nobody gave is `auto=1` on `Sdlc-Totals`, never a stop, and its ship and close read `auto` on
`Sdlc-Happy`, which no first-time rate counts. A landing the factory's autopilot made
(`/sdlc-factory:autopilot`, its `[autopilot]` table in `.sdlc/factory.toml`, read from the base
branch and off until `enabled = true`) is `by=autopilot`, `autopilot=1` on `Sdlc-Totals` beside
`auto=`, and its ship and close read `autopilot`: three values, never read as one another, and
an intent autopilot opened says `opened_by: autopilot`, which `vet` reads and `status` shows. A
change landed with paths that changed after its
last review round (a hand edit after the approver) says how many on the same line,
`Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to
compare, with the paths in the commit's body, never in a trailer. A change whose impact the
person changed at the landing (`yes, with a change`) says so on the same line,
`Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, the person's and the approver's,
before any `unreviewed=`; a landing without them shipped the approver's impact. A change the
marshal added to a train under way, one that became ready after the yes and had no signal, says
`Sdlc-Landed: by=auto joined=mid-train`, `joined=` right after `by=` and before the rest: an
extension of the line, `by=` still one of its three values and never `person`, since you never
saw it. After every field the commit writes, `signals=` says what made the landing ask (817):
the signal kinds the reading that decided it raised, comma-joined in the factory's order
(`signals=finding,checks`), as the landing's question showed them to you, or as autopilot's own
`land-check` read them; `none` when nothing did, always for `by=auto`, whose landing a signal
refuses; `unknown` when no reading was kept, for a landing outside a train or one whose
question's record holds none, the commit's body then saying why in fixed words (`Landing signals
unrecorded: <why>.`). Only those words go in it, never a path or a decision's text, and a
relanded change taken again by your train has it rewritten with its `by=`, from your train's
question, even when an earlier train of yours committed it; a line without it,
every landing from before, is unrecorded, never none. Its last field
says how the landing was gated, `gate=<kind>`, written by `land --close` from the passing gate
that covered the change: `full` (`check` ran on its own stacked commit, or `commands.land_remote`
passed in its place, its attempt `Remote: land_remote`: `gate=` says what ran, never where),
`reused` (its round gate
passed on the tree that lands, and nothing ran), `rest` (`commands.land_rest` ran what its round
check left out), `train` (an earlier gate at the train's tip, on a later change's commit), `pr`
(it landed through a pull request whose checks the base names in `git.pr_checks` were its gate)
or `none` (the base names no `commands.check`); a line without it, every landing from before, is
unknown, never a gate. Close carries
the unreviewed count to `Sdlc-Totals` as `unreviewed=`, beside `auto=`, on a landed change whose
commit has it; no other change has the field.

**A factory run's words mid-run.** Three kinds of words reach a run while it builds, each recorded
in the change's `decisions.md`.

- **Directions.** The person's words for a change at `stage: build`, given to the supervisor, are a
  direction, `- [x] R<n> (person, direction): <words>`, the line holding their words or, with
  `--clarified` (below), a text they approved as shown. The supervisor writes them to the change's
  `runs/tell.md` and `factory.py tell NNN --to direction` appends the line, recording a
  person's-write row in the records ledger first, from the ledger's text it read to the text it
  wrote (`{"change", "record", "from", "sha256"}`, a row that vouches for no record). So a
  direction given while a builder's session runs never stops the change: the guard that stops a
  session which changed `decisions.md` reads a change chaining from the session's starting text,
  row by row, to the text now as the person's, and an agent's own edit before or after breaks the
  chain and still stops it. A direction the supervisor worded more clearly and the person approved
  as shown is written by `tell NNN --to direction --clarified`, the approved text from
  `runs/tell.md` and the person's own words from `runs/tell-from.md`: the direction line holds the
  approved text, and `  - CLARIFIED FROM: <their words>` goes on the line under it, in one write
  behind one person's-write row. `tell NNN --to D<n> --clarified` puts that line last in a
  finding's indented lines, and the supervisor's `Edit` of a decision the person answered does the
  same. No ledger reader matches the indented line, and only the person's writes hold it. `tell`
  refuses inside an agent's session (`SDLC_FACTORY_AGENT_SESSION`, given to every session the
  factory starts and to no host command), outside `stage: build`, with an empty words file or one
  over a line, and with a `tell-from.md` that doesn't match `--clarified` (missing, empty, over a
  line or the same text with it; holding words without it). The builder's next step carries the
  direction.
- **Instructions about the queue.** What the person says about the queue rather than one
  running change (*land 430 alone first*, *hold 431 until we've read 430*) is a line of the
  supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git common dir, beside the train's
  state and the records ledger, never in a tree. `/sdlc-factory:instruct <words>` records one,
  behind one question whose preview is the line as it will be recorded; a supervisor told one in
  plain words follows the same skill in its own session. After the yes, the skill writes the words,
  of any length, to `.sdlc/reports/instruction.md` in the main checkout, any how-to-check words to
  `.sdlc/reports/instruction-check.md` beside it, and any short name to
  `.sdlc/reports/instruction-name.md`, a file whose part is none left empty, and `factory.py
  instruct [--rank <n>] [--names <ids>]` appends `{"kind": "line", "id": "S<n>", "at", "by":
  "person", "words", "names", "until": null, "points": [], "rank", "check", "name",
  "clarified_from"}`, under its own lock: `rank` a whole number of at least 1 or null, `check` the
  how-to-check words, stored as given and never run, or null, `name` one line shown in place of the
  words, or null (a line written before names has none, and reads so), and `clarified_from` null.
  With `--clarified`, `words` is a text the person
  approved as shown and `clarified_from` their own words, from `.sdlc/reports/instruction-from.md`;
  a from-file missing, empty or holding the same words with it, or holding words without it, is
  refused. A row from before has no `clarified_from`, and reads as null.
  `instruct --set S<n> --rank <n|none>`, with or without the check or name file, appends `{"kind":
  "set", "id", "at", "by": "person"}` with the `rank`, `check` or `name` it gives, the latest
  winning per field; `--clear check` or `--clear name`, or both, gives that part as null, refused
  beside a file that holds words for it. `instruct --close S<n>` appends a `close` row, and a line written before ranks
  whose `until` is `lands:<NNN>` reads closed once that change's `Close` commit is on the base
  branch, never by a rewrite. `instruct --list` prints the open lines, ranked first. `/sdlc:status`
  lists them under *Your instructions* (and `status --json` as `instructions`, each with `rank`,
  `check` and `name` and `clarified_from`, which the text prints as `clarified from:`), the board in
  a panel of the same name above the Machine strip, a `details` row a line, each read through
  `scripts/run_records.py`, the one reader of a run's records, which both scripts load, the factory
  through `sdlc_path()`, and never written; an old `lands:` line whose change was dropped is
  `stale`. The ledger records and never
  acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
  one hook in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs `instruct --hook` after a
  context summary: it prints `prompts/orienting.md` whole, then the open lines, into the
  session's context, writes nothing, and prints nothing inside an agent's session.
- **Findings.** What an agent tells the person at once, asking nothing, is a `- FINDING: <text>`
  line in its reply. Any of the builder, a reviewer, the behaviour check or the arbiter may write
  one, and `decisions` files each once by its text (a `- FINDING: none.` line, or an empty one,
  says there is none and files nothing) as `- [ ] D<n> (<source>, finding): <text>`,
  a fourth kind beside `blocking`, `default` and `look`. It stops nothing and is never pending,
  assumed or a reason. `verdicts` lists the open ones in `findings`, the supervisor reports each
  when first seen, and the board's card counts them on its `open finding` line, but a finding
  never puts a change under Needs you. Only the person clears one, by ticking it: at `build`
  through `tell NNN --to D<n>`, at `test` through `/sdlc-factory:decide`, `seen` or their words,
  or at the landing, which lists each still open under `Findings to read:`, its question saying
  `its agents' findings read as shown`. The person's yes ticks each it showed `→ decided: seen at
  landing`, and the commit lists them under `Findings seen:`. Autopilot's yes and `--by auto`
  never tick one, and the `finding` signal keeps a batch holding one from passing itself.
- **What the approver shows, and what it asks.** An ESCALATE carries only choices the person makes.
  Information the person need only see is a note on the approver's decision, READY or ESCALATE,
  never a reason to escalate, of two kinds: a plain `- SHOWN: <what> — <why>` line, and an
  `- UNCHECKED: <what no reviewer checked> — <why>` line for what a reviewer didn't read, run or
  check, the kind the approver uses when unsure. An ESCALATE whose only reasons are notes is
  mended once, as one with no reason. The landing lists them under `Approver's notes on what went
  unchecked:` and then `Approver's notes:`, and its question says `its approver's notes seen as
  shown`. Only an unchecked note makes a change ask: it carries the `shown` signal (`notes on what
  went unchecked: <n>`), so its batch never passes itself, while plain notes alone let a clear
  batch land without asking, its report listing them. Either way its commit keeps them under the
  same two heads, whoever landed it. A decision written before the unchecked kind holds plain
  notes alone. An open finding of any severity is never a SHOWN line: it is a look, with its risk,
  that the person decides. A look the person answered `file as seed: …` or `file as bug: …` is
  listed under `Looks filed:` at the landing, its question says `its looks filed as shown`, and
  its yes holds it in the change's `entries.md`, once for the change and its `D<n>`, a bug with
  a severity the process doc doesn't name or no paths held as a seed saying why, close filing it
  in the register. A check only the person runs is the approver's `- PERSON: <step>` line, shown
  among the landing's person's steps. Autopilot never answers a look or a reconsider line, holds
  a change with an open look (`a look only the person answers: D<n>`), and lands a change with
  unchecked notes as its own call, `Sdlc-Landed: by=autopilot`.
- **Requirements added.** At Tier 2, a direction asking for what no numbered requirement covers
  comes back as a blocking decision offering `add a requirement: <words>`. The person's answer
  starting with those words makes `verdicts` name `amend`, and `factory.py amend NNN` adds one line
  to `spec.md`'s `## Requirements`, `R<k>. <words> (added by D<n>)`, editing nothing else, before
  the builder resumes. A spec with no `R<n>` item, its requirements numbered `1.`, `2.`, reads each
  as `R<n>`, and the added line is `<k>.`; `move` and `rewrite` keep an item's plain number too. It is the second fixed edit of an approved spec beside `move`, made only on
  the person's answer, never an agent's or autopilot's.

Autopilot never answers a finding, and holds a change carrying an open one (`a finding no person has
seen: D<n>`) or a blocking line it answered `add a requirement:` itself (`a requirement only the
person adds: D<n>`).

A stop is the person: an entry the harness sent (a background task's notice, a compaction summary)
is counted as `harness=`, and a slash command other than the plugins' skills (`/reload-plugins`)
as `command=`, both on `Sdlc-Totals`, and neither is a stop. A reply typed after such a command
counts as it would with no command before it, and the command's own output
(`<local-command-stdout>`, `<local-command-stderr>`) is never the person. Each stop beyond the
gates and questions gets a kind, read from its shape, never its words: `after_gate` (typed once a
skill's WAIT was answered), `revise` (a revision before it), `asked` (an answer to a question the
agent put in prose), `interrupt`, `fix` (asking for the review's own findings to be fixed, before
it, as ship's question offers: never a revise), or `unprompted`, one `Sdlc-Extra: <stage>
after_gate=<n> revise=<n> asked=<n> unprompted=<n> interrupt=<n> fix=<n> harness=<n> command=<n>`
line for each stage with any; a line from before `fix` reads it as 0. A `Close` commit without
`harness=` counted both as stops, and `/sdlc:retro` reads its kinds as unrecorded. Each gated
skill with an `after_gate` stop also gets `Sdlc-AfterGate: <skill> stops=<n>`, naming the skill
whose WAIT the stop followed; `/sdlc:retro` adds them up as `metrics.extra.after_gate_by`, and
counts the `after_gate` stops of a commit without the lines, closed before them, as
`after_gate_unnamed`, never under a skill.

Beside the stops, never among them, it records the tool prompts the person answered: a tool use
they were asked to allow and allowed or rejected, never their own questions or plan approvals
(counted as stops already), and never one the rules, the mode or the classifier decided. Each is
named by the tool, and for a shell (`Bash`, or `PowerShell` where Windows gives a session that
tool) by the program it ran, with the subcommand for `git`, `gh` and the plugin's scripts
(`Bash:git:push`, `PowerShell:git:push`, `Bash:sdlc.py:accept`, `Edit`), never an argument or a
path: one `Sdlc-Prompt: <name> asked=<n> rejected=<n>` line each, `prompts=` on `Sdlc-Totals` and
each `Sdlc-Stage`, and `prompt_modes=` on `Sdlc-Totals`, the permission modes the change ran in
(`auto` asks no one, so its zero says nothing about a skill's rules). An older `Close` commit
carries `permission=` instead, which counted questions and plan approvals, not prompts:
`/sdlc:retro` reads it as unrecorded.

It also counts every tool call, prompted or not, named the same way: one `Sdlc-Tool: <name>
calls=<n> errors=<n> <stage>=<n> …` line a name, with `tools=` on `Sdlc-Totals` for all of them.
An error is a call whose result the transcript marks as one, a rejected prompt included; a call
with no result is no error. A sub-agent's calls, and a factory agent's, count with the change.
And it counts the words the person typed (a slash command's name and arguments, a reply's text,
never the text itself) as `words=` on each `Sdlc-Stage` and on `Sdlc-Totals`. A `Close` commit
without `tools=` or `words=` is read as unrecorded, never as none.

Each agent role's `Sdlc-Role` line also says how that role worked, counted in the same pass over its
transcripts: `model=`, the model `runs/costs.jsonl` records for a factory agent's sessions (several
joined with `,`, left off when none is recorded), then `edits=` (Edit and Write tool calls),
`shell_edits=` (shell commands that write a file: a redirect outside `/dev/` or a temp dir, `tee`,
`sed -i`, `perl -i`, `patch`, `git apply`, an inline Python script that writes, or PowerShell's
`Set-Content`, `Out-File`, `Add-Content` (or `ac`, in a PowerShell call) and `New-Item` (or `ni`,
in a PowerShell call) but of a directory), `bg=` (commands
that went to the background), `tool_errors=`, `test_runs=` (runs of `[commands] check`, `sdlc.py
gate`, or a common test runner) and `broke=` (a test run that couldn't parse or import the code,
right after an edit). Each is a lower bound: a shape not named isn't counted. One `Sdlc-Calls:
<role> <name>=<n> …` line a role names every tool it called, as `Sdlc-Tool` names them. Numbers and
names only, never a command, a path or an output; if counting fails, the role keeps its other fields
and `Sdlc-Coverage` says `behaviour=failed`. `/sdlc:retro` compares them by role and model in an
"Agents by role and model" table under *Spend* (each change's own rows only with `--metrics`); a
role line without `edits=` was closed before they were counted and is unrecorded, never zero.

Ship adds its review's findings as an `Sdlc-Findings` trailer on its own
commit, counted from `findings.md` by `sdlc.py findings`: `important`, `nit` and `preexisting`,
each pass's count, then each disposition's count by pass (`fixed=correctness:2,context:1`, or `0`),
then `fresh` and `fresh_wrong`: how many findings the fresh-context reviewer raised, and how many of
those were answered `wrong`, then `agents`: how many findings a factory run's agents left in the
file, then `passes`, each of ship's further passes' count (`security:1,ui:2`, or `0`), and
`passes_wrong`, how many of those were answered `wrong`. Every other key counts ship's own alone
(no `By:`, `By: fresh`, or a `ship-*` pass), so an agent's finding is never counted as the
person's review; a factory landing writes no `Sdlc-Findings` at all. A
trailer from before dispositions, `fresh`, `agents` or `passes` keeps its counts, and `/sdlc:retro`
reads what it lacks as unknown.

Close also records whether the change went through first time: `Sdlc-Happy` says, per stage, yes,
no or unknown, ship also `fixed` when it ran again only for findings its own review raised and
the change fixed (no `revise` answer, a `fixed` finding in its `findings.md`), which retro counts as
first time and reports apart as `ship_fixed`; a trailer from before has only yes and no. And
`Sdlc-Rework` counts the trial and error inside the change (the spec or plan
edited after their stage, `revise` answers, failed gate runs, ship reruns, lines written against
lines kept, and for the factory its rounds, verdicts and decisions, with an `Sdlc-Review` line per
reviewer: its `CHANGES` verdicts, its requests and, from a run with an arbiter, how many of them
the arbiter `dropped`; a run from before that has no `dropped`, read as unknown; and
`gate_fail`, the red attempts of the factory's script gate, which runs `[commands] check` (on a
build round, `round_check` when set, `round_remote` first when set too and it pays) from the base
branch's `.sdlc/config.toml` on each build
before its review, and `check` on every change a landing gates (`land_remote` first when set and
it pays),
absent for a run with no gate
file and read as unknown). The spec edits are read from the session transcripts, so a spec that a
factory agent or a landing from before the patch round fixed counts none there; `Sdlc-Spec` measures that from git. Exploration
you mean to throw
away goes under `stage: spike`, which owes no artifact; its cost is reported apart as
`Sdlc-Spike`, never as rework. A spike run on a seed before any change took it
(`/sdlc-factory:spike`) is costed at its end by `sdlc.py branch-figures <branch> --since <time>`,
read-only, which reads this repo's transcripts for the entries on the spike's branch from its start,
with the sub-agents they started, a workflow's agents included (null, with `why`, when
`metrics.transcripts` is off or none is on the branch). `seed_agent=` sums each agent's own span,
so agents that ran side by side add up to more than the clock time. The factory carries each row into the change's `runs/spike.jsonl`, and close adds to
`Sdlc-Spike`, after the change's own keys, `seed=<rows> seed_kept=<rows kept>` and, summed over the
rows with figures, `seed_elapsed=` and `seed_agent=` (minutes) and `seed_in=`,
`seed_cache_create=`, `seed_cache_read=` and `seed_out=`, each left out when no row has figures.
A change with seed rows and no spike of its own gets the line with those keys alone; a lower bound,
since the session's turns before it moved onto the branch are the base branch's.

The bugs a change fixes are recorded too, one `Sdlc-Fixes: <id> severity=<w> reported=<date>
introduced_by=<NNN-slug|unknown> paths=<p1>,<p2>|unknown` line each, from its intent's `fixes:`
and the entry as the branch last held it, or, with the register on GitHub issues, as its issue
holds it, open or already retired (a line from before `paths=` reads as paths unknown). On issues, a
bug GitHub couldn't be read for, or holds no entry for, is recorded `unknown` and named in close's
report with why, and the retrospective fills a past line's `unknown` from the bug's entry on
GitHub, never replacing a recorded value; a bug
retired without a fix gets `Sdlc-Retired: <id> severity=<w>
reported=<date> reason=<word>` on its `Retire` commit. A groom of the register gets
`Sdlc-Groomed: open=<entries before> updated=<n> retired=<n>` on its `Groom register` commit
(*Grooming the register*). A dropped change fixes nothing. An issue
triage closed gets `Sdlc-Triaged: #<N> verdict=<word> ref=<what it rests on>` on its `Triage` or
`File` commit, its reason as a `Why #<N>:` line in the body.

Where a change's finding came from is recorded as `Sdlc-Origin: host` or `Sdlc-Origin: self`, from
its intent's `origin:` line, on `Close` commits only. A change whose intent has no line, or a word
other than those two, gets none, and a `Close` commit without it is unknown, never `self`; a
dropped change has none.

Close also records the change's lead time and where it went, on one line: `Sdlc-Lead: lead=<m>
queued=<m> agents=<m> idle=<m> ready_wait=<m> landing=<m> source=<runs|transcripts|git>`, in
minutes. Lead time runs from when `new` opened the change, the `opened:` line it writes into
`intent.md` (UTC, to the minute, under either numbering), to the close; it starts at `new` even
for a change opened from an issue someone filed earlier. `queued` is the time before the first
agent or edit, `agents` the time agents were working up to ready (reviewers running together count
once), `idle` the rest of that span, `ready_wait` the time from ready to the landing, and
`landing` the landing itself. A factory change is ready when its last approver run before the
landing ended, and its landing begins at its first landing step: both read from the run files its
commit holds (`runs/costs.jsonl`'s `started` and `ended`, `runs/land-times.jsonl`'s `since`), so
a close on another machine still records them (`source=runs`). A change built by hand is ready
at ship's commit, and its close is its landing, so it has no `landing`. Without run times, the
transcripts give the agents' runs (`source=transcripts`); without those, the line holds `lead`
and `ready_wait` alone for a change built by hand, and `lead` and `landing` for a factory change,
where with no approver run nothing says when it was ready (`source=git`). A part that can't be
known is left out, never 0. A change with no `opened:` (one opened before it was written) gets
no line, and `Sdlc-Coverage` says ` lead=none` (` lead=bad-opened` for a value that doesn't fit,
` lead=failed` when timing it failed); a dropped change has none.

A factory change whose close has its ready mark and its transcripts' events also splits
`ready_wait` by what it waited on, as fields right after it: `wait_checks` (its acceptance
checks, run by the build's `precheck` before it was handed back, from its `runs/ready-waits.jsonl`),
`wait_asked` (a question naming the change, the landing's included, while it waited for your
answer), `wait_train` (any landing train under way, from the train log in the git common dir,
`sdlc-factory-trains.jsonl`), `wait_pool` and `wait_memory` (a factory step waiting for the
machine's slots, or for cores when admitted by measured fit, or for memory, from its `runs/machine-waits.jsonl`), `wait_gate` (the hand gate
running, its `Seconds:` lines), `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines),
`wait_depends` (a change on its `depends_on:` line not yet closed, from ready to that change's
`Close` commit on the base branch; 0 with no `depends_on:`, and nothing for one with no `Close`
commit, which was dropped), `wait_handed` (handed back, `factory.py stage <NNN> test`, and no
landing started, from the latest handback row in its `runs/ready-waits.jsonl` before the landing;
left out when there is none, as for a change built by an older factory) and `wait_rest`, the
minutes the others leave, so they add up to `ready_wait`. A moment two of the timed ones share
counts once, for the first in that order; `wait_depends` and `wait_handed` take only what the
gate and its slot leave, so every field before them is the minutes it would be without them, and
the rest is now the time from the approver's decision to the handback with nothing timed running.
A change built by hand, or one with no events, gets none of them, since its rest would hide your
time; a `Close` commit without them is unsplit, never a wait of 0. The retrospective gives each
cause's share of `ready_wait` over the changes whose line carries the fields every split has
had, `wait_checks`, `wait_asked`, `wait_train`, `wait_slot` and `wait_rest`
(`process.lead.ready_causes`); `wait_gate` came later, `wait_pool` and `wait_memory` later still,
and `wait_depends` and `wait_handed` last, so a line from before them has neither, and each of
their shares is taken only over the lines that carry it, with its own count.

When the factory change's times come from its run files (`source=runs`) and it has events, close
splits `idle` the same way, as fields right after `idle=`: `idle_decide` (a run that starts
only on an answer, a `decided`, `direct` or `reask` run, waiting from the end of the latest run
before it to its own start: a blocking decision, a direction or a reask, yours or autopilot's),
`idle_asked` (a question naming the change, while it waited for your answer), `idle_pool` and
`idle_memory` (a step waiting for the machine's slots, or for cores when admitted by measured fit,
or for memory, from the branch's
`runs/machine-waits.jsonl`), `idle_gate` (the round gates running, the `Seconds:` lines of
`build/round-<N>.gate.md` for the rounds up to the one that made it ready), `idle_slot` (their
`Waited:` lines, for a change whose branch has no `runs/machine-waits.jsonl`: with it, those waits
are the rows', so none counts twice), `idle_hold` (the change held on another, from
`runs/held.md`'s `SINCE:` to its `RELEASED:`, or, a plain hold, to the next run's start; left out
with no readable `SINCE:`), `idle_stall` (a step owed that nothing took: each gap between runs
still longer than ten minutes, what `status` and the board call stalled, once the causes before it
and the gates' and checks' runs in `runs/machine-use.jsonl` are out, counted whole less them) and
`idle_rest`, the minutes the others leave, so they add up to `idle`. The two late ones claim only
what the causes before them leave, the hold before the stall, so every older cause keeps its
minutes. A stall can't say why nothing took the step: whether the session was closed, asleep or out
of its usage limit. The rest is the ordinary handoff between steps, ten minutes or less, and a
park: nothing is guessed from the clock. A change built by hand, one with no events, or one timed from
transcripts or git gets none of them, and a `Close` commit without them is unsplit, never an idle
of 0. When reading the records for it fails, the line is still written without them, and
`Sdlc-Coverage` gains `idle_split=failed`. The retrospective gives each cause's share of `idle`
over the changes whose line carries the fields every idle split has had, `idle_decide`,
`idle_asked`, `idle_gate`, `idle_slot` and `idle_rest` (`process.lead.idle_causes`),
`idle_pool`'s, `idle_memory`'s, `idle_hold`'s and `idle_stall`'s over the lines that carry them,
each with its count, and the report names them after the ready wait's. A row of `runs/machine-waits.jsonl` holds the seconds its step waited under each
cause, not when: close lays its span out as the slots' wait first, then memory's, in proportion.
The retrospective's pipeline also reads those rows as recorded (`pipeline.machine`): each step's
waits and the spread of their seconds, the seconds by cause, whether the slots or memory dominate,
and the seconds per factory change, the evidence for sizing `[machine] slots`.

What each kind of heavy step used goes on lines of their own, on a factory change's `Close`
commit (never a dropped one's or one built by hand): `Sdlc-Use: <step> runs=<n> wall=<s>
cpu=<s> share=<core-s> slots=<slot-s> peak_mb=<n>`, one line a step (`gate`, `build`, `check`,
`precheck`, `accept`, `agent`, then any other), read from the branch's `runs/machine-use.jsonl`.
Each heavy step with a change folder (a round's or a landing's gate, a landing's build, `check`,
`precheck`, `accept`, an agent session, and per command each Bash call an agent runs but
a slot-free read or a remote check, and a UI review's screenshots) adds one row there as it lets its slots go, failed or
timed out included: its step, kind and level, when it ran, its `wall` seconds, the `cpu` seconds
(user plus system) of the children that ended during it, from the operating system's own
accounting (`getrusage(RUSAGE_CHILDREN)`), their `peak_kb` (the largest single process's peak,
null when the step didn't raise it), its `share` (`SDLC_CPUS`), the `weight` it took, the weight
its caller already held (`nested`, a check inside an agent's session), the pool, and how it was
admitted (`admitted`, `fit` or `weight`). `cpu` is a
lower bound: a process orphaned or left in the background isn't counted. An agent session's row
covers the session and the commands it ran. Per command, each Bash call but a
slot-free read or a remote check adds a `command` row (`Sdlc-Use: command`) and a UI review's screenshots a `shots` row, a round gate's
`[commands] round_remote`, a landing's `land_remote` and a bisect's `bisect_remote` a
`remote-gate` row, never a `gate` one, so no gate's fit reads its
long wait, and the session's own `agent`
row has `weight` 0, its `nested` the weight its commands take though no caller held it, and its
`cpu` still includes its commands', which their `command` rows count again: size `[machine] slots`
from the `command` line, not the `agent` one. A `Close` commit made before slot-free reads were
left out counts them in its `command` line, so its `runs` is higher for the same work: a drop
since then isn't agents running fewer commands. A step that never held its slots writes none, a
change with no `runs/` folder gets none (a `check` on a change built by hand leaves it as it was), and where the
platform has no such accounting (Windows) none is written. On the line, `wall` and `cpu`
are the step's seconds summed, `share` the core-seconds it was given, `slots` the slot-seconds it
held and `peak_mb` the largest peak, left out when unknown, never 0. Steps are never summed into
one another: a check inside an agent's session is in both. When building them fails, they are
left out and `Sdlc-Coverage` gains ` use=failed`. A `Close` commit without any was closed before
use was recorded, or had none: unmeasured, never a use of 0. The retrospective's pipeline reads
the rows as recorded (`pipeline.use`): per step its runs, the `cores` it used and the `share` it
was given and `slots` it held (each over its wall time), `ratio` (cores over share), the largest
`peak_mb`, and the changes it ran in, of `n`, so a host can see which kinds use more or less than
they hold.

What the change ran on goes on the line after `Sdlc-Lead`, on every `Close` and `Drop` commit:
`Sdlc-Runtime: claude=<v>[,<v>…] models=<m>[,<m>…] plugin=<v>`. `claude` is each Claude Code
version the change's transcript entries carry (the main session's, each factory agent's session's
and each sub-agent's), and `models` each model they ran (never the harness's `<synthetic>`), with
the factory roles' models from `runs/costs.jsonl`. `plugin` is this plugin's version at close.
Each part is sorted and deduplicated, every value a word (no space, `/`, `~`, `,` or `:`), and a
part that isn't known is left out, never empty: without transcripts the line is `plugin=` alone.
When building it fails, the line is left out and `Sdlc-Coverage` gains ` runtime=failed`; the
close still lands. A `Close` commit without it was closed before it was recorded: unrecorded,
never unchanged.

Where a Tier 2 spec failed goes on the line after it, on each Tier 2 change's `Close` commit (never
a dropped one's): `Sdlc-Spec: requirements=<n> model=<m> revisions=<n> drift=<lines>
drift_reqs=<n> drift_ids=R<a>,R<b> untestable=<n> escalations=<n> escalations_cited=<n>
restarts=<n> restarts_cited=<n> plan=<0|1>`, read from the change's branch alone, so a change measured from
history gets it too. `requirements` counts the `R<n>.` items of `spec.md`'s `## Requirements`
(its top-level `<n>.` items when it has none). `model` is the spec-writer's, from its
`runs/costs.jsonl` rows (`,`-joined when it ran on several), `unknown` for a run that recorded
none, and `hand` for a spec written with `/sdlc:spec`. It gets `requirements` and `model` alone,
the run's own fields when the factory built it, and `drift`, `drift_reqs` and `drift_ids`, built
by the factory or not, when its intent has a `spec_hash:` line. `/sdlc:spec` runs `sdlc.py mark-spec <NNN>` from the change's worktree after its yes,
which writes `spec.md` into git's object store (`git hash-object -w`) and its blob id onto that line, replacing an earlier
one, and refuses, writing nothing, on the base branch, for another change, a change that isn't
Tier 2, one shipped or dropped, and a missing or unfilled `spec.md`. Close drifts the landed spec
against that blob (0 when it is the same blob); a blob `git gc` has since pruned leaves the drift
fields out.
`revisions` is the person's `(person, revise)` lines before the draft's yes. `drift` is the lines
added and removed between the approved `runs/spec-draft.md` (a hand spec's `spec_hash:` blob) and
the landed `spec.md`, and
`drift_reqs` the requirements added, removed or reworded, named in `drift_ids`. `untestable` is the
distinct requirements the builder reports marked `UNTESTABLE`; `escalations` the run's
`DECISION: ESCALATE`s, current and archived, and `escalations_cited` those whose reasons or
*Reconsider the approach* section name one of the spec's requirement ids as a whole word (a ledger
`D<n>` or an id the spec doesn't hold never counts); `restarts` and `restarts_cited` the restarts,
and those whose archived decision cited one. `plan` is 1 when the branch's `plan.md` is written
(not the template) and 0 otherwise, so a factory build that landed without one shows; a line
closed before it was recorded has none, which reads as unrecorded. A field that can't be known
is left out, never 0.
Numbers, model words and `R<n>` ids only. When building it fails, the line is left out and
`Sdlc-Coverage` gains ` spec=failed`; the close still lands.

The machine the change ran on goes on a line of its own, on every `Close` commit of a change that
isn't dropped, built by the factory or by hand, last of the lines measuring writes: `Sdlc-Machine:
cores=<n> mem_gb=<n> arch=<word> class=<8 hex>`. `cores` is the machine's logical cores, `mem_gb`
its whole GiB of physical memory and `arch` one word (`arm64`, `x86_64`); `class` is the first 8
hex digits of the SHA-256 of the cores, the memory rounded to the nearest power of two and the
arch, so two readings of one machine agree and the class says no more than the line does. It
never names a host, user, path or CPU model. A fact that couldn't be read is left out, never 0,
and the class is written only when all three were read. It is the machine close runs on, which
stands for the change's: every timed record close reads counts only while this clone's ledger
vouches for it, so a clone moved between machines mid-change, or on a disk two machines share, is
the limit of it. A partial reading adds ` machine=partial` to `Sdlc-Coverage`, none read
` machine=none` and no line, and a failure ` machine=failed` and no line. A `Close` commit without
it is machine unknown, never a class, and never guessed.

Where a change started is recorded as `Sdlc-Base: <sha>`: the base branch's tip just before close
merged it, which close keeps in `refs/sdlc/base/<branch>` between its runs and removes with the
branch. Retro's sizes, the rework `final` counts and `bugs --introduced` measure a change from
it, so a commit the change made before its folder is counted. One that landed through a pull request
is measured from its commits as they landed, counted back from its `Close` by `Sdlc-LandedVia`'s
`commits=`, since GitHub gives each a new sha on a base that may have moved; one landed directly
(`way=direct`) sits right on its `Sdlc-Base:`. A `Close` commit from before the
trailer existed is measured from the parent of the commit that first holds the change's intent. A
dropped change has none.

`sdlc.py retro` reads all of them, and prints their medians; each change's own numbers it prints
only with `--metrics`, as do `unreleased` and `release`. Measuring never stops a close: without
transcripts, `Sdlc-Coverage` says why, and the numbers are what history gives. `git log --format=%B`
on a `Close` commit shows them.
