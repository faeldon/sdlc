All 15 requirements are built and the full gate passed. Writing up the round's report:

# 708 — round 1 build report

## Slices built

1. **Config keys (R1, R3).** `[git] pr_checks` (a list of check names) and `[commands] pr_rest` are added to `CONFIG_KEYS` in `scripts/sdlc.py`. A value that isn't a list of names gets a warning. Setting `pr_checks` without `[git] land = "pr"` also gets a warning ("nothing reads it"). `config` doesn't show `pr_checks` until it is set. `.sdlc/setup.json` was re-recorded with `sdlc.py record`.
2. **Reading the mode (R2).** `landing.gate_checks()` and `landing.pr_gated()` read the base branch's committed config only. A train begun `--way direct` is never gated this way.
3. **Gate at the tip (R4, R5).** In factory.py, `gate --land` under the mode runs the leak scan and then `pr_rest`, recorded as `Scope: pr_rest`. With `pr_rest` unset it records a PASS from the leak scan alone (`landing.PR_SCAN_ONLY`). It never runs `check`, `land_remote`, `land_rest`, a reused round gate or `bisect_check` there. A red remainder is bisected by `pr_rest` itself (`train._ungated`, `_train_gate`, `_named_gate`, `bisect_for`). `train.covers(gate, pr_gated)` counts a `pr_rest` pass only while the mode is on.
4. **Reading the checks (R6, R14).** In `trackers/github.py`, `check_runs()` reduces the PR's check rollup to one word per check name, and `proposal_of()` returns it as `check_runs`. In closing.py, `pr_gate()` and `_say_pr_gate()` give `close --check` its `pr_checks` and `pr_gate` (`passed`, `red` or `waiting`; a missing or unknown check waits, never passes). The R14 nit: `_listed_tip()` matches `refs/heads/<branch>` exactly, shared by `_remote_tip`, `_base_line` and `pull_base`.
5. **The wait step (R7–R10).**
   - A red check on an open pull request runs `_pr_red`. It sets the member back to `live` with `reproposes`, and writes a vouched `Scope: pr` FAIL naming each failing check.
   - A merge whose named checks didn't all pass is never finished. It stops for `/sdlc:close NNN`.
   - The patched change goes back to the same pull request through close (`_pr_propose` with `again`).
   - Autopilot's train, or a halted patch round, stops through `_open_pr_stop` instead of putting back a change whose pull request is open.
   - `_train_eject` refuses such a change, and `train --stop` leaves it proposed.
   - `MEMBER_LIFECYCLE` declares the new move `proposed → live` (`land --close`).
6. **The `gate=pr` kind (R11).** It is added to `GATE_KINDS`, `metrics.LANDED_GATES` and `gate_kind`. Retro leaves `pr_rest` attempts out of `check`'s median.
7. **`pr-check` and the question (R12, R13).** The tracker's `required_checks()` reads rulesets, then classic protection. `pr-check` adds a `required checks` line (`met`, `unmet` or `unknown`), and `land-check` refuses until it says `met`. The landing question and its short form say the change is gated by its pull request's checks, and name the local remainder.
8. **Docs (R15).** REFERENCE.md gets a new section and config lines. Also updated: CONTRIBUTING.md (the tracker interface), the factory README, `land/pr.md`, and PROCESS.md's member diagram. `checks.md` has one section, *docs name the pull-request gate*.

## Tests added

- `tests/test_land_pr.py`: R2, R3, R4, R5, R7, R8, R9, R10, R12 (land-check's refusal), R13, plus a forged unvouched record.
- `tests/test_pull_request.py`: R6, R12, R14.
- `tests/test_archive.py`, marked portable: the parsing of `check_runs`, `pr_gate`, ruled checks and protected checks.
- `tests/test_sdlc.py`: R1.
- `tests/test_metrics.py`, `tests/test_retro.py`, `tests/test_land.py`: R11.
- `tests/test_train_lifecycle.py`: the new declared move.
- `tests/fake_gh.py` answers GitHub's classic protection endpoint.

## Proof each test can fail

In each case I broke the code with an Edit, ran the named test, saw it fail on its assertion, restored the code with an Edit and saw it pass again.

- **R1:** dropped the list check in `_apply_config`; the config-warning test went red.
- **R2:** ignored `land` in `gate_checks`, and separately ignored `way == "direct"`; `test_pr_gated_is_read_from_the_base_branch_alone` went red each time.
- **R3:** made the gated branch fall through to `check`; the leak-scan-alone test went red.
- **R4:** wrote `if gated and False` in `_gate_step`; the leak-scan-and-`pr_rest` test went red, because `check` ran.
- **R5:** made `covers()` ignore `pr_gated`; the pure `covers` test went red. The integration test stayed green, because a base move restacks the change anyway. So the pure test is R5's proof, and the integration test's docstring now names R3/R5 for what it does show.
- **R6:** removed the head check in `pr_gate`, and separately made `check_runs` return names only; the `close --check` tests and the archive parse tests went red.
- **R7:** wrote `and False` on the merged-past stop; `test_..._merge_past` went red, because the change finished.
- **R8:** made `_pr_waiting` ignore a red; the back-in-line test went red, because the change stayed waiting.
- **R9:** forced `again = False`; the proposed-again test went red, because the change stayed stale.
- **R10:** turned off the rule in `ejecting()`; the autopilot-stop test went red, because the change was ejected.
- **R11:** removed `pr` from `LANDED_GATES`, put `pr_rest` back into the retro median, and returned early from `gate_kind`; the metrics, retro and land tests went red.
- **R12:** made `protected_checks` ignore its input; the parse test went red. Made `_required_line` always say `met`; the land-check refusal test went red.
- **R13:** wrote `pr_gate and False` in land-check; the question-wording test went red.
- **R14:** returned the first `ls-remote` line in `_listed_tip`; the exact-ref test went red.
- **Lifecycle:** removed the declared `proposed → live` move; the lifecycle test went red.
- **R15:** proved by `checks.md`, not a suite test. `sdlc.py accept 708` passes, and the token `rest-pr` is absent from REFERENCE.md at the merge base.

## Other changes

- **Docs that restate the changed lists.** I searched for the gate kinds (`reused`, `rest`, `train`), the scopes (`land_rest`), the proposal's keys (`changes_requested, checks`), the config keys, and the member states. Then I updated:
  - REFERENCE.md's retro `kinds` list and its median note;
  - the factory README's `gate=full|reused|rest|train|pr|none`;
  - `read_gate_file`'s docstring of scopes;
  - PROCESS.md's `MEMBER_LIFECYCLE` diagram and prose.
- **The first full run was red on five pinning tests**, all now fixed:
  - `pr_gated` is added to `LANDING_NAMES` in `tests/test_modules.py`, as a named entry the gate step calls;
  - an unused `capsys` fixture is dropped;
  - `land/pr.md` names `commands.pr_rest`, so the key has a reader;
  - the `proposed → live` move is drawn in PROCESS.md;
  - three new doc lines used "the checks", a retired phrasing, and are reworded.
- **`plan.md`:** left as the unfilled scaffold. The build worked from the spec.
- **`notes.md`:** three unticked lines:
  - `_pr_red` writes `live` before the FAIL, so a process killed between the two costs one round;
  - each check's own details URL isn't kept;
  - R7's `unknown` word on a merged pull request is tested only in the pure test.

- DECISION: [default: spec] A red attempt's line for each failing check reads `<name>: failing, <pr url>/checks`, using the pull request's checks page as the link and `failing` as the word. Going ahead unless told otherwise.
  - OPTION: PR checks page and one word — uses what `check_runs()` already reads; the builder opens the page rather than the job's log
  - OPTION: each run's own `detailsUrl` and conclusion — links straight to the failing job; makes `check_runs` a dict per check, and every tracker and reader then carries the bigger shape
  - WHY: the spec names each failing check and its pull request but not a link per check; R6's `check_runs` is one word per name
- PERSON: One real landing through a pull request on a repo whose ruleset requires the named checks, with `pr_checks` and `pr_rest` set on its base branch: `pr-check` shows `required checks: met`, the question says each change is gated by its pull request's checks, the tip shows a `Scope: pr_rest` attempt and no `check`, and the change lands `gate=pr` (it spends Actions minutes), the maintainer
- PERSON: A deliberately red check on a scratch change shows the change back at `live`, a patch round opened, and the same pull request updated once the round is done, the maintainer

## Evidence

- `uv run --group dev ruff check scripts plugins tests`: all checks passed. `ruff format --check`: 311 files already formatted, after fixing seventeen lint and format errors.
- `uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_suite_shape.py tests/test_surface.py tests/test_lifecycles.py tests/test_feature_map.py tests/test_skills.py tests/test_factory_docs.py`: 1079 passed.
- `pytest -n 4 tests/test_land_pr.py tests/test_train_lifecycle.py tests/test_land_direct_train.py`: 132 passed, earlier in the session.
- `uv run --quiet --script scripts/sdlc.py accept 708`: passed `True`, warnings `[]`.
- `factory.py check 708`:
  - First run: red on the remote gate, with five failures (`test_modules` landing, `test_suite_shape`, `test_surface` `commands.pr_rest`, `test_lifecycles` `MEMBER_LIFECYCLE`, `test_feature_map` retired phrasing).
  - Second run, after the fixes: green, ending with `claude plugin validate`'s "✔ Validation passed".
  - Third run: "this code already passed an earlier check (2026-12-30T09:24:04Z) … nothing ran", exit 0. No code was edited after it. Only `notes.md` in the change folder changed.

I fixed the refused check. Only one line in `checks.md` was refused: a double-quoted grep that used `\`` to match the backticks around `required checks`. It is now single-quoted, with `.` standing in for the apostrophe and the two backticks:

```
grep -qzE 'pr-check.s[[:space:]]+.required[[:space:]]+checks.' docs/REFERENCE.md
```

The other eleven greps were already in an allowed shape. They were only named in the refusal because the whole block is judged as one.

## Result

- The factory's own reader of a change's checks, `off_list_checks()`, now returns `[]` for 708, so none is refused. The factory can run them unattended before the landing.
- `sdlc.py accept 708` passes, with no warnings.
- The rewritten grep matches `docs/REFERENCE.md` now and fails on the merge base's copy. So it still proves the new doc line, and only removing that line could make it fail.

Only `checks.md` in the change folder changed, so the earlier green `factory.py check 708` still stands as the round's gate. Nothing else in my round-1 report changes: the decision on the failing-check link and the two `- PERSON:` lines carry over as written.

## Evidence

- **Line by line:** `landing.read_only_command()` on each of the block's twelve lines gave None, meaning allowed, every time.
- **The whole block:** on the stripped block, as the factory reads it, the result was also None.
- **The factory's reader:** `factory.off_list_checks(<worktree>, <708 folder>)` returned `[]`.
- **The new grep:** exit 0 on `docs/REFERENCE.md` now, and exit 1 on `git show $(git merge-base HEAD main):docs/REFERENCE.md`.
- **Acceptance:** `uv run --quiet --script scripts/sdlc.py accept 708` gave passed `True`, warnings `[]`.
