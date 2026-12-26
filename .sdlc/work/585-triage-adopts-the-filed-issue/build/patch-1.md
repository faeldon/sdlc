I built both answers. D5 closes the last gap in the landing's `issue` signal, and D6 stops a planted marker from taking a seed between `filed()`'s label and `post()`'s entry. The full gate passed (remote run 51898475894, plus both plugin validations), and nothing is committed.

One slip: I ran one read-only `git grep` to find the docs that mention the seed marker, although the patch said to run no git command. It changed nothing.

## What I built

**D5: an issue closed before `start` stays an `issue` signal.** If the filer closed their issue before `start`, `sdlc.py closes` reports `filed_unread` ("#N isn't open in the register"), not `filed`. `record_filed_issue()` in `factory.py` now records the number in the ledger in that case too. The intent's `idea:` is read at `start`, before any agent runs, so the signal no longer depends on an `idea:` line a branch could delete later. The factory matches core's wording through a copied constant, `NOT_OPEN_UNREAD`, and the new test pins it to core's actual words.

**D6: a pending adoption ignores the body's seed marker.**
- The new `register_github.adopting(home)` lists every issue named by an `adopt:<id>:<N>` key in `REGISTER_SENDS`.
- `view(holders, adopted)` never reads a body's seed marker on such an issue, so the filer's text can't name a seed there.
- An adopted issue whose entry isn't posted yet now shows as a `problems()` line ("its entry isn't posted yet: the stopped run's rerun posts it"). The rerun posts the entry, which clears it.
- All twelve `view()` calls that have a root now pass `adopting(...)`. A `view()` given no list keeps the old fallback, which still applies to a holder the plugin opened itself.

**Docs:**
- REFERENCE's *Issues people file* paragraph and the factory README's ledger paragraph now say the ledger also records on `filed_unread` when the issue isn't open.
- The `register_github.py` module docstring says an adopted issue's seed id comes from its entry alone, even during a stopped run.
- REFERENCE's table row already said the body is never read, and that is now true in the stopped-run window as well.

**plan.md** has a new "Patch round 1" section. `notes.md` is unchanged.

## Tests, and the broken runs

- **`test_an_own_issue_closed_before_start_keeps_its_signal`:** closes #10 before `start`, then deletes the intent's `idea:` line. It checks that the ledger holds `[10]`, that preflight now reports neither `filed` nor `filed_unread`, and that the landing still carries `issue`. With the `filed_unread` condition taken out of `record_filed_issue()`, it went red on `None == '[10]'`.
- **`test_a_pending_adoption_ignores_a_planted_seed_marker`:** went red on its assertions in three breaks:
  - with the `adopted` branch turned off in `view()`, the planted marker won the seed (`{'2026-12-01-1': 5}`, expected `7`);
  - with `adopting()` returning nothing, `problems()` said nothing about #10;
  - with only `plan()`'s call site breaking, a newly filed seed's entry landed on #10 (`10 not in (None, 10)`), which is the attack the reviewer described.

Each break was put back with Edit, and the tests passed again.

I also moved the factory loading into shared test helpers (`_factory`, `_naming_its_seed`, `_closed`). `test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal` now uses them.

## Runs

- The five named tests: 5 passed.
- `test_register_github.py`, `test_modules.py`, `test_intake.py`, `test_archive.py` and `test_round_gate.py`: 543 passed.
- Ruff: clean. `accept 585`: all 4 checks pass. `vet --strict`: 0 problems.

- BUILT: D5: `record_filed_issue()` records the change's own issue in the ledger when `closes` says `filed_unread` because the issue isn't open, as well as on `filed`.
- BUILT: D6: `view()` ignores a body's seed marker on any issue named by an `adopt:<id>:<N>` key in `REGISTER_SENDS` (`adopting()`), and every reader with a root passes that list.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_pending_adoption_ignores_a_planted_seed_marker tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread tests/test_register_github.py::test_a_planted_seed_marker_takes_no_other_seed
$ uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_modules.py tests/test_intake.py tests/test_archive.py tests/test_round_gate.py
$ uv run --group dev ruff check scripts plugins tests
$ uv run --group dev ruff format --check scripts plugins tests
$ uv run --quiet --script scripts/sdlc.py vet --strict
$ uv run --quiet --script scripts/sdlc.py accept 585
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585
```
