---
id: 303
slug: held-build-continues
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 303 — A held build starts on its own once what it waits on lands · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. The hold's answer approves the run. `held_question()` in `plugins/factory/scripts/factory.py` words its first answer `yes, build once <on> land`, or `yes, draft the spec once <on> land` with `spec_on_release`. Its clause says three things. The hold sets `<on>` on the change's `depends_on:`. Once they have all closed, that answer starts this run with no second question, and for a spec it starts only the spec-writer, whose draft is still asked. It stops and asks instead when `fresh` can't bring the change up to date, when the base branch's factory config or gate has changed, or when a change it waits on was dropped. The returned `hold` adds `approves` (`build`, or `spec` with `spec_on_release`) and `run` (R2's digest). It also puts the plain hold, `hold until <on> land, then ask me`, last in `typed`, so the dialog's four answers are as today with only the first reworded. `test_a_held_question_puts_the_hold_first_in_four_answers_at_most` in `tests/test_factory.py`, rewritten as `test_a_held_question_approves_the_run`, fails if any of the four forms keeps the old wording, drops `approves` or `run`, or leaves the plain hold out of `typed`.

R2. One digest names the run a yes approves. A new `run_digest(start, check, sensitive)` returns the SHA-256 of a canonical JSON (sorted keys) of every part of the run that the build question and its preview name: the tier, the base branch's `[commands] check`, its `[review] sensitive` list, `reviewers`, `rounds`, `light`, `models_at`, `max_runs`, `mode` and `ui`. `cmd_start()` and `cmd_seed_start()` both call it, so a seed and the change it opens as get the same digest for the same tier and base-branch config. `test_the_run_digest_names_every_field_the_question_names` fails if changing any one of those fields leaves the digest the same, or if the two `start` forms disagree.

R3. `factory.py hold <NNN> --on <ids> --approves <build|spec> --run <digest>` records an approving hold. It writes `runs/held.md` as `HELD:`, `SINCE:`, `APPROVES:` and `RUN:` lines, and appends a line for that text to the records ledger (`_vouch()`) before writing the file. It refuses, writing nothing, in four cases. The digest isn't `run_digest()` of the run as it stands: "the run changed since it was shown: run start NNN again". `--approves` comes without `--run`. `--approves spec` is given for anything but a Tier 2 at `stage: plan`. `--approves build` is given for a Tier 2 at `stage: plan`. Without `--approves` it writes the plain two-line record exactly as today. A rerun with the same ids, approval and digest changes no byte. `test_an_approving_hold_records_its_run_and_is_vouched` checks the record and that `vouched()` holds it; `test_hold_refuses` gains the cases `run changed`, `approves without run` and `approves off its stage`.

R4. A hold that approves nothing asks again. A `runs/held.md` with no `APPROVES:` line is a plain hold: either the typed plain answer, or a hold written before this change. `start` gives it `released: null` and the question and preview it gives today. `test_a_hold_from_before_asks_again` fails if a record in 291's two-line form gives anything but `released: null` and today's question.

R5. `start --for build` decides whether a released hold starts. On a change with an approving record, a new `release_state()` gives `released` = `{approves, on, since, starts, why}`, and `starts` is true only when all six of these hold:

- The record is vouched (`vouched()`).
- It has no `RELEASED:` line.
- Every `HELD:` id reads `closed` by `dep_states()`.
- `start` itself offers no new `hold`, so no new wait has appeared.
- `run_digest()` of the run as it stands equals `RUN:`.
- `(tier, stage)` is still in `HOLDS`, with no `restart`, `upgraded` or `reask`.

Otherwise `why` names each failed condition in words. One of these is "`<id>` was dropped, not landed". Another is "the run the yes approved is not the run that would start now: the base branch's factory config or gate changed". While anything still waits, `starts` is false, with "still waits on `<ids>`", and the question offers the hold as today. `test_a_released_hold_starts_only_when_nothing_changed` is parametrized over: all closed (starts), one dropped, one unknown, still waiting, `rounds` changed in the base branch's `.sdlc/factory.toml`, `[commands] check` changed on the base branch, a new `edits` wait, an unvouched record, and a released record. It fails if any case but the first starts.

R6. One yes, one run. `factory.py hold <NNN> --release` adds a `RELEASED: <UTC stamp>` line to an approving record, vouched before it is written. It runs only when `release_state()` says `starts`, and otherwise refuses, writing nothing and naming `why`. A record with `RELEASED:` approves nothing again: `start` reads it as a plain hold (R4). `test_a_release_is_spent_once` fails if a second `--release` succeeds, or if `start` after a release gives `starts` true.

R7. `factory.py hold <NNN> --wait` waits out the hold and writes nothing. Every `HOLD_POLL` seconds it reads `dep_states()` for the record's ids, through a pause the tests stand in for, as `parking._pause()` is. It returns once no id reads `waits`, the record is gone or won't read, or the change's `(tier, stage)` has left `HOLDS`. It then prints `release_state()`'s reading. `test_hold_wait_returns_when_the_last_wait_closes` fails if it returns while an id still waits, writes any file, or prints a reading other than `start`'s `released`.

R8. A landing reports each hold it released. `landing.py`'s `cmd_land_close()` adds `released` to its JSON after `sdlc.py close`. That is each open change whose `runs/held.md` names the closed change and whose every `HELD:` id now reads `closed`, with its `change`, its `approves` (null for a plain hold) and, for an approving one, `starts` and `why` from `release_state()`. `train --run`'s exit JSON carries the union as `released`. The train's steps (`RUN_STEPS`) and their order are unchanged. `test_a_close_reports_the_holds_it_released` (`tests/test_land.py`) and `test_the_loop_reports_released_holds` (`tests/test_train.py`) fail if a plain hold, an approving hold or one still waiting on another change is reported wrongly.

R9. `/sdlc:status` and the board name an approved run. `scripts/factory_records.py` gains copies of `APPROVES_RE` and `RELEASED_RE` and a `held_approves()` reader, pinned against `factory.py`'s in `tests/test_modules.py`. `held_step()` in `scripts/sdlc.py` reads them. An approving, unreleased hold that is still waiting reads `waits on <ids> to land, then builds on its approved run`. Once none waits, it reads `/sdlc-factory:build NNN starts its approved run, with no question`. A plain or spent hold reads as today. `test_the_held_record_is_one_name` gains approving and released texts. `test_held_step_names_an_approved_run` fails if any of the three forms reads otherwise.

R10. The build skill runs the approving hold and starts the released run. In `plugins/factory/skills/build/SKILL.md`:

- `hold.answer`, chosen or typed, runs `hold <NNN> --on <hold.on> --approves <hold.approves> --run <hold.run>`. The typed plain answer runs `hold <NNN> --on <hold.on>`.
- After an approving hold, the supervisor runs `hold <NNN> --wait` with `run_in_background`. When it exits, the supervisor runs Step 0 again.
- When `start` gives `released.starts` true, the skill asks no question. It runs `hold <NNN> --release`, then `fresh`. A `fresh` refusal is shown, naming the change, and stops. Then, for `approves: spec`, Step 1's spec-writer runs, and its draft is shown and asked at Step 2 as today. For `approves: build`, `stage <NNN> build` and the builder run, as after a yes.
- When `starts` is false, the skill shows each `why`, naming the change, then asks `start`'s question.

The skill still has exactly one WAIT heading, every command is covered by its existing `factory.py hold *` rule, and no bash block holds `if` or a loop. `tests/test_skills.py` enforces these. `test_the_build_skill_starts_a_released_hold_without_asking` fails if the skill doesn't name `hold <NNN> --wait`, `hold <NNN> --release`, `--approves`, `--run` and `released.starts`.

R11. The land skill's Step 4 reports each of the loop's `released`, naming the change. A plain hold reads `/sdlc-factory:build NNN asks`. An approving hold that starts reads: it starts in the supervisor waiting on it, or with `/sdlc-factory:build NNN` and no question. An approving hold that doesn't start gives its `why`. `test_the_land_skill_reports_released_holds` fails if `plugins/factory/skills/land/SKILL.md` doesn't name `released` in Step 4.

R12. Autopilot is unchanged. `scripts/autopilot.py` isn't edited, and every form of `hold` (`--approves`, `--release`, `--wait`) is refused under a live autopilot run, as the plain hold is. The `autopilot` case of `test_hold_refuses` is parametrized over those forms and fails if one writes anything.

R13. The docs say what the hold now approves. Four places change:

- `plugins/factory/README.md`: the hold paragraph and the `runs/held.md` row of its files table (`APPROVES:`, `RUN:`, `RELEASED:`).
- `docs/REFERENCE.md`: the board paragraph's next-step wording.
- `cmd_hold()`'s docstring.
- `held_question()`'s docstring.

`test_the_docs_name_the_approving_hold` fails if the README doesn't name `yes, build once`, `APPROVES:` and `hold <NNN> --wait`, or if REFERENCE.md doesn't name `starts its approved run`.

## Design

**What the yes records.** At the build skill's WAIT, `start` already words the hold through `held_question()`. It now also returns `hold.approves` and `hold.run`. `run` is `run_digest()` over the same fields `build_question()` and `build_preview()` read: the tier, `_base_check()`, `_sensitive()`, the reviewers, rounds, light depth, `models_at`, `max_runs`, `mode` and `ui`. All of them are already resolved from the base branch in `cmd_start()` and `cmd_seed_start()`. The hold's answer is a yes option carrying the same preview as `yes`, so the run it approves is in front of the person. After the yes, `hold` recomputes the digest and refuses a mismatch, as `open-seed` refuses a draft changed since `shown` was written. Then it writes:

    HELD: 288, 290
    SINCE: 2026-12-07T10:00:00Z
    APPROVES: build
    RUN: <sha256>

It appends the ledger's line for that text first (`_vouch()`). An approval to spend paid runs is a record like a gate's, read only while the ledger vouches for it. The plain typed answer writes the two-line record as 291 does, and so does every hold made before this change. The approving reading needs the `APPROVES:` line, so an old record can never be read as an approval.

**When it's released.** `release_state(root, folder, start_out)` is the one rule. It reads `held()` and the new `APPROVES:`, `RUN:` and `RELEASED:` lines, checks `vouched()`, runs `dep_states()` over the `HELD:` ids, and compares `run_digest()` of the run as `start` now reads it. `cmd_start()` calls it after `waits_on()`, so a new overlap that would offer a hold now blocks the release: the person weighed the changes named then, not this one. `hold --wait` and `land --close` call it too, so `start`, the wait and the landing never disagree. It reads a hold only at `(tier, stage)` in `HOLDS`, where `status` already reads `held`.

**Who starts it.** The supervisor, the person's own build-skill session, starts it, as it already waits out a park with `park --wait`. After an approving hold it runs `hold <NNN> --wait` in the background. That command polls `dep_states()` and writes nothing, so a Close commit made by a train, by `/sdlc:close` or in another session releases it alike. When it exits, the supervisor runs Step 0 (`config`, `start`). With `released.starts`, it runs `hold --release` (spending the yes), `fresh`, then the agent the approval names. A Tier 2 held with no spec gets the spec-writer, and Step 1/Step 2 then show and ask the draft as they do today, so nothing builds on an unseen spec. Every other approving hold is already at `design` (Tier 2, spec written at the hold) or `plan` (Tier 1), and goes `stage <NNN> build` then the builder.

If the supervisor's session has ended, nothing is waiting. The landing then reports the release (R8, R11), and `/sdlc:status` and the board name `/sdlc-factory:build NNN` as starting with no question (R9). That command takes the same `released.starts` path, so the person types a command but answers no question.

**When it stops instead.** Each of the intent's stops has its own check:

- `fresh` refuses: the existing refusal, shown and stopped, after `--release` has spent the yes, so the next `/sdlc-factory:build` asks.
- The run changed: the digest differs.
- A wait was dropped: `dep_states()` says `dropped`.
- An unknown id, a new wait, an unvouched record or a spent record: each its own `why`.

In each of these the skill shows `why` and asks `start`'s question as it stands, which offers a new hold where something still waits.

**The landing's report.** `cmd_land_close()` calls a new `factory.released_by(main, base, closed_name)` after `sdlc.py close`. It lists each open change (`_change_trees()`) whose record names the closed change and has no `HELD:` id still waiting. The train's exit JSON gathers these as `released`. No step, order, lock or `RUN_STEPS` entry changes, and the landing starts no agent for another change.

**Records.** `runs/held.md` gains three line kinds, `APPROVES:`, `RUN:` and `RELEASED:`, each matched by a regex in `factory.py` and copied in `factory_records.py`, pinned. `HELD_RE` and `held()` keep their meaning. Every write uses `encoding="utf-8", newline="\n"`.

**Edge cases.** If a change it waited on closes between `start` and `hold`, `hold` refuses as today and `start` asks afresh. If two waits land in two trains, only the second close reports the release. If the base branch's `.sdlc/factory.toml` or `[commands] check` changes while the change waits, the digest differs and the skill asks. If a person edits the intent while it waits, the release doesn't stop: they made the edit (left open below).

## Contracts touched

- **A skill's WAIT, what it approves and when (`.sdlc/SDLC.md`, Always Tier 2; AGENTS.md, Skills).** This is the change's centre, and it is loud on purpose: the build skill's WAIT answer `yes, build once <n> land` now approves a run that starts later, at a moment the landing decides, not the person. It stays inside the promise three ways. The question and its preview name the whole run before the yes. The script refuses a hold whose run changed since it was shown, and refuses a release whose run changed since the yes. `RELEASED:` spends the yes on one run ("Approval is for this run only" stays true). The skill keeps exactly one WAIT heading, one `AskUserQuestion` dialog with 2–4 answers, and its yes options carry the preview. No policy text needs to change, though a person may want AGENTS.md's factory paragraph to name the hold as the second deferred approval beside autopilot's (left open below).
- **No spec built on unseen (AGENTS.md, The factory; README, The approvals).** Autopilot alone builds on specs no person read. A released `spec` hold runs only the spec-writer, and its draft is shown and asked as today.
- **The records ledger (`vouched()`, `RECORDS_LEDGER`).** An approving `runs/held.md` is vouched before it is written and read as an approval only while vouched, so a file written in a worktree is never one. A plain record stays unvouched and approves nothing, as today.
- **Base-branch config only.** The digest is built from `load_config()`, `_base_check()` and `_sensitive()`, all read from the base branch, so a change can't move its own approved run.
- **`factory.py` never imports `sdlc.py`; core reads the factory's records through copies in `scripts/factory_records.py` alone, pinned (`tests/test_modules.py`).** The new regexes and `held_approves()` follow that rule. Core writes nothing new.
- **The landing train (`landing.py`, a `[review] sensitive` path).** Only `land --close`'s output and the loop's exit JSON gain `released`. `RUN_STEPS`, the train's state, its locks and its commits are untouched, and nothing in `landing.py` starts an agent. Being sensitive, the diff runs at full depth.
- **Autopilot.** `autopilot.py` isn't edited. Every new `hold` form is refused under `autopilot_running()`, as `hold` is.
- **Narrow `allowed-tools`, no logic in bash.** The new commands are covered by the build skill's existing `factory.py hold *` rule. Polling and the release rule live in the script (`hold --wait`, `release_state()`), never in a bash loop.
- **Windows.** No new platform module. Every `write_text` passes `newline="\n"`, and the paths compared are git's or `as_posix()`.
- **Metrics.** The hold's dialog is the build skill's WAIT answer and is read as its approval as today. The released run's turn has no dialog, which is the stop the change removes. No trailer or event changes.

## Alternatives rejected

- **The landing starts the released builds itself.** The train's loop runs only `RUN_STEPS`, from the main checkout, and the land skill grants no `agent`, `fresh` or `stage`. Starting another change's builder mid-train would widen what an unattended landing may do and would put a supervised run under no supervisor. The intent also keeps the train unchanged. So the landing reports and the supervisor starts.
- **Reading every existing hold as an approval.** The holds made since 291 were answered to a question saying "starts no agent". Reading them as approving would spend paid runs nobody approved. They stay plain (R4).
- **Hashing the question text as the record of the run.** The question changes between hold and release for reasons that aren't the run: the spec clause goes once `write-spec` runs, and the waits clause goes once they land. The digest is over the run's own fields.
- **Storing the approval in `intent.md`'s frontmatter.** It would be committed with the change and would add a frontmatter key a host reads (Always Tier 2 on its own). Agents run in that tree. `runs/held.md` is already the hold's record, and the ledger vouches for it.
- **A skill-side loop to wait for the close.** Bash loops can't be covered by an `allowed-tools` rule. `hold --wait` follows `park --wait`'s shape.
- **Having `sdlc.py close` report released holds.** Core would have to judge factory approvals. `status` and the board already show a released hold after any close, by hand or by train.
- **Approving the build behind a spec drafted after the hold.** It would build on a spec no one read, which only autopilot may do.

## Verification

Run from the change's worktree:

```bash
./check.sh
uv run --group dev pytest -q tests/test_factory.py tests/test_land.py tests/test_train.py tests/test_modules.py tests/test_skills.py -n auto
uv run --group dev pytest -q -m portable
```

Healthy output: ruff and the formatter report nothing, pytest is all green (the new tests named in R1–R13 among them), and `claude plugin validate --strict` passes.

The person's own check, a paid run: in a supervisor session, hold a small change on an open one with `yes, build once <n> land`. See `/sdlc:status` read `waits on <n> to land, then builds on its approved run`. Land the waited-on change with `/sdlc-factory:land` and see Step 4 report the release. Then watch the supervisor's `hold --wait` exit and the builder start with no question. Repeat with `rounds` changed in the base branch's `.sdlc/factory.toml` between the hold and the landing: the supervisor should show why and ask.

