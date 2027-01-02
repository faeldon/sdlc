---
id: 843
slug: one-yes-one-landing
tier: 2
impact: patch
stage: shipped
created: 2027-01-02
opened: 2027-01-02T02:00Z
updated: 2027-01-02
shipped: 2027-01-02
idea: [2027-01-02-4, 2027-01-02-3, 2027-01-02-5]
depends_on:
serves: [O2, O6]
origin: self
---

# 843 — A landing yes starts one landing, autopilot's summary lists the approver's notes, and a refused file keeps its fix

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three gaps the reviews of earlier landing changes left for later, each in what a landing tells or
takes from its person.

- **One yes can start more than one landing (2027-01-02-4).** `train --begin --by person` takes any
  change the last recorded landing question asked about, however old that question is, and even when
  a train has already begun on it. Nothing marks the record used. Answer yes for changes 001 and
  002, have 002 put back, and days later `train --begin 002 --by person` lands it with no new
  question. The same record lets `--way direct` begin again. An agent's session is already refused,
  so only a begin typed by hand, or a supervisor session that skips the question, reaches this.
- **Autopilot's summary leaves out the approver's notes (2027-01-02-5).** Since 831, a change whose
  approver left only plain notes lands without asking, and its report lists them. Autopilot's
  `summary.md` doesn't: `train_ran()` never reads the notes `train --run` gives, and
  `write_summary()` has no place for them. A person back from a run finds them only in each commit's
  message.
- **A refusal points at deleting reviewed work (2027-01-02-3).** A file that was untracked before a
  patch round opened, and that the round then changed, is refused at a change's first landing as
  `untracked files the build didn't write: remove each, or stage it with git add`. The round did
  write to it, and removing it loses the reviewed edit. 828 fixed these words for a change a train
  had put back, and left the first landing as it was.

## Outcome

- A person's landing answer starts one landing. Once a train has begun on it, `train --begin --by
  person`, with or without `--way direct`, refuses every change that question asked about until a
  new question is asked. The refusal says the answer was already used, moves nothing, and names
  `/sdlc-factory:land`.
- A begin refused before its train starts leaves the answer usable, so the person isn't asked twice
  for one landing. A train that stopped part way still resumes with no new question.
- The next landing question still leads with what changed since the last one.
- Autopilot's `summary.md` lists, under each change it landed, the approver's notes its commit
  carries, the unchecked ones first. A change landed while no loop was reading, or through a pull
  request that merged later in the run, is included.
- At a first landing, the refusal of a file a patch round changed names the round and says how to
  keep its edit, and never tells the person to remove it. Any other stray file is refused in
  today's words.
- Tests show each, and `./check.sh` passes.
- **Moves O6:** no change lands on an answer given to an earlier landing.
- **Moves O2:** no refusal's own way out throws a reviewed edit away.

## Adds or removes

Adds one field to the recorded landing question saying a train began on it, and one refusal that
reads it. Deleting the record instead would need no field, but the next question reads it to say
what changed, and a train under way reads it for the skills' cases. The summary's notes need no new
state if they are read from each landed commit, where they already are. The third part changes
a refusal's words at a first landing and adds no check.

## Affected

- **Area:** the factory's landing and autopilot
- **Files & components:** `plugins/factory/scripts/train.py` (`asked_refusal()`, `way_refusal()`,
  `_train_begin()`), `plugins/factory/scripts/landing.py` (`read_shown()`, `write_shown()`,
  `_ship_args()`), `plugins/factory/scripts/autopilot.py` (`write_summary()`), the land skill,
  `docs/REFERENCE.md`, the factory README, and their tests
- **Downstream:** the land skill, which begins a train right after its question; autopilot, which
  begins with `--by autopilot` and reads no question; a batch that approves itself (`--by auto`)
- **Contracts:** what a WAIT's yes covers; state in the git common dir written with no WAIT; the
  landing's refusals, each of which comes before its first write

## Constraints

- `--by auto` and `--by autopilot` begin as today: neither rests on a recorded question.
- A train under way, its resume, and a change the marshal adds to it need no new answer.
- A record written before this change reads as not yet used, and an older copy of the plugin still
  reads one this change writes.
- No time limit is added to an answer that was never used, unless the spec finds a reason.
- What lands, and which changes need a question, stay as they are. Only the words of the third
  part's refusal change, never whether it refuses.
- Autopilot's summary names no machine and no host, as today.

## Open questions

- ~~At what moment is the answer used?~~ Resolved: when the train begins, marked after every refusal
  and right before the train's state is first written (spec R4, R5). A run killed in between leaves
  a used answer with no train: one more question, and nothing lands unasked.
- ~~What should a begin do when it can't record that the answer was used?~~ Resolved: it refuses,
  writes no train state and moves no branch (spec R5).
- ~~When one change of the batch is left out of the begin, is the answer used for it too?~~
  Resolved: yes, a used answer covers no change (spec R3).
- ~~At a first landing, does `git add` on such a file let the landing take the round's edit, and is
  it the right way out to name there?~~ Resolved: yes to both; moving the file out of the worktree
  leaves it out, and a put-back keeps 828's words (spec R14, R15, R17).
- ~~Should the summary's notes come from each landed commit or from what `train --run` prints?~~
  Resolved: from each landed commit, through `train.commit_notes()` (spec R10).
