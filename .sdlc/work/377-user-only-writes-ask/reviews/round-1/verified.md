I'm checking the five requested changes against the code. The probes reproduce the guard defects, and I'm writing up the answers now.

- KEPT: code: C1: scripts/guard.py:96: a really typed plugin skill (`<command-message>` first) isn't recognised, so its own steps are denied. Another plugin's command in that shape also doesn't end an earlier `sdlc` skill. Strip the leading `<command-message>` block in `guard.py` and test the real three-tag shape.
- KEPT: code: C2: scripts/guard.py:54: the `:<skill>` part is optional, so a reply starting `/tmp …` ends the active skill and its next step is denied. Require the colon part and add a test with such a reply.
- KEPT: test: C3: tests/test_guard.py: R5 and R6 are only tested with the `<command-name>`-first shape. Add the real `<command-message>`-first shape to the R5 pass cases, and a factory command in that shape to the R6 deny cases.
- KEPT: test: C4: tests/test_guard.py: the harness cases put text before the quoted tag, so they pass without `_harness`. Make each entry's text begin with the command, and add the pass case where a harness `/other:thing` follows a typed skill.
- KEPT: behaviour: C5: scripts/guard.py:96: after a typed skill in the real session shape, `sdlc.py new` is denied, against R5. This is the same defect as C1 and C3, so one fix covers all three.

## Notes

- **What I read:** `intent.md` (preview only), `spec.md`, `plan.md`, `scripts/guard.py`, `tests/test_guard.py`, the parts of `scripts/metrics.py` it uses, and the gate record. The gate is green (round scope, `./round-check.sh`).
- **C1, C3 and C5:** I ran `active_skill()` on the three-tag shape and it returned `None`. With `/sdlc-factory:land` in that shape after a typed `sdlc:intent`, it still returned `sdlc:intent`.
- **Real transcript shapes:** in this machine's transcripts, all 113 namespaced command entries I counted start with `<command-message>`. All 19 un-namespaced ones start with `<command-name>`.
- **C2:** `active_skill()` returned `tmp` for a `/tmp is where drafts live` reply sent after ` /sdlc:intent`.
  - Requiring the colon also means a command without one, sent as text, no longer ends the span. The spec's Design step 2 already describes the text form as `/<plugin>:<skill>`.
- **C4:** with `_harness` stubbed to always return False, the task-notification and compaction quotes still returned `None`. The existing deny cases therefore can't detect its removal.
- **Probes:** they ran in memory under `uv run --no-project python -B`. I ran no tests and no gate.
