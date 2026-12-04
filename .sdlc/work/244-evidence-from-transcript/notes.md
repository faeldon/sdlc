# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Built beyond the spec's words

- `tests/fixtures/stream-bash-calls.jsonl` holds recorded entries for every case but one: no Bash
  `tool_result` in any kept transcript on this machine had its content as a list of text blocks
  (only the Agent tool's do). The fixture keeps the Agent call and its recorded list result, and
  `test_session_calls_reads_text_blocks` puts those recorded blocks under a Bash call. The call
  whose result never came is a recorded `tool_use` with its result left out. Built by a script
  outside the repo from transcripts, each `message` as recorded, paths as the factory's marks.
- A `$ ` line the session never ran but that one of its calls printed is copied output (a
  `cat` of an older report), never a citation, so the change-over doesn't stop a reply that
  still copies output.
- `write_evidence_record()` won't add to a record that is already there and unvouched: adding
  would vouch for the edited runs. The run is filed without a record, judged by the old rules,
  and `land` refuses the edited record.
- The resolution check (`landing.py`, "edited outside its conflicted files") lets the landing
  report's own evidence record through, as it does the report.
- Both stand-in `claude` scripts (`tests/conftest.py`, `tests/train_driver.py`) now stream a Bash
  call for each command their reply cites with an `exit:` line, as a real session would.
- `_claude()` returns the calls as a fifth value; `cmd_agent()` reads `*rest`, so the many
  four-value stand-ins in the tests mean "no stream" and fall back (R6).
- Two prompt-wording tests from 215 and 155 (`test_no_agent_prompt_lets_a_read_leave_its_exit_off`,
  `test_what_runs_the_change_shows_its_evidence_and_never_runs_checks`) asked for "every command,
  reads included" and `exit: <n>`, which R12 retires; they now pin the citation wording.

## Left undone

- [x] The evidence mend asks for citations without `exit:` lines; a reply judged by the fallback → dropped: rare by construction, and the fallback is itself retired by the next item.
  (no record, as when the ledger couldn't be written) still owes them, so such a mend fails once
  more and stops. Rare by construction; word the mend by whether a record exists if it shows up.
- [x] Retire `read_evidence()`, `is_read()` and the fallback once no run in flight predates 244 → seed: 2026-12-04-20
  (the spec's *Ask first*).
- [x] `docs/REFERENCE.md` describes only ship's evidence; the factory's evidence record is in its → dropped: the factory's records are documented in its README by design.
  README alone, as the factory's other records are.
- [x] The agent being checked can force the old-rules fallback for its own reply: a directory → seed: 2026-12-04-21
  at its record's path, or an edit to an earlier run's section, makes the next write fail, and
  then a typed `exit: 0` passes again (the security review's round-1 note, not kept as a change).
  `land` catches an edited record but not a missing one. Record a failed write under `runs/` and
  have `evidence_problems()` name the missing record.
- [x] The credential redaction (round 1, security C1) errs wide: a line such as `max_tokens: 4096` → seed: 2026-12-04-22
  in a call's output is redacted too. Narrow it if a record shows that costing a reader.
