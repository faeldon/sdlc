---
id: 831
slug: notes-stop-holding-a-landing
kind: spec
created: 2027-01-02
updated: 2027-01-02
---

# 831 — The approver's notes stop holding up a landing, unless one says something went unchecked · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Facts checked in the code before designing: the `shown` signal is added in `land_signals()` (`plugins/factory/scripts/landing.py`) whenever `land_parts()["shown"]` is non-empty, and that part is `decision_shown()`, the current `decision.md`'s `- SHOWN:` notes as `run_records.shown_items()` reads them. `land --by auto` refuses a change with any signal, and a change the marshal adds to a train lands with `by: auto` in its entry (`train.py`, 604 R9). The commit's `Shown at landing:` paragraph is written by `land_message()` for every `by`. Nothing in `scripts/` or `plugins/` parses that heading back out of history. `SIGNAL_KINDS` is copied in `scripts/metrics.py` (`LANDED_SIGNALS`) and gives autopilot's `[autopilot.risk_weights]` keys (`risk_defaults()`). The approver's prompt has no byte budget in the suite, and the land skill's is 33,000 (`FACTORY_BUDGETS`).

R1. The approver's prompt (`plugins/factory/agents/approver.md`) defines a second kind of note, `- UNCHECKED: <what no reviewer checked> — <why it is worth seeing>`. It goes on either decision and is information only: never a reason to escalate, never an `- ESCALATED:` line, never a look. The prompt says to use it, rather than `- SHOWN:`, for a note that says a reviewer didn't read, run or check something, and to use it too when unsure whether a note is plain information. The line's form is given once, in *What you return*, and *Information is no reason to escalate* points to it without restating it. Check: `checks.md` section `## The approver's prompt defines the unchecked note once`, which greps the prompt for the form (exactly one match), the when-unsure clause and the never-escalate clause.

R2. `scripts/run_records.py` gains `UNCHECKED_RE` and `unchecked_items(lines)`. They read `- UNCHECKED:` notes by the same rule as `shown_items()`: in order, each once, at any indent, unwrapped from one pair of backticks, with lines indented deeper under a note joined to it with single spaces. Both readers end a note at the next line of either kind, so a `- SHOWN:` line under an `- UNCHECKED:` one (or the reverse) is a note of its own, never part of the other. Check: a parametrized test in `tests/test_factory_decisions.py` over mixed shapes (nested either way, in backticks, wrapped, repeated). It fails if a note of one kind is read as the other, or joined into the other's text.

R3. `land_parts()` gives `shown` (the `- SHOWN:` notes, through `decision_shown()`) and a new `unchecked` (the `- UNCHECKED:` notes, through a new `decision_unchecked()`), both from the current `decision.md` alone. `land_signals()` adds the `shown` signal, worded `notes on what went unchecked: <n>`, for `unchecked` only. `- SHOWN:` notes alone never add a signal, whether the decision was written before this change or after. Check: a test in `tests/test_land_question.py` (replacing `test_a_shown_note_keeps_the_batch_from_passing_itself`). A change whose decision holds two `- SHOWN:` notes and nothing else is `clear: true` in `land-check`, has no signal, and `land --by auto` commits it. The test fails if any signal appears.

R4. A change whose decision holds one `- UNCHECKED:` note, and nothing else that signals, is never clear. Its signal kinds are `["shown"]`, its signal reads `notes on what went unchecked: 1`, and `land --by auto` refuses it with that text. Check: a test in `tests/test_land_question.py` that fails if the batch is clear or the commit is made.

R5. An `- UNCHECKED:` note never makes a decision escalate or file anything. `factory.escalation_reasons()` never reads one as a `gate` or `look` reason, no ledger line is filed for one, and an ESCALATE whose only lines are `- SHOWN:` or `- UNCHECKED:` notes is `NO_REASON`, mended under `no-reason` as today. Check: `test_factory_decisions.py`'s 465 R4 test, extended to an ESCALATE holding only `- UNCHECKED:` notes and to one holding both kinds. It fails if a reason or ledger line appears, or if `unreasoned()` gives anything but `[NO_REASON]`.

R6. The landing's dialog (`land_blocks()`) lists a change's unchecked notes under `Approver's notes on what went unchecked:` and its plain notes under `Approver's notes:`, in that order. Both come where `Shown at landing:` was, right before `Findings to read:`, and each only when it holds anything. The question's clause `its approver's notes seen as shown` is said when some change has either kind. Check: `test_shown_notes_are_asked_shown_and_committed` and the ordering tests at 479 R6, updated. They fail on a missing or reordered head, on `Shown at landing` in the dialog, or on a missing clause.

R7. The landing commit (`land_message()`) carries `Approver's notes on what went unchecked:` and then `Approver's notes:`, each only when it holds anything, before `Findings seen:`, the same for `by=person`, `auto` and `autopilot`. It never writes `Shown at landing:`, and a rerun's message is the same. Check: a test parametrized over the three `by` values that asserts both paragraphs and their order, and the absence of `Shown at landing`. It fails if the wording depends on who landed.

R8. The train loop's exit JSON (`train.py`'s `_run_end()`) carries `notes`. It has one item for each landed change that no person's yes covered, meaning its entry's `by`, else the train's, is `auto` or `autopilot` (a change the marshal joined included). Each item is `{change, shown, unchecked}`, exactly as that change's landing commit carries them. A change with no notes is left out, and a train whose every change a person's yes covered gives `[]`. Check: a test in `tests/test_train.py`. A clear batch with plain notes lands `by=auto`, and its exit JSON's `notes` equals its commit's paragraphs. A `by=person` train gives `[]`, except for a change the marshal joined that has notes. The test fails on a missing, extra or differing item.

R9. The land skill (`plugins/factory/skills/land/SKILL.md`) says, in Step 4, to report each `notes` item under its change, naming each kind. Step 0's description of `shown`, and its `clear` sentence, say that only an unchecked note makes a change ask, with no second statement of the rule elsewhere in the skill. Check: `test_the_factory_build_and_land_skills_stay_under_their_budgets`, with `FACTORY_BUDGETS` unchanged at 33,000, and `checks.md` section `## The land skill reports the notes of a landing nobody saw` (a grep for the Step 4 sentence and for `notes on what went unchecked` appearing once).

R10. No signal kind is added or removed: `shown` stays in `SIGNAL_KINDS`, in `metrics.LANDED_SIGNALS` and among autopilot's `risk_defaults()` keys. An autopilot landing with an `- UNCHECKED:` note counts `shown` in its change risk and carries `Sdlc-Landed: by=autopilot`. One with `- SHOWN:` notes alone has no `shown` signal. Check: `tests/test_autopilot.py::test_autopilot_lands_shown_notes_as_its_own`, rewritten over both kinds. It fails if plain notes weigh, if unchecked ones don't, or if `shown` leaves `SIGNAL_KINDS`. The existing pin of `LANDED_SIGNALS` to `SIGNAL_KINDS` also still passes.

R11. Autopilot holds nothing it didn't hold before: `hold_causes()` of a change is the same with or without `- UNCHECKED:` notes on its decision. Check: a test in `tests/test_autopilot.py` that fails if a note of either kind adds a hold cause.

R12. No doc still says that every note makes the landing ask, or names `Shown at landing` for the notes. That covers `plugins/factory/README.md`, `docs/REFERENCE.md` (*What the approver shows, and what it asks*), `plugins/factory/skills/decide/SKILL.md`, `plugins/factory/prompts/mend.md`, and the docstrings of `land_parts()`, `land_blocks()`, `land_signals()`, `land_question()`, `land_message()` and `shown_items()`. The README and REFERENCE name `- UNCHECKED:` and the heading `Approver's notes:`. Check: `checks.md` section `## No doc says a plain note makes the landing ask`. It runs `! git grep -n -e 'Shown at landing' -e 'notes to see at landing' -- plugins docs scripts` (case-sensitive, so the settled-call mark `SHOWN AT LANDING` is untouched), plus a grep that finds `- UNCHECKED:` in both the README and REFERENCE.

## Design

**The approver's reply.** `approver.md` keeps `- SHOWN:` for plain information and adds `- UNCHECKED:` beside it in *What you return*: "what the person should see at the landing" becomes two lines, the plain note and the note on what no reviewer checked (a diff no reviewer read, a test nobody ran, a path the rounds left out). The prompt says that an unchecked note also goes on a READY, is never a reason to escalate and is never a look, and that when unsure which kind a note is, the approver uses `- UNCHECKED:`. *Information is no reason to escalate* keeps its one sentence about `- SHOWN:` and adds "or `- UNCHECKED:` (below)", with no second definition. The prompt has no budget test, so it is held to R1's once-only check.

**Reading it.** In `run_records.py`, `shown_items()` and `unchecked_items()` are thin wrappers over one private reader that takes the note's regex. That reader ends a note at either `SHOWN_RE` or `UNCHECKED_RE`, which is the REVIEW.md class *A new rule blind to a kind already there*: without it, a `- SHOWN:` line indented under an `- UNCHECKED:` line would be joined into the unchecked note's text. `reading()` is unchanged. Its `shown` stays the `- SHOWN:` notes, and nothing on the board renders it. `UNCHECKED_RE` joins `SHOWN_RE` in `tests/test_modules.py`'s list of the module's names (its line 2498).

**The landing.** `landing.py` gains `decision_unchecked(folder)`, a copy of `decision_shown()`'s shape over `unchecked_items()`. `land_parts()` adds `"unchecked": decision_unchecked(folder)` beside `"shown"`. In `land_signals()`, the `shown` block reads `parts["unchecked"]` and words its signal `notes on what went unchecked: <n>`. `land_blocks()` replaces `listed("Shown at landing", …)` with the two heads, unchecked first. `land_question()`'s clause tests `c.get("shown") or c.get("unchecked")`. `land_message()` replaces `("Shown at landing:", shown)` with the two paragraphs, unchecked first. Their text is what a person saw or what nobody saw alike, so `_relanded_by_person()`, which rewrites only the `Sdlc-Landed` line, needs no change for them.

A batch asked before this change and answered after shows one `changed` diff under the renamed heads: `−` under the old head and `+` under the new, once. That is harmless, and the Design names it so a reviewer doesn't read it as a fault.

**The report of a landing nobody saw.** The train's member entry records `notes` (`{shown, unchecked}`) from the same readers, at the point where the landing commit is made. The exit JSON's `notes` is then built from the entries of landed changes whose `by` isn't `person`, so the report and the commit can never differ, even though the change's folder is gone from the main checkout after its close. The plan picks the exact point; R8's test pins the equality. The land skill's Step 4 gains one sentence: each `notes` item, under its change, the unchecked ones named as such.

**Old decisions.** A `decision.md` written before this change holds only `- SHOWN:` lines. It is read by the new rule: every note plain, no signal. No version is stamped on a decision.

**Autopilot.** No code in `autopilot.py` changes. `change_risk()` counts the signals it is given, and there are now fewer `shown` signals. `hold_causes()` never read a note.

## Contracts touched

- **The landing approves itself only when no change carries a risk signal (`Sdlc-Landed: by=auto`)** (AGENTS.md, *The factory*). That rule stays as it is. What changes is which facts are signals: a plain note stops being one. The intent approves this, and REFERENCE.md's *What the approver shows, and what it asks* is rewritten to match. No invariant in AGENTS.md moves.
- **The metrics trailers are a contract: extend, never redefine** (AGENTS.md, *Metrics*). `signals=` keeps its words: `shown` stays in `SIGNAL_KINDS` and `LANDED_SIGNALS`, so every landing already recorded reads as it did. The *occasions* the word is given do narrow: from this change on, `shown` means a note on what went unchecked. The commit paragraphs are body text, not trailers, and no reader parses them.
- **Autopilot never upgrades, holds what touches its guards…** (AGENTS.md, *Autopilot*). No hold cause is added or removed (R11), and its risk weights keep every key.
- **Agents that judge have no Write** (AGENTS.md, *The factory*). The approver's tools stay `Read, Grep, Glob`. It returns one more kind of line, which `factory.py` writes into `decision.md` as it writes every other line.
- **Skills invariants** (`tests/test_skills.py`). The land skill keeps its one WAIT, its `allowed-tools` and its commands. Only prose changes, inside its budget (R9).
- **A reader of what an agent writes, built for one shape** (`.sdlc/REVIEW.md`). `unchecked_items()` is the same reader as `shown_items()`, so it meets every shape already covered: backticks, indents, wraps, repeats. R2's test replays those shapes with both kinds mixed.
- **A doc's claim the change made false** (`.sdlc/REVIEW.md`). R12's grep covers each doc that names the signal or the old heading.

## Alternatives rejected

- **Drop the signal for every note, with no new kind.** This is the subtraction, and the smallest change. It was turned down because about 1 landing in 7 holds a note saying a reviewer didn't check something, and those would land unseen under `[land] auto`.
- **Make an unchecked note escalate, as a look.** This was the supervisor's first reading. A look adds a `/sdlc-factory:decide` stop to about 14% of landings in order to save one on about 8%, which is more stops than today. The intent's Outcome forbids any new stop.
- **Ask the approver for fewer notes.** This hides notes that are useful whenever a person reads the landing, and does nothing for a change that is clear.
- **A mark on `- SHOWN:`** (`- SHOWN: [unchecked] …`). It would have one merit: a landing run by code from before this change would still show the note. But it puts a word inside a line the approver may drift from, and the script would be judging text inside a note. A line of its own is a shape the script matches the way it matches `- PERSON:` and `- RECOVER:`.
- **The script judging a note's words** (a regex for "didn't check", "not reviewed"). The rough count shows that some such notes go on to say what covers the gap, so words alone misjudge both ways. The approver, who read the rounds, makes the call.
- **A new signal kind, `unchecked`.** It would need a new `LANDED_SIGNALS` word, a new `[autopilot.risk_weights]` key, `tune`'s list and the metrics pin. It would also split one fact across two words in retro's history. Keeping `shown` keeps every recorded landing's meaning readable and autopilot's weights as configured.
- **A version on every decision, to read old ones by the old rule.** This adds a field and a reader for a few days of decisions. The intent recommends the new rule for all of them.
- **A commit heading that depends on who landed** (`Shown at landing:` for a person, something else for `auto`). `by=` already says whether a person saw the notes. A heading true for every landing needs no rule about who landed, and nothing to rewrite when a person relands a change an unattended train committed and put back.
- **Keeping `Shown at landing` as the dialog's head.** It is true in the dialog, but then the docs and the skill would carry two names for one list. One vocabulary costs a one-time `changed` diff.

## Verification

- `./check.sh`: ruff, format check, `pytest --static` (budgets and shapes, `FACTORY_BUDGETS` unchanged), the suite, and `claude plugin validate --strict`. Healthy output is every step green, with the tests R2–R11 name collected and passing.
- `uv run --group dev pytest -q tests/test_land_question.py tests/test_factory_decisions.py tests/test_train.py tests/test_autopilot.py -n auto --dist worksteal`: all pass, with none skipped for want of `uv`.
- The change's `checks.md` sections, through `factory.py accept` (or `sdlc.py accept` by hand): each exits 0.
- `git grep -n -e 'Shown at landing' -e 'notes to see at landing' -- plugins docs scripts` prints nothing, and `git grep -n -- '- UNCHECKED:' plugins docs scripts` shows the approver's prompt, the README, REFERENCE, the land skill's mention and `run_records.py`.
- The person's, with no requirement resting on it: the next `/sdlc-factory:land` whose batch's only signal would have been plain notes says `the batch is clear: landing without asking`, and its report lists the notes. A landing whose approver wrote an `- UNCHECKED:` line still asks, with `⚠ … notes on what went unchecked: 1`. The release notes for the release that carries this change say that decisions written before it are read by the new rule.

**Boundaries.** The change always keeps every note: on the commit, in the dialog when it asks, and in the report when it doesn't. It asks first before adding any stop or signal kind, which the intent forbids. It never changes another signal, a hold, an exclusion, the WAIT, a `signals=` word or the approver's tools.

