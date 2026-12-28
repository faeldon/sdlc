DECISION: READY

**Why:** The change bumps all six pins to checkout v7.0.1 and setup-uv v10.4.2, and each setup-uv step sets `prune-cache: true`. A new cross-workflow test enforces the rule `gate.yml`'s comment states. All five reviewers returned PASS, and the gate (`./check.sh`) is green. The security reviewer checked both new SHAs against upstream with `git ls-remote`. The two `checks.md` checks cover the pins and `prune-cache`, which only a revert could break, and the test reviewer and behaviour check each read them, though neither ran them.

**Open items**
- None. The one nit (`split_pins` repeats the `unpinned` parsing) is recorded as `minor` in `findings.md`.

**Decisions to confirm**
- None. There is no `decisions.md` and no open default.

**SHOWN**
- SHOWN: `check.yml`'s two checkout steps don't set `persist-credentials: false`, unlike `gate.yml`'s — the security reviewer rated it low: the token is read-only and no step there pushes. It is outside this intent and not raised as a finding.
- SHOWN: The `./check.sh` gate record (`build/round-1.gate.md`) is the evidence for the full suite — no reviewer reran it.

**PERSON**
- PERSON: After landing, copy the new `.github/workflows/gate.yml` to the gate mirror's `main`, James. Until then the remote round gate refuses the mirror's different copy and falls back to the local gate. This is an operational step on a repo outside this one. It doesn't stand in for a test the repo could run, so it is no reason to escalate.
- PERSON: After `main` has the new versions, confirm Dependabot closes #223 and #346.

**For the person at ship**
- Look first at `tests/test_ci.py` (`split_pins` and its two tests), then at the pin lines in `.github/workflows/check.yml` and `gate.yml`.
- Reviewers' diff summaries differ: the behaviour check lists `inbox.md` among the touched files, and the builder's report doesn't mention it. Check that diff entry is the expected register change.
- No published interface is touched beyond the workflow pins. The intent's *Contracts* section is unchanged: full-SHA pins with `# v<tag>` comments, and `contents: read`.

- IMPACT: none — only CI workflow pins and a test changed, and nothing a release consumer receives is different.

There is no `notes.md`, so there are no undone items. No irreversible paths were named, so there is nothing to recover.
