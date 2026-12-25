I fixed both kept review points. A whole-suite `pytest` run is now sized `suite` when its output is redirected and when an option's value would otherwise look like a test path. The classifier and admission tests pass (24), and ruff check and ruff format both pass. I didn't rerun the full suite this round; the script's gate runs on the rework.

- **KEPT C1 (a redirect read as a test path):** `_pytest_suite()` now skips a redirect operator (`>`, `>>`, `2>`, `>&` in `2>&1`) together with its target. So `pytest > out.txt`, `pytest -q 2>&1 | tail` and `pytest -q >> /tmp/out/run.log 2> /tmp/err.log` are all sized `suite`. `pytest tests/test_x.py > /tmp/out.txt` stays `small`.
- **KEPT C2 (option values read as test paths):** I took the reviewer's better option rather than adding to `PYTEST_VALUED`. A bare word counts as a test path only when it contains `/` or `::`, or ends in `.py`. So `pytest -q --cov src` and `pytest --junitxml r.xml` are now `suite`. A bare `tests` is now `suite` too, which errs the conservative way.
  - I left out the reviewer's "or it exists on disk" check. `--cov src` names a folder that does exist, so that check would bring this bug back, and it would make the function depend on the directory it runs in.

**Breaking each fix on purpose**, each failing on its assertion, then restoring it:
- Turning off the redirect skip failed `test_command_kind_sorts_a_suite_from_a_small_command[pytest -q >> /tmp/out/run.log 2> /tmp/err.log-suite]`.
- Counting every bare word as a path again failed five cases: `pytest -q 2>&1 | tail`, the redirect case above, `--cov src`, `--junitxml r.xml` and `pytest tests -q`.

**Plan and docs:** `plan.md` now describes the two new rules and why existence on disk isn't checked. The README and `MACHINE.md` still say "pytest given no test path", which remains true, so they need no change. Nothing was added to `notes.md`, and I raised no decisions this round.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py -k "command_kind or starts_beside"
$ uv run --group dev ruff check . --output-format concise
$ uv run --group dev ruff format --check .
```
