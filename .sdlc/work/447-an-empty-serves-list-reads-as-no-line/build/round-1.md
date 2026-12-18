I made empty `serves:` values read the same as having no `serves:` line, with one small reader in `scripts/sdlc.py`. The new and changed tests all pass, and lint and format are clean. I haven't run the full suite; the gate does that.

**Plan.** The intent is Tier 1, so `plan.md` was optional, but I wrote a short one since the change touches several files. The build matches it.

**What changed:**
- **The reader.** `serves_of(text)` returns None for a missing line, `serves: []` or a bare `serves:`, and the outcomes otherwise.
- **Where it's used.** It replaces the three places that read the line directly:
  - `load_change()`, which `vet`, `status` and the board read;
  - `_change_record()`, the closed-change record that `retro` reads;
  - `artifact_gaps()`, the output check that `ship`, `sync` and `close` run.
- **The old error is gone.** `serves_errors()` no longer has its `serves: empty` branch, because nothing passes it `[]` any more.
- **Unchanged.** `retro.py` reads the line only through those records, so it needed no change. `serving_clause("[]", …)` in the factory already says `serving no outcome`.
- **One doc sentence.** In `docs/REFERENCE.md`, under the product doc section, I added a line saying `[]` and a bare `serves:` are read as no line and never as `none`. Ship, sync and close still refuse them as missing.

**Tests.** I ran them all first and saw 9 fail for the expected reason (the `serves: empty` error, or `[]` where None was expected). Only the `serving_clause` check passed before the fix, as the intent predicted.
- **`vet`:** `test_with_a_product_doc_every_open_change_says_what_it_serves` now has `[]` and bare cases that expect no error. Before, `[]` expected `serves: empty`.
- **Building change:** `test_an_empty_serves_line_is_no_line_at_build[[] / bare]` covers a building change under a product doc: no errors, no `serves` need, and not in the Needs you column.
- **No product doc:** `test_an_empty_serves_line_with_no_product_doc_is_no_error[[] / bare]` shows no `serves: set, but there is no product doc` error, and the record reads None.
- **Output check:** `test_an_empty_serves_line_is_the_missing_lines_gap[…]` in `test_output_checks.py` gets exactly the missing line's gap with a product doc, and no gap without one. So `[]` is never taken for `none`.
- **`retro`:** `test_an_empty_serves_line_counts_as_unlinked` counts closed changes with `[]` and a bare line under `unlinked`, with `none` empty.
- **Factory:** `test_factory_seed.py` now also checks that `serving_clause("[]", OUTCOMES) == "serving no outcome"`.

**Runs:**
- `pytest -k serves` across the four touched test files: 31 passed.
- `test_output_checks.py`, `test_retro.py` and `test_factory_seed.py` in full: 513 passed.
- `ruff check` and `ruff format --check` on the touched files: clean.

The rest of `test_sdlc.py` was left to the gate.

`notes.md`: nothing left.

The change folder shows as untracked (`??`) in `git status`. I left it alone, since committing is the landing's job.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_sdlc.py -k "serves" tests/test_output_checks.py tests/test_retro.py tests/test_factory_seed.py
$ uv run --group dev pytest -q -p no:randomly tests/test_output_checks.py tests/test_retro.py tests/test_factory_seed.py
$ uv run --group dev ruff check scripts/sdlc.py tests/test_sdlc.py tests/test_output_checks.py tests/test_retro.py tests/test_factory_seed.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_sdlc.py tests/test_output_checks.py tests/test_retro.py tests/test_factory_seed.py
```
