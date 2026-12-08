VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:273: The `SDLC_CPUS` section lists the factory's host commands that get it (`[commands] check`, `factory.py check`, a landing's `[commands] build`) and says "nothing else the plugin runs is given it". A build round's `[commands] round_check` now gets it too, through `_run_check()` and `child_env(jobs)`, and this repo's `round-check.sh` reads it. Add it to the list, for example "the gate's `[commands] check`, or `round_check` in a build round".
- CHANGE: [context] docs/REFERENCE.md:1968: The `gate_fail` text says the factory's script gate "runs `[commands] check` from the base branch's `.sdlc/config.toml` on each build before its review". With `round_check` set, a build round runs that instead, except in the fallback cases. Say "`[commands] check` (on a build round, `round_check` when set)"; a landing's gate still runs `check`.
- CHANGE: [context] plugins/factory/agents/builder.md:60: It says "The script's gate runs the whole suite on your build before any reviewer reads it", and line 185 says that gate is the base branch's `[commands] check`. With `round_check` set, as this repo now sets it, a round's gate can run only some of the tests. Say that it runs `check`, or `round_check` when the base branch sets one (a narrower check), and that the landing runs the full `check`. Keep the advice to run named tests, and `factory.py check` when a full run is wanted.
- CHANGE: [context] plugins/factory/agents/reviewer-code.md:35: It says "The repo's gate, the base branch's `[commands] check` … `factory.py` ran it on this build". That is no longer true of a build round with `round_check` set, and a reviewer would take a green record to mean the whole suite passed. The same paragraph is in `arbiter.md:29` and in `reviewer-behaviour.md:23`, `reviewer-docs.md:28`, `reviewer-security.md:27`, `reviewer-test.md:26`, `reviewer-ui.md:28` and `reviewer-ux.md:26`. In each, say the round's gate is `check` or, when set, `round_check`, and that an attempt marked `Scope: round` ran the narrower one.

## Notes

- NIT: docs/REFERENCE.md:1736: The list of what the report's *Quality* section holds ("red gates, depth and unreviewed landings") leaves out the new round-check misses line. {docs S low}
- NIT: AGENTS.md:335: "`child_env()` strips from every other child" is slightly broad, since git and `sdlc.py` don't get their environment from `child_env()`. "From every other host command and agent session" is exact. {docs S low}

**Done well:**
- `docs/REFERENCE.md` and the factory README give the key, both environment values, all three fallbacks and which gates stay full, and these match `_round_command()` and `cmd_gate()`.
- The retrospective text says plainly that the miss count is an upper bound.
- `AGENTS.md`'s factory paragraph and `.sdlc/SDLC.md` were updated in the same change.

**Read:**
- **Change folder:** `intent.md`, `spec.md`, `plan.md` and `decisions.md`. D1 and D2 are open defaults, and I haven't raised them again.
- **Diff:** `git status`, the source, config and doc diffs, `round-check.sh` and `.sdlc/round-tests.py`. I didn't read the test diffs.
- **Docs:** I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for gate and check wording and read the matching sections, not every file end to end. I also checked the factory README and agent prompts.
- **Commands:** only `git`, `grep`, `sed` and `cat`. I didn't run the gate or any tests.
