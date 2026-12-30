# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-30-13] [nit] `_remote_tip()` should take the `ls-remote` line whose refname is exactly `refs/heads/<branch>`

Left undone by 685-local-landing-reads-the-remote-first, filed as a nit when it landed: pre-existing: scripts/closing.py:2421: `_remote_tip()` takes the first line of a tail-matched `ls-remote` rather than the line whose refname is exactly `refs/heads/<branch>`
See .sdlc/work/685-local-landing-reads-the-remote-first/notes.md in its commit.

Theme: correctness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 685-local-landing-reads-the-remote-first

## [2026-12-30-14] [idea] Refuse `train --begin --by person` inside an agent's session. It cannot be filed as a bug because I haven't confirmed which severity words the process doc offers.

Left undone by 686-factory-train-lands-directly-under-pr, carried forward when it landed: pre-existing: plugins/factory/scripts/train.py:858: `train --begin --by person` (with or without `--way`) isn't refused in an agent's session (`AGENT_SESSION_ENV`), though recording the question it follows is; a guard like `asking_refusal()`'s at begin would close it for every way.
See .sdlc/work/686-factory-train-lands-directly-under-pr/notes.md in its commit.
Raised 2026-12-30.
Theme: landing

## [2026-12-30-15] [idea] Setup and the features map say where paid evals go

A host with a paid eval suite has nothing steering it to `[cases]`: setup's command round asks
only about a slow gate, so the suite lands in `commands.build`, where every factory round and
landing gate spends on it unasked. Setup should offer `[cases]` for paid model calls and the slow
gate for free, deterministic checks. `docs/FEATURES.md` has no entry for the skills' cases either.
Theme: docs
Raised 2026-12-30.

## [2026-12-30-16] [idea] Each landing way sits behind one interface, in a module of its own

`scripts/closing.py` grew from 4,374 to 6,333 lines this window, 8 of the last 30 changes edited
it, and it changed together with `sdlc.py` 6 times and the factory's `landing.py` 4. 4 of the
window's 10 escapes name the train, landing or autopilot code. Move each landing way (the local
merge, a pull request, a direct landing, the release's and the records' proposals) behind one
interface in its own module, as 553 did for the register, with `[review] sensitive` naming every
new file.
Theme: landing
Raised by the retrospective of 2026-12-30.

## [2026-12-30-17] [idea] The train's and the landing's tests split along the landing ways

`tests/test_train.py` is 10,328 lines (4,075 added this window) and 29% of the suite's time;
`tests/test_land.py` was edited by 9 of the last 30 changes. Split both along the modules
2026-12-30-16 makes, so a landing change touches one test file.
After: 2026-12-30-16
Theme: tests
Raised by the retrospective of 2026-12-30.

## [2026-12-30-18] [idea] The idle share of lead time names its causes

Idle is 29% of a factory change's lead time (n 140), and 69% of it has no named cause (n 139),
about a fifth of all lead time. Split that rest into named causes in the lead-time reading, so
the next retrospective can say what it is spent on before anything is tuned.
Theme: metrics
Raised by the retrospective of 2026-12-30.

## [2026-12-30-19] [idea] A default is never asked as its own question, and an overturned call is recorded

The person kept all 20 defaults put to them as questions (n 20), beside 86 the approver settled
and 8 the landing's yes confirmed. Let the approver settle a default or the landing's yes confirm
it, keeping the question for blocking decisions and looks. Record when the person overturns a
settled call, which nothing measures today, so the settled ones can be checked too.
Theme: autonomy
Raised by the retrospective of 2026-12-30.

## [2026-12-30-20] [idea] A rework round opened by a docs finding costs less

Rework is $152 of the window's $211 waste, and only 15% of Tier 2 builds pass their first round
(n 62). Docs findings opened the most rounds, 18, but causes are recorded for 23 of 53 changes, a
hint. Have the builder run the docs reviewer's checks before the first review, or rerun only the
reviewer whose finding opened the round. Decide it once the next window's causes are fuller.
Theme: cost
Priority: low
Raised by the retrospective of 2026-12-30.

## [2026-12-30-21] [idea] A feature change doesn't have to edit AGENTS.md

29 of 142 changes edited `AGENTS.md`, 19 of them after 579 cut its Architecture section to a
map, and 8 of the last 46. Move the per-change detail it still carries into the docstrings and
docs it points to, and check next window that the count falls well below 29.
Theme: docs
Raised by the retrospective of 2026-12-30.

## [2026-12-30-22] [idea] Narrow the test review's rule on readers tested on invented replies

All 3 important findings the person judged wrong this window were this one rule (550 F3, 553 F8,
591 F2). The rule is in `plugins/factory/agents/reviewer-test.md`, where it asks that a reader of
agent replies be tested on real ones. Say when it applies, so it stops firing on tests of code
that reads no agent's reply; the change proposes the exact words.
Theme: review
Raised by the retrospective of 2026-12-30.

## [2026-12-30-23] [idea] Evaluate flag:--worktree against worktree

Claude Code offers `flag:--worktree`, which overlaps what the plugin builds as `worktree`, and
`docs/FEATURES.md` marks the overlap unevaluated. Weigh it as the process guide's *What Claude
Code adds* says: an evaluation, never a swap.
Evaluates: flag:--worktree against worktree
Theme: harness
Priority: low
Raised by the retrospective of 2026-12-30.

## [2026-12-30-24] [idea] Evaluate tool:Workflow against factory

Claude Code offers `tool:Workflow`, which overlaps what the plugin builds as `factory`, and
`docs/FEATURES.md` marks the overlap unevaluated. Weigh it as the process guide's *What Claude
Code adds* says: an evaluation, never a swap.
Evaluates: tool:Workflow against factory
Theme: harness
Priority: low
Raised by the retrospective of 2026-12-30.

## [2026-12-30-25] [idea] Evaluate command:code-review against /sdlc:ship

Claude Code offers `command:code-review`, which overlaps what the plugin builds as `/sdlc:ship`, and
`docs/FEATURES.md` marks the overlap unevaluated. Weigh it as the process guide's *What Claude
Code adds* says: an evaluation, never a swap.
Evaluates: command:code-review against /sdlc:ship
Theme: harness
Priority: low
Raised by the retrospective of 2026-12-30.

## [2026-12-30-26] [idea] Evaluate command:code-review against /sdlc-factory:build

Claude Code offers `command:code-review`, which overlaps what the plugin builds as `/sdlc-factory:build`, and
`docs/FEATURES.md` marks the overlap unevaluated. Weigh it as the process guide's *What Claude
Code adds* says: an evaluation, never a swap.
Evaluates: command:code-review against /sdlc-factory:build
Theme: harness
Priority: low
Raised by the retrospective of 2026-12-30.

## [2026-12-30-27] [idea] Evaluate tool:Workflow against /sdlc-factory:spike

Claude Code offers `tool:Workflow`, which overlaps what the plugin builds as `/sdlc-factory:spike`, and
`docs/FEATURES.md` marks the overlap unevaluated. Weigh it as the process guide's *What Claude
Code adds* says: an evaluation, never a swap.
Evaluates: tool:Workflow against /sdlc-factory:spike
Theme: harness
Priority: low
Raised by the retrospective of 2026-12-30.

## [2026-12-30-28] [idea] Evaluate command:schedule against /sdlc-factory:autopilot

Claude Code offers `command:schedule`, which overlaps what the plugin builds as `/sdlc-factory:autopilot`, and
`docs/FEATURES.md` marks the overlap unevaluated. Weigh it as the process guide's *What Claude
Code adds* says: an evaluation, never a swap.
Evaluates: command:schedule against /sdlc-factory:autopilot
Theme: harness
Priority: low
Raised by the retrospective of 2026-12-30.

## [2026-12-30-29] [idea] Evaluate command:simplify against cost

Claude Code offers `command:simplify`, which overlaps what the plugin builds as `cost`, and
`docs/FEATURES.md` marks the overlap unevaluated. Weigh it as the process guide's *What Claude
Code adds* says: an evaluation, never a swap.
Evaluates: command:simplify against cost
Theme: harness
Priority: low
Raised by the retrospective of 2026-12-30.

## [2026-12-30-30] [idea] Evaluate command:security-review against ship-security

Claude Code offers `command:security-review`, which overlaps what the plugin builds as `ship-security`, and
`docs/FEATURES.md` marks the overlap unevaluated. Weigh it as the process guide's *What Claude
Code adds* says: an evaluation, never a swap.
Evaluates: command:security-review against ship-security
Theme: harness
Priority: low
Raised by the retrospective of 2026-12-30.
