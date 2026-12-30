---
id: 693
slug: defaults-confirmed-not-asked
kind: spec
created: 2026-12-30
updated: 2026-12-30
---

# 693 — A default is confirmed at the landing, not asked on its own, and an overturned call is recorded · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-30-47

**Carrying a default to the landing**

R1. `weigh_text()` offers `- CONFIRM:` on every change. If it is given sensitive paths and a `closes:` value, it still returns `common.md`'s `weigh` part. The `weigh-no-confirm` part and `no_confirm_why()` are removed. `test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue` fails if the returned text says CONFIRM is barred. It replaces the assertion on `no_confirm_why()` in `tests/test_factory_decisions.py`.

R2. `run_state.uncarried()` no longer takes sensitive paths or `closes:`. Take a READY whose open defaults each have one `- CONFIRM:` line, on a change that touches a `[review] sensitive` path and closes an issue. It gives no problem, provided the build follows each default (R3). `test_a_confirm_on_a_sensitive_change_is_carried` fails if `loop_state()` reports `UNCARRIED` for it.

R3. A new `factory.unfollowed_defaults(root, folder)` lists each open default the build doesn't follow yet, in id order, as `{id, source, question}`. Such a default:
- was raised by a role other than the builder;
- has no unfenced `- BUILT: D<n>` line for it, either in a builder report of a loop round after the round its `source` names, or in the report of a done patch round (`built_lines()` with `done_patches()`);
- doesn't name only builder defaults the build follows (`echoes_followed_builder()`).

A builder's own open default is always followed. Superseded, settled and decided lines, looks and findings are never listed. `tests/test_factory_decisions.py` has one test for each of these cases, and each fails if its case is listed wrongly:
- a builder's default;
- a reviewer's default built in a later round;
- a reviewer's default with a `BUILT` line only in its own round;
- a reviewer's default built in a done patch round;
- a reviewer's default built only in a patch round that stopped;
- a supervisor's default (no round);
- a superseded default;
- a settled default.

R4. The builder's rework prompt (`agent --task rework`, outside a light run's docs round) names each default `unfollowed_defaults()` lists, by id, source and question, in a new `rework.md` part, `defaults`. The part asks the builder to do one of two things for each. It can build it and say `- BUILT: D<n>: <what you built>`. Or it can raise a `- DECISION: [default] (supersedes D<n>) …` saying what it built instead. A test fails if a rework prompt for a round with such a default lacks the part or the id. It also fails if the part appears with none listed, or in a docs round.

R5. The approve prompt names the defaults `unfollowed_defaults()` lists, in a new `common.md` part, `weigh-unfollowed`. That part says the approver may neither settle nor carry any of them: it must give `- ESCALATED:`. A test fails if an approve prompt with one lacks the part and the id.

R6. The script enforces R5 in two places:
- **`uncarried()`.** A READY that gives a `- CONFIRM:` line for an unfollowed default leaves it uncarried, with why: `the build doesn't follow it yet`. The approver gets one mend through `mend.md`'s `confirm`.
- **`cmd_decisions()`.** A `- SETTLED:` line for an unfollowed default ticks nothing. It is listed in `unsettled` with the same why (`_settle_refusal()`).

Two tests fail if either path lets such a line through.

R7. The landing never confirms a default the build doesn't follow:
- `land_signals()` puts a change holding one under `excluded`. The reason names each id, its source, and `/sdlc-factory:decide NNN` as the way on.
- `land_parts()`'s `assumed` never lists such a default, so `_dispose()` never ticks it `CONFIRMED`.

`test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing` fails if a READY change carrying a security reviewer's open default with no later `BUILT` line is in the batch. In the same test, the same change with a later builder `- BUILT:` line for that default must be in the batch, with the default under `assumed`.

R8. An open default stays a landing signal (`open`, `assumed`). Take a batch whose only open default is CONFIRMed, on a change that touches no other signal. It is never `clear`, so it never lands `by=auto`. A test fails if `land_check` gives `clear` true for it.

**The approver's rule, in its prose**

R9. The prose rule reads the same in `agents/approver.md`, `prompts/common.md`'s `weigh` and `prompts/mend.md`'s `confirm`:
- A default about scope, policy or cost is never SETTLED. It may be CONFIRMed when the build follows it, on any change, including one that touches a sensitive path or closes an issue.
- The approver never settles or carries a blocking line, a default the prompt names as unfollowed, or a default about a destructive operation, a secret or a published interface the person hasn't approved. It escalates those.

`checks.md` section `the-approver-carries-scope-defaults` fails if either of these sentences comes back in approver.md or common.md: "never CONFIRM on a change whose diff touches a sensitive path", "never CONFIRM one: those are the person's". It also fails if the new rule's sentence is missing from any of the three files.

**What decide asks**

R10. `ask`'s `items` leave out each open default that has a current `- CONFIRM:` line and that the build follows. `ask` lists those in a new `carried` part instead, each as `{id, text, default, reason}`. `ask --answered` never says `decide` for one: a change whose only open lines are carried says `ship`. A test fails if a READY with one carried default gives an item for it, or if `--answered` says `decide`.

R11. `ask <NNN> --take D<n>[,D<m>…]` puts each named settled or carried default back in `items`. A settled one comes as `kind: default` with its `settled` reason, and a carried one with its `confirm` reason. Each keeps its options, default first. A named id that is neither is refused, with why: open but not carried, decided, superseded, a look, a finding, or unknown. A test fails for each named case.

R12. The decide skill handles these lines as follows. `checks.md` section `decide-takes-a-settled-call` fails if any of these steps leaves `SKILL.md`.
- **Its argument.** Its argument-hint names the settled or carried calls to answer now, `[NNN] [D<n>,… — a settled or carried call to answer now]`. Step 0 runs `ask <NNN> --take <ids>` when the person named any.
- **Showing.** It shows `carried` as one block, unasked, beside `settled`.
- **Asking a settled call.** For a settled item, the dialog offers its alternatives, plus `leave it settled`, which records nothing.
- **Recording an overturn.** Step 3 rewrites an answered settled line. It replaces ` → settled by the approver: <reason>` with ` → decided: <answer>` and adds `  - OVERTURNED: <reason>` as the last indented line under it.

**Reading an overturned call**

R13. `read_ledger()` reads a ticked default whose last indented line is `  - OVERTURNED: <reason>` as follows: `decided` true, `decided_by` `person`, `answer` the person's, `settled` None, and a new `overturned` set to the approver's reason. On any other line, the `OVERTURNED` line is ignored. `run_records.OVERTURNED_RE` is the one pattern both scripts read. A test fails if an overturned line reads as settled, or if a stray `OVERTURNED` line under a look, an open line or an autopilot answer changes how that line reads.

R14. Each existing reader treats an overturned line as the person's changed answer:
- `unbuilt_answers()` and core's copy in `run_records.py` list it `changed` until a later builder report has a `- BUILT:` line for it. So `ask --answered` says `rebuild`, `status` names it, and the landing gives an `unbuilt` signal.
- `echoes_followed_builder()` and its copy no longer count it as followed.

A test for each reader fails if it reads the overturned line as settled. The existing copy-pinning tests still pass.

R15. The landing shows both calls for an overturned line:
- `land_parts()` gives `overturned`, each as `{id, text, reason, answer}`.
- `land_blocks()` lists them under `Overturned by you:` as `D3: <question> → <answer> (the approver had settled it: <reason>)`.
- The `Settled by the approver` heading becomes `Settled by the approver (/sdlc-factory:decide NNN D<n> overturns one first)`.

A test on `land_blocks()` fails if either the heading or the line is missing.

R16. The person's landing yes records each settled call it showed:
- `train --begin` records the settled ids in the change's train entry (`settled`), as it records `findings`.
- `land --by person` then adds `  - SHOWN AT LANDING` as the last indented line under each of those lines that is still settled (`_see_settled()`, beside `_see_findings()`).
- A rerun adds nothing twice, and autopilot's yes (`_dispose()` alone) never adds it.

Three tests fail on the three cases.

R17. `run_records.autonomy_counts()` gives `settled_calls` as `{"shown", "overturned"}`:
- `shown` counts settled lines marked `SHOWN AT LANDING`, plus overturned lines.
- `overturned` counts overturned lines.

An overturned line counts in neither `defaults.changed` nor `defaults.settled`, nor in `asked`. A test fails on a ledger holding one of each kind.

R18. `retro._autonomy()` gives `overturned` as `{"count", "n", "rate", "unmeasured"}`:
- `count` and `n` are summed from `settled_calls` over the window's factory changes.
- `rate` is `count / n`.
- When `n` is 0, `count` and `rate` are null and `unmeasured` is `OVERTURNED`. The signal is then among the unmeasured signals; otherwise `unmeasured` is None and the signal is left out of them.

`_autonomy_text()` gives a line `- Settled calls overturned: <count> of <n> (rate <r>).`, or `- Settled calls overturned: unmeasured (<OVERTURNED's reason>).`.

A window of changes from before this one, with ledgers and `Close` commits as they are now, reads as unmeasured and never as 0. `test_retro.py`'s tests at 4895 and 5191 change to assert this. A new test fails if such a window gives a count of 0.

**Old records**

R19. Ledgers and `Close` commits from before this change read exactly as now in every count but `overturned`: same `defaults` marks, `asked`, `defaults_settled` trailer and `unbuilt`. The existing fixtures in `tests/test_retro.py` and `tests/test_factory_decisions.py` pass unchanged, apart from the assertions R1, R2 and R18 name.

**Nit 2026-12-30-47**

R20. Two git reads that were thrown away are dropped:
- `_landing_hashes()` hashes only the paths that can land. It asks `landing._unlanded()` about `_changed_paths()` first, then hashes what is left (`_tree_hashes()` gains a `paths` argument). A test fails if an unlanded ignored output is read to hash it.
- `train._bring_up_behind()` reads only how far each change is behind, through a new `landing._behind_count()` that `_behind_base()` also uses. It no longer reads the paths both changed. A test that records git calls fails if `_bring_up_behind()` runs a `diff --name-only` against the base.

## Design

**What changes, in one line each.** The approver may carry (CONFIRM) any default the build follows, whatever it is about and whatever the change touches. The script now knows which defaults the build doesn't follow, and keeps those from being settled, carried or confirmed. Decide stops asking carried defaults and can take back a settled call. The ledger records an overturned call so the retrospective can count it.

**"The build follows it" (R3).** This is the rule `unbuilt_answers()` already applies to a decided default kept as is (218, 456), applied to the line while it is still open. The code answers how to tell: a builder's raise is its own build. A reviewer's, the approver's or a supervisor's default is followed only once a builder report after it says `- BUILT: D<n>`, either in a later loop round or in a done patch round.

`unfollowed_defaults()` lives in `factory.py`, since `run_state.py`, `landing.py` and `cmd_decisions()` all call it. It reuses `built_lines()`, `done_patches()` and `echoes_followed_builder()` and adds no new parsing.

Autopilot's `unbuilt_defaults()` stays as it is, with its own reading. Autopilot's holds don't change, and nothing it held before passes now (Alternatives).

**Where an unfollowed default goes.**
- **While rounds remain**, the builder's next rework prompt names it (R4). The builder either builds it and says `BUILT`, or supersedes it with a default of its own, which is followed by definition.
- **Once the rounds are over**, the approve prompt names it, and the approver must escalate it (R5, R6). Decide asks it with its options. A kept answer is then a decided default `unbuilt_answers()` lists as `kept`, so `ask --answered` says `rebuild`, and `/sdlc-factory:build NNN`'s patch round builds it.
- **At the landing**, a change still carrying one is excluded, so no yes can confirm it (R7). This only catches what got past the two steps above, such as a ledger from before this change or a refused mend.

**The bars removed.** `no_confirm_why()`, `common.md`'s `weigh-no-confirm`, and the sensitive/`closes:` arguments of `weigh_text()` and `uncarried()` go. `loop_state()` passes `unfollowed_defaults()`'s ids to `uncarried()` instead of `run["sensitive"]` and `closes`.

The bar on settling a scope, policy or cost default stays, and only in the prompt, as it is now. The script can't tell what a default is about. The `- REASON:` word could tell it, but 442 keeps that word for the retrospective alone.

**Decide.**
- `ask` gains `carried` (R10) and `--take` (R11). `--take` puts named settled or carried lines into `items`, where Step 1 asks them like any other item.
- The skill's existing `Bash(… factory.py ask *)` rule covers the flag.
- A settled call taken and answered with an alternative is recorded by the skill's `Edit` after its WAIT, which is how it already writes every answer: the words never go on a command line.
- The rewrite in R12 turns the line into a plain person's decided default, with a changed answer. The approver's reason moves to an indented `  - OVERTURNED:` line under it. This is the same pattern as `- REASON:` and `- RISK:`: indented lines no line reader matches, and `sub_lines()` stops before them.

Because the line is then an ordinary decided default, every existing reader treats it correctly with no new case to handle: `unbuilt_answers()` and its copy, `echoes_followed_builder()` and its copy, `escalation_lines()`, `open_ledger()` and `_settle_refusal()`. That avoids this repo's failure class *A new rule blind to a kind already there*. R14 pins the readers whose answer depends on it.

**The landing.**
- `land_parts()` gains `overturned` (R15).
- `train --begin` records `settled` beside `findings` in the train entry.
- `_see_settled()` mirrors `_see_findings()`: it runs only under `land --by person`, before `sdlc.py ship`, so the marks go into the change's own commit.
- `SHOWN AT LANDING` is an indented line too, so a settled line still reads as settled everywhere else.

**The retrospective.** `autonomy_counts()` reads the two indented marks with one helper, `ledger_settled_marks(lines)`, shaped like `ledger_reasons()` and in core, since only core reads them back.
- `shown` counts only lines a person's landing yes marked, plus overturned lines.
- A change landed before this one carries neither mark, so it adds nothing to `n`, and a window of such changes reads as unmeasured (R18). This is the intent's recommendation, "every settled call on a change the person landed", made into a record. Without the record, an old window's settled calls would count as shown and never overturned, which would read as 0.
- `n` doesn't include calls the person saw only at `/sdlc:ship` by hand, or on autopilot's landings, where the person saw nothing.

**Nit 2026-12-30-47 (R20).**
- `_landing_hashes()` lists the paths, drops what can't land, then hashes, so the gate's ignored output is never read.
- `_behind_base()` is split into a count (`_behind_count()`) and the shared paths. `_bring_up_behind()` calls only the count. `land_signals()` still gets both.

**Docs.**
- In `factory.py`: the module docstring (*Decisions that are a person's*), and the docstrings of every function named above.
- `plugins/factory/README.md`: *Decisions that are a person's*, *The patch round*, and the autonomy line at 1736.
- `docs/REFERENCE.md`: the `overturned` figure at 3122.
- `docs/FEATURES.md` / `docs/PROCESS.md`, wherever `tests/test_feature_map.py` names the new `--take` flag or the figure.
- The decide skill and `land/SKILL.md`'s list of signals.

## Contracts touched

- **An agent never ticks a decision the person didn't answer.**
  - CONFIRM still ticks nothing.
  - The landing's `CONFIRMED` tick is still the person's yes, now limited to defaults the build follows (R7).
  - `SETTLED` is still the approver's own mark, refused on an unfollowed default (R6).
  - An overturn is written only by decide's `Edit`, after its WAIT, with the person's chosen or typed answer.
  - `SHOWN AT LANDING` is written only by `land --by person`.
- **Approval is per question, and covers only what it showed.**
  - The landing's yes confirms only what `assumed` listed, with what the build assumed and the approver's reason.
  - It marks shown only the settled ids its train entry recorded at `--begin`, never one settled afterwards.
  - Decide's yes records only the answers its preview showed, an overturn included.
- **`Sdlc-Landed: by=auto` only for a batch with no signal.** An open default is still `open` and `assumed`, and a settled one is still `settled` (R8). An overturned one is an `unbuilt` signal until a patch round builds it.
- **Autopilot's calls are never the person's, and autopilot gains nothing.**
  - `unbuilt_defaults()` and `hold_causes()` are unchanged.
  - The landing's new exclusion (R7) applies to autopilot's landings too, so it can only hold more.
  - Autopilot never runs decide, so it never overturns or takes a line. Its CONFIRMed defaults on a sensitive or `closes:` change still meet the `sensitive` and `issue` signals, which autopilot's risk budget weighs as before.
- **The ledger's marks are read by both scripts** (AGENTS.md, *The factory*). `OVERTURNED_RE` and the `SHOWN AT LANDING` text live in `run_records.py`, which both load. Core's copies (`_unbuilt`, `_echoes_followed_builder`) stay pinned to the factory's by their existing tests.
- **`factory.py` never imports `sdlc.py`**, and `run_state.py`'s module boundary holds (`tests/test_modules.py`): `unfollowed_defaults()` is called from `landing.py` and `factory.py`, so it lives in `factory.py`.
- **Metrics: extend, never redefine.** No `Sdlc-*` trailer changes. `defaults_settled` still counts every line ever settled, overturned ones included, since the approver did settle them. The new figures come from the records in the change's commit.
- **Old records read as before** (intent constraint, R19).
- **`/sdlc:ship` still shows every assumed default and every settled one.** `open_ledger()` and ship's preflight are untouched. A line the person overturned is their own decided answer, which ship shows as it shows any.
- **Sensitive paths.** `landing.py` and `train.py` are `[review] sensitive`, so this change gets the deep review. Nothing here changes how `risk_paths()` reads a change.
- **No policy invariant needs to change.** The bar on scope/policy/cost CONFIRMs was the approver's own prompt rule (202), not an AGENTS.md invariant.

Boundaries:
- **Always:** the build follows every default the landing confirms, the landing shows it first, and an overturn keeps the approver's reason.
- **Asks first:** a settled scope, policy or cost default is never settled at all; it waits for the landing's yes.
- **Never:** the approver settles or carries a default about a destructive operation, a secret or an unapproved published interface; autopilot overturns or takes a call; the change adds a question decide didn't ask before, other than one the person names with `--take`.

## Alternatives rejected

- **Removing the bars alone** (the subtraction). It drops 17 of the 20 questions, but the three security defaults on 565, 584 and 651 show that a landing's yes would then confirm code nobody wrote. Telling followed from unfollowed is the part that makes the removal safe.
- **Letting the approver also SETTLE scope, policy and cost defaults.** That would drop the landing's line for them too, but it would make an agent's policy call stand on its own word. CONFIRM keeps it the person's, asked at a question they answer anyway. It is left as a question below.
- **Making an unfollowed reviewer default a look** (accept as built, file it, fix it), as the intent suggested. Moving a line from `default` to `look` is a new transition every reader of the ledger would have to know. The escalated default already carries the reviewer's options, and decide's kept answer already leads to a patch round.
- **An `unbuilt` signal at the landing in place of the exclusion.** A signal still lets the yes land the change, and `_dispose()` would tick the default `CONFIRMED`: exactly what R7 forbids.
- **A mark on the line, ` → overturned: <answer>`.** Five readers in two scripts split on `SETTLED` first and would read the answer as part of the approver's reason, or skip the line as settled. Rewriting the line to a person's answer, with the reason under it, leaves every reader right as it is.
- **A `factory.py overturn` command to write the line.** The person's words would go on a command line, which decide never does. Its `Edit` after the WAIT already writes every answer.
- **Asking whether to overturn every settled call in decide.** It adds a question per change, the opposite of O3. Naming the ones to answer with `--take` asks nothing when none is named.
- **Counting as shown every settled call on a change the person landed, with no record.** A window of changes from before this one would count their settled calls as shown and never overturned, so it would read 0, not unmeasured.
- **Enforcing "never settle scope, policy or cost" from the `- REASON:` word.** 442 keeps reasons for the retrospective alone. A stop on them would make a free word a gate.
- **Merging autopilot's `unbuilt_defaults()` into `unfollowed_defaults()`.** The new reader also counts done patch rounds. Autopilot would then pass a hold it keeps today, which breaks the constraint that autopilot gains nothing.
- **Splitting or summarising a landing question with many defaults.** The yes covers each, so each is shown.

## Verification

- `./check.sh` is green: ruff, format, `pytest --static`, the suite, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_retro.py -n auto --dist worksteal` passes. The tests named in R1–R20 are among them.
- `uv run --group dev pytest -q -k "unfollowed or overturn or carried or settled or behind or landing_hashes"` selects the new tests, and each passes.
- `uv run --quiet --script plugins/factory/scripts/factory.py accept NNN` runs the `checks.md` sections `the-approver-carries-scope-defaults` and `decide-takes-a-settled-call`, both passing.
- `grep -rn "no_confirm_why\|weigh-no-confirm" plugins/ scripts/ docs/ tests/` prints nothing.

The person's:
- A paid factory build (`/sdlc-factory:build`) where a reviewer raises a default the builder must build, to see the rework prompt carry it and the approver carry or escalate it. Plus one with a scope default on a sensitive change, to see it CONFIRMed and shown at the landing, not asked.
- `/sdlc-factory:decide NNN D<n>` on a settled call, overturned, then `/sdlc-factory:build NNN`'s patch round building it.
- The next retrospective shows `Settled calls overturned:` with an `n`. A window before this change shows unmeasured.

