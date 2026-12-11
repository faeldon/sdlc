# Notes

## Before and after, on this checkout (`select_names(ROOT, {name})`, `ALWAYS` included)

As built, after D1: `CALLER_DEPTH = 2`, `HUB_READERS = 10`, rule (e) on the bounded reach.
"After" leaves out `tests/test_round_tests.py`, which names all six as R5's data and so picks
itself for each (the R5 test counts the same way).

| Changed | before (intent) | R5 cap (D1) | after | bounded reach | hubs stopped at (fan-in) |
|---|---|---|---|---|---|
| `evidence_problems` | 42 | 21 | 20 | 16 | none |
| `queue_order` | 57 | 13 | 12 | 6 | none |
| `cmd_ready` | 24 | 24 | 24 | 2 | none |
| `render_issue` | 29 | 8 | 8 | 4 | none |
| `folder_ignores` | 63 | 61 | 61 | 17 | none |
| `_resolve_trunk` | 68 | 38 | 38 | 3 | `load_config` (76) |

## Round 1's measuring, which D1 answered

R4 as the spec worded it (the full fixed point) gave 32, 25, 24, 24, 61, 48 against the spec's
caps 21, 28, 12, 14, 31, 34. Why R5 wasn't met: every one of the six is reached by `main()` or a command through the full fixed
point, so R4 keeps the 17 process-starting tests for each. `ALWAYS` (6) plus those 17 (one
overlaps) is a floor of 22 files, above the caps for `cmd_ready` (12) and `render_issue` (14).
Without the starters, depth 2 still leaves `folder_ignores` at 60 (its hop-2 commands `config`,
`new`, `status`, `ship` hold 49 files by argv) and `_resolve_trunk` at 38 (32 tests read
`load_config`, a hub, taken by R1). Every `HUB_READERS` from 3 to 10 gives the same at depth 2;
depth 1 breaks R2.

Variants measured (depth 2, hub 10), for the decision:

| Variant | evidence_problems | queue_order | cmd_ready | render_issue | folder_ignores | _resolve_trunk |
|---|---|---|---|---|---|---|
| spec as written | 32 | 25 | 24 | 24 | 61 | 48 |
| R4 on the bounded reach | 21 | 13 | 24 | 8 | 61 | 38 |
| + argv quotes from hop-1 commands only | 21 | 13 | 24 | 8 | 48 | 38 |
| + a reached hub's own readers in tests not run | 21 | 13 | 24 | 8 | 48 | 6 |

`cmd_ready` stays 24 in every variant: it is a command, so `main()` reaches it at hop 1 and the
starters are its tests.

## The corpus (R6)

Every gate record in 321–335 holds one attempt; two have `Verdict: FAIL`, both land gates:
322's `land-1` (`test_modules.py`, `test_windows.py`) and 324's `land-1` (`test_modules.py`). Three
cases; 322's `_stayed` is gone and left out; 324's landed diff touched no script definition.
Every failing file is in `ALWAYS`, so the corpus can't tell a narrow selector from a wide one yet.
`KNOWN_MISSES` is empty.

## Follow-ups

- [x] The R5 and R6 tests each run `select_names()` on the whole checkout (about 3–12 s a call, → seed: 2026-12-11-14
  ten calls); a per-root cache of the parsed graph and test reads would cut that, but it must
  not go stale on the scratch repos that change between calls.

- [x] Rule (e) keeps every process-starting test on any change to a module loaded by path → seed: 2026-12-11-15
  (`evidence.py`, `landing.py`, `closing.py`, …), since none defines `main()`: the factory's own
  rounds touch those most. The name graph does reach them from `factory.py`'s `main()`.
- [x] No round gate record in the window holds a `Verdict: FAIL`, though rounds did go red; if a → seed: 2026-12-11-16
  fixed round's record keeps only its last attempt, R6's corpus can grow only from land gates.
