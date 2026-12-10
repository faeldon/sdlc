# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## How the reading was made

The escapes are the ones the 2026-12-07 retrospective counted, recomputed by its own reader:
`retro.py`'s `bugs_retro()` run on a scratch clone (outside this repo) checked out at the parent of
the `Retrospective 2026-12-07` commit, so the register and history are what that retrospective
read. It gives the same figures the report prints: 20 escapes over 51 changes (0.39), factory 16,
9 bugs untraced. Nothing here was written by `retro`; the clone was read with `git log`, `git show`
and the script's read-only functions.

Each introducing change's review was read from the commit its `Close` commit merged
(`Close^1:.sdlc/work/<change>/`): `reviews/*/*.md`, `verified.md`, `decision.md`, `decisions.md`,
`notes.md` and `findings.md`. Questions answered per change are `factory_records.autonomy_counts()`
(blocking answered, defaults kept or changed, looks seen or checked: the retro's own sum), and the
versions are each `Close` commit's `Sdlc-Runtime:` trailer.

**What the retro's "16 factory" means.** `retro`'s way is the introducing change's: 4 of the 20
escapes came from changes built by hand (014, 015, 056, 077), 16 from factory changes. Only 7 of
the 20 came from a change closed in the window; the other 13 came from changes closed before it,
as old as 2026-10-25.

## The escapes

Finding on the bug's paths: **named** (a finding or decision said this bug), **nearby** (one said
a neighbouring fault on the same code or rule), **none**, or **no record** (shipped by hand before
`findings.md` existed: only `Sdlc-Findings` counts remain). Depth is `runs/step.md`'s `DEPTH:`,
`—` for a run before depth was recorded.

| Escape | Bug | Introduced by | Tier | Depth | Finding on its paths, and its answer |
|---|---|---|---|---|---|
| 2026-12-04-18 | Ship and land stage untracked files nothing in the change wrote | 014-ship-landing-edits (by hand) | 2 | — | no record |
| 2026-12-04-48 | The landing's own `landing.py` and the change's own `sdlc.py` can disagree on ship's arguments | 015-own-script-handoff (by hand) | 2 | — | no record |
| 2026-12-04-30 | Shipping a stopped factory change by hand never shows its assumed decisions | 056-ship-reads-rare-branches (by hand) | 2 | — | none (F1 is about side-file pointers) |
| 2026-12-04-9 | `resolve --continue` refuses as if conflicts remain when a file outside the conflict list is unstaged | 077-ship-resolves-conflicts (by hand) | 2 | — | nearby: F4, another `--continue` refusal that conflict.md's abort-on-second-refusal rule turns into a stop; **recorded** (nit) |
| 2026-12-04-3 | Landing keeps only the first line of a multi-line RECOVER item | 103-landing-does-what-ship-does | 2 | — | nearby: round 1 and land-1 code review's optional note that `unrecovered()` parses RECOVER subjects leniently; **not a CHANGE, not carried** |
| 2026-12-04-46 | `split_draft` misreads a fence inside a spec draft's notes | 105-factory-run-records | 2 | — | nearby: code review checked the fence tracker as CommonMark-correct and named a `---` edge of the same split; **no change needed** |
| 2026-12-04-39 | An escalated change stays under Needs you after every decision is answered | 107-board-needs-you | 2 | — | none: the spec's R5 asked for it, and the reviews checked it as written |
| 2026-12-04-11 | Close's commit takes another session's uncommitted edit to the inbox | 134-register-never-conflicts | 2 | — | none |
| 2026-12-04-19 | A look line written inside backticks isn't parsed | 145-escalations-that-clear | 2 | — | none |
| 2026-12-04-23 | Autopilot lands changes to the factory code that runs it | 216-autopilot | 2 | full | nearby: D8, the security reviewer's default that the guards include `[review] sensitive` because "in this repo they include the run's own code"; escalated, and the person **confirmed the default**. It guards `autopilot.py`, `landing.py` and `closing.py`, never `factory.py` or `sdlc.py` |
| 2026-12-04-31 | Autopilot's intents are missing `serves:`, `origin:` and their number | 216-autopilot | 2 | full | none |
| 2026-12-04-43 | Autopilot leaves a held change at `stage: build` when its run ends | 216-autopilot | 2 | full | none |
| 2026-11-22-40 | Ship case's never-reads-a-branch grader fails on the docs.md read preflight names | 227-docs-reviewer | 2 | light | none |
| 2026-12-04-2 | 237's memory wait stalls the gates the test suite starts as subprocesses | 237-share-the-machine | 2 | full | nearby: code and test review both affirmed "the suite can't stall on this machine's memory", the claim the bug disproves; **no finding** |
| 2026-12-04-24 | The evidence check refuses a cited part of a piped or chained command | 244-evidence-from-transcript | 2 | full | none: the spec's R8 (exact match, never a part) set it |
| 2026-12-04-29 | The evidence check refuses a builder's command whose non-zero exit was the expected answer | 244-evidence-from-transcript | 2 | full | none: the spec's R7 set it |
| 2026-12-04-40 | The evidence check can't read a cited command that spans lines | 244-evidence-from-transcript | 2 | full | **named**: code review F2 (round 1) and F8 (round 2), "cut at its first line … the mend would then ask for it again, and the second miss is a stop"; ranked nit, answered **minor**, listed in the approver's open items, carried nowhere |
| 2026-12-04-33 | Builders keep citing commands they chained with `;`, so each report costs the run its one mend | 249-cited-part-of-a-command | 1 | light | **named**: D2, "leave the builder, resolver and behaviour prompts unchanged", a builder default **confirmed at the landing** |
| 2026-12-04-41 | A cited command's earlier red run outranks the later green run inside an `&&` chain | 249-cited-part-of-a-command | 1 | light | none |
| 2026-12-04-44 | A cited command piped into another reads the pipe's last stage's exit | 249-cited-part-of-a-command | 1 | light | nearby: the same D2 (the prompts "already say … unpiped"), **confirmed at the landing** |

The 9 untraced (no `Introduced by:`, or `unknown`): 2026-11-22-37 (the board keeps a stale
`sdlc.py` after a landing), 2026-11-23-1 (land excludes a RECOVER line with a brace list or a note
after a glob), 2026-12-04-28 (a landing rerun drops "Changed since its last review"),
2026-12-04-42 (a stop whose one mend is spent tells the person to rerun, which stops again),
2026-12-04-45 (ship's skill cases hit the environment the same way twice), 2026-12-04-47 (a
transient `index.lock` recorded as a refusal the loop won't retry), 2026-12-04-59 (the resolver's
`sed -i -E` leaves `<file>-E` on macOS), 2026-12-04-60 (a failed train change stays failed after
its fix), 2026-12-07-1 (ship-behaviour's judge fails a run that wrote "Behaviour check: ran").

When they were filed: 19 of the 20 on one day, 2026-12-04 (25 of the window's 29 reported bugs
carry that day's id), 9 of the 20 with `Origin: host`: bugs found in use and filed together. How
much of the rise that sweep explains, against what the window's own changes broke, answer 3 below
can't settle.

## The three answers

**1. How many escapes a review had already found and let through, and by which answer.**
Of 20 escapes (n 18 with a review record; 2 shipped by hand before findings were kept):

- Named and let through: **2**. One a reviewer's nit answered `minor` (2026-12-04-40, raised in
  two rounds, with the stop it would cause spelled out); one a builder default the person
  confirmed at the landing (2026-12-04-33, D2: no prompt line).
- Nearby and let through: **6**. A builder default confirmed at the landing (2026-12-04-44, the
  same D2), a reviewer's default the person confirmed on an escalation, which guarded the run's
  own code only in part (2026-12-04-23, D8), a nit `recorded` (2026-12-04-9), an optional note
  neither a CHANGE nor carried (2026-12-04-3), an edge noted as needing no change (2026-12-04-46),
  and two reviewers affirming the very claim the bug disproves (2026-12-04-2).
- None: **10**, three of them rules the spec itself set (2026-12-04-24, -29, -39).
- Dropped by an arbiter: **0**. The introducers' rounds hold one `- DROPPED:` line (103's C1, a
  rerun refusal), and it is none of these bugs.

So 8 of 18 (0.44) had been seen in some form. The retro's "7 and 5 findings on the escaped bugs'
paths" for 216 and 244 count findings on the same files; read for what they say, 216's name none
of its three escapes (one decision is nearby), and 244's name one of its three.

**2. Were the changes with escapes asked fewer questions than those without?** No: more.

| Factory changes | With escapes | Questions per change | Without escapes | Questions per change |
|---|---|---|---|---|
| The window's 51 | 3 | 1.33 | 48 | 0.23 |
| Tier 2, all history | 18 | 1.28 | 82 | 0.61 |
| Tier 1, all history | 2 | 1.0 | 94 | 0.52 |

Of the 10 factory changes the window's escapes came from, 6 were asked nothing (n 10); of the 82
Tier 2 changes with no escape, 59 were asked nothing (0.72). The changes that escape are the large
ones (13 of the 14 introducers are Tier 2, against 23 of the window's 51), which are also the ones
asked more; nothing here says a question taken away let an escape through. Three of the 20 passed
a decision the person confirmed: D8 (2026-12-04-23) was asked, on an escalation; D2 (2026-12-04-33
and -44) was a default the landing's yes confirmed, never asked on its own (249 counts 0
questions). Each time the person took the agent's recommendation.

**3. Do escapes cluster by Claude Code or plugin version once a change's age is set aside?**
**This data can't settle it.** Each factory change's escapes counted against the change itself,
by its `Sdlc-Runtime:` plugin version, under two measures (escapes / changes, rate):

| Plugin | Claude Code | To 2026-12-07, any exposure | Equal 3-day exposure |
|---|---|---|---|
| 1.10.0 | 2.1.311 | 2 / 36 (0.06) | 2 / 36 (0.06) |
| 1.11.0 | 2.1.311 (24), 2.1.311+2.1.323 (2) | 4 / 26 (0.15) | 1 / 26 (0.04) |
| 1.12.0 | 2.1.323–2.1.332 | 7 / 51 (0.14) | 7 / 36 (0.19) |
| unrecorded (before 170-trust-band) | — | 13 / 83 (0.16) | 8 / 83 (0.10) |

The 3-day measure counts only changes closed at least 3 days before 2026-12-07, and only bugs
reported within 3 days of the change's close. Age can't be set aside more fairly than that: 48 of
the 51 1.12.0 changes had 3 days or fewer of exposure by 2026-12-07 (none had 15), so any longer
horizon compares the older changes' weeks with 1.12.0's days, as the first column does.

The two measures point opposite ways, and each is biased:

- **Any exposure** understates 1.12.0, whose changes had days where the others had weeks: read
  this way the factory's own rate barely moved (0.13 to date for the 145 closed 2026-11-17 to
  2026-11-22, 0.14 for the window's 51).
- **Equal 3 days** overstates it: all 7 of 1.12.0's escapes were reported on 2026-12-04, the
  filing sweep, 0 to 2 days after their changes closed, while the older changes' first 3 days fell
  before any such sweep. Read this way 1.12.0 is about three times the earlier versions (0.19
  against 0.04–0.10).

So whether the rise follows the version is open, not ruled out. A fair comparison needs 1.12.0's
changes to age (the next retrospective can count each version's escapes over the same horizon
past its close, once every row has had it), or a sweep's bugs set apart from those found in the
normal course. Even then, the plugin and Claude Code moved together (every 1.12.0 change ran on
2.1.323 or later), so this data can't tell the two apart. Every count is small: under 10 escapes a
row, and 1.12.0's 7 come from three changes (244-evidence-from-transcript's 3,
249-cited-part-of-a-command's 3, 237-share-the-machine's 1), 1.11.0's 4 from two
(216-autopilot's 3, 227-docs-reviewer's 1).

**The cause, as far as this reading goes.** Three things are known: 13 of the 20 escapes came
from changes closed before the window, which the rate counts in the window the bug was reported;
19 of the 20 were filed in one day's sweep; and the 1.12.0 changes may themselves escape more
often, which this data can neither confirm nor rule out (answer 3). How the 0.39 splits between
them is not known. What the reviews did see is one kind of fault: code that reads what an agent
writes (a reply's evidence, an approver's RECOVER and ESCALATED lines, a spec draft) built for the
shapes its spec imagined. 9 of the 20 are that kind, and one untraced (2026-11-23-1).

## The kinds that recur

Each became a bullet in `.sdlc/REVIEW.md`, *The ways this repo's code fails*:

- **A reader of what an agent writes, built for one shape**: 2026-12-04-3, -19, -24, -29, -33,
  -40, -41, -44, -46 (9).
- **A state an off-path end leaves that no step clears**: 2026-12-04-30, -39, -43 (3), and two
  untraced (-28, -60).
- **A commit that stages what the change didn't write**: 2026-12-04-11, -18 (2).
- **Two versions of the plugin's code in one run**: 2026-12-04-23, -48 (2), and one untraced
  (2026-11-22-37, the board's stale `sdlc.py`).

Seen once, not added: a test stub that holds only in the test's own process (2026-12-04-2); git
refusing `rebase --continue` for a reason other than a conflict (2026-12-04-9, though 077's own
review raised a second such reason); fields a script stamps onto an agent's draft left out
(2026-12-04-31); a skill case's grader not told of a new branch file (2026-11-22-40).

## What this change did

- [x] Recomputed the 2026-12-07 escapes read-only and read each introducing change's review.
- [x] Answered the three questions above, each with its `n`.
- [x] Added the four recurring kinds to `.sdlc/REVIEW.md`; `guide/review.md` is unchanged.

## Recommendations, for the landing to file

- [x] Retro: report the escape rate by the window the introducing change closed in, beside the → seed: 2026-12-10-1
      window the bug was reported in, and how many escapes came from changes older than the window.
      The 0.39 counted 13 escapes from changes closed before it, and read as a fourfold rise.
- [x] Retro: give the escape rate by plugin version over an equal horizon past each change's → seed: 2026-12-10-2
      close, shown only once every version's row has had it, so a version's rate is never its
      changes' first days against another's weeks (answer 3 could not set age aside).
- [x] Retro: count a finding "on an escape's paths" only when it names the bug or its rule, not → seed: 2026-12-10-3
      when it shares a file; 216's 7 and 244's 5 such findings named 1 of their 6 escapes.
- [x] Approver or arbiter rule: a nit that says the run would stop on it (a mend that can't fix the → seed: 2026-12-10-4
      reply) is not `minor`. Carry it as a seed at least. 2026-12-04-40 was named twice that way.
- [x] Reviewer prompt (code, test): a change that adds or narrows a reader of agent-written text → seed: 2026-12-10-5
      (evidence, a decision's lines, a draft's split) needs tests built from real replies, several
      shapes each, and every refusal it adds says how to fix the reply in one mend.
- [x] Question rule: a builder default that declines to tell agents of a new refusal they must → seed: 2026-12-10-6
      satisfy (249's D2) is asked before the build goes on, not left to the landing's yes.
- [x] Questions: this reading gives no case for restoring questions as such (the changes that → seed: 2026-12-10-7
      escaped were asked more); weigh the next retrospective's figures against it before any
      question rule changes on escape grounds.
