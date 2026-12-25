VERDICT: PASS

## Notes
I read each check in `checks.md` and ran only the shell commands that are plain `grep` tests of the checked-out files. I did not run `checks.md` itself. Every one of them exits 0 against the code as it stands.
- **Sensitive path (R2):** I expect it to pass. `.sdlc/config.toml` lists `"scripts/register_github.py",`.
- **Issues-mode questions (R20):** I expect it to pass. `register.backend` appears in the idea, bug and triage skills. The idea skill has the "Open an issue labelled sdlc:idea for <id>" line and the "which everyone who can read the repo can see" wording. The bug skill has its own "sdlc:bug" line, and triage has "Open an issue for each of these entries".
- **The docs name the issues register (R22):** I expect it to pass. All ten phrases are present in `docs/REFERENCE.md`, `AGENTS.md`, `docs/CONTRIBUTING.md` and `plugins/factory/README.md`.
- **Retag wording gone (R24):** I expect it to pass. `skills/idea/SKILL.md` has no "retag".
- **Close deletes each nit (R25):** I expect it to pass. `docs/REFERENCE.md` has the "close takes each out" wording, and "ship deletes each." is gone.

The spec names no separate end-to-end command, so I ran the closest path the change's own tests exercise.

## Evidence
- I read `build/round-1.gate.md`. The gate passed on attempt 1 and attempt 2 (`./check.sh --round --remote`, exit 0). I did not run the gate again.
- I ran `pytest tests/test_register_github.py` with two workers. It covers the issues backend: filing, reads, the cache and close's rerun record. All 34 tests passed.
- I ran `sdlc.py config` in the worktree. It returned the resolved config without error.
