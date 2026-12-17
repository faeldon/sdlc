VERDICT: PASS

The change does what the spec says on this round. I read the gate's record for round 1 and did not run the gate again. The checks below are my reading of `checks.md`, run as separate commands.

## Notes

- **`vet --strict`**: reports 0 problems, so the repo's artifacts are consistent. That includes the new output-check gaps on this change's own intent, spec and plan.
- **Check "No guard left" (R10)**: I expect it to pass.
  - `scripts/guard.py` and `tests/test_guard.py` are absent (`ls` says no such file for both).
  - `PreToolUse` appears 0 times in `hooks/hooks.json`.
  - `git grep` for `guard\.py` and `user-only guard`, outside `.sdlc/work` and `.sdlc/retros`, matches nothing.
- **Check "Consent and output checks documented" (R11)**: I expect it to pass. Every phrase it greps for appears once:
  - `guide/process.md` has "A plain request is the person's consent to the step it names".
  - `docs/REFERENCE.md` has `**Output checks.** A plain request is your consent` and "The plugin ships one hook".
  - `AGENTS.md` has `**Output checks: \`artifact_gaps()\`.**` and "The plugin's one hook is in".
  - `docs/FEATURES.md` has `**\`output checks\`**` and `**\`Sdlc-ByHand\`**`.
  - `skills/setup/drafts.md` has "the script checks what each step publishes or commits".
  - `docs/CONTRIBUTING.md` has 0 matches for `scripts/guard.py`.
- **Not run**: the person's own checks (the `ask` rule, a by-hand intent, a session with no hook, and the paid `run-cases`) need a live Claude Code session. `tests/test_output_checks.py`, the portable tests and the full suite were not rerun here, because the gate's record covers the suite.

## Evidence

```
$ P=$PWD; uv run --quiet --script "$P"/scripts/sdlc.py vet --strict
$ git grep -n -e 'guard\.py' -e 'user-only guard' -- ':!.sdlc/work' ':!.sdlc/retros'
$ grep -c PreToolUse hooks/hooks.json
$ tr -s '[:space:]' ' ' < guide/process.md | grep -cF "A plain request is the person's consent to the step it names"
$ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF '**Output checks.** A plain request is your consent'
$ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF 'The plugin ships one hook'
$ tr -s '[:space:]' ' ' < AGENTS.md | grep -cF '**Output checks: `artifact_gaps()`.**'
$ tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -cF 'the script checks what each step publishes or commits'
$ grep -cF '**`output checks`**' docs/FEATURES.md
$ grep -cF '**`Sdlc-ByHand`**' docs/FEATURES.md
$ grep -c 'scripts/guard.py' docs/CONTRIBUTING.md
$ tr -s '[:space:]' ' ' < AGENTS.md | grep -cF "The plugin's one hook is in"
$ ls scripts/guard.py tests/test_guard.py
```
