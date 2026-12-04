DECISION: ESCALATE

**Why:** Round 2 is all PASS and the gate is green, so the round-1 security finding (credentials in the evidence record) is fixed. The round-2 security review does leave a Medium open, though: the `why` field is written into the committed record without being redacted. That puts a secret in a committed file, and `notes.md` doesn't carry it. It is small to fix, but it touches a secret and a sensitive path (`landing.py`), so a person should look.

**Open items**
- security: `plugins/factory/scripts/factory.py: redacted_calls()` and `_read_result()` leave `call["why"]` raw, and `evidence_run_text()` writes it into `Exit: none (<why>)`. Medium, not in `notes.md`.
- security (low): unquoted values with spaces, URL userinfo and names such as `DB_PASS` slip past `SECRET_SHAPES`.
- code (nit): `cited_commands()` cuts a multi-line cited command, such as a heredoc, at its first line.
- test (nits): no assertion that the fixture holds a sub-agent call. The resolver's land-mend path is not pinned.
- docs (nits): "the factory's one exit rule" is terse in `docs/REFERENCE.md`. One README line is over the wrap width.

**Decisions to confirm**
- SETTLED: D1: Spec R2 asks for recorded fixture entries. The fixture keeps the Agent call's real list result and `test_session_calls_reads_text_blocks` puts it under a Bash call, which round-1 and round-2 test reviews accepted.
- SETTLED: D2: Spec R7 says copied output in a reply is ignored. The round-2 behaviour and test reviews found no problem with that reading.
- SETTLED: D3: Not appending to an unvouched record follows intent's Constraints (no agent writes a record the script vouches for). `land` refuses the forged record, and the remaining gap is in `notes.md`.
- SETTLED: D4: R12 removes the `exit:` wording that the two older prompt tests required. R9 covers the parser's evidence tests, which are untouched, and the rounds show no objection.

**Other reasons to escalate**
- ESCALATED: look: `plugins/factory/scripts/factory.py: redacted_calls()` — `call["why"]` (an error result with no `Exit code` line, such as a permission denial that quotes the command) is not redacted, so a token can reach the committed evidence record. The security reviewer's fix is to redact `why` and add a test case for it. Fix it, or accept it knowingly.

**For the person at ship**
- Look first at `factory.py`: `SECRET_SHAPES`, `redacted_calls()`, `write_evidence_record()` and `evidence_problems()`.
- Then look at the `landing.py` resolution-check allowance for the evidence record.
- No published interface the person hasn't approved is touched.

- IMPACT: patch — the factory's evidence check now judges commands from the session's own record, and nothing a user has to do changes.

**Undone items**
- UNDONE: The evidence mend asks for citations without `exit:` lines; a reply judged by the fallback (no record, as when the ledger couldn't be written) still owes them, so such a mend fails once more and stops. Rare by construction; word the mend by whether a record exists if it shows up. → dropped: rare by construction, and the fallback is itself retired by the next item.
- UNDONE: Retire `read_evidence()`, `is_read()` and the fallback once no run in flight predates 244 (the spec's *Ask first*). → seed: Retire read_evidence() and the old-rules evidence fallback
- UNDONE: `docs/REFERENCE.md` describes only ship's evidence; the factory's evidence record is in its README alone, as the factory's other records are. → dropped: the factory's records are documented in its README by design.
- UNDONE: The agent being checked can force the old-rules fallback for its own reply: a directory at its record's path, or an edit to an earlier run's section, makes the next write fail, and then a typed `exit: 0` passes again (the security review's round-1 note, not kept as a change). `land` catches an edited record but not a missing one. Record a failed write under `runs/` and have `evidence_problems()` name the missing record. → seed: Name a missing evidence record in evidence_problems() instead of falling back
- UNDONE: The credential redaction (round 1, security C1) errs wide: a line such as `max_tokens: 4096` in a call's output is redacted too. Narrow it if a record shows that costing a reader. → seed: Narrow the evidence redaction's over-matching on names like max_tokens
