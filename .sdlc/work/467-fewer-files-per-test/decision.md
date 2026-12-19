DECISION: ESCALATE

**Why:** The build matches the intent. `tests/conftest.py` sets an empty git template for the whole session, and `tests/test_git_template.py` proves it. The gate is green, all three reviewers passed, and nothing under `scripts/` or `plugins/` changed. The only thing stopping READY is D1, which is a scope default, so I can't settle it or confirm it.

**Open items**
- NIT (code reviewer and docs reviewer): `docs/CONTRIBUTING.md:108`. The new sentences sit mid-paragraph, and the line before `pyproject.toml` is now short and ragged. Give them a paragraph of their own. This is cosmetic.

**Decisions to confirm**
- ESCALATED: D1: The intent says any fixture edit beyond `tests/conftest.py`, and so a shared template repo, is the person's call. The build left it out because it wouldn't cut the file count, and I agree. Skipping it is still a scope call, so the person decides.
  - OPTION: leave it out (the default) — a repo copied from a template writes the same `.git` files as an init plus a first commit, so the file count doesn't fall. No fixtures are touched, and there is no conflict with 465, 466 and 2026-12-19-27.
  - OPTION: build it for fixtures with the same first commit — it saves some git processes and time, but edits up to about 70 fixture files and risks conflicts with the other test-editing changes.
  - WHY: the Outcome allows it only if the measure shows it still pays, and the measure shows no file saving.
- SETTLED: D2: The spec's Outcome accepts "the folder is made where one is needed", and the template with empty `hooks/` and `info/` folders is that. `tests/test_git_template.py` pins both folders and runs a hook that still refuses a commit, and the code review confirms no other test file changed.

**Every other reason you escalate for**
- ESCALATED: look: `tests/conftest.py: empty_git_template` — D1 is the only reason. Nothing else needs a look: there is no Critical or High finding, no disagreement, and no departure from the spec.

**For the person at ship**
- Look first at `tests/conftest.py` (the `empty_git_template` fixture) and `tests/test_git_template.py`.
- Measure: files fell from 212,167 to 153,587, with 0 sample hooks left. Wall time went from 401 s to 383 s, which is within normal variation on one run each.
- No published interface is touched, and no risk path is touched. The change is test-only.

- IMPACT: none — the change is to this repo's test suite only, so nothing a host or release holder receives changes.

**Each undone item's disposition**
- `notes.md` doesn't exist, so there are no unticked items.
