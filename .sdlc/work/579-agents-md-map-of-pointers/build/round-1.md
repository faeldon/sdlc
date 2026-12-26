# Build report: 579, AGENTS.md's Architecture section cut to a map of pointers

AGENTS.md's `## Architecture` section is down from 400 lines to **296**, and its longest block is now 20 lines (it was 30). The full gate passed on the final tree, and nothing has been edited since; the commands rerun for this reply only read the tree. The work is uncommitted, as required.

**Slices built.** One per block, largest first. For each block I kept the boundary, the rule no single function shows, and the pointer. Before cutting a sentence I looked for it where the pointer leads. Where it wasn't there, I moved it into that docstring in the map's words.

| Block | Lines before → after | Detail moved into |
|---|---|---|
| Writes before a WAIT | 30 → 12 | `cmd_cases()`, `cmd_seed()`, `cmd_start()` (each now says it is a named write before a WAIT) |
| The factory | 30 → 20 | `factory_enabled()` (what `sdlc` reads it for); `machine_pool.py` (slots are never the core's `sdlc.lock`) |
| Landing through a pull request | 25 → 14 | `adopt_proposal()` (no pull request number, so the first close on another machine asks) |
| Updates | 24 → 13 | nothing; the update hook and the caches were already in their modules |
| Retrospectives | 23 → 15 | `retro.py`'s docstring (host figures are never pooled with this repo's) |
| Autopilot | 21 → 14 | nothing; the never-list stays in the map, since no single doc holds it whole |
| Closing | 21 → 14 | `_step_deploy()`, which had no docstring and now holds the deploy rules; `_close_commit()` (the order of writes on GitHub issues) |
| Setup | 20 → 13 | `cmd_setup_commit()` (lock, literal pathspec, no push, `--check` is no write before a WAIT); `cmd_readiness()` |
| Modules, board, register, ship | smaller trims | `board.py` (seed cards never reach `column()` or `needs_of()`); `cmd_drop()` (refuses a change whose `entries.md` holds an entry); `_passes_report()` (none on a factory run) |

Every phrase the tests pin in AGENTS.md is kept, including:
- each module's file name, and `child_env()`, `host_env()` and `git_env()`;
- the five state-write caches, "five writes made with no WAIT", "review rounds" and "hash-object -w";
- the seed path, "train --run", "--cancel", "run lock", `[land] probe` and `SDLC-PROBE:`;
- every `sdlc:<agent>`, and every backticked constant spelled as the code spells it.

`## Invariants the tests enforce` is untouched.

**Tests and proof.** The change adds no behaviour, so no suite test was added.
- **The ~300-line target with no block over 20 (the intent's Outcome and Approach):** proved by an acceptance check in `checks.md`. It passes when the section runs to at most 310 lines and no block runs past 20. Only putting the cut detail back could fail it, so it stays out of the suite.
- **It can fail:** I ran the check's own block against the base's AGENTS.md (`git show HEAD:AGENTS.md`, in a temp directory outside the tree). It printed `lines=400 longest=30` and exited 1. On the built tree, `sdlc.py accept 579` passes.
- **No rule lost:** every cut sentence was looked up where its pointer leads (docstrings, the factory README, REFERENCE.md), and the missing ones were moved there. All the tests that read AGENTS.md pass.

**Named test runs:**
- The seven files that read AGENTS.md: 1,086 passed. An earlier run failed one test, two AGENTS.md lines past 100 columns, which I rewrapped.
- `ruff check .`: clean. `ruff format --check .`: 494 files already formatted.

**`plan.md`**: written before the build. The build followed it, apart from adding the `checks.md` acceptance check above.

**`notes.md`**: nothing left.

**Lists the docs restate**: the diff changes no count or list ("Ten" exceptions and "five writes" are unchanged). A negated `git grep` over `README.md`, `docs/` and the factory README finds no doc restating the map's size or its lists.

**For the landing**: the intent's open question is still the person's call. Should seed 2026-12-23-15 (warn when open changes together push the section past its cap) be retired now that the section has about 100 lines of headroom? I filed nothing for it.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n ${SDLC_CPUS:-4} tests/test_feature_map.py tests/test_modules.py tests/test_factory_seed.py tests/test_skills.py tests/test_host_cases.py tests/test_factory_docs.py tests/test_nothing_local.py
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 579
$ ! git grep -n -i -e "AGENTS.md.*architecture" -e "architecture.*AGENTS.md" -e "400 lines" -e "Writes before a WAIT" -e "five writes" -- README.md docs/ plugins/factory/README.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 579
```
