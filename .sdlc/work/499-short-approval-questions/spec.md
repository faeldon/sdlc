---
id: 499
slug: short-approval-questions
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 499 — Approval questions are short and plain, with the full terms one answer away · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

This change covers the two factory commands whose questions are longest. The first is `start --for build`, for a change and for a seed, in every form it asks: plain, spec draft, restart, restart with Fable offered, upgraded, re-ask, Fable chosen, patch round, and held (hold first, overlaps only, `hold_only`). The second is `land-check`. `spec_question()`, ship's question and the core skills' WAITs keep their questions as they are, for a later change (see the questions below).

"Today's text" means what `build_question()`, `seed_question()`, `patch_question()`, `holding.held_question()` and `landing.land_question()` return on the base branch this change branches from, for the same inputs.

R1. **Two texts, one call.** `start --for build` and `land-check` each emit three things from the same output they already build:
- `question`: the short form (R2).
- `details`: today's text up to its closing ` (<answers>)`, byte for byte.
- `typed`: the answers left out of the dialog (R5).

The golden tests that pin today's question for each form above, in `tests/test_factory_depth.py`, `tests/test_factory_seed.py`, `tests/test_holding.py`, `tests/test_patch_round.py` and `tests/test_land.py`, pin `details` to that text instead. A test fails if any clause of today's text is missing from `details`.

R2. **The short form's shape.** `question` is, in order:
- One opening line saying in plain words what the yes does, as a sentence starting `Yes ` (`Yes opens 2026-12-20-36 as Tier 2 change NNN-slug, writes its spec and builds it.`, `Yes lands 2 changes in this order, 497-a, 498-b: …`).
- Zero or more lines starting `⚠ `, one for each fact R4 names for this run.
- At most one line starting `Also, typed: `, naming each answer in `typed` except `no`.
- A last line: the constant `SHORT_ASK`, `Approve, on the full terms show the details prints?`, then ` (<answers>)`.

A test parses every form's `question` into these parts and fails on any other line. A test also fails unless `metrics._ends_with_question(question)` is true for each form. That keeps the text fallback a question as metrics reads one.

R3. **What is the same on every run stays out.** Take a fixture whose base branch sets everything a clause reads: `[commands] check` and `round_check`, `[review] sensitive`, a `[ui]` with `serve`, `shoot` and `paths`, `ids_from: github` and `worktree_setup`, with no fact R4 names but the setup command. A test asserts that its build and Tier 2 seed `question` name none of these:
- the gate command
- a reviewer's name
- a round count
- the light depth
- `DOCS_ROUND_CLAUSE`
- the `[ui] serve` command
- `read-only list`
- `max_runs`
- the permission mode

The same test asserts that each `question` is at most 70 words, answers included.

R4. **What needs the person's eye is always in the short form.** Each fact below, on a fixture that has it, appears in `question`: a test per fact fails when it is only in `details`. All the facts come from fields the commands already compute (`start`'s `waits_on`, `hold`, `fable`, `reask`, `restart`, `upgraded`, `nits_beyond`, `worktree_setup`; `land-check`'s `signals`, `gated` and `cases`), never from a list kept by hand.
- **On the opening line**, for a build: what the form does, which is a restart's archive and round, an upgraded run's round, a spec draft's write, or a patch round's answer ids. For a seed: every id, its tier, the GitHub issue a yes opens (with `ids_from: github`), and the new worktree and branch off the base.
- **As `⚠ ` lines**, for a build or seed:
  - no gate configured
  - each role on Fable, with `FABLE_SPEND`
  - a re-ask's roles and round, as a paid run
  - a restart's Fable offer, with `Recommended:` and its reasons when recommended
  - each wait that holds, worded by `wait_text()`, and that the hold answer starts the run once they all close
  - each overlap, in the same code as the open change's symbols (`same_code()`) or not in the same code, and that the landing train absorbs it
  - each nit taken in beyond the group
  - the `worktree_setup` command a seed's yes runs from the main checkout
- **As `⚠ ` lines**, for a landing:
  - each change's `signals`, joined by `; ` on one line led by the change's name
  - `not gated`, and why, when the base names no `[commands] check`
  - the skills' cases' total ceiling (`at most $<n>`) when any change has cases

R5. **At most four answers, `show the details` always among them.** Every form's answers keep today's answers and add `show the details`. The answers starting `yes` come first, in today's order, then `show the details`, then the rest in today's order. The first four are the dialog's, in `question`'s parentheses. The rest are `typed`, in that order, plus `hold.answer` and `hold.plain` wherever today's `hold.typed` holds them. `hold.typed` keeps its meaning. So `no` leaves the build, landing and Tier 1 seed dialogs. The Tier 2 seed's `change the tier` goes to `typed`, and a held question's overflow is typed as today. A parametrized test over every form asserts all four points:
- there are at most four dialog answers
- `show the details` is among them
- dialog answers plus `typed` equal today's answers plus `show the details`, in that order
- every `hold.typed` entry is in `typed`

R6. **`show the details` is never an approval.** `metrics._reply("show the details")` is not `approve`. A test in `tests/test_metrics.py` builds the transcript entries of an `sdlc-factory:build` span: an `AskUserQuestion` call answered `show the details`, then the same dialog answered `yes`. The entries follow the shape of the existing dialog fixtures. The test asserts that the `yes` stop is the gate and the first is a `question`. A second test does the same for an `sdlc-factory:land` span.

R7. **What a yes binds is unchanged.** The hold's `run` digest (`run_digest()`) and the seed's `SEED_SHOWN` record are built from the same inputs as today. Neither hashes `question` or `details`. The existing tests that pin `hold.run` and the `shown` keys pass with no edit to what they assert. A new test asserts that `SEED_SHOWN`'s keys are exactly `intent`, `spec`, `ids`, `setup`, `hold_only` and `notes`.

R8. **The build and land skills ask it.** Each WAIT says these things:
- Ask `question` as before.
- `show the details`, chosen or typed (in Other or in the text fallback), prints `details` whole, exactly as printed. It then asks the same dialog again from the same output, never running `start` or `land-check` again. It writes nothing and approves nothing.
- An answer in `typed`, typed, is taken as that answer.

Each skill also quotes the short form and keeps its quote of the fullest `details` form, so `test_the_land_skill_passes_a_changed_impact_by_value` and `test_the_script_gates_each_build_before_any_reviewer` read the details' quote. Check: the `checks.md` section `## show the details in the build and land WAITs`.

R9. **The docs say it once.** `plugins/factory/README.md` states the shape in one paragraph: the short form, `show the details`, `typed`, and that the yes approves the details whether or not they were opened. Each README sentence saying "the question names" a fact R4 doesn't list now says the question's details name it. `AGENTS.md`'s skills invariant gains one clause: where the script gives `details`, the dialog offers `show the details`, which prints them and asks again. Check: the `checks.md` section `## the shape is documented`.

## Design

**One helper, three callers.** `factory.py` gains `short_question(opening, eye, answers, typed) -> str`, which assembles R2's lines, and `dialog_answers(answers) -> tuple[list[str], list[str]]`, which orders and cuts by R5. `landing.py` and `holding.py` are bound to `factory.py`'s globals already, so they call these as `factory.short_question` and `factory.dialog_answers`. Neither loads anything new. `SHORT_ASK` and `DETAILS_ANSWER = "show the details"` are constants in `factory.py`.

**The long builders stay as they are.** `build_question()`, `seed_question()`, `patch_question()`, `held_question()` and `land_question()` keep their text and signatures. `details` is their result's `rpartition(" (")[0]`, the same split `held_question()` already makes, and their answers are the input to `dialog_answers()`. A short builder sits beside each: `build_short()`, `seed_short()`, `patch_short()`, `holding.held_lines()` and `landing.land_short()`. Each reads the same dict its long builder reads (`start`'s `out`, `land-check`'s `batch`) and returns the opening line and the `⚠ ` lines. Both texts come from one dict in one call, so they can't disagree about the run. `held_lines()` returns the hold's `⚠ ` lines (each holding wait, each overlap, through `wait_text()` and `same_code()`, which `_overlaps()` already uses). `start` adds them after the form's own lines.

**`start` and `land-check`.** Where `start` sets `out["question"]` today (the patch branch, the build branch, the held wrap, `cmd_seed`'s start), it now sets `out["details"]`, `out["question"]` and `out["typed"]`. `land-check` sets the same three keys beside `shown`, all three None with an empty batch. `preview`, `shown`, `hold`, `fable.preview` and `clear` are unchanged. Autopilot reads none of `question`, `details` or `typed`, so it is untouched.

**Edge cases.**
- With refusals, `start` emits no question and no details, as today.
- A patch round with `words_required` has answers `yes, <words> / show the details / no`.
- A landing with one change and one signal gets one `⚠ ` line.
- A Tier 2 seed's `typed` holds `change the tier` even with no hold.
- A typed `no` is still a no. So is a dismissed dialog, as every WAIT already says.

**Metrics.** `show the details` matches none of `APPROVE_RE`, `FIX_RE` or `REVISE_RE`, so `_reply()` reads it as `other`. The `first_approval` placement both factory skills have picks the first `approve` in the span. No code change is needed there, only R6's tests, which pin it against a later regex edit. The text fallback still ends `…? (<answers>)` on its last line, so `_ends_with_question()` reads it as a question (R2).

## Contracts touched

- **The skills invariant (`AGENTS.md`).** One WAIT heading. Its literal question asked in an `AskUserQuestion` dialog of 2–4 answers. Only a chosen yes approves. Yes options carry the preview. The design stays inside every part: the question is still the script's, asked literally, and R5 keeps four answers at most. `show the details` doesn't start with `yes`, so the pinned sentence "Only a chosen `yes` (or `yes, …`) … approves" already excludes it. Yes options carry the same `preview` as today. R9 *adds* one clause to the invariant. That is an addition to the policy doc, not a change to what it says, and it is called out here so the person's yes on this spec covers it.
- **"Ask `start`'s `question` literally, as printed; never word your own."** Kept word for word. `question` is now the short form, and `details` is printed as literally. The supervisor never adds a word of its own to either. The notes' example of that mistake is what R4's `⚠ ` lines replace.
- **Writes before a WAIT.** `show the details` writes nothing and reruns no command, so no new write appears before the WAIT, `SEED_SHOWN` included.
- **`open-seed` runs `worktree_setup` "after build's yes alone, the question naming it".** The short form names the command on a `⚠ ` line (R4), so this stays true of `question` itself, not only of `details`.
- **073's rule that the one question names the gate the yes lets run** (`test_the_script_gates_each_build_before_any_reviewer`). `details` names it always, and the short form names it only when there is none. The rule now holds of the question's details, and the test reads the skill's quote of the details form (R8). This narrows a test docstring, not the policy doc.
- **The hold's `run` digest and the seed's `shown` hashes** name what a yes approved by its inputs, never by the question's text (R7). Shortening the text moves neither.
- **`[review] sensitive`.** `plugins/factory/scripts/landing.py` is on the list, so the change gets the deep review. It is Tier 2 by `.sdlc/SDLC.md` too: it changes how a skill's WAIT step asks, though not what it approves or when.

## Alternatives rejected

- **Subtraction: shorten the long builders themselves.** That would drop terms from the one text that records what the yes approved, and the short form would then have to carry everything and grow back (the notes' reason for keeping the long form). The long text stays, as `details`, unchanged.
- **The supervisor summarising beside today's question** (from the notes). The person would still read the long question in the dialog, and the summary would be unrecorded wording.
- **One fixed short line per skill, with no run-specific facts** (from the notes). It would hide the same-code overlap the person most needed to see on 497.
- **Dropping the long form** (from the notes and the intent). The person would lose the one place the full terms are said.
- **The notes' example's step lines** (`≤3 rounds, ./check.sh on each build`). The intent says what is the same on every run is left out, and the intent wins. Those terms are in `details`.
- **The notes' example's `change something` answer, folding the edit answers into one.** It needs a second question the script would have to word and a second choice for every edit. `typed` already exists for overflow (`hold.typed`), and the edits left in the dialog are the common ones.
- **The details as the preview of the `show the details` option.** It puts the long text back in the dialog, which is the thing this change takes out. It would also be cut at 40 lines, and it can't be reached on a surface that shows no previews. Printing in the chat and asking again works everywhere, the text fallback included.
- **One structure the skill renders both forms from** (intent's first open question). The skill would then join clauses itself, which is wording a question of its own. Two strings from the script keep every word the script's.
- **Every WAIT in this change.** There are 21 WAITs, most of them already one short sentence. The factory's build and landing questions are the long ones the person meets most, and the supervisor's view in the notes agrees.

## Verification

- `./check.sh` is green: ruff, the formatter check, the whole suite and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_factory_depth.py tests/test_factory_seed.py tests/test_holding.py tests/test_patch_round.py tests/test_land.py tests/test_metrics.py tests/test_skills.py` passes, R1–R7's tests among them.
- `uv run --quiet --script plugins/factory/scripts/factory.py start <a seed id> --for build` prints a `question` of a few lines ending `Approve, on the full terms show the details prints? (yes / show the details / …)`, a `details` equal to the old question, and a `typed` list.
- The `checks.md` sections `## show the details in the build and land WAITs` and `## the shape is documented` exit 0 through `factory.py accept`.
- The person's checks:
  - Run `/sdlc-factory:build` on a seed with an overlap, and a landing with a signal. Each dialog should open with the plain line, show the `⚠ ` line, offer `show the details`, print the old text when that is chosen, and ask the same dialog again.
  - If `evals/` holds cases for the factory's build or land skill, run them through `sdlc.py run-cases`. It is a paid run, so it is the person's.

