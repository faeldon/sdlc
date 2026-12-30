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

- G7 carried: 141 of 142 changes this window were factory-built, and 70 of the 73 the host repos
  closed (nine hosts on one machine, a sample). No landing approved itself (0 of 141), so what's
  left is still a batch clear enough to land without asking.
- G8 carried: a Tier 1 change costs a median $2.99 (n 79) from $2.53, a Tier 2 $15.20 (n 63) from
  $14.47. A Tier 2's stops are a median 4, at O3's target of 4, and a Tier 1's 1. A round gate
  takes 499 seconds (n 104) from 345 and the landing gate 562 (n 123) from 438.
- G9 carried: spurious stops fell to 0.55 per change from 0.81 (78 on 62 of 141 changes), and
  escapes by report date to 0.07 per change from 0.12 (10 of 142). No escaping change's review
  named its bug, and 22 of the window's 32 bugs are tied to no change.
- G10 carried: no change landed by autopilot this window (0 of 141).
- G11 carried: M36's six removals shipped, yet nothing else was subtracted: review bullets went
  60 to 61, and from v2.2.0 to v2.4.0 skills went 25 to 28 and commands 101 to 114.
- M36 done: 549, 550, 552, 569, 597 and 624 shipped, and 642 took the evidence check out of the
  stops altogether. Spurious stops are 0.55 per change over the window, above its 0.3 mark; most
  are from builds before 642, so G9 reads the figure again next window.
- M34 revised → M37: its seeds shipped (489, 492, 493) and escapes fell to 0.07 per change by
  report date from 0.12, but not under 0.05. 4 of the 10 escapes name the train, landing or
  autopilot code, so the next step is that code's shape, not another review rule.
- I1 done: 549 added the simple-harness principles and their bet to the product doc.

## Where we are

142 changes closed in six days (536–686), 141 through the factory, 1 by hand, all measured, and
two releases went out, v2.3.0 and v2.4.0, a median of 1.7 days after each change landed. Claude
Code moved from 2.1.352 to 2.1.358, Fable 5.2 runs appeared on 18 changes, and the plugin moved
from 2.1.0 to 2.3.0 underneath, so read every trend below as a hint.

- **Delivery:** the median factory lead time is 174 minutes (n 141) from 183.5. Agents are 16% of
  it, idle 29%, ready and waiting 21%, landing 18%, queued 15%. 69% of the idle time has no named
  cause, and 81% of the ready wait is a change handed to the person. Four changes ran at once at
  the median, ten at most.
- **Gate:** a round's median is 499 seconds (n 104) from 345, and the landing tip's 562 (n 123)
  from 438, on the same class of machine.
- **Stops and decisions:** questions are 0.32 per change from 0.71 (45: 4 blocking, 20 defaults,
  21 looks). The person kept all 20 defaults; 14 of the 21 looks led to a fix.
- **Review and escapes:** 10 escapes reported, 8 changes at fault, 6 of them Tier 2. Docs raised
  the most important findings in round 1 (24), then test (18). Every important finding judged
  wrong was the same one, a test "on invented shapes" (550, 553, 591).
- **Cost:** $1,361 in all, $1,101 of it Tier 2; 15% of it waste, $152 of that rework. 15% of
  Tier 2 builds pass their first round (n 62), 64% of Tier 1's (n 79).
- **Code:** code grew from 70,360 to 88,045 lines and tests from 128,293 to 168,977.
  `scripts/closing.py` grew from 4,374 to 6,333 with the landing ways, `sdlc.py` to 18,402 and
  `factory.py` to 17,046. `tests/test_train.py` is 10,328 lines and 29% of the suite's time.
- **Tests:** the timed suite read whole: 11,507 tests, 6,593 seconds summed, a median of 0.1.
  Ten tests are slow and ten have drifted from their code.
- **Prose:** the retro skill is the largest at 11,810 tokens, then ship (8,357) and the factory's
  build (7,969). `AGENTS.md` was edited by 29 changes, 19 of them after 579 cut it to a map.
- **Nits:** 1 open, a day old.
- **Users:** nine host repos on this machine were read; they closed 73 changes this window, 70
  factory-built. 4 of this window's changes came from findings there.
- **Follow-through:** all 7 seeds, both milestones and the one intent the last retrospective set
  were done.
- **Work mix:** debt 49%, capability 30%, fixes 20% (n 142). No target mix is set.

## Goals

- G7. The factory takes a change from intent to `main` with a supervisor agent deciding what it can
  and calling the person only for what needs them, with trust kept. Its first evidence comes from
  a pilot project, the plugin's first host besides this repo (O1, O3, O6)
- G8. A change costs little: its person's stops within O3's target, its host's context small, and
  its review quick (O3, O5)
- G9. Trust in the factory rests on evidence: a landing stops only for what needs its person, and
  its escapes and stops are read beside the hand-built changes' (O6)
- G10. Autopilot runs a bounded goal unattended, and what it lands is read beside the supervised
  factory's: its stops, escapes and cost (O3, O6)
- G11. The plugin dictates less with each release: it keeps what controls what a model may do,
  removes what dictates how it works, and leaves to Claude Code what Claude Code does itself, with
  escapes, rework and stops watched after each removal (O7, O5)

## Milestones

### M37. Each landing way has its own module and its own tests

The ways a change lands (the local merge, a pull request, a direct landing, and the release's and
the records' proposals) each sit behind one interface in a module of its own, as the register
does, and a landing change touches one test file. Escapes per change, by report date, fall under
0.05, and none names the landing, train or autopilot code.

Groups: 2026-12-30-16, 2026-12-30-17

Serves: G9, O6

### M38. A change's waiting is named, and a default is never its own question

The idle share of lead time has a named cause for at least half of it, a default the build
assumed is settled by the approver or confirmed by the landing's yes, and a settled call the
person overturns is recorded. Questions fall under 0.2 per change with no rise in escapes.

Groups: 2026-12-30-18, 2026-12-30-19

Serves: G8, O3

### ~~M36. The factory's first prescriptions are removed~~ Done: 549, 550, 552, 569, 597, 624 and 642; spurious stops 0.55 per change from 0.81

### ~~M34. Escapes fall back under 0.05 per change~~ Revised → M37: its seeds shipped (489, 492, 493) and escapes fell to 0.07 from 0.12, not under 0.05; 4 of 10 name the landing code, whose shape is next

### ~~M33. A false stop is rare~~ Revised → M36: its seeds shipped (481, 490), but spurious stops rose to 0.81 per change; the citation rules are removed rather than read one more shape at a time

### ~~M35. The factory's machine, landing and record code each have their own module~~ Done: 491, 500 and 495; `factory.py` 15,285 to 13,815 lines

### ~~M24. The gate stays quick with two at once~~ Dropped: its seeds shipped and a gate's wait fell from 254 to 10 seconds, but a round still takes 473; at 6% of lead time the gate is no longer the lever

### ~~M25. Autopilot's first goal lands~~ Dropped: its seeds shipped through the supervised factory, leaving no theme for autopilot's first run; G10 carries the aim

### ~~M31. The evidence check stops no change for a command that ran~~ Done: 337, 402, 414, 441, 473 and 477; spurious stops 0.67 per change from 1.23

### ~~M32. The factory's hold and wait code has its own module~~ Done: 338

### ~~M13. The factory builds a change in the pilot project~~ Done: 28 of 30 host changes this window were factory-built (n 4 hosts), and a Windows host landed one end to end after 330, 332 and 333

### ~~M28. A landing lands the first time~~ Done: 289 and 311; ejections 2 and fixes 3 in 44, from 8 and 4 in 51

### ~~M29. A factory run stops only for what needs its person, and a ready change lands without waiting~~ Done: 290 and 308; spurious stops 1.23 from 1.39, ready-and-waiting 13% of lead time from 43%; the rest is M31's

### ~~M30. The factory's evidence and autopilot code each have their own module~~ Done: 292, 293 and 312

### ~~M26. The factory's new code has its own module~~ Revised → M30: the evidence code kept failing, so it moves first

### ~~M27. The factory's questions and waits are explained~~ Revised → M29: the stops are counted now; the next step is removing the commonest, and the ready wait

### ~~M20. A landing stages only what its change owns~~ Done: 198 and 199; 198 fixed 2026-11-20-27

### ~~M21. The gate stays quick as the suite grows~~ Revised → M24: its seeds shipped, but the round median rose to 261.5 seconds

### ~~M22. A default the person keeps never stops them~~ Done: 202 and 203; 24 of 26 defaults kept, the approver on Sonnet with no rise in escapes

### ~~M23. The scorecard reads true~~ Done: 204; 2026-11-20-31 retired

### ~~M16. The deep review can name the risky code~~ Done: 153

### ~~M17. Agents' test runs share the machine with the gate~~ Done: 155

### ~~M18. The skills' cases tell what a skill did~~ Done: 156; no `wrong` grader answers this window

### ~~M19. The suite and the nits stay small~~ Done: 191, 173, 192 and 166

### ~~M10. A Tier 2 change stops within its target~~ Done: 069; factory Tier 2 at 4 stops (n=34), hand-built still 8 (n=9)

### ~~M11. The review knows the window's escapes~~ Done: 078; escapes 2 of 86

### ~~M12. Each rule is said once~~ Done: 090

### ~~M14. A review reads only the code it touches~~ Revised → M16: 068 shipped; the risky code is what the review must name next

### ~~M15. Every goal answers to an outcome~~ Done: 092

## Proposed intents

- ~~I1. Add the simple-harness principles and their bet to the product doc~~ Done: 549

## Next major release

None planned. A major is the person's decision (546), never added up from the changes' impacts.
It would mark a release that changes how the plugin is used: G11's removals, once they settle,
or landing through pull requests becoming the default, could be one.

## Dropped findings

- **The cost rise** ($0.46 a Tier 1 change, $0.74 a Tier 2): the only pillar that moved the wrong
  way, beside gains in three others, with Claude Code, the models and the plugin all changed
  underneath.
- **The work mix** (49% debt): consistent with the simplification seeds the last retrospective
  set; no target mix is stated to measure it against.
- **Loosening the review on the falling escape rate** (0.07 from 0.12): the versions moved
  underneath, and M37's mark isn't met.
- **The tier mix** (63 of 142 Tier 2, 44%): down from 58%; nothing to act on.
- **The slower gates** (round 499 seconds from 345): a setting's question, left to
  `/sdlc:setup tune`.
- **`sdlc.py` and `factory.py`** (18,402 and 17,046 lines): taken up only after M37's split shows
  what a seam buys.
- **Repeats** (59 paths touched by 3 or more changes): `closing.py` is M37's and `AGENTS.md` is
  2026-12-30-21's; the rest are the shared docs and scripts every feature passes through.
- **Rework questions** (381 blame matches): the largest run is `evidence.py`, eight changes that
  ended when 642 removed the judge; 565's remote gate was followed by planned changes.
- **Spend outliers** (544, 547, 548, 556, 557, 562): small fixes with few code lines, whose size
  explains them.
- **`Bash:uv` errors** (245 of 3,195 calls, 0.08): mostly a test run red before its code.
- **The three largest skills** (retro, ship, intent): none holds a deterministic step its script
  doesn't already take.
- **`sdlc:spec` unused here for three windows:** the hosts ran it, so it stays.
- **Nits:** 1 open, under the threshold.
