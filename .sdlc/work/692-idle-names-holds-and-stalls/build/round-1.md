I built 692 and left it uncommitted. Close's `Sdlc-Lead` line now splits `idle` by two more causes, `idle_hold` and `idle_stall`, and the full `factory.py check 692` passed on the final tree (lint, format, the suite, `claude plugin validate --strict`).

On this repo's history the Outcome holds. Over the 135 changes closed since 2026-12-24, the time left in `rest` drops from 9,252 minutes to 394, which is 4%; the target was under a quarter. The new split names 3,209 minutes as holds over 12 changes and 5,648 minutes as stalls over 33 changes. My reconstruction leaves out the person's dialog waits (`asked`), so some dialog time may be counted as stall here, and its baseline is a little above the intent's 8,824.

The hold figure is below the intent's 4,060 for a reason worth knowing. Most holds there were released before the change's first run, so that time falls in `queued`, not `idle`, and the idle split never sees it.

## What I built

- **Hold:** read from `runs/held.md`, from `SINCE:` to `RELEASED:`. A plain hold (one never released) runs to the start of the next recorded run. With no file, no `HELD:` line or no readable `SINCE:`, there is no field.
- **Stall:** each gap between runs that is still longer than 10 minutes once the earlier causes, the hold, and the gate and check runs in `runs/machine-use.jsonl` are taken out. A gap that passes counts whole, less those spans; a gap of exactly 10 minutes stays in `rest`.
- **Order:** both come after every existing cause and take only what those leave, the hold before the stall, so every existing cause keeps its seconds. The fields still add up to `idle` exactly.
- **Older `Close` commits** read as before: still split by the causes they carry, never as a hold or stall of 0.
- **Retrospective:** names them "held on another change" and "a step nothing took", each share taken over the lines that carry it, with its count.
- **Docs:** `docs/REFERENCE.md` now says what a stall can't tell you: whether the session was closed, asleep or out of its usage limit. `metrics.py`'s docstring and the factory README are updated too.

Two changes beyond the files the intent listed:
- I added `HELD` to the retrospective's batched record reads, because a guard test requires every record file the readers open to be in that batch.
- Four existing close fixtures now carry `idle_stall=0`. Every other field in them is unchanged, which is the check that old causes keep their seconds.

## Tests and the broken runs

- Hold read from `SINCE:` to `RELEASED:`: I made the code ignore `RELEASED:`, and `test_idle_waits_read_a_holds_span` failed.
- Gate and check spans read from the machine record: I dropped `remote-gate` from the steps read, and `test_idle_waits_read_the_gates_and_checks_spans` failed.
- Only a gap past 10 minutes is a stall: I changed `>` to `>=`, and `test_a_stall_is_a_gap_longer_than_ten_minutes` failed (1260 against 660).
- Gate and check runs are left out of a stall: I took them out of what a gap subtracts, and both `test_idle_split_names_holds_and_stalls` and `test_a_stall_is_a_gap_longer_than_ten_minutes` failed.
- Older causes come first: I let the hold claim before the gate, and `test_a_stall_is_a_gap_longer_than_ten_minutes` failed (hold 2400 against 0).
- Close passes the hold on: I stopped it doing so, and `test_close_splits_holds_and_stalls_from_the_branch` failed.
- The report's names: I changed the stall's name, and `test_holds_and_stalls_are_shared_over_the_lines_that_carry_them` failed.

Each break failed on its assertion. I restored each with Edit and the test went green again.

I wrote no `plan.md`, `checks.md` or `notes.md`, and raised no decisions or untestable requirements.

## Evidence

- `uv run --group dev pytest -q tests/test_metrics.py`: 293 passed. Before the code existed, the three new tests failed with `TypeError: idle_split() takes 6 positional arguments but 8 were given`.
- `uv run --group dev pytest -q tests/test_modules.py`: 216 passed. The two new tests first failed with a `KeyError`.
- `uv run --group dev pytest -q tests/test_archive.py -n 4`: 238 passed.
- `uv run --group dev pytest -q tests/test_retro.py tests/test_tune.py`: 500 passed, 1 failed (the batch guard). After adding `HELD`, the targeted rerun gave 11 passed.
- `uv run --group dev ruff check scripts tests` and `ruff format --check scripts tests`: clean.
- First `factory.py check 692`: the remote gate went red on `test_close_splits_a_factory_changes_ready_wait`, which needed the extra `idle_stall: 0`. After that fix, the second run passed, ending `✔ Validation passed`.
- `uv run --quiet --with python-frontmatter python3 -I /tmp/692-measure/measure.py "$PWD"`: `changes 135 … old rest 9252 min; new rest 394 min (4% of old); hold 3209 min over 12; stall 5648 min over 33`.
- To find docs that restate the causes I ran `git grep -n "idle_memory\|idle_rest\|idle_slot"` over `docs`, `README.md`, the factory README, `guide` and the scripts, and `git grep` for `idle_` and "by cause" over `FEATURES.md`, `PROCESS.md`, `CONTRIBUTING.md` and `README.md`. The only places were REFERENCE.md's *Metrics*, line 818 of the factory README and `retro.py`'s comment, all updated.
