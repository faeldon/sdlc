VERDICT: PASS

The change kept from round 1 is done.

## Notes

**The kept change.** `tests/remote_gate.py:331-335` now asks `gh api repos/{mirror} --jq .private`, once the mirror is read and before `gate_id()`, `scratch_commit()`, `sweep()` and `push()`. Anything but exactly `true` raises `Fallback`: a failed call, an empty answer, or `false`. So a typo, a mirror later made public, the public `origin`, or a builder setting `git config gate.mirror` all fall back to the local gate with nothing pushed or dispatched. The mirror name is checked against `MIRROR_SHAPE` before it goes into the `gh api` path, so the value from `git config` can't be used for injection there. The refusal message doesn't name the mirror, which keeps the redaction rule.

**The test.** `test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed` runs three cases: `public`, `unknown` and `unreadable`. Each one asserts exit 75, no push to the bare mirror or to `origin`, no dispatch, the exact `--jq .private` question, and no mention of the mirror in the output. The stand-in `gh` sends that call to its own `private` key, and the other tests' plans answer `true` by default. I ran it in the foreground with xdist off: 3 passed. The first try exited 75 because the machine had no free slots; the retry ran.

**The docs.** Step 3 of *The round gate off this machine* in `docs/CONTRIBUTING.md` now says the mirror must be private, why, and that the gate checks first and falls back otherwise. The fallback list names the case too, and the helper's docstring says it.

**Gate.** The record `build/round-2.gate.md` is `GATE: PASS`, `Scope: round`. I didn't run the gate myself.

**Low findings, not blocking:**
- The privacy question and the push could reach different hosts. `gh api` sends `repos/<mirror>` to `GH_HOST` when it is set, but the push always goes to `https://github.com/<mirror>.git`. If the person's shell exports `GH_HOST` for a GitHub Enterprise host where a repo of that name is private, the check passes while the push reaches github.com. This needs an unusual setup the person made themselves, so it is Low. Fix: pass `--hostname github.com` to the privacy call (and the other `gh api` calls), or drop `GH_HOST` from `self.env`.
- There is a short gap between the privacy check and the push: a mirror made public in those seconds still gets the push. Nothing in the helper can close that gap, and it is negligible.

- NIT: tests/remote_gate.py:377: Telling a missing workflow from another `gh api` failure by searching stderr for "404" or "Not Found" depends on `gh`'s wording. Either branch falls back, so only the message is at stake {robustness S low}
- NIT: tests/remote_gate.py:333: The privacy check goes to `GH_HOST` when it is set, but the push always goes to github.com. Pin the call with `--hostname github.com` so the check and the push name the same host {robustness S med}

The nit from round 1 still holds; it has moved to line 383. The check refuses unless the answer is exactly `true`, and an unreadable mirror counts as not private, which is the right default.
