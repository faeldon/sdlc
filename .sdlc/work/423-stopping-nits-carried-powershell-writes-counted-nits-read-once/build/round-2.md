I've addressed both kept changes from round 1. The metrics and guard tests pass (367), and ruff is clean. I didn't rerun the whole suite; the gate does that on this round.

## Kept changes
- **behaviour: `scripts/metrics.py:833`, the `ac`/`ni` aliases.** I kept the aliases but only for PowerShell, rather than dropping them.
  - `PS_WRITES` now holds just the four full cmdlet names (`set-content`, `out-file`, `add-content`, `new-item`). No other program uses those names, so they count as writes in any shell call.
  - The aliases moved to a new `PS_WRITE_ALIASES` (`ac`, `ni`). `_shell()` takes a new `tool` argument (default `Bash`) and counts an alias only when `tool` is `PowerShell`. The comment that said "no program shares them" is replaced by the reason: in a `Bash` call, `ac` is the accounting command and `ni` is @antfu/ni.
  - `_behaviour()` now passes each call's tool name to `_shell()`.
- **docs: `docs/REFERENCE.md:2183`.** `shell_edits=` now names `Set-Content`, `Out-File`, `Add-Content` (or `ac`) and `New-Item` (or `ni`), not of a directory. It also says the two aliases count only in a PowerShell call, which the reviewer's wording didn't cover.

## Tests added
- **`ac -p`, `ac -d` and `ni --version`** are now no-write cases in `test_a_shell_edit_is_known_by_its_command`. They failed before the fix, as `ac -p` was counted as a write.
- **`test_a_powershell_alias_writes_only_in_powershell`:** `ac` and `ni` (in any case) write in a `PowerShell` call and never in a `Bash` one, and `ni -ItemType Directory` writes nothing. It failed with a `TypeError` before `_shell()` took the tool.
- **`test_an_alias_counts_as_a_write_only_from_the_powershell_tool`:** reads a whole transcript and checks a PowerShell `ni a.py` counts as one shell edit while Bash's `ac -p` and `ni --version` count as none. It proves `_behaviour()` passes the tool name through.

`plan.md` now describes the split between the cmdlets and the aliases, the `tool` argument and the REFERENCE.md edit, and lists the new tests. Nothing is left in `notes.md`, and I raised no new decisions this round.

## Evidence

```
$ uv run --group dev pytest -q tests/test_metrics.py -k "shell_edit_is_known or powershell_alias"
$ uv run --group dev pytest -q tests/test_metrics.py::test_an_alias_counts_as_a_write_only_from_the_powershell_tool
$ uv run --group dev pytest -q -n 4 tests/test_metrics.py tests/test_guard.py
$ uv run --group dev ruff check scripts/metrics.py tests/test_metrics.py && uv run --group dev ruff format --check scripts/metrics.py tests/test_metrics.py
```
