VERDICT: PASS

The change covers R1–R14. The gate's attempt 2 passed. Attempt 1 failed on one test, and the record shows it was rerun to green.

## Notes
- NIT: scripts/retro.py:4677: `rework_chains` receives `(change, reworks)` pairs, and its docstring calls them `(later, earlier)`. The direction is right: `link()` sets `change` to the later change and `reworks` to the earlier one. A one-line comment at the call site would save the next reader checking. {docs S low}
- NIT: scripts/retro.py:4625: `_rule_items` counts the `required_fields` prompts as `path: key` items. `added` and `removed` therefore name a prompt by its block key, so two prompts in one block share a name. `Counter` still counts them correctly. {robustness S low}
- Done well:
  - The pure helpers in `indicators.py` take text and lists, so the module stays pure.
  - Nothing new reads the intent section, so `TEMPLATE_READS` is unchanged.
  - A file missing at one end counts as 0 and is named in `missing_at`.
  - The principle sits in its own guide block, so this repo's push-backs answer can't shadow it.
  - The tests cover each R6–R10 negative case, such as hotspots, a month apart, a rework question, and a host never counting the plugin's rules.
- Ran: I read the gate record (`build/round-1.gate.md`: attempt 1 FAIL with 1 failed test, attempt 2 PASS) and the full diff. I ran no tests and no `checks.md` section.
