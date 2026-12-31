DECISION: READY

**Why:** The code, docs and behaviour reviewers all gave PASS in round 1, and the gate record is green. Each requirement R1–R10 has a test that went red when the requirement was broken. R11 is proved by R7's test. R12–R15 are each proved by a `checks.md` section, and the behaviour reviewer found all four sections' grep lines match. The only open items are nits and a notes entry, none of them a blocker. Neither of the builder's PERSON steps stands in for a test the repo could run. `test_the_set_up_fixture_is_complete` already covers the fixture in the gate, and a hand `/sdlc:setup` is skill prose with no test.

**Open items**
- code: `cmd_readiness` reads the guide files twice. It is minor and was dropped by the factory.
- code: the uninstall `mentions` list misses a passage in an imported guide such as `docs/GUIDE.md`. It is recorded and also appears in `notes.md`.
- code: `IMPORT_RE` ignores an import line with a trailing comment. It errs towards "holds content", so it is acceptable.
- docs: two long sentences in `docs/REFERENCE.md` (lines 1358 and 1121) are hard to read. Both are minor.

**Decisions to confirm**
- CONFIRM: D1: R14's check greps the five rendered passage lines in `AGENTS.md` instead of running `sdlc.py readiness`, which the spec words. The factory's read-only list refuses `uv`. R4's test and the behaviour reviewer's own `readiness` run (the `passage` item `ok` for this repo) cover the `readiness` side. The person's yes at the landing is enough.
- D2 is a `finding` line. It asks nothing of the build, and its yes records it as seen.

**What the person should see at the landing**
- SHOWN: the `passage` readiness item reports `required: False`, while `complete` still goes false when the item is `missing` — it does not contradict R7 (D2).
- SHOWN: the builder made three edits the spec didn't list: the `repo` fixture in `test_setup_lifecycle.py`, `.sdlc/setup.json` regenerated with one new line (`docs.guide_passage`), and `plan.md` filled in — all needed to keep tests green.
- SHOWN: the behaviour reviewer didn't confirm the "must be true or false" error message for `guide_passage = "no"`, so the unit tests are the only cover for it.

**A check only the person runs**
- PERSON: run `sdlc.py run-cases` for the setup cases (a paid run) and check the `set-up` fixture still reads as complete there, the maintainer.
- PERSON: run one `/sdlc:setup` by hand in a scratch repo that already has a guide file. Look at Step 2's question and the diff, then run it again after a no to see it isn't asked again, the maintainer.

**For the person at ship**
- Look first at `scripts/sdlc.py`: `guide_passage()`, `_guide_imports()`, `_policy_doc()` and `passage_unasked()`, and their use in `cmd_readiness()`, `setup_nudge()`, `setup_writable()` and uninstall's `mentions`.
- Then read `skills/setup/drafts.md` (Step 2's question and Step 3's draft) and this repo's own `AGENTS.md` passage.
- No published interface needs prior approval. The spec's contracts are setup's WAIT and the `readiness` and `config` keys. `docs.guide_passage` is a new optional key with default true, and nothing is renamed or dropped.

- IMPACT: minor — a host can newly be offered the process passage at `/sdlc:setup`, and can decline it with `[docs] guide_passage = false`. A repo set up before this gets a one-time nudge. Nothing existing breaks.

- UNDONE: Uninstall lists mentions from `docs.policy` and `docs.context` alone (R9 as written), so a passage setup put in a guide a `CLAUDE.md` only imports (`docs/GUIDE.md`, R3's step 3) is never listed. Reading `guide_passage()`'s `present` too would close it. → nit: scripts/sdlc.py: uninstall's mentions should also read guide_passage()'s present {robustness S med}
