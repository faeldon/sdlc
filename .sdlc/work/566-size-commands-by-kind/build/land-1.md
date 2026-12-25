I resolved both conflicts in `plugins/factory/scripts/factory.py`, and the two test files that touch the changed code pass (716 tests). I did not run the full suite.

**Conflict 1, the helper block after `command_hold`.** Both sides added separate new code, so I kept both. From the earlier change (HEAD), I kept `SED_LINES_RE`, `tool_command()` and `slot_free()`, which are the slot-free read check from change 560. From 566, I kept `COMMAND_ENDS`, `PYTEST_VALUED`, `_script_words()`, `_pytest_suite()` and `command_kind()`. Neither block depends on the other.

**Conflict 2, `cmd_command_run`.**
- **Kept from HEAD:** the structure (`bash = BASH_TOOL_RE.search(command) is not None`, the log note, and `if not bash or slot_free(...)` running unheld). This replaces 566's try/except around `BASH_TOOL_RE.search`, because the later lines already depend on `bash`. The `OSError` handling for the unheld run is still in the HEAD branch.
- **Kept from 566:** the `size=command_kind(command)` argument to `command_hold`, and the new `size` parameter and docstring on `command_hold` itself. Those parts of 566 merged cleanly.
- **Docstring:** I combined the two. It now says a slot-free read runs at once outside the pool, and any other command holds the pool "measured by its kind (`command_kind()`, 566)".

Slot-free reads are never sized, since they skip the pool. Every other Bash command is sized by its kind.

I did not keep anything less than either spec asks.

I noticed nothing else worth reporting.

## Evidence

```
$ ! grep -n '^<<<<<<<\|^=======\|^>>>>>>>' plugins/factory/scripts/factory.py
$ python3 -c "import ast;ast.parse(open('plugins/factory/scripts/factory.py').read())"
$ uv run --group dev pytest -q -n 2 tests/test_machine.py tests/test_modules.py
```
