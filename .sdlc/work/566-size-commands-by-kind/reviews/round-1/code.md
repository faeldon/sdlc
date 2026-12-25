VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:9267 (`_pytest_suite`, `_script_words`): a redirect is read as a test path, so a whole-suite run is sized `small`. I ran `command_kind` on these:
  - `pytest -q 2>&1 | tail` gives `small`.
  - `uv run pytest > out.txt` gives `small`.
  - `pytest -q 2>/dev/null` gives `small`.
  - The shlex lexer emits `2`, `>&`, `1` and `>`, `out.txt` as words. None are in `COMMAND_ENDS`, and none start with `-`, so `path` becomes True.

  `pytest 2>&1 | tail` is a very common agent shape. A full run would be admitted as `small`, reserving about 1 core. That is the failure the Constraints rule out: two full suites could overlap, which the factory.toml comment says fills the swap. Fix by dropping redirection tokens and their operands in `_pytest_suite`. A token that is only digits, or is `>`, `>>`, `<`, `>&` or `&>`, together with the word after it, is not a path. Alternatively, end the arguments at the first redirect word. Add parametrized cases for `2>&1 | tail`, `> out.txt` and `2>/dev/null` to `test_command_kind_sorts_a_suite_from_a_small_command`.

- CHANGE: [correctness] plugins/factory/scripts/factory.py:9235 (`PYTEST_VALUED`): value-taking pytest options missing from the set make their value look like a path, so the run is wrongly `small`. `pytest -q --cov src` and `pytest --junitxml r.xml` both gave `small`. The error runs the unsafe way, against the spec's "conservative side". Add `--cov`, `--junitxml`, `--cov-report`, `--log-level`, `--timeout`, `--ignore-glob`, `--confcutoff` and similar. Better, treat a non-dash word as a path only when it looks like one: it contains `/`, `.py` or `::`, or it exists. That is safer than enumerating options.

## Notes
- NIT: plugins/factory/scripts/factory.py:9236: `COMMAND_ENDS` holds `&`, `(`, `)` and `;;`, which are harmless but untested. {tests S low}
- Done well:
  - The `size` field sits beside `step`, so the `MACHINE_USE` readers are untouched.
  - Untagged rows count for `suite` only.
  - `measured_cores` is capped by the fixed weight as before.
  - The new wait line names reserved cores and load apart.
- Ran: I read the gate record, which is PASS (round scope), and ran only `command_kind` and `_script_words` on the shapes above.
