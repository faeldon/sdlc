DECISION: READY

**Why:** Both Outcome items are built. `_git_call()` now pipes stdout and sends stderr to `DEVNULL`. Its new test failed with `UnicodeDecodeError` when `capture_output=True` was put back. The build skill's `argument-hint` names `--without-spike`, and `SKILL.md` is 31,464 bytes against its unchanged 31,500 budget. Round 1 is all `VERDICT: PASS`, there is no open CHANGE, and `decisions.md` has no open line. I found no `notes.md`, and the two nits are `minor`, below the filing bar.

**Open items:** none.

**Decisions to confirm:** none.

**Acceptance check** (`checks.md`, *The build skill's hint names --without-spike*):
- **Rewrite against `"$SDLC_BASE"`?** No. The check is positive: it greps one frontmatter line for a phrase the base doesn't have, and a revert would fail it. A comparison against the base would add nothing.
- **Whitespace-join rewrite?** It isn't needed to land. `argument-hint:` is a single line, and the check isn't negated, so it can still fail.
- **What could break it when stacked:** another change in the train that rewraps that line or splits the phrase. If that worries you, use `grep '^argument-hint:' … | tr -s '[:space:]' ' ' | grep -qF '…'`. That is optional.

- SHOWN: The description cut in `plugins/factory/skills/build/SKILL.md` line 3 trims wording only: "plans and implements" became "implements", and "with sdlc-factory installed, as many times as there are changes to build" became "once per change". The code reviewer raised the missing "plans" as a low-value nit. It matches the intent's allowance and drops no rule.
- SHOWN: The remote gate reported that its GitHub Actions budget runs out around 2026-12-28. Gates fall back to local after that.

- PERSON: none.

**For the person at ship:**
- Look first at `plugins/factory/scripts/factory.py: _git_call()`, which is the `subprocess.run` call and its docstring clause.
- Then look at `tests/test_git_reads.py::test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8`.
- Last, look at `argument-hint` and `description` in `plugins/factory/skills/build/SKILL.md`.
- No published interface is touched. The flag `--without-spike` was already documented in the READMEs and `docs/REFERENCE.md`.

- IMPACT: patch — the factory no longer raises on a git error message that isn't UTF-8, and the build hint now names an existing flag.

There are no unticked `notes.md` items, so there are no `- UNDONE:` lines. The diff touches no irreversible path the prompt named, so there are no `- RECOVER:` lines.
