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

- G7 carried: 58 of 59 changes this window were factory-built, and 2 of the 3 the host repos
  closed (one machine's sample). No landing approved itself (0 of 58: 57 the person's, 1 shipped
  by hand), so what's left is a batch clear enough to land without asking.
- G8 carried: a Tier 1 change costs a median $2.53 (n 25) from $2.99, a Tier 2 $14.47 (n 34) from
  $12.50, and a Tier 2's stops rose to a median 4.5 against O3's target of 4 (Tier 1 2.5). A gate
  round takes 345 seconds (n 80) from 473, since rounds run `./check.sh --round`.
- G9 carried: spurious stops rose to 0.81 per change from 0.67 (47 in 33 of 58 changes), never
  ran 23 of them and the behaviour check 22 of those. Escapes by report date rose to 0.12 per
  change from 0.08, but 6 of the 7 came from changes closed before this window; this window's own
  changes have escaped at 0.02 (1 of 59) so far, none yet past the 28-day horizon.
- G10 carried: no change landed by autopilot this window (0 of 58).
- M33 revised → M36: its seeds shipped (481, 490), yet spurious stops rose to 0.81 per change, never
  ran 23 of 47. Reading one more citation shape after each stop hasn't held; M36 removes the
  citation rules instead.
- M34 carried: its seeds shipped (489, 492, 493). By report date escapes are 0.12 per change (7 of
  59), 6 of them from changes closed before the window; by close this window's are 0.02 (1 of 59).
  What's left is reading this window's changes by close once they pass the horizon.
- M35 done: 491, 500 and 495 moved the machine, train, patch-round and record code out;
  `factory.py` shrank from 15,285 to 13,815 lines.

## Where we are

59 changes closed in under four days (480–542), 58 through the factory, 1 by hand, all measured,
and two releases went out, v2.1.0 and v2.2.0, a median of 0.9 days after each change landed.
Claude Code moved from 2.1.347 to 2.1.357, Opus 5.6 and Sonnet 5.6 runs appeared, and the plugin
moved from 2.0.0 to 2.1.0 underneath, so read every trend below as a hint.

- **Delivery:** the median factory lead time is 183.5 minutes (n 58), 102 at Tier 1 and 288.5 at
  Tier 2. Agents are 29% of it, ready and waiting 27%, landing 27%, idle 14%; 59% of the ready
  wait has no timed cause. Three changes ran at once at the median, six at most.
- **Gate:** a round's median is 345 seconds (n 80) from 473, waiting 25 for the machine; the
  landing tip's is 438 (n 49) from 494.
- **Stops and decisions:** questions are 0.71 per change (41: 5 blocking, 15 defaults, 21 looks),
  and the person kept 13 of 15 defaults. Spurious stops are 0.81 per change, never ran 23 of 47.
- **Review and escapes:** 7 escapes reported, all from Tier 2 factory changes, and no escaping
  change's review named its bug; 9 of the window's bugs are tied to no change. The test review
  raised the most important findings in round 1 (17), then docs (14) and code (11).
- **Cost:** $658 in all, $582 of it Tier 2; 17% of it waste, $87 of that rework.
- **Code:** code grew from 63,187 to 70,360 lines and tests from 108,092 to 128,293.
  `scripts/closing.py` more than doubled, 1,844 to 4,374, with landing and releasing through a pull
  request; `sdlc.py` grew 1,071 lines to 15,433. `docs/REFERENCE.md` was touched by 20 changes and
  `landing.py` by 16 within two days.
- **Prose:** the build skill is the largest at 12,744 tokens, with 11,062 more in its seven side
  files, and `orienting.md` is printed whole after every summary.
- **Nits:** 7 open, 5 of them robustness, none older than a day.
- **Users:** nine host repos on this machine were read; they closed 3 changes this window, 2
  factory-built, all Tier 1. 7 of this window's changes came from findings there.
- **Follow-through:** all 12 seeds and 3 milestones the last retrospective set were done.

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

### M36. The factory's first prescriptions are removed

The design rule is in AGENTS.md and the review, and the first prescriptions are removed one at a
time, each watched at the next retrospective and put back if escapes, rework or stops rise: the
evidence check's citation rules, `orienting.md`'s and the build skill's how-to-think prose, the
fixed reviewer panel at light depth, and a required `plan.md` at Tier 2. `factory.py agent` is
weighed against Claude Code's background sessions and messages. Spurious stops fall under 0.3 per
change once the citation rules go.

Groups: 2026-12-23-23, 2026-12-24-1, 2026-12-24-2, 2026-12-24-3, 2026-12-24-4, 2026-12-24-5

Serves: G11, O7

### M34. Escapes fall back under 0.05 per change

The review names a new rule blind to a kind of line already there, the builder proves each new
requirement's test can fail before it hands back, and the escape rate is read by how each change
was approved. Escapes per change, counted by report date, fall back under 0.05.

Groups: 2026-12-20-9, 2026-12-20-8, 2026-12-20-10

Serves: G9, O6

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

- I1. Add the simple-harness principles and their bet to the product doc

## Next major release

None planned. 517 retired `sdlc-factory:spec` in 2.2.0, a minor release by the person's call, and
546, building now, makes every major release the person's decision, never added up from the
changes' impacts. A major would mark a release that changes how the plugin is used: G11's
removals, once they settle, could be one.

## Dropped findings

- **The release-rate rise** (escapes 0.12 per change by report date, from 0.08, n 59): 6 of the 7
  came from changes closed before the window, whose review M34's seeds have since changed, and
  this window's own changes escaped at 0.02 (1 of 59) against 0.09 (10 of 117) before. Tightening
  the review now would answer the last window's changes; M34 reads them by close next time.
- **`closing.py` more than doubled** (1,844 to 4,374 lines): the growth is landing and releasing
  through a pull request, whose last changes (536, 543) are still landing; weigh a split once S2
  is done, beside the module's churn then.
- **The tier mix** (34 of 59 Tier 2, against the bet that most changes are Tier 1): this window's
  Tier 2s are mostly pull-request landing, which changes what a host's records mean and is always
  Tier 2; read again next window.
- **The landing share** (27% of lead time, from 9%): it includes the trains' tip gates and
  resolves, and no cause inside it is timed; 2026-12-23-21 takes the ready wait beside it.
- **Repeats** (28 paths touched by 3 or more changes within 7 days): `landing.py` (16) was split
  by M35 in this window; the rest are `sdlc.py`, the shared docs and the skills every feature
  passes through, touched because the work is there.
- **Rework questions** (147 blame matches): most are 491's, 495's and 500's module moves taking
  over lines earlier changes wrote, planned under M35, not undeclared fixes.
- **A test-times pass:** the timed suite ran out its 600 seconds again while factory runs held the
  machine; 2026-12-24-6 takes the drifted tests, and no test is named for its time.
- **The rule added** (the review bullet "A new rule blind to a kind already there", 489): too new
  to weigh against the stops.
- **Spend outliers** (502, 503, 506, 508 and others): test, shim-removal and status changes with
  few code lines, whose size explains them.
- **`Bash:uv` errors** (149 of 1,412 calls, 0.11): mostly a test run red before its code, the
  builder's test-first step.
- **The three largest skills** (build, intent, ship): build's is M36's (2026-12-24-2); intent's
  and ship's hold no deterministic step their scripts don't already take.
- **Nits:** 7 open, none past the threshold, the oldest a day old.
