Change 463 is built and uncommitted. Every one of R1–R15 has a test or an acceptance check, and the full gate passed: 7115 tests passed, 69 skipped, plus ruff and the plugin validation.

**What it does now**
- **Reading the deploy's output** (`closing.py`, R1–R5):
  - Every `SDLC-OWED: <command>` line at the end of stdout is a step, in order. Blank lines between them don't count; a marker followed by any other line isn't one; an empty marker is a failure.
  - Owed and failed results now carry the exit code and the last 20 non-empty lines of stdout and of stderr, kept apart, each cut to 300 characters.
  - A timed-out deploy keeps what it printed before it was killed. One that can't start has empty tails.
- **The record** (R6): an owed or failed entry also keeps the deploy command that ran. When the push was refused, the entry's one step is the deploy command itself.
- **`status` and the board's data** (R7, R8, R10):
  - An entry written before this change still reads, with its one `command` as its only step.
  - Each deploy now carries its steps, the deploy command and whether a landing train is stopped on it. Two or more steps are listed in order, and the line ends with `/sdlc-factory:land` when a train is.
  - To know about the train, core now reads one more of the factory's files, the train state. It only reads it, and a test checks its copy of the name and format matches the factory's.
- **The landing's stop and autopilot** (R9): both name every step, in order.
- **The board** (R11–R13):
  - The deploy card is now a button. Its badge says `deploy · your steps`, `deploy · failed` or `deploy · pending`.
  - A failed card says how a host marks a step as the person's: end the output with one `SDLC-OWED:` line per step.
  - Clicking the card opens a drawer:
    - the steps, numbered, each with a copy button;
    - what ran, with its exit;
    - the stdout and stderr lines under their own labels;
    - the way on: `sdlc.py deployed <NNN>`, then `/sdlc-factory:land` only when a train is stopped on it.
  - When `deployed` clears the entry, the open drawer says so on the next poll, and closing the drawer puts focus back on the card.
- **Skills and docs** (R14, R15): the close and land skills, `REFERENCE.md`, the factory README, `AGENTS.md`, and the `land deploy` line in `docs/FEATURES.md` (not in the plan's original list).

**Tests**
- Each new test failed for the reason I expected before its code went in.
- The exception is `test_one_owed_line_says_what_it_said`: it passed from the start. That's intended, since it pins the one-line sentence as unchanged.
- Existing tests that compared the whole deploy result were updated to the new fields, as R1 and R6 required.
- The two acceptance checks in `checks.md` failed first, then passed after the prose edits.
- The drawer's repainting and focus return have no browser test. A test that reads the page's source checks they are wired up, and the drawer's content is checked by a node test.

**Things you should know**
- I parallelised one board test run across 4 workers, but this session's share of the machine is 1 core (`SDLC_CPUS=1`). Every run after that stayed within the share.
- `plan.md` was updated to match the build: the drawer's two small helpers and the extra tests are listed.
- Nothing was added to `notes.md`.

- UNTESTABLE: none
- PERSON: open `sdlc.py board` in a repo whose `sdlc-deploy.json` holds an owed entry with three steps, a failed one and a pending one. Check the three cards' wording, the copy buttons in the drawer, the "cleared" message after `sdlc.py deployed <NNN>`, and `/sdlc-factory:land` while a train is stopped on the change, the maintainer
- PERSON: in a host with a real `land_deploy`, have the deploy print several `SDLC-OWED:` lines and confirm close's report, `status` and the train's stop list them in the same order, the maintainer

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 463
$ uv run --quiet --script scripts/sdlc.py accept 463
$ uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py tests/test_board.py -k "deploy or train_order or train_state_name or train_holds"
$ uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -k "deploy"
$ uv run --group dev ruff check scripts/closing.py scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py && uv run --group dev ruff format --check scripts/closing.py scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py
```
