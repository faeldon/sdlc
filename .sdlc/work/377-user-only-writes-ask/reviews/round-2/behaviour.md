VERDICT: PASS

## Notes

- **End-to-end path:** I ran `guard.py` as the hook runs it, on a `new` step, with transcripts in the shape real sessions record.
  - It printed nothing after a typed `/sdlc:intent`, after a later reply opening with `/tmp`, and for the text form.
  - It denied after `/sdlc-factory:land`, after `/other:thing`, under `/sdlc:status`, and for a task notification quoting the tag.
  - A plain `ls` call printed nothing.
- **Real transcripts:** `active_skill()` recognised all 30 typed `sdlc` commands my replay matched in this machine's transcripts, with none missed.
- **Kept changes from round 1:** all are made.
  - `guard.py` strips the leading `<command-message>` block.
  - The text form now requires `<plugin>:<skill>`.
  - `tests/test_guard.py` has the three-tag shape, the `/tmp` reply, harness entries that begin with the command, and a harness `/other:thing` pass case. All 58 tests in that file pass.
- **`checks.md`, *User-only steps are documented* (read, not run):** I expect it to pass, as in round 1. The rework touched only `guard.py` and its tests, not the docs it reads.
- **Gate:** `build/round-2.gate.md` records a pass with `Scope: round` (`./round-check.sh`). I did not run the gate or the whole suite.
- **Not run:** spec Verification 1–6 need a live session with the person.
- **For the person, next to D2 (not a change):** an uncited replay of past sessions found headless sessions, started with a plain-words prompt in a real checkout, running `sdlc.py new` or `retro` with no typed skill. The guard would refuse these once loaded, as R4 words it. I did not check which tool or agent started them.

## Evidence

$ python3 -I /tmp/g377r2/e2e.py "$PWD"

$ PYTHONDONTWRITEBYTECODE=1 uv run --quiet --no-project --python 3.12 python -I /tmp/g377r2/replay.py "$PWD"

$ uv run --group dev pytest -q -n 1 tests/test_guard.py

$ echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | uv run --quiet --script scripts/guard.py

$ uv run --quiet --script scripts/sdlc.py drift
