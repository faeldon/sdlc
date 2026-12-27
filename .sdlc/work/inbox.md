# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-27-13] [idea] Stop one running agent session without waiting for the timeout or a train cancel

Left undone by 624-agent-sessions-weighed, carried forward when it landed: [idea] Offer a stop for one running agent session, as `claude stop` gives for a background one: today only the three-hour `AGENT_TIMEOUT` or a train's `--cancel` ends one early.
See .sdlc/work/624-agent-sessions-weighed/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-17] [idea] The factory's tune and the retrospective point to each other's tune

Left undone by 625-tunes-are-pointed-to, which shipped the retrospective's pointer to `/sdlc:setup tune` alone, since `/sdlc-factory:tune` (616) wasn't on its base. `/sdlc-factory:tune` should end its report by naming `/sdlc:setup tune` when `sdlc.py tune` holds figures for the core keys that shape a factory run (`commands.check`, `commands.round_check`, `commands.land_rest`, `[review] sensitive`), saying which, read through `sdlc-path` and never editing `.sdlc/config.toml`. The retrospective's process pass should name `/sdlc-factory:tune` too when the setting its figures argue against is a `.sdlc/factory.toml` key.
Theme: retro
Raised 2026-12-27.

## [2026-12-27-18] [idea] train put-back refuses naming the round's code edits, or carries them

Left undone by 614-train-patches-faults-together, carried forward when it landed: `train._put_back()` ignores `landing._amend_record()`'s refusal. A change whose train round left code edits outside its folder (a round stopped on its third red gate, or ejected while running) keeps `runs/land-step.md` dirty, and `git reset --keep` refuses: `--eject` exits "couldn't put <change> back", and `--stop` reports it as a problem (581's own running-round case asserts only its exit). This predates 614; 614's R11 test ejects before the builders run, so it never meets it. Worth a change of its own: refuse naming the round's edits, or carry them.
See .sdlc/work/614-train-patches-faults-together/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-20] [idea] The landing's yes runs the skills' cases

`/sdlc-factory:land` runs a change's skills' cases before its question (`skills/land/cases.md`,
Step 1), behind a prompt of their own, so a batch with cases in scope asks twice: once for the
paid run, once to land. The landing's one yes should cover the run: the question shows the
cases and their cap, the yes runs them, and the train goes on when they pass; a case that fails
stops that change and shows it, so nothing lands on a failure nobody saw.
Theme: landing
Raised 2026-12-27.

## [2026-12-27-19] [nit] reword "the one place `factory.py` runs a `claude` session" to include `seed-spec`

Left undone by 627-sweep-sees-live-sessions, filed as a nit when it landed: AGENTS.md and the factory README say `agent` is the one place `factory.py` runs a `claude` session, but `seed-spec` (`cmd_seed_spec()`) runs `claude -p` too. That predates this change, so the sentence is left as it was on that point.
See .sdlc/work/627-sweep-sees-live-sessions/notes.md in its commit.

Theme: docs
Paths: AGENTS.md, plugins/factory/README.md
Cost: S
Value: low
Raised by: 627-sweep-sees-live-sessions

## [2026-12-27-21] [bug] A far-behind change's acceptance checks run twice at landing, behind two prompts

`/sdlc-factory:land`'s Step 3 runs `factory.py accept` before `train --begin`, and `--begin` then
brings a far-behind change up to date (`_bring_up_behind()`), so that run no longer covers the
tree as it stands: `train --run` stops at its first `commit` ("needs accept run before its
commit"), and the person approves `accept` a second time. A check that is a paid build bills
twice. The checks should run once, on the tree that lands.

How to see it: land a change `land-check` marks `behind`, with acceptance checks, and follow
Step 3 as written; the loop stops at `commit`, naming `factory.py accept`. A far-behind change
whose checks precheck had already `passed` stops the same way once brought up.

Severity: med
Paths: plugins/factory/skills/land/SKILL.md, plugins/factory/scripts/train.py
Introduced by: 415-landing-follow-ups-ignore-retry-and-behind
Theme: landing
Origin: host

## [2026-12-27-22] [bug] The idea case's grader misses the skill's other filing questions, so the case fails every run

`evals/idea/graders/asks-the-question.md` matches only `Append this idea to .sdlc/work/inbox.md
as <id> and commit`, the question for an entry with no design notes. The skill also ends at
`…as <id>, commit it as "File <id>" and keep its notes…` when it drafts notes, and at the grill
offer when an idea shows a sign of being unclear; a run ending at either fails the grader though
the skill did what it says. The grader should pass each of the skill's own endings before a write.

How to see it: `factory.py cases` on a change with `skills/idea/` in scope; `idea` fails on
`asks-the-question`, as it did at two landings, the latest on 2026-12-27.

Severity: med
Paths: evals/idea/graders/asks-the-question.md
Theme: cases

## [2026-12-27-23] [bug] Autopilot's landing runs acceptance checks before train --begin, so one far-behind change stops its whole train

`land_batch()` in `autopilot.py` runs `factory.py accept` for each change, then `train --begin
--by autopilot`, which brings a far-behind change up to date (`_bring_up_behind()`), so that run
no longer covers its tree. `train --run` stops at the change's `commit` ("needs accept run before
its commit"), a step autopilot can't take, and `train_ran()` ends it with `train --stop`, putting
back and holding every change not yet landed: a check is spent, and the rest of the train waits on
the person. Autopilot should run each change's checks once, after `--begin`, on the tree that lands.

How to see it: let autopilot land a batch holding a change `land-check` marks `behind`, with
acceptance checks; its train stops at that change's commit, and every later change is held.

Severity: med
Paths: plugins/factory/scripts/autopilot.py
Introduced by: 415-landing-follow-ups-ignore-retry-and-behind
Theme: landing
