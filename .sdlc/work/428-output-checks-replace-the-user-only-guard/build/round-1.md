I couldn't finish the build: one gate test stays red. The change edits `guide/process.md`, so this repo's setup record (`.sdlc/setup.json`) needs `sdlc.py record` rerun. The installed user-only guard refuses that command when I run it, and that guard is what this change deletes. I didn't work around it, so `tests/test_defaults.py::test_this_repos_setup_record_is_current` fails until you run the command yourself (decision D below). The tree works and everything else I ran passes.

An earlier builder session wrote most of this round. It stopped after this same refusal. In this session I checked its work against the spec, ran the tests by name and ran both acceptance checks. I changed no code.

**Slices built, in `plan.md`'s order:**
1. **Intent gaps (R1, R9):** `artifact_gaps()` and `GAP_STEPS` in `scripts/sdlc.py`. Each gap names the skill step that supplies the missing field.
2. **Spec and plan gaps (R2):** a Tier 2 owes a written spec and plan at ship. A plan the factory is still writing is exempt.
3. **Where the checks run (R3, R4, R7):**
   - `sync` checks before it looks for a tracker.
   - `ship` checks before its first write.
   - `vet` reports each gap as kind `gap`.
   - Test helpers and the four eval fixture intents now write the intent the skill writes, using a shared helper in `tests/intents.py` (R8).
4. **Register entries (R6):** `entry_problems()` checks only the entries `inbox-commit` adds or changes, against `HEAD`.
5. **Close (R5):** checks only before its merge. A resumed close and a dropped change aren't checked.
6. **Metrics (R12, R13):** each step run in your session is recorded as a `step` event with the skill active at the time. `by_hand()` lists the stages that ran outside their skill, and close writes them as an `Sdlc-ByHand` line on the `Close` commit.
7. **Retrospective (R14):** the by-hand counts per stage, and the bug-escape rate split into `hand`, `skill` and `unrecorded`.
8. **Setup's `ask` rule (R15):** `ASK_RULES`, a `readiness` `ask` block, setup's own question (default no), and uninstall removes the rule.
9. **Guard removed and docs updated (R10, R11):**
   - `scripts/guard.py` and `tests/test_guard.py` are deleted.
   - `hooks.json` keeps only the start-of-session update check.
   - The guide, REFERENCE, AGENTS, FEATURES, CONTRIBUTING and setup's `drafts.md` are updated.
   - `checks.md` holds two acceptance checks, **No guard left** and **Consent and output checks documented**.

**Tests:** `tests/test_output_checks.py` is new, with 25 tests. They cover:
- R1 and R2: every intent, spec and plan gap.
- R3 to R7: each step's refusal, and that it writes nothing.
- R8: autopilot's intents and the factory's `seeded_intent()` give no gap.
- R9: `GAP_STEPS` names real skill steps.

Other updates: `test_metrics.py` for step events, `by_hand()` and the trailer read back; `test_retro.py` and `test_bugs.py` for the splits; `test_readiness.py` and `test_setup_lifecycle.py` for the `ask` rule; `test_skills.py`, which now pins the single hook.

**Named runs:**
- Lint and formatting are clean.
- Ten feature test files: 1764 passed.
- Close, ship, register, adoption, factory-agent and eval tests: 474 passed.
- Both `checks.md` sections exit 0.
- The setup-record test fails, as expected (shown below).

**`plan.md`:** its "Departures from the spec" section records what was built differently:
- the existing `_section()` is reused instead of generalising `_nit_section()`;
- `sdlc:drop` counts as a skill that runs close;
- `process.by_hand` also gives recorded and unrecorded counts;
- R2's test uses a neutral spec as its spec-writer fixture, not this change's own spec;
- the eval fixtures gain `origin: self`.

**`notes.md`:** nothing.

- DECISION: [blocking] Run `sdlc.py record` from this change's worktree so `.sdlc/setup.json` matches the edited `guide/process.md`? The installed user-only guard refuses it from my session. Recommend you run `uv run --quiet --script scripts/sdlc.py record` yourself in the worktree, then resume.
  - OPTION: you run `record` in the worktree — the gate goes green with the record made the right way; it needs one command from you
  - OPTION: I write `setup.json`'s hash by hand — no wait; it gets around the guard's refusal and skips `record`'s own logic
  - OPTION: land as it is and record later — nothing to do now; the gate stays red on `test_this_repos_setup_record_is_current`
  - WHY: the guard refuses only my run, not yours, and the spec's contract says a change that edits `guide/` reruns `record`
- DECISION: [default] Count `/sdlc:drop` as opening the close stage in `BY_HAND_OPENERS`? Going ahead with yes unless told otherwise.
  - OPTION: yes — `/sdlc:drop` runs `sdlc.py close` to record a drop, so a drop isn't counted as by hand; the list goes beyond R13's
  - OPTION: no, R13's list as written — matches the spec exactly; every drop is counted as a by-hand close
  - WHY: a drop run through its own skill isn't a stage run by hand
- PERSON: the `ask` rule: in a scratch host with setup's `ask` rule, run `/sdlc:intent` to its yes and see Claude Code ask once, before `sdlc.py new`, and at no other step. The maintainer.
- PERSON: a by-hand intent with `serves:` left out, while a product doc exists: `sdlc.py sync` refuses, naming `/sdlc:intent` Step 1. The maintainer.
- PERSON: `claude --plugin-dir <path-to-clone>` starts with only the update hook, and a shell call that mentions `sdlc.py ship` runs with no refusal. The maintainer.
- PERSON: `skills/setup/drafts.md` changed: run (or skip, with the reason) `sdlc.py run-cases` for the setup cases. It's a paid run. The maintainer.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_output_checks.py tests/test_metrics.py tests/test_retro.py tests/test_bugs.py tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_skills.py tests/test_windows.py tests/test_feature_map.py tests/test_modules.py
$ uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_archive.py tests/test_register_lands.py tests/test_cleanup.py tests/test_ship_ledger.py tests/test_adoption.py tests/test_factory_agent.py tests/test_evals.py
$ test ! -e scripts/guard.py && test ! -e tests/test_guard.py && ! grep -q PreToolUse hooks/hooks.json && ! git grep -n -e 'guard\.py' -e 'user-only guard' -- ':!.sdlc/work' ':!.sdlc/retros'
$ tr -s '[:space:]' ' ' < guide/process.md | grep -qF "A plain request is the person's consent to the step it names" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '**Output checks.** A plain request is your consent' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'The plugin ships one hook' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Output checks: `artifact_gaps()`.**' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "The plugin's one hook is in" && grep -qF '**`output checks`**' docs/FEATURES.md && grep -qF '**`Sdlc-ByHand`**' docs/FEATURES.md && ! grep -q 'scripts/guard.py' docs/CONTRIBUTING.md && tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'the script checks what each step publishes or commits'
$ ! uv run --group dev pytest -q -p no:cacheprovider tests/test_defaults.py::test_this_repos_setup_record_is_current
$ ! uv run --quiet --script scripts/sdlc.py record
```

The last line is the refused `record`. The hook blocked it before it started, with the message: "`sdlc.py record` is a step of /sdlc:setup, a skill only the person starts. Ask the person to start /sdlc:setup themselves; never run a skill's steps by hand." The line above it shows `test_this_repos_setup_record_is_current` failing with `.sdlc/SDLC.md (guide-changed)`, which is the failure I meant to show.
