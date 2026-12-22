# Decisions

- [x] D1 (builder round 1, blocking): May this change add three names to `tests/test_modules.py`? The Design has `sdlc.py` call `_ask_remote`, `adopt_proposal` and `proposed_entry` in `closing.py`. That test fails on any such call missing from its `CLOSING_NAMES` list, and R25 forbids editing the file. Recommend changing R25: the intent protects only the new, close, adoption and numbering tests, and this is the list's normal upkeep. → decided: change R25 to: The existing new, close, adoption and numbering tests pass unedited. A checks.md section, *No existing test was edited*, fails if the diff touches an existing test file other than tests/test_proposal_lifecycle.py and tests/test_modules.py, and there only by added lines
  - OPTION: change R25 to: The existing new, close, adoption and numbering tests pass unedited. A checks.md section, *No existing test was edited*, fails if the diff touches an existing test file other than tests/test_proposal_lifecycle.py and tests/test_modules.py, and there only by added lines — the guard stays honest and the suite goes green; one more existing test file gains lines
  - OPTION: keep R25 — no other test file changes; the code must then reach `closing.py` in a way the guard can't see, which defeats the guard
  - WHY: the spec's Design and R25 can't both hold while that guard stands
  - REASON: spec
- [x] D2 (builder round 1, default): Should `drop` also refuse when a pull request opened on another machine can't be read? R11 names close only. Going ahead with refusing unless told otherwise. → settled by the approver: `_undroppable()` already states the rule ("merged or unreadable is a refusal, never a guess"). This change applies it to the link-only entry it creates, `plan.md`'s R11 tests cover `drop` as well as close, and `test_a_dropped_change_s_close_that_can_t_read_it_refuses` asserts the refusal.
  - OPTION: refuse — a change already merged can't be dropped by mistake; dropping it needs GitHub reachable
  - OPTION: let the drop go on — works offline; it could mark a merged change as dropped
  - WHY: `drop` already refuses this way for a pull request opened on this machine
  - REASON: spec
- [x] D3 (approver round 2, look): `scripts/closing.py: _read_proposal()` and `_close_dropped()` — a landed change can be recorded as dropped. Accept it as built, file it, or send it back for a fix with a test. → decided: accepted as built
  - RISK: medium: a checkout's entry has a `url` and no `number`, so `_read_proposal()` discards a merged answer whose head differs from `pushed`. `said` is then None, the withdraw finds no open pull request and skips the re-read, and close goes on to record `Drop`, archive the change as not planned and delete its local branch.
