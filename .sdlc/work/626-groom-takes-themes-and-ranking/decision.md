DECISION: READY

**Why:** All 12 requirements are built, and the reviewers found a test or `checks.md` check for each. Round 1 is all `VERDICT: PASS`, and the gate passed on attempts 1 and 2. The only open findings are four low nits the arbiter judged minor, and there is no `notes.md` and no `decisions.md`. Nothing in the reviews suggests the spec was wrong.

**Open items:**
- None. Four nits are recorded in `findings.md` as minor.
  - The long question line in `SKILL.md` (code).
  - The R12 test doesn't assert the commit trailer on the issues backend (test).
  - The docs say "every idea and bug with none" without "that isn't being built" (docs).
  - One very long line in `docs/REFERENCE.md` (docs).

**Decisions to confirm:** None. There are no blocking decisions and no open defaults.

- SHOWN: Round 1's `reviews/` files show no reviewer running any `checks.md` section. They read them, and the behaviour reviewer ran its own matching greps. Ship's acceptance step is where they run. — the landing should know they are unrun until then.
- SHOWN: `sdlc.py groom` ran read-only on this repo and printed `themeless`, `themes`, `unranked` and `open_milestones` beside `seeds`. — it is the end-to-end evidence for R2–R4.
- SHOWN: An older bug that lacks a line `/sdlc:bug` now writes is refused when the groom themes it, as `--themes` was. The person drops that row or fixes the bug with `/sdlc:bug`. — it is a behaviour the person may meet at their first groom.
- PERSON: Run `sdlc.py run-cases` on `evals/idea-groom`, a paid run, to confirm its grader's regex still matches both new question texts. The person runs it.
- PERSON: Run one real `/sdlc:idea --groom` on this repo after landing. Its table should propose a theme for each untagged idea and bug. It should list the *Needs a decision* seeds with an empty priority cell. Its commit should hold only the lines approved. The person runs it.

**For the person at ship:** Look first at `scripts/sdlc.py`: `_groom_refusals()`, `cmd_groom()` and `_groom_unranked()`. Then look at `skills/idea/SKILL.md` and `skills/idea/groom.md`, where `--themes` is removed and the three-answer question is added. The change touches no published interface beyond what the spec names. `register_file.py` and `register_github.py` are not edited.

- IMPACT: minor — someone holding the previous release can now have the groom set a bug's `Theme:` and `Priority:`, and gets a *Needs a decision* ranking table. `--themes` and status's themes nudge are removed, and they were the themes pass's own surface.

No `- [ ]` items are in `notes.md`, so there are no `- UNDONE:` lines, and the prompt names no irreversible paths, so there are no `- RECOVER:` lines.
