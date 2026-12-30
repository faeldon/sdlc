VERDICT: PASS

## Notes
- **`checks.md`, *The close skill offers the direct answer*:** I expect it to pass.
  - `pull-request.md` has `direct.offered` (line 70).
  - It has `` `yes, land it directly`, with `direct.preview` `` (line 71).
  - It has `close <NNN> --way direct --approved <direct.approves>` (line 97).
  - It has ``answer `yes` to propose it`` (line 120).
  - `SKILL.md` names `direct.preview` (line 152).
- **`checks.md`, *The docs name the direct landing*:** I expect it to pass.
  - `docs/REFERENCE.md` has `Landing directly: `[git] direct``, `is no boundary`, `a ruleset stays optional` and `Sdlc-LandedVia: way=direct`.
  - `scripts/metrics.py` and `docs/FEATURES.md` each contain `way=direct`.
  - `AGENTS.md` has `_push_direct()` and `yes, land it directly`.
  - `docs/CONTRIBUTING.md` has `permission(timeout)`.
  - I confirmed the phrases that wrap across lines with grep. I didn't run the `grep -z` commands from `checks.md`.
- **Gate:** `build/round-1.gate.md` records `GATE: PASS` for attempt 1 (`./check.sh --round --remote`, scope round, exit 0). I didn't rerun it.
- **Not run:** the live-GitHub checks in the spec's Verification (a custom-role permission read, and a real direct landing with and without a ruleset). They need a live service and are the person's to do.

## Evidence
I ran `uv run --group dev pytest -q tests/test_direct_landing.py -n 2`. All 30 tests passed in about 11 seconds. The spec's R5–R16 checks are in that file, and it uses a bare local remote and the fake `gh`, which is the closest runnable form of the end-to-end path. I didn't run the whole suite, since the gate record covers it. I read the skill, docs and `AGENTS.md` text against the two check sections with grep, and the lines the checks look for are all there.
