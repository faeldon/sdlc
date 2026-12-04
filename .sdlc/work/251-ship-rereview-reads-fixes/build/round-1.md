## Build report — 251 ship-rereview-reads-fixes

I built all 17 requirements and left the work uncommitted. The suites this change touches pass (1245 passed, 29 skipped), and ruff is clean across the repo.

- **Full gate:** one `factory.py check 251` run finished green: `check.sh` stops at the first failure, and its last step passed. That run was piped into `tail`, so I don't cite it.
- **Unpiped rerun:** it waited for a gate slot until it hit its time limit and was stopped, so it never ran the suite. The script's own gate will run on this build.

**Slices built**
1. **Review rounds in the ship marker (R1–R4).**
   - `_write_ship_marker()` keeps any rounds already in the marker (new `reviews` key), so the other ship steps no longer wipe them.
   - `findings --shipping` calls the new `record_review_round()`. A new round starts only when the tree changed; an edit to the change's own `findings.md` counts as the same round.
   - On a deep diff, each round also saves each path's content to the git object store (`blobs`, via `hash-object -w`).
   - `review_rounds_of()` ignores rounds once the last one is older than `SHIP_STALE`, so the next review counts as round 1.
2. **`preflight --fixes` (R5–R9).**
   - The new `fix_scope()` returns `fixes` when the fixes touch only paths an earlier round read. It then gives the diff since the last round and the findings that diff answers.
   - It returns `full` in each of R7's cases, and when a fix touches a path no earlier round read (R6).
   - It writes nothing to the checkout or the object store; with `--shipping` it marks the step `review`.
   - `--fixes`, `--question` and `--preview` refuse each other.
3. **Ending the loop (R10–R14).**
   - From round 2, `_question_head(findings, rounds)` opens with `Commit this after review round <n>, filing <ids> as nits`.
   - Its options are `yes / fix <ids> first / [fix all N first] / edit the message`.
   - That happens when every finding marked `fix` is a Nit and the round raised no Important, or from round 3 (`SHIP_ROUNDS`) whatever it raised.
   - `cmd_ship_question()` reads the rounds from the marker itself, through `question_rounds()`, so the skill can't leave a round out.
4. **Docs and skill text (R15, R17).**
   - `fresh.md` now runs the `--fixes` call first, gives the narrower reviewer prompt on a `fixes` round, and adds the `Fresh review: ran, on the fixes since round <n>` note line.
   - `SKILL.md` covers the new question and `fix <ids> first` in Steps 5 and 6, and stays within its 483-line budget.
   - AGENTS.md's *Updates* paragraph and REFERENCE.md's account of ship's question say the same.

**Tests**
- `tests/test_ship_rounds.py` (new) has one test per requirement R1–R14 and R16, named as the spec names them.
- R15's test, `test_ship_s_fresh_review_reads_the_fix_diff_the_script_scopes`, is in `tests/test_skills.py`.
- R17's checks for `review rounds` and `hash-object -w` were added to `test_agents_md_names_every_state_write_and_factory_read` in `tests/test_modules.py`.
- `tests/test_ship_marker.py` now accepts a `reviews` key after `findings --shipping`, as R1 requires, and its step table includes `preflight --fixes`.
- **Red first:**
  - The new file failed 29 of 31 tests before the code.
  - The two that already passed were R16 and `test_findings_without_shipping_records_no_round`, which check behaviour the spec says exists today.
  - R17's test failed before I edited AGENTS.md.
  - I wrote R15's test after editing the skill text, so I never saw it fail.

**Changes to `plan.md`** (its *As built* section)
- Each round also stores `key`, a hash of its paths' content. Without it, a reread can't be told from a new round on a diff that isn't deep, where no blobs are kept.
- The refusal message for the three output flags now covers `--fixes` too.
- Step 4 doesn't say which round it is, because no command Step 4 runs prints the round.

Nothing is left in `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_ship_rounds.py tests/test_ship_marker.py tests/test_preflight.py tests/test_findings.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_board.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read
