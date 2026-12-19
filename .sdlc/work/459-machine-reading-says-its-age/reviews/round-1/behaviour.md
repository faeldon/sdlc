VERDICT: PASS

I found nothing to change. The board strip and `status` line do what the intent's Outcome says, with the `dur()` work left out as the person directed.

- **Board strip** (`scripts/board.html`, `machineLine(m, now)`):
  - `now` is `st.at`, the epoch seconds the state was served. `board.py` already carries it, so no new field was needed.
  - A fresh reading keeps its words and gains an age: `mem ok · 3m ago`.
  - Past `MACHINE_STALE_SECONDS = 300`, the memory label reads `mem stale · <age> ago` and the CPU label reads `cpu stale`. Both are muted and italic, never in the `ok` style or the warning colour. The CPU bar is left out, and the title still gives the exact `read at …` stamp.
- **`status`'s `■ Machine` line** (`scripts/sdlc.py`): adds ` · <age> ago` after the `cpu` figure, only when the reading has both load and cores.
- **`dur()`:** unchanged, as R1 directs. The old "Nits taken in" line is no longer in the intent's Approach, as R2 directs.
- **Tests:** I re-ran the two key tests, `test_the_strip_says_its_reading_age_and_stale_past_the_bound` and `test_status_says_the_cpu_reading_beside_the_slots`. Both pass, along with three related tests.
- **Gate:** the gate record for round 1 (`build/round-1.gate.md`) is a PASS. I did not re-run it.

## Notes
- **`checks.md`:** the change has none, so there is nothing to read or run.
- **Spec:** there is no `spec.md`. The change is Tier 1, so I used the intent's Approach.
- **Not run in a live browser:** I did not start the board. The strip's behaviour rests on the tests, which cover exactly 300 seconds, 301 seconds and 2 hours.
- **Open defaults:** the builder raised two. They are a 300-second bound, and the age shown once on the `mem` label rather than on both. Both match the Outcome's example, so I raise neither as a decision.
- **Intent text left in place:** the intent's Problem and Outcome still describe the `dur()` work. The builder left them because R2 names only the Approach line. This is not a behaviour failure.

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_strip_says_its_reading_age_and_stale_past_the_bound tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots
```
