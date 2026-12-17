The change is built and left uncommitted; the gate hasn't run on it yet. All three of the intent's outcomes are in, every test I ran by name passes, and I raised no decisions.

**Slice 1: the fallback is announced.** In `machine_slots()` (`plugins/factory/scripts/factory.py`), a step that loses its CPU reading while it waits now prints one line to stderr, where its first "waiting for…" line goes: `008-x: no CPU reading now, so this step waits on its fixed weight: 7 gate slots`. That branch can only run once per wait, because it sets `cores` to `None`, so it needs no "already said" flag. Nothing changes about what waits or for how many slots.
- New test `tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once` checks the line is printed exactly once, with the new slot count, on stderr. I watched it fail first: only the "waiting for cores" line was printed.

**Slice 2: the Machine line names slots.** `status` (`scripts/sdlc.py`) and the board's `machineLine()` (`scripts/board.html`) now print `slots by measured fit N, by fixed weight M`.
- I updated `test_status_says_how_each_held_step_was_admitted` and `test_the_board_counts_holds_by_admission` in `tests/test_gate_queue.py`. Both failed on the old words, then passed.
- `docs/REFERENCE.md` quotes this line twice and the intent didn't list it, so I updated both quotes as well.

**Slice 3: the README.** The sentence now reads "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it". I also added that a step falling back mid-wait says so once, with its new slot count.
- `checks.md` has two acceptance checks: one for this README sentence, one for REFERENCE.md's two quotes. Both pass.

**Runs:** the two fallback tests passed (2 of 2), then all four changed tests passed (4 of 4). `test_feature_map.py`, `test_nothing_local.py` and the whole of `test_gate_queue.py` passed (82 of 82), and ruff check and format are clean. Several commands didn't run the first time because the machine's slots were full; each passed when retried.

**plan.md:** this is a Tier 1 change, but it touches five files, so I wrote a short `plan.md`. The build matches it. Nothing went into `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once tests/test_machine.py::test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight -q
$ uv run --group dev pytest tests/test_gate_queue.py::test_the_board_counts_holds_by_admission tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once tests/test_machine.py::test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight -q
$ uv run --group dev ruff check scripts/sdlc.py plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py && uv run --group dev ruff format --check scripts/sdlc.py plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py
$ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it'
$ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'slots by measured fit <n>, by fixed weight <n>' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'slots by measured fit 0, by fixed weight 8'
$ uv run --group dev pytest -q -n 2 tests/test_feature_map.py tests/test_nothing_local.py tests/test_gate_queue.py
```
