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

- G7 carried: the factory built all 51 of this window's changes, and the person approved every
  landing (49 by the landing's question, 2 shipped by hand). 21 of the 51 came from findings made
  using the plugin in another repo, but with no host list `retro` can't read whether the factory
  built a change there.
- G8 carried: a landed change costs a median $2.57 at Tier 1 (n=28) and $7.84 at Tier 2 (n=23),
  up from $2.36 and $7.38. The gate got slower again: 305 seconds a round against 261.5 (n=73),
  and the median wait for a slot rose from 47 to 181 seconds.
- G9 carried: escapes rose from 0.09 to 0.39 per change (20 in 51), most of them from the
  2026-12-04 review sweep that filed 29 bugs against changes as old as 014. Spurious stops ran at
  1.39 per change (58 at build, 13 at landing).
- G10 carried: autopilot opened 235 on its first run, but no change landed by autopilot.
- M13 carried: still no reading of a factory change built in the pilot project.
- M24 carried: 237 shipped 2026-11-22-38, but the gate's round median rose to 305 seconds, and
  2026-11-22-48 (the pruning pass) is still open.
- M25 carried: 235 shipped 2026-11-22-50; the docs and style paydowns (2026-11-22-49, -51) are open.
- M26 revised → M30: the evidence code is what kept failing, so it moves first.
- M27 revised → M29: the stops to explain are now counted (1.39 per change), and the longest wait
  is a ready change waiting to land.

## Where we are

Fifty-one changes closed in two weeks (234–287), all built by the factory and all measured, and
one release went out: v1.13.0, a median of 2.5 days after each change landed. Claude Code moved
from 2.1.311 to mostly 2.1.332 and the plugin from 1.11.0 to 1.12.0 underneath, so read every
trend below as a hint.

- **Delivery:** the median factory lead time is 162 minutes (n=51), down from 194. Most of it is
  waiting: ready and waiting to land 43%, landing 24%, idle 17%, queued 12%, agents 5%. A median of
  8 changes ran at once, and at most 14.
- **Stops and decisions:** questions fell from 1.09 to 0.29 per change: 8 defaults and 7 looks, no
  blocking ones, the person keeping 7 of 8 defaults. Spurious stops are the cost now: 58 at build
  and 13 at landing, across 36 changes.
- **Review and escapes:** 20 escapes, 16 of them on factory changes; 9 bugs are tied to no change.
  Of this window's own changes, 244 and 249 (both evidence work) let three escapes through each,
  and 244's and 216's reviews had findings on those paths (5 and 7) that were let through. Six
  later changes went back over 244.
- **Landing:** 8 ejections (5 on a gate fault, 2 on review, 1 refusal) and 4 fixes asked at the
  landing. 273 and 265, built about 50 commits behind `main`, met today's code only at the gate.
- **Cost:** $279 in all. Waste was 13% of the dollars: rework $17.72 (89 runs), mends $11.69 (70
  runs), ejected runs $4.72.
- **Code:** `factory.py` grew from 7,381 to 9,899 lines and was touched by 18 of the last 30
  changes, with the factory README changed beside it 15 times; `sdlc.py` grew from 11,322 to
  12,190. Tests went from 57,128 to 67,790 lines; the slowest `test_train` tests take 39 to 46
  seconds, and 5 test files have drifted from the code they load.
- **Nits:** 30 are open: docs 12 and style 7 past the process doc's threshold of 5, tests 5,
  refactor 4, robustness 2.
- **Users:** one person runs the plugin here; 21 changes came from its use in another repo, and
  one issue was filed against v1.13.0.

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

### M13. The factory builds a change in the pilot project

A supervisor agent runs one change in the pilot project from an approved intent to ship's
question. It hands build, review and verification to the factory's agents and calls the person
only for a gate, a blocking decision or an ESCALATE. The change's `Close` numbers (stops, time and
any escape) sit beside this repo's manual medians.

Groups: 2026-11-17-5

Serves: G7

### M24. The gate stays quick with two at once

Gates split the machine's cores between them and wait out memory pressure, and the pruning pass
has looked at the slow and drifted tests. The gate's round median is back under 160 seconds, and
two gates at once no longer fill swap.

Groups: 2026-11-22-38, 2026-11-22-48

Serves: G8

### M25. Autopilot's first goal lands

One bounded autopilot run, with `gate_jobs = 1` and a low budget, takes a theme of nit paydowns
from seed to landing. Its `Close` numbers sit beside this window's supervised factory medians.

Groups: 2026-11-22-49, 2026-11-22-50, 2026-11-22-51

Serves: G10, O6

### M28. A landing lands the first time

A change built far behind `main` meets today's code before its landing gate, a train takes a fix
for each change in it, an acceptance check survives a rewrap, and a change the landing review kept
goes back to the factory. Ejections and fixes asked at the landing fall from this window's 8 and
4 per 51 changes.

Groups: 2026-12-07-2, 2026-12-07-3, 2026-12-07-4, 2026-11-22-39

Serves: G8, O3

### M29. A factory run stops only for what needs its person, and a ready change lands without waiting

The build and landing stops are counted by cause and the commonest removed, the behaviour brief no
longer invites a citation the evidence check refuses, and what a ready change waits on before its
landing is measured and shortened. Spurious stops fall from 1.39 per change, and "ready and
waiting" from 43% of lead time.

Groups: 2026-11-22-42, 2026-11-22-43, 2026-12-07-5, 2026-12-07-7

Serves: G9, O3, O6

### M30. The factory's evidence and autopilot code each have their own module

The evidence code (citations, the session record, redaction, `evidence_problems()`) moves out of
`factory.py` into a pure module with its docstring as its contract, the README and AGENTS.md
pointing to it; then the autopilot, park and readiness code, behind one helper that starts every
child process with an explicit env; then `sdlc.py` is split the same way.

Groups: 2026-12-07-8, 2026-11-22-45, 2026-11-22-46

Serves: G9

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

None planned. M30 moves code between modules without changing a command, and M28 and M29 change
how the factory stops and lands, not what a host runs.

## Dropped findings

- **Rework questions:** 254 rewrote lines of 246 and 251, and 251 of 245, ten lines each at most:
  planned follow-ups inside a two-day batch, not fixes. The declared rework (18 links, 0.35 per
  change) is mostly the 2026-12-04 sweep's bugs fixed by the window's own changes.
- **Records edited by hand** (dfb9b569, a bug added on 2026-11-22): one, before `/sdlc:bug`'s
  upstream path; none since.
- **Loosening the review:** escapes rose from 0.09 to 0.39. Nothing to lighten; 2026-12-07-6 reads
  why the review let them through first.
- **The by-hand path's unused surface** (`sdlc:spec`, `sdlc.py ship`, `resolve`, `findings`, the
  Simplicity insight): every change this window went through the factory, so their zero uses say
  nothing; kept. `groups`, `lookup` and `next` are 2026-11-22-44's to weigh.
- **Spend outliers:** 234 (comment share 19×), 235 (out per line 7.9×) and 239 (10×) are small
  diffs or paydowns of many items; their size explains them.
- **The three largest skills** (retro, ship, intent): no deterministic step found in them last
  time, and none changed shape since; not read again.
- **Test themes at the threshold** (tests 5): at it, not past; 2026-11-22-48 takes the suite.
- **Unmeasured signals** (an approver's settled call the person overturned): 2026-11-21-49 already
  proposes measuring it.
