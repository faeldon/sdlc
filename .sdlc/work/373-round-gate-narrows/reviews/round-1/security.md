VERDICT: PASS

## Notes

I found no Critical or High issues. This change only affects how this repo's own round check picks tests; nothing a host receives changes.

**Trust boundaries and STRIDE**
- **Inputs.** There are two:
  - `.sdlc/round-corpus.py` reads this repo's git history: `Close` subjects, gate records and landed diffs.
  - `.sdlc/round-tests.py` reads the checkout's file texts and the round's diff.

  Both are repo content that a builder or the person already controls, so neither is a new untrusted source.
- **Tampering and elevation.** Neither script uses a shell. `round-corpus.py` runs git as an argv list. History values reach it only as git arguments:
  - The slug matches `\S+` and only builds a pathspec, which follows `--`.
  - `git show {landed}:{path}` takes `path` from `git diff --name-only`.

  No input reaches `eval` or `exec`. `ast.parse(..., mode="eval")` in the tests parses text but never evaluates it.
- **The cache.** The new caches are in-memory `functools.lru_cache` entries keyed on text (R12/R13). Nothing is written to disk and nothing is pickled, so another build on this machine can't poison them or deserialize anything from them.
- **Denial of service.** The caches have size limits (`TEXT_CACHE = 1024`, `WHOLE_CACHE = 16`, `NODE_CACHE = 65536`) and only last for one process.
- **Repudiation and gate integrity.** A narrower round pick can let a round go green that the full suite would catch. It can't land anything: the landing still runs the full `./check.sh` (intent's Constraints), so the control is not weakened. The person's direction R1 ("fix the fixture rule in 373 itself") is in `kind()`:
  - Python under a folder in `tests/` still widens to everything.
  - Any other file there becomes `text`, which is matched against the files that read it.

  This only narrows the round's pick, and the landing gate still covers it.
- **Information disclosure.** `.sdlc/round-corpus.json` holds only change numbers, definition names and test paths. A grep for home paths, `.local`, tokens and secrets found nothing, and the corpus names no host.

**Dependencies.** None were added. `round-corpus.py` declares `dependencies = []` and is added to `tests/test_windows.py`'s `SCRIPTS`, so the Windows rules cover it.

**What I checked.** I read `intent.md`, `decisions.md`, `build/round-1.directed.md` and `build/round-1.gate.md` (PASS, `Scope: round`), the whole of `.sdlc/round-corpus.py`, and scanned the diffs of `.sdlc/round-tests.py`, `tests/test_round_tests.py` and `tests/test_windows.py`:
- for subprocess, eval/exec, pickle, file writes, caches and environment use
- for the `kind()` fixture rule.

I didn't run the gate or any tests.

**Done well.** The corpus script runs only git and writes nothing; the test monkeypatches `subprocess.run` to check this. The cache is keyed on exact text rather than paths or mtimes, so a scratch repo that changed between calls can't be served a stale graph.
