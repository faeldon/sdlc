
**Nits:**
- **Taken in:** 2026-12-10-9 (`_joined()`'s guard). It is cost S, on `.sdlc/round-tests.py`, which this design edits, and in its theme. It becomes R8, widened to `_folders()` and `reads_source()`, which have the same loss.
- **Left:** 2026-12-08-36 (`tests/test_factory.py`), 2026-12-10-14 (`tests/test_factory_agent.py`), 2026-12-13-3 (`tests/test_land.py`), 2026-12-13-9 (`tests/conftest.py`), 2026-12-13-18 (`tests/test_gate_queue.py`) and 2026-12-14-14 (`plugins/factory/scripts/factory.py`). This design edits none of those paths.

**Resolved from the code:**
- **Which chain widens a pure module's pick?** Not the hub rule or `CALLER_DEPTH`. `command_parts()`'s walk stops at `evidence_problems` within two hops (`evidence.py` lines 797, 899, 918–1041). 352 edited `evidence.py`'s module docstring (line 87 cites it), and `_touched()` reads that as a loose module-level line, which sets `starters` and the stem needle. D1 confirms this before any rule changes, and stops if it's wrong.
- **Rule (e) and modules loaded by path:** already done by 348's `bound_modules()` (`test_this_repos_bound_modules` lists `evidence.py`, `landing.py` and `closing.py`). R2 pins it for `command_parts`, and the per-script narrowing is rejected (see Alternatives).
- **Is the corpus drawn live or checked in?** Checked in. CI's checkout is depth 1, so a live draw would see no history.
- **What does the cache key on?** The exact texts read. An mtime can tie on a same-size rewrite, and a tree hash needs git, which `select_names()` must not run.
- **Do the widening fixes cost back the narrowing?** That's measured in D1 and held by R3: no cap may rise, and the build asks first if one would.
- **The intent's statement that a fixed round's record keeps only its last attempt:** already untrue. `_gate_step()` appends `## Attempt <k>` and keeps earlier attempts (`factory.py` lines 6301–6322), and R9 reads them.

**Left for you:**
- **How the corpus stays current.** Options:
  - by hand, when someone thinks of it: cheapest, and it goes stale;
  - as a `[retro] indicators` line running `round-corpus.py --check`, so each retrospective reports drift: a small config edit, outside this intent;
  - as a suite test when history isn't shallow: always current, but it turns every later branch red after a red landing.

  The spec does the first. Say if you want the second added here.
- **The corpus window.** The default is `--since 321`, the round check's first change. Older land gate failures exist too, but they predate the selector and their definitions are often gone. Starting earlier adds cases, and probably known misses, against the one-fifth bound.
- **The one-fifth bound on known misses.** It stays as 336 set it. A land gate failure caused by another change in the same train is a legitimate miss. If those push the larger corpus past a fifth, the build stops and asks whether to raise the bound or drop train-caused cases.
