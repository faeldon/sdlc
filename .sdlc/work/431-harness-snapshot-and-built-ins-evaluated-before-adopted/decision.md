DECISION: READY

**Why:** Every requirement R1–R19 has a named test or a `checks.md` section that fails without it. The code, test, docs and behaviour reviewers all return PASS, and the round-1 gate record is PASS from `./check.sh`. Both of your directions are built. R1 is the neutralised fixture `tests/fixtures/harness-init.jsonl`, made from the init event recorded under 2.1.351. R2 is `Evaluates` in `BODY_KEYS`, and `test_an_overlap_already_seeded_is_not_proposed_again` fails if it leaves. The `harness --probe` run and the marker-name comparison are real steps for the maintainer. Neither stands in for a test the repo could run, because the probe's reader is tested against the fixture.

**Open items:** None. The reviewers' nits are minor and none would stop a later run:
- `scripts/retro.py:5985` (code reviewer): a first probe after earlier non-probed snapshots reads "no built-in appeared or went".
- `scripts/retro.py:5700` (code reviewer): `_claude_text()` hides the exit code of a failed `-p` call.
- `tests/test_retro.py:7265` (test reviewer): the R9 and R13–R14 tests aren't marked `portable`.
- `docs/REFERENCE.md:831` (docs reviewer): the register-entry section doesn't list `Evaluates:`.
- `docs/REFERENCE.md:563` (docs reviewer): a line runs past the wrap width.

**Decisions to confirm:**
- SETTLED: D1: Your R2 direction in `decisions.md` ("add Evaluates to BODY_KEYS") is exactly D1's default. The spec's R13 needs `Evaluates:` read as a key line, and the test above pins it.

D2 and D3 are ticked. D4–D6 are findings the reviewers raised, not defaults, and the person's `harness --probe` check covers them.

**For the person at ship:**
- Look first at `scripts/retro.py`: `cmd_harness()`, `_probe_session()` and `harness_figures()`. Then look at the `_plugin_rows()` and `plugin_installs()` split in `scripts/sdlc.py`, and the `BODY_KEYS` change at about line 204.
- Run `uv run --quiet --script scripts/sdlc.py harness --probe` yourself. The `command:ship` and `command:steward` markers read `present: false` in the recorded 2.1.351 init event, so check their spelling against the probe's `commands` before the first retrospective.
- Confirm that `session` holds no `:` or `mcp__` names and no path.
- `harness` is in neither `READ_ONLY` nor `ALLOW_RULES`, which `test_no_skill_or_gate_runs_harness` pins. No published interface needs your approval beyond what the spec's *Contracts touched* names.

- IMPACT: minor — someone holding the previous release can newly run `sdlc.py harness`, which snapshots what Claude Code offers. The retrospective's report gains a *What Claude Code offers* line.

There is no `notes.md`, so there are no undone items. The prompt names no irreversible paths, so there is nothing to recover.
