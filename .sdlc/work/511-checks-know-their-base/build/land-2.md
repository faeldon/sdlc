I resolved the one conflict in `plugins/factory/scripts/landing.py`, in `land_shown()`'s docstring. The tests I ran pass.

**What I kept**
- **From the train's base (512's side):** I kept the single `land_shown()` function as it stands there. The base has no `land_blocks()`.
- **From 511:** I kept its docstring edit, which says each check shows its `warning` on the line after its command (511 R7).
- **The rest of 511's `landing.py` changes merged cleanly:**
  - `warnings_by_check()`.
  - The `warning` field in `land_parts()`.
  - The warning line in the checks list.
  - The extra `checks` signal in `land_signals()`.

**Why I dropped `land_blocks()`**
The conflict's 511 side wrapped `land_shown()` around a new `land_blocks()` that returned a list. That split isn't in 511's own diff (`69a72409`) or in HEAD, and nothing else in the file uses it. The function body still ends with `return "\n\n".join(blocks)`, so the wrapper and the list return type would not match the body. I did not carry the split over.

**Noticed and left alone**
`382774c4` (the rebased 511 commit) differs from 511's own diff in `land_shown()`. Its parent already had `land_blocks()`, and `8a6794f92` ("The landing's question leads with what changed since the last one shown") is not an ancestor of HEAD. If that change is meant to land in this train, `land_shown()` needs a second look.

## Evidence

```
$ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)|land_blocks' plugins/factory/scripts/landing.py
$ uv run --group dev pytest -q -n 2 tests -k "landing or land_shown or land_signals or warning" -x
```
