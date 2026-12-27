VERDICT: PASS

## Notes

This change crosses no new trust boundary, and I found nothing at Critical or High severity.

**What the change touches**
- `_patched_line()` in `plugins/factory/scripts/landing.py`: when a patch round's ask record has no answers, kept lines or directions, the landed commit's `Patched (patch-<k>):` paragraph now names what opened the round instead of `the person's words`.
- `tests/test_machine.py`: the stopped call's pipeline changes from `echo a | false` to `true | false`.
- A new test in `tests/test_land.py`.

**Can the new text inject anything into a commit message?** The only new values that reach the message are `ask["cause"]` and `ask["gate"]`, both read by `read_patch_ask()` in `factory.py`:
- **Values are narrowly matched.** `PATCH_CAUSE_RE` (`run_records.py:1175`) accepts only `gate` or `review`. `PATCH_GATE_RE` (`:1176`) is `(\S+) attempt (\d+)`, so the gate file has no spaces or newlines, and the attempt is cast to `int`. The parser reads line by line and returns `None` on any line it doesn't recognise.
- **No forged trailer can get in.** Nothing in the new paragraph can contain a newline, so it can't add a fake `Sdlc-Landed:` or other `Sdlc-*` trailer, or break `_landed_message`'s layout.
- **The records are trusted.** The caller reads asks through `factory.patch_asks()`, which keeps only records the records ledger vouches for. These are factory-written files, not agent output.
- **No exposure.** The paragraph holds a repo-relative record path and a number, so no secret or personal data enters history. It removes a wrong attribution rather than adding data.

**Smaller points**
- **Unknown cause:** the `else` branch formats any other cause as `the landing's {cause}`. Today that can only be `review`, because the regex allows nothing else. If no cause is recorded it says `no recorded cause`.
- **The test fix:** `set -e; true | false` runs no untrusted input and runs only in the test. It removes the broken-pipe race without loosening what the assertion checks.

**What I checked**
- Read the diff and `intent.md`.
- Read the gate record `build/round-1.gate.md`: round scope, PASS on attempts 1 and 2, exit 0.
- Read `read_patch_ask()`, the `PATCH_*_RE` patterns, and the caller around `landing.py:2670`.
- I ran no tests.
