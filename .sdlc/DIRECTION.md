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

- G7 carried: 117 of 117 changes this window were factory-built, and 122 of the 126 the five listed
  hosts closed (one machine's sample). 3 of 117 landings approved themselves. What's left is trust:
  escapes rose (G9).
- G8 carried: a Tier 1 change costs less, a median $2.99 (n 59) from $4.64, a Tier 2 more, $12.50
  (n 58) from $9.70, and stops sit under O3's target (Tier 2 median 3 against 4, Tier 1 1). A gate
  round takes 473 seconds (n 190) against 383, but its wait fell from 254 to 10.
- G9 carried: spurious stops fell from 1.23 to 0.67 per change, but escapes rose from 0.02 to 0.09
  per change (11 of 117; 0.06 against 0.04 counted by close), all from Tier 2 factory changes, and
  no escaping change's review named its bug.
- G10 carried: no change landed by autopilot this window (0 of 117).
- M24 dropped: its seeds shipped (237, 310, 336, 339, 348) and a gate's wait fell from 254 to 10
  seconds, but a round still takes 473; at 6% of lead time the gate is no longer the lever.
- M25 dropped: its seeds shipped through the supervised factory, so no theme was left for
  autopilot's first run; G10 carries the aim.
- M31 done: 337, then 402, 414, 441, 473 and 477; spurious stops 0.67 per change from 1.23, never
  ran 47 of 78 from 41 of 54. The rest is M33's.
- M32 done: 338 moved the hold and wait code into `holding.py`.

## Where we are

117 changes closed in nine days (336–479), every one through the factory and all measured, and
two releases went out, v1.15.0 and v2.0.0 today, a median of 1.7 days after each change landed.
Claude Code moved from 2.1.332 to 2.1.353, Fable and Haiku runs appeared, and the plugin moved from
1.13.0 to 2.0.0 underneath, so read every trend below as a hint.

- **Delivery:** the median factory lead time is 182 minutes (n 117), 108 at Tier 1 and 272 at
  Tier 2. Idle is 36% of it, ready and waiting 29%, agents 22%, landing 9%; 92% of the ready wait
  has no timed cause. Two changes ran at once at the median, three at most.
- **Gate:** a round's median is 473 seconds (n 190) and the landing tip's 494 (n 81), but a gate
  waits a median of 10 seconds for the machine, from 254.
- **Stops and decisions:** questions rose from 0.55 to 0.69 per change (18 blocking, 43 defaults,
  20 looks); the person kept 41 of 43 defaults. Spurious stops are 0.67 per change, never ran 47
  of 78 of them, 37 the behaviour check's.
- **Review and escapes:** 11 escapes from 9 changes, all Tier 2 and factory-built, 456 the source
  of two found today (480, 483); 32 of the window's bugs tied to no change. The test review raised
  74 important findings in 59 changes, most a requirement with no test that would fail.
- **Cost:** $999 in all; 16% of it waste, $108 of that rework, more than half of it test and docs
  rounds. Builds pass first time at 43% at Tier 1 and 8% at Tier 2.
- **Code:** code grew from 49,305 to 63,187 lines and tests from 79,390 to 108,092. `factory.py`
  (15,285, +4,501) and `sdlc.py` (14,362, +1,920) are the largest; `factory_records.py` was touched
  by 26 changes, `landing.py` and `AGENTS.md` by 27, `sdlc.py` by 36.
- **Nits:** none open.
- **Users:** the plugin ran in five host repos on this machine, which closed 126 changes, 122 of them
  factory-built; 11 of this window's changes came from findings there, among them #474 and #482.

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

### M33. A false stop is rare

The evidence check reads a quoted, escaped or piped call as the shell ran it, and the commonest
never-ran shape left is found and fixed. Spurious stops fall under 0.3 per change, and never ran
under a third of them.

Groups: 481, 2026-12-20-7

Serves: G9, O3

### M34. Escapes fall back under 0.05 per change

The review names a new rule blind to a kind of line already there, the builder proves each new
requirement's test can fail before it hands back, and the escape rate is read by how each change
was approved. Escapes per change, counted by report date, fall back under 0.05.

Groups: 2026-12-20-9, 2026-12-20-8, 2026-12-20-10

Serves: G9, O6

### M35. The factory's machine, landing and record code each have their own module

The machine slot and admission code leaves `factory.py`, `landing.py`'s train and patch rounds
leave `landing.py`, and core reads a run's records without copying each rule by hand.

Groups: 2026-12-20-12, 2026-12-20-13, 2026-12-20-14

Serves: G8, G9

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

None proposed.

## Next major release

None planned: 2.0.0 went out today. 2026-12-20-17, retiring `sdlc-factory:spec` and `lookup`,
would be the next one's if it is built.

## Dropped findings

- **The work mix** (the Value insight): debt 43%, fixes 31%, capability 26%, no process work; with
  every recommendation of the last retrospective followed through, the balance is the person's
  call, not a seed.
- **The none-serving `tests` theme** (6 changes serve no outcome): the suite's speed is this repo's
  own gate, which G8 already names; not an aim for users.
- **Repeats beyond the three seeded** (44 paths touched by 3 or more changes within 7 days): the
  rest are `sdlc.py`, the shared docs and the skills every feature passes through, touched because
  the work is there, not churn; `factory_records.py`, `landing.py` and `AGENTS.md` are seeded.
- **Rework questions:** 267 blame matches, most 355's and 359's machine lines taken on by their own
  follow-ups inside the window: planned, and M35 takes the machine code's seam.
- **A test-times pass:** the timed suite ran out its 600 seconds while three factory runs held the
  machine; 2026-12-20-18 takes the drifted tests, and the next retrospective times the suite on an
  idle machine.
- **The rules added** (one required field, the intent's `## Adds or removes`, from 430): too new to
  weigh against the stops.
- **The three largest skills** (retro, ship, intent): no deterministic step found in them before,
  and no new one in this window's changes; not read again.
- **Spend outliers** (349, 362 and others): test-harness and revert changes with few code lines,
  whose size explains them.
- **One commit outside a change** (207a4a8a, the adoption test reading no global git config): a
  single fix, not a pattern.
- **Nits:** none open.
