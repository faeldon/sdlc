VERDICT: PASS

## Notes

No Critical or High findings. The change adds a new hold and a stop condition. It weakens no existing control.

**Trust boundaries considered**
- **The diff of a change an agent built**, which is model output. It decides whether `hold_causes()` holds the change.
  - The new hold's paths come from where the running plugin's code sits on disk (`own_paths()` → `_code_roots(True)`). Nothing in the change's tree or the base branch's config feeds them, so a change can't lighten its own hold. That's stronger than `guards`, which comes from the base branch.
  - `changed` is computed once and fed to both the `guards` check and the new check. When there is no base it is `[]`, the same as before for `guards`.
- **Code landed by something outside the run while it is under way**: a landing by hand, an edit, or `claude plugin update`. The digests are taken at `--begin` (`state["code"]`). `run_loop()` compares against them on every pass, including the first pass before `starts()`.
  - On a resumed `--run`, `code_changed` is cleared and checked again (`state.pop("code_changed")`, then the first-pass check). So a resume on changed code starts nothing and ends with the reason.
- **Mixed install, with the factory from the cache and `sdlc` from the clone.** I checked `sdlc_path()` (`factory.py:6698`). It only ever finds `sdlc` beside the factory, either `parents[1]` in place or the cache sibling. So the in-place root `own_paths()` uses and the root the digests use can't disagree in a way that under-holds.
- **Directories left out of the hold.** `defaults/` is read only by setup and drift (`sdlc.py:9449`, `9571`), which no step of a run depends on. No factory script, agent or prompt refers to a core `sdlc:` agent (I grepped for one and found none), so leaving out the core `agents/` and `skills/` is sound.

**STRIDE**
- **Tampering:** the point of the change. A run can no longer land, unseen, the code its own later steps will run.
- **Elevation:** `--by autopilot`, `_env()`, `run_step()` and `take_markers()` are untouched.
- **Information disclosure:** the state gains only relative paths and sha256 values, kept in the git common dir. Nothing is written into a tree.
- **Denial of service:** the only new way to stop is ending a run safely.

**Medium, Low and Info**
- **Info, the `__pycache__`/`.pyc` skip (D1).** Python checks a `.pyc` against its source's mtime and size, not its content. So a planted `.pyc` whose header matches the source could run without the digests seeing it. Only a same-user process with write access to the clone could plant one. That is outside the run's threat model, the same one AGENTS.md states for `--by autopilot`. The builder's default to skip them is sound, since hashing them would end every run.
- **Low, landing while steps are in flight.** A landing by hand while a `train --run` is in flight is noticed only when a step finishes. With nothing parked the loop waits on `FIRST_COMPLETED` with no timeout, so the train's remaining sub-steps run whatever code is on disk until then. The spec accepts this ("once the steps in flight end"), and the cause is outside the run. No fix needed.
- **Info, pre-existing and not this change's.** A change that edits the host repo's `.claude/settings.json` (hooks or permission rules) changes what later agent sessions of the same run load once it lands. It isn't "the plugin's own code", so it sits outside this intent. A repo that cares would put `.claude/` in `[review] sensitive` or `guards`. I'm not filing it as PREEXISTING, because it depends on how the repo is set up rather than being a defect in code that exists today.

**What's done well:** the hold sits in `hold_causes()`, which `finish()` runs before `stage: test`. So a held change never reaches `land-check`, `ship`, `close` or the `_own_script()` and `_handoff()` handoffs. Paths and keys are POSIX, and the hashing uses `read_bytes()`, so there's no text-mode or Windows issue.

**What I checked and ran**
- Read `intent.md`, `spec.md`, `decisions.md`, the full diff and `build/round-1.gate.md` (PASS, `./check.sh`, exit 0).
- Read `sdlc_path()`, `FACTORY_ROOT`, `run_loop()` and the factory's references to paths outside its own folder.
- Ran the change's new autopilot tests in the foreground: `pytest tests/test_autopilot.py -k "own_paths or running_code or …"` passed, 12 of 12.
