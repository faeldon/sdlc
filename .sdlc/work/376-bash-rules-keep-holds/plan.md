---
id: 376
slug: bash-rules-keep-holds
kind: plan
created: 2026-12-14
updated: 2026-12-14
---

# 376 — Let per-command holds reach hosts whose Bash rules the wrapper can't change · plan

> Written by the builder after reading `command_slots()`, `bash_rules()`, `_settings_files()`,
> the `slots_on` fixture and the fallback tests in `tests/test_machine.py`, and after the capture.

## Files to change

- `tests/fixtures/shell-prefix/permissions.json` (new): the capture (R1), written by a script from
  two real `claude -p` sessions' stream and prefix log on 2.1.346, not by hand. Finding: rules
  match the **model's command** (`default`: only `allowed` ran; `bypassPermissions`: `denied`
  and `asked` refused, `plain` ran). `touch` replaced the spec's `echo`, since `echo` is
  read-only and runs unasked under `default`. The first `echo` run showed the same matcher: the
  deny rule refused `echo sdlc-denied` while the wrapper string started `source …`.
- `plugins/factory/scripts/factory.py`:
  - `RULES_MATCH = "command"`, `RULES_MATCH_FROM = (2, 1, 346)` beside `COMMAND_SLOTS_FROM`
    (R3), and the comment above them restated (R10).
  - `rules_finding(capture)` (new, pure, beside `BASH_TOOL_RE`) (R2).
  - `bash_rules()` returns `[(path, kinds)]`, kinds drawn from `allow`, `deny`, `ask`,
    `allow-narrow` and `unknown` (R4); its docstring states the finding (R10).
  - `rules_fall_back(found, finding, mode)` (new, pure) (R5–R7). As D1 decided (the person's
    direction R1 over spec R5): a `deny` or `ask` Bash rule falls back whatever the finding;
    only `allow` rules are lifted.
  - `command_slots()`: rule-free checks, then `prefix_settings()`, then the version, then
    `rules_fall_back()` on `bash_rules()`, then `COMMAND_SLOTS_OFF` (R5–R7, R9); docstring (R10).
- `tests/test_machine.py`: the R1–R8 tests the spec names; `test_a_settings_file_is_read_for_bash_rules`
  gains the kinds, `test_every_settings_source_is_read_for_bash_rules` reads the paths from the
  new shape; the three Bash-rule `FALLBACKS` cases and the main-checkout test run under
  `RULES_MATCH` None and under a version below `RULES_MATCH_FROM` (R7).
- `plugins/factory/README.md` *Per-command slots* and `docs/REFERENCE.md` *The machine's share*:
  the finding, its version and the fallbacks left (R10).
- `.sdlc/work/376-bash-rules-keep-holds/checks.md` (new): `## The docs state the recorded finding` (R10).

Reused: `_settings_files()`, `settings_sources()`, `BASH_RULE_RE`, `_claude_version()`,
`_version_text()`, the `slots_on`, `_pool`, `_settings`, `_linked` test helpers.

## Work order

1. The fixture and `rules_finding()`, `RULES_MATCH`, `RULES_MATCH_FROM`: tests R1–R3 red, then green.
2. `bash_rules()`'s kinds: the extended R4 test red, then green; `command_slots()` adapted to
   the new shape in the same slice, so the tree stays working.
3. `rules_fall_back()` and `command_slots()`'s new order: R5, R6, R7, R8 tests red, then green;
   R9's existing tests unchanged.
4. Docs and `checks.md` (R10).

## Tests

- R1: `test_the_permission_capture_is_well_formed`.
- R2: `test_a_capture_gives_its_finding` (command, wrapper, two mixed, a missing mode).
- R3: `test_the_finding_is_the_captures`.
- R4: `test_a_settings_file_is_read_for_bash_rules` (kinds per case),
  `test_every_settings_source_is_read_for_bash_rules`.
- R5 (as D1 decided): `test_rules_matching_the_command_keep_holds` (allow, bare allow, deny, ask,
  unknown × both modes): allow and bare allow keep holds; deny, ask and unknown fall back.
- R6: `test_rules_matching_the_wrapper_fall_back_only_where_they_could_change` (kind × mode).
- R7: `test_command_slots_fall_back_to_the_whole_session_hold`'s Bash-rule cases under
  `RULES_MATCH` None and a version below `RULES_MATCH_FROM`; `test_a_rule_in_the_main_checkouts_settings_falls_back`
  the same.
- R8: `test_this_repos_own_rules_hold_per_command` (finding × mode).
- R9: the other `FALLBACKS` cases and `test_a_settings_env_prefix_falls_back`, unchanged.
- R10: `checks.md`, `## The docs state the recorded finding`.

## Rollback

`git revert` undoes it all. Nothing is written outside the repo: the capture ran in a scratch
folder under `/tmp`. A host's sessions return to whole-session holds wherever a Bash rule is
present as soon as the revert lands; no state file changes shape.
