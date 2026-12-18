VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:~981 (*status*, `■ Needs you`): the added sentence about open deploys leading the section describes behaviour `sdlc.py` already had (`deploys_of()`, line 13963), and this diff doesn't change it. It is true, but it belongs to the earlier deploy change, so it sits oddly in this one. {docs S low}
- Done well:
  - The README, the `land` and `autopilot` skills, and REFERENCE.md all give the same new behaviour: the `Cleanup after its close:` line, the `commands` signal, and autopilot's hold.
  - The six keys are the same in every doc and match `CLOSE_KEYS` in `landing.py`.
  - The autopilot hold text in the README matches the string in `autopilot.py`.
  - The quoted question clauses in both skills match `land_question()` and `preview_question()`.
  - No stale lines were named.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md, plus the diffs of `plugins/factory/README.md`, `skills/land/SKILL.md`, `skills/autopilot/SKILL.md`, `landing.py` and `autopilot.py`.
- Commands run: `git status`, `git diff` and a grep. The first `git status` attempt exited 75 because the machine's slots stayed short, and the retry ran.
- The AGENTS.md factory paragraph lists what `sdlc` reads of the factory and what the landing runs. This change adds neither a read nor a host command run, so I raised no change there.
- I didn't open `intent.md` or `spec.md`, so I judged the docs against the diff alone.
