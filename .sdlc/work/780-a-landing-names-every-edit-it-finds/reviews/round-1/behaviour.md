VERDICT: PASS

No `checks.md` exists for this change, so there were no acceptance checks to read.

## Notes
- The spec names no single command path. I ran the one a person would run (`factory.py agent --task resolve`) and then the tests that exercise each outcome.
- I left the whole suite alone. `round-1.gate.md` records `GATE: PASS` for `./check.sh --round --remote`, with `Scope: round`.
- I did not exercise the bug-note path (`fixes_unknown` in the loop's final JSON) end to end. It rests on the named tests only.

## Evidence
- `factory.py agent 780 --task resolve` is refused: argparse reports `invalid choice: 'resolve'` and lists the remaining tasks, with `train-resolve` still among them. `prompts/resolve.md` and its two prompt fixtures are deleted in the diff.
- I ran the nine tests the change added, plus one existing test the `-k` filter also matched: 10 passed. They cover:
  - the put-back edit that no patch round made, named staged or not, in `land-check` and the landing signals;
  - the train's first step and its amend refusing the same edit;
  - a patch round's opening naming such a path;
  - the bug close couldn't read, named when proposed and when finished, and in the loop's end report;
  - the land skill saying it in its report;
  - the CRLF test.
- Nit 2026-12-31-32 (line endings): `_hashes_at()` now reads blobs with `cat-file --filters`, so it hashes them as a checkout writes them, without changing what a snapshot holds. Its test builds a repo whose `.gitattributes` sets `eol=crlf`, and a reviewed patch round clears its paths there.
