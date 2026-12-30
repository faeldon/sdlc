Quick update: my own syntax-tree comparison of the old `closing.py` against the three new files found no differences, and I've checked that the push guard now covers both new modules. Writing the review now.

VERDICT: PASS

## Notes

**Trust boundaries and STRIDE.** This change adds no new entry point for untrusted data. The data that crosses a boundary is still the tracker's reading of a pull request, the remote's refs, the base branch's config, and `--approved` keys from the skill. That code was moved, not changed. What carries risk is how it moved:

- **Tampering (the move could change behaviour).** I checked this myself rather than relying on the builder's `/tmp/b690/prove.py`. I parsed `HEAD:scripts/closing.py` and the new `closing.py`, `land_release.py` and `land_record.py`. Every one of the 310 top-level names in the old file is in exactly one new file. With the `sdlc.closing.`, `sdlc.land_release.` and `sdlc.land_record.` prefixes removed, every syntax tree matches the old one. No new top-level names were added. Result: `faults [] extra []`.
- **Elevation (a push escaping its guard).** The core's two pushes, `_push()` and `_push_change()`, and the lease that refuses the base branch, stay in `closing.py` and are unchanged. The new modules reach them only as `sdlc.closing._push_change(...)` and `sdlc.closing._push(...)`:
  - `land_release.py` lines 299, 604 and 618.
  - `land_record.py` lines 649 and 798.

  These are the same calls as before, with the prefix added. `CORE_SOURCES` in `tests/test_skills.py` now reads both files. `test_the_push_guard_reaches_the_landing_modules` plants a third push, or another caller of the forced push, in each file and expects the guard to fail. So the push rule can't go quiet because code now lives in a file the guard didn't read. Lines 640 and 847 are text that suggests a `git push` command to the person, not calls.
- **Repudiation and secrets.** No logging, error text or files hold anything new. The state files (`PROPOSALS`, `RECORDS`, `RELEASE_RECORD`, `PROPOSED_REF`) and their formats are unchanged, so proposals from before this change are still read the same way.
- **Weaker review.** `.sdlc/config.toml`'s `[review] sensitive` names both new files, so moving code out of `closing.py` doesn't lighten its review. The builder showed `test_the_landing_code_is_reviewed_in_depth` going red when one of them was removed from the list.
- **A shared lock split in two.** The new modules don't load `closing.py` again. They reach `_main_lock` through `sdlc.closing`, so it stays one module's state. `sdlc.py`'s `_load_land_release()` and `_load_land_record()` load from `PLUGIN_DIR / "scripts"`, the same fixed plugin path `_load_closing()` uses, with no host-controlled path.
- **A wrong name failing at runtime.** A misspelled `sdlc.closing.<name>` would raise `AttributeError`, which stops the run rather than skipping a check. The new `test_every_name_read_through_a_core_module_exists` turns that into a gate failure.

**Dependencies.** None added. The new modules import only the standard library.

**Destructive operations.** These are unchanged: a forced push with a lease naming the expected commit, only to `sdlc-release` or a branch matching `RECORD_BRANCH_RE`, and deleting a branch only under the conditions moved verbatim.

**What I checked and ran:**
- Read `intent.md`, `decisions.md` (D1 is about doc pointers and raises no security question), `notes.md`, `build/round-1.gate.md` (GATE: PASS, `Scope: round`) and `build/round-1.md`.
- Read the diffs of `sdlc.py`, `retro.py`, `.sdlc/config.toml` and `tests/test_skills.py`, and the module docstrings.
- Ran the syntax-tree comparison above, read-only from stdin.
- Ran `grep` for push calls in both new modules.

I did not run the gate.
