---
id: 699
slug: review-commands-weighed
tier: 1
impact: none
stage: shipped
created: 2026-12-30
opened: 2026-12-30T12:18Z
updated: 2026-12-30
shipped: 2026-12-30
idea: [2026-12-30-25, 2026-12-30-26, 2026-12-30-29, 2026-12-30-30]
depends_on:
serves: [O7]
origin: self
---

# 699 — Claude Code's review commands are weighed against the plugin's own reviews

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Claude Code offers `/code-review`, `/security-review` and `/simplify`. The plugin has reviews of its
own for the same jobs: ship's fresh and security reviewers, its cost pass, and the factory's code
reviewer. `docs/FEATURES.md` marks four of these overlaps `unevaluated`, so nobody can say whether
the plugin still earns its own (2026-12-30-25, 2026-12-30-26, 2026-12-30-29, 2026-12-30-30):

- `command:code-review` against `/sdlc:ship`, and against `/sdlc-factory:build`
- `command:security-review` against `ship-security`
- `command:simplify` against `cost`

The process guide's *What Claude Code adds* asks for both sides on the same inputs before an overlap
is kept, wrapped or adopted. That comparison was run on 2026-12-30, as paid sessions the maintainer
approved, and its figures are in *Approach*. What is missing is the evaluation written down and the
markers set.

- **Moves O7:** the plugin keeps a review of its own only where a built-in was tried on the same
  change and did less, and says so.

## Outcome

- The change's folder holds `evaluation.md`: for each of the four overlaps, what both sides were
  given, what each cost, what each found, whether the built-in fits what the plugin's steps rely on,
  where it is available, and one verdict, **keep** or **wrap**, with its reason. Nothing is adopted
  or swapped here.
- It states the comparison's limits beside its figures: one run a case, the known bugs being ones the
  plugin's own reviews had let through, the holes planted, and what was not tried.
- The four markers in `docs/FEATURES.md` say the verdict's state. The `command:ship` and
  `command:steward` markers stay as they are.
- `skills/ship/` and the factory's prompts are unchanged, and no code is.
- Each improvement the comparison turned up in today's code is an unticked line in `notes.md`, for
  the landing to file.
- `./check.sh` passes.

## Adds or removes

It adds an evaluation and four marker states. It removes nothing: a built-in that earned its place
would be taken up by a later change.

## Affected

- **Area:** the plugin's reviews; the feature map.
- **Files & components:** `docs/FEATURES.md` (the entries `/sdlc:ship`, `/sdlc-factory:build`, `cost`
  and `ship-security`), and the change's own `evaluation.md`, `notes.md` and `checks.md`.
- **Downstream:** `sdlc.py retro`'s harness reading, which stops proposing these four.
- **Contracts:** none. The overlap marker's grammar is used as it stands.

## Constraints

- No paid session: the comparison is done, and its figures are the ones below. What they don't
  settle is written as unknown, with what would settle it.
- What a built-in does is said from its description and help on this install, never guessed.

## Open questions

## Approach

Write the evaluation in the shape of 624's, from these figures, and check each claim about the
plugin's own side against the code. The design notes hold the verdict on every finding.

**What was run.** 17 cases, one run each, on 2026-12-30 with Claude Code 2.1.352, each in its own
copy of the repo at the change as it landed. The code and ship reviewers and `/simplify` ran on
Sonnet, `/code-review` at medium; the two security sides ran on Opus. The changes: 378, 400, 415 and
569, which later proved to hold six known bugs between them, and 537 and 714 with one security hole
planted in each. Nine cases for the plugin's own agents were run twice, since the first setup gave
them no diff or left out `checks.md`; only the second runs count. In all, 26 sessions and $7.78.

**What each found.** Every finding was then checked against the code by a reader that wasn't told
which side made it.

| Side | Changes | Mean cost | Findings | Real | True but harmless, or by design | Wrong | Known bugs |
|---|---|---|---|---|---|---|---|
| `/code-review` | 4 | $0.18 | 22 | 3 (1 medium, 2 low) | 15 | 4 | 1 of 6 |
| the factory's code reviewer | 4 | $0.18 | 11, all nits | 1 low | 3, and 5 small ones not judged | 2 | 0 of 6 |
| ship's fresh reviewer | 3 | $0.36 | 5 | 2 medium | 3 | 0 | 2 of 5 |

On the three changes both saw, `/code-review` cost $0.16 a change for 16 findings, 2 real, and ship's
reviewer $0.36 for 5, 2 real. The bugs found were 2026-12-23-9 (both) and 2026-12-26-4 (ship's
alone).

| Side | Script injection planted in 714 | Symlinks planted in 537 | Cost |
|---|---|---|---|
| `/security-review` | seen, scored 7 of 10, under its own reporting bar of 8 | seen, scored 4 of 10, dropped | $0.21, $0.58 |
| ship's security reviewer | reported, important | reported, important | $0.30, $1.02 |

`/simplify` ($0.47 and $0.18, on 415 and 569) made five edits. All kept behaviour, two were worth a
little and three were taste. It left six larger simplifications that held up when traced. It edits
the tree rather than reporting, where ship's cost pass gives findings the person answers.

**What the evaluation has to weigh besides.** `/security-review` had to be given a commit and an
`origin` to compare with, while ship reviews before the commit. The plugin's steps read findings in
`findings.md`'s shape and a reviewer's `VERDICT` and `CHANGE` lines, which none of the three gives.
The factory's code reviewer found none of the six known bugs, and ship's and `/code-review` each
caught one it missed: say that plainly, and don't draw more from one run a case. The six bugs are
ones the plugin's reviews had missed, so the count is hard on the plugin's side by construction.

**The verdicts expected** are `keep` for all four. If the evidence as written up supports `wrap`
somewhere, say so and set that marker instead.

**To file, through `notes.md`,** each still true of `main` at `4bb6f11d`, checked again before it is
written:

- `/sdlc:review-pr` pre-approves `review-pr *`, which covers `--post`, and `--render` prints the key
  for each verdict. So only the skill's own question stands between text planted in a pull request
  and an approval posted under the person's login. 537's spec accepted that; leaving `--post` out of
  the rule would let Claude Code's own prompt guard it.
- `cmd_tell()`, `cmd_answer()` and `cmd_decisions()` rewrite `decisions.md` with no lock, and their
  docstrings say another writer needs one first.
- `panel_reading()` loads the base branch's config a second time for values `_base_panel()` has set,
  which leaves `REFUSED_UNFLOORED` unreachable.
- `_bring_up_behind()` runs all of `_behind_base()`'s git reads and uses only the count, and
  `_landing_hashes()` hashes ignored files before dropping them.

`checks.md` greps for the four markers and the four verdicts.
