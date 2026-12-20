DECISION: READY

**Why:** Every requirement, R1–R12, has a suite test that would fail without it. R13–R16 have `checks.md` sections, and the round-1 gate is `GATE: PASS`. The code, test, behaviour and docs reviewers all returned PASS with only style nits. Nothing in the reviews says the spec was wrong, and the build follows it.

**Open items:** none. No CHANGE is unresolved. There are three style or coverage nits, none of which a later run would stop on:
- code reviewer: two skill lines run past the wrapped width.
- test reviewer: the R9 refusal test doesn't prove `new` never ran, though the git-state equality check covers most of that.
- docs reviewer: AGENTS.md cites the change number in prose.

**Decisions to confirm:**
- SETTLED: D1: R7 words the self-ignoring `.gitignore` as written by every `start <NNN> --for build`, and its test checks the file after `start`. The code reviewer's round-1 notes agree. It adds one ignored file and widens no scope.

**What the person should see at the landing:**
- SHOWN: the spec's *Contracts touched* widens the seed path's named write-before-a-WAIT exception by one file, `notes.md`, and adds a skill-level named write for an open change. The person approved this when they approved the spec, and the AGENTS.md sentence is edited to say so. The notes are ignored, never committed, and decide nothing.
- SHOWN: the reviewers read `checks.md` for R13–R16 but didn't run it. `accept` runs it at landing.

**A check only the person runs:**
- PERSON: Spec Verification 1–4, a paid run for the maintainer. Design a seed in discussion and run `/sdlc-factory:build <id>`. Check that the notes are shown beside the draft intent and that the preview carries the `Design notes:` line. Edit the notes after the question and see `open-seed` refuse, then run `start` again and see the notes land in the worktree's `.sdlc/reports/notes.md` with `git status` clean. Close the change and see the worktree and notes removed without a refusal. The suite already tests these paths (R8, R9, R10 and R11), so the run confirms them end to end and stands in for no missing test.

**For the person at ship:**
- Look first at `factory.py`: `notes_refusal()`, `cmd_seed_start()`, `cmd_start()`, `_shown_refusals()` and `cmd_open_seed()`. Then `plugins/factory/prompts/spec.md` and the build and spec skills' Step 1.
- The published interface touched is the seed path's named write before a WAIT. The person approved it in `spec.md`, *Contracts touched*, and R16 records it in AGENTS.md.

- IMPACT: minor — a supervisor can now keep design notes from a discussion, and the spec-writer reads them. Notes stay ignored and never committed, and a seed or change with no notes runs exactly as before.

No unticked `- [ ]` items are in `notes.md`, because the change has no `notes.md`. No `- UNDONE:` or `- RECOVER:` lines are needed.
