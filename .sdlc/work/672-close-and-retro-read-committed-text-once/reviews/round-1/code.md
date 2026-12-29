VERDICT: PASS

I reviewed the diff in `closing.py`, `retro.py` and `sdlc.py` against R1–R19, and read the round-1 gate record, which shows PASS. I did not open every test body, and I ran no tests myself.

## Notes
- Done well: `_blobs` and `_batch` frame each blob by its header size, so a blob holding a header-shaped line is read correctly. Trees, specs holding a newline and index specs go through `_git`, so the `show` behaviour is kept. The memo key is one no `_git()` call makes, so `_git_class()` is untouched.
- Done well: `_tags_holding` falls back to `tag --contains` whenever a tag's commit or the change's commit isn't on the first-parent line, or is ambiguous. The position logic is exact on a first-parent line.
- Done well: `_walk` keeps `read=False` on today's argv. In `closing.py`, `_kept` falls back to a read by name when no verify has run. `_step_delete_branch` keeps its order and report keys.
- Checked: `_walk`'s NUL framing (9 fields per commit) is correct, and so is `_bodies`' pairing.
- NIT: `scripts/closing.py:1750`: `_read_by_name` is a one-use helper beside `_kept`, so fold it into `_kept` {refactor S low}
- NIT: `scripts/sdlc.py:1326`: `_batch` treats a non-zero git exit as None for every spec, which is indistinguishable from "missing" for a caller. This is the same as `_git()`'s contract, so it is fine, but one line in the docstring saying so would help {docs S low}
