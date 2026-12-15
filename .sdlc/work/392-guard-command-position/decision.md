DECISION: READY

**Why:** Every requirement, R1–R9, has a test or a `checks.md` check that would fail without it. All four round-1 reviewers returned PASS, and the gate record is green. The scanner only narrows how a step is found. A scanner bug refuses a call and never lets one through, and nothing says `allow`. No Critical or High finding is open, and no blocking decision is unticked.

**Open items:** none. The reviewers' nits are minor.
- `scripts/guard.py:~125`: two `except` clauses that do the same thing. (code)
- `scripts/guard.py:~176`: no test pins the `${x:-$(…)}` case. (code)
- `tests/test_guard.py:395`: no case for `pwsh` heredocs or for `exec` and `timeout` as wrappers. (test)
- `docs/REFERENCE.md:564`: needs the word "literal" before `eval "…"`. (docs)

**Decisions to confirm:**
- SETTLED: D1: Spec Design step 2 requires a cheap exit before the scanner (R7). `NAMED_RE` is that exit, widened to take in the backslash-newline and quoted-step forms R2 names. It never narrows `STEP_RE`, which stays unchanged for `guarded()` and PowerShell (R5, R6). The code review found it "wide enough to include every pair the scanner can find". The wider filter only means the scanner sees more calls, so the failure direction is still a refusal.
- SETTLED: D2: Intent line 50 says a string fed to a shell must stay refused. Matching a piped shell on its text keeps today's refusal, so it opens no new way past the guard. The test round found R2's shell-fed cases, here-strings and heredocs included, denied outside their skill.

**For the person at ship:**
- **Look first at `scripts/guard.py`:** `decide()`, `run_steps()`, `_scan()` and `NAMED_RE`. Then look at the `docs/REFERENCE.md` bullet "Where a step is matched".
- **Try it:** run the Verification steps by hand in a session with the plugin read in place. A mention in a quoted heredoc must run, and `sdlc.py inbox-commit` run by hand must be denied.
- **Python version:** the behaviour reviewer found `run_steps` falls back to the old text match under Python 3.9, because of `zip(strict=)`. The hook runs through `uv run`, which uses `requires-python >=3.11`, so this doesn't affect it.
- **Published interfaces:** the change touches the user-only guard contract. The approved spec's *Contracts touched* names it and says the decision after a step is found is untouched. The refusal wording is unchanged.

- IMPACT: patch — the guard stops refusing calls that only mention a step. Anyone holding the previous release gets fewer false refusals, and nothing they run changes.

- UNDONE: A shell reached by a path the scanner doesn't follow still gets past the guard, as the docstring says: `xargs sh -c`, `find -exec sh -c`, a `python -c "os.system(…)"`, a shell named outside `SHELLS`. Each was let through by today's text match only when its text named the step; worth a look if one shows up in a transcript. → dropped: this is the documented "helpful model, not an adversarial one" bar in the spec's Contracts touched. It needs action only if a transcript shows one.
- UNDONE: `bash <<'EOF'` whose body holds an unmatched apostrophe (`don't`) can't be scanned as commands, so the whole call falls back to `RUN_RE`: a plain-form run in a command position is still refused, while a run `RUN_RE` doesn't cover (behind `sudo`, say) passes. Following a quoted body line by line, as bash's own reading of the script does, would close that. → seed: Guard: scan a quoted heredoc body fed to a shell line by line
- UNDONE: pre-existing: [context] docs/REFERENCE.md:~574: the refusal text tells the model to ask the person to start the owning skill. That is correct for a real run, but it is the wrong advice for a mention. The new matching makes this case rarer, so it is not this change's to fix. → nit: docs/REFERENCE.md: Reword the guard's refusal advice so it doesn't send the model to ask for a skill when it only mentioned a step {docs S low}
