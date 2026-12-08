# Notes

- [x] If `_say_fixed()` fails, or the process dies, after `_amend_record()` has amended the fix → seed: 2026-12-08-31
  in, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the
  `Fixed while landing` paragraph is never added (the code and test reviewers' nit, round 1).
- [x] R6's second-conflict case pins the source line in `cmd_resolve()` rather than driving the → dropped: the existing conflict tests already drive the stop, and this case only pins its wording
  stop (the code reviewer's nit, round 1); the existing conflict tests drive it.

- [x] pre-existing: plugins/factory/scripts/landing.py:1645: the only check on `--by person` for `train --begin` is that the skill passes it after the person's yes. `factory.by_refusal()` stops a process from falsely claiming to be autopilot, but nothing stops one from falsely claiming to be the person. Any same-user process can begin a `by=person` train. That already means it can write `Sdlc-Landed: by=person` on a new landing. This change also lets that train rewrite an earlier commit's `by=auto` (D2). This is the trust model the repo already states, so it is filed for later and not reworked here. → dropped: this is the stated trust model, which does not treat a same-user process as a boundary, so it is not a fault to fix
