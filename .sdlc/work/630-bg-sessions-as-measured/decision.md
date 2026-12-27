DECISION: READY

**Why:** The change rewrites one README paragraph, as the intent asks. Both reviewers PASS it, and the gate record is `GATE: PASS`. The false "worktree of its own" claim is gone. The measured facts carry the version and date, and the figures are labelled as one sample. The `keep` verdict and the `flag:--bg` marker are untouched. No code, test or setting changed, and there is no `decisions.md`.

**Open items:**
- None. Two NITs (the long sentence at README.md:1267, and "one-word" at :1272) are both recorded as `minor` in `findings.md`.

**Decisions to confirm:**
- None. There are no blocking decisions and no open defaults.

**What the person should see at the landing:**
- SHOWN: The figures (26% more input tokens, 7.6% more cost, "one-word prompt") come from the intent's wording alone. The spike notes `.sdlc/reports/notes/2026-12-27-11.md` weren't in the worktree, so neither the builder nor the reviewers could check them. The docs reviewer also noted the intent says "one small prompt" where the README says "one-word", and the README may be more specific than the record.
- SHOWN: The gate's mirror warned that its Actions budget runs out today (2026-12-27). The build itself is not affected.

**A check only the person runs:**
- PERSON: Compare the README paragraph's 26% and 7.6% figures and the "one-word prompt" wording with your spike notes before landing. You run it, because only you hold those notes.

**For the person at ship:**
- Look first at `plugins/factory/README.md`, *Why each agent is a `claude -p` of the factory's own* (about lines 1260–1275). That is the only prose change; the other addition is the change's own `checks.md`.
- No published interface is touched.

- IMPACT: none — documentation prose only; nothing anyone receives changed.

**Undone items:** `notes.md` doesn't exist and the builder wrote no `notes.md` lines, so there are no unticked items to dispose of.
