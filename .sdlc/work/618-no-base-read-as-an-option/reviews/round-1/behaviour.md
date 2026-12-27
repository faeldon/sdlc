VERDICT: PASS

I found no failures. The change does what the intent's Outcome says. The one wrinkle is that `status` prints a doubled prefix, `git.base: git.base '…'`, which I've left as cosmetic.

## Notes
- **`checks.md`:** there isn't one for this Tier 1 change, so there was nothing to read.
- **Gate:** `build/round-1.gate.md` is PASS, with two attempts at `Scope: round`. I didn't re-run the gate.
- **Not run:** the new factory spike tests and the spike end-to-end path (`--begin`, resume, drop). I read the `_spike_state()` change and the three spike test names in the diff, and didn't run them. The gate's PASS is my only evidence they pass.
- **Cosmetic:** `status` prints `git.base: git.base '…'`, a doubled prefix. `config` prints it once. It stops nothing.

## Evidence
I ran the real `scripts/sdlc.py` against scratch git repos in temp directories.

- **Option-shaped base:** with `[git] base = "--output=<tmp>/pwn"`:
  - `config` reported `base: null` and `base_source: "refused: '--output=…' begins with '-', which git would read as an option"`.
  - `config` also warned: `git.base '--output=…' begins with '-'…; set [git] base … to a branch's name`.
  - `status` listed the same text as a `git.base` problem.
  - No `pwn` file appeared. The directory held only `.git` and `.sdlc`.
  - This is the "refused as a config problem" outcome. The value was not replaced by `main`, which matches the Open question's recommendation.
- **Invalid ref name:** `base = "ma in"` was refused with `git.base 'ma in' isn't a branch name git accepts (check-ref-format)…`.
- **Valid names:** `base = "main"` resolved to `main` with source `config`. An empty config resolved to `main` with source `detected`. Both work as before.
- **Callers:** the diff passes `base_source` into `trunk_refusal()` in `closing.py`, `retro.py`, `cmd_gate`, `unreleased`, `cmd_config` and `cli_status`, so each names `git.base` rather than "no base branch".
- **Spike:** `_spike_state()` now returns None unless `base` is a 40- or 64-character hex string. I read the code and the tests the diff adds: one for the state, one for resume, one for drop. As noted above, I didn't run them.
- **Docs:** `docs/REFERENCE.md` now says `base_source` can be `refused: <why>`.
- **Tests added:** `test_a_base_git_would_misread_is_refused` and `test_a_base_name_is_checked_once`, both in `tests/test_config_resolution.py`. The second covers the "at most once" constraint.
