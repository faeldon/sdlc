# Contributing to sdlc

How to work on the plugin itself: run it from a clone, keep the gate green, and make a change the
way this repo makes every change, through its own pipeline. [`AGENTS.md`](../AGENTS.md) is the
same ground written for a coding agent: a map of the architecture, its boundaries and the rules
no one function shows, pointing at where each rule's detail lives, and every invariant the tests
enforce; read it before changing `scripts/sdlc.py` or a skill.

## Working from a clone

Register the clone as the marketplace, from its path, and the plugin is read in place: an edit
takes effect in the next session, with no reinstall and no version bump.

```bash
claude plugin marketplace add <path-to-clone>/   # the trailing slash matters
claude plugin install sdlc@sdlc
claude plugin list                               # "Read from: <path-to-clone>"
```

This repo's `.claude/settings.json` enables `sdlc@sdlc` and `sdlc-factory@sdlc` for every session
in it, so the factory's skills load here too once the marketplace is registered.

The `Read from:` line is the check. Without it, sessions run a cached copy in
`~/.claude/plugins/cache/sdlc/sdlc/<version>/`, which changes only when a release bumps
the version. A session started before the switch keeps its old path, so `/sdlc:close` in the
plugin's own repo hands itself to the clone's `scripts/sdlc.py`, and after its merge to the merged
one; its report says which (`ran`). Both registrations are named
`sdlc`, so to switch from GitHub to a clone, `claude plugin marketplace remove sdlc`
first. That uninstalls the plugin at every scope, so reinstall it after the `add`, with
`--scope project` from each repo that had it installed there.

`--plugin-dir` loads the plugin from a path for one session, without the marketplace: a clone
(`claude --plugin-dir <path-to-clone>`), or a change's worktree, to try a skill as edited there
without touching your registration:

```bash
claude --plugin-dir .claude/worktrees/NNN-slug
```

### When a change lands

Sessions read the plugin from the clone's main checkout, so a change reaches them when `main` in
the clone holds it: `/sdlc:close` fast-forwards it for a direct landing, or pulls it once the pull
request has merged (`land = "pr"`), never while it is still in its worktree. What each session
or host does then depends on what the change touched:

| The change touched | Open sessions see it | What to do |
|---|---|---|
| `scripts/` (and the factory's) | at once: every skill runs the script from the clone | nothing |
| `skills/`, `agents/` and the factory's `agents/` | when the session starts | `/reload-plugins` in each open session, or restart it |
| `guide/` | at once: read in place at each stage | nothing |
| `questions/` | at once: read in place at each retrospective | nothing |
| `.claude/settings.json` | when the session starts | `/reload-plugins` for `enabledPlugins`, else a new session |
| `defaults/`, `templates/`, a config key | never: the host owns its copies | `/sdlc:setup` in each host repo |

Reload between stages, never during one. A session halfway through `/sdlc:ship` keeps its old
skill text while calling the new script, and a renamed subcommand or flag breaks it partway.
A host gets no `status` nudge between releases either: `setup_nudge()` compares versions, and
the version moves only at a release. A config key's rename lives in `scripts/sdlc.py` with its
`RETIRED_KEYS` entry, so it needs setup too, which reports it as breaking.

Close's report lists all of it, as `reaches`, in this repo only: whether scripts changed, which
skills and agents, whether the shared settings, and which of setup's files, or `unknown` and why
when it couldn't tell.

Before it lands, a change runs its own script where it writes. In this repo, once a change edits
`scripts/`, `ship`, `drop`, `base`, `resolve`, `sync`, `preflight`, `findings`, `run-cases` and
`gate` run from its worktree hand themselves to that worktree's `scripts/sdlc.py` before reading
their arguments, so a flag the change adds works, and say so (`ran the change's own code`); close
has its own handoff. A change script that crashes hands back to the running copy with a warning,
so a half-built script never blocks a stage; one that runs but is wrong is skipped with
`SDLC_OWN_SCRIPT=off` before the command. A factory landing runs `ship` and `preflight` from its
own version, never the change's, so the landing and the `ship` it runs always agree. The pin is a
guard, not only a convenience: a change whose own `preflight` and `ship` ran could edit them and
so ease its own landing's signals, so never undo it. To run the change's own `ship`, ship it by
hand. Skill text has no handoff: `/reload-plugins` it.

## The gate

```bash
./check.sh                                    # ruff, the formatter check, pytest --static, pytest -n "${SDLC_CPUS:-auto}" --dist worksteal, claude plugin validate --strict
./check.sh --round                            # a factory build round's gate: the same, less the slow tests its paths don't touch
./check.sh --round --remote                   # this repo's round_remote: that gate on GitHub Actions, the validates here; 75 if it couldn't run
./check.sh --remote                           # this repo's land_remote, a direct landing's gate: the whole suite on GitHub Actions, the validates here; 75 if it couldn't run
./check.sh --failed --remote                  # this repo's bisect_remote: a red tip's failed tests alone, on GitHub Actions; 75 if it couldn't run
uv run --group dev pytest -q -n auto --dist worksteal   # tests only, across the machine's cores
uv run --group dev pytest tests/test_sdlc.py::test_name -q   # one test
uv run --group dev ruff format .              # fix formatting
```

It's offline: GitHub is driven through a fake `gh` (`tests/fake_gh.py`) that answers in the test's
own process, behind `Tracker._gh`, and is still a script on `PATH` for child processes; the tests
marked `real_gh`, named in `REAL_GH_TESTS`, keep a real `gh` process: only one can be timed out.
`tests/test_adoption.py` runs a change from `new` to `close` in a bare scratch repo through
`uv run --script`, which is the test that the plugin works in a repo that isn't the one it came
from. A run that collects no tests is a failure. The tests run in parallel (`pytest-xdist`), so
none may depend on running alone or in order. `check.sh` runs as many workers as `SDLC_CPUS` when
a gate gives it one (the factory's gate, `sdlc.py gate`, and `factory.py check` when it runs
`check` here, after `round_remote` exits 75: a gate's share of the machine's pool, `[machine]
slots`), else one per core, scheduled by xdist's `worksteal`: a worker that runs out takes queued
tests from a busy one, so none sits idle while the last finish. No test reads this machine's memory
pressure:
`conftest.py` stands in a reading of none for every copy of the scripts a test module loaded,
and sets `SDLC_NO_MEMORY_READING=1`, which turns the reading off in any gate a test starts as a
child process, unless the test is marked `real_memory`. It sets `SDLC_NO_CPU_READING=1` the
same way, so no step a test starts reads this machine's CPU and each admits by its fixed weight,
unless the test stands a reading in or is marked `real_cpu`. That variable is the suite's own switch,
not a host's: a real gate never has it set. Agents hold per command by default (363, 374), so
`conftest.py` also stands in `_claude_version()` giving no version for every loaded copy of
`factory.py`: no test runs `claude --version`, and every session a test starts falls back to its
whole-session hold; a test of per-command slots stands in a version of its own (`slots_on`).
It likewise stands in `live_sessions()`, sweep's `claude agents --json` (627), reading no
sessions with a fixed why, so no test lists this machine's sessions; a test marked
`real_sessions` runs the real reader against the `claude` it puts on `PATH`.
On macOS, `conftest.py` also starts the git a test process runs by `posix_spawn`, not fork and
exec, which is most of the gate's time there (396): it wraps `subprocess.Popen.__init__` so a
bare `git` call with none of the arguments that rule the spawn path out gets the `git` its own
`PATH` finds and `close_fds=False`, and every other call goes through as given
(`tests/test_spawn_git.py` pins both). `SDLC_TESTS_FORK_GIT=1`, the suite's own switch, turns it
off; a script run as a process still forks its own git, as a host's does. Every repo a test or
its children init is made from an empty git template (467): `conftest.py` sets `GIT_TEMPLATE_DIR`
for the session to a folder holding only empty `hooks/` and `info/`, since git's default copies
18 files no test reads into each of the thousands of repos a run makes, files every gate writes and
deletes again (`tests/test_git_template.py`). A test that writes a hook still finds `.git/hooks/`.
`pyproject.toml` only gives the tests an
environment; the script declares its own dependencies inline, and the two lists are kept in step.

The train's test files (`tests/test_close_lock.py` and `tests/test_train*.py` but
`test_train_lifecycle.py`), the landing's (`tests/test_land.py`, `test_land_question.py`,
`test_land_checks.py` and `test_land_base.py`), `tests/test_factory_seed.py` and
`tests/test_factory_spike.py` run in-process (`tests/in_process.py`), and a few named tests
elsewhere turn the mode on for themselves alone: each `sdlc.py` call `factory._sdlc()` makes, and
each step the train loop takes (`_run_one()`, `_run_group()`), goes through the script's own
`main()` in the test's process, under the argv, working directory and environment the child would
get, with the caches a fresh process starts empty emptied and everything put back after. A test
there that starts `sdlc.py` or `factory.py` as a process fails as it starts; a test with no
`_sdlc()` call to stand in for runs a script's `main()` through `in_process.run_main()`. Git, a
host's check and the stand-in `claude` stay real processes. A test that needs a real child, to
prove a process boundary (the loop's steps as subprocesses, the run lock passed by
`TRAIN_RUN_ENV`, `_sdlc()` through `uv run --script`, a kill or a cancel from another process),
carries `@pytest.mark.real_processes` and joins `REAL_PROCESS_TESTS`, the one list of them,
whichever file holds the test; `uv run --group dev pytest -q -m real_processes` runs that set
alone. A new module-level cache in a script is emptied there too (`RESET`), or the test that
reads the scripts fails.

A factory build round in this repo gates on `./check.sh --round --remote`, its `[commands]
round_remote`, which runs `./check.sh --round` off this machine (565, *The round gate off this
machine* below), and, when that couldn't run, on `./check.sh --round` here, its `[commands]
round_check` (567). `./check.sh --round` (445) is the same steps, with pytest told `--round`, under
which `tests/conftest.py` leaves out the
`tmp_path` tests of the train's and the landing's test files and `tests/test_retro.py`. They
build scratch repos and run real trains and retrospectives, about 800 tests and 160 s of a 400 s
gate, for code most rounds never touch. A file's tests come back when the round's changed paths
(`SDLC_CHANGED`) hold one of its triggers, the file itself, its family's helper module
(`tests/train_helpers.py`, `tests/land_helpers.py`) and the code its slow tests cover:
`TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
`./check.sh` run plainly (CI, ship, the hand gate, `factory.py check`, which first tries the remote
round gate, and the landing's gate when its remote couldn't run) leaves nothing out, so a fault
only those tests find is found at the landing, never missed. This repo sets no `[commands]
land_rest`, so no landing stands on a round's gate. A direct landing runs the whole suite,
`./check.sh --remote`, its `[commands] land_remote` (572), off this machine, and `./check.sh` here
only when that couldn't run. A landing through a pull request runs the whole suite once, as CI's
`linux` and `windows` on its pull request, its `[git] pr_checks`, and at the tip only the two
validates no runner can run, its `[commands] pr_rest` (714).
`./check.sh --rest` (484), run by hand, is pytest alone, told `--rest`, which keeps exactly what
`--round` left out for the same `SDLC_CHANGED` (an empty set exits 0).

With a current impact map, a round leaves out more (657): after the `TRIGGERS` leave-out, every
test none of whose reads the round's changed paths hold. The map, `impact-map.json` in the git
common dir, names each test's reads: the repo files its own code ran (coverage's per-test
contexts), those it opened or listed in its process or any Python child (an audit hook), what its
module read as it was collected, its file's import closure over `tests/`, and its own file. Build
it by hand, with the base branch current and no gate running, from any checkout:
`uv run --group dev --with coverage python tests/impact_map.py build`. It clones the base branch's
tip into a temp folder and runs the whole suite there once, about 1.3 times a plain run, and a red
suite writes nothing. `tests/impact_gate.py` narrows a round only when the map reads, its commit
is an ancestor of the round's fork (`SDLC_FORK`), it is under two days old (`MAX_AGE`),
`SDLC_CHANGED` is set, and every changed path is one the map knows and none is in `REACHES_ALL`
(`check.sh`, `pyproject.toml`, `uv.lock`, `gate.yml`, the gate's own modules and the builder);
otherwise the round is exactly the one above. A test the map lacks, the static tests, the shape
files' tests (`ALWAYS_FILES`) and a test that listed the repo's root or 20 of its directories
always run, and a round the map cut to nothing passes. Nothing builds the map but you, so one past
two days old narrows nothing until it is rebuilt. `--rest` stays the complement of the `TRIGGERS`
leave-out alone, so it no longer runs all a narrowed round left out, and
`tests/test_impact_gate.py` fails while this repo sets `land_rest`. The suite's own children see
no map (`SDLC_IMPACT_MAP` empty); set it to a path to name another map, whose ancestry check is
then yours.
The retrospective reads the suite's times and what each code unit costs it from the suite record
(674), not from a run of its own, which ran past its 600 seconds. Build the record by hand within
two days before a retrospective, with the base branch current and no gate running, from any
checkout: `uv run --group dev python tests/suite_tally.py build`. Like the map's build, it clones
the base branch's tip into a temp folder and runs the whole suite there once, outside any gate,
with `tests/suite_tally.py` as a plugin and a JUnit report, then writes `suite-junit.xml` and
`suite-record.json` into the git common dir; a red suite writes nothing. The record counts each
process a test's own process starts, by the code unit that started it, and each start of the fake
`gh` and `claude`; it counts nothing a script run as a real child starts. `.sdlc/suite-cost.py`
reads both for `retro.test_times` and `retro.indicators`, and fails while the record is missing or
more than two days old (`MAX_AGE`). No gate loads the plugin.
A bisected prefix of a landing train whose tip's gate was red runs `./check.sh --failed`, this
repo's `[commands] bisect_check` (564): `tests/failed_gate.py` reads the red attempt the factory
names (`SDLC_RED_GATE`, `SDLC_RED_ATTEMPT`), and when its tail holds pytest's `N failed` with no
error and exactly `N` distinct `FAILED` ids, or, from a remote gate, the remote's own
failures block, whole, with `FAILED` lines alone (645), pytest alone runs, told `--failed`, which keeps only
those ids (none here exits 0); otherwise every step runs, as a plain run. The factory runs it
only when `./check.sh --failed --remote`, this repo's `[commands] bisect_remote` (572), couldn't
run: that runs the same ids off this machine, or, with none named, the whole suite there.
`tests/test_round_gate.py` fails when a trigger path no longer exists, or when one of those files
comes to import or load repo code that is neither its trigger nor in `UNTRIGGERED`, where each is
named with why a change to it needn't bring the tests back. It also runs a copy of `check.sh` with
stand-ins for `uv` and `claude` that log each step: a plain run takes all six steps in order, and
a red one stops the rest (502).

Before any pytest run or remote gate, every form of `./check.sh` but `--rest` and `--failed` with
named ids runs `pytest --static` (646): only the tests `STATIC` in `tests/static_gate.py` names,
the skills' budgets, AGENTS.md's shape and the term scan, which read files alone and take about
2 s, so a change rebased past one of them is red in seconds rather than at the end of the suite.
Under `--remote` its red starts no remote: it exits 75 with the line a remote that couldn't run
prints, naming the local gate, so no gate record says `Remote:` for a run that never started, and
the factory's fallback runs the local gate, whose own static step decides the attempt. A test in
the set takes no fixture (`static_gate.offenders()` refuses one), which is what keeps the set
small, and `tests/test_static_gate.py` checks that its run passes exactly the tests `STATIC` names.

The tests marked `browser` drive the board's page in Chromium through Playwright, which is in the
`dev` group and nowhere else: no plugin script declares or imports it, so it never reaches a host.
Install the browser once with `uv run --group dev playwright install --only-shell chromium`.
Without it those tests skip, with the reason in `pytest -rs`, and `./check.sh` stays green; CI's
Linux job installs it, so they always run there. With `SDLC_BROWSER=required` in the environment,
as on every shard of the remote gate, a browser test that can't start Chromium fails instead.

Off the machine, `.github/workflows/check.yml` runs the same gate on Linux, all but `claude plugin
validate`, and on Windows the tests marked `portable` (`uv run --group dev pytest -q -m portable`
here). It runs on every branch push, which close, release and `/sdlc:publish` make, not on the tag
pushed after, or by hand on a branch you pushed:
`gh workflow run check.yml --ref <branch>`. It skips its suite on a push to `main` that GitHub's
merge of a tested pull request made with the same tree (714): its `scope` job asks
`tests/ci_skip.py`, which says `skip=true` only when the pull request merged as that commit, its
head is another commit with that tree, and every `[git] pr_checks` check passed there. Every other
push runs it, a direct landing's, a publish's and one the lookup couldn't settle among them, and
the push of a pull request's branch is never skipped.

### The round gate off this machine

`./check.sh --round --remote` runs `tests/remote_gate.py run` first. It makes a throwaway commit
of the worktree as it stands, staged, unstaged and untracked alike (through a temp index outside
the tree and `git commit-tree`, so no branch, index or `HEAD` moves), pushes it to the private
gate mirror under `refs/gates/<login>/` alone, never `origin`, a branch or a tag, and dispatches
`.github/workflows/gate.yml` there. Four runners split the test files and run the round's
`pytest --round` (`remote_gate.py shard`), and the first also runs `ruff check` and `ruff format
--check`. The first alone installs Chromium, and the files `remote_gate.BROWSER_FILES` names,
every one holding a `browser` test (a test pins it), ride it whatever their weight (653). The rest
split greedily by each file's measured time, a file not yet measured weighing its size at the
measured files' seconds per byte, and by size alone before any time is kept (576):
each shard prints how long its files' tests took, the helper reads those lines from the run's log
into `remote-gate-times.json` in the git common dir, each file's newest time, a file the tree's
suite no longer has dropped (588), and the next scratch commit carries that file as
`tests/remote_gate_times.json`, so the times never reach a branch and `gate.yml` needs no input for
them. Measuring never changes a gate's exit. A round whose impact map narrows it here (657, *The
gate* above: `impact-map.json`, rebuilt by `tests/impact_map.py build`) carries the map and the
round's full changed paths the same way, in one file, `tests/remote_gate_impact.json`: each runner
narrows its `pytest --round` by them as the local round would, weighs each file by the share of
its tests' seconds the map keeps (a file it cut entirely weighs nothing), and prints no time for a
file the map cut any test of. A carry that fails leaves the runners unnarrowed, `--full` and
`--failed` never carry it, and `gate.yml` is unchanged. The helper polls the run every 30 s,
prints a red run's failing lines and a summary ending on the run's number, cancels a run still
going and deletes its ref; a run killed past catching leaves a ref the next gate of the same
login sweeps once it is two hours old. Then:

- **Passed:** only the two `claude plugin validate --strict` steps run here, which no runner has
  the CLI for.
- **Red:** the gate fails, and nothing more runs.
- **The remote couldn't run** (no mirror set, a mirror GitHub doesn't say is private, `gh` not
  signed in, the push refused twice, the
  dispatch refused, the mirror's `gate.yml` not this tree's, a run that never reached its gate
  steps, as when the minutes run out, a setup step that failed, as the playwright install does
  past its own 4 minutes, a gate step cancelled by the job's 15-minute timeout, or 15 minutes
  spent): it says why, names `./check.sh --round` as the gate to run here, and exits 75 with
  nothing else run, so a fault of the remote's never reads as a red build. The factory, reading
  `round_remote` beside `round_check` (567), then runs `./check.sh --round` itself in the same
  attempt, on a gate's share, waiting its turn as any gate does, and its gate record keeps the
  remote's why on a `Fallback:` line (600); run by hand, run `./check.sh --round` yourself.

A landing's gate and a bisect's run the same way (572). `./check.sh --remote`, this repo's
`[commands] land_remote`, is `remote_gate.py run --full`: the runners run the whole of pytest,
nothing left out, the validates run here on a pass, and a 75 names `./check.sh`, which the factory
then runs here as the landing's `check`. `./check.sh --failed --remote`, its `[commands]
bisect_remote`, asks `tests/failed_gate.py` first, as `--failed` does: with ids it runs
`remote_gate.py run --failed`, whose scratch commit carries them one a `Failed:` line under its
subject, and each runner reads them from its checkout's `HEAD` and runs those ids alone, told
`--failed` (`SDLC_FAILED_IDS`, which `tests/conftest.py` takes in place of the record); with none
it runs as `./check.sh --remote` does. Its 75 names `./check.sh --failed`, `bisect_check`. The gate
record says which remote decided an attempt on its `Remote:` line, or why it fell back on its
`Fallback:` line, and nothing runs the whole suite on macOS before a change lands unless a remote
can't run.

Each remote runs first only when it pays (575). After a verdict of 0 or 1, `remote_gate.py`
prints `SDLC-REMOTE-CHECK: <seconds>`, the longest job's span over its gate steps, and the factory
keeps the remote's overhead, its whole time less that, beside each local gate's own time in the
machine history. Where a step's local time is under twice its remote's overhead, the local
command runs here instead, the attempt saying `Weighed: … so here`; with fewer than five of either
figure, the remote runs first. This repo's gates run minutes against a minute or so of overhead,
so they stay remote, each attempt saying `Weighed: … so remote` once the figures exist.

The mirror's Actions budget is watched too (602), so a spent one never comes as a surprise. Before
its push, `remote_gate.py run` reads the mirror owner's budgets and this month's usage report, at
most once a day and once more while that reading warns (`gh api`, GETs alone, cached in
`remote-gate-billing.json` in the git common dir, a failed read cached as one), and logs each
finished run's billed job minutes in `remote-gate-billed.jsonl` beside it. Its forecast takes
what's left of the smallest organization Actions budget that stops usage, burned at the larger of
the last 24 hours' own minutes and the report's newest complete day: when that runs out within 3
days and before the month resets, or is already spent, the gate's first line is
`SDLC-REMOTE-WARN: the gate mirror's Actions budget …`, saying when and how much a raise would
carry it to the reset, which the factory keeps and `sdlc.py status` shows. The read needs a `gh`
token with `admin:org` (`gh auth refresh -s admin:org`); without it, or on any failed read, no
warning is printed and no gate changes. Nothing here changes a budget: you raise it on GitHub. A
cached reading that would warn is checked against a new read first, once a day at most, and the
warning is that read's alone (655), so a raise clears it at the next gate unless that day's recheck
has already run. `uv run --quiet --group dev python tests/remote_gate.py budget --fresh` reads
again at once, rewrites the cache and prints what's left, the rate a day, the run-out and reset
dates and `warn: yes|no`; `budget` alone prints the same through the cache.

While the remote runs, the factory's gate holds one agent slot of the machine's pool, not a
gate's share, so other changes' gates and agents start beside it, and its rows of the machine's
use (`step: remote-gate`) never size a gate that runs here.

What still runs here: the validates, a gate whose remote couldn't run, the builder's and
reviewers' own commands, acceptance checks and ship by hand. CI's `check.yml` is unchanged.
Nothing the helper prints names the mirror, since a gate record's tail is committed with the
change and reaches the public repo at close.

To set it up, once per clone (the setting is shared by every worktree and never committed):

1. **Give the mirror this tree's `gate.yml`.** A dispatch runs the workflow file on the mirror's
   `main`, never the scratch commit's, so the helper falls back while the two differ, saying so;
   a change that edits `gate.yml` gates locally until the copy is updated. To update it, from a
   checkout of the mirror: `cp <path-to-clone>/.github/workflows/gate.yml .github/workflows/ &&
   git commit -am "Update gate.yml" && git push origin main`.
2. **Protect the mirror's `main`:** a branch rule that refuses force pushes and deletions, so the
   workflow every gate runs changes only by that step.
3. **Name the mirror:** `git config gate.mirror <owner>/<name>`, with `gh auth login` done for an
   account that can push to it. The mirror must be a private repo: the scratch commit carries the
   change's uncommitted folder, run records included, and the gate asks GitHub first
   (`gh api repos/<owner>/<name> --jq .private`) and refuses, falling back, a mirror that isn't
   private or that it can't read. Unset it (`git config --unset gate.mirror`) and every gate
   runs here.

### A scratch folder for the suite

One run of the suite writes about 350,000 temp files, most of them the scratch git repos its
fixtures build, and deletes them again; the factory runs a gate per round per change and one at
each landing, often several at once. In the system's temp folder that churn costs the machine: on
macOS every file event goes through `fseventsd`, which can grow to gigabytes and stall the
machine; a Linux `/tmp` on tmpfs holds the suite's files in RAM; on Windows Defender scans each
file as it is made.

`SDLC_SCRATCH` moves it. Set it to an existing folder in the environment the gate runs in, and
`check.sh` points `TMPDIR` there, so pytest's own numbered `pytest-of-<user>/pytest-N` folders go
under it, one a run, and gates side by side never share or wipe one another's. Every gate that
runs `check.sh` passes it through, the factory's and `sdlc.py gate` included. Unset or empty,
nothing changes, as in CI. Set to a path that isn't a folder that can be written, `check.sh`
refuses before any step runs. The variable is this repo's own gate's, never a host's.

- **macOS:** an APFS volume of its own, made once (Disk Utility, or `diskutil apfs addVolume
  <container> APFS Scratch`, the container `diskutil list` shows), with its file events and
  Spotlight off: an empty `.fseventsd/no_log` at its root (`mkdir /Volumes/Scratch/.fseventsd &&
  touch /Volumes/Scratch/.fseventsd/no_log`, then unmount and mount it again) and
  `sudo mdutil -i off /Volumes/Scratch`. Then `export SDLC_SCRATCH=/Volumes/Scratch`.
- **Linux:** a folder on disk, when `/tmp` is a tmpfs (`findmnt /tmp` says so):
  `mkdir -p <path> && export SDLC_SCRATCH=<path>`.
- **Windows:** a Dev Drive (Settings → System → Storage → Disks & volumes), which Defender scans
  in its performance mode, and `SDLC_SCRATCH` set to a folder on it.

### A test that can fail

A test earns its place only if it can fail. A tautological test is one that still passes when
the behaviour its name claims is broken: it guards nothing, and a green gate that runs it means
less than it says. It comes in six shapes:

1. **It asserts on its own stand-in.** The test replaces part of the system, then checks what
   the stand-in returns, so the real code never runs.
2. **Its expected value comes from the code under test.** `want = f(x)`, then
   `assert f(x) == want`: any change to `f` moves both sides.
3. **Its assertion can't fail.** It is always true (`x in (True, False, None)` after a catch-all),
   or sits under a branch or in a loop that never runs, or behind an exception it swallows.
4. **It reads source text where the claim is behaviour.** It greps a function's source and calls
   that proof of what the function, and everything it calls, does.
5. **Its fake's output is exactly what it asserts**, with no real logic between the two.
6. **Its name claims X, but nothing in it would notice X breaking.**

The check, for any test: name the line of real code it protects, imagine that line deleted or
inverted, and ask whether the test would still pass. If it would, the test is tautological: rewrite
it to fail there, or delete it, naming the test that already fails when that rule breaks.

To look across many tests, run the cheap syntactic flags first, then read only the hits: an
assert whose two sides call the same function, an assert reachable only under a branch, a source
or file read (`inspect.getsource`, a `.py`, `board.html` or `SKILL.md` read) in a test whose name
claims behaviour, a monkeypatched name that reappears in an assert. For a source-text test, follow
the callees: a rule is often broken one call below the function the test greps, as release's
reading of the register was, through `unreleased()` and `analyze()` (502). A substring is no call,
either: `_terms(` also matches `_main_terms(`. When in doubt, a mutation
check settles it: delete or invert the protected line, run the one test, see it fail on its
assertion, then put the line back.

The pinned-copy tests are not tautological: they assert two copies of a parsing rule are the
same (AGENTS.md, *The factory*), and each side is a separate definition in its own file, so a
change to one copy alone fails them.

### The lifecycle tables

Seven tables in `scripts/run_records.py` declare what the plugin's records go through, each once,
and `docs/PROCESS.md`'s *Lifecycles* draws them:

| Table | Whose states | Read by | Its tests |
|---|---|---|---|
| `STAGE_LIFECYCLE` | a change's, on its `stage:` line | the line itself | `tests/test_stage_lifecycle.py` |
| `PATCH_LIFECYCLE` | a patch round's | `patch_state()`, `patch_reading()` | `tests/test_patch_lifecycle.py` |
| `TRAIN_LIFECYCLE` | the landing train's | `train_state()` | `tests/test_train_lifecycle.py` |
| `MEMBER_LIFECYCLE` | one change's in the train | `member_state()` | `tests/test_train_lifecycle.py` |
| `DEPLOY_LIFECYCLE` | a landed change's deploy's | `deploy_state()` | `tests/test_deploy_lifecycle.py` |
| `PROPOSAL_LIFECYCLE` | a change's pull request's | `proposal_state()` | `tests/test_proposal_lifecycle.py` |
| `RELEASE_LIFECYCLE` | a release's pull request's | `release_state()` | `tests/test_release_lifecycle.py` |

A table holds its `states`; its `transitions`, each from, to and the command that makes it, or
`by hand` for an edit a person makes; and its guards. A guard is a key named for a step, holding the
states the step may go ahead in, so a state nobody thought of is refused. A step with a guard in a
table reads it from there and never lists the states again. A command no table has a guard for
still compares the stage itself, as `mark-spec`, `write-spec` and `tell` do. `None` is no record,
where a move may start or end, and never a state.

Some states are stored: the stage on its line, a deploy's `deploying`, `stopped` or `waiting` in its
record (`running` is `deploying` with the close's lock held), and a train member's `landed` or
`ejected` in the train's file. The reader works out every other state from the records and locks on
each read, and no record gains a field for a table.

To add a state, edit the table, then follow the tests it fails, each of which says what it wants:

- **`tests/test_lifecycles.py`**, over every table: each name is a declared state or a real command
  with the flags it takes, and `docs/PROCESS.md` holds the diagram the table draws. It prints the
  one to paste.
- **The table's own file**: a fixture that puts a real record in the state; each command run in
  every state, making its declared moves and no other; each guarded step run in every state,
  refusing those its guard leaves out; and for each function in `READERS` a cell, what it says of
  the state. A new function that reads the state goes in `READERS`, or in `PASSES_ON` with why, if
  it only hands the reading on; a scan of the scripts fails on one in neither. For a stage, a
  function that only asks whether it is one of a few goes in `NAMES`, under the stages its source
  names and those it doesn't.

A new table is found by its `_LIFECYCLE` name. `tests/lifecycles.py` holds what its test file
calls, and `tests/test_lifecycles.py` shows each of them failing on a sample.

## The skills' cases

The gate never runs a model, so it can't see a skill that writes before its WAIT or words a
question by hand. `evals/` holds a `claude plugin eval` suite for that: each case builds a fixture
repo and checks, from the run's trace, that its skill wrote nothing before asking and ended at its
own question. Every run is a paid model call, so nothing runs it unasked:

```bash
uv run --quiet --script scripts/sdlc.py cases               # the cases and the last runs
uv run --quiet --script scripts/sdlc.py run-cases 053       # the cases a change's diff calls for (≤ $5)
uv run --quiet --script scripts/sdlc.py run-cases --full    # every case, three runs each (≤ $20)
uv run --quiet --script scripts/sdlc.py cases compare .sdlc/reports/cases-<date>-<n>
```

`/sdlc:ship` offers the scoped run when a change touches a skill with cases, the factory's
`/sdlc-factory:land` runs it after its question's yes, and `/sdlc:release` offers the full one, the
measure of the skills, whose verdicts it sets beside the full run before. Results go under
`.sdlc/reports/`, never committed. In a change's scope a case that fails reruns alone, once, in the
same call and under the same cap, and fails only when the rerun fails too (`passed on rerun`
otherwise); a full run reruns nothing, and a case fails on two failed runs of its three. On macOS
the sandbox can't start `/usr/bin/git`, xcrun's stub (`xcode-select: Failed to locate 'git'` in a
tool's result), and every run meets it; a session gets on only with a git it finds itself. A
failed run that never got past it, with no later `sdlc.py` call that came back without an error,
is `environment`: never rerun, never counted against the skill. One that got past it failed on
its graders. Each failed run's trace is copied into the run's `traces/`, and each run's temporary
workspace is removed after; `run-cases --keep` keeps the workspaces too. The run prints, and
writes into its `scope.json`, each case's verdict with its runs' failing graders and traces, and
`note`, the `Skill evals:` line ship and the landing write as given. At a landing, a failed,
environment or skipped case noted after the yes leaves its change out of the train, the rest
landing, so no yes approves a result it never showed; noted before the question, it is a signal
the question shows, which the person's yes approves. A declined prompt is `factory.py cases <NNN>
--skip <why>`.

A case is a folder in `evals/` with `prompt.md`, `case.yaml` (its `tags` name the skill it tests)
and `graders/`; its scaffold passes `--sandbox` so `evals/scaffold.sh` readies uv in the run's
home, where the sandbox has no network. Graders check outcomes, never which tool reached them: a
grader that requires a call names only `Bash`, for a command only a shell runs (the plugin's
script, or git), since a file is read or written the same by `cat` as by Read
(`test_no_grader_insists_on_a_tool`). A file a run left is graded on the file itself, a `regex`
grader with `target: {source: file, path: <path in the workspace>}`, matching what the script's
own reader counts. A judge's trace is cut short, and can miss the call that wrote the file.
An `llm` grader that judges what a reply showed before its question sets `focus: trace`: the
default, `last_message`, is only the question when the skill asks it in a message of its own.

## How a change is made here

The plugin runs on its own repo. Open a change with `/sdlc:intent`, and it goes through the
stages like any host's: [`guide/process.md`](../guide/process.md) is the process (tiers, the
three loops) and [`.sdlc/SDLC.md`](../.sdlc/SDLC.md) this repo's answers to it (what is always
Tier 2 here, its gate); [`guide/review.md`](../guide/review.md) and
[`.sdlc/REVIEW.md`](../.sdlc/REVIEW.md) are the review passes `/sdlc:ship` works through. What can
lose a host's work, hand out a number twice or let something run unasked is always Tier 2 here,
whatever the size of the diff (`.sdlc/SDLC.md` lists it); an additive change goes by its size. A
bug fix starts with a failing test.

The repo is numbered by GitHub issues, so an intent opens an issue on `faeldon/sdlc`.

A reported bug is an issue too. `/sdlc:triage` records it and labels it `triaged`; label it by
hand too, since a reporter can't and triage doesn't: `bug`, plus
`area: setup`, `area: new` or `area: close` when it's in one of those, and `lost-work` when a
change's work was lost or one number given twice. `.sdlc/evidence.py` counts them per release
window for `/sdlc:retro`, which scores O1 and O2 in `.sdlc/PRODUCT.md` from them.

The repos on your machine that use the plugin are evidence too. List them in `.sdlc/hosts.local`
in the main checkout, gitignored as `.sdlc/terms.local` is: one absolute path a line (`~`
expanded), blank and `#` lines ignored, and `!<path>` to leave a repo out for good. `sdlc.py
retro` then reads each listed repo's history by git reads alone (never a host command or a write,
and no network) at the newer of its base branch and that branch's remote-tracking ref, into its
`hosts` block and the report's `## Hosts`: counts and the plugin's own names, never a host's name,
path, title or prose, and never pooled with this repo's figures. With no list it reads none, and
says `unmeasured`. `sdlc.py hosts` prints each listed repo's state and path, with where it was
read (`at remote`, or `at local` with why), and each repo with sdlc installed at project or local
scope that the list doesn't name, with the line to append to read it and the `!` line to leave it
out. Only you run it, since its paths must stay out of anything committed. It writes nothing but,
run as `sdlc.py hosts --fetch`, each read repo's remote-tracking base: one `git fetch` of the base
branch into `refs/remotes/` alone, with no hook, no tags and no prompt, never the working tree, the
index, the stash or a local branch. A repo that can't be fetched prints `unfetched (no-remote)`,
`(unreachable)` or `(failed)`, is read at its local base, and stops nothing. Run it before a
retrospective to read the hosts as their remotes have them.

## Design philosophy

The *Principles* in [`.sdlc/PRODUCT.md`](../.sdlc/PRODUCT.md) are the rules every change here is
held to, and they are said there alone. What follows is how this repo's code keeps them.

**Mechanism vs. judgment.** `scripts/sdlc.py` does the mechanical half (numbering, worktrees,
scaffolding, auditing artifacts, landing and archiving) and never writes artifact prose. The
skills in `skills/*/SKILL.md` do the judgment and call the script. Logic a rule must be able to
cover goes in the script, not in a skill's bash.

**Mechanism vs. policy.** The plugin knows nothing about what a host builds. Everything
host-specific (commands, docs, templates) comes from the host's `.sdlc/config.toml`, read only by
`sdlc.py config`; skills ask `config` rather than guessing. A change that only makes sense for one
repo belongs in that repo's config or docs, and if it needs a new key to get there, the key is the
change.

**One approval per writing skill.** Every skill that writes drafts the exact content, shows it,
asks a literal question in an `AskUserQuestion` dialog (as text where none can be shown) and
waits: exactly one step headed WAIT, never zero (approval is never standing) and never two (the
second gets skipped). The dialog's yes options carry the draft as their `preview`, so a draft that
scrolled off the screen, or never reached it, is never approved unseen: past 40 lines it keeps its
approving part and ends naming where the rest is, and where a script words the question, the
script renders the preview too. Its WAIT says what the preview holds, and the tests check it.

**The gate is offline and deterministic.** A gate that needs the network gets skipped, and a
skipped gate still reports green from memory. `./check.sh` stays offline. The round gate's remote
form, `./check.sh --round --remote`, needs the network and the clone's `gate.mirror`, but never
skips: anything short of a run that reached its gate steps falls back to the local round gate.

**Every near-miss becomes a test.** A rule that must always hold needs a test or a hook behind
it, not only a sentence in a skill. [`AGENTS.md`](../AGENTS.md), *Invariants the tests enforce*,
lists them: narrow `allowed-tools`, only the named steps push, nothing about a project or a workspace,
one shape for the shipped docs, and the rest.

**Nothing public names the agent.** No commit, pull request, issue or release note here says an
agent wrote it: no `Co-Authored-By` naming Claude, no session links (`AGENTS.md` has the rule).

## Layout

| Path | What |
|---|---|
| `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when its branch applies: when the script says so (ship's, from `preflight`'s `branches`; setup's `drafts.md`, unless `readiness` says `complete`, and its `tune.md`, with the argument `tune`), or on the person's word (idea's `grill.md`, once the grilling it offers is taken, and its `groom.md`, with the argument `--groom`) |
| `scripts/sdlc.py` | the mechanism, argparse subcommands |
| `scripts/retro.py` | the retrospective's readers, loaded by `sdlc.py` and reading its names as `sdlc.<name>` |
| `scripts/closing.py` | close, the push and the main lock, loaded by `sdlc.py` like `retro.py`; apart so `[review] sensitive` names them, and a change touching it is reviewed in depth |
| `scripts/land_change.py` | a change's landing through a pull request, and its direct landing, from `_close_pr()`, and `pr-check`'s reading of what a repo needs first (`cmd_pr_check()`), loaded by `sdlc.py` like `closing.py` and reading close's names as `sdlc.closing.<name>`; listed in `[review] sensitive`, and its docstring is the contract |
| `scripts/land_release.py` | a release through a pull request, from `_release_pr()`, loaded by `sdlc.py` like `closing.py` and reading close's names as `sdlc.closing.<name>`; listed in `[review] sensitive`, and its docstring is the contract |
| `scripts/land_record.py` | a retrospective's, a setup refresh's or a register move's commit through a pull request, from `_record_pr()`, loaded by `sdlc.py` like `closing.py` and reading close's names as `sdlc.closing.<name>`; listed in `[review] sensitive`, and its docstring is the contract |
| `scripts/updates.py` | the update check, the session-start hook's line and `update`'s steps, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
| `scripts/ci_reading.py` | CI on the base branch's tip, read through the tracker and cached, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
| `scripts/pr_reading.py` | what GitHub says of a proposed change's pull request, and which others are open into the base branch, read through the tracker and cached, for `status` and the board, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
| `scripts/upstream.py` | a host's bug in the plugin, rendered from an allowlist and filed on the plugin's repo, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
| `scripts/pull_review.py` | a teammate's pull request read into the git common dir, its drafted review rendered, and posted once, for `/sdlc:review-pr`; loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
| `scripts/register_file.py` | the register kept as a file, `.sdlc/work/inbox.md`: the one code in `scripts/` that reads or writes it (the factory's scripts have their own readers, and a train's `drop_entries()` edits it), and one of the two backends of `sdlc.py`'s `register_of()`, with `register_github.py`; loaded by `sdlc.py` like `closing.py`; its docstring is the contract the other keeps |
| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry a comment on a holder issue, read as untrusted, its reads cached in `sdlc-register.json`, updated under `sdlc-register.lock`, and its writes recorded in `sdlc-register-sends.json`, all in the git common dir; loaded by `sdlc.py` like `closing.py`; its docstring is its contract |
| `scripts/board.py` | the board, loaded by `sdlc.py` like `closing.py`, only when `board` runs |
| `scripts/trackers/` | one module per tracker, loaded by path only when `archive.target` names it |
| `scripts/metrics.py` | what a change cost, measured at close; pure: no subprocess and no import of `sdlc.py` |
| `scripts/indicators.py` | what the retrospective's architecture pass counts, from git's output; pure, as `metrics.py` is |
| `scripts/run_records.py` | the one reader of a factory run's records and the lifecycle tables, and the one cleaner of what a command printed into a record a change commits (`redacted()`), loaded by both `sdlc.py` and `factory.py`; pure, as `metrics.py` is |
| `scripts/change_records.py` | the change records' SQLite tables, built from what `retro.py` reads of history through `run_records.py`'s readers, `metrics.parse_trailers()` and `_findings_from_text()` (each stage, review, finding and fixed bug, null where a commit recorded none), the `built` key the file is reused by until what it was built from changes, the read-only guard on `sdlc.py records`' query, and the saved questions' guard, time limit and copy holding this repo's rows alone; loaded by `retro.py`, pure, as `metrics.py` is |
| `docs/RETRO-SCORECARD.md` | the framework `/sdlc:retro` reports against: its pillars, what each metric means and where it comes from; a reference, read by nothing |
| `templates/` | the shape of a file the plugin writes itself, each time it creates or rewrites one (the change artifacts, direction doc, issue, `inbox.md`, `notes.md`); a host overrides one in `.sdlc/templates/`; one shape, see `AGENTS.md` |
| `questions/` | the saved questions the plugin ships, one `<name>.sql` each: a `-- ` line saying what it answers, then one query on the change records, which `sdlc.py retro` runs and the report shows under `## Questions`; read in place, and a host's `.sdlc/questions/` file of the same name replaces or, holding no statement, turns one off (REFERENCE.md, *Your own questions*) |
| `guide/` | the process and review guides, read in place from the plugin and never copied; a host's `.sdlc/SDLC.md` and `REVIEW.md` hold only its answers to them; one shape, see `AGENTS.md` |
| `defaults/` | a doc `/sdlc:setup` copies into a host once, after which the host owns it: the plugin reads it, and a rerun of setup only proposes what a newer default changed (`drift`, against `.sdlc/setup.json`) (the process, review, project, product and health docs); one shape, see `AGENTS.md` |
| `plugins/factory/` | `sdlc-factory`, a second plugin with its own skills, agents and `factory.py`; its [README](../plugins/factory/README.md) describes it |
| `plugins/factory/scripts/landing.py` | the factory's landing, its one place that commits, loaded by `factory.py` and reading its names as `factory.<name>`; apart, and listed in `[review] sensitive`, as `closing.py` is |
| `plugins/factory/scripts/train.py` | the landing train and `resolve`, the code that moves a host's branches, loaded and bound as `landing.py` is and listed in `[review] sensitive` too; it commits nothing |
| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
| `plugins/factory/scripts/round_edits.py` | the one reading of which patch round made each edit, which the landing, the train and the patch round all ask; it only reads, loaded and bound as `landing.py` is and listed in `[review] sensitive` too |
| `plugins/factory/scripts/autopilot.py` | autopilot, its state, its loop, its holds and its budgets, loaded and bound as `landing.py` is and listed in `[review] sensitive` too |
| `plugins/factory/scripts/run_state.py` | the build loop's one reading, `loop_state()`, which `verdicts` prints, loaded and bound as `landing.py` is |
| `plugins/factory/scripts/evidence.py` | the evidence record of each session's own calls, written for the reviewers, and the one judgement of it (a session that ran nothing), loaded and bound as `landing.py` is |
| `plugins/factory/scripts/parking.py` | a busy host's park and `ready`'s list, loaded and bound as `landing.py` is |
| `plugins/factory/scripts/tuning.py` | `tune`'s figures: each `factory.toml` setting beside what the window's run records show, read through `run_records.py`, loaded and bound as `landing.py` is |
| `plugins/factory/scripts/trial.py` | the `/code-review` trial (769): the `[trial]` key, the take-in, the round's models and order, the scratch `/code-review` runs in, the reader of its reply, the pooling and marks, and `trial`'s report, result and blind sample, kept apart to be taken out whole, loaded and bound as `landing.py` is |
| `plugins/factory/scripts/holding.py` | what a build waits on and the hold, loaded and bound as `landing.py` is |
| `plugins/factory/scripts/machine_pool.py` | the machine's slots, weights, queue, holds, readings and pressure, loaded and bound as `landing.py` is |
| `.claude-plugin/` | `plugin.json` and `marketplace.json`: this repo is its own marketplace |
| `.sdlc/` | this repo's own config and process docs |
| `tests/` | pytest; skills are tested as text, the script by loading it by path |

## Writing a tracker

A tracker is `scripts/trackers/<name>.py`; adding the file makes `archive.target = "<name>"`
valid. `sdlc.py` loads it by path and calls `make(home, cfg)`, which returns an object with:

- `numbers`: whether it numbers changes, from its own issues; when it doesn't, the counter does;
  `claim(slug, title, tier, used)`, `drop(url, why)`, `next_guess()`: only when it can;
- `unavailable()`: why it can't run here, or None, without touching the network;
- `readiness()`: `(name, status, detail)` items for `sdlc.py readiness`;
- `sync(change)`: mirror the change as it is now, returning `{"issue", "done", "skipped",
  "error"}` or `{"nothing": why}`. Never create anything;
- `archive(change)`: the final mirror at close, read back: `(where, None)` or `(None, why)`;
- `lookup(field)`: the values it has for `milestone`, `project` or `assignees`, as
  `(values, None)` or `(None, why)`. Read-only;
- `ci(branch, sha, timeout)`, optional: CI on commit `sha` of `branch`, reading the network within
  `timeout` seconds, as `{"state", "runs", "why"}`. `state` is `red` (a completed run concluded
  `failure`, `timed_out` or `startup_failure`, core's `CI_FAILED`), `pending` (none red, one not
  completed), `green` (all completed, none red) or `unknown` (no runs, or it couldn't read them,
  always with a `why`); never `red` for what it couldn't read. Each run is `{name, status,
  conclusion, url}`. `base_ci()` calls it, for `status`, ship's `preflight` and its question, and
  caches the reading in `sdlc-ci.json` in the git common dir (`CI_CACHE`). A tracker without it
  reads no CI, and nothing new is shown;
- `issues_url(url)`, optional: what an issue's number goes after to link it, for the repo a git
  remote's `url` names, or None when that isn't on the tracker's host. Reads no network. The board
  calls it, once per URL, where the tracker numbers changes; without it no card links its issue.

The register on GitHub issues (`[register] backend = "issues"`, 558) needs the GitHub tracker,
whose holder calls `scripts/register_github.py` makes, and nothing else. Core renders every title,
body, comment and marker and keeps the record of what was sent; these only list and set:

- `holders(labels, every=False, limit=500)`: the issues carrying any of `labels`, open ones (every
  one with `every`), each `{number, url, state, title, body, labels, comments}`, a comment `{id,
  url, author, association, body, created}`: `(holders, None)` or `(None, why)`;
- `open_holder(title, labels, body)`, `post(number, body)`, `edit_comment(id, body)`,
  `edit_holder(number, add, remove, body, title)`, `block(number, on)` and `close_holder(number,
  reason)`: each one write, `edit_holder` setting the body and the title only when each is given,
  `post` giving the new comment's id and URL, each why it failed or None;
  `block` adds a "blocked by" link it finds missing, and is safe to repeat;
- `verdict_comments()`: the issues a verdict comment may be on, in `holders()`' shape, for
  `_verdicts()`;
- `issue(number)`: one issue in any state, in `holders()`' shape, `(issue, None)` or `(None,
  why)`. Read-only: `write()` reads the issue an idea's or a bug's `Issue:` line names, to hold the
  entry on it when someone filed it (585).

`intake()` passes over every issue carrying a seed label (`SEED_LABELS`), which are the register's.

A tracker whose host has pull requests also has these, all optional. `[git] land = "pr"` needs the
first two, and close and release refuse a tracker without them by name:

- `propose(change)`: open a pull request from the pushed `change["branch"]` into `change["base"]`
  with `title` and `body`, or bring the one already open from that branch up to date, then have the
  host merge it by rebase once its own rules pass, and only at `change["sha"]`, the commit close
  or release pushed: `{number, url, auto_merge, why, error}`. `why` is
  the host's reason when it won't merge by itself, never a failure; `error` why there is no pull
  request. A None `title` leaves an open one's text alone. With `withdraw`, a reason, it closes the
  open one with that comment, `number` None when none was open. It never merges, approves or reviews, and never opens a second;
- `proposal(ref, timeout=None)`: one pull request read by number or branch: `{number, url, state,
  head, sha, approvals, approved, changes_requested, checks, check_runs, check_links, mergeable,
  behind, auto_merge, why}`, `state` being `open`, `merged`, `closed` or `unknown`, which is what
  an unreadable one is, or one that took more than `timeout` seconds, always with a `why`.
  `check_runs`, optional, is each check on its head by name, one word each (`passing`, `failing`,
  `pending`), which close reduces to the base's `[git] pr_checks` (708); without it every named
  check is `unknown`, never passing. `check_links`, optional, is each failing check's own address
  by name, a plain `https://` one, which a red landing attempt names in place of the pull
  request's checks page (688); without it, or for a check it leaves out, that page is named.
  `approved` and `changes_requested` are
  the host's verdict on the reviews (with none required, the reviews'), and `behind` whether the
  branch must be updated before it can merge. Close calls it with no `timeout`; `pr_reading.py`, for
  `status` and the board, with one, and caches the reading in `sdlc-pull-requests.json` in the git
  common dir (`PR_CACHE`). With `ref` None, what the repo allows: `{rebase, squash, merge,
  auto_merge, delete_branch, repo, signed_in, why}`, each None when it couldn't be read.
  `delete_branch` is whether the host deletes a merged branch itself, and `repo` the `owner/name`
  whose settings these are, read in the same call (794);
- `open_proposals(base, limit, timeout)`: the open pull requests into `base`, a fork's among them,
  from one listing of the newest `limit`: `{open, more, why}`, each of `open` in `proposal()`'s
  shape with its `branch` and `title`, `more` whether the limit cut it, and `why` when it couldn't
  be read. Each may also give `fork` (true for a fork's), `author` (the login), `bot`, `draft`,
  `review_required` (a required review still to come) and `auto_method` (the method its auto-merge
  is on by, where `auto_merge` names a rebase alone), and a person's fork's `mine` (whether it is
  the signed-in person's own, read with no request to the host; left out when unknown, which
  reads as anyone's). A tracker that leaves forks out, or gives none of these keys, still works: each entry reads as the repo's own and a person's, its auto-merge on
  only as `auto_merge` says. Two callers read it: `pr_reading.py`, within `timeout` seconds and
  cached beside the others, for the teammates' changes and the pull requests no change owns that
  `status`, the board and `intake` show, and `land_record.py`, for a teammate's open
  retrospective; both leave a fork's out of a change's or a record's. A tracker without it shows
  none;
- `closing(numbers)`: the lines that close those issues as the pull request holding them merges,
  since the keyword is the host's: core puts them at the top of its text. Reads no network;
- `defused(text)`: `text` with nothing left in it that the host would close an issue by, and the rest
  as it was. Core passes a pull request's prose through it, the intent and the findings, before it
  adds `closing()`'s lines. Pure, and a second pass changes nothing;
- `owns(change)`: why the issue with the change's number isn't the one it was numbered from, or
  None: a pull request that says `Closes #N` closes it as it merges. Read before a first proposal;
- `land_facts(base, since, timeout, enough=2)`: the evidence setup's landing question shows, read
  and never set, each call within `timeout` seconds: `{requires_pr, protected, organisation,
  authors, capped, why}`, `requires_pr` whether a pull request is the only way onto `base`,
  `authors` the distinct people with commits on `base` since `since` (an ISO time), read until the
  window ends or `enough` are seen, `capped` when a bound on the reads stopped it short of both,
  and `why` the reason under each fact's name that couldn't be read, which is then None.
  A `base` the host doesn't have yet has none and needs no pull request. Only `pr-check --setup`
  calls it; a tracker without it gives every fact as None;
- `merge_requirements(base, timeout)`: what the host requires before a pull request merges into
  `base`, read and never set, each call within `timeout` seconds: `{checks, reviews, whole, why}`,
  `checks` the required checks by name (708), `reviews` the most approving reviews required (782),
  `whole` when every source of them was read, so what isn't listed isn't required, else `why`.
  Optional: only `pr-check`'s `required checks` and `auto-merge waits on` read it, and a tracker
  without it reads `unknown` for both;
- `permission(timeout)`: the signed-in account's role on the repo, `{role, why}`, `role` one of
  `read`, `triage`, `write`, `maintain` or `admin`, or None with `why` for anything else, a failed
  read or one past `timeout` seconds. Close reads it, in the run itself, to offer a direct landing
  where `[git] direct` names a floor (682), and `pr-check --setup` for its `pr_defaults`; a tracker
  without it offers none;
- `allow_auto_merge(repo, timeout)`: turn on the host's *Allow auto-merge* in `repo`, `owner/name`,
  writing to that repo alone, `{why}`, None when it took, else the host's words (782, 794).
  Optional, and the one call that changes a repo's settings: only `sdlc.py allow-auto-merge` makes
  it, behind setup's yes, whose question names the repo and offers it on the GitHub tracker alone.

`/sdlc:review-pr` needs five more, and refuses a tracker without them:

- `pull(ref, into=None)`: one pull request by its number or its link: `{repo, number, url, author,
  title, body, state, base, head, draft, auto_merge}`, or `{why}` when it can't be read or no remote
  here is its repo's. With `into`, two ref names, it also fetches the head into the first and the
  base branch into the second, and moves no other ref;
- `review(repo, number, payload)`: post one review under the login, exactly as core rendered it:
  `(url, None)` or `(None, why)`. The one call that reviews;
- `reviewed(repo, number, marker)`: the login's own review whose body holds `marker`, as
  `(url, None)`, `(None, None)` with none, or `(None, why)`. Core asks before it sends again after
  a post that stopped;
- `upstream_unavailable()`: why the tracker can't be used here, such as `gh` missing or not logged
  in, or None. Reads no network;
- `login()`: the login a review posts as, or None when it can't be read. Read once with the pull
  request and again before the post.

A tracker that reads the issues people file has `intake()`. The commands that read or mark issues
go through `_intake_tracker()`, which refuses a tracker without it: `intake` (`intake()`,
`dangling()`), `closes` and ship's `preflight` (`titles()`), `needs-info` (`needs_info()`), and
`mark-triaged` and `sync` (`mark()`, `open_marks()`, `open_numbers()`, `unmark()`, and
`closed_by()`). Close is the exception: once a change has landed, its record step marks issues
whenever the tracker has `mark()`, with or without `intake()`, calling `mark()`, `open_marks()`,
`open_numbers()`, `unmark()` and `closed_by()`. `closed_by()` is also read on its own, whenever
the tracker has it. Core says what the repo records about each issue
(`recorded_issues()`); these only read the tracker or set what core says, and each that writes
returns None or why not, and is safe to rerun:

- `intake()`: the open issues no change claims and triage hasn't marked, as
  `(issues, more, None)` or `(None, False, why)`, one waiting on its author coming back once they
  reply. `sdlc.py intake`, for `/sdlc:triage`;
- `dangling(recorded)`: the open issues marked triaged whose numbers `recorded` doesn't hold, as
  `(issues, None)` or `(None, why)`. `sdlc.py intake`, beside `intake()`;
- `titles(numbers)`: each issue's number, title, state and URL, or its `error`. `sdlc.py closes`
  and ship's `preflight`, for the issues a change's `closes:` line names;
- `open_numbers()`: the open issues' numbers, or None when they can't be listed. Every marking
  pass, to pass over a closed issue;
- `open_marks()`, optional: each open issue's number with whether it is marked triaged, whether it
  waits on its author, and its comments' bodies, in one listing, or None. A full marking pass uses
  it in place of `open_numbers()` to skip an issue already marked;
- `mark(number, comment, marker, parent=None, close=None, label=True)`: record triage on an
  issue: the comment once (under `marker`), marked triaged and no longer waiting, `parent` as its
  parent, and closed for `close` (`completed` or `not planned`). With `label=False`, for an issue
  that holds its own seed's entry on the register on GitHub issues (585), it is never marked
  triaged; core passes the argument only then. `sdlc.py mark-triaged`, `sync` for a change's
  `closes:`, and close once the change has landed;
- `unmark(number, comment, marker)`, optional: send an issue back to triage: the comment once
  (under `marker`), no longer marked triaged, and no parent. `sdlc.py sync`, for an issue the
  change marked that has left its `closes:` line and that nothing else the repo holds records
  (`withdraw_issues()`), only when the tracker also has `open_marks()`. A full marking pass
  (close, `mark-triaged`), for an issue it marked whose record went, unless a commit the base
  branch hasn't pushed closes it (`unmark_withdrawn()`), only when the tracker also has
  `open_marks()` and `closed_by()`. A dropped change's
  `closes:` issues are the tracker's own to let go, in `archive()`, with core's text;
- `needs_info(number, comment)`: ask the issue's author for detail, once until they reply, and
  mark it waiting. `sdlc.py needs-info`, for `/sdlc:triage`;
- `closed_by(message)`, optional: the issue numbers a commit message closes once it reaches the
  default branch, reading no network. The unpushed commits status, close and release report
  (`_unpushed()`), for the issues a push would close, and a full marking pass reads
  (`unpushed_closes()`), so it leaves an issue the push will close for the push.

`change` is a dict: the change's record (`id`, `slug`, `name`, `title`, `tier`, `stage`, `impact`,
`depends_on`, `updated`), its `branch` and `sha`, the `issue_title` its issue carries (the heading
without its id, or None when unread), the rendered `marker`, `body` and `comments`, an
`error` when it couldn't be rendered, `keep_from` with the register on GitHub issues (a line, `<!--
sdlc:filed -->`: on an issue whose body holds it alone, `sync()` and `archive()` replace only the
text above it, leave that line and the rest as they are, and never retitle the issue, 585),
`seed_body` for a dropped change on a seed's issue (the body it goes back to), `vocabulary` (every
tier, stage and impact, an impact's old name included, so its label comes off) and `fields` (the project doc's fields that are on, with the intent's
values: mirror these exactly, and never touch one that isn't there). A tracker never imports
`sdlc.py` and never reads `.sdlc/`, the change folder included; it has the standard library and the script's
PEP 723 dependencies, nothing more. Core never calls `gh`: every call lives in the tracker. Drive
it in the tests through a fake of its command-line tool on `PATH`, as the `gh` fixture in
`tests/conftest.py` does.

## Releasing

Releases are made with the plugin's own release loop: `/sdlc:release` from the main checkout,
then `/sdlc:publish`. `sdlc` and `sdlc-factory` always release as one version, held in both
manifests and `pyproject.toml`.
