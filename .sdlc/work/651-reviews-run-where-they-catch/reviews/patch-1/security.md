VERDICT: PASS

I found no Critical or High findings. Patch round 1 now does what D1 decided: a due patch round that touches a `[review] sensitive` path also gets the `security` reviewer, as long as the run's reviewer list includes it. The builder can't use the change itself to skip that review.

## Notes

**Who can control the new rule.** A patch round's code is written after the landing's yes, by the builder, so it is untrusted. The new rule rests on two inputs, and the builder can change neither:
- **Which paths are sensitive.** `sensitive_hit()` reads the patterns with `factory._sensitive(root, factory._base(root))`, which is the base branch's `[review] sensitive`. It matches them against `_patch_diff()`, a `diff-tree --no-renames` between the round's opening tree and the worktree now. With renames turned off, a sensitive file moved elsewhere still shows its old path, so a rename can't hide it from the match.
- **Who is on the reviewer list.** `with_security()` checks `cfg["reviewers"]`. Both `cmd_patch_verdicts` and the train loop get `cfg` from `factory.load_config()`, whose `_base_panel()` (569 D8) sets `reviewers` from the base branch's `factory.toml`. A change that removes `security` from its own `factory.toml` gets only a warning, and security still runs.

The sensitive-path result is now read once and passed on (`hit`). Before, `no_review_why()` and `patch_review_due()` could each read it separately; now they can't disagree on the same diff.

**The cases, one by one.**
- **A round you open:** it gets the roles that raised what it builds, or the full panel when none did, and then `with_security(..., bool(hit))`. Because `hit` makes the round due, security always joins a due sensitive round.
- **A train round building kept lines:** `train_round_reviewers()` plus `with_security`.
- **A train round that only fixes a red gate:** no review when it touches no sensitive path. On a sensitive path, `no_review_why()` now returns None and the new `red_only()` branch gives it `security` alone. The `check` step then waits for that reply before the round can be `done` (`missing` is computed from `roles`).
- **A round that changes no code:** still no review. Paths under the change folder are left out of the diff, so they can't trigger a review either.
- **If `security` isn't on the base reviewer list:** a red-only sensitive round is due but has no reviewers, so it is judged by the gate alone. That is what D1 says ("while the run's panel holds it"). The host chose that list, so this is not a hole.

**Low findings, recorded only:**
- NIT: plugins/factory/scripts/landing.py:1997: `PATCHED_SAID` and `PATCHED_KEPT_SAID` say a sensitive round is reviewed by "security" without the README's "while the run's panel holds it". On a base list without `security`, the landing question promises a review that won't run. Add "where the panel holds it" {docs S low}
- NIT: docs/REFERENCE.md:1873: same omission in the train paragraph ("and security on a `[review] sensitive` path") {docs S low}

**What's done well.** Splitting out `sensitive_hit()` and `red_only()` makes it clear which input drives each branch. `with_security()` is pure and keeps the reviewer order. The builder's report shows each of the three guards breaking its test.

**What I checked and ran.**
- The round's diff of `patch_round.py`, `landing.py`, the README and `docs/REFERENCE.md` against `28f47aef`.
- `load_config` and `_base_panel` (`factory.py`, lines 1015–1182), `_patch_diff`, and where `cmd_patch_verdicts` and `train.py:1470` get their `cfg`.
- D1 and D3 in `decisions.md`, and `build/patch-1.gate.md`: a round-scoped PASS, exit 0.
- Ran `pytest tests/test_patch_round.py -k "security_read or say_who_reviews"`: 2 passed.
