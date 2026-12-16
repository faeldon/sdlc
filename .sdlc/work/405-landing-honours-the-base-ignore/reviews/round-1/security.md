I've finished reading the change. It holds up, so I'm writing the verdict now.

VERDICT: PASS

## Notes

**Trust boundaries.** Two inputs are untrusted:
- **The change's worktree:** the untracked paths git reports in it.
- **The branch's own `.gitignore` files.**

The trusted ones are the base branch's name and the files committed on it. `factory._base()` reads the name from the main checkout's `.sdlc/config.toml`, never from the change's worktree (367). The question is whether a change can get a file of its own left out of the checks, or staged, when it shouldn't be.

**STRIDE:**
- **Tampering / elevation:** `_base_ignored()` takes its rules only from `refs/heads/<base>`, by `git ls-tree` and `git show`. It writes them into a fresh `TemporaryDirectory` and runs `git check-ignore --no-index` there, with that directory as the work tree. The worktree's `.gitignore` files are never read, so a change can't widen its own exemption, as the intent requires. The paths written into the scratch directory come from the base's own tree, which is trusted, and git trees can't hold `..` entries anyway.
- **Repudiation / information disclosure:** nothing new is logged or published.
- **Denial of service:** every failure (no base, an `ls-tree` or `show` that fails, a `check-ignore` exit other than 0 or 1, an `OSError`) returns an empty set. The checks then refuse exactly as before, so a failure blocks rather than lets a file through.
- **Integrity of what lands:**
  - Only untracked (`??`) entries can be left out. A tracked edit under an ignored path is still a stray at `_amend_record()`, and the test pins this.
  - The amend still stages only `rel` and `also`.
  - `_ship_args()` passes base-ignored paths as `--leave=<path>`, joined to the flag so a name starting with `-` can't be read as an option.
  - Nothing is deleted.
  - `_status_entries()` uses `--untracked-files=all`, so each file is judged on its own path, never as a collapsed directory that could hide a non-ignored file.
- **`GIT_DIR` override:** `check-ignore` runs against the repo's own git dir, with `--no-index` and no hooks. It reads only the repo's config, `info/exclude` and `core.excludesFile`, the same trust as any git call the landing already makes. The override goes through `_git_run()` on top of `git_env()`, and `tests/test_modules.py` registers it in `GIT_OVERRIDES` and `GIT_PASSED`.
- **Memo change in `factory.py`:** `ls-tree` now counts as kept and `check-ignore` as passed. Both are classified correctly: `ls-tree` depends on refs and objects alone, and `check-ignore` reads the working tree.

**Medium / Low:**
- Low (correctness, not security): `_untracked_outside()` now drops base-ignored paths for `land-fix` too. A file the builder makes at landing under a path the base ignores will quietly never land. That matches the intent ("can never land"), but a fix that depends on such a file would only be caught by review. No action is needed.
- D1, already in `decisions.md`, covers the unreviewed-change signal (`land_unreviewed()`). It is a finding about the auto-vs-person landing, not a security risk. Base-ignored output costs an `auto` landing, so it errs towards asking the person, which is the safe direction.

**Done well:** rules are read from the base's committed tree alone, failures make the checks refuse as before, tracked edits always count, nothing is cleaned or deleted, and every git call goes through `_git_run()`.

**What I checked:**
- Read the intent, the plan and `decisions.md`.
- Read the full diff of `landing.py`, `factory.py`, `SKILL.md` and `tests/test_modules.py`.
- Read `_status_entries()`, `_amend_record()`'s staging, `_git_run()` and how `factory._base()` resolves the base.
- Read how `sdlc.py ship` handles `--leave`.
- Read the gate record `build/round-1.gate.md`: `./check.sh` passed, exit 0.

I didn't run any tests myself.
