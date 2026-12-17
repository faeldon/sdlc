---
id: 428
slug: output-checks-replace-the-user-only-guard
kind: spec
created: 2026-12-17
updated: 2026-12-17
---

# 428 — Output checks and a plain-request consent replace the user-only guard · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

Assumptions this rests on, each checked in the code: `sdlc.py` reads every frontmatter value as text (`frontmatter_list()`). `load_change()` resolves the product doc from the change's own checkout (`checkout_of()`). `is_unfilled()` is vet's scaffold rule, two or more lines matching `PROMPT_RE`. `SPEC_REQUIRED_FROM` and `PLAN_REQUIRED_FROM` say when a Tier 2 owes each file. The factory, autopilot and the factory's seed path run `sdlc.py` as a subprocess, so no Bash tool call of theirs appears in a person's transcript. Every intent writer today writes `origin:` always, writes `serves:` whenever a product doc exists, and fills `## Problem`, `## Outcome` and (Tier 1) `## Approach`. The writers are `/sdlc:intent` Step 5, `autopilot.py`'s intent builder, the factory build skill's S2 and the factory's `intent-writer` agent. Only `/sdlc:intent` writes `## Affected`, `## Constraints` and `## Open questions`.

R1. **The intent's gaps.** A new function in `sdlc.py`, `artifact_gaps(path, home, at)`, returns one gap for each of the following in a change's `intent.md`. Each gap says what is wrong and names the skill step that supplies it.
- `origin:` is missing, or isn't one of `ORIGINS`.
- `serves:` is missing while the change's checkout has a product doc, or `serves_errors()` reports it.
- `## Problem` or `## Outcome` is missing or empty.
- A Tier 1 intent has no `## Approach`, or an empty one.
- A line equals, once stripped, a line of the change's resolved intent template (`template_path()`) that holds a `<…>` prompt. That means scaffold text was left in.

A test in `tests/test_output_checks.py` writes an intent in the shape `/sdlc:intent` writes, then removes each field in turn. For each one it asserts exactly one gap and its words. A second test asserts that the full intent gives no gap. Both are marked `portable`.

R2. **A Tier 2's spec and plan.** For a Tier 2, `artifact_gaps()` also checks `spec.md` once the stage is in `SPEC_REQUIRED_FROM`, or when `at` is `ship`. The spec must exist, must not be `is_unfilled()`, must hold no template prompt line (R1's rule, against the spec template), and its `## Requirements` must hold at least one numbered requirement as `metrics.requirements()` reads it. It checks `plan.md` once the stage is in `PLAN_REQUIRED_FROM`, or when `at` is `ship`, with vet's existing rule: the file exists and isn't `is_unfilled()`. A plan the factory is still writing (`first_build()` or `upgraded_build()`) stays exempt. A test covers each gap, plus a spec drafted by the spec-writer passing.

R3. **`sync` refuses an incomplete change.** `cmd_sync()` runs `artifact_gaps(at="sync")` before it resolves or calls a tracker. With a gap it prints one `⚠` line per gap and exits 1. It does this even when no tracker is configured. A test with a fake tracker asserts no tracker call and exit 1 for an intent without `serves:` while a product doc exists. That is the #236 incident.

R4. **`ship` refuses an incomplete change.** `cmd_ship()` runs `artifact_gaps(at="ship")` as its first refusal after finding `intent.md`, before `stamp_shipped` or any `git add`. A test asserts exit 1 for an intent without `origin:`, with `intent.md`'s bytes and the index unchanged.

R5. **`close` refuses an incomplete change, only before its merge.** `cmd_close()` (in `closing.py`) runs `artifact_gaps(at="ship")` on the change at its branch's tip. It also runs R6's entry rules on the entries the change's `entries.md` holds (`held_entries()`). Both run only when the branch isn't yet merged into the base branch, before `_main_lock()`'s merge. A rerun that resumes past the merge never runs them, and a change at `stage: dropped` is never checked. Tests cover:
- a refusal with nothing merged and the folder still on the branch;
- a resumed close after its merge that still finishes;
- a dropped change with a scaffold intent that closes.

R6. **`inbox-commit` refuses an incomplete entry.** It checks each entry it adds or changes against `HEAD`'s register, under its existing lock and before its commit. The checks are the existing per-entry readers' problems, now keyed by entry id (`entry_problems()`, built from `nit_entries()`, `bug_entries()`, `priority_problems()`, `entry_issues()` and the duplicate-id count), plus an entry with no line of description. Any such problem goes in `refusals` and nothing is committed. An untouched older entry with a problem never refuses. Tests cover:
- a `[bug]` without `Severity:` refused;
- a `[nit]` without `Raised by:` refused;
- an older broken entry left alone that doesn't block filing a good one.

R7. **`vet` reports the same gaps.** `analyze()` adds each gap `artifact_gaps(at="vet")` returns as a problem of kind `gap`. It does this for every open change not at `stage: dropped` whose `intent.md` isn't `is_unfilled()`, so `vet --strict` fails on them. A test covers it.

R8. **Nothing a skill writes today is refused.**
- `tests/test_evals.py`, which already runs `vet --strict` on every case fixture, passes with R7 in place.
- A new test runs `artifact_gaps(at="ship")` on the intents `autopilot.py`'s intent builder writes, with and without a product doc. It does the same for the factory's `seeded_intent()`. Both give no gap.
- `tests/test_adoption.py`'s `new` to `close` run passes, with its intent written in `/sdlc:intent`'s shape.

R9. **Each gap names a real skill step.** Each gap's step comes from one table, `GAP_STEPS`. A test asserts that every entry names an existing skill folder, and that its step's words appear in that skill's `SKILL.md`. Renaming a step in a skill without the table then fails the gate.

R10. **The guard is gone.** `scripts/guard.py`, `tests/test_guard.py` and `hooks/hooks.json`'s `PreToolUse` entry are removed, and `tests/test_windows.py` no longer lists `guard.py`. `test_sdlc_loads_nothing_from_plugins` pins `hooks.json` to the `SessionStart` update check alone, with no `PreToolUse` key. A `checks.md` section, **No guard left**, exits 0 only while `git grep` finds neither `guard.py` nor `user-only guard` outside `.sdlc/work/` and `.sdlc/retros/`.

R11. **The docs say a plain request is consent.**
- `guide/process.md`'s *Confirm before write* replaces its paragraph on a user-only skill's steps. The new text says that a plain request is the person's consent to the step it names, and that the script checks what each step publishes or commits, wherever it was written.
- `docs/REFERENCE.md` replaces *The user-only guard* with *Output checks*: each step, what it refuses, and that the refusal names the skill step. Its hooks paragraph says the plugin ships one hook.
- `AGENTS.md` drops its guard paragraph and the guard's clause in *Modules loaded by path*, and its *Updates* paragraph says one hook.
- `docs/CONTRIBUTING.md` drops `guard.py`'s row.
- `docs/FEATURES.md` drops the guard's entry and adds *output checks* and `Sdlc-ByHand`.
- `skills/setup/drafts.md` drops its sentence about the hook.

The checks are a `checks.md` section, **Consent and output checks documented**, which greps each file for its new sentence; `tests/test_feature_map.py`, which fails until `Sdlc-ByHand` is mapped; and `sdlc.py drift`, run by the gate after `sdlc.py record`.

R12. **A stage run by hand is an event.** `metrics.read_events()` emits `step{name, stage, skill}` for each Bash or PowerShell call in a person's session (never a factory role's) whose command matches `scripts/sdlc\.py['"]?\s+(new|mark-spec|ship|close)(?:\s|$)`. The four steps map to the stages `intent`, `design`, `ship` and `close`. `skill` is the plugin skill active at that call. This is `guard.py`'s `active_skill()` rule, moved into `metrics.py`: the newest slash command the person typed or sent as text, or a plugin skill the Skill tool started, where any other typed slash command ends it. Tests use entries copied from a real transcript's shape (REVIEW.md, *A transcript's shape assumed*):
- `sdlc.py new` inside `/sdlc:intent` has `skill` `sdlc:intent`;
- the same call with no skill started has `skill` None;
- a call after another slash command has `skill` None;
- a factory role's session gives no `step` event.

R13. **The trailer.** `metrics.by_hand(events)` returns, in `STAGES` order, each stage that has a `step` event whose `skill` doesn't open that stage. The openers are `sdlc:intent` for intent; `sdlc:spec` and `sdlc-factory:spec` for design; `sdlc:ship` and `sdlc-factory:land` for ship; `sdlc:close` and `sdlc-factory:land` for close. `trailers()` writes `Sdlc-ByHand: stages=<s>,<s>` (`stages=none` when none ran by hand) whenever the transcripts were read. It leaves the line out when `Sdlc-Coverage` is `none: …`. `parse_trailers()` reads it back as `by_hand`, a list, or None with no line. Tests round-trip both values and the absent line. Existing trailers' tests pass unchanged.

R14. **The retrospective counts it.**
- `bugs_retro()`'s window rate gains `by_hand`, the escape rate split by the introducing change's `by_hand`: `hand` (one stage or more), `skill` (`[]`) and `unrecorded` (None).
- `retro()`'s `process` gains `by_hand`: for each stage, the number of the window's closed changes that ran it by hand.
- The report's Quality section shows both, with `unrecorded` as its own column, never folded into either.

Tests in `tests/test_retro.py` cover each split and an all-unrecorded window.

R15. **Setup can add the `ask` rule (pending the open question; specced as an offer, default no).**
- `readiness` gains an `ask` block, `{"file": SETTINGS, "rules": ASK_RULES, "present": …}`. `ASK_RULES` is `["Bash(uv run --quiet --script */scripts/sdlc.py new *)"]`, which `PLUGIN_RULE_RE` matches. Its item reads `ok` whether or not the rule is there, so it never changes `complete`.
- `skills/setup/drafts.md` offers the rule as its own question, merged into `permissions.ask` only on a yes.
- `uninstall`'s plan removes a plugin rule from `permissions.ask` as it does from `allow`.

Tests cover the `readiness` block both ways and `uninstall` removing it. `READ_ONLY` and `ALLOW_RULES` are unchanged, and the existing test pinning them passes.

## Design

**One rule, four callers.** `artifact_gaps(path, home, at)` sits in `sdlc.py` next to `serves_errors()` and returns a list of `{"file", "field", "detail", "step"}`. It reuses what exists: `frontmatter_list()` for `origin:` and `serves:`; `serves_errors()` with the product doc of `checkout_of(path)`, as `load_change()` resolves it; `template_path()` for the resolved templates; `is_unfilled()` and the stage lists for Tier 2; and `metrics.requirements()`, already loaded by path, for the spec's numbered requirements.

Section bodies are read with the heading reader `_nit_section()` already uses. The function is generalised as `_section()` and the old name stays as a call to it. A section counts as empty when it holds no text once blank lines are gone.

The scaffold test compares whole stripped lines against the template's prompt lines. A line of prose that merely starts with `<` is never a gap, and an inline prompt left in `## Affected` is.

`at` is `sync`, `ship` or `vet`. It decides only whether a Tier 2 owes its spec and plan regardless of stage: at ship and close it does. It never relaxes an intent rule.

**Where each caller runs it:**
- `cmd_sync()` runs it first, before `archive_unavailable()`, so a repo with no tracker still hears about the gap. `/sdlc:intent` runs `sync` right after writing the intent, so a hand-written intent is caught there, before it reaches the board.
- `cmd_ship()` runs it before its findings refusals, and every existing refusal there already comes before the first write.
- `cmd_close()` runs it, with `held_entries()` through `entry_problems()`, at the step that tests whether the branch is merged. A resumed close skips it, because what it checks is already on the base branch and refusing then would strand a half-done close.
- `_inbox_commit()` diffs the register's entries against `HEAD` by id (`parse_entries()` on `git show HEAD:<rel>`) and runs `entry_problems()` on the ones added or changed, so one bad entry from long ago never stops filing.

**What the refusal says.** One `⚠` line for each gap, then a line telling a model that wrote the artifact itself either to fix the field or to ask the person to start the skill named. For example:

`⚠  042-keep-drafts/intent.md: serves: missing, and the repo has a product doc. /sdlc:intent Step 1 (What it serves) proposes it.`

`GAP_STEPS` maps each field to a `(skill, step words)` pair, and R9's test keeps it true.

**`vet`.** `analyze()` adds the gaps as kind `gap`. The gaps aren't added to `load_change()`'s `errors`, which feed `status`, the board and the tracker's render, and must keep loading a half-written change without new noise.

**Metrics.** `read_events()` already walks every tool call. It now matches each shell call's command against `STEP_RUN_RE`, which is shaped like `HAND_GATE_RE`, so a quoted `"${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py` matches. It tags each match with the active skill. `active_skill()` and its two regexes (`TEXT_COMMAND_RE`, `MESSAGE_RE`) move from `guard.py` into `metrics.py`, which already owns `COMMAND_RE`, `SKILL_RE` and `_harness()`. It is now evaluated as the session's entries stream instead of reversed from the end.

The `step` event is a new kind, beside `check` and `plan`. `summarize()` ignores it, so no existing figure moves. `by_hand()` reads the events, and close's `measure` step adds its line to the others.

Factory and autopilot steps run `sdlc.py` as a subprocess and leave no shell call in the person's transcript, so they never count as by hand, which is right: autopilot's yes covers them. The person's own `!` command isn't a tool call and isn't counted. Close's own `sdlc.py close` call is in the transcript once its `tool_use` entry is written, which comes before its result. R12's fixture is built from that shape.

**Retro.** In `bugs_retro()`, the window rate splits by way through `window_rate(..., way=...)` and `way_of`. A parallel `hand_of` maps each introducing change to `hand`, `skill` or `unrecorded` from `metrics["by_hand"]`, and `window_rate` gains a `hand=` filter. `process.by_hand` counts the window's closed changes per stage. The report's Quality section gains a short table: stage, changes run by hand, and the escape rate for hand, skill and unrecorded.

**Setup's `ask` rule.** `ASK_RULES` sits beside `ALLOW_RULES`. `readiness` reports it and setup proposes it as a question. `cmd_uninstall()`'s plan reads `permissions.ask` with the same `PLUGIN_RULE_RE`. Claude Code's own `ask` rule then holds inside `/sdlc:intent`'s grant (Claude Code 2.1.351, per the intent), so the person confirms each `new` after intent's yes, and no plugin code runs on any shell call.

**Removal.** `hooks.json` keeps the `SessionStart` entry, and its description is rewritten to the one hook. `guard.py`'s `READ_ONLY` copy and its pin test go with it. `metrics.py`'s comment that names `guard.py`'s `MESSAGE_RE`, and `tests/test_metrics.py`'s docstring that names `test_guard.py`, now name `metrics.py`'s own.

**Tests that write intents.** Every test helper that writes an intent and then runs `sync`, `ship` or `close` gains `origin: self`, filled `## Problem` and `## Outcome`, and a Tier 1 `## Approach`. A shared helper in `tests/` writes that intent, so each test stops hand-rolling one. This is the change's largest diff, and it is mechanical.

## Contracts touched

- **Mechanism vs. judgment.** Every check is in the script, and no skill grows a check of its own. The refusal's wording comes from `GAP_STEPS`, never from a skill.
- **Frontmatter read as text.** `artifact_gaps()` reads `origin:` and `serves:` with `frontmatter_list()`, never through YAML. It writes nothing, so `stamp_shipped` is untouched.
- **Every refusal before the first write.** Each caller runs the check before its first write, and R3 to R6 each assert that nothing was written. Close checks only before its merge, which keeps its rule that a rerun resumes where a failed step stopped.
- **Metrics: extend, never redefine.** It adds one event kind (`step`) and one trailer line (`Sdlc-ByHand`), absent when unknown and never `none` in its place. `summarize()`'s figures and every existing line are unchanged. The module's docstring gains both lines.
- **`READ_ONLY` and `ALLOW_RULES`.** Both are unchanged. The `ask` rule lives in `permissions.ask`, and only on the host's yes.
- **The factory.** `factory.py` never imports `sdlc.py`, and its landing reaches the checks through `sdlc`'s own `ship` and `close`. R8 proves its intents pass. No copy in `factory_records.py` changes.
- **Windows.** There is no new subprocess. The `git show` in `_inbox_commit()` goes through `_git()`, which already passes `encoding="utf-8"`. The pure checks' tests are marked `portable`.
- **`guide/` edited.** The change runs `sdlc.py record` from its own checkout, so `.sdlc/setup.json` matches (the gate's drift check). `.sdlc/SDLC.md` restates nothing of the guide, and `test_defaults` holds.
- **⚠ The policy doc changes, and so does a host-facing rule.**
  - `AGENTS.md` loses the architecture rule *The user-only guard*.
  - `guide/process.md`'s *Confirm before write* stops saying a user-only skill's steps are never run by hand. Every host reads that rule.
  - `serves_errors()`'s documented reading changes: a missing `serves:` line with a product doc stops being an allowed "serves no outcome" (410) and becomes a gap at sync, ship, close and vet.
  - A missing `origin:` stops being read as "unknown".

  `retro`'s `unlinked` and `origin` readers of history keep their readings for changes already closed. These are the intent's own decisions, approved with it, not side effects. A host upgrading with an open change made before `origin:` existed is refused at that change's next sync, ship or close until it gains the line, and the refusal names it. The release note says so, and says the hook is gone.

## Alternatives rejected

- **Keep the guard and teach it more shell.** This is what 392 and 425 did. Each round found new bypasses, it never covered a step written some other way, and it charged every shell call in every session.
- **A Claude Code `ask` rule on every write step.** The rule holds even inside the skill that grants the step, so every skill run would prompt for each of its own steps after the person's yes. One rule on `new`, the one step that opens a public issue, is the only one worth a prompt.
- **Check only at ship.** By then `sync` has already put the gap on the issue and the board, which is how #236 surfaced. Checking at `sync`, the first publishing step, catches it where it was written.
- **Make `vet` the only check.** It is advisory and nothing calls it on the hand path. It reports the gaps (R7) beside the refusals, not instead of them.
- **Put the gaps in `load_change()`'s `errors`.** That would add noise to `status`, the board and every issue render for a change still being drafted. The gaps belong to the steps that publish.
- **Strict "no line starting with `<`" in an intent.** Prose can wrap onto a line starting with `<`. Matching the template's own prompt lines verbatim is exact.
- **Require every template section.** Autopilot's and the factory's intents carry only Problem, Outcome and (Tier 1) Approach. Requiring Affected, Constraints or Open questions would refuse what the factory writes today, which breaks the intent's first constraint.
- **Detect a hand-run stage from edits to the artifacts.** An edit can't say whether it happened in a skill, and the factory's agents edit too. The step's own shell call, tagged with the active skill, is the event that tells them apart.

## Verification

The gate runs `./check.sh`. Healthy output is ruff and the format check clean, pytest green with `tests/test_output_checks.py`, the updated `tests/test_metrics.py`, `tests/test_retro.py`, `tests/test_skills.py` and `tests/test_feature_map.py`, no `tests/test_guard.py` collected, and `claude plugin validate --strict` passing. `uv run --group dev pytest -q -m portable` passes, which is what CI's Windows job runs. `uv run --quiet --script scripts/sdlc.py drift` reports nothing for this repo. `/sdlc:ship` runs `sdlc.py accept`, which runs `checks.md`'s two sections (**No guard left**, **Consent and output checks documented**), and each exits 0.

The person's checks, which no gate runs:
- **`ask` rule.** In a scratch host on the current Claude Code, with the `ask` rule written by setup, run `/sdlc:intent` to its yes. Claude Code asks once before `sdlc.py new`, and no other step prompts.
- **A by-hand intent.** In a session with no skill started, ask the model in plain words to open a change. With a product doc present and `serves:` left out of the intent, `sdlc.py sync` refuses, naming `serves:` and `/sdlc:intent` Step 1. With the line added it syncs.
- **No hook.** `claude --plugin-dir <path-to-clone>` starts with the update hook alone, and a shell call that mentions `sdlc.py ship` in a commit message runs with no refusal.
- **Skill cases.** `skills/setup/drafts.md` changes, so ship's `Skill evals:` line needs `sdlc.py run-cases` for the setup cases. It is a paid run and the person's to start, recorded as ran or skipped with the reason.

