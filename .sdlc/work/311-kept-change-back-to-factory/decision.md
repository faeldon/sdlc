DECISION: READY

**Why**
All ten requirements have code and a test by the reviewers' account, all five round 3 reviews are `VERDICT: PASS`, and `./check.sh` passed on that build. Both changes kept in round 2 are fixed and tested: the amend that could have landed a staged file, and the untested guards on who counts as the person. The one departure from the spec, rewriting `Sdlc-Landed:` to `by=person`, is your own answer in D2, and `plan.md` explains it.

**Open items**
No CHANGE is unresolved. The remaining reviewer notes are nits.

**Decisions to confirm**
No blocking decision is open.
- SETTLED: D3: The approved spec's R2 defines "tried" as a kept round with its own ask after an earlier kept round. `_fix_tried()` follows that, and `test_a_fix_after_a_kept_round_counts_as_tried` pins it. In the restack case code round 1 described, any further fix still needs your `yes, with a change`.
- SETTLED: D4: Your own answer to D2 already decides this: "the rerun records Sdlc-Landed: by=person when its train is the person's". `_relanded_by_person()` does that, and the round 3 code, test, security and behaviour reviews checked its guards or its path.

**For the person at ship**
- Look first at `plugins/factory/scripts/landing.py`, `_relanded_by_person()`, which is on a sensitive path. It rewrites the `Sdlc-Landed:` line as you approved in D2.
- Its rule is wider than the kept case D2 asked about. Any change an earlier landing committed, then taken again by a train you began, is recorded `by=person`, including one the gate ejected. The README describes only the kept case (docs nit, rounds 2 and 3).
- The spec still says never to change `Sdlc-Landed:`. D2 overrides that line.
- The approved spec also covers the new `kept` signal kind and `land-check` field (R3, R4), and the `Fixed while landing` commit paragraph (R8).
- The spec's three person checks, which need paid agent sessions, have not been run. The behaviour reviewer drove the same path with test stand-ins.

- IMPACT: minor — a change the landing review kept can now go back to its builder at its next landing, with the kept lines offered as the fix.

**Undone items**
- UNDONE: If `_say_fixed()` fails, or the process dies, after `_amend_record()` has amended the fix in, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the `Fixed while landing` paragraph is never added (the code and test reviewers' nit, round 1). → seed: A retried land-fix commit still adds the Fixed while landing paragraph
- UNDONE: R6's second-conflict case pins the source line in `cmd_resolve()` rather than driving the stop (the code reviewer's nit, round 1); the existing conflict tests drive it. → dropped: the existing conflict tests already drive the stop, and this case only pins its wording
- UNDONE: pre-existing: plugins/factory/scripts/landing.py:1645: the only check on `--by person` for `train --begin` is that the skill passes it after the person's yes. `factory.by_refusal()` stops a process from falsely claiming to be autopilot, but nothing stops one from falsely claiming to be the person. Any same-user process can begin a `by=person` train. That already means it can write `Sdlc-Landed: by=person` on a new landing. This change also lets that train rewrite an earlier commit's `by=auto` (D2). This is the trust model the repo already states, so it is filed for later and not reworked here. → dropped: this is the stated trust model, which does not treat a same-user process as a boundary, so it is not a fault to fix
