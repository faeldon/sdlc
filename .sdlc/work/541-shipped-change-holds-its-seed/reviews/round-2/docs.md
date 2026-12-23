VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1106: "taken by an open change, it can be opened" leaves out a shipped, unclosed one, which now counts the same way, with its number on `depends_on:` (D1's default) {docs S low}
- NIT: docs/REFERENCE.md:1129-1130: `building` and `taken_by` are described as naming "the open change", but `_open_claims()` and `_nit_claims()` also name a shipped one. That was true before this diff, and the new sentence at 1125-1127 now sits right above it {docs S low}

**Kept change:** done. `docs/REFERENCE.md:1453-1455` now says "that no change holds, whether open or shipped and not yet closed". This matches `board.py`'s `register()`, which passes `a["holding"]` (every change that isn't dropped) to `next_up()`.

**Done well:** the new sentence at 1125-1127 says in one place that a shipped change holds its seeds and nits until close, and that a dropped change holds none.

**Read:**
- The diff of `docs/REFERENCE.md`, `guide/process.md`, `scripts/board.py` and `scripts/sdlc.py`.
- `docs/REFERENCE.md` lines 1100-1132 and the Board paragraph in the diff.
- `_open_claims()` and `_nit_claims()` in `scripts/sdlc.py`.
- The change's `decisions.md`.

**Commands:** `git status`, `git diff` and `grep`. One `sed` call exited 75 because the machine's slots stayed short, so I read those lines of `scripts/sdlc.py` with `Read` instead. Nothing in the verdict depends on a command that didn't run.
