VERDICT: CHANGES

- CHANGE: [correctness] scripts/retro.py:920: `_plugin_version()` reads `Sdlc-Runtime` `plugin=`, which holds only the version of the plugin that closed the change. `closing.py:541` passes `sdlc.plugin_version()` alone, and `docs/REFERENCE.md:2065` says "`plugin` is this plugin's version at close". So a change built on 1.12.0 and closed on 1.13.0 is counted under 1.13.0, and `mixed` can't arise from a trailer close writes. The new text says the opposite: "the plugin version each ran on", and no change is "counted under a version it only partly ran on". A reader would use the table to tie the cost rise to a version the change may not have run on. Under the default below, say "the version at close" in the `_plugin_version()` and `_cost()` docstrings, the `_cost_text()` docstring and the report's heading or column (e.g. "By plugin version at close"), updating the test's header strings. In `docs/REFERENCE.md:1682-1685`, say the same, drop the "only partly ran on" promise, and say `mixed` applies only to a trailer naming several versions, which close doesn't write.
- DECISION: [default] The intent assumes `Sdlc-Runtime` names the version each change ran on, but it names only the version at close, so its "never under a version it only partly ran on" can't be met from recorded data. Split by the version at close and say so? Assuming yes.
  - OPTION: split by version at close, labelled as such — works on all the history there is and stays Tier 1; a change that spanned a release is credited to the later version
  - OPTION: also record every plugin version a change's runs used, in a later change — meets the intent's outcome; it extends the metrics trailer contract, only helps changes closed afterwards, and needs a per-run record that `runs/costs.jsonl` doesn't have today
  - OPTION: hold this change until that record exists — no table that can be misread; the retrospective's question stays unanswered for now
  - WHY: the split still answers most of the seed's question with no new contract, provided the report doesn't claim more than the data holds

## Notes

- NIT: docs/REFERENCE.md:1693: the edited line was left unwrapped, much longer than its neighbours {docs S low}
- NIT: tests/test_retro.py:4410: no test has a numbered version and `mixed` or `unrecorded` in the same tier, so `_version_order`'s "those two go last" rule would not fail if broken {tests S med}

**Done well:** `_cost_group()` builds `per_change` and `per_version` the same way, and the test pins `per_change`'s values. Versions sort numerically (1.9.0 before 1.10.0), and a report with no `per_version` still renders.

**Checks:**
- I read the intent, the build report, the gate record (attempt 2 is PASS, `Scope: round`) and the diff. There is no `spec.md` or `plan.md`, as this is Tier 1.
- I traced the trailer through `scripts/closing.py`, `scripts/metrics.py` (`runtime_trailer`) and `scripts/retro.py`.
- I ran `uv run --group dev pytest -q tests/test_retro.py -k "splits_cost_per_change_by_plugin_version or cost_section_shows_the_split"`: 2 passed.
