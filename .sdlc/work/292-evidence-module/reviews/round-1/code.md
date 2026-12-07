VERDICT: PASS

I found no Critical or Required problem. The move is faithful, every requirement R1–R11 has code, and each has a check.

- **Verbatim move:** I compared the top-level definitions and constants in `evidence.py` with the base `factory.py` by their source text. The one real difference is the rewrap in `_note_unrecorded()` that the plan's "As built" notes: same calls, same order. The comment lines removed from `factory.py` all appear in `evidence.py`.
- **What changed in `factory.py`:** only `_Names`, `finding_section`, `_claude`, `holds`, `_task_prompt`, `MEND_MARKERS`, `cmd_agent` and `on_paths` changed, plus the new loader.
- **Callers:** an AST scan of the factory scripts, core scripts and tests found no leftover bare or `factory.<moved name>` reference, and no string-based `setattr` or `getattr` on a moved name.
- **Test edits:** the edits to existing tests are references and formatter rewraps, apart from the new cases and the R7 pin.

## Notes

- NIT: .sdlc/function-heat.py:34: `FILES` names `factory.py` and `landing.py` but not the new `plugins/factory/scripts/evidence.py`, so the code this change split out because it kept failing drops out of the function-heat indicator; add it to `FILES` {robustness S med}
- NIT: plugins/factory/scripts/factory.py:6672: `MEND_MARKERS`' comment still names `READ_NOT_RUN` and `CITED_NEVER_RAN` bare, though both now live in `evidence.py`; write them as `evidence.<name>` {docs S low}
- PREEXISTING: tests/test_windows.py:24: `SCRIPTS` omits `plugins/factory/scripts/run_state.py` and `autopilot.py`, so the Windows rules never check either module

**Done well:** the early load is justified in `_load_evidence()`'s docstring. The module reaches only four `factory.py` names, and a test pins that set exactly. Renaming the two locals called `evidence` removes a shadowing trap.

**Open decisions:** D1 (`[review] sensitive`) and D2 (the CONTRIBUTING.md row) are reasonable defaults. `factory.py` isn't in `sensitive` either, so leaving `evidence.py` out keeps the same review depth.

**What I ran:** `git status`, `git diff`, greps and read-only AST comparisons. I ran no tests and relied on the round-1 gate record (`GATE: PASS`). The 4826 passed and 30 skipped count comes from the builder's report, because the gate record's output tail doesn't reach the pytest summary.

One command of mine stalled on a stray `cat` and was moved to the background. I killed that process and reran the comparison in the foreground; its failure notice (exit 144) is from that kill and affects nothing here.
