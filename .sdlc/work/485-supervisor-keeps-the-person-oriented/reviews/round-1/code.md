VERDICT: PASS

Quick status: I read the build, the spec's R30 (added by D2), and the new `checks.md` section against `orienting.md`. I did not run any `checks.md` section, as the review rules require. Everything below comes from reading the text.

## Notes

- R30 is met. `plugins/factory/prompts/orienting.md` has a `### One change or several` section in *Reading and judging*, just before `### Landing now or waiting`.
  - It says the supervisor decides, before filing a seed or drafting an intent, whether the work is one change or several.
  - Parts that pass or fail together stay together.
  - It splits only where one part's open calls, contract or sensitive-path risk, or need for the person's eyes at landing would hold the others back.
  - Size alone is never a reason, and small related parts, nits among them, stay grouped.
  - Landing joins what was split back into one train, so a split costs reviews and stops but not gates.
  - The person's R2 direction is followed. The section adds one thing they didn't ask for: the supervisor says which it chose, and why, when it shows the seed or intent. I'm not asking to undo it. It is consistent with the "what moved and why" tone of the rest of the file.
- The `checks.md` section "One change or several" greps for the heading and each phrase R30 names. It collapses whitespace with `tr -s` first, so line wraps in the prose don't break it. I read each phrase against the section and all of them appear. It uses only `grep`, `tr` and `test`-style tools, as R30 requires, so `precheck` can run it unattended.
- This is a wording-only requirement that only a revert could fail, and `checks.md` holds the check that proves it. So it needs no suite test, and I'm not asking for one.
- The gate record `build/round-1.gate.md` shows Attempt 2 as PASS (Attempt 1 failed). The prompt-file tests were already in the diff (`tests/test_prompts.py`).
- The R30 section stays inside the file's existing rules: it names no project, and its example text is neutral.
- Round 1's build report says "nothing changed this round", because it stopped on D2. The section is in the working tree now, and the D2 answer is recorded in `decisions.md`.
- Commands run: `git status`, `git diff` and reads of the spec, `decisions.md`, `checks.md`, the gate record and `orienting.md`. I ran no tests, no gate and no `checks.md` section.
