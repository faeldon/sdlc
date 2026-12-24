---
id: 552
slug: cut-supervisor-prose
kind: spec
created: 2026-12-24
updated: 2026-12-24
---

# 552 — The supervisor's prose is cut to a goal and the facts the scripts print · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

"The build skill" is `plugins/factory/skills/build/SKILL.md` and the seven files beside it. "The base" is the text at this change's merge base with `main`.

R1. `plugins/factory/prompts/orienting.md` is at most 6,000 bytes, under half of the base's 12,509. A new test in `tests/test_skills.py`, `test_the_supervisor_s_prose_stays_under_its_budgets`, fails above that.

R2. The build skill's eight files together are at most 62,500 bytes, under two thirds of the base's roughly 95,000. The same test fails above that. Its docstring records the base's and the new sizes, as 508's budget test does.

R3. The build entry of `FACTORY_BUDGETS` in `tests/test_skills.py` drops from 51,000 to the new `SKILL.md` size rounded up to the next 500. The existing `test_the_factory_build_and_land_skills_stay_under_their_budgets` then fails if `SKILL.md` regrows. Land's entry stays 33,000.

R4. Every guard in the *Guards kept* table below is still in the file it is in today, in the same words. A new test, `test_the_build_skill_keeps_its_guards`, holds the table, reads each file with its lines joined, and fails naming the file and the words when one is gone. It is written first and passes on the base's text before anything is cut.

R5. The build skill's bash blocks run the same `factory.py` commands as the base's, none dropped and none added. A new test, `test_the_build_skill_runs_the_same_commands`, compares the set of commands in the blocks with a list written from the base's text, and also passes before the cut.

R6. Each side file is still read on the condition that reads it today. `test_the_build_skill_keeps_its_guards` holds the opening words of each condition in `SKILL.md`, listed under *Conditions kept* below.

R7. The existing tests pass with nothing they assert removed or loosened. The gate runs them. A `checks.md` section, *Tests only tightened*, fails if the diff touches a file under `tests/` other than `tests/test_skills.py`, or removes any line there but the `FACTORY_BUDGETS` one.

R8. `orienting.md` still names the four reads that start an update (`sdlc.py status`, `factory.py sweep`, `factory.py train`, `factory.py instruct --list`). It still points to the layout's two files, `skills/status/SKILL.md` and `skills/status/factory.md`, found through `factory.py sdlc-path`. A `checks.md` section, *Orienting keeps its reads and its pointer*, greps for each.

R9. `orienting.md` no longer holds the sections *The order of picks*, *One change or several*, *Landing now or waiting*, *Noise to filter*, *Status is one input* and *Claude Code's own features*. A `checks.md` section, *Orienting's weighing is gone*, fails if any of those headings is there.

R10. The factory README's *The supervisor keeps you oriented* paragraph and the `orienting` entry in `docs/FEATURES.md` describe the file as it now stands, and neither says it weighs one change or several. A `checks.md` section, *The docs say what orienting holds*, fails if either still has the words `one change or several`.

R11. No script changes: nothing under `scripts/` or `plugins/factory/scripts/`, and neither `skills/status/` nor `plugins/factory/skills/land/`. A `checks.md` section, *Prose alone*, fails if the diff touches one of those paths.

Nits taken in: none.

### Guards kept

| File | Words that stay |
|---|---|
| `SKILL.md`, overview | `It never builds, reviews or edits code`; `The supervisor never lands or ships anything`; ``No agent commits, pushes or merges, and a change stops if its `HEAD` moves`` |
| `SKILL.md`, Steps 0 and 1 | `If there are refusals, show them and stop.`; ``If `fresh` refuses, show its refusal and stop.``; `It is a write before this skill's WAIT, by a named exception`; `never stashes, merges the base or forces`; ``it is the `--head` every `verdicts` is given``; `an ignored file that decides nothing` |
| `SKILL.md`, Step 2 | ``then asks the same dialog again from the same `start` output``; `It writes nothing and approves nothing.`; ``never read `on Fable` as direction words``; ``is the hold, never a `yes, <words>` direction``; `Do nothing more for this change until the person says yes.`; `Approval is for this run only.`; `Words never go in a command line`; `It is the one write before this WAIT, by a named exception` |
| `SKILL.md`, Step 3 | ``Do what its `next` says, and nothing else``; `never two changes' in one dialog`; `Never answer a decision yourself, and never tick one the person didn't answer.`; `never patch a verdict in, and never reset a commit`; `Never write the evidence or the verdict yourself`; `a second mend in a round is refused`; `This run never does: report it and leave it.`; ``Never write, edit or delete `runs/stopped.md` yourself``; ``Never run `factory.py accept` here`` |
| `SKILL.md`, Step 4 and *Out of scope* | `Never start either yourself.`; `Editing a review, verification or decision an agent returned, or writing one when an agent didn't.` |
| `answers.md` | `Only the person's answer upgrades a change`; `Only the person's answer moves a requirement`; `Only the person's answer adds a requirement`; `Only the person's answer changes or drops a requirement`; ``you never edit `spec.md` yourself``; `Nothing builds on the spec before that yes.` |
| `hold.md` | `nothing builds on a spec the person hasn't read`; `start no agent yet`; `a no leaves nothing approved` |
| `park.md` | `Start no agent and run no gate` |
| `patch-round.md` | `a plain yes builds nothing`; `words never go on the command line, only their id` |
| `rerun.md` | `Never pass the flag unasked, and never under autopilot.`; ``A plain `yes` runs no `fable` ``; ``Never run a reask `start` didn't show.``; `The words never go on the command line, only their id.` |
| `seed.md` | `The path makes no worktree, branch, issue, commit or number before the yes`; `never work the numbers out yourself`; `each deciding nothing`; `show the refusal and stop` |
| `words.md` | `Never put the words on a command line, never record words they neither gave nor approved as shown, and never add your own reading of them unasked`; `A dismissed or empty answer records nothing`; `that they haven't seen as it will be recorded and said yes to` |

### Conditions kept

| Side file | Its condition in `SKILL.md` opens |
|---|---|
| `words.md` | ``When the person gives words for a change at `stage: build` that answer no question asked`` |
| `seed.md` | `Given register ids rather than a change` |
| `rerun.md` | ``With `--model fable` among the arguments, or once `start` gives a `restart`, `upgraded`, `reask` or `fable` `` |
| `patch-round.md` | ``Once `start` gives `patch` `` |
| `hold.md` | ``Once `start` gives a `hold`, or a `released` that isn't null`` |
| `park.md` | ``Once `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints `parked` `` |
| `answers.md` | ``When the person's answer to a `decide` question needs clarifying`` |

## Design

**One test for each paragraph.** Given the script's output and the goal, would a capable model do the right thing without this text? If yes, it goes. What stays is of four kinds:

- a command to run;
- something only a yes approves;
- a guard;
- a fact no script prints.

The files are cut in place. No step is renumbered, no file is renamed and no text moves between files.

**What the scripts already say.** I checked these in the code:

- `start` words the whole question. `question`, `details`, `typed` and `preview` come from `build_question()`, `build_short()`, `ask_fields()` and `build_preview()`. They cover the gate, both depths' reviewers and rounds, every model and effort, the UI clause, the restart, the reask, the upgrade and each wait.
- `verdicts` gives `next`, `round`, `missing`, `mend`, `reask`, `way`, `problems`, `pending`, `depth` and `why` (`loop_state()`), and `agent` refuses a step it doesn't name.
- `runs/stopped.md` holds each stop's way on, in full sentences (`WAYS`, `WAYS_WHY`).

**`orienting.md`** becomes a title, its note and four short parts:

1. *The goal.* The person always knows where the work stands and what is next for them, from the scripts and never from the session's memory.
2. *The reads.* The four commands, then each instruction's own how-to-check words, which the supervisor may run and `/sdlc:status` only quotes. After a context summary, read them all afresh.
3. *The update.*
   - When: after a turn that did work, never by polling or on a timer, and one line when nothing changed.
   - Layout: `/sdlc:status`'s Step 3 and `factory.md`, found through `sdlc-path`. Read both at the first update and again after a summary. They also hold the order of picks and *Landing now, or waiting*, which the land skill sends its reader here for.
4. *What only this session knows,* one line each:
   - Background tasks it started are items too.
   - A design conversation still waiting on the person's word is one of their next steps. What it settles is written to the seed's `notes.md`, or proposed through `/sdlc:idea`, as soon as it is settled.
   - A ranked instruction orders the items within a pick and never lifts one to a higher pick.
   - Anything read outside the scripts says where and when it was read.
   - A command only the person can run carries `!`.
   - A version note or the `■ Setup` line is said once a session.

**The build skill, file by file:**

| Part | Goes | Stays |
|---|---|---|
| Overview | How decisions are settled and carried, which the approver and `decisions` do | The supervisor's role, where it ends, land before ship, the side-file rule, the `instruct --list` and `orienting.md` reads |
| Step 0 | The account of each `start` and `config` field, how depth is chosen, how the gate queues, the measure behind each wait | The commands, both refusals, the short list of keys the tests read, `docs` joining on its own, `hold.first` and the same-code rule, each side-file condition |
| Step 1 | The file-by-file list of what the run writes, and the terms `details` and `preview` already print | The change's own words first, the design notes, the four checks on a draft and its one recheck, `fresh`'s result, and one sentence: the run writes the code and this change's folder, and commits nothing |
| Step 2 | Nothing | All of it |
| Step 3 | When each step applies and what each agent is told | A bullet per step with its command and guards, where a mend is allowed, findings told once |
| Step 4 | The field-by-field report | What the person needs to land it, and the `ready` command |
| `answers.md` | Each step's account of the edit the script makes | The exact opening words of each answer, who may give it, the commands |
| `hold.md`, `park.md`, `rerun.md`, `patch-round.md` | Field lists, and what the README says of the record files | Commands, answers, reports and refusals |
| `seed.md` | The list of `seed`'s, `start`'s and `open-seed`'s fields | The order S1 to S4, the intent's shape, the notes, the seed's answers, the discard |
| `words.md` | Repeats of what `tell` refuses | The clarified-text dialog and its exact lines |

**Order of work.** First write the R4, R5 and R6 tests and see them pass on the base's text. Then cut `orienting.md`, then `SKILL.md`, then the side files, running `tests/test_skills.py`, `tests/test_factory_docs.py`, `tests/test_factory_seed.py`, `tests/test_holding.py`, `tests/test_factory_loop.py` and `tests/test_factory_decisions.py` after each file. The budgets and the docs come last.

**When a budget and a guard conflict, the guard wins.** If R2 can't be met without dropping something in the tables, the builder raises a blocking decision with the size it reached. It never drops the guard or raises the ceiling itself.

**Boundaries.**

- *Always:* keep the guards' exact words, and keep the WAIT step as it is.
- *Ask first:* any change to a listed guard, condition or ceiling, and any new script field.
- *Never:* edit `/sdlc:status`'s layout, the land skill or a script, and never move cut prose into another prompt or doc to meet a budget.

## Contracts touched

- **Each WAIT step (always Tier 2 in this repo).** Step 2 isn't cut. The question stays `start`'s, asked literally. The WAIT tests in `tests/test_skills.py` pass as they are, and R4 pins the parts they don't.
- **The skills' invariants in AGENTS.md.** One WAIT heading, 2 to 4 answers, a preview on each yes, one narrow `allowed-tools` rule per command, and every side file named in `SKILL.md`. The frontmatter isn't edited, and R5 keeps each rule used.
- **Writes before a WAIT.** `fresh`, the design notes, the `decisions.md` revise line, the seed folder and the spending of a hold's yes keep their wording as named exceptions, or their place in `hold.md` and `seed.md`. None is added.
- **The factory's hook.** `instruct --hook` still prints `orienting.md` whole and then the open instructions. Only the text is shorter, and `tests/test_supervisor.py` reads the file as it stands.
- **The Principles in `.sdlc/PRODUCT.md`.** This applies *The saddle, not the steering* and *Delete before adding*, and adds no prescription.
- **`[review] sensitive` and `irreversible`.** The diff touches none of those paths, so no invariant needs to change.

## Alternatives rejected

- **Rewriting the build skill from scratch.** Too much risk to the WAIT and the pinned text in one change. Cutting in place keeps the diff readable, one removal at a time.
- **Cutting it together with 550.** The removals go one at a time so a regression can be traced. The base already has 550's change.
- **A new script field in place of prose.** The likeliest was `verdicts` printing the command for its `next`. The tests need each step's bullet and command in the skill, so the field would repeat them. Nothing being cut is a fact that only prose holds, once the lines in *What only this session knows* are kept.
- **Folding `park.md` and `rerun.md` into one file.** It saves a heading or two, and a run that needs one would then read both. Their conditions rarely hold together.
- **Cutting Step 2.** It repeats some of `hold.md` and `rerun.md`. The intent says no WAIT is loosened or reworded, so the repeats are cut from the side files instead.
- **Keeping the ten picks as a shorter list.** `/sdlc:status` has its own order of picks, and two lists drift apart. Only the rule on ranked instructions isn't there, so that one line stays.
- **Checking the guards in `checks.md` alone.** O7 plans more cuts, and a later one could drop a guard by accident. That makes it a regression, which belongs in the suite.
- **Moving the cut text to the README.** It would hide the cost instead of removing it, and the README already covers the mechanism.

## Verification

The factory's gate and checks run these:

```bash
uv run --group dev pytest tests/test_skills.py tests/test_supervisor.py tests/test_factory_docs.py \
  tests/test_factory_seed.py tests/test_holding.py tests/test_factory_loop.py \
  tests/test_factory_decisions.py tests/test_prompts.py -q
./check.sh
```

Healthy output: every test passes, the three new ones among them, and `claude plugin validate --strict` reports no error.

The `checks.md` sections use only `grep`, `wc`, `test`, `git diff` and `git show`, with no `$`, redirect or `!`, so `precheck` can run them unattended. They compare with `git diff --merge-base main`. A check that something is absent ends in `grep -c . | grep -qx 0`, or uses `grep -L`.

For the person:

- **Try it once.** Start a second session with `claude --plugin-dir` on this worktree and run `/sdlc-factory:build` on a small change up to its question. Healthy: the change's own words come first, the question is `start`'s as printed, and a `no` leaves the worktree as `fresh` left it.
- **After a context summary** in that session, the shorter `orienting.md` is printed whole, and the next update has the three parts of `/sdlc:status`'s layout.
- **At the next retrospective,** compare the supervisor's tokens with the factory's stops, rework and escapes. If one of those rose and this cut explains it, put the text back.

