---
id: 569
slug: builder-lays-out-light-review
kind: spec
created: 2026-12-25
updated: 2026-12-25
---

# 569 — Let the builder lay out its own review at light depth · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

What this spec takes as given, each checked in the code on the base branch:

- At light depth the panel is `light_reviewers(cfg, tier)`. It is `[light] reviewers` (default `code`) with `behaviour` added at either tier and `test` added at Tier 2, each only when the full depth has it. When a host set `[light] reviewers` (`cfg["light"]["chosen"]`), it is that list as written. `depth()` returns it as the run's `reviewers`. `_judge_rounds()` then adds the UI reviewers (`ui_review()`) and `docs` (`docs_review()`), and judges each round's `complete` against that list, or against an answered round's narrowed list (`answer_round()`).
- `agent --task build` files the report of a run's first round: `build/round-1.md`, a restart's round and an upgrade's round (`factory.py`, the task's prompt and path). A `fix` appends to the same report. A `rework` or `direct` writes the next round's.
- A landing round runs `behaviour` alone, or `run["reviewers"]` after a resolved conflict (`landing.land_verdict()`).
- `runs/step.md` is written by `verdicts --record` (`step_text()`) and read by `run_records.read_step()`, which is pinned to `factory.py`'s copy. The board labels the review step `reviews k/n` from its `REVIEWERS:`. `run_records.pipeline_counts()` reads a landed change's records from its commit, and the retrospective splits the escape rate by approval (`by_approval`, `APPROVALS`, 493).

A reviewer is **skippable** in a run when it is in `light_reviewers(cfg, tier)` but not in its **floor**. The floor is `[light] reviewers` as the base branch resolves it: `code` unset, the host's whole list when set. The reviewers that join by rule (`docs`, `ui`, `ux`) are never in either list and are never skippable. So today, with no `[light] reviewers` set, `behaviour` is skippable at either tier and `test` at Tier 2. With `[light] reviewers` set, nothing is.

R1. A builder report's skip lines are read by one parser in `scripts/run_records.py`, `skipped_reviews(text)`, and by no copy in a factory script. The parser reads each line `- SKIP REVIEW: <reviewer>: <why>` outside a code fence, where:
   - the reviewer may be in backticks and any case;
   - the separator may be `:`, ` — ` or ` - `;
   - the parser returns the (reviewer, why) pairs in order.

   It returns an unreadable result naming the first bad line, and keeping none of the pairs, when a line has no reason, names a reviewer that isn't in `run_records.REVIEWERS`, or names one reviewer twice. A test in `tests/test_run_records.py` covers each of these shapes, a fenced example that isn't read, and each bad shape.

R2. When `agent --task build` files a report, it writes `build/round-<N>.panel.md` beside it, vouched (`_vouch()`). The record holds the report's skip lines as R1 read them, or `SKIP: none`, or `UNREAD: <why>`. Nothing else writes the record. A `fix`, `rework` or `direct` never writes or rewrites one. A test fails if a rework's report with skip lines writes a panel record, or if the build task's record isn't vouched.

R3. At light depth, `_rounds_at_depth()` reads the panel from the vouched record of the run's first round (`first`: the newest restart's or the upgrade's round, else 1). The run's reviewers are then `light_reviewers(cfg, tier)` less each skip of a skippable reviewer. The joining reviewers are still added after, by their own rules. A test with the default config, at Tier 2, whose round-1 report skips `behaviour` and `test`: `verdicts`' `missing` for round 1 is `["code"]`, and the round is `complete` once `code` replied.

R4. A skip of a floor reviewer, or of `docs`, `ui` or `ux`, is refused, and that reviewer stays. The refusal's why is fixed: `in [light] reviewers` for the floor, `joins by its own rule` for the others. The skips that remain still stand. A test: a report skipping `code` and `behaviour` runs `code` with the refusal named and skips `behaviour`. A second test: with a host's `[light] reviewers = ["code", "behaviour"]`, a skip of `behaviour` is refused, so a host's list stays its whole panel.

R5. The run's panel is exactly today's (`light_reviewers()` and the joining reviewers) in each of these cases, and the verdicts' `panel.why` names which one held:
   - there is no panel record;
   - the record isn't vouched;
   - the record reads `UNREAD:`;
   - nothing is skippable.

   One test per case, each asserting the reviewers equal today's.

R6. At full depth the panel record is never read, and the run's reviewers are `cfg["reviewers"]` as today. Full depth here is any of: no sensitive list, a sensitive path touched, a round beyond `[light]`, or a strayed docs round. A test: a diff touching a `[review] sensitive` path, with a round-1 report skipping `behaviour`, still expects every full-depth reviewer.

R7. The panel is fixed for a run. Skip lines in any later round's report are never read. A fix's added text never changes the record, because R2 writes it once. A restart or an upgrade reads its own first round's record. A test: round 2's report skipping `test`, where round 1's skipped nothing, still expects `test`. A second test: after a restart, the restart round's record decides, not round 1's.

R8. `depth()` still judges `beyond` against `light_reviewers(cfg, tier)`, the panel before skips, so a skipped panel never makes a run full or keeps it light wrongly. A test: a light run with a skip stays `light` through its second round. Another: a round that ran `security` is still `beyond`.

R9. An answered round (`answer_round()`) narrows from the skipped panel. A light run's docs round (`docs_round()`) is unchanged. A landing round after a resolved conflict runs the run's panel before skips, since the builder's reasons never covered the resolver's code. A test for each of the three.

R10. `verdicts` emits `panel`: `{"skipped": [{"role", "why"}], "refused": [{"role", "why"}], "why": str | None}`, empty at full depth. `step_text()` writes one `SKIPPED: <role>: <why>` line per skip into `runs/step.md`. `run_records.read_step()` reads them as `skipped`, and `factory.py`'s copy reads the same. The pin test between the two passes, and a test fails if the line is lost on a mend's record (`_record_mend()` keeps the last reading's fields).

R11. The board's review step, for a run with skips, is labelled `reviews k/n, builder skipped <roles>`, and the reasons are given in the step's title. Without skips the label is `reviews k/n`, as today. It is built with `textContent`, as every node is. A test in `tests/test_board.py` checks both labels.

R12. `land-check`'s shown text for a change whose build rounds ran a skipped panel has one line under the change: `Review: the builder skipped <role> (<why>), …`. A change without skips has no such line. A skipped panel is no risk signal, so `clear`, and with it `Sdlc-Landed: by=auto`, is decided as today. A test checks the line, its absence, and `clear` unchanged.

R13. The build question's details say what the yes now approves. Where a run has a sensitive list and anything skippable, `run_clauses()`'s light parenthesis reads `(or <light reviewers> in up to <n> rounds, less any of <skippable> its builder's first report skips with a reason, … when the diff touches no sensitive path)`. With nothing skippable it reads as today. `start`'s `light` carries `skippable`, which is in the run's digest (`RUN_KEYS`), so a run approved before this change reads as changed and is asked again. Tests:
   - `tests/test_factory_depth.py`'s expected questions, updated, with one new case for a host's `[light] reviewers`;
   - `tests/test_skills.py`'s pinned SKILL.md form, updated;
   - a digest test that fails if `skippable` drops out of `RUN_KEYS`.

R14. The build task's prompt for a run's first round names the skippable reviewers and the line's shape when there are any, and says nothing about skipping when there are none. A test on `agent`'s prompt checks both cases.

R15. The retrospective splits the window's escape rate by the introducing change's review panel. The split is `by_panel` beside `by_approval`, with `PANELS = ("chosen", "light", "full", "by hand", "unrecorded")`. `run_records.pipeline_counts()` reads `skipped` from the change commit's panel record of its last run, `None` when there is none. The classes are:
   - `chosen`: a light run with a skip that stood;
   - `light`: a light run without one;
   - `full`: a full-depth run;
   - `by hand`: no factory run;
   - `unrecorded`: a factory run with no depth recorded.

   No class folds into another, and the report prints a row for each. A test in `tests/test_retro.py` builds one change of each class and checks its row.

R16. The prose that states the light panel says the new rule. `checks.md` sections grep for a token in each:
   - `plugins/factory/agents/builder.md`: the `- SKIP REVIEW:` line, read from the first report alone, at light depth alone, and never for a floor or joining reviewer;
   - the factory README: `[light]`'s comment in *Configuration*, *Why these defaults*, the `build/round-<N>.panel.md` row in *What it leaves in the change's folder*, and the panel in *Rounds that converge*;
   - `plugins/factory/skills/build/SKILL.md`'s quoted details.

## Design

**The line and its parser.** The builder already ends its report with fixed lines (`- UNTESTABLE:`, `- PERSON:`, `- BUILT:`). The skip line is one more, in the same shape: `- SKIP REVIEW: behaviour: only README prose and a test's fixture changed`. Writing one line per reviewer *left out*, not one per reviewer run, keeps the reason where the judgment is. It also means an omitted line, or a report from a builder that never heard of the line, can only over-review. `run_records.skipped_reviews()` is the one parser (AGENTS.md: a run's record is parsed in `run_records.py` alone). `factory.py` reaches it as `run_records.skipped_reviews`, and the retrospective reaches it through `sdlc.run_records`. Following REVIEW.md's *A reader of what an agent writes, built for one shape*, it accepts the shapes a model writes: backticks, case, three separators, and a fence skipped. A bad line voids the whole list rather than spending a mend: the run goes on at today's panel and says why. A reply's shape never stops a run over a cost saving.

**The record.** `agent --task build` writes `build/round-<N>.panel.md` (`SKIP: <role>: <why>` lines, `SKIP: none` or `UNREAD: <why>`) and vouches it, as the factory vouches every record a verdict rests on. Reading the panel from the vouched record, never from the report as it stands, stops a later round's builder from editing round 1's report to skip more. It also stops a fix's appended text from changing the panel. Missing or unvouched, the record reads as none (R5).

**Applying it.** In `_rounds_at_depth()`, after `depth()` and before `_judge_rounds()`, a new `panel_reading(root, folder, cfg, run, first, tier)` computes the panel when `run["depth"] == "light"`:
   - floor = `cfg["light"]["reviewers"]`;
   - skippable = `light_reviewers(cfg, tier)` less the floor;
   - each skip is kept or refused (R4);
   - the kept skips are removed from `run["reviewers"]`;
   - the reading is stored as `run["panel"]`.

`_judge_rounds()` then adds `ui`, `ux` and `docs` by their rules, unchanged, so a joining reviewer is never left out on the builder's word. Because `_rounds_at_depth()` is the one place every caller gets the run's reviewers from (`verdicts`, `carry`, `run_state.loop_state()`, `landing.py`'s readers), each sees the same panel. `depth()` itself is unchanged but for a docstring line: its `beyond` still compares against the panel before skips (R8), and a reviewer the builder never named can't be added at light depth. The parser reads only skips. `landing.land_verdict()`'s resolved-conflict branch uses the panel before skips (R9), kept on `run["panel"]` as `before`.

**One panel per run.** Only the run's first round's record is read (R7). That keeps every round of a run judged against one list. A list chosen per round would re-judge earlier rounds against a later, larger list and mark them incomplete. It would also let a rework drop the reviewer whose findings it is answering. A rework that widens what the diff does is still read by the landing's behaviour round, which runs on every change, by the joining rules for docs and UI, and by full depth the moment it touches a sensitive path.

**What the person sees.**
   - Before the run, the build question's details name the skippable reviewers (R13). The run's digest gains `light.skippable`, so a held approval from before this change asks again rather than approving terms it never showed.
   - During the run, `runs/step.md`'s `SKIPPED:` lines give the board its label (R11).
   - At the landing, `land-check`'s shown text names each skip and its reason (R12).
   - Afterwards, the retrospective's `by_panel` rows give escapes by panel (R15). The intent's measure needs them: without them the comparison is made by hand.

**Kinds of round, each named** (REVIEW.md, *A new rule blind to a kind already there*):

| Kind of round | How the panel applies |
|---|---|
| first build | The record is written and read. |
| fix | Appends to the report, never to the record. |
| rework, direct | Not read. |
| answered round | Narrows from the skipped panel. |
| docs round | `docs` alone, unchanged. |
| restart, upgrade | A new run, which reads its own first round's record. |
| patch round | Its own `[patch]` rule, unchanged. |
| landing round | `behaviour`, or the panel before skips after a resolved conflict. |
| a round whose reply `runs/unrun` lists | Unchanged. A skipped reviewer was never asked, so it is never unrun. |

**Edge cases.**
   - A host with `[light] reviewers` set: nothing is skippable, so every skip is refused and its run is today's. This answers the intent's third question from the code, since the builder only removes and never adds.
   - A Tier 1 change: only `behaviour` is skippable.
   - A full-depth run: the record is ignored.
   - A record from a run that later turns full: ignored from then on, and `beyond` is unchanged.

## Contracts touched

- **A skill's WAIT, what it approves** (`.sdlc/SDLC.md`, *Always Tier 2*). The build skill's yes now approves a light panel the builder may narrow, within the stated floor. The script words it (`run_clauses()`, `build_preview()` from the same `start`). SKILL.md's quoted form follows, and `tests/test_skills.py` pins it. The digest change makes every earlier approval ask again, so no yes covers terms it didn't show.
- **What a key a host already has means** (`.sdlc/SDLC.md`). `[light] reviewers` unset used to mean "code, plus behaviour, plus test at Tier 2". It now means "code always, behaviour and test unless the builder's first report skips them, with a reason". Set, it means what it did. The README's `[light]` comment says so (R16).
- **Agents that judge have no Write. Only the builder and the resolver edit. The builder doesn't review.** Unchanged: the builder writes one more line in its own report, and no agent writes the panel record. The conflict of interest (the builder choosing who reads its work) is no invariant in AGENTS.md. *Alternatives rejected* weighs it, and the floor bounds it.
- **A record is parsed in `run_records.py` alone** (AGENTS.md, *Modules loaded by path*). `skipped_reviews()` and `SKIPPED:` live there. `factory.py`'s `read_step()` copy, if it stays, is pinned as today.
- **A verdict is a verdict only while the ledger vouches for it.** The panel record is vouched, and unvouched reads as none.
- **`[review] sensitive` is matched by the script, never judged, and a change can't lighten its own review.** The panel applies only once `depth()` says light, from the base branch's list, and the floor is read from the base branch's `factory.toml` (`_run_fields()`). A change's own config can't widen what is skippable.
- **The landing's WAIT approves itself only with no risk signal.** No new signal: a skip is shown, not signalled (see the questions below).
- **Autopilot.** Unchanged rules: a run under autopilot reads the same panel. Autopilot's state is untouched.
- **Windows.** The record is written with `newline="\n"`, and paths in it are POSIX.
- **Nothing public names the agent; nothing local.** Test data uses neutral reasons ("only README prose changed").

## Alternatives rejected

- **A script rule by the kind of diff** (no behaviour reviewer when no command, script or skill bash block changed). It is checkable and costs no agent, and that is its strength. But the plugin knows nothing about what a host builds. "No executable change" can't be told from paths in a host the plugin has never seen. In this repo a skill's prose *is* behaviour, so the rule would need a per-host key, a prescription nobody sets. The one generic rule ("docs and tests alone") would skip almost nothing of the 103 behaviour runs. The builder has read the diff it wrote, and a line in its report costs nothing.
- **The arbiter or approver choosing before round 1.** It is independent of the work, but it adds an agent run to every light change, which on the small diffs this targets spends much of what it saves. It also gives the arbiter (findings) and the approver (the decision) a third job outside their roles.
- **The builder naming the reviewers to run, each with a reason** (the intent's wording). A missing or garbled line would then mean "run nobody", or need a rule to fill the gap. A reason for running `code` says nothing. Naming the *skips* makes silence safe and puts the reason on the call that can miss.
- **Letting the builder add reviewers** (security at light depth). The intent asks for less review, not more, and an added full-depth reviewer would make the run `beyond` and full by `depth()`'s rule. A builder that wants more review raises a decision.
- **A panel chosen per round.** It would re-judge earlier rounds against a later list, and let a rework drop the reviewer it is answering (see *One panel per run*).
- **A skip as a landing risk signal.** It would put a question in front of the person for every lighter change, the reverse of the saving, and the landing already runs behaviour on every change. It is shown, not signalled. The person can still choose a signal (questions below).
- **The subtraction: cut the default light panel to `code`.** It saves as much, but it drops behaviour from the diffs that need it, which is 125's miss (README, *Why these defaults*). The intent weighed it and the spec agrees.

## Verification

Run unattended, by the gate:

```
./check.sh
uv run --group dev pytest -q tests/test_run_records.py tests/test_factory_depth.py tests/test_factory_loop.py tests/test_board.py tests/test_retro.py tests/test_skills.py tests/test_modules.py -n auto --dist worksteal
uv run --quiet --script scripts/sdlc.py accept NNN
```

Healthy: every test passes. `accept` passes each `checks.md` section. `claude plugin validate --strict` passes inside `./check.sh`.

The person's, after landing:

- On the next light factory run here, open the board while the run reviews and see `reviews 1/1, builder skipped …`. Check that the landing question names the skips and their reasons. This is a UI look, which only a person runs here.
- At the next retrospective, read the `by_panel` rows. Compare `chosen` against `light` and against the 2026-12-24 window's 0.12 escapes per change. A rise is the person's call to set `[light] reviewers` (which makes nothing skippable) or to revert this change.

