# Decisions

- [x] D1 (builder round 1, default): Test reading a result given as text blocks on the Agent call's real blocks placed under a Bash call, since no real Bash result in any kept transcript is a list. Going ahead with that unless told otherwise. → settled by the approver: Spec R2 asks for recorded fixture entries. The fixture keeps the Agent call's real list result and `test_session_calls_reads_text_blocks` puts it under a Bash call, which round-1 and round-2 test reviews accepted.
  - OPTION: the Agent call's real blocks under a Bash call — every value in the fixture is recorded; the Bash pairing is built
  - OPTION: a hand-written Bash result with list content — the case R2 names; not copied from a real transcript
  - WHY: R2 asks for fixture entries copied from real transcripts, and Claude Code has never given a Bash result as a list here
- [x] D2 (builder round 1, default): Read a `$ ` line that the session never ran, but that one of its calls printed, as copied output rather than a citation. Going ahead with that unless told otherwise. → settled by the approver: Spec R7 says copied output in a reply is ignored. The round-2 behaviour and test reviews found no problem with that reading.
  - OPTION: ignore it as copied output — a reply that still pastes a `cat` of an old report doesn't stop
  - OPTION: count every `$ ` line as a citation — a stricter reading of R7; old-style replies stop on lines they copied
  - WHY: R7 says copied output in a reply is ignored
- [x] D3 (builder round 1, default): Don't append to a record that is already there and unvouched: file the reply without a record and leave the forged file for `land` to refuse. Going ahead with that unless told otherwise. → settled by the approver: Not appending to an unvouched record follows intent's Constraints (no agent writes a record the script vouches for). `land` refuses the forged record, and the remaining gap is in `notes.md`.
  - OPTION: refuse to append — never vouches for edited runs; the round falls back to the old rules until `land`
  - OPTION: append and vouch the whole file — keeps the run's calls; would vouch for the forged runs too
  - WHY: no agent writes a record the script vouches for (intent's Constraints)
- [x] D4 (builder round 1, default): Rewrite the two older prompt tests (215's in `test_factory_depth.py`, and `test_skills.py`'s) to check the citation wording, though R9 says `test_factory_depth.py`'s evidence tests pass unchanged. Going ahead with that unless told otherwise. → settled by the approver: R12 removes the `exit:` wording that the two older prompt tests required. R9 covers the parser's evidence tests, which are untouched, and the rounds show no objection.
  - OPTION: rewrite the two prompt tests — R12 holds; the parser tests in that file are untouched
  - OPTION: keep them — R12 can't hold, since they require the `exit:` wording R12 removes
  - WHY: R12 and those two tests contradict each other; R9 is about the parser's tests
- [x] D5 (approver round 2, look): `plugins/factory/scripts/factory.py: redacted_calls()` — `call["why"]` (an error result with no `Exit code` line, such as a permission denial that quotes the command) is not redacted, so a token can reach the committed evidence record. The security reviewer's fix is to redact `why` and add a test case for it. Fix it, or accept it knowingly. → decided: seen
- [x] R1 (person, fix): 244: redact call['why'] in redacted_calls() the same way as the output, with a test case.
