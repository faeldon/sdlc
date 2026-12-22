VERDICT: PASS

- DECISION: [default: spec] (R1) For `fixes [#12](https://github.com/o/r/issues/12)`, only the link text is quoted and the issue URL stays as the link target. Assume that's enough, and check it by hand on GitHub.
  - OPTION: leave it, and add this exact form to the throwaway-repo check beside the word-link one — no code change; issue 12 could close on merge if GitHub follows the link
  - OPTION: also defuse a markdown link to an issue that follows a keyword — closes the gap without waiting for GitHub's answer; it means rewriting the link, which changes what a reader can click
  - WHY: whether GitHub closes an issue through a link can't be told offline, and the builder's note and PERSON line cover only link text made of words

## Notes

**Optional**
- An intent that writes `` `fixes #12` `` becomes ``` `fixes `#12`` ```. By markdown's pairing rules, the code span then ends before `#12`, so the number renders as a live issue link where it was inert code before. There is still a backtick between keyword and number in the raw text, and the spec accepts the split span. Whether GitHub closes the issue is untested, so add this form to the same hand check.

**Done well**
- `_step_delete_branch()` now passes `update-ref` the tip read before the checks ran. That fixes the stopped-refresh case and still refuses a branch that moved afterwards. `verify` runs again on every rerun and handoff, so `c.verified` is always set where it is used.
- `_landed_drop()` finds the first drop commit even after a reworded one. Its tests run the printed command for real.
- The R11 test compares the arguments each script was handed, because the end state alone would miss a lost `--approved`.

**What I ran**
- I read `git status`, the diff outside `.sdlc/work`, the change's documents, the gate record (attempt 2 passed) and the surrounding code in `scripts/closing.py`.
- I ran no tests.
- Several commands exited 75 because the machine's slots stayed short. That included my extra probe of the defusing pattern on more inputs, which never ran. What I say about link and code-span forms comes from reading the pattern, and the verdict doesn't rest on that probe.
