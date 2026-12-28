---
id: 652
slug: checks-written-to-run-unattended
kind: spec
created: 2026-12-28
updated: 2026-12-28
---

# 652 — Acceptance checks are written so the factory can run them itself · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. **R1. The checks template prescribes only shapes the read-only list passes.** `templates/checks.md`'s `sh` block prompt gives three shapes, each in backticks with its pattern in single quotes:
   - a short token: `grep -qF 'token' <file>`
   - a phrase a rewrap can split: `grep -qzE 'a[[:space:]]+b' <file>`
   - absence: `grep -cF 'x' <file> | grep -qx 0`, which fails on a renamed file where `! grep` passes

   It no longer names `tr` or a `<` redirect. `builder.md` carries the same text through the existing pin, `test_the_factory_builder_starts_checks_from_the_same_text_as_the_template`. The check is a suite test, `test_the_checks_templates_shapes_pass_the_read_only_list`. It takes every backticked command from the template's `sh` block prompt, fills `<file>` with `README.md`, and asserts there are at least three. It asserts each one gets `None` from `landing.read_only_command()` run against the repo root, and that none holds `tr `. It fails on today's template, whose `tr … <` shape the list refuses.
2. **R2. Each prescribed shape does what the template says, on the grep the platform has.** A suite test, `test_the_prescribed_check_shapes_behave`, runs each shape through `sh -c` in a scratch directory:
   - The phrase shape passes on a file whose phrase is split across a newline, and fails on a file without the phrase.
   - The absence shape passes on a file without the token. It fails on a file holding the token, and on a missing file.
   - `! grep -q` on the missing file passes, which pins why the template doesn't prescribe it.

   The suite runs this on BSD grep on macOS, here, and on GNU grep in CI on Linux.
3. **R3. The builder is told its check must pass the list.** `plugins/factory/agents/builder.md` says this outside the template copy:
   - The factory runs a check before the landing, unattended, only when the read-only list passes every command in it.
   - A check the list refuses is sent back to the builder in the same round (the loop's `fix`), unless it names `"$SDLC_BASE"`.
   - The builder then rewrites the check in a shape the list passes, or says in its report why no such shape can prove it.

   The check is the `checks.md` section *The builder is told its checks must pass the read-only list*.
4. **R4. `snapshot` records the off-list checks of the build it hashes.** `factory.py snapshot <NNN> --round <N>` reads the change's checks through `sdlc.py checks`, as `check_warnings()` does. It writes `build/round-<N>.off-list.md`, vouched, with one line per check that `read_only_command()` refuses: the check's name, its command and the refusal's words. A check whose command holds `"$SDLC_BASE"` is left out. With no `checks.md`, or every check on the list, there is no file, and a stale one for that round is removed. If `sdlc.py checks` fails, there is no file either: it never refuses the snapshot. The check is a suite test in `tests/test_factory_loop.py` covering four cases:
   - a `tr -s '[:space:]' ' ' < README.md | grep -qF 'a b'` check is recorded with its name and why;
   - an on-list check and a `git diff --quiet "$SDLC_BASE" -- README.md` check leave no record;
   - rewriting the check on-list and snapshotting again removes the record;
   - the record is in the records ledger.
5. **R5. The loop names `fix` for a round whose checks are off the list and untold.**
   - **When.** `verdicts` names `fix` for round N when three things hold: the round's build is unreviewed, its vouched `build/round-<N>.off-list.md` names a check, and no told line (R6) of the run has that check's name and command. The named checks appear in a new `off_list` field, as name, command and why.
   - **Precedence.** This comes after `direct` and before the park, the gate and the review. It holds whether the gate hasn't run, is green, or is red; when red, it is the same `fix` the red gate names.
   - **No record.** An unvouched or missing off-list record reads as none: the loop goes on as today.

   The check is a suite test in `tests/test_factory_loop.py`. A round with R4's `tr … <` check reads `fix`, with the check named in `off_list`, both before the gate and with a green gate on record. With only on-list checks, `"$SDLC_BASE"` checks, or a hand-written off-list file, it reads `gate`.
6. **R6. The builder is told each off-list check once, and the run goes on.**
   - **The prompt.** `agent <NNN> --task fix` on R5's reading sends `prompts/fix.md`'s new `checks` part, naming each check, its command and the list's why. It adds the existing `main` part only when the round's gate is red.
   - **The record.** Once the fix's report is filed, each told check gets a line in `runs/checks-told`, vouched, holding the round and a digest of its name and command. A failed session records nothing, so the loop names `fix` again.
   - **After the tell.** With every off-list check told, `verdicts` reads on (`gate`, then `review`), even when a check is still off the list. The precheck then holds that check, as today, and nothing stops the run.
   - **Telling again.** A check whose command changed and is still off the list is told again. So is every check after a restart, since its builder is a fresh session; told lines from before the restart's round don't count.

   The check is a suite test in `tests/test_factory_loop.py`. It asserts the prompt holds the check's name and why. After a filed fix, `verdicts` reads `gate`. An edited command reads `fix` again, and so does a restarted run.
7. **R7. A check naming `"$SDLC_BASE"` stays with the person.** It is never told, and the precheck still holds it. The check is the test in R5 for "never told". For "still held", it is a `read_only_command()` case in `tests/test_train.py`'s refusal table, `git diff --quiet "$SDLC_BASE" -- README.md`, refused on `$`.
8. **R8. The precheck passes a change whose checks are all in the prescribed shapes.** `factory.py precheck` on a change whose three checks use R1's shapes, against a file they hold, records `ran: true`, `verdict: PASS`. `landing._accept_state()` reads `PASS` on the build as it stands, so the landing names no `accept` before the commit. The check is a suite test in `tests/test_land.py` beside `test_precheck_runs_read_only_checks_and_marks_no_landing`.
9. **R9. Core's phrase-grep warning prescribes the on-list shape.** `PHRASE_GREP_WARNING` in `scripts/sdlc.py` (605) names `grep -qzE 'a[[:space:]]+b' <file>` as the fix in place of `tr -s '[:space:]' ' ' < <file> | grep -qF '…'`. The warning is still never a refusal, and `_greps_a_phrase()` reads as today. The check is in `tests/test_acceptance.py`:
   - `test_a_phrase_grepped_line_by_line_in_a_doc_is_warned` asserts the new shape is in the warning and `tr -s` is not.
   - Its table gains `grep -qzE 'reopen[[:space:]]+a[[:space:]]+draft' README.md`, not warned.
   - A new test asserts the shape the warning names, `<file>` filled, gets `None` from `landing.read_only_command()`.
10. **R10. The read-only list isn't widened, and autopilot's hold isn't changed.** `READ_ONLY_PROGRAMS`, `READ_ONLY_GIT` and `READ_ONLY_REFUSED` stay as they are. `autopilot.hold_causes()` still holds a change with an off-list check. The check is `tests/test_train.py`'s `read_only_command()` refusal table, which gains `tr -s '[:space:]' ' ' < README.md | grep -qF 'a b'` (refused on `<`), `! grep -q x README.md` (refused, `!` not a program on the list) and `cat "$(git rev-parse --show-toplevel)/README.md"` (refused on `$`).
11. **R11. The docs say what the loop now does, and stop prescribing `tr`.** The `checks.md` section *The docs name the off-list tell and no tr shape* checks each of these:
   - `docs/REFERENCE.md`'s acceptance-check paragraph names the on-list phrase shape in place of `tr -s '[:space:]' ' ' < <file>`, and says a factory build's off-list check is sent back to its builder in the round.
   - The factory README's *The loop's states* `fix` row says it also answers off-list checks, once a check.
   - The README's `snapshot` account names the off-list record.
   - Its list of a run's records names `build/round-<N>.off-list.md` and `runs/checks-told`.
   - Its precheck account says most held checks are now told to the builder first.
   - The build skill's `fix` bullet says the builder is sent the gate's record or the off-list checks.

## Design

**Taken as given, each checked in the code.**
- **What the precheck does.** It holds a change's checks when any command fails `read_only_command()`, and runs them all otherwise (`landing.cmd_precheck()`). A vouched `PASS` on the build as it stands already makes the landing treat them as passed: they get no `accept` before the commit, and the train's stacked recheck still runs them (`landing.py:705`, 308 R11). So R8 needs no new code, only a test that the prescribed shapes reach that path.
- **Why the handback can't refuse.** A builder report written after `decision.md` is a stop that only a ship by hand clears (`run_state.py:293`, 406 R5). The refusal must land before the approver.
- **Why the loop's reading can't parse `checks.md`.** `run_state.loop_state()` runs no process but `git` (its docstring). The factory never parses `checks.md` itself: it asks `sdlc.py checks` (`check_warnings()`) or `preflight` (`landing._checks_now()`), both subprocesses. So the judging happens where a process may run, and the loop reads its record.
- **Where that is.** `snapshot` runs after every builder report, from the build skill and from autopilot's `build`, `fix` and `rework` steps. Its docstring says the build is whole once it has run, so it is the one point that sees every build, rework, fix, direction and answer as left.

**The pieces.**

1. **The guidance (R1–R3, R9).** The template's prompt line is rewritten with the three shapes in backticks, single-quoted patterns. `builder.md` gets the same text through the pin, plus one paragraph after the copy saying R3's three facts. It doesn't list the programs: `READ_ONLY_PROGRAMS` is said once, in `landing.py`, and the fix prompt gives the list's own why for each check. Core's 605 warning names the `grep -qzE` shape. `_pipeline_greps_a_phrase()` doesn't change: with no literal whitespace in its pattern, the shape is already not warned, and a `tr` pipeline a person writes by hand still reads as joined.
2. **The record (R4).**
   - **Where.** `cmd_snapshot()`, after it writes `round-<N>.files`, calls a new `off_list_checks(root, folder)`.
   - **What it does.** The function asks `sdlc.py checks` as `check_warnings()` does and runs `landing.read_only_command(command, root)` on each check. It leaves out any command holding `"$SDLC_BASE"`.
   - **What it writes.** `build/round-<N>.off-list.md`, through `_vouch()`, one `- <name>: <command> — <why>` line a check, with `newline="\n"`. When nothing is off, it writes nothing and removes a stale file.
   - **On failure.** A failed `sdlc.py checks` writes nothing and is never a refusal, so the loop falls back to today.
   - **Naming.** The file sits beside `round-<N>.gate.md`. Its suffix keeps it out of `round-(\d+)\.md` readers and apart from `land-<n>.checks.md`, the approver's judgement.
3. **The reading (R5).**
   - **What it reads.** `loop_state()` reads the vouched record of the built round, through a reader in `run_state.py`, which only it calls (`tests/test_modules.py`'s rule). It drops each check whose name and command digest is on a told line of `runs/checks-told` at or after the run's restart round. What is left becomes `out["off_list"]`.
   - **Where it decides.** A new branch sits after `direct` and before `parked`: `elif unreviewed and out["off_list"]: next = "fix", round = built`.
   - **Its effect.** The checks are rewritten before the gate runs, so one gate covers them. If the builder's own `check` was already taken as the gate, the edit to `checks.md` voids it as any edit does, and the gate runs again.
   - **Docstring.** `run_state.py`'s module docstring gains the two records it now reads.
4. **The tell (R6).**
   - **The prompt.** `_task_prompt()` for `fix` joins the parts: `main` when the gate is red, and `checks` when `off_list` is non-empty. `PROMPT_PARTS["fix"]` gains `"checks": "rel checks"`. The new part is one line in `prompts/fix.md`. It names the checks and says to rewrite each in a shape the read-only list passes (the shapes `builder.md` gives), or to say in the report why none can prove it. Then report.
   - **The record.** `cmd_agent()`, once it files a `fix` report, appends the told lines to `runs/checks-told` through `_vouch()`. Its docstring names the file among what it writes.
   - **The report.** It is added to `build/round-<N>.md` as a gate fix's is, so the reviewers and the approver read any "why it can't". The landing already shows a held check with the list's why.
5. **What doesn't change.**
   - `STEPS`, `TASKS`, `TASK_STEP`, `RESUMES`, `AUTOPILOT_STEPS` and the build skill's bash blocks are untouched. `fix` is already a step, a task, autopilot's `agent --task fix` plus `snapshot`, and a skill rule.
   - The fix's cost row keeps its purpose, `gate-fix`, so a checks-only fix is counted there.
   - `GATE_FIXES` counts red gate attempts from the gate record, not fix tasks, so a tell never brings the third-red-gate stop closer.

**Edge cases a reader can meet** (REVIEW.md, *A new rule blind to a kind already there*):

| Case | What happens |
| --- | --- |
| No `checks.md` | No record, as today |
| `checks.md` written only in a rework, a direction or an answer | Snapshotted after that report, told in that round |
| A docs round | Its builder edits the kept docs alone, and a check it leaves is told like any |
| An upgrade | Resumes the same session, so told lines stand |
| A restart | A fresh session: told again |
| A fix whose own rewrite is still off the list, with an edited command | Told again, at most once a distinct command |
| A check the builder rewrites from off-list to on-list | No record at the next snapshot: nothing named |
| A patch round or a landing that edits checks | Not the build loop: `checks_clearance()` still stops on an off-list changed check, as today |
| Autopilot | `fix` already maps; an excused off-list check is still a `hold_causes()` cause |

## Contracts touched

- **`factory.py` never imports `sdlc.py`.** The checks are read through `sdlc.py checks` as a subprocess, as `check_warnings()` already does, and never parsed in the factory. Core gains no knowledge of the factory: R9 changes a warning's words, and the warning names a shell shape, not the factory. The refusal lives in the factory, not in core `vet`, as the intent's Contracts say.
- **`run_state.py` runs no process but `git`.** It stays inside this rule. It reads two vouched records; the subprocess runs in `snapshot` and `agent`, which already run processes.
- **No agent but the builder runs `checks.md`.** Nothing new runs a check. The builder is only told, and the precheck, the landing and `accept` are unchanged.
- **Acceptance checks are never rerun by a later change.** Untouched.
- **A record is a verdict only while the records ledger vouches for it.** Both new records are written through `_vouch()`. An unvouched off-list record reads as none, which is today's behaviour, not a pass. An unvouched told line tells nothing it would otherwise skip.
- **`STEPS` and the README's table bound every step.** No step is added. The `fix` row is reworded and stays the row `tests/test_factory_park.py` holds `fix` to.
- **Skills invariants.** The build skill's `fix` bullet changes in prose only. No bash block, `allowed-tools` rule or WAIT changes.
- **One shape for the shipped docs, and the factory's copy of the template.** `templates/checks.md` keeps its frontmatter-free shape, its `>` note and its one prompt inside a `## ` section. `builder.md` carries it byte for byte (`test_defaults.py`). `templates/` is `[review] irreversible`, so the change gets the deep review. A host's own override in `.sdlc/templates/` keeps its old text.
- **`[review] sensitive`.** `landing.py` is read only, not edited (`read_only_command()`'s list is fixed by R10). `autopilot.py` and `train.py` aren't edited, so autopilot never holds this change for touching its own code (`own_paths()`).
- **Windows.** The new writes pass `newline="\n"`. No platform module is imported, and the subprocess call reuses `_sdlc()`.
- **Concurrent with 648.** 648 makes checks run under errexit, and edits the same lines of `templates/checks.md` and `builder.md`; whichever lands second keeps both. R1's absence shape is a pipeline whose first stage exits 1. POSIX `sh` errexit leaves earlier pipeline stages alone, so the shape holds under 648.

No invariant needs to change.

## Alternatives rejected

- **Widen the list for `$(...)`, loops or `case`.** Checks are agent-written and their output reaches a public repo. `cat "$(…)"` could print a file from outside the checkout into history. The list is the safety, as the intent says.
- **Add `tr`, a `<` from a path inside the checkout, or `\` line continuation.** The security note judged these safe, but the prescribed shapes make each unneeded. Each widening is a security call of its own, and the intent's Constraints rule out any the spec doesn't name.
- **Refuse at `stage <NNN> test` (the handback).** By then `decision.md` exists. A builder edit after it is a stop only a ship by hand clears (406 R5), so the rewrite would be unreviewed and undecided.
- **A kept line before the approver, through `rework`.** This was the intent's recommendation. A kept line exists only after every reviewer has read the off-list check and the arbiter has weighed it. When nothing else is kept, it buys a whole review round for a checks rewrite and counts against the round limit. At the limit, no rework is left to carry it. The same-round `fix` is told before the gate and the review, so the reviewers read the rewritten checks and no round is spent.
- **A new loop step, `checks`.** It behaves the same as reusing `fix`, but it would add a step to `STEPS`, `TASKS`, `TASK_STEP`, `RESUMES`, the README's table and the build skill. It would also add one to `AUTOPILOT_STEPS` in `autopilot.py`, a sensitive path that holds its own changes under autopilot.
- **Judge the checks inside `loop_state()`.** That needs either a process, which breaks `run_state.py`'s rule, or a factory-side copy of `sdlc.py`'s checks parser to keep pinned.
- **Stop the run when a told check stays off the list.** The person running it at landing is today's cost, one prompt. A stop costs a rerun and more of their attention than the prompt it saves.
- **Leave `checks.md` out of the gate's digest, to save the re-gate after a tell.** That changes what a gate attempt vouches for. It's a separate change, and builders who follow R1's shapes rarely meet the tell.
- **The subtraction: drop the precheck's held path, or the person's pre-commit `accept`, for every check.** It would run agent-written commands the list refuses without a person, which is exactly what the list exists to stop.
- **The subtraction: keep only the short-token shape.** It would drop the phrase check that 605's warning exists for, so a rewrap would fail it and a negated one couldn't fail. The `grep -qzE` shape keeps that guarantee on the list.

## Verification

- `./check.sh` should be green: ruff, the format check, the full pytest and `claude plugin validate --strict`.
- Run the new and changed tests by name:
  - `uv run --group dev pytest -q tests/test_factory_loop.py -k "off_list or checks_told or snapshot"`
  - `uv run --group dev pytest -q tests/test_land.py -k precheck`
  - `uv run --group dev pytest -q tests/test_train.py -k read_only_command`
  - `uv run --group dev pytest -q tests/test_acceptance.py -k phrase`
  - `uv run --group dev pytest -q tests/test_defaults.py -k "checks or template"`

  Each passes, and R1's test fails if the template's `tr … <` line is put back.
- `uv run --quiet --script scripts/sdlc.py drift` should report nothing. If it names `templates/checks.md`, run `scripts/sdlc.py record` from the change's checkout.
- `uv run --quiet --script scripts/sdlc.py accept <NNN>` on this change should pass every section of its own `checks.md`. Those sections are written in R1's shapes, so this change's own precheck passes them unattended.
- **The person's check.** On the next factory build of a change with acceptance checks, `precheck` should record `PASS` rather than `HELD`. `/sdlc-factory:land` should name no `accept` for that change before the commit, and the train's stacked recheck should still run them. If a build writes an off-list check, the board's step track should show a `fix` before the round's gate, and the builder's report should say what it rewrote or why it couldn't. This needs a paid factory run, so it is the person's.

**Boundaries.**
- **Always:**
  - Tell the builder each off-list check once.
  - Judge with `read_only_command()` exactly as the precheck does.
  - Fall back to today's behaviour (held, run by the person) when a record is missing, unvouched or unreadable.
  - Write this change's own checks in on-list shapes.
- **Ask first:** any widening of `READ_ONLY_PROGRAMS`, `READ_ONLY_GIT` or `READ_ONLY_REFUSED`; any change to `autopilot.hold_causes()`; any change to what a gate attempt's digest covers.
- **Never:**
  - Run a check outside `accept` or `precheck`.
  - Refuse or warn on a host's hand-written checks in core.
  - Stop a run for a check the builder was told about.
  - Touch `/sdlc:ship`'s prompt before it runs checks.

