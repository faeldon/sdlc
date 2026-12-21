VERDICT: PASS

## Notes

I found nothing Critical, High or Medium. The new `rewrite` edit is built exactly like the existing `move` and `amend` edits. Removing the spec skill and the `spec` purpose of `factory.py start` takes away surface and adds none.

**Where untrusted data enters, and what it can reach (STRIDE)**
- **The ledger answer that `rewrite` acts on.** `rewrite` reads `decisions.md`, and it only takes a blocking line the person decided. `read_ledger()` sets `decided_by` to `person` only for a ticked line that isn't superseded, settled or autopilot's. `rewrite_answers()` filters on `kind == "blocking"` and on `decided_by`.
  - **Spoofing:** if an agent forged a person's answer in `decisions.md`, or edited `spec.md`, during its own session, the run would stop. Both files are in `WATCHED`, and that stop comes from `edit_problems()` with the vouched `runs/edited.md`.
  - **An agent running `factory.py rewrite` itself:** its edit lands inside that agent's own session, so the same guard trips. `rewrite` also refuses unless `verdicts` names it.
  - **Autopilot:** it has no route to this edit. `autopilot_answer()` gives a first option matching `REWRITE_OPTION_RE` back to the person, with `AUTOPILOT_REWRITES`. An answer autopilot recorded is never read as the person's. `build_step()` holds on `rewrite`. `AUTOPILOT_STEPS` has no `rewrite` entry, and `rewrite` takes no `--by autopilot`.
  - **Tampering, what is written:** it writes only `folder/spec.md`, a folder that `find_change()` resolved. Nothing else is written, nothing is committed or pushed, and nothing is deleted. A dropped requirement's words are struck through rather than removed, and git still holds the earlier text, so the edit can be undone.
- **The person's words spliced into `spec.md`.** They are the person's own text, and they land in the middle of a line, after the requirement's prefix, so they can't start a heading. Neither answer regex compiles with `re.S`, so `.` doesn't match a newline. The last mark wins when a spec is read: words ending `(dropped by D9)` are still read as changed, because the `(changed by D<n>)` mark comes after them.
- **Regexes.**
  - `_moved_text()` puts the requirement id into a pattern, but the id is always `R\d+`, so it can't inject.
  - `REWRITE_MARKS_RE`, with a lazy `.*?` and optional groups, is at worst quadratic in the length of one requirement's text. That text is short and comes from `spec.md`, so it can't be used to slow the run.
- **Information disclosure / denial of service:** there are no new logs, network calls, subprocesses or secrets. A spec it can't place is a problem in `verdicts` ("edit spec.md by hand"), so the run stops instead of guessing.
- **Destructive operations:** the only overwrite is the one-line splice inside `## Requirements`. The spec's R9 asks for every other byte of the file to stay the same, and a rerun writes nothing (R11).

**Dependencies:** none were added.

**Done well**
- `cmd_rewrite()` refuses the same way `cmd_move()` does: a Tier 1 change, `next != "rewrite"`, an answer autopilot decided (named by id), and a spec that doesn't hold exactly one unmoved copy of the requirement.
- The board's two next-step strings now name `/sdlc-factory:build` instead of the retired skill.
- `metrics.py` keeps the old name only for reading past transcripts, with a comment saying why, which is the right call.

**What I checked and ran**
- I read the intent, spec and decisions, plus the gate record for round 1. Its verdict is PASS, from `./check.sh --round`.
- I read the diff of `factory.py`, `run_state.py`, `autopilot.py`, `board.py`, `metrics.py` and `run_records.py`, and of the build skill's `SKILL.md` and `answers.md`.
- I traced the guards by reading `read_ledger()`'s `decided_by`, `edit_problems()` and `WATCHED`, `cmd_move()` to compare against, and `AUTOPILOT_STEPS`.
- Beyond read-only `git` and `grep`, I ran no command. I did not run the gate.
