DECISION: READY

**Why:** The build meets each outcome in the intent. The phrase-grep warning is in `acceptance()` and never refuses. The `why` field is now covered by the spike test's no-path check. Each of the ten tests has a disposition line. The code reviewer and the behaviour reviewer both returned PASS. The docs reviewer also passed it, with three wrap-width and wording nits only. The gate record is green. No Critical or High finding is open.

**Open items**
- The code reviewer's `tr` handling: `scripts/sdlc.py:2093` clears the joined-input state on any `tr`, so a grep after `tr a-z A-Z` goes unwarned. This is a minor false negative.
- The code reviewer's `_is_doc` suffix check: `scripts/sdlc.py:2113` checks the suffix only. This is minor.
- The docs reviewer's wrapping nits: `docs/REFERENCE.md:1922` and `plugins/factory/README.md:333` both run past the wrap width. This is minor.
- The docs reviewer's optional pointer in `plugins/factory/agents/builder.md:142` to the new warning. This is minor.

**Decisions to confirm**
- SETTLED: D1: The intent's Outcome asks for one warning per check. `landing.warnings_by_check()` keeps one warning per check, and `landing.py` is a sensitive path, so one joined line is the only option that leaves it alone. The code reviewer and the behaviour reviewer both agreed in round 1.

**What the person should see at the landing**
- SHOWN: D2/D3 (findings) — The new phrase-grep warning is a landing risk signal, like the `merge-base` one. A factory change with a phrase-grep check no longer lands on the auto-approval path, and a wrong match costs one question.
- SHOWN: Warning scope — The warning also covers `git grep` and a grep fed by an earlier pipe stage, which is wider than the intent's Approach describes. A false positive only shows a line.
- SHOWN: Ten test rewrites — The behaviour reviewer did not review them file by file. Their evidence is the green gate and the builder's mutation checks.

**For the person at ship**
- Look first at `scripts/sdlc.py`: `PHRASE_GREP_WARNING`, `_greps_a_phrase` and the `acceptance()` hook.
- Then look at the test changes: `tests/in_process.py` (`RESET` and `EXEMPT`), the stricter notes allowlist, and the `PROSE` entry in `tests/test_prompts.py`.
- No published interface changed. The warning is advisory only.

- IMPACT: patch — `acceptance()` gains an advisory warning, and the rest of the change is test fixes. Nothing anyone holding the previous release must do differently.

- UNDONE: `tests/test_patch_round.py`: a patch round's gate on `round_check` now has scope `round`, and `_gate_step` tries `round_remote` first (`REMOTE_PAIRS["round"]`, added after the file was last touched). `test_a_patch_gate_never_runs_land_remote` checks only `land_remote`; no test says whether a patch gate may run `round_remote`. → nit: tests/test_patch_round.py: add a test saying whether a patch gate may run `round_remote` {tests S med}
- UNDONE: `tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command` says a `PowerShell` edit is known by its cmdlets, but calls `_shell()` only as `Bash`; the code applies `PS_WRITES` to any tool, so a PowerShell call is never exercised. → nit: tests/test_metrics.py: exercise `_shell()` as `PowerShell` in the shell-edit test {tests S low}
- UNDONE: `tests/in_process.py`: `EXEMPT["_GIT_MEMO"]` explains `factory.py`'s memo, and covers `sdlc.py`'s own `_GIT_MEMO` only because the names match. → nit: tests/in_process.py: explain `sdlc.py`'s `_GIT_MEMO` in its own `EXEMPT` entry {tests S low}
- UNDONE: No test asserts the deploy record's why "its lock couldn't be taken" (`closing.py`'s `_note_deploying` path); the lifecycle test reaches it only as a state. → nit: tests/test_deploy.py, scripts/closing.py: assert the deploy record's why when its lock can't be taken {tests S med}
