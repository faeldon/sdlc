VERDICT: PASS

- PREEXISTING: tests/test_skills.py:896: `GIT_PUSH` only catches a push whose first argument to `_git` is a bare name (`\w+,`). A push written as `sdlc._git(c.main, "push", …)` or `_git(self.root, "push", …)` would get past the "only the named steps push" guard without a word. No current push is written that way, so nothing gets through today. The fix is to widen the first argument to `[\w.]+,` (or match any argument up to a top-level comma) and add a planted case written with an attribute argument. The builder found and noted this in `notes.md`. It is not this change's code.

## Notes

**Trust boundaries.** This change adds no new untrusted input and no new path for one. The moved code still handles the same inputs: the remote's refs and the pull request state GitHub reports (through the tracker's `propose()`/`proposal()`), a teammate's commits on the change branch (`_read_fixups()`, `_folded()`), and the `PROPOSALS` record in the git common dir. By STRIDE: spoofing and tampering of the remote state are covered by the leases and SHA comparisons as before. The gated, irreversible actions are unchanged: the forced push of the change's own branch, the unforced direct push to `refs/heads/<base>`, and the folding in of a teammate's commits behind a yes. All of that holds only if the move is exact, so that is what I checked.

**What I checked and ran:**
- **The move is exact.** I compared the syntax trees of every top-level definition in `HEAD:scripts/closing.py` with the new `closing.py` and `land_change.py`, taking off the `sdlc.closing.` and `sdlc.land_change.` prefixes first:
  - all 233 old names are in exactly one new file: 101 in `land_change.py`, 132 kept in `closing.py`, plus the `sdlc` binding in each;
  - none is lost, none is new, and every definition's tree is identical.
  - Comment text was outside this comparison; the build's own script claims that.
- **No stale names.** Neither module uses a bare name that only the other defines, so no moved function silently resolves to a missing or different name.
- **Pushes.** `land_change.py` has no git push of its own. `_push_direct()` reaches `sdlc.closing._push(...)` with the same refspec `f"{close}:refs/heads/{c.trunk}"`, and `_propose()` reaches `sdlc.closing._push_change(...)`. The callers of `_push()` across the scripts are the same set as before.
- **The push guard covers the new file.**
  - `CORE_SOURCES` includes `land_change.py`.
  - The `_callers_of` pattern `(?<!\w)_push_change\(` matches the `sdlc.closing.` form.
  - Planted faults in `land_change.py` (a third push, another caller of the forced push) are added to `test_the_push_guard_reaches_the_landing_modules`.
  - I ran the push-guard and module tests by name: 26 passed.
- **Guards keyed to a list of files.** Each list that names `land_record.py` now also names `land_change.py`, so none goes quiet:
  - `[review] sensitive` in `.sdlc/config.toml`;
  - `test_factory_depth`'s modules;
  - `test_windows`' `SCRIPTS` and module list;
  - `test_modules`' `LANDING_WAYS`, `SDLC_BOUND`, `PAIRS`, the live-binding and load-time tests, and the git env overrides;
  - `CORE_SOURCES`.
  
  The remaining references to `land_record` alone are calls to that module itself, not lists of files.
- **Test stand-ins.** The ones that patched moved names now point at `land_change`. `monkeypatch.setattr` fails on a missing attribute, and no name is defined in both files, so a stand-in left pointing at the old place would fail rather than silently miss.
- **Gate.** `build/round-1.gate.md` passed (`./check.sh --round --remote`, Scope: round, exit 0). I didn't rerun it.

**Done well:** the change stays a pure move, with each oddity filed rather than fixed. Every guard keyed to a file list takes the new file in this change. Each guard that names the new file also has a planted fault showing it fails.
