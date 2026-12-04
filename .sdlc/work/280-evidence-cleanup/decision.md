DECISION: READY

**Why:** Every outcome in the intent is built and tested, by the reviewers' account. The old-rules fallback is gone, a failed record write goes to `runs/unrecorded` and `evidence_problems()` names it, and the redaction keeps `max_tokens` while still redacting `SECRET_KEY_BASE` and `DB_PASSWORD_PROD`. Round 2 is all `VERDICT: PASS`, the gate is green (`./check.sh`, exit 0), and round 1's kept change was made. What remains is minor and written in `notes.md`. I found no `decisions.md` in the change folder, so there are no open decisions or defaults.

**Open items:**
- Medium, from the security reviewer, not blocking: plural names such as `ACCESS_TOKENS=a,b` are not redacted because of the `token(?!s)` carve-out. The common value shapes (`ghp_`, `sk-`, `AKIA`, `bearer`) are still caught. The reviewer suggested exempting a plural name only when its value is all digits.
- NIT, from the code and test reviewers: no test pins the plural `tokens` edge.
- NIT, from the code reviewer: `factory.py:2077` has a `# fmt: skip` hiding an awkward line break.
- NIT, from the docs reviewer: the README redaction sentence at line 329 is about 142 characters long. That reviewer also did not read the AGENTS.md hunks, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` in full.

**Decisions to confirm:** none.

**For the person at ship:**
- Look first at `plugins/factory/scripts/factory.py`: `evidence_problems()`, `_record_evidence()` and the `SECRET_NAME` pattern.
- Then look at `landing.py`, where the resolver's own records now include `runs/unrecorded`.
- Then look at the helper changes in `tests/factory_helpers.py` and `tests/train_driver.py`, and at the AGENTS.md diff, which the docs reviewer did not read.
- No published interface is touched.

- IMPACT: patch — the factory's evidence check is stricter and its redaction more precise; nothing someone holding the previous release has to do differently.

**Undone items:**
- UNDONE: `runs/unrecorded` is not vouched: a later agent session could delete a line naming an earlier run's failed write, after which a reply whose earlier record is vouched is judged on that record. A record whose first run failed is missing either way and stays a stop. Vouching the note (or keeping it in the git common dir) would close the gap. → seed: Vouch the runs/unrecorded note so an agent can't delete a failed-write line
- UNDONE: `EXIT_RE` now serves only `session_calls()`'s echoed exit and `sdlc.py`'s behaviour-finding reader; once no prompt asks for an echoed exit, both could go. → seed: Retire EXIT_RE and the behaviour-finding exit reader once no prompt asks for an echoed exit
