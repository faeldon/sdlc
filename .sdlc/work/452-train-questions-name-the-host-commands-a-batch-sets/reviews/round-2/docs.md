VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:~986 (*status*, `■ Needs you`): the added sentence about open deploys leading the section describes behaviour `sdlc.py` already had (`deploys_of()`, line 13963), and this diff doesn't change it. It is true, but it belongs to the earlier deploy change, so it sits oddly in this one. {docs S low}

Done well:
- The `commands` signal's key list matches the code's key table in `landing.py`: `land_deploy`, `close_cleanup`, `close_cleanup_runs`, `archive.target`, `archive.command`, `git.push` and `release.remote`.
- The hold text matches in all three docs and the code: `it sets what a close runs: only the person's yes lands it`.
- The `Cleanup after its close:` and `What a close runs, as it sets it:` labels match the code's strings.
- The land skill's question text matches the new clauses in `land_question()`.
- The autopilot skill's cleanup clause matches `preview_question()`.
- The cleanup is stated once as never a signal, and the config-setting case is stated as a signal.

Docs read: `docs/REFERENCE.md` (the diff hunks and the *status* section), `plugins/factory/README.md`, `plugins/factory/skills/land/SKILL.md`, `plugins/factory/skills/autopilot/SKILL.md`, and the `landing.py` and `autopilot.py` diffs, plus `intent.md`. I did not re-read `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` in full. The diff changes nothing that they state, and the map in `AGENTS.md` doesn't name these specifics. I ran no commands beyond `git diff`, `git status`, grep and sed reads.
