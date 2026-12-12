VERDICT: PASS

## Notes

**Trust boundaries.** The change touches only `.sdlc/round-tests.py` and its tests. That selector picks which tests this repo's own round gate runs, and no host ever receives it. It takes three inputs:

- `SDLC_CHANGED` and `SDLC_FORK`, which `factory.py gate` sets.
- The checkout's own `scripts/` and `tests/` files, read as text and parsed with `ast.parse`.
- `git` output.

None of these comes from outside the repo or from a model at run time. A builder session can edit `tests/`, but that is the same trust it already has over the code under test.

**STRIDE review:**
- **Tampering / elevation:** the new code never executes what it reads. There is no `eval`, `exec`, `compile` or import of the parsed files: `_stripped()` only calls `ast.dump`, and `copy.deepcopy` runs on AST nodes, not on objects from the files. No new subprocess call was added. The selector's only process is still `_git()`, an argv list with no `shell=True`. `SDLC_FORK` is still checked with `cat-file -e <fork>^{commit}` before any use (line 898), and that check predates this change.
- **Denial of service:** `_folders()` guards against cycles in name chasing with `seen`. `_glob_match()` recurses on `**`, which could grow badly on a pathological pattern. The patterns come only from this repo's own test files, though, and the worst outcome is a slow selection, which the gate's own timeout bounds. That is not an exploitable risk.
- **Repudiation / information disclosure:** the selector writes nothing and logs nothing beyond test paths. No secrets appear in the diff, the tests or the change folder.
- **Safety of the narrower gate (integrity):** a wrong selection could let a red build reach review. The landing gate still runs `./check.sh`, the whole suite, and this change doesn't touch it. Every rule still widens on doubt:
  - A file that won't parse returns True from `lists()`, `reads_doc()` and `reads_live_doc()`.
  - A pattern it can't read becomes `**/*`.
  - A live `__doc__`/`getdoc` reader turns off prose-only narrowing.
  - `.sdlc/round-tests.py` stays in `WIDEN`.

  So a miss costs a landing round, never `main`. That is a correctness question for the other passes, not a security finding.

**Dependencies:** none added. `copy` and `fnmatch` are both standard library.

**Destructive operations:** none. The new tests write only to a scratch `lib` file in their fixture repos (diff lines 150–165), and one test patches `subprocess.run` to refuse.

**What I checked:** I read the change's `intent.md` and `decisions.md` and the full diff of `.sdlc/round-tests.py`. I searched the test diff for subprocess, write, remove and eval calls, checked how `SDLC_FORK` and `SDLC_CHANGED` are validated, and read the gate record `build/round-1.gate.md`. Its Verdict is PASS, Scope round, Exit 0, Tree unchanged; the record doesn't give a test count. I ran nothing else.
