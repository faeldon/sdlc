VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1453-1454: it says the board's Seeds button counts each ready idea, bug and open nit "that no open change builds". A shipped change that hasn't closed now holds its seeds and nits too, and `next_up.startable` leaves them out (`board.py`'s `register()` passes `a["holding"]`). Edit it to "that no change holds, whether open or shipped and not yet closed".

## Notes
- NIT: docs/REFERENCE.md:1106: "taken by an open change, it can be opened" leaves out a shipped, unclosed one, which now counts the same way, with its number on `depends_on:` (D1's default) {docs S low}
- NIT: docs/REFERENCE.md:1129-1130: `building` and `taken_by` are described as naming "the open change", but `_open_claims()` and `_nit_claims()` also name a shipped one. That was true before this diff, and the new sentence at 1125-1127 now sits right above it {docs S low}

**Done well:** the new sentences in `docs/REFERENCE.md` (1125-1127) and `guide/process.md` (64-65) state the rule where a reader looks for it, including that a dropped change holds nothing. The `next_up()`, `register()` and `analyze()` docstrings and comments match the code.

**Read:**
- The diff outside `.sdlc/work/`, `intent.md` (part of its middle was cut off in the output), `decisions.md`, and the gate record (PASS).
- `docs/REFERENCE.md` around lines 1010-1181 and 1444-1479.
- `_open_claims()`, `_nit_claims()`, `cmd_bugs()` and `_nits_report()` in `scripts/sdlc.py`.
- I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for wording about what holds a seed, but did not read them end to end. Nothing else there is made false by this diff.

**Commands:** `git status`, `git diff` and `grep`. A few calls were refused with exit 75 because the machine's slots were short. I got what they would have shown through later calls and file reads, so the verdict doesn't depend on anything that didn't run.
