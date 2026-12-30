I've cut `AGENTS.md` from 478 to 421 lines, and the full gate passes. Nothing is committed, as the run expects.

Of the 22 changes that edited the file since 579, six would still have to edit the new one (the intent allowed seven). Each of the six changes a rule the map still states: 682, 646 (*Commands*), 616, 589, 597 and 686. 686 counts because autopilot's "never" list stays in the map. The table is in `notes.md`.

Every push-caller, module, core-agent, cache and write-before-a-WAIT test changed here now reads the place the fact is kept, not `AGENTS.md`. The before-WAIT and no-WAIT tests hold only today's writes, so a new one is added to the test's list by hand.

## Slices built

1. **Writes before a WAIT.** The map keeps the rule, with no count and no list, and gives the words to search for. Each of today's 11 writers now carries `a write before its WAIT, by a named exception` in its docstring or comment, so one `git grep` prints the list. The new test `test_each_write_before_a_wait_says_so` holds that each one says it.
2. **Writes with no WAIT.** Same pattern: each of the 8 constants (the six caches, the factory's `LAND_SHOWN`, and `SHIP_ROUNDS` for the deep-diff blobs) carries `a write with no WAIT, state like the main lock`. `test_each_write_with_no_wait_says_so` replaces `test_agents_md_names_every_state_write`.
3. **Pushes.** The map keeps only the rules: no skill pushes, ship never, the base branch never forced, a forced push only with a lease and only to the plugin's own branches. The caller-by-caller list moved word for word into `test_only_the_named_steps_push`'s docstring, and that test already holds every caller.
4. **Modules, core agents, skills that write.**
   - The map says how a module is loaded and bound, and points to CONTRIBUTING.md's *Layout*, the factory README's *Mechanism* and the tests.
   - *Layout* gained rows for `board.py` and `run_records.py`, and says which modules are pure.
   - A new check fails if any `scripts/*.py` lacks a *Layout* row.
   - `test_agents_md_names_every_core_agent` became `test_the_reference_names_every_core_agent`, which reads REFERENCE.md.
   - The skills-that-write list now points to the test's own list. The old copy had already drifted: it left out `autopilot`.
5. **Other blocks.**
   - *Landing through a pull request*: the boundary stays; the step detail moved into `land_change.py`'s docstring.
   - The other blocks lost text their docstring or the README already says, or now says: train patching (already in the README), retro's register history and test times (moved into `retro.py`), setup's nudge (already in `setup_nudge()`'s docstring), the factory's other `claude` runs (moved into `_claude()`'s docstring).
   - The four factory-module tests (evidence, parking, holding, machine pool) and `test_seed_commands_are_documented` now check the README, or `cmd_seed()`'s docstring, for module names.
   - Their checks that `AGENTS.md` names none of a module's functions still read `AGENTS.md`, and so do the `child_env()`, `host_env()` and `git_env()` rules.

To check nothing a reader could learn was lost, I compared every name in backticks that the old map had and the new one doesn't. Each is still said in a docstring, a doc or a test. The few zero hits are functions that now carry the words themselves, or names split across a wrapped line.

## Prove it can fail

- Steps 1 and 2: I changed `cmd_spike()`'s words to "by an exception" and cut "state like the main lock" from `CI_CACHE`'s comment. Each test failed on its assertion, naming exactly that holder.
- Step 4, *Layout*: I renamed the `board.py` row to `boardx.py`, and the new check failed with "no row for ['board.py']".
- Step 4, core agents: I removed "and named in REFERENCE.md" from the map, and `test_the_reference_names_every_core_agent` failed on its assertion.
- Step 3 changed only a docstring; `test_only_the_named_steps_push` already holds the callers.
- Step 5 changed only prose. The tests that pin it (the seed, cases, landing-probe, factory-paragraph and column-width tests) pass.

I put each break back with Edit and reran the tests green.

## Tests run

The six test files I touched or that pin the map: 1060 passed, 1 failed. The failure was `test_agents_md_fits_100_columns`; I fixed it by rewrapping three paragraphs. Afterwards those files passed (251 in a rerun of three of them).

The first `check 695` went red on the remote gate. `test_pr_reading.py::test_the_record_stays_close_s` caught that the sentence I moved into `land_change.py` named `scripts/pr_reading.py`, which close's code must never name. I took the path out, the test passed, and a second `check 695` ended with "✔ Validation passed".

## Notes

`notes.md` holds the 22-change table and two findings: the drifted skills list, and the two `git grep` phrases. Nothing is left unticked.

- UNTESTABLE: none

## Evidence

- Tagging tests first run: both failed as expected, naming all 11 and all 8 holders.
- `ruff check` and `ruff format --check` on `scripts`, `plugins/factory/scripts` and `tests`: clean after three long test docstrings were rewrapped.
- Column check: only line 12 is over 100 bytes, and it was before this change; it is under 100 characters (`→` is multibyte), so the test passes.
- `git grep` for "six writes", "the eleven", "writes made with no WAIT" and "four more core agents" across the READMEs, `docs/`, the scripts, `agents/` and the skills: no hits.
- `git grep` for the two removed test names outside `.sdlc/work`: none.
- `git diff HEAD --stat`: 19 files, 298 insertions, 229 deletions; `wc -l AGENTS.md`: 421.
