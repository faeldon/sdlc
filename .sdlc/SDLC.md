# Process

> The sdlc plugin's own answers to the process guide, which the skills read with this file
> (`docs.process.guide` in `sdlc.py config`). Each block here, a heading or a `- **lead**`
> bullet, stands in for the guide's block of the same heading path, or lead, when it holds text of
> its own, and is read after its parent's block there when the guide has none like it. A heading
> with nothing under it only places what follows. Copy any block of the guide here to change it
> for this repo; delete a prompt to keep what the guide says.

## The point of the process

### The failure it stops

**A change to the plugin that breaks the pipeline in a host repo it has never seen.**

Half of this plugin is prose a model follows, and a skill that reads well can still run a command
no `allowed-tools` rule covers, skip its WAIT, or lean on something only this repo has. The other
half writes into other people's repos: it numbers their changes, commits their folders and removes
them once landed, so a one-line slip renumbers or loses someone's work. Everything below exists to
put a checkable claim between a change and the people who rely on it.

## Tiers: the overhead control

### Always Tier 2, whatever the size of the diff

What can lose a host's work, hand out a number twice, or let something run unasked, found in a
repo the tests have never seen:

- **How numbers are allocated, or how a change's folder is committed, archived or removed**, and
  the `.sdlc/work/` layout. One line here can hand out a number twice or remove a folder that never
  reached `main`.
- **A change to what something a host already has means**: an existing config key, frontmatter
  key, file the plugin writes or trailer, its meaning changed or its writing stopped (042's
  `permission=`). A host's history and its retrospectives read the old meaning.
- **A skill's WAIT step**: what it approves, or when. It is the plugin's main promise to a host.
- **An `allowed-tools` rule that lets a command that writes run without asking.**

An additive change goes by its size instead: a new config or frontmatter key whose default keeps
today's behaviour, a new read-only output (a field in `status`'s or `retro`'s JSON), a new trailer
line beside the old ones, or an `allowed-tools` rule for a read-only command already in the skill's
bash blocks, which `tests/test_skills.py` pins.

## Where a change is worked: one worktree per change

### What a worktree needs

A fresh worktree needs nothing: `uv run` builds its own `.venv` the first time the gate runs.
The session itself runs the *installed* plugin, not the worktree's copy, so to try an edited skill
start a second session with `claude --plugin-dir .claude/worktrees/NNN-slug`.

## Running the stages

### Stage 1 — Plan → `/sdlc:intent`

#### Push-backs at Stage 1

**Is this mechanism or one host's policy?** The plugin knows nothing about what a host builds. A
change that only makes sense for one repo belongs in that repo's `.sdlc/config.toml`, templates or
docs, not here; if it needs a new key to get there, the key is the change.

### Stage 4 — Test

#### The gate and the slow gate

Here the gate is `./check.sh`: ruff, the formatter check, pytest, and `claude plugin validate
--strict`. pytest includes `tests/test_adoption.py`, which runs a change from `new` to `close` in a
bare scratch repo through `uv run --script`, and `tests/test_archive.py`, which drives GitHub
through a fake `gh`, so it stays offline. There is no slow gate: nothing here needs a real
service. Ship's gate and CI's are `./check.sh` in full, CI's but on a push to `main` with the tree a
pull request's checks passed (docs/CONTRIBUTING.md, *The gate*). A factory build round's gate is
`./check.sh --round --remote`, the `round_remote`: `./check.sh --round`, which leaves out the slow
scratch-repo tests of the landing and the retrospective unless the round touches their code
(`tests/round_gate.py`), and, with a current impact map, every test none of whose reads the round
changed (`tests/impact_gate.py`, rebuilt by hand: docs/CONTRIBUTING.md, *The gate*), with its lint,
format check and pytest run on GitHub Actions on the private mirror the clone's `git config
gate.mirror` names, and the validates here, holding one agent slot while it waits. It needs the
network but is never skipped: with no mirror set, or a remote that can't reach its gate steps, it
exits 75 and the factory runs `./check.sh --round`, the `round_check`, here on a gate's share
(docs/CONTRIBUTING.md, *The round gate off this machine*). A landing through a pull request is gated
by CI's `linux` and `windows` on its pull request, the `[git] pr_checks` that `main`'s ruleset
requires, and by the two validates at the tip, the `pr_rest`, with no run on the mirror (714). A
direct landing's gate is the whole suite (no `land_rest`): `./check.sh --remote`, the `land_remote`,
its pytest across the same runners and the validates here, and `./check.sh` here, the `check`, only
when that exits 75. A red tip's bisected prefixes run `./check.sh --failed --remote`, the
`bisect_remote`, falling back the same way to `./check.sh --failed`, the `bisect_check`: only the
tests the tip's red record names as failed, or the whole check when it can't name them. Its pass
only says which change is at fault; the tip is gated by the whole suite.
A gate record's `Remote:` line names the remote that decided an attempt. So nothing runs the
whole suite on macOS before a change lands unless a remote can't run. Each remote runs first only
when it pays (575): a step whose own past runs here in under twice its remote's measured overhead
runs here instead. These gates run minutes against about a minute of overhead, so all stay
remote.

#### Checks only a person runs

`sdlc.py run-cases`, the skills' cases, is a paid model call each time, so it is the person's to
run and never a requirement's check. So are ship's behaviour check and its UI passes, which run
only at the person's prompt. So is any run of a remote gate against the real mirror
(`./check.sh --round --remote`, `./check.sh --remote` or `./check.sh --failed --remote` with
`gate.mirror` set), which spends its runner minutes, and the
mirror's setup: its copy of `gate.yml`, the rule protecting its `main`, and the clone's
`gate.mirror`.

### Stage 5 — Ship → `/sdlc:ship`

#### The path to users

A shipped commit reaches users in a release: `/sdlc:release` bumps the version and tags it,
`/sdlc:publish` pushes `main` and the tag to `faeldon/sdlc`, then `claude plugin
marketplace update sdlc` and `claude plugin update sdlc@sdlc` on their side. Their
install is a cached copy pinned to that version, so a push without a bump changes nothing for them. A clone registered as a marketplace from its own path is
read in place instead, so for its owner a change is live in the next session as soon as the
change is on `main` in the clone (close's direct landing, or its pull after the pull request
merges). `claude plugin list` shows `Read from:` when that holds, and
without it the owner is running a cached copy too. Ship stops before the push.

### Stage 6 — Maintain → `/sdlc:health`

#### What the scans watch

No scans are configured yet (`commands.scan` is unset), so `/sdlc:health` runs only
`sdlc.py vet`. The gate already pins the skills' shape and the vocabulary; a scan earns its place
when it finds something a test can't, such as a skill whose prose drifted from the script's flags.
