VERDICT: PASS

## Notes

I read each check in `checks.md` and did not run any. The landing's own `accept` record, `build/land-accept.md` attempt 3, shows all five passing on build 077f01f6, which is the current HEAD. Each is a `grep -F` of the shipped prose, so I expect each to exit 0 against the code as it stands.

- **Setup asks the landing question:** I expect it to pass. The strings it looks for are in `drafts.md` Step 2 (`pr-check --setup`, the `(local / pr)` question, the "never on a repo tracked locally" scope, `unknown (<its why>)`, the three fact lines, and "propose no answer" when `recommend` is null).
- **A refused pr writes nothing:** I expect it to pass. The R9 sentences are there, and the land-accept record shows it exiting 0.
- **Either answer is written:** I expect it to pass. The Step 3 sentence writes `land` for either answer, and also `register.backend = "issues"` on a first setup.
- **No bare pr-check offer:** I expect it to pass. `SKILL.md` names `pr-check` once, in its single `allowed-tools` rule, and Step 6 carries the new "attribution and landing answers" sentence.
- **The docs name the landing question:** I expect it to pass. The strings are in REFERENCE.md, CONTRIBUTING.md, README.md and AGENTS.md.

The setup case (`run-cases`) is a paid run and is the person's. I did not run it.

## Evidence

The gate record `build/round-2.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, `Scope: round`). I did not rerun the gate.

I ran two things from the worktree:

- **`sdlc.py readiness`:** on this repo, which is `archive.target = "github"` with no `[git] land`, it printed `complete: false` and a `land` item with status `missing` and detail `not chosen: setup asks whether changes land through pull requests`. This matches the spec's Verification line and R1.
- **`sdlc.py pr-check --setup`:** against the real GitHub remote, read-only, it printed the usual prerequisites plus `facts`, `recommend` and `assumed`.
  - `facts` was `requires_pr: false`, `protected: false`, `organisation: true`, `authors: 1`, `capped: true`, `why: {}`, `base: main`, `days: 90`.
  - `recommend` was null, with `recommend_why` "a full page of commits leaves the team's size unknown". That is right under R4. A capped count is only a lower bound, and the other terms are false, so the result is undetermined.
  - `assumed` was `{}`, since a config exists.
  - The `base branch` prerequisite showed `unmet` because local main is ahead of origin. That is this machine's state, not the change's.

I also ran the spec's named subset, `pytest tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_pull_request.py -k "land or nudge or pr_check"` with two workers. All 87 tests passed.
