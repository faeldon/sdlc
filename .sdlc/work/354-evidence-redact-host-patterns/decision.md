DECISION: ESCALATE

**Why:** The build matches the intent's outcomes, the round 1 finding is fixed with a test, all round 2 reviews PASS and the round gate is green. One open default, D1, is a scope call that only you can make: the change closes #351, but a committed reply citing the command can still turn a host's check red.

**Open items:** none. No CHANGE is unresolved; the one raised by `code` in round 1 was fixed.

**Decisions to confirm:**
- ESCALATED: D1: This is scope, and it bears on whether #351 is really closed. The intent asks for redaction in evidence records and the build does that. A filed reply (`build/round-N.md`, a behaviour check) citing the same command is still committed unredacted, so the host's check can stay red until someone edits it by hand. Only you can say whether records alone are enough or filed replies must be redacted too.
- SETTLED: D2: `evidence.py` asks `factory.evidence_redact(root)` in both `write_evidence_record()` and `evidence_problems()`, so the record and the judge share one list. It still reads no config itself, `plan.md` explains the choice, and `tests/test_modules.py` pins the added name in `EVIDENCE_REACHES`.

**For the person at ship:**
- **Look first:** `evidence_problems()` in `plugins/factory/scripts/evidence.py`, then `_evidence_table()` in `plugins/factory/scripts/factory.py`.
- **Published interface already approved:** the new `.sdlc/factory.toml` key `[evidence] redact`, read from the base branch only. The intent names it in its Outcome and Approach.
- **Two minor edge cases left unfixed, both in `_evidence_table()`:**
  - A pattern such as `a{4294967296}` raises `OverflowError`, which isn't caught, so config load crashes instead of warning. The intent says a bad pattern never crashes a run.
  - A zero-width pattern such as `\b` passes the empty-string check and scatters `<redacted>` through a record.
- **One more README nit:** line 433 still says only "credentials redacted".
- **What the reviewers did not run:** no real builder session, since it is a paid model call. The record and citation path rests on tests with a stubbed session.

- IMPACT: minor — a host can newly list patterns that evidence records redact; with the key unset nothing changes.

- UNDONE: A reply (`build/round-N.md`, a behaviour check) is filed through `_placeholders()` but not → seed: Redact a host's [evidence] redact patterns in filed replies too
