# Decisions

- [x] D1 (builder round 1, default): Refuse an in-process call on an open `factory._GIT_MEMO` only for loop steps, not for `_sdlc`? Going ahead with steps only unless told otherwise. → settled by the approver: the code settles it: `cmd_land()` opens `git_memo()` (`landing.py:1746`) and calls `_sdlc` inside it, so refusing there would refuse every `land` step; the real `_sdlc` empties the memo (`factory.py:7669`), as the stand-in does (`tests/in_process.py:191`), and `plan.md` records the departure from R5.
  - OPTION: steps only — landings work; the `_sdlc` stand-in empties the memo as the real one does, and a `sdlc.py` child never shares the factory's memo anyway
  - OPTION: both, as R5 reads — every `land` step is refused, since `cmd_land()` calls `_sdlc` inside its own memo
  - WHY: the memo is the factory's, and only a `factory.py` step run in-process could share it
- [x] D2 (builder round 1, default): Exempt from R5's cache list, each with a reason, the bindings in every bound module (`factory`, `sdlc`) and `RETIRED_KEYS`? Going ahead with that unless told otherwise. → settled by the approver: the code settles it: the extra names are the `factory = None` and `sdlc = None` bindings in the bound modules, and `RETIRED_KEYS` (`scripts/sdlc.py:11043`), an empty table that is only read, so none is a cache to reset.
  - OPTION: exempt them — the scan finds them; each is a binding or a constant no code writes
  - OPTION: only the spec's six names — the code-scan test fails on names that aren't caches
  - WHY: the spec's list named two bindings as examples; the scan finds eight more and one constant
- [ ] D3 (approver round 2, look): `.sdlc/work/349-train-tests-in-process/checks.md`: R10 check — it diffs from `main`'s tip on a train-stacked commit, so an earlier change's edit under `scripts/` or `plugins/` fails it; remove the section or give it this change's own base before landing.
- [ ] D4 (approver round 2, look): reconsider the approach — Remove the R10 section from `checks.md` instead of building another round: it limits what this build could touch, not a behaviour a later revert would break, and both rounds' reviewers already found R10 met.
- [x] R1 (person, fix): remove the R10 section from checks.md
