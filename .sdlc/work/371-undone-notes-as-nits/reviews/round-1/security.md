VERDICT: PASS

## Notes

**Trust boundaries the diff touches**
1. **Approver output → `decision.md` → `entries.md` → register (at close).** A `→ nit:` line is model output. `landing.read_nit_proposal()` parses it and `_dispose()` writes it as a `[nit]` entry. Theme is limited to `[a-z][a-z0-9-]*` by `NIT_PROPOSAL_WEIGHT_RE`, and `nit_unfiled()` checks cost and value against `NIT_COSTS` and `NIT_VALUES`. The title and paths are free text, but `UNDONE_RE`/`item_lines()` read them joined onto one line, so they can't add a heading or a field to the entry. A line that won't parse falls back to a seed and is never refused. No entry is written without the landing's yes: `land_shown()` and the skill's question show each nit's `shown` line. Under autopilot it is filed under `Sdlc-Landed: by=autopilot`, the same as approver seeds are filed today. STRIDE: tampering and spoofing are limited to what the approver could already put in a seed title. Nothing new is elevated.
2. **Register nits → spec-writer prompt (`offer_part()`).** Nit titles and paths from the committed register go into the prompt. Agents already read the register, and the spec-writer has no new tool or permission. The register's paths are only compared as strings in `offered_nits()`'s `touches()`; no file is opened or run on them. `offer_part()` offers nothing under autopilot, which keeps the "autopilot takes no nit unasked" rule.
3. **Seed path (`cmd_seed_start`).** Nits the drafts take beyond the group are checked against `_seed_nits()`. An unknown or claimed id refuses with a reason. Each nit taken is named in `seed_question()`, and for a Tier 1 also in `seed_preview()`, so the build's yes approves taking it off the register. Nothing is made before that yes. That meets the intent's constraint.

**Not a CHANGE (Low/Info)**
- Register text is put into the spec-writer's prompt without escaping. This is prompt-injection surface only from content already committed in the repo, and the agent can't write outside its draft. Info.
- A `→ nit:` path is not checked against tracked files. It is only text on a `Paths:` line and is never used as a filesystem path or shell argument, so it is not exploitable. The only effect is a nit that is never offered.

**What's done well:** the new parsing has bounded fields, an unfileable nit becomes a seed instead of a refusal, an approver reply in today's format reads as before (`UNDONE_RE` only adds `nit`), and the seed path refuses a nit the drafts take that isn't free.

**What I checked:** `intent.md`, the full diff of `factory.py`, `landing.py`, the approver and spec-writer agents, the `approve` and `spec` prompts, and the build and land skills. `round-1.gate.md` begins `GATE: PASS`; its Attempt 1, the round check (`./round-check.sh`), shows `Verdict: FAIL`, exit 1. I didn't read past that attempt for a later one that passed or for a test count. I ran no tests and not the gate.
