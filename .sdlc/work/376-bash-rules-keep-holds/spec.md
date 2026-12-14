---
id: 376
slug: bash-rules-keep-holds
kind: spec
created: 2026-12-14
updated: 2026-12-14
---

# 376 — Let per-command holds reach hosts whose Bash rules the wrapper can't change · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Facts checked in the code before designing:
- `command_slots()` (`plugins/factory/scripts/factory.py`, ~7511) returns None whenever `bash_rules()` names any file, before it reads the `claude` version.
- `bash_rules()` (~7476) names a file for any `Bash`/`Bash(...)` rule in `allow`, `deny` or `ask`, and for a file whose rules can't be known (374 R12).
- This repo's `.claude/settings.json` holds only `allow` rules, the `ALLOW_RULES` shape (`scripts/sdlc.py`, ~10916). That is also the only kind `/sdlc:setup` writes into a host.
- `COMMAND_SLOTS_MODES` is `("bypassPermissions", "auto")`.
- The existing capture, `tests/fixtures/shell-prefix/captured.json`, records only what Claude Code passes to the prefix. It says nothing about how the permission check sees the call.

1. R1. A recorded capture, `tests/fixtures/shell-prefix/permissions.json`, shows how a real `claude` matches Bash permission rules when a `CLAUDE_CODE_SHELL_PREFIX` is set.
   - It holds `claude` (the dotted version), `date`, `how` (the recipe, as in `captured.json`) and `runs`.
   - `runs` covers two permission modes, `default` and `bypassPermissions`. For each of the four commands `allowed`, `denied`, `asked` and `plain`, it records `ran` (whether the command reached the prefix's log) and `refused` (whether the session's result event listed it in `permission_denials`).
   - It holds no machine path: harness paths are swapped for placeholders, as in 374's capture.
   - Check: `test_the_permission_capture_is_well_formed` in `tests/test_machine.py` fails if a field, mode or command is missing, if a value isn't a bool, or if the version doesn't read. `tests/test_nothing_local.py` covers the paths.
2. R2. A pure `rules_finding(capture) -> "command" | "wrapper" | None` turns a capture into a finding.
   - `"command"`: under `default`, `allowed` ran and `plain` was refused; and under `bypassPermissions`, `denied` was refused and `plain` ran.
   - `"wrapper"`: under `default`, `allowed` was refused; and under `bypassPermissions`, `denied` ran.
   - `None` for anything else: mixed results, a missing mode, or a missing command.
   - Check: `test_a_capture_gives_its_finding`, parametrized over synthetic captures for each finding, two mixed ones and one missing a mode.
3. R3. `factory.py` records the finding in two constants: `RULES_MATCH` (one of the three values) and `RULES_MATCH_FROM` (the captured version as a tuple). Check: `test_the_finding_is_the_captures` fails unless `RULES_MATCH == rules_finding(permissions.json)` and `RULES_MATCH_FROM` is the fixture's `claude`.
4. R4. `bash_rules()` says more about each settings file it names:
   - which of `allow`, `deny` and `ask` hold a Bash rule;
   - whether every Bash `allow` rule is the bare `Bash`;
   - or that the file's rules can't be known (no JSON object, a `permissions` that isn't an object, a list that isn't a list, a rule that isn't a string).

   A file with no Bash rule is still not named.
   Check: `test_a_settings_file_is_read_for_bash_rules` is extended to assert the kinds for each of its current cases. `test_every_settings_source_is_read_for_bash_rules` keeps passing on the paths it names.
5. R5. Under `RULES_MATCH == "command"` with a `claude` at or above `RULES_MATCH_FROM`, a Bash rule of any kind in any source leaves per-command holds on, in both `auto` and `bypassPermissions`. A file whose rules can't be known still falls back. Check: `test_rules_matching_the_command_keep_holds`, parametrized over allow, deny, ask and unknown.
6. R6. Under `RULES_MATCH == "wrapper"` with a `claude` at or above `RULES_MATCH_FROM`:
   - a `deny` or `ask` Bash rule falls back in either mode;
   - a file whose rules can't be known falls back;
   - a file with only `allow` Bash rules falls back under `auto`, unless every such rule is the bare `Bash`;
   - a file with only `allow` Bash rules leaves holds on under `bypassPermissions`.

   Check: `test_rules_matching_the_wrapper_fall_back_only_where_they_could_change`, parametrized over kind × mode.
7. R7. In three cases any Bash rule or unknown file still falls back exactly as today:
   - `RULES_MATCH` is None;
   - the `claude` version doesn't read;
   - the version is below `RULES_MATCH_FROM`.

   Check: the `FALLBACKS` cases in `test_command_slots_fall_back_to_the_whole_session_hold` ("a user's Bash rule", "a project's Bash rule", "a managed Bash rule") run with `RULES_MATCH` monkeypatched to None, and again with `_claude_version` just below `RULES_MATCH_FROM`. Both must still fall back. `test_a_rule_in_the_main_checkouts_settings_falls_back` runs the same way.
8. R8. This repo's own `.claude/settings.json`, copied as it is into a scratch project, gets the plan each finding implies in each mode:
   - `"command"`: on in both modes;
   - `"wrapper"`: on under `bypassPermissions`, off under `auto`;
   - None: off in both.

   Check: `test_this_repos_own_rules_hold_per_command`, parametrized over finding × mode. It fails if the repo's file gains a rule that changes the answer.
9. R9. The checks that don't depend on rules still come first and still fall back on their own: Windows, a host's prefix in the environment or in a settings `env`, no pool, a mode outside `COMMAND_SLOTS_MODES`, and a `COMMAND_SLOTS_OFF` naming the version. Check: the other `FALLBACKS` cases and `test_a_settings_env_prefix_falls_back` pass unchanged.
10. R10. Four places say the same thing about how rules match: the comment above `COMMAND_SLOTS_FROM`, `bash_rules()`'s and `command_slots()`'s docstrings, the factory README's *Per-command slots*, and `docs/REFERENCE.md`'s *The machine's share*.
    - Each states the recorded finding and the version it was seen on.
    - Each lists the fallbacks R5–R7 leave.
    - None still says the opposite finding.

    Check: the `checks.md` section `## The docs state the recorded finding`. Its sh block greps the four places for the finding's sentence and the version, and fails if the opposite sentence ("still match the model's own command" / "still match the agent's own command" when the finding is `"wrapper"`, or a sentence saying rules match the wrapper when it is `"command"`) is in any of them.

## Design

**The capture (R1).** This is the builder's one paid step, as 374's prefix capture was. The builder runs a nested `claude -p` session:
- `CLAUDE_CONFIG_DIR` points at a scratch folder, so the person's own rules don't take part.
- `--settings` holds three rules: `allow: ["Bash(echo sdlc-allowed:*)"]`, `deny: ["Bash(echo sdlc-denied:*)"]` and `ask: ["Bash(echo sdlc-asked:*)"]`.
- `CLAUDE_CODE_SHELL_PREFIX` names a script that appends its argument to a log and then runs it.
- The session is asked to run `echo sdlc-allowed`, `echo sdlc-denied`, `echo sdlc-asked` and `echo sdlc-plain` in turn.

This runs once under `--permission-mode default` and once under `bypassPermissions`:
- In `default`, an unprompted `-p` session refuses whatever no rule allows. So `allowed` running while `plain` is refused shows that the allow rule matched the model's command.
- In `bypassPermissions`, everything not denied runs. So `denied` being refused while `plain` runs shows that the deny rule matched the model's command.

`ran` is read from the prefix's log. `refused` is read from the real stream's result event (`permission_denials`). Both come from a session's own output, never from a shape the spec imagines (REVIEW.md, *A transcript's shape assumed, not read*).

The `ask` row is recorded but plays no part in the finding. In `-p` an ask is refused under either matcher in `default`, and its handling under `bypassPermissions` is the harness's own business. The design assumes `ask` is matched by the same matcher as `allow` and `deny`.

If the builder can't run `claude` from its session, it escalates and names the recipe as the person's step. It does not land a guessed fixture.

**The finding (R2, R3).** `rules_finding()` is pure and lives beside `BASH_TOOL_RE`. `RULES_MATCH` and `RULES_MATCH_FROM` sit next to `COMMAND_SLOTS_FROM`, and the test ties them to the fixture. The version is a lower bound, as `COMMAND_SLOTS_FROM` is: a newer `claude` is trusted to match the same way until a person reruns the capture (Verification). A `claude` older than the one captured falls back as today (R7). With the current `COMMAND_SLOTS_FROM` of 2.1.346 and a capture on a newer version, that leaves a band of versions that hold per command only when no Bash rule is present, which is today's behaviour.

**Reading the rules (R4).** `bash_rules()` keeps its job and its sources (`settings_sources()`, `_settings_files()`). For each named file it now returns what it found, e.g. `(path, kinds)` where `kinds` is drawn from `allow`, `deny`, `ask`, `allow-narrow` (an allow rule other than the bare `Bash`) and `unknown`. A rule is a Bash rule by `BASH_RULE_RE`, as now. "The bare `Bash`" means a rule that, stripped of spaces, is `Bash` or `Bash()`. `Bash(*)` counts as narrow, because whether it matches a wrapper string is the harness's business.

**Deciding (R5–R7, R9).** `command_slots()` keeps its order for the rule-free checks: Windows, the host's prefix, the pool and the mode, then `prefix_settings()`. Then it reads the version once. Only after that does it judge the rules, through a pure `rules_fall_back(found, finding, mode)` that returns the files forcing the fallback:
- `unknown`: always.
- finding `None`: any file.
- `"command"`: none but `unknown`.
- `"wrapper"`: `deny` or `ask`; and `allow-narrow` when the mode is `auto`.

When the version is below `RULES_MATCH_FROM`, the finding counts as `None`. `COMMAND_SLOTS_OFF` is read after this, as now. The version used to be read only after the rules passed. Reading it first costs one `claude --version` on a session that would have fallen back anyway: it is still on `agent`'s path alone.

**Edge cases.**
- A file holding both an unknown-shape list and a Bash rule falls back on `unknown`.
- A linked worktree reads the main checkout's files, as 374 R9 does.
- An `env` prefix in a settings file still falls back through `prefix_settings()`, whatever the rules.
- Under `bypassPermissions`, an allow rule can't change any answer, since everything not denied runs. That is why the wrapper finding keeps allow-only files on in that mode.

**Docs (R10).** The builder writes the one sentence the finding gives and puts it in all four places. The `checks.md` section greps for it. `AGENTS.md`'s map ("the session whole wherever that can't be relied on, `command_slots()`") stays true, so it isn't edited.

## Contracts touched

- **D6 (363): a host's rules bind as before, nothing newly allowed or refused.** A rule stops forcing the fallback only where the recorded finding shows the wrapper can't change its answer:
  - Under `"command"`, every rule sees the model's command, exactly as with no prefix.
  - Under `"wrapper"`, a deny or ask rule could stop matching and newly allow a call, so it still falls back. An allow rule could stop matching and newly send a call to `auto`'s classifier, so it still falls back under `auto`.
  - Where no finding exists for the running version, today's rule stands.

  **Loudly: one risk remains.** Under `"command"`, a later `claude` that changed its matcher to the wrapper would quietly unbind a host's `deny` rules until someone reruns the capture. Today's audit (`command_audit()`) can't see that. This is the person's call; see the open questions.
- **Bash rules always fall back.** 363's D6 promise moves from "any Bash rule falls back" to "a Bash rule the recorded finding says the prefix could change falls back". The intent asks for this change. It needs the person's yes as a policy edit, not a side effect, and the README and REFERENCE say so (R10).
- **The scripts run on Windows.** Nothing changes: Windows still falls back first. The new code is pure or reads JSON with `encoding="utf-8"`, and the fixture is read as UTF-8.
- **Nothing about a project or a workspace.** The fixture swaps every harness path for a placeholder, and its `how` names no home directory.
- **A doc's claim the change made false (REVIEW.md).** R10 grep-checks the four places that name the rule.
- **`[review] sensitive`.** `.claude/settings.json` is read by a test (R8) and never edited.
- **Paid runs are never a requirement's check (`.sdlc/SDLC.md`, *Checks only a person runs*).** The capture is the builder's one recorded run, and rerunning it is in Verification. The gate only reads the fixture.

## Alternatives rejected

- **Matching the host's rules ourselves against the wrapper string**, to keep each rule that would still match. This reimplements Claude Code's rule grammar (`:*`, `*`, compound commands), which drifts with every release. The finding plus "bare `Bash` only" needs no matcher.
- **Trusting the finding for the captured version alone.** Every `claude` update would quietly revert hosts to whole-session holds. The lower bound follows `COMMAND_SLOTS_FROM`'s precedent.
- **A live permission probe before each agent session.** It is a paid model call on every agent start.
- **Catching matcher drift in the audit through `permission_denials`.** It needs the same rule matcher as above. It also sees a deny that stopped binding only after the command has already run. It could be its own change once a finding exists.
- **Passing `--settings` that strips or rewrites the host's Bash rules for the session.** That changes the host's policy instead of honouring it.
- **Telling hosts to drop their allow rules.** It undoes what `/sdlc:setup` writes for them, and this repo's own rules too.
- **Keeping D6 and fixing only the comment and README.** That leaves the outcome (O5) unmoved.

## Verification

- `uv run --group dev pytest -q -n auto tests/test_machine.py`: all pass, including `test_the_permission_capture_is_well_formed`, `test_a_capture_gives_its_finding`, `test_the_finding_is_the_captures`, `test_rules_matching_the_command_keep_holds`, `test_rules_matching_the_wrapper_fall_back_only_where_they_could_change`, `test_this_repos_own_rules_hold_per_command` and the existing fallback tests.
- `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict` are green.
- The change's `checks.md` (`## The docs state the recorded finding`): exits 0.
- **The person's (paid, never the gate):**
  - Rerun the capture recipe in the fixture's `how` on a newer `claude` when one ships. Then check `rules_finding()` on the new runs: the same finding needs nothing. A different one means `RULES_MATCH`/`RULES_MATCH_FROM` and the docs change.
  - Once landed, check that a factory build in this repo shows its agent's use row at weight 0 and its commands taking the slot (the board's machine strip), with no `note` saying the session held its weight whole.

