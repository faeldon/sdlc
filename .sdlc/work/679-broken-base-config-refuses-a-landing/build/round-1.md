# 679 round 1: a base config that won't parse now refuses instead of landing locally

If the base branch's committed `.sdlc/config.toml` won't parse, close, drop, release, publish, the retrospective's commit, setup's commit, the register move and the factory's landing now refuse before any write. Each refusal names the base branch and says what to do: fix the config, commit it, run again. Before this, each one read the broken config as `land = "local"` and took the local route. A base branch with no config at all still reads as the defaults (`local`). The full gate passed (`factory.py check 679`), and the work is uncommitted.

One behaviour from an earlier change (452 R3) changes: the factory's land-check used to show a warning on its question when the base tip's config wouldn't parse. It now refuses before asking. Details are in the decision below.

## Slices built

1. **Telling "no config" from "broken config".** `sdlc._land_unread(home, ref, trunk)` returns a refusal message only when the config exists at that commit and won't parse; a missing config or branch returns None. `_base_land_refusal(home, cfg)` applies it to the base branch. `_config_at()` is unchanged, so the cleanup, deploy, gate and cases keep their own handling.
2. **Close.** In `closing._through_pr()`, for a shipped or dropped change not already merged on the base, a broken config adds the refusal and returns True. `_close_pr()` then stops before any write.
   - A change already proposed still finishes through its pull request, because that check comes first.
   - A local close that stopped after its merge still finishes locally, since that merge was made on a config that parsed.
3. **The other commands.** `cmd_release`, `cmd_setup_commit`, `cmd_register_move` and `retro.cmd_retro_commit` each add the refusal unless their own pull request is already in flight. `cmd_publish` adds it when the repo uses versions, where its tag rule reads the key. `cmd_drop` refuses rather than word its question as a local drop.
4. **The factory's copy.** It had the same fallback. `landing._base_land()` now returns the value and a refusal. `through_pr()` reads it, and `pr_refusals()` returns the refusal first, so land-check, `train --begin`, `land --close` and autopilot all refuse.

## Tests added

| Test | What it shows |
|---|---|
| `test_pull_request.py::test_an_unparsable_base_config_refuses_the_close` | close and `--check` refuse, naming main; main, the worktree, the remote and the record are untouched; no pull request is opened |
| `test_pull_request.py::test_an_unparsable_base_config_refuses_a_drop` | `drop` refuses; a drop made before the config broke is refused at close, and main doesn't move |
| `test_pull_request.py::test_a_base_with_no_config_still_lands_locally` | no config on the base still closes locally |
| `test_release_pull_request.py::test_an_unparsable_base_config_refuses_the_release` | release and `--check` refuse; nothing committed, tagged, pushed or recorded |
| `test_release_pull_request.py::test_publish_refuses_on_an_unparsable_base_config` | publish refuses and pushes nothing |
| `test_record_pull_request.py::test_an_unparsable_base_config_is_refused[retro, setup]` | both commits refuse; nothing committed or pushed |
| `test_register_move.py::test_an_unparsable_base_config_refuses_the_move` | the move refuses; nothing filed, committed or proposed |
| `test_land_pr.py::test_an_unmet_prerequisite_refuses_before_the_question[_unparsable]` | land-check and `train --begin` refuse before the question |
| `test_land.py::test_an_unparsable_config_is_a_commands_signal` (updated) | the second half now expects a refusal naming main where it expected a warning |

## Breaking each fix (all put back with Edit, tests green again)

- **Close:** set the `_through_pr()` check to `if False and …`. The close test went red: close refused only for "main has moved past", with no parse refusal. The drop test's close half went red: the dropped change closed locally with exit 0.
- **Drop:** set `cmd_drop`'s check to `if False:`. The drop test went red: drop exited 0 with no refusals.
- **Release, publish, setup, retro, register move:** made `_base_land_refusal()` return None. The release, publish, retro, setup and register-move tests all went red on their assertions; the drop test went red too.
- **No config stays the defaults:** changed `_land_unread`'s `text or ""` to `text or "["`. `test_a_base_with_no_config_still_lands_locally` went red (exit 1 where 0 was expected).
- **Factory:** set `pr_refusals()`'s check to `if False:`. The `_unparsable` case went red: land-check exited 0 and asked its question.

## Docs

- `docs/REFERENCE.md`, *Landing through a pull request*: one paragraph saying the key is read from the base branch's commit, which commands refuse when it won't parse, and that no config means the defaults.
- `plugins/factory/README.md`: its line about a config that won't parse being a warning now adds that a broken config on the base branch refuses the landing.
- AGENTS.md's mentions of `_through_pr()` and `_config_at()` are still accurate, so I left them.

No `plan.md`; nothing left in `notes.md`. No test pins the wording of the factory's copy against `sdlc._land_unread()`'s; both say "on <base> won't parse", and the tests assert that phrase on each side.

- DECISION: [default: spec] A base tip whose config won't parse makes the factory's land-check refuse before its question, where 452 R3 had it show a `commands` warning on the batch. Going ahead with the refusal unless told otherwise.
  - OPTION: refuse at land-check — the person is never asked to approve a landing that close will refuse; it replaces the base-tip half of 452 R3 (a change's own broken config is still a warning, unchanged)
  - OPTION: keep the warning — 452 R3 stays as it was; the question is asked and approved, then `land --close` stops on close's refusal after ship's commit
  - WHY: the intent asks for a refusal before any write, and asking a question whose yes can only fail wastes the person's approval

## Evidence

- New tests, red first: close and drop red (close landed, drop exited 0); release, retro, setup, publish red (local route taken); factory case red (land-check exited 0 with a batch). After the fixes: `pytest tests/test_pull_request.py -k "unparsable or no_config"` 3 passed; the release/record `-k unparsable` run 3 passed; register-move 1 passed; land-pr `unmet_prerequisite` 4 passed; publish 1 passed.
- Broken runs: as listed above; for example, the combined `-k "unparsable or publish_refuses_on"` run gave 6 failed, 1 passed with `_base_land_refusal` returning None.
- `pytest -n 4` over the touched suites (test_pull_request, test_release_pull_request, test_record_pull_request, test_register_move, test_land_pr, test_proposal_lifecycle, test_archive, test_adoption): 1185 passed, 4 skipped.
- `ruff check`: all checks passed. `ruff format --check`: 308 files already formatted. `pytest --static`: 8 passed.
- First `factory.py check 679` (remote gate): red on `tests/test_land.py::test_an_unparsable_config_is_a_commands_signal` (KeyError `batch`), the 452 R3 conflict above. After updating that test and the factory README: it passed alone, `pytest --static` 8 passed, and the second `factory.py check 679` was green ("✔ Validation passed"). It warned that the gate mirror's Actions budget runs out around 2026-12-31.
- Doc search: `git grep -n "won't parse"` over README.md, docs, AGENTS.md and the factory README for land, base, close and release; `git grep -n "_base_land|through_pr|_land_unread"` over the docs. Found the factory README line (edited) and AGENTS.md's `_through_pr()` mention (still accurate).
