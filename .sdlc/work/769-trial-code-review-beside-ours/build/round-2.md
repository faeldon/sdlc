The kept change is done: the trial's history reading now makes one `git log` to find the changes that ever held a trial record, then reads (`git show`) only those, not every landed change and drop. The full gate is green again (remote run 52866764248, and the plugin validates).

## The kept change

- KEPT C1 (`records()` ran a `git show` per landed change and per `Drop` merge): a new `_ever_recorded()` runs one `git log --full-history --diff-filter=A --name-only --format= <base> -- '<work>/*/runs/trial.md'`. It returns the names of the changes that ever added a trial record. `records()` now skips any landed change or drop not on that list.
  - `--full-history` is needed. Without it, git drops a `Drop` merge's side branch from a path-limited log, because that merge (made with `-s ours`) keeps the base's tree unchanged. The dropped change's record would then go unseen; the new test caught this.
  - `--diff-filter=A` searches all history, so it still finds a change whose record was later removed, as the reviewer noted.
  - On this repo, `records()` now makes 8 git calls and no `show`, in 0.11 s. The old way ran 681 `show` calls (one per `Close`), taking 3.81 s. That cost was paid on every `start`, every seed start and every take-in.

## Test

`test_the_count_shows_only_the_changes_that_ever_held_a_record` builds a history with:
- one landed change with a record and four landed without one;
- one change dropped through a real `Drop` merge with a record, and one dropped without.

It asserts that `records()` finds only the two with a record, and that `git show` runs only for those two.

It failed twice before going green:
- Written before the code: red on its `shown` assertion, because every landed change was shown.
- Before I added `--full-history`: red on its first assertion, because `120-gone`, the dropped change, was missing.

## D8 and the D1 finding

- BUILT: D8: left as built. A round where neither reviewer finds anything gets no arbiter answer, so `change_figures()` keeps it `unsettled` and it is never counted. It holds a place only while open, and its spend is still summed.
- FINDING: D9 says D1's test edit isn't in the diff, but it is. `git diff tests/test_modules.py` shows the `clone --local` exception in `test_the_factory_makes_no_network_git_call` at diff lines 124–125. D1 still describes the diff and shouldn't be struck.

## Evidence

- New test, before the code: red on `shown`, with `110-plain`…`113-plain` among the shown changes.
- After the code without `--full-history`: red, `{'101-first': 'landed'} == {… '120-gone': 'dropped'}`.
- `pytest -q -n 4 tests/test_trial.py`: 23 passed.
- `factory.py trial --json` on this repo: exit 0 in 0.58 s.
- Timing script on this repo: `records()` made 8 git calls, 0 `show`, 0.11 s. The old loop made 681 `show` calls in 3.81 s (681 landed changes, 3 drops).
- `ruff check` on `trial.py` and `test_trial.py`: clean. `ruff format --check .`: 568 files already formatted.
- `factory.py check 769`: exit 0, remote gate run 52866764248 passed, validation passed.
