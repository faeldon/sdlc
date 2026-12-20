VERDICT: PASS

The R30 section is in `plugins/factory/prompts/orienting.md`. R30 is the requirement the person's direction produced (D2). It is covered by the `## One change or several` section of `checks.md`, which is an acceptance check, not a suite test. That is the right form, because only reverting the wording could fail it.

## Notes

- **R30 matches the prompt.** `### One change or several` sits directly before `### Landing now or waiting`, in the *Reading and judging* part. It says what the person directed:
  - Decide before filing a seed or drafting an intent.
  - Keep parts together when they would pass or fail together.
  - Split only where one part's open calls, contract or sensitive-path risk, or need for the person's eyes at landing would hold the others back.
  - Size alone is never a reason, and small related parts like nits stay grouped.
  - Landing joins a split back into one train, so a split costs reviews and stops but not gates.
  - I found no contradiction with the person's words.
- **The check would fail without the change.** I read the section against the prompt text and did not run it. Every phrase it greps is in the prompt, and the multi-word ones are matched after `tr -s '[:space:]' ' '`. The check therefore survives a rewrap, which is what I looked for in the phrases that cross a line break (`need for the person's eyes at landing`, `pass or fail together`). It uses `grep` and `tr` only, and it leaves the tree unchanged. The `-x` heading match fails if the section is removed.
- **The gate was green.** The gate record, `build/round-1.gate.md`, says `GATE: PASS`. Attempt 1 failed with `1 failed, 6511 passed, 68 skipped in 238.04s (0:03:58)`. Attempt 2 passed with exit 0, and the record shows the gate's validation passing. I did not run the gate or any test myself. The first command I tried exited 75 for lack of machine slots, and the same read-only command ran on the retry.
- **The extra instruction beyond the direction is harmless.** The prompt's last sentence has the supervisor say which it chose, and why, when it shows the person the seed or the intent. The person's words don't include it. It is consistent with the show-before-write flow, so I did not raise it.
- **Wording nit.** `- NIT: plugins/factory/prompts/orienting.md:75: "A split is cheaper than it looks" slightly overstates the person's "costs reviews and stops but not gates"; the sentence's own tail says it right {style S low}`
