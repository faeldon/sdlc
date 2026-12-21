VERDICT: PASS

No Critical or Required findings. I walked R1–R10 against the diff, and each has code and a test or check:

- **R1, R2 (one reader, gate counts through it):** `untracked_outside(entries, root, own)` sits in `landing.py` with the old body. It takes the exempt folder as `own` and resolves it, so a symlinked worktree still works. The gate calls it with `root / work_rel(root)` and `landing._status_entries(root) or []`, so a git failure counts 0 as before. The new tests in `tests/test_land.py` and `tests/test_factory_gate.py` cover both.
- **R3 (landing callers):** `_ship_args`, `_amend_record` and `_amend_patch` pass the change's own `folder`, so what they stage, leave and refuse is unchanged.
- **R4 (copies gone):** both greps from the spec's checks come back empty. `untracked_outside` and `_status_entries` are in `LANDING_NAMES`.
- **R5–R8 (the four merges):**
  - `capped_park` is a single definition in `run_records.py`, and all three callers pass `cfg["park"]["deadline"]`.
  - `decision_shown` and `conflicts_resolved` keep their strict UTF-8 reads.
  - `_main_terms` finds the main checkout, then hands the read to `run_records._terms`. That function swallows `OSError` and `UnicodeDecodeError` and skips bad regex lines, as the old factory copy did.
- **R9, R10:** `KEPT_APART` holds the five pairs with the sharper reasons. The docstrings and the `CONTRIBUTING.md` example are updated.
- **Gate:** `build/round-1.gate.md` is `GATE: PASS`.

## Notes
- NIT: plugins/factory/scripts/factory.py:6717: the `# fmt: skip` wrapping of the `unseen = …` expression is awkward. A local `entries = landing._status_entries(root) or []` line would read better and let ruff format it. {style S low}
- NIT: tests/test_modules.py: `KEPT_APART`'s `("factory.py", "landing")` reason says "a name shared by chance". That is accurate, but the pair could be dropped altogether by renaming the factory's binding, which the spec rejected as out of scope. {refactor M low}
- Done well:
  - The two exemptions (the gate's all-change-folders against the landing's own-folder-only) are named at each call and explained once, in the reader's docstring.
  - Four copies are folded, and the pin tests that would have compared a definition with itself are retired.
- I ran no tests or commands. I read the gate record and the diff, and re-ran the spec's two grep checks, which found nothing.
