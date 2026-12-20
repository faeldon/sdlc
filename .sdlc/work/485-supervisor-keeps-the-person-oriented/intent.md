---
id: 485
slug: supervisor-keeps-the-person-oriented
tier: 2
impact: minor
stage: shipped
created: 2026-12-20
opened: 2026-12-20T04:05Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-26
depends_on: [484]
serves: [O3]
origin: host
---

# 485 — The supervisor keeps the person oriented: where things stand and what's next, led by the person's ranked instructions

## Problem

When the factory is enabled, the person works out what's next from status lines, agent exits and
their own memory, and a supervisor's account of the queue drifts from what the scripts would say.
In another repo, a supervisor answering from conversation memory missed open bugs, a standing hold
and stalled changes until it read `status` and `sweep`, and its hand-written progress lines for the
person's workstreams drifted. That supervisor kept a practice the person relied on: after every
turn that did work, two parts, where things stand and what's next for the person. Nothing in this
plugin asks a supervisor for it, so each session invents it or doesn't, and it fades after a
context summary, when a skill's text is cut.

The person's priorities have no home either. `factory.py instruct` keeps the person's words about
the queue in the supervisor ledger, but each line must name a change or seed (`--names`), end on a
machine-read condition (`--until lands:<NNN>` or `said`), fit on one line, and has no order. A
priority such as "refactor the deploy handling", with nothing filed yet, is refused, and nothing
says which of several lines matters most.

The landing advice of 2026-12-20-20 (retired into this seed) belongs here too: whether to land a
ready change now or wait is one of the picks the supervisor makes for the person.

## Outcome

- `plugins/factory/prompts/orienting.md` exists, in prose, and the build and land skills name it.
  Its top says it covers one of the supervisor's duties, keeping the person oriented, and that
  running the agents stays in the build and land skills. Its first part, reading and judging, could
  later become an agent's instructions as it stands:
  - what to read: `status`, `sweep`, `train` and `instruct --list`, and what each instruction's own
    words say to check. `status` is an input, never the answer: the supervisor picks on its own
    judgment and doesn't explain where it differs;
  - the order of picks: an answer the person owes that blocks a running change, a step only the
    person can run, landing, a bug that blocks a lane, the next seed that serves a ranked
    instruction, outside work, releases;
  - landing now or waiting, a judgment weighing the host's deploy and cleanup, the change's nature,
    what waits on it, the changes in flight and where they really are, the host's landing gate
    time, the machine's load, and whether the person is leaving; the scripts supply facts, never a
    forecast or a rule;
  - noise to filter: a repeated version note said once a session, a long preview summarized as
    what changed with the full file named.

  Its second part is the person's session: the update after an agent, gate, check or train ends,
  something is filed, decided or answered, or the person asks, never by polling, one line when
  nothing changed; every write still behind its own question; instructions recorded only on the
  person's words; reread after a context summary.
- The update has three parts: a focus block of the ranked instructions in rank order, each with
  where it stands (what a command counted kept apart from what the supervisor read elsewhere, with
  when), one the person marks done shown ticked once, then gone; where things stand, three to six
  bullets, each naming the focus item it serves or none; next for you, a checklist of the person's
  steps as exact commands, `!` on those only the person can run, the items done since the last
  update shown ticked once. `orienting.md` gives this shape as an example, much like:

  ```
  Focus
  - [ ] I4 Sales mart phase 1: 4 of 6 seeds landed; S11 building, round 2 (counted)
          plan: 7 owner decisions open, 4 decided today (from the plan, read 10:40)
  - [x] I2 Get 484 landed: done today

  Where things stand
  - **484** (I2): gate green, reviewers on round 1
  - **380** (no focus): landed and deployed; you ran deploy-admin

  Next for you
  - [x] Ran deploy-admin for 380
  - [ ] 1. Land 484 now: alone on main, nothing else close to ready
  - [ ] 2. `! mise run deploy-admin -- 485` from main
  ```

  When nothing changed since the last update, it is one line ("Nothing needs you; 484's reviewers
  still running"), never the list again.
- `orienting.md` spells out the content above in prose, each part a requirement the spec names, not
  only the file's existence: the three-part update and its example; the order of picks; the
  landing-now-or-waiting judgment and what it weighs; `status` as one input, the pick the
  supervisor's own, never explained against `status`; counted facts kept apart from the
  supervisor's own reading, which says where it read it and when; the noise to filter; the
  triggers and the one-line form; rereading after a summary.
- An unranked instruction is applied as written and named in an update only when it changes what
  the supervisor does ("not deploying the portal: I1"); it is never listed in every update. The
  board and `instruct --list` show them all.
- A how-to-check may name any command or file, outside the repo included. Nothing guards what it
  runs or reads: the repo's own scripts refuse what they should, and the person allows a write
  outside the repo. The only guard is `instruct`'s existing refusal in an agent's session, on who
  writes an instruction.
- Claude Code's own features are reused, not rebuilt: `orienting.md` says `/goal` may hold a
  bounded stretch the person sets ("until 484 lands"), and a self-paced `/loop` may be a fallback
  heartbeat, both optional, both the person's to start; Claude Code's task list is not used, since
  it is off on current models and isn't a record; the reply's markdown checkboxes render next for
  you.
- Instructions are redesigned, still local and uncommitted in the git common dir: the person's
  words, free form and any length; no kinds, no required names, no machine-read conditions, no
  checked pointers; an optional rank (1 at the top), which makes a line a focus item, while an
  unranked line is a standing instruction applied as written; optional how-to-check words, which
  the supervisor drafts from what the repo already has, shows the person and follows. Only the
  person marks one done. Only the person, or the supervisor on the person's words, writes one, as
  `instruct`'s refusal in an agent's session already ensures. Lines written before read as unranked,
  their words unchanged. The board and `status` show ranked lines first, in rank order.
- A `SessionStart` hook with the `compact` matcher, in the factory's own hooks file, points the
  session back to `orienting.md` and the open instructions after a context summary.
- No new command, no progress counter, no goals in the direction doc, no new guards, no eval: the
  tests cover only `instruct`'s changed behaviour and the pins that already exist.

## Adds or removes

Adds one prompt file, a hook, and `instruct`'s rank and how-to-check text. Removes `instruct`'s
required `--names`, its machine-read `--until` conditions, its checked `--points` and its one-line
limit, which a free-form instruction doesn't need; removing them is the simplification. Nothing
underneath does the job instead: the build and land skills say what to run, not how to keep the
person oriented, and a skill's text is cut after a summary, which is why the hook is needed.

## Affected

- **Area:** the factory plugin: its prompts, the build and land skills, `factory.py`'s
  instruct commands, its hooks file; core's `status` and the board, which read the ledger.
- **Files & components:** `plugins/factory/prompts/orienting.md` (new), `plugins/factory/skills/build/SKILL.md`,
  `plugins/factory/skills/land/SKILL.md`, `plugins/factory/scripts/factory.py` (`cmd_instruct()`,
  `cmd_instruct_close()`, `instruction_state()`), its hooks file, `scripts/factory_records.py`
  (core's copy of the ledger reading), `scripts/sdlc.py` (`status`'s *Your instructions*),
  `scripts/board.py` and `scripts/board.html`, `plugins/factory/README.md`, `docs/FEATURES.md`,
  `AGENTS.md`'s factory paragraph, and the tests of `instruct` and the pinned copies.
- **Downstream:** every host with the factory enabled; the one repo known to use instructions keeps
  its open lines, read as unranked.
- **Contracts:** the supervisor ledger's row format (a file the plugin writes, read by core through
  a pinned copy); `instruct` stays a record that never acts, the person's write, refused in an
  agent's session; core never runs `factory.py`; the plugin's one core hook stays one, the new hook
  is the factory's.

## Constraints

- An instruction never acts on its own: anything that must stop a run still goes through `hold`.
- The person's words never go on a command line: through the words file, as today.
- Old ledger rows still read; nothing is migrated in place.
- No new script command, and no test of the prompt's wording.

## Open questions

- ~~Is `--until` kept as plain words only, or dropped from the command with its old rows read as
  words?~~ Resolved: dropped; old rows keep and show their `until`, and an old `lands:` line still closes on landing (spec R6, R7)
- ~~How does a rank change read in the ledger: a new row per re-rank, the latest winning?~~ Resolved: an `instruct --set` row per change, the latest winning per field, the line keeping its id (spec R5)
- ~~Does the hook's output name the file and the open ranked lines, or only the file?~~ Resolved: the file's path and the open lines in rank order, silent in an agent's session (spec R12)
