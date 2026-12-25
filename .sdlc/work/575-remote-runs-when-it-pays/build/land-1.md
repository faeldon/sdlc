I resolved both conflicts by keeping both sides in each file. No conflict markers remain, and `tests/test_machine.py` passes.

**`plugins/factory/README.md`** (the machine-history paragraph):
- From the base side, I kept 577's wording that a `remote` size is a check run off this machine, with `command_kind()` naming it.
- From 575, I kept the parenthetical saying a gate's or `check`'s row also records its own `seconds` and `scope`. A remote's row also records its `remote` key and `overhead`, which fit never reads.
- The two edits touched the same sentence, so I joined them into one. The old `from a small one, command_kind())` clause is replaced by 577's longer one.

**`tests/test_machine.py`** (the end of the file):
- The base side's block of 577 tests (a check run off this machine is `remote`) and 575's block of tests (a remote runs when it pays) were both added at the same spot.
- I kept both blocks whole, in that order, separated by two blank lines.
- The only lines I changed were the conflict markers and that spacing.

I noticed nothing else to report.

## Evidence

```
$ grep -c -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md tests/test_machine.py
$ uv run --quiet --group dev pytest -q -n 2 tests/test_machine.py
```
The grep printed 0 for each file. The pytest run printed `550 passed in 36.82s`.
