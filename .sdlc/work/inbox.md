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

## [2026-12-30-15] [idea] Setup and the features map say where paid evals go

A host with a paid eval suite has nothing steering it to `[cases]`: setup's command round asks
only about a slow gate, so the suite lands in `commands.build`, where every factory round and
landing gate spends on it unasked. Setup should offer `[cases]` for paid model calls and the slow
gate for free, deterministic checks. `docs/FEATURES.md` has no entry for the skills' cases either.
Theme: docs
Raised 2026-12-30.
