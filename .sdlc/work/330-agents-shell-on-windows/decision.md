DECISION: READY

**Why:** R1–R9 each have code and a test or gate step by the reviewers' account, and all four round-1 reviews are `VERDICT: PASS` with only nits, recorded in `findings.md`. The round gate passed, there is no `decisions.md` and so no open default, and I saw no departure from the spec. The two steps left for a person need a Windows machine or a paid `claude -p` run, so neither stands in for a test the repo could run.

**Open items:** none. No reviewer raised a CHANGE.

**Decisions to confirm:** none.

**For the person at ship:**
- **Agent `tools:` lines:** the eight shell agents in `plugins/factory/agents/` now list `PowerShell` beside `Bash`, so the judging agents get a second shell but no `Write` or `Edit`. You approved this in the spec's *Contracts touched*.
- **Trailer names:** `Sdlc-Calls` and `Sdlc-Tool` can now carry `PowerShell:` names, with no key or format change and `Bash:` names unchanged. This is also approved in *Contracts touched*.
- **Spec questions 4–6** (`runs/spec-questions.md`) were left for you and have no ledger line. The build follows the spec's text on them:
  - The fixture's `PowerShell` shape is assumed, not captured from Windows.
  - `agent` doesn't read a session's tool list.
  - A judge with `PowerShell` counts as having no `Write`.
- **Windows check:** the spec's Verification is still what confirms that the harness offers `PowerShell` and that its results look like the fixture.
- **Seed path (F3):** a build approved from a register id shows no shell line in its question on Windows. This meets R8, which names only `start --for build`.
- **Possibly stale docs:** the docs reviewer was unsure whether `README.md:42` and `docs/REFERENCE.md:125-126`, which say Windows uses Git Bash, still hold for a PowerShell-only machine.

- IMPACT: patch — fixes factory agents having no shell on Windows when PowerShell is the primary shell; nobody on the previous release has to do anything differently.

- UNDONE: `metrics._shell()` misses PowerShell's own cmdlets that write a file (`Set-Content`, `Out-File`, `New-Item`, `Add-Content`): `shell_edits=` stays a lower bound on a Windows host. Worth teaching it once a retrospective shows `PowerShell:` calls on hosts (spec, Alternatives). → seed: Count PowerShell's file-writing cmdlets in shell_edits
- UNDONE: `tests/fixtures/stream-powershell-calls.jsonl` is the assumed shape; replace it with a real Windows capture when the person runs the spec's Verification. → seed: Replace the assumed PowerShell stream fixture with a real Windows capture
