I found why both runs came back `environment` and fixed it. Nothing is committed. The named tests pass (84 in `tests/test_evals.py` and `tests/test_update.py`) and lint is clean. I started a full gate run but stopped it while it was still queued for a slot (that's the exit 144). So no whole-suite run happened here; the factory's own gate will do it.

## What the traces show

Every kept ship trace since 2026-11-20 shows the same two sandbox failures. Each case's failure came from something different:

- **Git doesn't start in the sandbox.** `/usr/bin/git` is macOS's xcrun stub. The sandbox blocks it from reading `/Library/Developer/CommandLineTools` and from writing its cache, so every run prints `xcode-select: Failed to locate 'git'`, passing or not. A session gets past it only by finding `/opt/homebrew/bin/git` on its own. A case's setup script can't change the session's `PATH` or what the sandbox lets it read, so this can't be fixed from the case.
- **`sdlc.py status` crashed on its first call.** `in_place()` checked `(PLUGIN_DIR / ".git").exists()`. The sandbox refuses that read, and Python 3.12 raises `PermissionError` instead of answering. Ship's first command was a traceback.
- **`ship` (both runs):** after those two failures the session found no other git and stopped before `preflight`. That really is the sandbox.
- **`ship-open-finding` (both runs):** the session got past the sandbox and reached its approval question. It failed `asks-the-question` because it correctly judged the fixture's planted F1 `wrong`: `drafts.py` has no rename, and line 12 is blank. That is the fixture's fault, not ship's or the sandbox's. It was still labelled `environment`, because any failed run with the git error anywhere in its trace got that label, and every run here has it.
- **Open question:** `ship-behaviour` did not pass by never reaching ship's first command. Its traces show `preflight` running.

## Slices built (plan in `plan.md`)

1. **`in_place()` no longer crashes.** If reading the plugin's `.git` is refused, it answers "in place", so nothing is checked or reported. A missing `.git` still means not in place.
   - Test: `test_an_unreadable_git_is_read_in_place` failed first with `PermissionError`, then passed.
2. **`environment` now means the run never got past the sandbox.** A failed run gets that label only if the git error appears and no later `sdlc.py` call came back without an error. A run that got past it fails on its graders instead.
   - Test: `test_a_run_past_the_sandbox_is_not_environment` failed first at the "past" assertion, then passed. The existing environment test still passes.
   - On the real traces: runs 6 and 7 `ship` stay `environment`; runs 6 and 7 `ship-open-finding` become `failed`, naming `asks-the-question`.
3. **The open-finding fixture now plants a real bug.** It adds its own `drafts.py`, where `reopen()` uses `pop`. F1 now says "Reopening a draft deletes it", with `drafts.py:11` as evidence. The grader also accepts `fix F1, then commit this`. The existing fixture tests build it and run `vet --strict` on it.
4. **`docs/CONTRIBUTING.md`** now says what `environment` means.

`plan.md` was written before the code, and the build matches it.

**Left in `notes.md`:** git still doesn't start in the cases' sandbox. This is a harness problem the cases can't fix.

- DECISION: [default] Fix this in `sdlc.py` (`in_place()`, the `environment` rule) and in the fixture and grader, instead of the setup script or ship's skill as the Approach expected. Going ahead with this.
  - OPTION: sdlc.py, fixture and grader — the problems found are in these places; the setup script can't reach the session's `PATH` or what the sandbox can read
  - OPTION: setup script only — can't fix the git stub or the crash, and leaves the mislabelling
  - WHY: the Outcome asks for failures that name a grader, and only the label rule and the fixture give that
- DECISION: [default] Treat a `.git` that can't be read as in place, so the update check is skipped. Going ahead with this.
  - OPTION: in place — no network call and nothing reported; something is there that can't be read
  - OPTION: not in place — runs the update check, which the sandbox's network block makes fail anyway
  - WHY: when it can't tell, the answer that does and reports nothing is the safe one
- DECISION: [default] `ship-open-finding`'s grader accepts both `then review again?` and `fix F1, then commit this`. Going ahead with this.
  - OPTION: accept both — either way the open finding is fixed before any commit; `fix` is ship's own rule for a small fix in a file the diff already changes
  - OPTION: `then review again?` only — fails a session that follows ship's rule for small fixes
  - WHY: what the case checks is that an open finding blocks a bare commit
- PERSON: run `factory.py cases 267` (a paid run, at most $5) and check that `ship` and `ship-open-finding` come back passed, or failed with a named grader, not `environment`; the maintainer.
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_evals.py tests/test_update.py -q -n auto && uv run --group dev ruff check scripts/sdlc.py tests/test_evals.py tests/test_update.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_evals.py tests/test_update.py

I fixed the one failure in the round-1 gate. The test now passes on its own; I didn't run the whole suite again, so the next gate is the check. The other 4,530 tests passed in round 1.

**What failed:** `tests/test_retro.py::test_a_hosts_retrospective_never_mentions_the_cases`. The test fails on any output key that contains "cases". One key was a doc's absolute path, `…/worktrees/267-ship-cases-environment/guide/review.md`, and this change's worktree name contains "cases". So the test failed because of the folder name; the retrospective itself said nothing about the cases.

**Fix:** the test now checks only the last part of each key, so `review.md` here. A key that really names the cases is still caught. The change is in the test only, not in the gate's settings.

`plan.md` now lists the `tests/test_retro.py` change. `notes.md` is unchanged.

No new decisions this round.

## Evidence

$ uv run --group dev pytest tests/test_retro.py::test_a_hosts_retrospective_never_mentions_the_cases -q && uv run --group dev ruff check tests/test_retro.py && uv run --group dev ruff format --check tests/test_retro.py
