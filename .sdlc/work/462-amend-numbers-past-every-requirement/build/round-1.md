I fixed `factory.py amend` so a requirement it adds gets a number past every requirement the spec already has, including ones a spec-writer wrote in another shape. The amend, move and requirement tests pass (38), and ruff check and format are clean on both files. I didn't run the full gate; the script runs it on this build next. Nothing is committed.

**The slice.** `amend_spec()` used to count only `R<n>.` items, so a spec ending in nit requirements like `- **R21** (nit …): …` got a second R21. It now finds `k` from every `R<n>` id that starts a line in `## Requirements`. A new regex, `REQ_ID_RE`, accepts a list marker and `**` before the id, and `.`, `:`, `)`, `*`, a space or the line's end after it. Where the new line goes and its prefix still come from `requirement_items()`. `REQ_ITEM_RE` and `requirement_items()` are unchanged, so `move` and the other readers of requirements read specs as before.

The new line still goes right after the last `R<n>.` item's block, as the intent says. So when nit items follow that block, the added requirement lands before them in the file.

**Test added.** `test_amend_numbers_past_every_requirement` in `tests/test_factory_loop.py` runs five cases, with nit items after R1–R3:
- `**R4**` → R5
- `R4:` → R5
- `- R4 (…).` → R5
- all three shapes together → R7
- the highest id not the last line (`**R9**` then `R6)`) → R10

Each case also checks the added line's form and position byte for byte. A spec of `R<n>.` items alone still gives exactly the old output (`AMENDED_SPEC`, R4). All five cases failed before the fix, returning R4 beside the R4 already there.

No `plan.md`: it's Tier 1 and touches one source file and one test file. Nothing went into `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_loop.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_loop.py
$ uv run --group dev pytest -q tests/test_factory_loop.py -k "amend or move or requirement"
```
