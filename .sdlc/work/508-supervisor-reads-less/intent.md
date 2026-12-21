---
id: 508
slug: supervisor-reads-less
tier: 2
impact: patch
stage: shipped
created: 2026-12-21
opened: 2026-12-21T11:00Z
updated: 2026-12-21
shipped: 2026-12-21
idea: [2026-12-21-2, 2026-12-21-3]
depends_on:
serves: [O5]
origin: self
---

# 508 — The supervisor reads less: a new order of picks, orienting.md printed by its hook, and build and land split into a core and side files

## Problem

The factory's supervisor is a long-running session that reads three prompts again and again, and
two of them are mostly text a given run never uses. Both seeds come from one session's work on
2026-12-21.

- **`/sdlc-factory:build` and `/sdlc-factory:land` load whole every time (2026-12-21-3).**
  `plugins/factory/skills/build/SKILL.md` is about 22.6k tokens (bytes / 4, as `retro`'s `prose`
  counts them) and `plugins/factory/skills/land/SKILL.md` about 9.7k, and each invocation puts its
  whole text into the supervisor's context. Most of build's is branches a given run never takes:
  the seed path (~2.2k), the patch round (~1.2k), holds and their release, restarts, upgrades,
  Fable, reasks and parks (~4k across Steps 0 to 3), the answers that upgrade, move, amend or
  clarify (~1k), and *Words for a running change* and *Words about the queue* (~1.8k). In land,
  *Resuming* (~0.9k) and the cases' run (~0.4k). One session that day ran six builds and two
  landings before a context summary, about 155k tokens of skill text held in context, so the
  session summarized sooner, every later turn re-read that text from cache, and each summary cost
  a full rebuild of the prefix. The plugin already supports side files a skill reads only when a
  branch applies (`skills/intent/batch.md`; `tests/test_skills.py`'s `_side_files()`;
  `prose`'s `branches`), but neither factory skill has one.
- **`plugins/factory/prompts/orienting.md`'s order of picks is a flat list of seven (2026-12-21-2).**
  It ends at releases, ranks a finding (which stops nothing) first, never names a question the
  supervisor drafted that waits on the person's yes, has no pick that starts work when no
  instruction is ranked, and never grooms the register or settles a retrospective. It says ranked
  instructions order the items "within a rank", and also gives them a rank of their own, which
  left the person asking where focus work slots in.
- **The compact hook names `orienting.md` rather than printing it.** `cmd_instruct_hook()` in
  `plugins/factory/scripts/factory.py` prints "After a context summary, read <path> again", so the
  supervisor spends a turn on a `Read` before its first update. The file also repeats the build
  skill's *Words about the queue* (*Recording instructions*, most of *How to check*) and carries a
  long example update.

## Outcome

- `plugins/factory/skills/build/SKILL.md` holds the core loop (Step 0's common path, Step 1, the
  WAIT, Step 3's build, snapshot, verdicts, gate, fix, review, arbitrate, rework, approve,
  precheck, handback, decide, stop and mend, and Step 4), and each branch lives in a side file
  beside it that `SKILL.md` names with the plain condition that reads it. `land/SKILL.md` does the
  same for *Resuming* and the cases' run. `retro`'s `prose` shows each skill's `SKILL.md` at about
  half its size or less for build and about two thirds for land, with the rest under `branches`,
  and a test pins a ceiling on each `SKILL.md`'s size so it can't regrow unseen.
- Every WAIT stays in its `SKILL.md`, asking what it asks today, and every rule and command is
  still said once, in `SKILL.md` or a side file: `tests/test_skills.py` passes unchanged in what it
  requires, and a check of the change shows each command a skill ran before is still covered by
  an `allowed-tools` rule and still written in one of its files.
- `orienting.md`'s *The order of picks* is the four groups and ten picks below, with its rules,
  and its repeated sections are cut to a pointer to the build skill's *Words about the queue*:
  1. To unblock: (1) the pipeline is broken (a red base branch, a `vet --strict` problem, a deploy
     that stopped, a refused push); (2) a running change waits on the person (a blocking decision,
     a stop the supervisor can't mend, or a drafted spec or build question awaiting its yes).
  2. To finish: (3) land what is ready, now or with others, the defaults, findings, person's
     steps and cases folded into the landing's one question; (4) a step only the person can run
     after a landing.
  3. To start: (5) a high bug; (6) the ranked instructions, highest first, outside work the person
     named included; (7) other bugs, then keeping the lanes full with the next ready seed or theme
     when fewer changes build than the machine has room for.
  4. For upkeep: (8) landed work not on the remote, or a release that is due; (9) a retrospective
     that is due, or milestones with nothing left in their groups; (10) grooming the register
     (themes, retirements with reasons, `Priority:` lines the work has overtaken, nits whose code
     has moved), only proposed, each edit through the person's yes in `/sdlc:idea` or `/sdlc:bug`.

  Its rules: ranked instructions order the items within every rank and never lift one into a
  higher rank; a standing instruction may change a pick at any rank; before the person leaves,
  whatever would need them in the next hours goes first, in one dialog where it can; findings and
  version notes are said once and are never a pick.
- `instruct --hook` prints `orienting.md`'s text after a context summary, then the open
  instructions, in place of the line that names its path; in an agent's session it still prints
  nothing. `tests/test_supervisor.py` pins the new output.
- `./check.sh` passes.
- **Moves O5:** the supervisor's skill runs read only what they need: `build`'s and `land`'s
  `SKILL.md` tokens in `retro`'s `prose` fall, and the next retrospective's figures show it.

## Adds or removes

It adds side files to two skills, a size ceiling test, and a hook that prints a file it named
before. It removes the repeated sections of `orienting.md` and about half of build's always-read
text. Nothing underneath would do it instead: Claude Code loads a skill's `SKILL.md` whole, so the
only way to read less is to put the branches where only their condition reads them.

## Affected

- **Area:** the factory's supervisor prompts and its one hook.
- **Files & components:** `plugins/factory/skills/build/SKILL.md` and new side files beside it;
  `plugins/factory/skills/land/SKILL.md` and its side files; `plugins/factory/prompts/orienting.md`;
  `cmd_instruct_hook()` in `plugins/factory/scripts/factory.py`; `tests/test_skills.py`,
  `tests/test_supervisor.py`, `tests/test_prompts.py`; the factory README where it describes the
  hook.
- **Downstream:** every supervisor session in every host with the factory installed, and every
  `/sdlc-factory:build` and `/sdlc-factory:land` run. No agent reads either skill or
  `orienting.md` (`SESSION_PROMPTS` is never sent to one).
- **Contracts:** AGENTS.md's skill invariants (one WAIT in `SKILL.md`, side files named by it and
  holding no WAIT, commit or `sdlc.py ship`; a `Bash(...)` rule for every command); the process
  doc's always-Tier-2 rule on a skill's WAIT step; the factory's one hook, which still writes
  nothing and prints nothing in an agent's session.

## Constraints

- What each WAIT approves, and when, does not change: the split moves text, never a rule's
  meaning.
- No rule is lost in the move: a branch's text moves whole into its side file, and the condition
  that sends the supervisor there is stated exactly, so a run that needs it reads it.
- The hook still exits 0 whatever it meets, and its output stays plain text.
- The person's update format (three parts, two status groups, numbered next steps) is unchanged.

## Open questions

- ~~Where exactly each side file's line falls in build's Steps 0 and 3, and how many side files
  that makes?~~ Resolved: seven, grouped by the condition that reads them (spec R1 and Design).
- ~~Whether land is split too, or only build?~~ Resolved: land too, into `cases.md` and
  `resume.md` (R2).
- ~~Whether the hook prints `orienting.md` whole or only its second part?~~ Resolved: whole, since
  a summary cuts both parts and the picks are in the first (R13).
- ~~How a test pins the order of picks without pinning its prose?~~ Resolved: a `checks.md`
  section on the group names, the ten picks' lead words and the rules' key phrases (R11).
- ~~What size ceiling each `SKILL.md` gets, and whether it is a test or a `retro` figure?~~
  Resolved: both, a byte ceiling test and `retro`'s new `prose.factory_skills` (R8, R10).
