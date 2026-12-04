I added `--retire <id> <reason> [why]` to `/sdlc:idea` and `/sdlc:bug`. The new test and the skills, feature-map and nothing-local test files pass. Nothing is committed, and I didn't run the whole suite; that is left to the gate.

## Slices built

1. **Red: new test.** `test_retire_is_a_flag_in_both_skills` in `tests/test_skills.py` checks each skill. I watched it fail on both skills at the argument-hint check. That run's exit code went through a pipe to `tail`, so the real code wasn't recorded (see Evidence).
2. **Idea skill (`skills/idea/SKILL.md`).**
   - The argument hint and description name `--retire <id> <reason> [why]`.
   - Step 0 reads `--retire` first, before `--themes` and a bare id. The words `themes` or `retire` on their own still file a new idea.
   - Step 2's new bullet goes straight to the retirement with no edit-or-retire question. It takes an idea's reasons (`duplicate`, `superseded`, `declined`) or a nit's (`duplicate`, `stale`, `wontfix`).
   - A missing or wrong reason is asked for from that kind's list. A missing `why` is also asked for.
   - A `[bug]` is pointed to `/sdlc:bug --retire`.
3. **Bug skill (`skills/bug/SKILL.md`).**
   - The same hint and description wording. The description sentence matches the idea skill's word for word, apart from naming its own question (retire-or-retag).
   - Step 0 now has a written "What the argument is" order, which it didn't have before: `--retire`, then a bare id, then a report path, then a new bug.
   - Step 2's bullet takes only a bug's reasons (`duplicate`, `not-a-bug`, `wontfix`, `cant-reproduce`), and points an `[idea]` or `[nit]` to `/sdlc:idea --retire`.
4. **Docs.** `README.md`, `docs/FEATURES.md` and `docs/REFERENCE.md` now name the flag. REFERENCE also says a bare id still asks whether to edit (or retag) or retire.

The approval question, both WAIT steps, Step 5's `inbox-commit <id> --reason` call, the `Bash` rules and `sdlc.py` are unchanged.

## What the new test proves

For each skill, the test checks that:
- the hint names `--retire <id> <reason> [why]`, and the description uses the same shared wording;
- the argument order reads `--retire` before "an entry's id alone";
- the `--retire` bullet says it asks no other question;
- the bullet lists all of its own kind's reasons and none that belong only to the other skill;
- the WAIT still asks `Remove <id> from .sdlc/work/inbox.md as <reason> and commit it as "Retire <id>"?`.

The existing tests still cover one WAIT per skill, each bash command having its rule, the preview names and the feature map.

## plan.md

The change is Tier 1, but I wrote `plan.md` because it touches six files. The build followed it. I left the eval fixtures alone: the `idea` case files a new idea and never mentions retiring, and adding a new paid case for a wording change that a test can pin seemed out of proportion.

Nothing was added to `notes.md`.

## Decisions

- DECISION: [default] A bare id still offers retire as well as edit (or retag). Going ahead with that unless told otherwise.
  - OPTION: keep offering retire — nobody who retires by bare id today has to change; the edit-or-retire question stays for a bare id
  - OPTION: edit (or retag) only — each argument does one thing; anyone used to retiring by bare id must learn `--retire`
  - WHY: the intent's Outcome lists only additions, and the Constraints keep the existing paths; dropping retire from a bare id would remove behaviour nobody asked to remove.
- DECISION: [default] No `--retag` flag on `/sdlc:bug` in this change. Going ahead without it unless told otherwise.
  - OPTION: leave it out — matches the intent's Outcome and Affected; retagging stays on the bare-id path
  - OPTION: add `--retag` now — every action besides filing gets a flag; it widens the scope past what the intent describes
  - WHY: the intent asks this only as an open question, and its Outcome names only `--retire`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_skills.py -q -k retire_is_a_flag 2>&1 | tail -5; echo "exit: $?"
tests/test_skills.py:359: AssertionError
FAILED tests/test_skills.py::test_retire_is_a_flag_in_both_skills[sdlc:bug]
FAILED tests/test_skills.py::test_retire_is_a_flag_in_both_skills[sdlc:idea]
2 failed, 498 deselected in 0.53s
exit: 0

(The red run: `$?` there is `tail`'s exit, not pytest's. The failures it printed are the evidence.)

$ uv run --group dev ruff format --check tests/test_skills.py; echo "exit: $?"
1 file already formatted
exit: 0

$ uv run --group dev ruff check tests/test_skills.py; echo "exit: $?"
All checks passed!
exit: 0

$ uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -3; echo "exit: ${pipestatus[1]}"
518 passed in 1.24s
exit: 0

$ uv run --group dev pytest -q tests/test_skills.py -k retire_is_a_flag 2>&1 | tail -1; echo "exit: ${pipestatus[1]}"
2 passed, 498 deselected in 0.05s
exit: 0

$ git status --short
 M README.md
 M docs/FEATURES.md
 M docs/REFERENCE.md
 M skills/bug/SKILL.md
 M skills/idea/SKILL.md
 M tests/test_skills.py
?? .sdlc/work/238-retire-flag/
exit: 0

I changed no code this round: the four tests that failed the round 1 gate all pass when rerun by name, and this change doesn't touch them.

**What the gate showed.** `./check.sh` ran for 1276 seconds (about 21 minutes) and finished with 4 failed, 4197 passed. All four failures were timeouts:
- `tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other[1]` and `[2]`
- `tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes`: "the gate never started" within its startup window
- `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses`: `autopilot --run` timed out after 600 seconds

**Why it isn't this change.** This change edits only two skill files, three docs and one new test in `tests/test_skills.py`. `git diff` shows nothing changed under `plugins/`, `scripts/` or the three failing test files. Rerun on their own, the four tests pass in about 26 seconds. The machine's 15-minute load average when I checked was about 9, against about 2.7 for the last minute, so it was likely busy while the gate ran. These tests wait on subprocesses with fixed time limits, which is probably why they failed. I haven't confirmed that cause.

**Not run:** the full suite. The gate runs it again on this round.

`plan.md` is unchanged and nothing was added to `notes.md`.

- UNTESTABLE: none

## Evidence

$ tail -60 .sdlc/work/238-retire-flag/build/round-1.gate.md
FAILED tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other[1]
FAILED tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other[2]
FAILED tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes - Ass...
FAILED tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses
4 failed, 4197 passed, 29 skipped in 1275.45s (0:21:15)
exit: 0

$ git diff --stat -- plugins scripts tests/test_factory_gate.py tests/test_train.py tests/test_autopilot.py; echo "exit: $?"
exit: 0

$ uv run --group dev pytest -q "tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other" tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses 2>&1 | tail -2; echo "exit: ${pipestatus[1]}"
4 passed in 25.83s
exit: 0

$ uptime
 8:27  up 11 days, 20:19, 2 users, load averages: 2.65 5.28 9.19
exit: 0
