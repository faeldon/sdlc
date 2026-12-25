VERDICT: CHANGES

- CHANGE: [correctness] skills/setup/tune.md:~50: The seed template runs two lines together. The placeholder `<The figure and its n, … a word and a colon.>` has no newline before `Theme: <a word the register already uses>`, so they sit on one line. A model that copies the template faithfully shows an entry whose `Theme:` isn't on its own line. The register reader needs `Theme:` on its own line, and `entry_problems()` and `inbox-commit` may refuse it. R17 requires each seed to appear in the preview exactly as it will be appended. Fix: put a line break after the placeholder's closing `>`, so `Theme:` and `Raised <date>.` each start their own line, as in `skills/idea/SKILL.md`'s entry format.

## Notes
- I walked R1–R19 against the diff. The code for each is present: `tune()` and `cmd_tune()` in `scripts/retro.py`, the `READ_ONLY` and allowlist changes, `SKILL.md`'s allowed-tools rules and Step 4/5 changes, and `tune.md` for the R13–R16 prose. I didn't run any `checks.md` section.
- The round gate record (`build/round-1.gate.md`) is PASS. I ran `tests/test_tune.py` with 2 workers: 13 passed.
- NIT: scripts/retro.py `_tune_figures`: this function is long and builds several closures, so it will be hard to extend. Splitting out the per-key tables would help. {refactor M low}
- Done well:
  - `tune` picks its figures from `_pipeline()`, `metrics_summary()` and `lead_view()` instead of computing them again.
  - `_tune_row` makes it impossible to print a 0 for something unrecorded.
  - `NEVER_RECORDED` states the unmeasured figures with their reasons.
