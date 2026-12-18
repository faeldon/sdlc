Autopilot's planner and intent-writer replies, and a seed's spec draft, are now filed with the host's `[evidence] redact` patterns applied, the same as every other change reply. The new tests failed before the fix for the expected reason (the match was kept) and pass after it. I left the work uncommitted, as the process requires.

**Built** (Tier 1, so no `plan.md`; the change is just the intent's Approach):
- **Fix** (`plugins/factory/scripts/factory.py`): `cmd_autopilot_agent()` and `cmd_seed_spec()` now file the reply through `_host_redacted(_placeholders(reply, main), main)`, the same call `cmd_agent()` uses. The patterns come from the base branch, as before.
- **Docs:** `_host_redacted()`'s docstring names the two new callers and says why they're redacted even though they have no evidence record. The README's `[evidence] redact` paragraph now lists them too, and says `defuse` only rewrites a change's reply.

**Tests added:**
- `tests/test_autopilot.py::test_autopilots_replies_are_filed_redacted`, run four ways (`wave` and `intent`, with and without a pattern), under the live-run lock from `_under_lock()`. With a pattern, the filed `waves/wave-<n>.md` and `intents/<seed>.md` hold no match and read exactly `Planned: <redacted> first, then <redacted>.`. Without one, the file equals `_placeholders(reply)`.
- `tests/test_factory_seed.py::test_a_seed_spec_draft_is_filed_redacted`, with and without a pattern on `main`. With one, `runs/spec-draft.md` (the file `write-spec` copies into `spec.md`) writes `Widget-42` as `<redacted>`. Without one, the text is unchanged.

**Runs:**
- Before the fix: 3 of the 6 new cases failed, the three with a pattern set.
- After the fix: 6 of 6 pass.
- Neighbouring tests (the seed, redaction and outside-a-change machine tests in three files): 83 pass.
- `ruff check` is clean. `ruff format` reflowed one test signature, and I reran the new tests after that.

Nothing is left in `notes.md`. I raised no decisions.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_autopilot.py::test_autopilots_replies_are_filed_redacted tests/test_factory_seed.py::test_a_seed_spec_draft_is_filed_redacted
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_seed.py tests/test_evidence_record.py tests/test_machine.py -k "seed or redact or outside_a_change"
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_autopilot.py tests/test_factory_seed.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_autopilot.py tests/test_factory_seed.py
```
