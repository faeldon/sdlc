DECISION: ESCALATE

**Why:** Every requirement R1–R17 has code, and a named test or check that would fail without it. All five reviewers PASS, with only nits and no open Critical or High finding. The one thing that stops READY is D1. The spec left that call, its open question 3, to the person, so I can't settle it. The diff touches a sensitive path, `plugins/factory/scripts/autopilot.py`, so it can't go to the landing as a CONFIRM either.

I took your four landing checks as the maintainer's steps. None of them stands in for a repo test. Tests already cover each one:
- `test_the_preview_asks_nothing_without_a_needed_ranking` covers the first preview asking nothing.
- `test_autopilot_grants_no_other_skills_writes` pins that the skill's `allowed-tools` still has no `Write`, which is why the ranking-file write asks for permission.
- `test_the_preview_shows_the_ranking` covers `shown` holding the ranking right after the goal.
- `test_the_question_offers_a_change_of_ranking` covers the `change the ranking` answer.

**Open items:**
- None. The reviewers raised no CHANGE lines.

**Decisions to confirm:**
- ESCALATED: D1: Whether a priority only orders the run, or `low` also means "only if there is room", is policy. The spec's Design names it open question 3, "left to the person". The build takes the order alone, so a `low` seed may still open while a `high` one waits.
  - OPTION: order alone — one rule, and `low` seeds already come last; a `low` seed may still open while a `high` one waits
  - OPTION: `low` only if there is room — closer to the stated intent; a second script rule, plus a requirement and a test
  - WHY: the builder defaulted to the order alone because it is the smaller change and the spec builds exactly that.

D2 is a `finding` line: it asks nothing of the build, so it is not an escalation reason.

**Other reasons to escalate:**
- ESCALATED: look: plugins/factory/scripts/autopilot.py: `shown`'s ranking block — The block is uncapped and sits before `Bounds:`. A run naming about 25 or more seeds pushes the seeds/themes, level and guards lines past the dialog's 40-line cut, though Step 1 prints `shown` in full beforehand. The security reviewer's fix is to put `Bounds:` above the ranking block, or have the cut always keep `Bounds:`. The person decides whether to accept it as built, file it, or send it back.
  - RISK: low: the approving dialog could hide the guards line on a very long ranking, and the caps still show.

**What the person should see at the landing:**
- SHOWN: `begin_ranking()` also refuses when a ranking file is present and `--ranking` isn't passed, even if no candidate needs one. R10 doesn't list this extra refusal. It is safe, and the refusal says how to fix it.
- SHOWN: On a host where no factory step has run yet, `.sdlc/reports/` has no `.gitignore`, so the ranking file stays untracked until `--begin` removes it. This is D2, and the docs word the ignore as depending on that `.gitignore`.
- SHOWN: Whether a seed is `named` or `judged` is only the supervisor's say-so. The script only checks that every unranked seed appears in `--seeds`, which the `Bounds:` line lists.

**For the person at ship:** Start with `plugins/factory/scripts/autopilot.py`: `candidates()`, `read_ranking()`, `begin_ranking()` (the sha256 binding from the preview to `--begin`), `preview_question()` and `out_of_order()`. No published interface is touched beyond what the approved spec names: the `--ranking <hash>` flag and `RANKING_FILE`. AGENTS.md's "Writes before a WAIT" list goes from eight to nine.

- IMPACT: minor — a person running autopilot can now name unranked seeds with `--seeds` and approve a ranking; nothing existing changes.

**Undone items:**
- UNDONE: The ranking file is ignored only through the `.gitignore` that `factory._reports()` writes in `.sdlc/reports/`. Any factory step makes it, but `--preview` is pinned to write nothing, so a host where no factory step has run yet would see `.sdlc/reports/autopilot-ranking.md` untracked until `--begin` removes it. A later change could have `factory.py config` (Step 0) or the skill make the folder with its `.gitignore` first. → seed: Make `.sdlc/reports/` and its `.gitignore` before autopilot's ranking file is written
