# Direction

> Rewritten by `/sdlc:retro` each time it runs; history keeps every earlier version. It says where
> the repo is headed, not what is being built: the changes are in `.sdlc/work/`, the seeds in
> `.sdlc/work/inbox.md`.
>
> Every goal and milestone has an id that carries from one retrospective to the next, and ends
> done, dropped or revised, never silently gone: `sdlc.py retro-commit` refuses a doc that drops
> an open one. The forms, which `sdlc.py retro` reads:
>
> ```
> - G1. No one loses a draft
> - ~~G2. Drafts shared between accounts~~ Dropped: nobody has asked for it
>
> ### M1. Drafts reopen where they were left
>
> What's true when it's done.
>
> Groups: 006, 2026-10-01-2
>
> ### ~~M2. Drafts sync every hour~~ Revised → M3: on every save, not on a timer
>
> ### M3. Drafts sync on every save
>
> Groups: 009
> ```
>

## Since the last retrospective

- G7 revised → G12: every change was factory-built (51 of 51, and all 47 the host repos closed,
  eight hosts read on one machine, a sample), so building through the factory is no longer the
  question. What's left is a landing that needs nobody, which G9 and G10 also wait on.
- G8 carried: a person's stops are a median 1 in both tiers, under O3's target of 4, and the lead
  time is a median 78 minutes (n 51) from 174. Cost is what's left: a Tier 1 is a median $5.12
  (n 34) from $2.99, a Tier 2 $15.68 (n 17) from $15.20.
- G9 revised → G12: spurious stops are 2 in 51 changes from 78 in 141. No landing approved itself
  (0 of 51) though `land.auto` is on, and no record says what stopped each one.
- G10 revised → G12: no change landed by autopilot (0 of 51); 729, 755 and 786 fixed how a run
  ends, is cancelled and resumes.
- G11 carried: the plugin grew. Its skills and prompts went from about 189,500 to 194,000 tokens,
  with 3 more commands and 3 more config keys; no skill was added or removed.
- M37 revised → M40: both seeds shipped (690, 691, and 726 beside them), and its mark was missed.
  By report date escapes are 0.78 per change, and 15 of the 40 name the landing, patch round or
  train code. The fixes there keep rewriting each other over who made each edit.
- M38 done: 692 and 693. 62% of idle time has a named cause, questions are 0.14 per change from
  0.32, and escapes by the window their change closed in are 0.02 from 0.10.

## Where we are

51 changes closed in two days (688 to 811), all through the factory, all measured, and v2.5.0 went
out with 46 of them, a median of 0.6 days after each landed. The models, Claude Code and the plugin
all moved underneath, so read every trend as a hint.

- **Escapes:** 40 bugs were reported and all 40 fixed, a median of a day each. 39 came from changes
  closed before this window: a back-test of the reviewers and the reviews of the landing code went
  looking for old faults. One came from a change closed in it (771). Three more changes (786, 789,
  794) tidied up after one landed a day earlier (755, 780, 782) and were filed as ideas, so 0.02
  is a floor.
- **Review:** no escaping change's review had named its bug. 25 of the code reviewers' 34 important
  findings are recorded as wrong, which overstates it: of the 22 the arbiter marked, 2 were false,
  11 real but minor and 9 true but against the spec.
- **Cost:** $440 in all, 9% of it waste. Most of the Tier 1 rise is the builder, $3.55 a change
  from $2.02, on changes that add a median 70 lines of code from 16. The `/code-review` trial is
  about $0.22 a Tier 1 change.
- **Delivery:** agents are 44% of lead time, ready and waiting 25%, landing 25%, idle 7%, queued 1%.
- **Gate:** the landing tip's median is 494 seconds (n 32) from 562. No change that passed its round
  gate was put back by the landing's (n 50).
- **Code:** code grew from 88,045 to 94,612 lines and tests from 168,977 to 182,625. `landing.py`
  grew most, 4,806 to 5,609. `patch_round.py` changed six times, each time with `landing.py` and
  `factory.py`.
- **Tests:** 12,662 tests, 8,587 seconds summed. Ten are slow and ten have drifted from their code;
  nine of the ten slowest have no recorded failure, in records that name a test for 119 of 139
  failed gates.
- **Prose:** the retro skill is the largest at 11,971 tokens, then ship (8,363) and the factory's
  build (7,969).
- **Users:** no bug was reported from a host against v2.5.0. 2 of the 51 changes came from a host.
- **Follow-through:** 16 of 17 done; the other, 2026-12-30-20, was declined on purpose.
- **Work mix:** debt 43%, fixes 39%, capability 18% (n 51). No target mix is set.

## Goals

- G8. A change costs little: its person's stops within O3's target, its host's context small, and
  its review quick (O3, O5)
- G11. The plugin dictates less with each release: it keeps what controls what a model may do,
  removes what dictates how it works, and leaves to Claude Code what Claude Code does itself, with
  escapes, rework and stops watched after each removal (O7, O5)
- G12. The factory lands a clear change, and autopilot a bounded goal, without its person, and the
  records show both let through no more bugs than a landing the person read (O3, O6)
- ~~G7. The factory takes a change from intent to `main` with trust kept~~ Revised → G12: every
  change is factory-built now; landing without its person is what's left
- ~~G9. Trust in the factory rests on evidence~~ Revised → G12: false stops are rare; the evidence
  still missing is why no landing clears itself
- ~~G10. Autopilot runs a bounded goal unattended~~ Revised → G12: it waits on the same evidence

## Milestones

### M39. The retrospective's figures say what they mean, and can be asked

A person or a retrospective can ask the change records about any repo's changes, built by hand or
not, and a repo keeps its own questions. An escape is dated by the change that caused it, and a
dropped finding says why it was dropped.

Groups: 2027-01-01-3, 2027-01-01-4, 2027-01-01-6, 2027-01-01-7

Serves: O4

### M40. One module says who made each edit

A landing, a train and a patch round all ask the same code which round made an edit. The next
retrospective finds no bug in that code from a change closed after it.

Groups: 2027-01-01-5

Serves: G12, O2

### M41. What keeps a landing from clearing itself is known

Each landing records the signals that made it ask, so the next retrospective can name the commonest
and remove it, or say it earns its stop.

Groups: 2027-01-01-8

Serves: G12

### M42. The plugin's prose shrinks

The skills and prompts hold fewer tokens at the next retrospective than the 194,000 they hold now.

Groups: 2027-01-01-9

Serves: G11

### ~~M37. Each landing way has its own module and its own tests~~ Revised → M40: its seeds shipped (690, 691), but 15 of 40 escapes name the landing, patch round or train code

### ~~M38. A change's waiting is named, and a default is never its own question~~ Done: 692 and 693; 62% of idle time named, questions 0.14 per change from 0.32

## Proposed intents

None proposed.

## Next major release

None planned. A major is the person's decision (546), never added up from the changes' impacts. A
batch that lands itself (G12) would change how the plugin is used, and could be one.

## Dropped findings

- **Tightening the review on the escape rate** (0.78 from 0.06): 39 of the 40 came from older
  changes, and the trial of a second code reviewer is at 15 of its 30 changes. Its end decides.
- **The ready wait** (25% of lead time, 58% of that handed to the person): a median of 14.5 minutes
  in a train, and batching landings is the person's choice. M41 is the way to shorten it.
- **The Tier 1 cost rise:** traced to bigger changes, above, not to the reviewers.
- **Dollars by role beside last window's:** the change records answer it now, and 2027-01-01-4
  lets a repo keep the question.
- **Retiring the `docs.review` key:** every doc's path is a key, so removing one leaves an
  exception and a shim to save one line.
- **One locked path for the register's copy:** 807 added the lock.
- **2026-12-30-20 read as vanished:** the register moved to GitHub issues between the last
  retrospective and its retirement, so the figure looked in the file. It happens once in a repo.
- **The slow and drifted tests:** `/sdlc:survey` reads them.
- **Test processes** (68,609 from 61,458): the suite grew and its gate got quicker.
- **`sdlc.py` and `factory.py`** (19,065 and 17,688 lines): size alone isn't a repeated failure.
- **Repeats** (24 paths): `landing.py` and `patch_round.py` are M40's; the rest are the shared docs
  and scripts most features pass through.
- **Spend outliers:** small changes with few code lines, whose size explains them.
- **The one record edited by hand:** the register's move to GitHub issues.
- **The work mix** (82% debt and fixes): a bug hunt the person chose.
- **`/ship` and `/steward`, never weighed:** the Claude Code snapshot is from 2026-12-27 and doesn't
  list them; a new one comes first.
