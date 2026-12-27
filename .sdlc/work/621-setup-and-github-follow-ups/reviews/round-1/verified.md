- KEPT: code: C1: scripts/sdlc.py:15616: `git.base` is required and missing for any `trunk_refusal()`, including a set base branch that doesn't exist locally. Step 2 of setup asks only on `unset` or `refused`, so `complete` stays false with nothing setup can fix.
- KEPT: docs: C2: docs/CONTRIBUTING.md:609: the `land_facts` bullet has a 174-column line, over the 100-column wrap the surrounding lines keep.

## Notes
- I ran nothing. I read `cmd_readiness()`, `trunk_refusal()`, the diff and the added tests.
- C1: `trunk_refusal()` also returns a refusal for a set base whose branch is absent (`doesn't exist here`) and for a repo with no commits. The new test covers only a refused base (`-trunk`) and a missing detected base (`main` renamed to `trunk`). It has no case for a configured but nonexistent base, or for a repo with no commits.
- C1: I read `skills/setup/drafts.md` only through the added test's description of Step 2. I didn't open the file.
- C2: the file has many other long lines, such as 49 and 79–83. Only the lines this edit touched need re-wrapping.
