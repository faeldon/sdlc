I fixed both kept changes and the nit, and the full `check` passed with no edit after it (remote gate run 52044558553).

**What I did about each kept change**

- **code, `git.base` in readiness:** `readiness` now marks `git.base` missing and required only when the base is null, either `unset` or `refused: <why>`, which are the cases setup's Step 2 asks about.
  - A base that is set but absent in this clone is now `ok`, not required, and says why it can't be used. So `complete` still holds where setup has nothing to ask.
  - New test: a `[git] base` set to a branch the clone lacks is `ok`, not required, and the repo is complete.
  - New test: a repo with no commits shows `git.base` missing while the base is unset (setup asks), then `ok` and complete once `[git] base = "main"` is written.
  - Both new tests failed against the round-1 code, which marked the item missing in both cases. The existing refused-base and no-`main` test still passes.
- **docs, CONTRIBUTING.md wrap:** I rewrapped the `land_facts` bullet to 100 columns. "A `base` the host doesn't have yet…" starts its own line, and "`pr-check --setup`" stays together on one line.
- **security nit, comparing verdict reasons:** I agree with it: a reason with a doubled space would never match its own posted comment, so a rerun would post it again. The check now compares the reason by words on both sides.
  - New test: a reason with a doubled space and a tab, whose post landed before the run stopped. Before the fix the rerun posted it a second time (2 comments, not 1); now it is on the issue once.

**Named runs:** `test_readiness.py` 41 passed; the 7 posting tests in `test_register_github.py` passed; ruff is clean and formatted.

The full check again warned that the gate mirror's GitHub Actions budget runs out around 2026-12-28. Raising it by about $55 would last until the month resets on 2027-01-01.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_readiness.py
$ uv run --group dev pytest -q tests/test_register_github.py -k "older or stopped or spaced"
$ uv run --group dev ruff check scripts tests
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 621
```
