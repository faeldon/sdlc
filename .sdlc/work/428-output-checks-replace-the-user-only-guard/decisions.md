# Decisions

- [x] D1 (builder round 1, blocking): Run `sdlc.py record` from this change's worktree so `.sdlc/setup.json` matches the edited `guide/process.md`? The installed user-only guard refuses it from my session. Recommend you run `uv run --quiet --script scripts/sdlc.py record` yourself in the worktree, then resume. → decided: you run `record` in the worktree
  - OPTION: you run `record` in the worktree — the gate goes green with the record made the right way; it needs one command from you
  - OPTION: I write `setup.json`'s hash by hand — no wait; it gets around the guard's refusal and skips `record`'s own logic
  - OPTION: land as it is and record later — nothing to do now; the gate stays red on `test_this_repos_setup_record_is_current`
  - WHY: the guard refuses only my run, not yours, and the spec's contract says a change that edits `guide/` reruns `record`
- [x] D2 (builder round 1, default): Count `/sdlc:drop` as opening the close stage in `BY_HAND_OPENERS`? Going ahead with yes unless told otherwise. → settled by the approver: `skills/drop/SKILL.md` runs `sdlc.py close <NNN>` to record a drop. `scripts/metrics.py` therefore lists `sdlc:drop` as an opener of the close stage, with a comment saying why. A drop run through its own skill isn't a stage run by hand. This only affects how `Sdlc-ByHand` counts. It adds no stage or event kind and changes no published interface. The code reviewer saw it and raised no CHANGE.
  - OPTION: yes — `/sdlc:drop` runs `sdlc.py close` to record a drop, so a drop isn't counted as by hand; the list goes beyond R13's
  - OPTION: no, R13's list as written — matches the spec exactly; every drop is counted as a by-hand close
  - WHY: a drop run through its own skill isn't a stage run by hand
