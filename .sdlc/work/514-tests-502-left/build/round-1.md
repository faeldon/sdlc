I built all three parts of 514, left uncommitted, and `scripts/board.html` is unchanged. The changed test files (board, seed, docs, depth, holding, nothing-local) pass: 871 passed, 68 skipped. Both `checks.md` sections pass. I didn't run the full `./check.sh`; the gate runs it next.

**What changed**
- **A seed's preview (R1, R2).** `seed_preview()` now passes the base branch's `[review] sensitive` list on to `build_preview()`. `cmd_seed_start()` reads the list once and gives the same value to the question, the hold's digest and the preview. So a seed's preview names the docs-only round exactly when its question does. The new test in `tests/test_factory_seed.py` failed on the preview before the fix.
- **The docs reviewer's prompt (R3, R4).** A new test in `tests/test_factory_docs.py` runs `cmd_agent` with a stand-in for the `claude` call. It checks that the docs reviewer's prompt ends with the docs text, written out in the test, for `review`, `land-review`, `reask` and `land-reask`, and that the code reviewer's prompt has none of it.
- **The board's page-text tests (R5–R11).** All 58 tests the rule picks up have a verdict in `notes.md`:
  - 33 rewritten to run the page code under node through `_run_cards()`. Ten new `@needs_node` tests hold the node parts, so the Python parts of portable tests still run on Windows.
  - 13 kept because the text they check is the contract (CSS, static markup, the no-HTML rule in AGENTS.md).
  - 11 kept because they read functions the harness doesn't load (`render()`, `poll()`, `say()`, `trapTab()`, `paint()`, `show()` and the drawer's openers).
  - 1 removed: `test_rounds_are_labelled_b_and_landings_l`. Two existing node tests already fail when its rule breaks.

**Deviations from the spec**
- `needs_node` moved to the top of `tests/test_board.py` so tests above its old place can use it.
- In `checks.md`, a call to one of the file's helpers that wraps the harness (`_strips()`) counts as calling the harness. Without that, a test that already runs under node was flagged.
- A rewritten test whose node coverage moved to another test names that test with `in:` in its row.
- I made the 35 board mutations with a runner script in `/tmp`, not by hand with Edit, and it isn't in the change. Each run made one edit to `board.html`, ran the one test, and put the page back before the next. I used Edit by hand for the seed and docs proofs.

**Prove it can fail**
- R1, R2: deleting `sensitive=sensitive` from `seed_preview()`'s `build_preview()` call turned the `[sensitive]` case red on its preview assertion.
- R3: deleting `prompt += docs_prompt(root, base)` turned all four docs cases red on `prompt.endswith(DOCS_TEXT)`. Cutting the task list to `("review",)` turned the other three tasks red.
- R4: the code-reviewer case checks that no docs text is present, so these mutations can't turn it red. It is shown by the same run as R3: with the code put back, it passes.
- R5–R9, R11: changing one verdict to `kept` made the check fail on `verdict 'kept'`. Dropping `portable` from a kept test made it fail on `no longer portable, and not node only`.
- R6, R7: all 35 mutations turned their test red on the assertion. Each one is recorded in its `notes.md` row.
- R10: proved by the `checks.md` section `The board's page is unchanged`.

**Left for you**
- `notes.md` has one unticked item, for ship to carry to a seed or drop. It covers the 11 tests kept outside the harness and the 4 rewritten ones that keep a part outside it. Running those under node needs a fuller stand-in DOM, or the file's existing `_drawer()` for `paint()` and `show()`.
- `plan.md` now records the actual counts, the one removed test, the `in:` convention and the helper rule.
- No docs restate anything this changes.
- The three register entries are retired by close through the intent's `idea:` line, so no `entries.md` is needed.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff check tests/test_board.py tests/test_factory_seed.py tests/test_factory_docs.py plugins/factory/scripts/factory.py && uv run --group dev ruff format --check tests/test_board.py tests/test_factory_seed.py tests/test_factory_docs.py plugins/factory/scripts/factory.py
$ uv run --group dev pytest -q -n 1 tests/test_board.py tests/test_factory_seed.py tests/test_factory_docs.py tests/test_factory_depth.py tests/test_holding.py tests/test_nothing_local.py
$ python3 /tmp/b514_mutate.py
$ uv run --quiet --script scripts/sdlc.py accept 514
```
