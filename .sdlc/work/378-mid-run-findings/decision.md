DECISION: READY

**Why**

All 19 requirements are built, each with a named test or a `checks.md` section, and the round 3 reviews are all `VERDICT: PASS`. Every change the arbiter kept in rounds 1 and 2 was made, and no Critical or High finding is open. The two departures from the spec's wording are explained in `plan.md` and settled below.

**Open items**

- No CHANGE is unresolved. What is left are nits, recorded in `findings.md`.
- Round 3 security raised one more: `plugins/factory/README.md:210` runs past the paragraph's wrap width.

**Decisions to confirm**

- SETTLED: D1: R12 says "right after the last item", and `requirement_items()` ends an item before its sub-bullets, so `amend_spec()` going past them keeps that item whole; `test_amend_adds_one_numbered_requirement_and_nothing_else` covers the sub-bullet case, and `plan.md` explains the choice.
- SETTLED: D2: `tests/test_factory.py`, which the spec names, doesn't exist, and `test_child_env_strips_the_agent_session_marker` is in `tests/test_autopilot.py`, so R4 is still tested.

**For the person at ship**

- **Look first at the loosened guard:** `session_edits()` and `person_chain()` in `plugins/factory/scripts/factory.py`. A ledger change is now accepted when it follows this change's person's-write rows.
- **Known gap in that guard:** a builder that removes a mid-session direction and restores the session's starting text is not stopped. It is in `notes.md` and carried as a seed below.
- **Sensitive paths:** `autopilot.py` adds two holds and pauses on `amend`. `landing.py` adds a `finding` landing signal and keeps findings out of the approver's escalation lines. The `landing.py` edits came from round 1's review and are explained in `plan.md`, not in the spec.
- **Published interfaces you approved in the spec:**
  - `amend`, the second fixed edit of an approved spec (*Contracts touched*, with its policy note, and R11–R12).
  - `tell` and `SDLC_FACTORY_AGENT_SESSION` (R1–R4 and *Contracts touched*).
  - The records ledger's person's-write row (*Contracts touched*, R2).
  - The `finding` ledger kind and the `- FINDING:` line (*Contracts touched*, R6–R7).
  - Autopilot's two new holds (*Contracts touched*, R14).
- **Full gate:** the round gates ran `./round-check.sh`. The builder's last full run had 7 failures: 5 it says it fixed, and 2 are the pre-existing environment tests. It didn't rerun the whole suite afterwards. Those 2 will fail if the gate's environment sets `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS`.
- **Paid live checks:** the three the builder listed are yours, and I judged the rest as if each is done. None stands in for a test the repo could run.

- IMPACT: minor — the factory gains `tell` and `amend`, mid-run findings shown on the board and in `status`, and two new autopilot holds.

**Undone items**

- UNDONE: `session_edits()` compares each watched file's text as the session started with its text as it ended. A builder that removed a direction `tell` wrote mid-session, putting back exactly the text its session started with, reads as no change at all, so the direction is lost without a stop. Closing it needs the records ledger's length (or the newest person's-write row for the change) noted when the session starts, and a stop when a row was added during the session but the ledger ends where it began. Out of R3's scope; follow-up. → seed: Stop when an agent removes a direction told during its session
- UNDONE: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]` and `[host2-told2]` fail when the process running the suite has `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` set, as an agent session's own shell does (420000/900000 here). They pass with both unset. They fail the same way whatever this change does; the test should clear both from its environment first (`monkeypatch.delenv`). Pre-existing. → dropped: the same fault as the `pre-existing:` item filed as a nit below
- UNDONE: pre-existing: tests/test_machine.py:2414: `test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]` and `[host2-told2]` fail when `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set in the shell running the tests, as in an agent session. The test doesn't clear them first. → nit: tests/test_machine.py: Clear BASH_DEFAULT_TIMEOUT_MS and BASH_MAX_TIMEOUT_MS in the bash-timeouts test before it runs {tests S med}
- UNDONE: pre-existing: tests/test_machine.py:2425: `test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]` and `[host2-told2]` fail when `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set in the shell running the tests, as in an agent session. The test doesn't clear them first. Both pass with the two variables unset. → dropped: a duplicate of the line 2414 item filed as a nit above
