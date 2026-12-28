VERDICT: PASS

## Notes

I found no Critical or High findings. This change only bumps two pinned actions, adds `prune-cache: true`, and adds one test. It adds no new input, secret, permission or step that runs code.

**Trust boundaries.** The only untrusted code here is the two third-party actions. They run with a `contents: read` token in `check.yml`. In `gate.yml` they run with no secret, and the dispatch inputs reach the steps only through `env:`.
- **Tampering (the main risk):** a pin that isn't really the upstream release would run someone else's code with the repo's token. I checked both pins against upstream with `git ls-remote`:
  - `actions/checkout` `refs/tags/v7.0.1` (and `v7`) → `3d3c42e5aac5ba805825da76410c181273ba90b1`, which matches.
  - `astral-sh/setup-uv` `refs/tags/v10.4.2` → `36300bab3f61b84e19f32b6bd26b7897f3c7e951`, which matches.
  - Both are lightweight tags with no annotated tag object in between, so the SHA is the commit itself.
- **Information disclosure:** `persist-credentials: false` stays on `gate.yml`'s checkout. `permissions: contents: read` is unchanged in both files.
- **Elevation of privilege:** no new `run:` line uses `${{ inputs.* }}` directly. `gate.yml`'s inputs are still passed only through the environment.
- **Spoofing, Repudiation, Denial of service:** not reached by this diff. `prune-cache: true` makes the saved uv cache smaller, so it lowers both the storage cost and the surface for cache-based attacks.

**The new test.** `split_pins` in `tests/test_ci.py` runs the same `USES` and `QUOTED` matching that `unpinned()` uses, and skips local `./` actions. It turns the "same commit as `check.yml`" rule in `gate.yml`'s comment into a check. That makes it harder for a future Dependabot bump to update one workflow and leave the other on an old, possibly vulnerable pin, which is what #223 did. I confirmed both pre-bump SHAs are gone from the tree: `11d5960a…` survives only as test data in the existing `test_the_check_refuses_a_tag_or_branch_pin`, and `d0cc045d…` is nowhere.

**Low, not this change's to fix.** `check.yml`'s two checkout steps don't set `persist-credentials: false`. The token they leave behind can only read and expires when the job ends, and no step there pushes, so the exposure is small. Setting it there would match `gate.yml`. Worth considering for a later change.

**Downstream.** Until someone copies the new `gate.yml` to the mirror's main, the remote round gate will fall back to the local gate, as the intent says. That is an availability cost, not a security one.

**What I checked and ran.** I read `intent.md` (this Tier 1 change has no `spec.md`), the diff, `build/round-1.gate.md` (`./check.sh`, exit 0, PASS), both workflows and `dependabot.yml`. I ran `git ls-remote` against both upstream repositories and searched the tree for the old SHAs. I didn't run the gate.
