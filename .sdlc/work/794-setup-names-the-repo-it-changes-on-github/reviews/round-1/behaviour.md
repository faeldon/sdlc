VERDICT: PASS

All 42 named tests pass, and the end-to-end path does what the spec says. I didn't run the whole suite. Round 1's gate record `build/round-1.gate.md` is PASS.

## Notes

All five checks in `checks.md` are expected to pass. I read them and ran none. The `grep -z` patterns allow a line break, so the re-wrapped prose still matches.

- **The clause uses the script's words:** I expect it to pass. `drafts.md` has `auto_merge.preview`, `allow-auto-merge --repo <repo>` and `turned on in <repo> with your yes`. "for the whole repo" is gone, because the preview text now lives in the script.
- **Auto-merge without a commit:** I expect it to pass. Step 5's bullet holds both required sentences.
- **Step 6 names the repo:** I expect it to pass. Step 6 says "whether auto-merge will work in `<repo>`", and "changed on GitHub in `<repo>` while the files stay uncommitted".
- **The docs name the repo:** I expect it to pass. `REFERENCE.md` and `CONTRIBUTING.md` carry the new wording, and `allow_auto_merge(timeout)` no longer appears in either.
- The R10 constraints hold: `SKILL.md` is still 150 lines, and the diff touches no `allowed-tools`.

There was nothing I couldn't run.

## Evidence

- **Tests:** I ran `uv run --group dev pytest tests/test_pull_request.py -q -k "auto_merge or setup or proposal" -n 2`. All 42 passed. They cover:
  - R1's `repo` in `proposal(None)`.
  - R2 and R3's `offer`, `preview` and `repo` in `pr_defaults`.
  - R4 to R6's refusals and the exact PATCH.
- **CLI, no `--repo`:** `sdlc.py allow-auto-merge` exits with an argparse error, "the following arguments are required: --repo".
- **CLI, malformed repo:** `sdlc.py allow-auto-merge --repo ../x` exits 1 with `why` "--repo '../x' isn't a repo on GitHub as owner/name: nothing was changed". The malformed-repo test asserts no `gh` call is made.
- **Code:**
  - `cmd_allow_auto_merge()` checks the repo's shape before any call.
  - It compares the given name with the tracker's `repo` case-insensitively, before the already-on check, and refuses a mismatch with both names and `AUTO_MERGE_WHERE`.
  - It writes only through `allow_auto_merge(repo, …)`, to `repos/<repo>`.
  - `_pr_defaults()` gives a null `offer`, `preview` and `repo` when the name can't be read, and its `do` says so.
