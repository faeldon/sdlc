VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1704: "`changes`, each change's own figures, is printed only with `--metrics`" now comes right after `causes`' own `changes` key, which is always printed. Writing `cost.changes` would keep the two apart. {docs S low}
- NIT: docs/REFERENCE.md:1697: `rounds` is described as each change's "round sent back that gave it a share". For `unattributed` runs with no sender, or no `task`/`round`, `sent` is None, and `_rework_causes()` still counts that as one round per change (`scripts/retro.py`, the `(name, s["sent"])` set). Either the code should skip None or the sentence should say so. I read this from the code and didn't run it. {docs S low}

**Done well**
- The new `cost.waste.rework_causes` paragraph in `docs/REFERENCE.md` matches the code on these points:
  - the sharing rule for each task;
  - `DROPPED` lines never counting, and `other` for an unknown role;
  - leftover units going to the largest remainders;
  - the three missing reasons, and what `n` counts;
  - where the report puts the new line.
- "Later round" is the right qualifier. A first-round `decided` run is tagged `build` by `purpose_of()`, so it isn't in the `rework` part.
- The `docs/RETRO-SCORECARD.md` status line is short and accurate.
- Nothing in `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` became false. The change adds no command, config key or record field.

**Read**
- Docs:
  - `AGENTS.md`, from the session context.
  - `docs/REFERENCE.md`: the Cost section, plus a search for rework, waste and cost terms.
  - `docs/RETRO-SCORECARD.md`: the waste share section.
  - `README.md` and `docs/CONTRIBUTING.md`: searched for the same terms, not read in full.
  - Also searched: `docs/FEATURES.md`, `docs/PROCESS.md`, `plugins/factory/README.md` and `skills/retro/`.
- Change records: `intent.md`, `spec.md`, `plan.md`, `decisions.md` and `build/round-1.md`.
- Commands: `git status`, `git diff` (all changed files but `tests/test_retro.py`), and `grep`/`sed` over `plugins/factory/scripts/factory.py` (`purpose_of()`, `ROUND_PURPOSE`) and `scripts/retro.py` (`_coverage()`, `_cost_why()`).
