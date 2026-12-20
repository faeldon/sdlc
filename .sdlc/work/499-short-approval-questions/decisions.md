# Decisions

- [x] D1 (security round 1, default): Should the short build/seed question warn when `factory.toml`'s `mode` widens what agents may do (`bypassPermissions`, `dontAsk`)? Assuming no, as spec R3 says. → decided: the assumed default, confirmed
  - OPTION: no, keep R3 as written — the short form stays the same on every run, and only the base branch sets the mode (`_mode()`), so a change can't widen its own agents. The cost: someone who never opens the details never sees that agents run with no permission prompts.
  - OPTION: add a `⚠ ` line only when the mode is `bypassPermissions` or `dontAsk` — a cheap test of a value `start` already has, and R3's fixture uses the default mode so its test still passes. The cost: one more line on every run in such a repo, which works against "the same on every run stays out".
  - WHY: the person sets the mode on the base branch on purpose, and the approved spec names the permission mode as something to leave out. The person should still hear that this is now one answer away.
  - REASON: policy
- [x] D2 (approver round 1, look): plugins/factory/scripts/factory.py: `start` question, the permission mode — D1 is a policy default that only the person can decide. → decided: accepted as built
  - RISK: low: agents may run unprompted in a permissive-mode repo without the short question saying so, though the details still show it.
