VERDICT: PASS

I read the diff against R1–R12 and ran `tests/test_evidence_record.py` (20 passed). I did not run the whole suite. The gate's record, `build/round-1.gate.md`, is `GATE: PASS` with `./check.sh` at exit 0.

- NIT: plugins/factory/scripts/factory.py:6373: `cmd_agent()` calls `_record_evidence()` for every `EVIDENCE_ROLES` reply. A resolver reply whose target has no `evidence_record()` mapping gets an `evidence` field in `agent`'s output saying "has no evidence record". That reads as a failure when nothing went wrong. Skip the call when `evidence_record()` is None. {robustness S med}
- NIT: plugins/factory/scripts/factory.py:139: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line. Such a cite reads as "never ran". The mend would then ask for it again, and the second miss is a stop. {robustness M low}

## Notes
- Decisions D1–D4 are the builder's open defaults. I raised nothing against them.
  - D4 (rewriting two older prompt tests) conflicts with R9's wording "pass unchanged", but R12 forces it, and the parser tests are untouched. That default is sound.
- `evidence_problems()` has the four call sites on a single judge. Whole-command matching is as R8 says: a green run after a red one passes, a red after a green one is a problem, and a typed `exit:` is never read.
- A behaviour check's red exit is not a problem, as the spec says.
- The record writer refuses to append to an unvouched record, so edited runs are never vouched for.
- The record's `Command:` and `Output:` lines are indented, so the output of a command can't open a section.
- `RECORD_GLOBS` gained `build/*.evidence.md`, and `cmd_resolve` allows the report's record among its own files.
- The older `build/round-*.md` readers skip `round-1.evidence.md` by its stem, as the spec says.
- The new tests exercise each requirement named in the spec.
