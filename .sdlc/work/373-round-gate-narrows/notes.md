# Notes

## D1: the landed diffs replayed through the selector as it was

Each change's landed commit (its `Close` commit's first parent) replayed in a scratch clone at
that commit, through this checkout's `.sdlc/round-tests.py` before any edit, the changed paths
being the commit's against its parent less the change folder (as `factory.py`'s
`_changed_with_fork()` leaves it out). The suite then held about 75 test files.

| Change | Picked | What fired |
| --- | --- | --- |
| 352 (`c02ef28b^1`) | 40 | `evidence.py`: line 78, in the module docstring, read as **loose** (starters plus the `evidence` stem needle). Without it, its two definitions (`_heredoc_end`, `command_parts`) pick 8, 23 with starters. R1's case. |
| 370 (`46f743f3^1`) | 63 | `plugins/factory/README.md` alone picks 53 by the **bare file name** `README.md` (R4's case); `factory.py` alone 46 by **reach** (39 without starters; `machine_slots`, `take_plan` reach the `accept`, `agent`, `check`, `precheck` commands, so rule (e) fires); `docs/REFERENCE.md` 21. |
| 371 (`1358bf70^1`) | `tests/` | **widen**: it changed `tests/prompts/*.txt`, which `kind()` reads as a path under `tests/` that isn't a test. |
| 372 (`4b8ad63d^1`) | `tests/` | **widen**: `tests/fixtures/close-output.json`, the same rule. Its `closing.py` and `metrics.py` edits are loose too, but by new imports, which R1 leaves loose. |

So 352's widener is R1's and 370's text widener R4's, as the spec read. Two the spec doesn't
narrow show too: 370's `factory.py` pick is the caller walk and rule (e) on definitions that
commands really reach, which the spec keeps (Alternatives); and 371's and 372's whole-suite runs
come from `kind()`'s widen of any non-test path under `tests/`, which the spec's *Doubt still
widens* keeps. Raised as a default in the report rather than a stop, since neither is a rule this
build may change.

## The caps, before (this checkout, `select_names(ROOT, {name})` less this file)

evidence_problems 21, queue_order 13, cmd_ready 24, render_issue 8, folder_ignores 61,
_resolve_trunk 39; command_parts 8; `plugins/factory/README.md` through `select()` 53.

## Durations, before

`uv run --group dev pytest -q tests/test_round_tests.py --durations=15`, one process: 69 passed in
91.8 s. The whole-checkout tests each took 3.3–12.1 s: the retro leaf 12.1, no-process 9.5,
docstring bound 7.8, the caps 3.6–7.0 each, the corpus cases 6.1 and 6.2, the factory scan 6.5,
the reference and guide edits 3.3 each.

## After, as built

The same replay through this change's selector: 352 picks 26 (was 40): its docstring line is now
prose, so it runs its 8 by definition plus the tests reading a docstring or `evidence.py`'s
source (`reads_doc()`), no stem needle and no starters. That is about a third of the suite, not
the fifth the spec's Verification hoped for: the rest is `reads_doc()`'s own breadth, which R1
sends a docstring line to by design. 370 picks 56 (was 63): its README 36 (was 53); `factory.py`'s
reach is unchanged. 371 and 372 still run every test, by `kind()`'s widen.

The caps with R4–R8 all in: evidence_problems 21, queue_order 13, cmd_ready 24, render_issue 8,
folder_ignores 61, _resolve_trunk 39, all as before; command_parts 8 (new); the factory README
36 (new cap, from 53). `PROSE_CAP` rose from 27 to 28: R8's marker reads `test_resolve.py`'s
`intent.read_text()`, a path whose readings pass `_joined()`'s guard, as reading any script, as R8
asks. Raised as a decision, since the spec asks first before any cap rises.

The corpus (`.sdlc/round-corpus.json`): 24 cases from 321 on (was 3), none dropped; 3 known
misses (343, 349, 366), each a case a round's whole `select()` picks or widens on, but which the
definitions alone don't reach; 3 × 5 ≤ 24.

## Durations, after

`uv run --group dev pytest -q tests/test_round_tests.py --durations=12 -p no:randomly`, one
process: 79 passed in 27.1 s (was 69 in 91.8 s). The first whole-checkout test pays the parse
(6.6 s); after it, each cap 0.2–0.5 s, the prose-only ones 1.5–1.7 s, the reference and README
edits under 1 s.

## Left for later

- [x] `FAILING_RE` in `.sdlc/round-corpus.py` takes every `tests/test_*.py` a failed tail names, → nit: 2026-12-14-26
  so a path in an assertion's message (349's `test_land.py`, a parameter of `test_windows.py`) is
  a case too; reading only `FAILED tests/...` and `tests/...:<line>:` lines would be exact.

## Round 2: the fixture rule (the person's R1)

`kind()` now reads a non-Python file in a folder under `tests/` (every fixture and recorded
prompt this repo has) as a text path: the tests naming its path, its file name or a folder below
`tests/`, or listing it. Python under `tests/`, and any file at `tests/`'s top level, still run
everything. Replayed at their landed commits: 371 picks 66 (was `tests/`), its three real
failures (`test_factory_depth.py`, `test_factory_seed.py`, `test_windows.py`) among them; 372
picks 67 (was `tests/`). One prompt alone picks 16, `tests/fixtures/close-output.json` alone 23.
What remains of 371's and 372's picks is their script changes' reach.
