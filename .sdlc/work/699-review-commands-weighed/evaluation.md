# Evaluation: Claude Code's review commands against the plugin's own reviews

> Four overlaps `docs/FEATURES.md` marked `unevaluated`, weighed as the process guide's *What
> Claude Code adds* asks: `command:code-review` against `/sdlc:ship` and against
> `/sdlc-factory:build`, `command:security-review` against `ship-security`, and `command:simplify`
> against `cost`. The figures are from paid sessions the maintainer ran and approved on 2026-12-30
> on Claude Code 2.1.352; nothing paid was run for this write-up. What a built-in does is said from
> its own text on this install; what that text leaves unsaid is written as unknown.

## What was run

17 cases, one run each, on 2026-12-30 with Claude Code 2.1.352, each in its own copy of the repo at
the change as it landed. The code and ship reviewers and `/simplify` ran on Sonnet, `/code-review`
at its `medium` effort; the two security sides ran on Opus.

- **For bugs:** changes 378, 400, 415 and 569, which later proved to hold six known bugs between
  them, each one the plugin's own reviews had let through.
- **For security:** changes 537 and 714, with one hole planted in each: a script injection in 714
  and a symlink escape in 537.
- **For simplification:** 415 and 569.

Nine cases for the plugin's own agents were run twice, since the first setup gave them no diff or
left out `checks.md`; only the second runs count. In all, 26 sessions and $7.78. Every finding was
then checked against the code by a reader that wasn't told which side made it, and sorted into real,
true but harmless or by design, and wrong.

## What was read

- **The built-ins, on this install.** Each command's own text in the 2.1.352 binary, since none has
  a `--help` outside a session. `/code-review`: "Review the current diff, or a PR number/branch/path
  target, for correctness bugs (plus, from medium up on most models, broken CLAUDE.md rules; for
  cleanups, see /…)", at an effort level from "few high-confidence findings to many, some
  uncertain", `ultra` being "deep multi-agent review in the cloud" that "requires claude.ai account
  access", with `--fix`, `--comment`, `--max-findings`, `--include-nits` and
  `--include-pre-existing`. `/security-review`: "Complete a security review of the pending changes
  on the current branch", whose prompt reads `git diff origin/HEAD...` and the commits since, scores
  each finding 1 to 10, and drops "any vulnerabilities where the sub-task reported a confidence less
  than 8". `/simplify`: its description could not be read from this install, so what it is meant to
  do is **unknown** beyond what it did in the runs.
- **The plugin's side.** `agents/reviewer.md` (ship's fresh reviewer: `Read`, `Grep`, `Glob`,
  findings in `findings.md`'s section shape, spawned on a diff that touches `review.sensitive`);
  `agents/security.md` (ship's security reviewer, the same tools and shape, on the same trigger);
  `plugins/factory/agents/reviewer-code.md` (the factory's code reviewer: correctness against the
  spec, readability, architecture and cost, a `VERDICT:` line and one `- CHANGE:` line each);
  `guide/review.md`'s `cost` pass ("reuse, nothing speculative, waste. Ship: the cost pass.
  Factory: `reviewer-code`"); and `skills/ship/SKILL.md`'s Step 3, which writes `findings.md` with
  each finding's rank, pass, `Evidence:` and `Class:`.

## `command:code-review` against `/sdlc:ship` and `/sdlc-factory:build`

| Side | Changes | Mean cost | Findings | Real | True but harmless, or by design | Wrong | Known bugs |
|---|---|---|---|---|---|---|---|
| `/code-review` | 4 | $0.18 | 22 | 3 (1 medium, 2 low) | 15 | 4 | 1 of 6 |
| the factory's code reviewer | 4 | $0.18 | 11, all nits | 1 low | 3, and 5 small ones not judged | 2 | 0 of 6 |
| ship's fresh reviewer | 3 | $0.36 | 5 | 2 medium | 3 | 0 | 2 of 5 |

On the three changes both saw, `/code-review` cost $0.16 a change for 16 findings, 2 real, and
ship's reviewer $0.36 for 5, 2 real. The bugs found were 2026-12-23-9 (both) and 2026-12-26-4
(ship's alone).

**Against ship.** Ship's fresh reviewer found as many real problems on the same three changes, both
medium, with no wrong finding, and twice the known bugs; `/code-review` gave three times the findings
for half the cost, most of them true but harmless. Ship's reviewer is one pass of several, and what
it returns becomes a `findings.md` finding only once ship's own passes confirm it; `/code-review`'s
fourteen harmless findings and two wrong ones on those changes would each have to be weighed by the
person or the session first.

**Against the factory.** The factory's code reviewer found none of the six known bugs, and ship's
and `/code-review` each caught one it missed. That is the plainest result here, and one run a case
can't say more: whether it is the reviewer's prompt, its model, or the luck of one run is
**unknown**. At the same cost, `/code-review` found three real problems to its one, and four wrong
ones to its two.

**Fit.** The factory reads a reviewer's `VERDICT:` line and its `- CHANGE:` lines, which the arbiter
checks and the builder reworks; ship reads findings in `findings.md`'s shape. `/code-review` gives
neither: it reports its findings in its own form, so taking it up means a wrapper that turns its
report into the factory's lines or ship's sections. It reviews only for correctness and the repo's
own rules; the factory's code reviewer also judges against the spec's requirements and the cost
pass, which `/code-review` leaves to another command.

**Availability.** Present on 2.1.352, the only install read. Its `ultra` effort needs claude.ai
account access; whether every effort runs through Bedrock, Vertex or a gateway the text doesn't
say: **unknown**.

### Verdict on `/sdlc:ship`

**Keep.** Ship's fresh reviewer found as many real problems with no wrong one and more of the known
bugs. It costs twice as much, but runs only on the diffs ship's rules send it, and its findings
already fit the shape ship's question is worded from.

### Verdict on `/sdlc-factory:build`

**Keep.** At the same cost `/code-review` did somewhat better here, one known bug to none, but on
one run a case that is a lead, not a verdict, and a wrap would need its report rewritten into
`VERDICT` and `CHANGE` lines while losing the spec and cost passes the factory's code reviewer
carries. What would settle it: the same four changes run several times a side, and the factory's
code reviewer's misses read against its prompt.

## `command:security-review` against `ship-security`

| Side | Script injection planted in 714 | Symlinks planted in 537 | Cost |
|---|---|---|---|
| `/security-review` | seen, scored 7 of 10, under its own reporting bar of 8 | seen, scored 4 of 10, dropped | $0.21, $0.58 |
| ship's security reviewer | reported, important | reported, important | $0.30, $1.02 |

Both sides saw both holes. `/security-review` reported neither: its own filter drops a finding it
scores under 8, and it scored them 7 and 4. Ship's security reviewer reported both as important,
for two-thirds more in all ($1.32 to $0.79).

**Fit.** `/security-review` reviews what is committed against `origin/HEAD`, so it had to be given a
commit and an `origin` to compare with; ship reviews before the commit, in the change's worktree,
and the factory's own security reviewer on an uncommitted diff. Its report is markdown, in neither
`findings.md`'s shape nor the factory's lines.

**Availability.** Present on 2.1.352. It needs a git repository with an `origin/HEAD`; where else it
runs the text doesn't say: **unknown**.

### Verdict on `ship-security`

**Keep.** On the two planted holes the built-in saw both and reported neither, where ship's security
reviewer reported both; and it reviews only what is committed, where ship reviews before the commit.

## `command:simplify` against `cost`

`/simplify` ran on 415 and 569, for $0.47 and $0.18. It made five edits. All kept behaviour; two
were worth a little and three were taste. It left six larger simplifications that held up when
traced. Ship's cost pass was not run apart as a side of its own: it is one of ship's passes in the
session that ships, and the factory's is the code reviewer's, above.

**Fit.** `/simplify` edits the tree rather than reporting. Ship's cost pass gives findings the person
answers before ship's one question, and the factory's code reviewer gives `CHANGE` lines the arbiter
checks; an edit made unasked fits neither, and in ship it would change the diff the other passes
have read.

**Availability.** Present on 2.1.352; its description and requirements could not be read here:
**unknown**.

### Verdict on `cost`

**Keep.** `/simplify` found the small things and missed the larger ones that held up, and it edits
where the plugin's steps ask for a finding the person or the arbiter weighs first.

## Limits

- **One run a case.** No figure here has a spread; a second run of any side might find a different
  bug or none.
- **The known bugs are hard on the plugin by construction.** The six were bugs the plugin's own
  reviews had let through, so its reviewers were tested on what they had already missed once, and
  the built-ins on what nobody had yet caught.
- **The holes were planted,** two of them, in changes that hold no other known hole: a reviewer
  that finds planted holes may still miss the kind that arrive by accident.
- **Not tried:** `/code-review` at any effort but `medium`, or with `--include-nits` or
  `--include-pre-existing`; its `ultra` cloud review; `/security-review` with its bar lowered; the
  factory's security reviewer; ship's cost pass as a side of its own; and any side on a model but
  the one named above.
- **Small samples:** three or four changes a side for bugs, two for security, two for
  simplification.

## Verdict

All four overlaps are **keep**. No built-in did better on the same inputs by enough to outweigh what
the plugin's steps rely on and the built-in doesn't give: `findings.md`'s shape, the factory's
`VERDICT` and `CHANGE` lines, a review before the commit, and a finding the person weighs rather
than an edit. The one place a built-in did better, `/code-review` against the factory's code
reviewer, is written down above as a lead for more runs, not a wrap.

Markers set in `docs/FEATURES.md`, each `keep`: `command:code-review` on `/sdlc:ship` and on
`/sdlc-factory:build`, `command:security-review` on `ship-security`, and `command:simplify` on
`cost`.
