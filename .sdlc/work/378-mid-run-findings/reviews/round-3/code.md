VERDICT: PASS

## Notes

The one kept change is made. `plugins/factory/README.md:210` now lists "a finding no person has read" among the signals that stop a batch passing itself, just after "an open or assumed decision". This matches `land_signals()` in `landing.py`, which adds `open` only for lines that aren't findings, and gives unread findings their own `finding` signal. The rework adds nothing else to check there.

- NIT: plugins/factory/agents/reviewer-code.md:138: reviewers are told a `- FINDING:` reaches the person at once, but `raised_findings()` reads only `reviews/round-*/`, so one written in a landing review (`reviews/land-<n>/`) is silently dropped. Read those too, or say so in the agent files. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:2720: `amend_spec()` stops at the first blank line after the last item, so a last requirement whose sub-bullets are separated by a blank line would be split by the new item. {robustness S low}

**Done well:** the new README wording is the same as the signal's own string, so someone reading the landing question can find it in the list.

**What I ran:** `git status`, `git diff --stat` and `git diff plugins/factory/README.md`. I also used `grep` and `sed` to read `land_signals()`, `raised_findings()`, `_reply_sources()` and `amend_spec()`. I ran no tests, since the rework changes only documentation. The round's gate record (`build/round-3.gate.md`, scope `round`) is PASS.
