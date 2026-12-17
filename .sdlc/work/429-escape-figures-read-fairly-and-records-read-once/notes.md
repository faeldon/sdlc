# Notes

## Git reads per retro()

How counted: a script outside the repo loads `tests/test_retro.py`'s helpers, builds N factory
changes (each with `decision.md`, `findings.md`, `build/round-1.md`, `runs/costs.jsonl`,
`runs/ejections.jsonl`, `Sdlc-Mode: factory`, `Sdlc-Runtime: plugin=1.9.0`) and one bug against
each, then wraps `subprocess.run` for one `retro()` and counts each `git` process by the function
that called `sdlc._git()`. The suite figure is `uv run --group dev pytest -q tests/test_retro.py
-p no:randomly --durations=0 -n 0`, every reported duration summed.

### Before

| caller | N=5 | N=10 |
|---|---|---|
| `show` (`_records_at()`) | 130 | 260 |
| `_change_base` | 40 | 80 |
| `closed_changes` | 35 | 65 |
| `listing` (`_records_at()`) | 25 | 50 |
| `_change_rows` | 10 | 20 |
| `_added_diff` | 5 | 10 |
| `hand_spec_counts` | 5 | 10 |
| `_review_at` | 5 | 10 |
| `_workarounds` | 5 | 10 |
| `_release_of` | 5 | 10 |
| `_rework` | 5 | 10 |
| everything else (config, retrospectives, tags, checkouts, …) | 27 | 27 |
| **total** | 297 | 562 |
| distinct argvs | 191 | 361 |

Per change: 53.0 git processes, of which 34 distinct: 19 a change are repeats of a read already
made in the same call (`show` 26 a change, `listing` 5, `closed_changes` 6 or 7, `_change_base`
8).

`tests/test_retro.py`: 354 passed in 236.89 s; summed durations 234.7 s over 247 reported
entries.

### After

With `sdlc.git_memo()` open over `retro()`, `retro_report()` and `retro_insights()`, and
`report_figures()` reading each change's `release` (`tag --contains`, which the memo can't keep
and which empties it) after the passes that read the change's records rather than inside the
first loop:

| caller | N=5 | N=10 |
|---|---|---|
| `show` (`_records_at()`) | 105 | 210 |
| `_change_base` | 35 | 70 |
| `closed_changes` | 18 | 33 |
| `listing` (`_records_at()`) | 15 | 30 |
| `_change_rows` | 10 | 20 |
| `_rework` | 5 | 10 |
| `hand_spec_counts` | 5 | 10 |
| `_review_at` | 5 | 10 |
| `_workarounds` | 5 | 10 |
| `_added_diff` | 5 | 10 |
| `_release_of` | 5 | 10 |
| everything else (config, retrospectives, tags, checkouts, …) | 24 | 24 |
| **total** | 237 | 447 |
| distinct argvs | 191 | 361 |

Per change: 42.0 git processes, from 53.0, against 34 distinct. R14's bound,
`GIT_PER_CHANGE` in `tests/test_retro.py`, is 42; its own fixture counts 42 a change with the memo
and 53 with a memo that opens nothing.

`tests/test_retro.py`: 362 passed in 208.16 s; summed durations 206.7 s over 254 reported
entries (from 234.7 s, with eight more tests). The machine was shared with other builds both
times, so the seconds are rough; the git counts are exact.

## Left for later

- [x] The 8 repeats a change left cross a read the classifier calls a write, which empties the → seed: 2026-12-18-3
  memo: `_workarounds()`' `git -c core.quotePath=false log …` (its verb read as `-c`), `tag
  --contains`/`--merged`, `for-each-ref` and `grep`. Each is a read of refs or a tree; keeping
  them means changing `factory.py`'s `_git_class()` and core's pinned copy together (a `-c k=v`
  prefix skipped before the verb, `tag --list`/`--contains`/`--merged` and `for-each-ref` kept),
  and `_lookback()` rereading `_change_rows()` for changes the window already sized.
