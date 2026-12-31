---
id: 779
slug: landing-recommends-a-way
kind: spec
created: 2026-12-31
updated: 2026-12-31
---

# 779 — The landing question recommends landing directly for two or more changes, and a pull request for one · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

What this design takes as given, each checked in the code:

- `land_question()` in `plugins/factory/scripts/landing.py` words the landing question's full terms. It ends them with its answers in parentheses. `land_short()` words the short form's opening line.
- `factory.ask_fields()` splits the long text at its last ` (`, so `details` is everything before the answers. `factory.dialog_answers()` puts first every answer that starts with `yes`, in the order the long text gives them. Then comes `show the details`, then the rest. Past four, the rest are typed. So the order of the answers in the long text is the order of the dialog.
- `cmd_land_check()` passes the direct offer (`offer`) only for a batch that isn't empty or clear, and only where pr-check's `direct.offered` is true. `land_question()` uses it only with `pr`.
- Autopilot's `land-check --asking` is refused (`asking_refusal()`). `train.way_refusal()` refuses `--way direct` to `--by auto` and to `autopilot`.
- `cmd_land_check()` reads whether the base branch names a `[commands] check` as `factory._base_check(root, trunk) is not None`, at its line 2513, before it folds in `pr_gate`. A direct train's tip gate is that check. Where it is None, the tip is not gated (`land_question()`'s `gated`).
- The land skill adds `--way direct` to `train --begin` only on `yes, land directly` (`SKILL.md` Step 3, `pr.md`). Every other yes, `yes, with a change` included, begins a train that proposes.
- `n` in `land_question()` and `land_short()` is `len(batch)`: the changes the question names. That is after `[land] batch` cuts the list, and with `excluded` changes left out.
- The precedent for a recommendation is `build_short()`'s `Recommended: yes, on Fable, … since …` and `holding._recommended()`. Each is one sentence, `Recommended: <answer>, since <why>.`, worded by the script.

R1. Direct first, for two or more. This holds when the direct answer is offered, the batch names two or more changes, and the base branch names a `[commands] check`:
- The long question's answers read `yes, land directly / yes / yes, with a change / leave one out / no`.
- The dialog is then `yes, land directly`, `yes`, `yes, with a change`, `show the details`.
- `typed` is `leave one out`, `no`.

Check: `test_a_qualifying_account_is_offered_the_direct_answer` in `tests/test_land_direct_train.py`, rewritten to assert this order. It fails if `yes, land directly` isn't first.

R2. Today's order otherwise. When the direct answer is offered and either the batch names one change, or the base names no `[commands] check` whatever the count, the answers keep today's order: `yes / yes, with a change / yes, land directly / leave one out / no`. The dialog is `yes`, `yes, with a change`, `yes, land directly`, `show the details`.

Check: a new test with three cases. Each fails if the direct answer comes first:
- `land-check 001` on the two-change host.
- `land-check` on a two-change host whose committed config names no `[commands] check`.
- The same host with `land-check 001`.

R3. The recommendation sentence. Whenever the direct answer is offered, the short form's opening line names one recommended answer and says why, in one sentence, right after `DIRECT_SHORT`. It is one of three constants in `landing.py`:
- **`DIRECT_RECOMMENDED`**, for R1's case: `Recommended: yes, land directly, since pull requests land one at a time, each waiting for its own checks and its merge before the next is proposed, while landing directly gates the batch once at the tip and closes each change with no wait{checks}.`
- **`PR_RECOMMENDED`**, for one change on a base that names a check: `Recommended: yes, since one change lands in about the same time either way, and {checks} before it reaches {base}, not after.`
- **`UNCHECKED_RECOMMENDED`**, for a base that names no `[commands] check`, whatever the count: `Recommended: yes, since {base} names no [commands] check, so landing directly would check nothing before the changes land, while {checks} before each reaches {base}.`

Exactly one of the three appears.

Check: a test on `land_short()` that covers one change and two, each with and without the local check. It asserts the formatted sentence in the opening and the other two absent.

R4. What `{checks}` says. It comes from the base branch's `[git] pr_checks`, read as `pr_gate`:
- In `DIRECT_RECOMMENDED`, with checks named: `; the checks its pull requests would wait for ({names}) run only once the changes are on {base}, where its CI runs them`. With none named, it is empty.
- In `PR_RECOMMENDED`, with checks named: `its pull request's named checks ({names}) pass`.
- In `UNCHECKED_RECOMMENDED`, with checks named: `each pull request's named checks ({names}) pass`.
- In `PR_RECOMMENDED` and `UNCHECKED_RECOMMENDED`, with none named: `{base}'s rules run on its pull request`.

`{names}` is `", ".join(pr_gate["checks"])`.

Check: a test parametrized over `land_short()` with `pr_gate` set or None. It asserts each fragment where it belongs and nowhere else.

R5. A plain `yes` still proposes. With the direct answer offered, in every case of R1 and R2, the question still says so: the opening still begins `Yes proposes <n> change…` and still carries `DIRECT_SHORT`.

Check: the R3 test asserts both.

R6. Not in `details`. The recommendation is never part of `details`, the terms the yes approves. `details` stays byte for byte what it would be today, in every case of R1 and R2.

Check: `test_the_direct_terms_name_the_push_and_no_pull_request` keeps its `endswith` assertion unchanged, and adds that `Recommended:` is not in `details`.

R7. A question that doesn't offer the direct answer is unchanged, byte for byte. That covers no role, a role below the floor, a role that can't be read, a base that lands locally, and a clear batch. It means the short form, the details, `typed` and the preview.

Check: `test_the_question_is_today_s_unless_direct_is_offered` (686 R2), with its `TODAY` fixtures untouched. It fails if any recommendation or reordering leaks into a question that doesn't offer the direct answer.

R8. The count is the batch the question names, never the changes ready or picked. On the two-change host:
- With `[land] batch = 1`, the question names one change and recommends the pull request.
- `land-check 001 002` recommends landing directly.
- `land-check 001`, the rerun after `leave one out`, recommends the pull request.

Check: a new test over those three readings.

R9. Every answer still does what it does today:
- `land-check --asking` records `direct: true` for any offered question, whatever its count and whether or not the base names a check.
- `train --begin --way direct` refuses as it does today.
- A change the marshal adds to a direct train is still proposed (`DIRECT_JOINS`).

Check: `test_the_shown_record_says_whether_direct_was_offered`, extended with a one-change question. `test_way_direct_refuses_at_begin` and `test_a_change_the_marshal_adds_to_a_direct_train_is_proposed` stay as they are.

R10. The docs say what the question now does:
- `plugins/factory/skills/land/pr.md`'s `yes, land directly` paragraph gives the dialog's order in both cases: two or more changes on a base that names a check, and otherwise. It also says the opening carries the script's `Recommended:` sentence.
- `docs/REFERENCE.md`'s *A direct train* paragraph and `plugins/factory/README.md`'s direct-landing sentence each say which answer is recommended: for two or more changes, for one, and on a base with no `[commands] check`.
- None of the three gives a host's timings.

Check: a `## ` section of the change's `checks.md` whose `sh` block exits 0 only while each file's direct-landing paragraph names the recommendation. Only a deliberate revert could break this.

## Design

**The case.** Both builders work out the same three cases, from the count and the local check:
- `direct`: `n >= 2` and a local check.
- `pr`: `n == 1` and a local check.
- `unchecked`: no local check, whatever `n`.

A small pure helper beside the constants, `_recommends(n, checked)`, returns the case. It is called only where the direct answer is offered. The test of R2 and R3 reads it through the builders' output, not the helper itself.

**Where the order is set.** `land_question()` gains one keyword, `checked: bool = True`. In the branch that builds `answers` for `pr` and an offered `direct`:
- The `direct` case gets `f"{DIRECT_LAND_ANSWER} / yes / yes, with a change / leave one out / no"`.
- The other two get today's string.

Nothing else in `land_question()` changes. `details` is cut before the answers, so it stays byte for byte as today (R6). `factory.dialog_answers()` needs no change, since it already keeps the yes answers in the long text's order. So the dialogs in R1 and R2 follow.

`cmd_land_check()` passes `checked` to both builders. It takes the value from the `gated` it computes before `gated or bool(pr_gate)`, renamed to keep the two apart. `land_question()`'s existing `gated` argument keeps its meaning.

**Where the recommendation is worded.** `land_short()` gains the same `checked` keyword. Inside its existing `if (direct or {}).get("offered"):` branch, after `DIRECT_SHORT`, the opening gets the case's sentence:
- `DIRECT_RECOMMENDED`, `PR_RECOMMENDED` or `UNCHECKED_RECOMMENDED`, formatted with `{base}`.
- `{checks}` comes from the fill-ins R4 names: `DIRECT_CHECKS_AFTER`, `PR_CHECKS_NAMED`, `EACH_CHECKS_NAMED` and `PR_RULES`.

All of them are constants beside `DIRECT_SAID`, each with a comment naming this change, in the file's style. `PATCHED_SHORT` and the marshal's line follow as today. Where the direct answer isn't offered, none of this runs. So R7 holds by construction, and its existing test pins it.

**Why the opening, and not a `⚠ ` line.** `⚠ ` lines are facts about this batch that need the person's eye: signals, not gated, the cases' ceiling. A recommendation is advice about the answers. It reads best beside `DIRECT_SHORT`, which already says what the other yes does. `short_question()` stays as it is, shared by the build, seed and land questions.

**The count.** `n = len(batch)` in both builders. That is already the batch after `[land] batch` and exclusions (R8). `leave one out` reruns Step 0 without the named change, so the new question counts afresh. A change the marshal adds later never reaches the question, and `DIRECT_JOINS` already says it is proposed.

**The record and `--way direct`.** `write_shown(..., offer is not None)` records the offer, not the order. `train --begin --way direct` checks that record. So neither changes (R9).

**The skill.** `SKILL.md` needs no edit:
- Step 2 already asks the script's `question` literally, and orders the options as its parentheses do.
- Step 3 already adds `--way direct` only on `yes, land directly`.

`pr.md`'s sentence "The dialog then holds `yes`, `yes, with a change`, `yes, land directly` and `show the details`" becomes false for a batch on a checked base. It is rewritten to give both orders, and to say the opening carries the script's `Recommended:` sentence, which the skill quotes as given (R10).

## Contracts touched

- **The skills' WAIT** (AGENTS.md, *Invariants*, Skills). The land skill still asks its literal question in an `AskUserQuestion` dialog of four answers, each labelled as written. Only a chosen yes approves, and every yes option carries the same `preview`. A recommendation approves nothing: dismissed, empty or timed out is still a no. The skill's text is untouched, so `test_every_wait_asks_in_a_dialog` and `test_every_wait_names_its_preview` read what they read today.
- **Only the named steps push.** The base branch is pushed directly only behind a train's `yes, land directly`. Moving that answer first doesn't change when the push runs: only on that chosen answer, through `close --way direct`.
- **The script words the question** (the land skill's "never worded your own"). All three sentences are `landing.py` constants, and the skill quotes them.
- **`[review] sensitive`.** `plugins/factory/scripts/landing.py` is listed, so the change gets the deep review.
- **Autopilot never lands directly** (AGENTS.md, *Autopilot*; `train.way_refusal()`). There is no new path: autopilot's land-check never asks, and begin still refuses the way.
- **Nothing about a project** (`tests/test_nothing_local.py`). The measured 15–20 minutes and 18 minutes stay in the intent. No constant, doc or test carries a host's timing or name. Test data uses the existing neutral `aa`/`bb` changes.
- **Design rule (a prescription added).** The change adds one sentence of question text. It is worded from facts the script already holds: the count, `pr_checks` and the local check. It adds no instruction to the model. A fact couldn't do instead, because the person asked for the question itself to recommend.

No invariant needs to change.

## Alternatives rejected

- **Landing a batch directly without asking** (the subtraction). The intent keeps both ways. The direct way belongs to one role, and a person may want a teammate's look at a batch.
- **One pull request for the whole batch.** It would remove most of the wait this answers. But it isn't filed, and it would be a new way of landing, not a recommendation.
- **Putting the recommendation in `details` too,** as the build question's Fable recommendation is. `details` is the terms the yes approves, whether or not it is opened, and a recommendation approves nothing. Keeping it out keeps `details` byte for byte, and gives a recommendation nothing to be read as a term.
- **`(Recommended)` on the option's label.** The skill labels each option as written. `train --begin --way direct`, and the metrics' reading of the WAIT's answer, go by that label. A changed label would break both, or need a second spelling of each answer.
- **The host's measured timings in the sentence.** The plugin knows nothing about how long a host's checks take, and reading them from gate records would add a reader and a guess. The reason the count gives holds on any host: one at a time, against once at the tip.
- **A config key for the threshold or the default way.** The intent adds no key, and two is where landing one at a time starts to cost.
- **Recommending the direct way on a base with no `[commands] check`, and saying it gates nothing.** The intent's Outcome now puts the plain `yes` first there for any count. A direct landing would check nothing before the changes land, while a pull request still runs the base's rules or its named checks.
- **A `yes, with a change` that lands directly.** Out of scope: it keeps proposing, as today, which is how the intent's open question was resolved.

## Verification

- `uv run --group dev pytest tests/test_land_direct_train.py -q`: everything passes, including the rewritten R1 test and the new tests for R2, R3–R5, R8 and R9.
- `uv run --quiet --script plugins/factory/scripts/factory.py accept <NNN>`: the R10 `checks.md` section exits 0.
- `./check.sh`: green, `claude plugin validate --strict` included.
- The person's, at the next landing of two or more factory changes in this repo (`[git] land = "pr"`, `direct = "admin"`, `[commands] check` set):
  - The dialog lists `yes, land directly` first.
  - The opening's sentence names `linux, windows` as running only once the changes are on `main`.
  - Using `leave one out` until one change is left brings `yes` back first, with the pull request recommended.
  - After a direct landing, the Windows job runs on `main` afterwards. The person watches it, as before.

