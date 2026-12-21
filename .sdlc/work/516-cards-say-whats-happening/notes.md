# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Seen on the way

- [x] `landing.py`'s `CLOSE_KEYS` (the keys whose change a landing flags as a `commands` signal) → seed: 2026-12-22-4
  doesn't name `land_deploy_handover`. It decides no command a close runs, only how one exit
  reads, so the spec left it out; but a change that sets it in a batch changes how a later
  change's deploy reads in the same train. Worth a look whether it should be a signal too.
- [x] `status`'s Landing line for a put-back change still says `→ /sdlc-factory:land NNN` while a → seed: 2026-12-22-5
  patch round runs on it; R16 fixed the board's next step alone. `status` builds that line in
  `_close_line()`, apart from `board.next_action()`.
