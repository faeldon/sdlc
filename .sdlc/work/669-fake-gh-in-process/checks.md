# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## No test renamed, merged or deleted

R14: every `def test_` name in a `tests/test_*.py` file where this change began is still defined
in the same file, and no line the change removed from those files names a parametrize, a
`pytest.param` or its `ids=`; only renaming, merging or deleting a test, or editing its
parametrized cases, could fail it.

```sh
git ls-tree --name-only "$SDLC_BASE" tests/ | grep -E '^tests/test_[^/]*\.py$' | while read -r f; do
  git show "$SDLC_BASE:$f" | grep -oE '^[[:space:]]*def test_[A-Za-z0-9_]+' | sed -E 's/^[[:space:]]*def //' | sort -u | while read -r name; do
    grep -qE "^[[:space:]]*def ${name}\(" "$f" || { echo "gone: $f::$name"; exit 1; }
  done
done
git diff "$SDLC_BASE" -- 'tests/test_*.py' | grep -E '^-[^-]' | grep -cE 'parametrize|pytest\.param|ids=' | grep -qx 0
```

## CONTRIBUTING says where the fake answers

R15: the contributor doc's offline sentence names the in-process seam and the marker that keeps a
process; only rewording it back could fail this.

```sh
grep -qF 'Tracker._gh' docs/CONTRIBUTING.md
grep -qF 'real_gh' docs/CONTRIBUTING.md
grep -qF 'REAL_GH_TESTS' docs/CONTRIBUTING.md
```

## tests/remote_gate.py is unchanged

R16: the sensitive gate helper has no diff from where this change began; only an edit to it could
fail this.

```sh
git diff --quiet "$SDLC_BASE" -- tests/remote_gate.py
```
