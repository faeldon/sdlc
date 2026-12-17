VERDICT: PASS

The change does what the spec says on the paths I could run. The tests for the output checks pass, and I expect both `checks.md` sections to pass. I could not run `sync` by hand in a scratch repo, because the old guard hook blocked it (details under Notes).

## Notes
- **End-to-end path.** The spec's path is a by-hand `sdlc.py sync` on an intent that lacks `serves:`, which should refuse. I ran the closest path the change's own tests exercise: `tests/test_output_checks.py`, 39 passed. It covers R1–R9, including the sync refusal, the ship refusal, close before and after its merge, the register refusals, `vet`, and `GAP_STEPS` against the skills.
- **Hook that refused.** My scratch-repo `sdlc.py sync` call was refused before it ran. The refusing hook was the guard still loaded in this session from the installed plugin copy, not from the worktree. Its message was "`sdlc.py sync` is a step of /sdlc:intent or /sdlc:ship or /sdlc:spec or /sdlc:triage, a skill only the person starts…". The worktree's `hooks/hooks.json` has only the `SessionStart` entry, so the change removes this hook. I did not work around the refusal. I cite that call below as one I never ran to completion, not as evidence.
- **Gate.** `build/round-1.gate.md` records a green `./check.sh` (Attempt 1, exit 0). I did not rerun it.
- **checks.md, section "No guard left".** I expect it to pass. `scripts/guard.py` and `tests/test_guard.py` are absent, and `hooks/hooks.json` has no `PreToolUse`. The same `git grep` finds no `guard.py` or `user-only guard` outside `.sdlc/work` and `.sdlc/retros`. I ran the exact one-liner and it exited 0.
- **checks.md, section "Consent and output checks documented".** I expect it to pass. I ran its grep chain against the docs and it exited 0.
- **Not run.** The person's checks (the `ask` rule in a scratch host, a by-hand intent in a live session, the `claude --plugin-dir` startup) and the paid skill cases.

## Evidence
```
$ test ! -e scripts/guard.py && test ! -e tests/test_guard.py && ! grep -q PreToolUse hooks/hooks.json && ! git grep -n -e 'guard\.py' -e 'user-only guard' -- ':!.sdlc/work' ':!.sdlc/retros'; echo rc=$?
$ tr -s '[:space:]' ' ' < guide/process.md | grep -qF "A plain request is the person's consent to the step it names" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '**Output checks.** A plain request is your consent' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'The plugin ships one hook' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Output checks: `artifact_gaps()`.**' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "The plugin's one hook is in" && grep -qF '**`output checks`**' docs/FEATURES.md && grep -qF '**`Sdlc-ByHand`**' docs/FEATURES.md && ! grep -q 'scripts/guard.py' docs/CONTRIBUTING.md && tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'the script checks what each step publishes or commits'; echo rc=$?
$ uv run --group dev pytest tests/test_output_checks.py -q -n "${SDLC_CPUS:-2}"
```
