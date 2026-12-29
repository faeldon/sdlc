# Decisions

- [x] D1 (builder round 1, default): The `checks.md` sections read the tests with `grep` (counts of each call, absences) rather than through `ast` as R4, R8 and R15 word it. Going ahead with grep unless told otherwise. → settled by the approver: The spec's `checks.md` rules and the reviewers' reading settle it. Both read each section against the code and found the grep counts and absences prove each named fact. The read-only list accepts grep and refuses `ast`, so the factory can run these unattended.
  - OPTION: grep counts — the read-only list accepts them, so the factory runs them unattended; a call moved inside the wrong test with the count unchanged would pass
  - OPTION: `ast` reads via `python -c` — reads each test by name; the list refuses them, so the person runs every check behind a prompt
  - WHY: the builder brief asks for shapes the read-only list accepts
  - REASON: spec
- [x] D2 (builder round 1, default): `test_a_timed_out_scope_takes_its_children_with_it` keeps its real 3 s limit and its command unchanged; only the 10 s bound is gone. Going ahead unless told otherwise. → settled by the approver: R22 forbids script changes, and `sdlc.py` calls `proc.communicate()` with no seam a test could wrap. The test keeps its real 3 s limit, and the seam is carried forward in `notes.md`.
  - OPTION: leave it — R22 holds; the test stays about 3 s
  - OPTION: add a `_communicate_whole`-style seam in `sdlc.py` — the test could shorten only the scope's limit; breaks R22
  - WHY: R22 forbids script changes, and `sdlc.py` calls `proc.communicate()` there with nothing a test could wrap
  - REASON: spec
- [x] D3 (builder round 1, default): Two bounds became relative signals rather than being removed: `red < slow` in `test_remote_gate.py`, and a poll cap of `SLOT_GRACE/SLOT_GRACE_POLL + SLOT_WAIT/SLOT_POLL + 2` in `test_factory_park.py`. Going ahead unless told otherwise. → settled by the approver: R15 says a bound is never just removed, and the code reviewer checked the replacements: `red < slow`, a poll-count cap, and a shifted pool clock. A wait that never ends still fails.
  - OPTION: relative signals — no clock ceiling; a wait that never ends still fails
  - OPTION: marker files written by the step — more machinery for the same proof
  - WHY: R15 says a bound is never just removed
  - REASON: spec
- [x] D4 (builder round 1, finding): R2's claim that "the guard … fails each of them unmarked" doesn't hold for three of its five tests: `test_open_seed_writes_the_approved_intent`, `test_spike_check_holds_the_pool_and_writes_no_record` and `test_spike_runs_only_git_and_sdlc`. Their children start through `sh -c`, the stand-in, or their own `Popen`, so they pass unmarked. Only `test_the_boundary_set_is_named` holds their mark. The two CLI tests do fail unmarked. → decided: seen at landing
- [x] D5 (builder round 1, finding): The gate warned that the remote mirror's Actions budget runs out in about 0.9 days, before the month resets on 2027-01-01. After that, round gates fall back to running on this machine. → decided: seen at landing
