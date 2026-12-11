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

- G7 carried: the factory now builds in the host repos too. 28 of the 30 changes the 4 listed
  hosts closed this window were factory-built, and a Windows host landed one end to end once
  #329 and #331 were fixed (330, 332, 333). What's left is a supervisor deciding more of it.
- G8 carried: a landed change costs more, a median $4.64 at Tier 1 (n=22) and $9.70 at Tier 2
  (n=24), up from $2.57 and $7.84, and the gate is slower: a round's median is 383 seconds against
  305 (n=92), its wait 254 against 181.
- G9 carried: escapes fell from 0.39 to 0.02 per change (1 in 46), but the window is four days
  old. Spurious stops fell from 1.39 to 1.23 per change, 41 of 54 of them "never ran".
- G10 carried: no change landed by autopilot this window (0 of 44).
- M13 done: 28 of 30 host changes this window were factory-built (n 4 hosts, one machine's
  sample), the Windows host's included.
- M24 carried: 237 and 310 shipped, and 321 and 327 added the round gate, but a round's median
  rose to 383 seconds; 2026-12-11-5 and 2026-12-10-8 take the selector next.
- M25 carried: its seeds shipped by hand and through the supervised factory; autopilot itself
  landed nothing.
- M28 done: 289 and 311; ejections and fixes asked at the landing fell to 2 and 3 in 44, from 8
  and 4 in 51.
- M29 done: 290 and 308; spurious stops fell to 1.23 per change, and "ready and waiting" from 43%
  to 13% of lead time. The never-ran stops that remain are M31's.
- M30 done: 292, 293 and 312 moved the evidence, park and readiness code and `sdlc.py`'s jobs into
  modules of their own.

## Where we are

Forty-six changes closed in four days (288–335), 44 through the factory, all measured, and two
releases went out the same day: v1.14.0 and v1.14.1, a median of 2.8 days after each change landed.
The plugin moved from 1.12.0 to 1.13.0 and 1.14.x underneath and Claude Code settled on 2.1.332,
so read every trend below as a hint.

- **Delivery:** the median factory lead time is 176 minutes (n=44), up from 162. Idle is 56% of
  it, agents 15%, ready and waiting 13%, landing 9%, queued 8%; most of the ready wait has no named
  cause. 39 of 46 changes ran with three or more others at once.
- **Gate:** a round's median is 383 seconds (n=92) and the landing tip's 377 (n=38). The round
  check (321) runs at 317 seconds (n=15): any change to `sdlc.py` or `factory.py` still selects
  most of the suite through its callers.
- **Stops and decisions:** questions rose from 0.29 to 0.55 per change (2 blocking, 15 defaults, 7
  looks); the person kept 10 of 15 defaults. 4 of 44 landings approved themselves.
- **Review and escapes:** 1 escape (307's, fixed by 315), 28 of the window's bugs tied to no
  change. The test reviewer raised the most important findings (35 in 24 changes), most of them a
  requirement with no test that would fail without it.
- **Cost:** $433 in all; 24% of it waste, $80 of that rework over 213 runs. Few builds pass first
  time: 29% at Tier 1, 9% at Tier 2.
- **Code:** code grew from 43,962 to 49,305 lines and tests from 67,790 to 79,390. `factory.py`
  (10,784, +885) was touched by 15 of the last 30 changes, `sdlc.py` (12,442) by 12; `test_train`
  and `test_land` each grew by over 1,200 lines. Six tests take 25 to 38 seconds against a median
  of 0.1, and 10 test files have drifted from the code they load.
- **Nits:** 5 open, none past the threshold.
- **Users:** the plugin ran in 4 host repos on this machine and one Windows host; 6 of this
  window's changes came from findings there, among them issues #329 and #331 from the Windows host.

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

## Milestones

### M24. The gate stays quick with two at once

Gates split the machine's cores between them and wait out memory pressure, and the pruning pass
has looked at the slow and drifted tests. The gate's round median is back under 160 seconds, and
two gates at once no longer fill swap. The round check selects the tests a diff can reach, not most
of the suite for any change to a shared script.

Groups: 2026-11-22-38, 2026-11-22-48, 2026-12-11-5, 2026-12-10-8, 2026-12-11-7

Serves: G8

### M25. Autopilot's first goal lands

One bounded autopilot run, with `gate_jobs = 1` and a low budget, takes a theme of nit paydowns
from seed to landing. Its `Close` numbers sit beside this window's supervised factory medians.

Groups: 2026-11-22-49, 2026-11-22-50, 2026-11-22-51

Serves: G10, O6

### M31. The evidence check stops no change for a command that ran

A citation that differs from the command the session ran only by a leading `cd` into its own
checkout reads as that command, and a reask session that cites what it never ran is caught as such.
"Never ran" falls from 41 of 54 spurious stops, and spurious stops from 1.23 per change.

Groups: 2026-12-11-6

Serves: G9, O3, O6

### M32. The factory's hold and wait code has its own module

The hold, wait and release code of 291, 294, 302 and 303 moves out of `factory.py` into a module
loaded and bound as `parking.py` and `evidence.py` are, and its tests leave `test_train.py` and
`test_land.py` along the same seam.

Groups: 2026-12-11-10

Serves: G9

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

## Next major release

None planned. 335 adds a refusal a host with a bare `build/` or `runs/` ignore rule must act on,
batched for the next release with a note saying so; M31 and M32 change how the factory reads
evidence and where its code lives, not what a host runs.

## Dropped findings

- **Loosening the review:** escapes fell from 0.39 to 0.02, but over four days; the seeds that read
  escapes by the window they came from (2026-12-10-1, -2) come first.
- **Retiring `groups`, `lookup`, `mark-spec`, `write-spec` and `sdlc-factory:spec`** (the
  Simplicity insight): 2026-11-22-44 found the skills call them from the supervisor's session,
  which `surface` can't see; 2026-12-11-12 fixes the count instead.
- **A target for the work mix** (the Value insight): fixes and debt are 76% of the window, the
  Windows host's issues and the review's escapes among them; that's a choice for the person, not a
  seed, and the next window will show whether capability returns.
- **Rework questions:** 91 blame matches, most of them 291's and 292's code taken on by their own
  follow-ups (294, 302, 303; 293, 298, 300, 305) inside a batch: planned, and M32 takes the hold
  code's seam.
- **Spend outliers:** 295 and 314 (docs paydowns, comment share 5–6×) and 298 and 303: paydowns or
  many small items; their size explains them.
- **The three largest skills** (retro, ship, intent): no deterministic step found in them, and none
  changed shape since; not read again.
- **Nits:** 5 open, none past the threshold.
- **Unmeasured signals** (an approver's settled call the person overturned, autopilot's
  overturns): with 19 settled calls and no autopilot landing this window, there is too little to
  measure yet; not seeded.
