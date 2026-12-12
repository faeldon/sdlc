DECISION: ESCALATE

**Why**
The build covers R1–R13 by the reviewers' account, and round 2 is all `VERDICT: PASS` with every kept change from round 1 made. It escalates only for D1, which decides how a written repo rule applies and whether hosts with their own direction template get a `breaking` setup nudge. That call is yours, even though the spec proposes the answer.

**Open items**
- None. No CHANGE is unresolved; the remaining nits from `code` and `docs` are marked `minor` in `findings.md`.

**Decisions to confirm**
- ESCALATED: D1: `AGENTS.md` says that making the script read a new template heading adds a `TEMPLATE_READS` entry. The script now reads `## Proposed intents`, and the build adds none. The spec argues this is safe (a template without the heading only leaves titles unmeasured) but calls it a reading of the policy, so only you can accept that reading or ask for the entry.
- SETTLED: D2: a change stamped `stage: dropped` is a dropped change under spec R5's `dropped` verdict, not work to credit as `done`. `plan.md`'s *As built* records this, and `test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop` covers it (round 2, `test` and `code`).

**For the person at ship**
- **The full gate:** `notes.md` says the full `factory.py check 341` run had one failure, `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` (`cannot run gpg`, from this machine's `commit.gpgsign = true` on the test's narrowed PATH). Both round gates are `Scope: round`, so the landing's full gate may go red on it. If it does, the cause is the machine setup, not this diff.
- **What to read first:** `_intent_follow()` in `scripts/retro.py` (verdict order and `same_title`), then `templates/direction.md`'s new `## Proposed intents` section.
- **Published interfaces you approved in the spec's *Contracts touched*:**
  - The retro skill's WAIT gains an optional "record these <P> intent titles" clause.
  - Follow-through's JSON gains `intents`, and `missing` loses the old intent-title line.
  - The direction doc gains the `I<n>` form.
  - The spec's Requirements also add `proposed:` on an intent (R4, R12) and `direction.intents` in `status --json` (R2).
- **Not run:** nobody ran `/sdlc:retro` or `/sdlc:intent I<n>` themselves. The spec leaves those checks to you.

- IMPACT: minor — a host can newly have proposed intent titles recorded and scored by its retrospective, and open one with `/sdlc:intent I<n>`; nothing from the previous release has to change.

**Undone items**
- UNDONE: `test_adoption.py`'s narrowed-PATH tests could run git with `commit.gpgsign=false` (or → seed: Isolate test_adoption's narrowed-PATH tests from the machine's git signing config

The item wraps over three lines in `notes.md`. Its full text is below, in case the landing matches the whole item:
- UNDONE: `test_adoption.py`'s narrowed-PATH tests could run git with `commit.gpgsign=false` (or `GIT_CONFIG_GLOBAL` pointed at an empty file), so a signing setup on the machine can't fail them. → seed: Isolate test_adoption's narrowed-PATH tests from the machine's git signing config

**How to recover**
- RECOVER: templates/direction.md: `git revert` the change's landed commit. A host's direction doc already written with `## Proposed intents` and `- I<n>.` lines reads as plain prose afterwards, so it breaks nothing and the host may delete the section by hand.
