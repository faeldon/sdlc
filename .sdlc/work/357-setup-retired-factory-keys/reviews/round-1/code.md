I've checked every requirement against the diff and confirmed one Windows line-ending problem in a scratch repo, and I'm writing up the review now.

VERDICT: CHANGES

- CHANGE: [correctness] scripts/sdlc.py:11407: `_factory_removed()` compares the `git show` blob byte for byte with the working file. With `core.autocrlf=true`, the Git for Windows default, the blob is LF and the checkout is CRLF, so an exact removal never matches. `drift` then reports no entry because the working file lacks the key, and `setup_uncommitted()` leaves `.sdlc/factory.toml` out. Setup can call the repo complete while the removal is never committed, and the factory goes on reading `gate_jobs` from the base branch (R7). Fix: normalize `\r\n` to `\n` on both sides for this comparison only, leaving `proposed` byte for byte. Add a case to `test_a_removed_factory_key_waits_only_for_its_commit` with an LF blob and a CRLF working file under `core.autocrlf=true`.

## Notes

- NIT: scripts/sdlc.py:11457: `proposed` comes from the line scan alone, so a `gate_jobs =` line inside an earlier multi-line string would be the one removed; offer `proposed` only when it parses to the old data less that key {robustness S low}
- NIT: scripts/sdlc.py:11460: a `factory.toml` deleted but not yet committed on the base branch reads as "not on the base branch", so the entry stays and its `fix` says to run setup from the main checkout; treat a missing working file on the base branch as not setting the key {robustness S low}

**What's done well:** detection reads only the base branch's committed file, and the tests cover both directions of that: a change's file neither invents nor hides a key. The two `key_line()` copies and key lists are pinned by tests.

**Requirements:** R1–R10 each have code and a test. R7's test covers only matching line endings, which is why the problem above got through.

**Tests and commands run:**
- I ran no tests. `build/round-1.gate.md` records PASS for `./round-check.sh` (round scope, so not the whole suite).
- I read the diff with `git diff` and `git status`.
- In a throwaway `mktemp` repo with `core.autocrlf=true`, I committed a CRLF file and compared `git show HEAD:f` with the working file. The blob was LF and the working file CRLF.
