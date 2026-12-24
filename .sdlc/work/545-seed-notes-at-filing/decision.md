DECISION: ESCALATE

**Why:** All five round-2 reviews pass, all four kept changes are made, and I found no open Critical or High finding. Two things still need your choice: the change adds automatic deletion of notes that git keeps no copy of, and the new tests don't fully follow the spec's Windows marking.

**Open items**
- None. No CHANGE is unresolved.

**Decisions to confirm**
- None. There is no `decisions.md`.

**Reasons to escalate**
- ESCALATED: look: `scripts/sdlc.py: remove_filed_notes()`, called by `inbox-commit`, `take-notes`, `scripts/closing.py: _step_remove_notes()` and the factory's `open-seed` — this is new deletion of uncommitted text with no copy in history. The spec asks for it (R4, R6, R9, R12), and the reviewers and the code I read show it is limited to the named register ids. A destructive operation is still yours to see before it lands.
  - RISK: medium: a wrong removal loses a seed's design notes for good, though it touches no code or committed file.
- ESCALATED: look: `tests/test_bugs.py:1337-1625` — the spec says script tests that need no shebang fake are marked `portable`, but of the new notes tests there only `test_notes_join_whole_texts_once` is. The code reviewer raised it as a nit (F1), it was weighed `minor` and left, and `plan.md` doesn't explain the departure.
  - RISK: low: CI's Windows job skips the `config`, `inbox-commit --notes`, `take-notes` and `drop` notes paths, so a Windows-only break there would go unseen.

**What you should see at the landing**
- SHOWN: a change autopilot opened never gets its seed's filed notes, and close removes them once it lands — this follows the spec ("Autopilot reads the entry alone"), but notes you approved can be deleted without any run having read them.
- SHOWN: the last gate is `./check.sh --round` (PASS), and the builder did not rerun the full suite in round 2 — the full run on the final code is still ahead.

**For the person at ship**
- **Look first:** `_step_remove_notes()` in `scripts/closing.py`, which is a sensitive path, then `cmd_take_notes()`, `return_notes()` and `remove_filed_notes()` in `scripts/sdlc.py`, then `cmd_open_seed()` in `factory.py`.
- **New interfaces the approved spec names:**
  - `work.notes` in `config` (R1)
  - `inbox-commit --notes <id>` (R2)
  - `sdlc.py take-notes <NNN>` (R6)
  - the added clause and preview in the `/sdlc:idea` and `/sdlc:bug` questions (R16, *Contracts touched*)
- **Beyond the spec's file list:** `plugins/factory/skills/build/SKILL.md`, `plugins/factory/prompts/spec.md` and `plugins/factory/agents/spec-writer.md` changed too. `plan.md` explains why.

- IMPACT: minor — filing an idea or bug can now keep design notes that later runs read, and nobody holding the previous release has to do anything differently.

There is no `notes.md`, so there are no undone items to dispose of. The prompt names no irreversible paths.
