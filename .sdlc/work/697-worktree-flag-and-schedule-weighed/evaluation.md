# Evaluation: `claude --worktree` against a change's worktree, `/schedule` against autopilot

> Read on 2026-12-31, Claude Code 2.1.352. The built-ins' facts are the intent's *Approach*, read
> from Claude Code's public docs (`code.claude.com/docs/en/worktrees`, `.../routines` and
> `.../cloud-environments`) on 2026-12-31, and are cited as that. The snapshot
> `.sdlc/reports/harness-2026-12-27.json` lists the flag `--worktree` and the command `schedule`.
> No worktree was made with the flag, no routine was scheduled, and nothing paid was run. What
> neither the docs nor a record shows is written as unknown.

## What was read

- **The built-ins, as the intent's *Approach* records them.** `claude --worktree <name>`: a
  worktree at `.claude/worktrees/<name>/` on a branch `worktree-<name>`, from the remote's default
  branch or, by a setting, local `HEAD`, never a named branch; a name already there opened again;
  at exit a clean one removed with its branch, unasked in an unnamed session, one holding work
  asked about; a sweep of the worktrees Claude made for subagents and background sessions past
  `cleanupPeriodDays`, sparing one with uncommitted or unpushed work, whose list of what it leaves
  alone names one made by `git worktree add` *outside* `.claude/worktrees/`; `.worktreeinclude`
  copying chosen ignored files in; `EnterWorktree` taking a `path`. `/schedule`: a routine run
  from a fresh clone, on Anthropic's machines by default, pushing to a `claude/` branch unless told
  otherwise; unattended in auto mode, unable to ask, able to stop at a permission prompt; started
  at most hourly, once, by an API call or a GitHub event; without the plugins enabled only in the
  person's own settings, and, in Anthropic's environment, without the marketplaces or `allow`
  rules a repo's settings declare; a claude.ai login, no API key, Bedrock, Google Cloud or
  Foundry; a research preview drawing on the plan's usage; set by the docs beside `/loop` and
  desktop scheduled tasks, both local.
- **A change's worktree.** `scripts/sdlc.py`: `cmd_new()`, `claim()`, `_add_worktree()`,
  `next_id()` and `_worktree_highest()`, `_run_worktree_setup()`, `cmd_checkout()`;
  `scripts/closing.py`: `pull_base()`, `_step_remove_worktree()`, `_step_delete_branch()`; the
  skills' `EnterWorktree` (`skills/intent/SKILL.md`, the factory's spike) and `ExitWorktree` with
  `action: "keep"` (`skills/close/SKILL.md`, `skills/drop/SKILL.md`, the spike);
  `docs/REFERENCE.md`, *`.sdlc/work/` and worktrees* and *Going on with a change on another
  machine*. A search of the repo for `worktreeinclude` and `cleanupPeriodDays` outside this
  change's folder found nothing.
- **Autopilot.** `plugins/factory/scripts/autopilot.py`: its docstring, `preview()`,
  `begin_refusals()`, `cmd_autopilot()`, `autopilot_lock()`, `read_state()`/`write_state()`
  (`AUTOPILOT_STATE` in the git common dir), `run_loop()`, `spent()` and `hard_stops()`,
  `hold_causes()`, `code_changed()`, `hand_back()`, `end_run()`; `plugins/factory/skills/autopilot/SKILL.md`;
  the factory README's *Autopilot*; this repo's `.sdlc/factory.toml` (`[autopilot] enabled =
  true`) and `.claude/settings.json` (`enabledPlugins` naming `sdlc@sdlc` and `sdlc-factory@sdlc`,
  no marketplace declared).
- **Autopilot's record here.** `.sdlc/reports/autopilot/` in the main checkout, ignored, holds two
  runs' `summary.md`, read for the figures under *Autopilot's record*.

## A change's worktree, part by part

| Part | How `sdlc` does it | What `claude --worktree` gives | Covers? | What moving it would lose |
|---|---|---|---|---|
| The name and number | `new` claims the number under `_main_lock()` or from the change's GitHub issue, then names the worktree and branch `NNN-slug` after it; `_worktree_highest()` counts every directory under `.claude/worktrees/`, so a path that failed still holds its number | a name the person gives | **no**: no number, and nothing claims one | the one number every reader finds the change by (`names_change()`) |
| The branch's name | `NNN-slug`, the same as the folder and the worktree | `worktree-<name>` | **no** | a branch the readers, close's branch step and `checkout` all take for the change |
| The base | the base branch (`git.base`) or `--base`, brought up to the remote's first by `pull_base()`, only forward, refused by `trunk_refusal()` where it would write the base | the remote's default branch, or local `HEAD`; no branch can be named | **partly**: the remote's default branch is the base in the common case, but a host whose `git.base` isn't it, and `--base`, have no way in | the base a host names, and the pull that moves the local base only forward |
| Moving the session in | `/sdlc:intent` calls `EnterWorktree` with `path` set to the worktree `new` printed; close, drop and the spike leave with `ExitWorktree` and `action: "keep"` | `EnterWorktree` with `path`, the same tool | **yes**, already: the built-in is the one used | nothing; this stays as it is |
| What a fresh checkout lacks | the base branch's `commands.worktree_setup`, run from the main checkout with `{worktree}` and `{main}` filled, by `/sdlc:intent`, `open-seed` and `checkout`, read from the base branch so a change can't set its own | `.worktreeinclude`, copying named ignored files into a worktree Claude makes | **partly**: a copy covers files, not a setup that installs or links; and `sdlc` never reads `.worktreeinclude`, so a host that has one says it again in `worktree_setup` | a command the host owns, run for a change's worktree wherever one is made |
| Who removes it, and when | only close and drop, after their yes: `git worktree remove`, never forced, which refuses a dirty tree, then `branch -d`; a change proposed through a pull request keeps its worktree until it merges | at the session's exit, a clean one unasked in an unnamed session, one with work asked about; and the sweep past `cleanupPeriodDays` | **no**: a change outlives every session that works on it, the factory's agents among them | the worktree standing from `new` to close, whoever's session ends |
| A second machine | `sdlc.py checkout <NNN>` fetches the change's branch, makes its worktree where `new` would, rebuilds close's record of a proposal and runs `worktree_setup` | nothing | **no** | going on with a change elsewhere |

`_add_worktree()` puts a change's worktree under `.claude/worktrees/` on purpose, "because that is
where Claude Code keeps its own, so one gitignore line covers both". So the two share a folder,
and the parts above are why they don't share a job: Claude's names a session's scratch tree, and
`sdlc`'s names a change that many sessions work in.

### The sweep, on its own

`git worktree add` in `_add_worktree()`, which `new` and `checkout` (`_make_checkout()`) both
call, passes no `--lock`, and nothing in the scripts locks one after, so a change's
worktree is an unlocked one inside `.claude/worktrees/`, where the sweep looks. The docs limit the
sweep to worktrees Claude made for subagents and background sessions, and name a worktree made
with `git worktree add` outside `.claude/worktrees/` among what it leaves alone. Whether that limit
goes by a record Claude keeps of what it made, or by the folder, is **unknown**: the docs don't
say. If it goes by the folder, most of a change's life is safe by the sweep's own rule (a change
being built holds uncommitted work; a shipped one, under the local landing, holds a commit no
remote has), but one is not: a change proposed through a pull request (`[git] land = "pr"`, this
repo's) has its tree clean and its branch's commits on the remote, the `Close` commit only there,
and waits on GitHub for as long as review takes. By the sweep's rule it holds no work. Whether the
sweep counts a branch with no upstream, as `checkout` leaves one, as pushed is unknown too.
Settling it is **the person's to run**, not an agent's, since it makes a worktree and starts
sessions: in a scratch repo, a worktree made by `git worktree add` under `.claude/worktrees/`, its
branch pushed and its tree clean, a `cleanupPeriodDays` of 1 in that repo's settings, and a
session started there a day later, seeing whether the worktree is still there. A gap either way,
proposed in `notes.md`.

## Autopilot, part by part

| Part | How autopilot does it | What `/schedule` gives | Covers? | What moving it would lose |
|---|---|---|---|---|
| What starts a run | the person, through `/sdlc-factory:autopilot`'s one WAIT | a timer, at most hourly or once; an API call; a GitHub event | **no**: a timer can't give the yes a run needs (*The timer*, below) | the run approved before it starts |
| The yes and its bounds | `--preview` words the question: the goal, the seeds or themes, the dollar cap, the hours, the level, the budgets, the guards, the ranking; `--begin` fixes them in the state, refusing what the preview didn't show (`begin_refusals()`, `begin_ranking()`) | a prompt written once, run in auto mode; no question, though a permission prompt can still stop it | **no** | one bounded run the person read before it began |
| Where the state lives | `AUTOPILOT_STATE`, the run lock and the records ledger in the git common dir; the briefs and summary in the ignored `.sdlc/reports/autopilot/`; each change in its worktree | a fresh clone a run, nothing uncommitted or local reaching it | **no**: none of it is in a clone, and a record is a verdict only on the machine that made it | the run resuming from its state, and every record the landing trusts |
| Choosing and ordering seeds | the planner's waves, checked by the script against the ranking and the bounds (`read_plan()`), seeds only from the register | whatever the prompt says | **no** | the checked plan |
| Building and reviewing | each step `verdicts` names, a subprocess of `factory.py` (`AUTOPILOT_STEPS`), at most `parallel` at once, each agent a `claude -p` in the change's worktree and the machine's pool | one session in the cloud; plugins enabled only in the person's settings absent, and in Anthropic's environment a repo's declared marketplaces too | **no**: this repo enables `sdlc@sdlc` and `sdlc-factory@sdlc` in `.claude/settings.json` and declares no marketplace, so by the docs neither plugin loads there | the factory itself |
| Answering calls | a default as its default, a blocking call by its raiser's first option, each `→ decided by autopilot:` (`answer --by autopilot`) | can't ask; auto mode decides | **no**: the record of whose call it was is the factory's | every call marked as autopilot's, for the person to review |
| Holding what the person must land | `hold_causes()`: guards, the code the run runs, a contract line, a finding, a look, an unread acceptance check; handed back at `stage: test` (`hand_back()`) | nothing of its own | **no** | the changes held, as both runs here held them |
| Landing | a train, `Sdlc-Landed: by=autopilot`, onto the base branch or proposed as pull requests | pushes to a `claude/` branch unless told otherwise | **no** | the landing's checks, its train and its record |
| The budgets | review debt and change risk, computed by the script; a dollar cap from `runs/costs.jsonl`; the hours by the wall clock from `started` (`spent()`, `hard_stops()`) | the plan's usage, drawn on | **no** | a run that stops at the person's cap |
| Resuming | `--run` again reads the state and goes on, under the lock, which refuses a second loop | a run's clone is gone when it ends | **no** | a run that outlives its loop's process |
| Ending when its code changes | `code_changed()` against `--begin`'s digests ends the run | nothing | **no** | one run never mixing versions |
| The summary | `summary.md` and `escalations.md` in the run's folder, and `--summary` | the run's own session, to read | **no** | what to review, in one place |

### The timer

It is the one thing `/schedule` does that autopilot doesn't. Autopilot's start is the person's yes,
so a timer can't begin a run: a run begun on a timer would be one nobody read the bounds of, which
is what the one WAIT exists to refuse. What a timer could do is resume one: `autopilot --run` is a
plain script command that needs no session, the lock refuses it while a loop runs, and `--cancel`
and the budgets still stop it. Today a loop whose process ends (its session closed, the machine
restarted) waits for the person to run `--run` again, and the hours go on counting from `started`
meanwhile. That resuming needs this machine: the state, the lock, the worktrees and the records
ledger are all here. So a local timer fits it, and `/schedule` doesn't: the docs' own local two,
`/loop`, inside an open session, and desktop scheduled tasks, on the person's machine, or the
machine's own scheduler running the command. Whether resuming on a timer is worth a change is not
shown yet, since neither run here ended for want of one: the first ended when its planner opened
nothing more, the second when the plugin's own code changed under it. Proposed in `notes.md`, for
after a run lands something.

### Autopilot's record

Two runs here, from `.sdlc/reports/autopilot/*/summary.md`, both on this repo, where the plugin is
read in place:

- **2026-11-23:** 0.64 hours, $8.72 (API-equivalent). One change opened, `235`, from one of the
  three seeds it was bounded to, held for touching a guarded path (`scripts/closing.py`). None
  landed.
- **2026-12-04:** 1.41 hours, $23.76. Six changes opened (`250`, `251`, `252`, `256`, `257`,
  `258`): three held, each for touching the code the run runs and a guarded path, and three left
  mid-build when the run ended on the plugin's own code changing under it. None landed.

So autopilot has shown here that it plans, opens and builds, and that its holds hold; it has not
yet shown a landing. In this repo most changes touch the code the run runs, which autopilot holds
whatever `guards` says, so a run here lands only what stays outside the plugin's own directories.
Neither run says what autopilot costs per change landed, which is **unmeasured** until one lands.

## Cost

Neither built-in was run here, so no figure compares them. A change's worktree costs a `git
worktree add` and the host's `worktree_setup`, the same whoever made the tree. Autopilot's two runs
cost $8.72 and $23.76, API-equivalent, from the factory's `runs/costs.jsonl` rows. A scheduled
routine draws on the plan's usage, not on a dollar cap the person sets; what the same work would
draw there is **unmeasured**, and can't be measured while the factory can't load in a routine.

## Behaviour

`claude --worktree` gives a session a tree of its own, named by the person, from the default
branch, gone when the session is done with it. A change's worktree is the change's: numbered,
branched from the base the host names, set up by the host's command, kept across every session and
agent that works on it until close or drop removes it after a yes, and checked out on another
machine. The one part they share, moving a session in, `sdlc` already does with the built-in
`EnterWorktree`. The two meet in one place the plugin doesn't control: the sweep, whose reach
into `.claude/worktrees/` is unknown.

`/schedule` runs a prompt somewhere else, unattended, on a timer. Autopilot runs here, behind a
yes naming its bounds, with its state, its worktrees, its records and the machine's pool all on
this machine, and the factory's plugins loaded from the person's settings. In a routine's fresh
clone none of that is there, and the routine can't ask the person anything, where autopilot's one
question comes before the run.

## Availability

`claude --worktree` is in the snapshot of 2026-12-27; its earliest version is **unknown**. A
change's worktree needs only git. `/schedule` needs a claude.ai login, isn't on an API key or
through Bedrock, Google Cloud or Foundry, and is a research preview. Autopilot names no login of
its own: its sessions are `claude -p` under whatever the person's `claude` runs with. Whether a
routine in a self-hosted environment, with the repo's marketplace declared, could load the factory
is **unknown**, and moot while the state it resumes from is on this machine.

## Verdict: a change's worktree

**Keep.** `sdlc` keeps its own worktree: the number, the branch, the base, the setup, the removal
behind a yes and the second machine are the change's, and `claude --worktree` gives none of them.
The part the built-in does that the change needs, moving the session in, is already the
built-in's (`EnterWorktree` with `path`). A wrap would have the flag make a tree `sdlc` then
renames, rebases and sets up, while still removing it at a session's exit. Two gaps are the
plugin's own, proposed in `notes.md`: the sweep's reach into `.claude/worktrees/`, unknown, and
`.worktreeinclude`, unread.

## Verdict: autopilot

**Keep.** Autopilot keeps running here, behind its one yes. A routine runs from a fresh clone
without the factory's plugins, its state, its worktrees or its records, can't ask the person, and
lands on a `claude/` branch, so nothing of autopilot could move into one. The timer, the one thing
`/schedule` adds, fits only resuming a begun run, and a local one fits that better; proposed in
`notes.md` for after a run lands. Two runs here, $8.72 and $23.76, opened seven changes and landed
none.

Markers set in `docs/FEATURES.md`, each `keep`: `flag:--worktree` on the `worktree` entry and
`command:schedule` on the `/sdlc-factory:autopilot` entry.
