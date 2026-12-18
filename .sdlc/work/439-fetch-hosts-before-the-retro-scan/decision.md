DECISION: READY

**Why:** Round 1 is all PASS. Each of R1–R13 has a test, or a `checks.md` section, that would fail without the change. The one departure from the spec, `--refmap=`, is explained in `plan.md` and the code reviewer judged it correct. The gate is green. The only open item is D1, a default the person can weigh from the landing's question.

**Open items:**
- None. There is no `notes.md`, so no CHANGE is carried over.
- Three reviewers raised style or robustness nits, none of which blocks the landing:
  - the code reviewer's `_tracking()` fallback;
  - a missing argv assertion in the tests;
  - an overlong line in `skills/retro/SKILL.md`, which the test and docs reviewers each flagged.

**Decisions to confirm:**
- CONFIRM: D1: `hosts --fetch` leaves the host's own git transport settings in force (`core.sshCommand`, credential helpers, `remote.<name>.uploadpack`), so a fetch reaches GitHub the way the person's own `git fetch` does. A command named by the host's own git config could still run during the fetch, which is a narrower reading of the intent's "runs no host hook or command". Hooks are blocked: `core.hooksPath` is set to an empty folder, and a test proves no hook runs. The command is run by the person alone, over their own repos, and the code reviewer agreed with the default. Overriding these settings would stop most authenticated remotes from being reached, so the person's yes at the landing is enough.

**For the person at ship:**
- Look first at `scripts/retro.py`: `fetch_host()`, for the refspec and the `--refmap=` handling, then `read_host()` and `_read_at()`, for the newer-of-local-and-remote rule.
- No published interface needs the person's approval. `hosts` stays out of `READ_ONLY` and `ALLOW_RULES`, and no host name or path reaches a figure.

- IMPACT: patch — the retro's host figures get fresher, and the maintainer gets an optional `hosts --fetch`. It only matters in the plugin's own repo, so nobody else has to change anything.
