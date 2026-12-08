VERDICT: PASS

## Notes

**Coverage of the intent** (Tier 1, so the Approach and Outcome stand in for a spec; there is no `plan.md` or `checks.md`):

| Outcome | Tests that prove it |
|---|---|
| `ugrep -O EXT` passes | `ugrep -r -O md keep src` and `ugrep -rnOmd keep src` in `READ_ONLY_PASSES`. Both would fail without the change, since `ugrep` was not an allowed program. |
| `grep -O` is still refused, including a `grep` that only looks like ugrep | `grep -r -O md`, `grep --no-config -rOmd` and `grep -r --file-extension=md -O md`. These would fail if the `-O` exemption reached `grep`. |
| `-R`, `-S` and `--dereference-*` are still refused for ugrep | `ugrep -R`, `-rS`, `-rOmdS`, `--dereference-files` and `-d dereference-recurse`. These would fail if `ugrep` were allowed without the grep flag rules, or if the exemption removed more than `O`. |
| Other refusals still apply to ugrep | `--filter`, `---my.cfg` and `/etc`. |
| `ug` and a full path to ugrep stay refused | One case each. The `ug` case matches the open default D1, which narrows the Approach's "`ug` and `ugrep`". |

- The tests call `read_only_command()` directly with no mocks, and they are marked `portable`. No test needs `ugrep` to be installed, and it isn't on this machine.
- These tests guard behaviour that a later edit could break, so they belong in the suite rather than in `checks.md`.
- **Gate:** `build/round-1.gate.md` records `Verdict: PASS`, `./check.sh`, exit 0, tree unchanged. Its last 80 lines show only plugin validation, so it gives no pytest count.
- **Named run:** `uv run --group dev pytest -q tests/test_train.py -k read_only_command` gave 90 passed and 153 deselected.
