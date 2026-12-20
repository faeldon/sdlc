Three of the four outcomes needed code and are built. The fourth, the session-start hook, needed no code change: the copy read from a clone already prints nothing, and the line you saw must have come from another copy. That's a decision below. The full check passed (7368 passed, 69 skipped, lint and plugin validation clean). Nothing is committed.

## Slices built

1. **`STEP_GIT_BOUND`.** I set the bound to 0 for one run to read the count. The base measures 156, so the bound is now 171 (156 plus 10%). Its comment now says the new measure, when and why, and drops the stale 142.
2. **Put-back changes in `status`.**
   - A new `put_back(home, branch, trunk)` in `sdlc.py` checks what the factory's `_unlanded_shipped()` checks: no `Close <branch>` commit on the base branch, and the branch tip is a landing commit.
   - The rule that judges the tip, `landed_tip(body, intent)`, now lives in `landing.py`. `_landing_commit()` calls it instead of having it inline.
   - `factory_records.py` holds pinned copies of `landed_tip()`, `frontmatter()` and `LANDED`.
   - Status's record of a shipped change gets a `put_back` field. When it's set, `_close_line()` prints `→ /sdlc-factory:land NNN`. A change shipped by hand still prints `→ /sdlc:close NNN`.
3. **Put-back changes on the board.** A shipped card gets the same `put_back` field, and its next step reads `/sdlc-factory:land NNN`.
4. **The rules note once per version.** At agent exit, a new `rules_told()` prints the note, then saves that version as `told` in `CLAUDE_SEEN`. Later exits under the same version print nothing. `command_slots()` keeps `told` when it rewrites the file. `start` and `status` read only `version`, so they still print it as before.
5. **The hook.** A test pins that a clone read in place, with an older marketplace install beside it, gets no version line from the hook or from `status`. No code changed.

Docs updated: the factory README's Per-command slots section, the status section of `docs/REFERENCE.md`, and `skills/status/SKILL.md`.

## Tests added
- **`test_board.py::test_a_put_back_change_names_the_factory_s_landing`** (Outcome 1). It failed first, with status printing `/sdlc:close`. It covers status and the board, for a put-back change and one shipped by hand. It also checks that a `Close NNN` commit on the base turns the put-back change back to `/sdlc:close`.
- **`test_modules.py::test_landed_tip_is_the_factorys`** pins the copies, and checks that both give the same answer on five tips. I wrote it after the copy existed, so I never saw it fail.
- **`test_machine.py::test_agent_says_a_newer_claude_once_per_version`** (Outcome 3). It failed first, with the second exit still printing the note. It checks:
  - the first exit prints the note and the second prints nothing;
  - a newer version prints once more;
  - `status` still reads it.
- **`test_update.py::test_a_clone_beside_an_older_install_is_never_told`** (Outcome 2). It passed with no code change. To check it can fail, I removed the `in_place()` guard in `hook_line()`. It then failed on the stale-installs line, and I put the guard back.

Named tests: 5 passed. Module, put-back and patch-round tests: 189 passed. Full check: 7368 passed, 69 skipped.

## Changes to plan.md
I first wrote `landed_tip` in `factory.py`. `test_the_line_between_script_and_module_holds[landing]` then failed, because only `landing.py` calls it, so I moved it there. The pin compares the two copies after removing the `factory.` prefixes from the `landing.py` source. `plan.md` now matches what was built.

Nothing is left in `notes.md`.

- FINDING: The copy read in place was already silent. `hook_line()` and `update_nudge()` check `in_place()` against the running copy's own folder, and `tests/test_update.py::test_in_place_is_never_told` has pinned that since 206. With that guard removed, the hook prints the stale-installs line, the same shape as the one reported. So the line came from a copy not read in place: a cached marketplace copy (1.15.0) loaded in the same session as the clone, or one whose install took priority at its scope. A new release can't change code that copy already runs. Only a copy that can tell a clone is loaded beside it could stay quiet.
- DECISION: [default: scope] Keep the hook's code as is, with the new test pinning that the clone stays silent, and add no guard for a cached copy loaded beside a clone? Going ahead with that unless told otherwise.
  - OPTION: pin only — the Outcome's test exists; the cached copy's line can still appear while both copies load, at most once a session
  - OPTION: silence a cached copy when `claude plugin list` shows an `sdlc` row read from a folder that applies here, under any marketplace — covers a clone registered as a marketplace, but not a `--plugin-dir` clone (which `plugin list` doesn't show), and it rests on row shapes not yet recorded
  - WHY: the Outcome names the copy read in place, which already says nothing, and the other option guesses at a setup not yet seen

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff format scripts plugins tests && uv run --group dev ruff check scripts plugins tests && uv run --group dev pytest -q tests/test_modules.py tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing tests/test_patch_round.py -n 1
$ uv run --group dev pytest -q tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing tests/test_modules.py::test_landed_tip_is_the_factorys tests/test_machine.py::test_agent_says_a_newer_claude_once_per_version tests/test_update.py::test_a_clone_beside_an_older_install_is_never_told tests/test_train.py::test_a_green_train_of_three_gates_once
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 487
```
