---
id: 697
slug: worktree-flag-and-schedule-weighed
tier: 1
impact: none
stage: shipped
created: 2026-12-31
opened: 2026-12-30T16:19Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-30-23, 2026-12-30-28]
depends_on:
serves: [O7]
origin: self
---

# 697 — Claude Code's `--worktree` and `/schedule` are weighed against a change's worktree and autopilot

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two overlaps in `docs/FEATURES.md` still read `unevaluated`, so nobody has said whether the plugin
should keep its own part, and the retrospective of 2026-12-30 raised a seed for each:

- **`flag:--worktree` on `worktree`** (2026-12-30-23). `claude --worktree <name>` makes a git worktree
  under `.claude/worktrees/` and starts a session in it. `sdlc.py new --worktree` makes one there too,
  for a change.
- **`command:schedule` on `/sdlc-factory:autopilot`** (2026-12-30-28). `/schedule` runs a prompt in
  Anthropic's cloud on a timer, with nobody watching. Autopilot runs the factory from seed to landing
  while the person is away.

A person choosing between them finds nothing in the docs that says how they differ. The two that sound
alike do different jobs: one names and tracks a change, the other gives a session its own files; one
runs on this machine under bounds the person approved, the other in a fresh clone somewhere else.

- **Moves O7:** the plugin's worktree and its autopilot each say why they exist beside a built-in, or
  name the part the built-in should take over.

## Outcome

- `evaluation.md` in the change's folder weighs each pair on cost, behaviour and availability, as the
  process guide's *What Claude Code adds* asks, part by part, and ends each half with its own verdict,
  **keep** or **wrap**. Nothing is swapped here, so neither is an adopt.
- Both markers in `docs/FEATURES.md` carry their verdict's state.
- `docs/REFERENCE.md` says in a few lines what `claude --worktree` is for beside a change's worktree,
  and `plugins/factory/README.md` what `/schedule` is for beside autopilot, so a person can choose.
- It says plainly what autopilot has shown so far here: two runs, $8.72 and $23.76, that opened seven
  changes and landed none.
- What the docs and records don't settle is written as unknown, with what would settle it named as the
  person's to run.
- Each gap it turns up in the plugin's own side is an unticked line in `notes.md` with its proposed
  seed. No code changes.
- `./check.sh` passes.

## Adds or removes

It adds an evaluation, two marker states and two short paragraphs, and removes nothing. Whether
anything can go is the question it answers, and removing it would be a change of its own.

## Affected

- **Area:** a change's worktree, the factory's autopilot, and the feature map.
- **Files & components:** `docs/FEATURES.md` (two entries), `docs/REFERENCE.md`,
  `plugins/factory/README.md`, and the change's own `evaluation.md`, `notes.md` and `checks.md`.
- **Downstream:** `sdlc.py retro`'s harness reading, which stops proposing these two seeds.
- **Contracts:** none. The overlap marker's grammar is used as it stands.

## Constraints

- No code change, and no paid session, cloud task or worktree made to try either built-in.
- Only what was read or recorded is stated as fact. The facts under *Approach* were read from Claude
  Code's public docs on 2026-12-31, and are cited as that.
- `command:ship` and `command:steward` stay `unevaluated`: they are not this change's.

## Open questions

## Approach

Write the evaluation in the shape of 698's and 624's: what was read, a table a part, cost, behaviour,
availability, a verdict for each half. Check every claim about the plugin's own side against the code.

**`claude --worktree`, from `code.claude.com/docs/en/worktrees`:**

- It makes `.claude/worktrees/<name>/` on a branch `worktree-<name>`, from the remote's default branch,
  or from local `HEAD` by a setting. The base can't be set to a branch name.
- A name already there is opened, not made again.
- At exit, a clean worktree goes with its branch, unasked in an unnamed session; one holding work is
  asked about, and `remove` deletes the work.
- A sweep removes old worktrees Claude made for subagents and background sessions, past
  `cleanupPeriodDays`, unless they hold uncommitted or unpushed work. Its list of what it leaves alone
  names one made with `git worktree add` *outside* `.claude/worktrees/`.
- `.worktreeinclude` copies chosen gitignored files into a worktree Claude makes.
- `EnterWorktree` takes a `path`, and moves a session into a worktree that exists.

**The plugin's side to read:** `cmd_new()`, `_add_worktree()`, `_worktree_highest()`,
`closing.pull_base()`, `commands.worktree_setup`, `_step_remove_worktree()`, `cmd_checkout()`, and
where the skills use `EnterWorktree` with `path` and `ExitWorktree` with `keep`. The parts to weigh: the
name and number, the branch's name, the base, moving the session in, what a fresh checkout lacks, who
removes it and when, a second machine.

**`/schedule`, from `code.claude.com/docs/en/routines` and `cloud-environments`:**

- Each run starts from a fresh clone, on Anthropic's machines by default, and pushes to a `claude/`
  branch unless its prompt says otherwise. Nothing uncommitted or local reaches it.
- It runs unattended in auto mode, can't ask a clarifying question, and can still stop at a permission
  prompt.
- It starts on a timer, at most hourly, once at a set time, or by an API call or a GitHub event.
- Plugins enabled only in the person's own settings aren't there, nor, in Anthropic's environment, the
  marketplaces a repo's settings declare, or its `allow` rules.
- It needs a claude.ai login, and isn't available on an API key or through Bedrock, Google Cloud or
  Foundry. It is a research preview, and draws on the plan's usage.
- The docs set it beside two local ones: `/loop`, inside an open session, and desktop scheduled tasks,
  on the person's own machine.

**Autopilot's side to read:** `autopilot.py`'s docstring, `preview()`, `hold_causes()`, its budgets,
`AUTOPILOT_STATE`, the run lock and the records ledger in the git common dir, and the factory README's
*Autopilot*. The parts to weigh: what starts a run, the person's one yes and its bounds, where the
state lives, choosing and ordering seeds, building and reviewing, answering calls, holding what the
person must land, landing, the budgets, resuming, the summary. Weigh the timer apart: it is the one
thing `/schedule` does that autopilot doesn't. Say whether a local timer fits it better.

**Its record here:** `.sdlc/reports/autopilot/` in the main checkout is ignored, so these are the
figures. The run of 2026-11-23: 0.64 hours, $8.72, one change opened, held for a guarded path, none
landed. The run of 2026-12-04: 1.41 hours, $23.76, six opened, three held and three left mid-build when
the plugin's own code changed under it, none landed.

**To settle and file through `notes.md` where the code confirms it:**

- `sdlc.py new` makes a change's worktree inside `.claude/worktrees/` with `git worktree add`, takes no
  lock, and so sits where the sweep looks. The docs limit the sweep to worktrees Claude made. If that
  limit goes by the folder, a change proposed through a pull request, clean and pushed, holds no work
  by its rule, and could be removed after `cleanupPeriodDays`. Unknown: say what would settle it.
- `sdlc.py` never reads `.worktreeinclude`, so a host that already has one must say the same again in
  `commands.worktree_setup`.

**The verdicts expected** are `keep` for both. If the evidence supports `wrap` somewhere, say so and
set that marker instead.

**Steps:** read both sides; write the evaluation; set the two markers; write the two paragraphs, the
factory's beside *Why the loop is a script of the factory's own*; put the gaps in `notes.md`; add a
`checks.md` section for each marker and each verdict; run `./check.sh`.
