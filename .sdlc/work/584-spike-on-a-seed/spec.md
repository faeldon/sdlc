---
id: 584
slug: spike-on-a-seed
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 584 — A spike on a seed, run just before its spec · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code, each one a stated fact the design rests on:

- Every reader of change worktrees picks a change by its branch name against `DIR_RE`
  (`^\d{3,}-[a-z0-9][a-z0-9-]*$`): `_change_trees()`, `change_dirs()`, `ready_to_close()`,
  uninstall's refusals, `closing.py`'s trees, `holding._change_trees()` and `factory.py sweep`.
  Numbering's `_worktree_highest()` reads every worktree's branch and every directory name under
  `.claude/worktrees/` through `_number()`, which is `-1` for any name `DIR_RE` doesn't match. A
  bare register id (`2026-12-26-10`) *does* match `DIR_RE` and would read as change 2026, so neither
  the spike's branch nor its folder may start with the id.
- `seed` writes the seed folder's `notes.md` from the filed notes only when the folder has none.
  `start` hashes the notes it showed, and `open-seed` refuses notes changed since then. So findings
  appended after `seed` ran would never reach that spec-writer.
- Close measures a change from Claude Code's transcripts by each entry's `gitBranch`
  (`metrics._membership()`). A session that moves onto a branch with `EnterWorktree` shows that
  branch on its later entries: `/sdlc:intent` already depends on this. An interactive session's
  transcript carries tokens and turn times, never a dollar cost. The factory's own cost figures
  come from a `-p` run's result event, which an interactive session doesn't give.
- With the register on GitHub issues, a seed's notes live on its issue (`seeds_notes()` reads
  `sdlc.py entries --notes`), not in the filed file.

R1. `/sdlc-factory:spike <register id> [question]` exists as
`plugins/factory/skills/spike/SKILL.md`. It has `name: spike`, a description over 80 characters
that says when not to use it (not on an open change, where `stage: spike` serves; not in the
supervisor's session; not for filing a seed), `disable-model-invocation: true`, and
`allowed-tools` of `Read`, `Write`, `AskUserQuestion`, `EnterWorktree`, `ExitWorktree` and one
`Bash(...)` rule each for `factory.py config *` and `factory.py spike *`, written as the skill
runs them. It has exactly one `WAIT` heading, asked in an `AskUserQuestion` dialog whose yes
options preview what `spike --question` prints. It is on `tests/test_skills.py`'s list of skills
that write and in its set of every skill, so `test_every_wait_asks_in_a_dialog`,
`test_every_wait_names_its_preview` and the narrow-`allowed-tools` tests cover it and fail if any
of this is missing.

R2. The skill starts no session and never turns ultracode on. No bash block in it runs `claude`,
no `allowed-tools` rule names `claude`, and `factory.py spike` starts no process but `git` and
`sdlc.py`, plus, under `--check` alone, the base branch's `[commands] check`. A test in
`tests/test_factory_spike.py` reads the skill and the subcommand's subprocess calls and fails on
any other.

R3. `factory.py spike <id>`, given no flag, writes nothing. It prints the spike's `state`:
`none`; `open` (the state file and the worktree stand, with the worktree, branch, base commit and
`started`); or `ending` (an end began and stopped part way, with the answer it was given). A test
covers each state.

R4. `factory.py spike <id> --begin` refuses and writes nothing in each of these cases, each naming
its way on (one parametrised test):
- the id isn't a register id;
- the checkout isn't the main one on the base branch (`_location_refusals()`);
- the id isn't an open seed;
- an open change takes the seed (naming `stage: spike` on that change);
- a seed folder under `.sdlc/reports/seeds/` holds the id (naming `seed <lead> --discard` or
  the build in progress);
- the base branch's register is on GitHub issues;
- it runs inside a factory agent's session (`SDLC_FACTORY_AGENT_SESSION`);
- it runs under a live autopilot run (`autopilot_running()`).

R5. Otherwise `--begin` makes the worktree `.claude/worktrees/spike-<id>` on a new branch
`sdlc-spike/<id>` from the base branch's tip. It writes `.sdlc/reports/spikes/<id>/state.json`
(seed, worktree, branch, base commit, `started` in UTC) and prints: the worktree and branch, the
base commit, the entry's text, the filed notes' path and whether they exist, the command that runs
the suite (R7), and the heading the end will append under. A rerun while the spike is `open`
makes nothing and prints the same, with `resumed: true`. A test makes a spike in a scratch repo
and fails if the branch's tip isn't the base's or if a rerun adds a worktree or branch.

R6. A standing spike is never read as a change. With one open in a scratch repo, the test fails
if any of these changes:
- `change_dirs()`, `sdlc.py status`'s changes and `ready_to_close()` list it;
- `next_id()` moves;
- `factory.py sweep` names it;
- the board's state names it as a card.

R7. `factory.py spike <id> --check` runs the base branch's `[commands] check` in the spike's
worktree through `_run_check()`, with `child_env()`. It holds a gate's weight from the
`[machine] slots` pool and waits its turn in the gate queue as `factory.py check` does. Its output
and exit are the command's. Its ticket and hold are named `spike-<id>`, and `sdlc.py status`'s
Gate queue and Machine lines show them without error. It writes no gate record, no records-ledger
row and nothing in any change folder. It refuses with no open spike, or with no `[commands] check`
on the base branch. A test with a fake pool fails if it runs without holding the slots, if it
writes a record, or if status errors on its ticket.

R8. `factory.py spike <id> --question` reads `.sdlc/reports/spikes/<id>/findings.md`, which the
skill writes. It prints the WAIT's `question` and `preview`. The preview holds:
- the section exactly as it would be appended: `## From a spike, <date>`, then the line
  `> From a spike session on <date>, in a throwaway checkout of the base branch at <short
  commit>: what was tried and what it showed, never the person's decision.`, then the findings;
- the notes path;
- the worktree and branch it removes;
- how many uncommitted paths in the worktree are thrown away.

It records the findings' hash in `shown`. With empty findings, its question offers only ending
with nothing appended. It refuses, naming the fix in one sentence, when findings hold a `## `
line outside a code fence (use `###`); a `## ` inside a fence passes. It also refuses with no
open spike. Tests cover each, the fenced heading included.

R9. On the yes, `factory.py spike <id> --end` does the following, in order:
- refuses while `findings.md` differs from the hash `shown` holds;
- records the answer in the state file;
- appends the section to the filed notes `.sdlc/reports/notes/<id>.md` through
  `run_records.joined_notes()`. It first makes the file with `# <id> — <entry title>` when there
  are none. The bytes there before are a prefix of the file after;
- writes one row to `.sdlc/reports/spikes/<id>/records.jsonl` (R12);
- removes the worktree with `git worktree remove --force`, only at the path git lists on branch
  `sdlc-spike/<id>`;
- deletes the branch with `git branch -d`, never `-D`;
- removes `state.json`, `findings.md` and `shown`, keeping `records.jsonl`.

A test stops `--end` after each step in turn and fails if the rerun appends the section twice,
writes a second row, or leaves the worktree or branch.

R10. `--end --discard`, the answer that throws the findings away, appends nothing to the notes.
It writes the row with `kept: false` and cleans up as R9 does. A test fails if the notes change.

R11. Two off-path ends, each with a test:
- **The branch holds a commit** (the spike commits nothing, so this is a breach): `git branch
  -d` refuses. The end then removes the worktree and keeps the branch and the state file, and
  reports the branch, its commits and `git branch -D sdlc-spike/<id>` as the person's step. It
  exits non-zero, and a rerun after the person deletes the branch finishes. The test fails if any
  commit becomes unreachable.
- **The seed is no longer open at the end** (retired, or taken by a change meanwhile): the end
  appends nothing and writes no row, still cleans up, and says why.

R12. A record row holds only numbers and names: `seed`, `started`, `ended`, `kept`, `base` (a
commit), and `figures` or, when it is null, `why`. It holds no question text, no path and no
session id. A test fails on any other key.

R13. `figures` come from `sdlc.py branch-figures sdlc-spike/<id> --since <started>`, which
`--end` runs. It is a read-only command over a new pure function in `scripts/metrics.py`,
`branch_figures(dirs, branch, since)`. The function reads the transcripts in this repo's
transcript folders (`_project_dirs()`). It counts every entry on that branch at or after `since`,
with the sub-agent transcripts under each counted session (the shape `_subagent()` reads). It
gives `sessions`, `elapsed` and `agent` (minutes) and `in`, `cache_create`, `cache_read` and
`out`. It gives null with a `why` when `metrics.transcripts` is off or no entry is on the branch.
Its tests in `tests/test_metrics.py` are built from the shape of recorded transcript entries:
- a session that starts on the base branch and moves onto the spike's branch mid-way, its earlier
  entries uncounted;
- a sub-agent of it, counted;
- an earlier spike's entries on the same branch before `since`, uncounted.

R14. `factory.py seed` refuses an id with an open or ending spike, writing nothing, and names
`/sdlc-factory:spike <id>` to finish it first. A test in `tests/test_factory_seed.py` fails
otherwise.

R15. `open-seed` appends each row of every group id's `.sdlc/reports/spikes/<id>/records.jsonl`
to the change's `runs/spike.jsonl`, skipping a row already there by `seed` and `started`. It then
removes those spike folders. A test stops `open-seed` after the append and fails if the rerun
duplicates a row.

R16. Close's measuring reads the change's `runs/spike.jsonl` on its branch through a new
`run_records.spike_rows()`. `metrics.spike(events, summary, seeded=rows)` then adds to
`Sdlc-Spike`:
- `seed=<rows>` and `seed_kept=<rows kept>`;
- summed over rows with figures, `seed_elapsed`, `seed_agent`, `seed_in`,
  `seed_cache_create`, `seed_cache_read` and `seed_out`, each left out (never 0) when no row has
  figures.

A change with seed rows and no in-change spike gets the line with the seed keys alone, whether its
measure came from transcripts or from history. A change with no rows gets exactly the line, or
none, that it got before. `test_a_change_without_a_spike_reports_none` still passes, and new tests
in `tests/test_metrics.py` pin the keys of each case.

R17. The docs say it, each in the change. `docs/FEATURES.md` and `docs/PROCESS.md` name the skill
and the new `Sdlc-Spike` keys, as `tests/test_feature_map.py` requires (it fails otherwise). The
rest is checked by the `checks.md` section *The spike is documented*:
- the factory README: the skill's bullet, the `.sdlc/reports/spikes/<id>/` listing,
  `runs/spike.jsonl` in the change folder's listing, and *What sdlc reads and writes of the
  factory's*;
- `docs/REFERENCE.md`: `Sdlc-Spike`'s keys and `sdlc.py branch-figures`;
- `guide/process.md`'s `stage: spike` paragraph, one sentence naming the seed's spike, with
  `sdlc.py record` run so `drift` stays clean;
- `AGENTS.md`'s *Writes before a WAIT* (the new exception, the count one more) and its list of
  factory skills that write.

## Design

**One session, end to end.** The person opens a session of its own in the main checkout. They
start it with `claude --effort ultracode` when they want workflows; that is their opt-in, and
nothing in the plugin sets it. Then they type `/sdlc-factory:spike <id> [question]`. The skill's
steps:

0. `factory.py config`, then `factory.py spike <id>` (R3). A refusal is said as printed. `ending`
   goes straight to step 4 with the answer it holds, asking nothing, as a close resumes.
1. `factory.py spike <id> --begin` (R4, R5). This is the named write before the WAIT: a throwaway
   checkout of the base as it is, ignored, removed on every way out. It decides nothing the yes
   hasn't seen. Then `EnterWorktree` with `path` set to the printed worktree, as `/sdlc:intent`
   does. The brief is what `--begin` printed: the entry, the notes path, the command for the
   suite and the heading. The skill tells the session to read the notes. The question comes from
   the arguments, or the skill asks it in plain words.
2. The session does the work with Claude Code's own tools: workflows, sub-agents, edits and runs
   in the worktree. The skill prescribes no method. It says only that the suite runs through
   `spike <id> --check`, that nothing is committed, and that the worktree is thrown away.
3. The session drafts the findings (the question, what was tried, what it showed, what was thrown
   away) and runs `ExitWorktree` with `action: "keep"`. It then writes
   `.sdlc/reports/spikes/<id>/findings.md` in the main checkout.
4. **WAIT.** `spike <id> --question` (R8) gives the question and preview, asked in a dialog:
   `yes, append and clean up` / `edit the findings` / `not yet, keep working` / `no, throw them
   away`. `edit` rewrites `findings.md` and asks again. `not yet` re-enters the worktree. The yes
   runs `--end` (R9); the no runs `--end --discard` (R10). The skill reports what the end printed.

**Where it lives.** `factory.py` gets one subcommand, `spike`, with `--begin`, `--check`,
`--question`, `--end` and `--discard`. It sits in `factory.py` beside `seed` and `open-seed`,
whose helpers it reuses: `seed_folder()`, `_seed_items()`, `entry_text()`, `filed_notes()`,
`_location_refusals()`, `autopilot_running()` and the pool's admission behind `factory.py check`.
Its state lives in `.sdlc/reports/spikes/<id>/` in the main checkout, which ignores itself:
`state.json`, `findings.md`, `shown` and `records.jsonl`. Only `records.jsonl` outlives the end.
It is a folder of its own, not the seed folder, because no seed folder exists before
`/sdlc-factory:build` runs `seed`. It is not beside the filed notes either, which only the
functions `test_nothing_else_names_the_notes` lists may touch. The new append function joins that
list.

**The names.** The branch `sdlc-spike/<id>` and the folder `spike-<id>` both start with a letter.
So `DIR_RE` never matches them, `_number()` reads `-1`, and every reader in the first assumption
passes them by (R6). The worktree sits under `.claude/worktrees/` so one gitignore line covers it,
and so its transcripts land in a folder `_project_dirs()` reads.

**The figures.** `--end` runs `sdlc.py branch-figures`, so transcripts are still read by
`metrics.py` alone, behind `metrics.transcripts`. `factory.py` loads no new module of `sdlc`'s:
it runs `sdlc.py` as it does for `new`. The figures are taken at the end, on the machine that ran
the spike, while the transcripts exist. Claude Code prunes them after its cleanup period, and a
seed may wait longer than that before it's built. They count tokens and minutes, a lower bound:
the session's turns before `EnterWorktree` and after `ExitWorktree` are on the base branch, and a
workflow's agents count only where their transcripts sit under the session's `subagents/` folder.

**To the change.** `open-seed` carries the rows (R15). Close reads them through `run_records`,
the one reader of a run's records, and `metrics.spike()` gains its keyword (R16). The `Close`
commit then reports the seed's spikes on `Sdlc-Spike`, apart from rework, which never reads them.

**Edge cases.** These are the requirements that name them: a spike already open (R5's resume), a
stop part way through the end (R9), a commit on the spike's branch (R11), a seed retired meanwhile
(R11), a build started on the seed while the spike is open (R14), findings with a `##` heading
(R8), findings edited after the question (R9), and transcripts off (R13).

## Contracts touched

- **Every writing skill has one WAIT, asked in a dialog with its preview** (`tests/test_skills.py`).
  The spike's WAIT is at the end, before the one write that persists in prose: the notes the
  spec-writer will read. Its preview is the script's text (R1, R8).
- **Writes before a WAIT: AGENTS.md names ten, each a named exception.** This change adds an
  eleventh, **a policy edit, and the person's call**: `spike --begin`'s worktree, branch and
  `state.json`. Its docstring says why it decides nothing the yes hasn't seen: a throwaway checkout
  of the base branch, ignored, holding nothing the question approves, and removed on every way
  out, a no included. `--check` writes nothing. Without this exception, the WAIT would have to
  come first, and the notes it approves wouldn't exist yet to be shown (*Alternatives rejected*).
- **`.claude/worktrees/` holds one worktree per change, read through `change_dirs()` and
  `_change_trees()`.** Every reader keys on `DIR_RE`, so a spike's worktree there is never a
  change (R6). REFERENCE.md's *`.sdlc/work/` and worktrees* gains one sentence saying a spike's
  worktree also sits there.
- **Numbering: `_worktree_highest()` counts every name under `.claude/worktrees/`.** A spike's
  name reads `-1`, so it never moves `next_id()` (R6).
- **The `Sdlc-*` trailer contract, extended, never redefined.** `Sdlc-Spike` gains `seed*` keys.
  Every existing key keeps its meaning and value, and a change with no rows gets the line it got
  before (R16). `retro` already reads the line through `parse_trailers()`. Its spike summary is
  unchanged: a change carrying only seed keys counts among `changes`, adding 0 to `segments`,
  `agent` and `edits`.
- **`metrics.py` is pure; `factory.py` never imports `sdlc.py`.** `branch_figures()` is a pure
  function. The factory reaches it only by running `sdlc.py branch-figures`, and reads rows only
  through `run_records` (R13, R16).
- **The `[machine] slots` budget.** The repo's check, run through `spike --check`, holds a gate's
  weight as `factory.py check` does (R7). The interactive session's other commands, and its
  workflow agents', hold nothing: the per-command wrapper is set only on sessions `factory.py
  agent` starts. This is the intent's constraint met for the suite alone; see the questions.
- **Only the named steps push.** The spike pushes nothing, and its skill has no `git push` rule.
- **Destructive git flags.** `git worktree remove --force` throws away the spike's uncommitted
  work by design, which the question counts. It acts only on the path git lists on
  `sdlc-spike/<id>`. The branch goes by `-d` alone, so a commit on it is never lost (R11).
- **The register.** The spike never edits it, reading entries only through `entry_text()` and
  `_seed_items()`. With the register on issues it refuses (R4).
- **Design notes are only appended to, under their own heading with whose word it is** (intent
  constraint). Enforced by `joined_notes()`, the prefix test and the `##` refusal (R8, R9).
- **Autopilot and agents.** It is refused under autopilot and in an agent's session (R4). No new
  agent, so the agents table, `ROLES` and `test_no_agent_but_the_builder_runs_checks` are
  untouched.
- **The scripts run on Windows.** New writes pass `newline="\n"`, subprocess calls name
  `encoding="utf-8"`, and the worktree path compared with git's listing is `as_posix()`. The
  tests that need git worktrees in a scratch repo aren't marked `portable`.
- **Nothing about a project.** The tests use neutral seeds and titles.

## Alternatives rejected

- **Ultracode in the builder.** The evidence check reads each cited command from the builder's
  own session, so a sub-agent's runs would be refused as never ran. Sub-agents running checks
  would get round the slots budget. Parallel writers in one worktree conflict, and merging
  isolated ones back would be a second, unreviewed resolver.
- **A spike at filing.** Most seeds are never built, so a spike at filing would spend on ideas
  that may be declined, and its finding goes stale while the seed waits. A feasibility spike
  before filing is the exception the notes name; it isn't covered here (see questions).
- **A headless spike the script starts (`claude -p`).** "ultracode" in a `-p` prompt turns
  nothing on, a `-p` run waits for background workflows only up to a 10-minute cap, and whether
  `--agent` sessions keep the Workflow tool isn't documented. An interactive session the person
  starts sidesteps all three.
- **Running it in the supervisor's session.** A large workflow's output would crowd out the
  context the supervisor needs to track its changes. `disable-model-invocation` keeps the
  supervisor's model from starting it.
- **The subtraction: open the change first and use `stage: spike`.** Opening takes a number,
  commits a folder and may open a public issue for an idea the spike may show isn't worth
  building. `stage: spike` stays the by-hand path for an open change.
- **The WAIT at the start.** It would approve a worktree and a run, while the findings it most
  needs to approve don't exist yet. The notes are what the spec-writer reads as evidence, so the
  person sees them before they're written.
- **Claude Code making and removing the worktree itself (`EnterWorktree` with no path,
  `ExitWorktree` with `remove`).** Its branch's name and base, and when it refuses to remove,
  are the harness's, and nothing in this checkout pins them. The guard needs a name no change
  reader takes, the base branch's tip, and an end a rerun finishes. `EnterWorktree` and
  `ExitWorktree` still move the session in and out.
- **A session id kept and read at close.** The transcripts may be gone by then, or on another
  machine.
- **A dollar cost.** An interactive transcript carries none, and tokens and minutes are what
  `Sdlc-Spike` already carries.
- **Folding a seed's figures into `segments`, `elapsed` and `agent`.** That would redefine keys
  a host's history already holds.
- **The record in the seed folder (the intent's recommendation).** No seed folder exists until
  `/sdlc-factory:build` runs `seed`, and spiking while one exists would change notes `start` has
  already hashed.
- **Per-command slots for the spike's session.** The wrapper is passed in the environment of a
  session the factory starts. A session the person starts can't be given it after the fact
  without restarting it.
- **A new agent.** The work is the session's own built-ins. The skill only frames it and records
  it.

## Verification

Run with no person present:

```bash
./check.sh                                                     # the whole gate, green
uv run --group dev pytest tests/test_factory_spike.py -q       # R2–R12, R14, R15
uv run --group dev pytest tests/test_metrics.py -q -k "spike or branch_figures"   # R13, R16
uv run --group dev pytest tests/test_skills.py tests/test_feature_map.py -q        # R1, R17
uv run --quiet --script scripts/sdlc.py drift                  # nothing pending after guide/ edit
```

Healthy output: every test passes, and `drift` reports nothing for this repo.

The person's checks, which no test can run:

- Start `claude --effort ultracode` in the main checkout and run `/sdlc-factory:spike <id>` on a
  real seed. Check that after `EnterWorktree` the session's transcript entries carry
  `gitBranch: sdlc-spike/<id>`, which R13 relies on.
- Run a workflow in it, then check whether its agents' tokens show in the row's `figures`. If
  they don't, the workflow agents' transcripts aren't under the session's `subagents/` folder, and
  the figures miss them.
- Answer the end's question both ways on two seeds. Then check that `git worktree list` and
  `git branch --list 'sdlc-spike/*'` show nothing, and that the notes end with the section exactly
  as previewed.
- Build that seed with `/sdlc-factory:build <id>`. Check that the spec-writer's questions cite the
  spike's section, and, once the change closes, that its `Close` commit carries `Sdlc-Spike:
  seed=1 …`.

