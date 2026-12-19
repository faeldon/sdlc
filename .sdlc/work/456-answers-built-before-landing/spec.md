---
id: 456
slug: answers-built-before-landing
kind: spec
created: 2026-12-19
updated: 2026-12-19
---

# 456 — Answers are built before landing, and the landing never edits code · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-19-3, 2026-12-19-4

Test names are given as `file::name`. `tests/test_patch_round.py` is new. A `checks.md` section is a `## ` section of this change's `checks.md`, one `sh` block that exits 0 while the outcome holds.

**Which answers are unbuilt (2026-12-19-8)**

R1. `factory.py` gains `unbuilt_answers(root, folder)`, which reads only from disk. A ledger line is unbuilt when the person or autopilot decided it, it is `blocking` or `default`, and it is one of two kinds:
- a *changed answer*: its answer, version token stripped (`answer_version()`), is neither `KEPT_ANSWER` nor `CONFIRMED`;
- a *kept default* that a role other than the builder raised.

  It counts as built only when one of these holds:
  - a builder report of a later round (`build/round-<R>.md`, R past the round its `source` names) holds an unfenced `- BUILT: D<n>` line for it;
  - any patch report (`build/patch-<k>.md`, R11) holds one;
  - it is a changed answer, and a vouched directed record (`build/round-<R>.directed.md`) names it.

  Settled, superseded, `look` and `finding` lines are never unbuilt. Neither is a default the builder raised and kept. Each result is `{id, source, question, why}`, where `why` is `changed` or `kept`. `unbuilt_defaults()` stays as `hold_causes()` calls it. `tests/test_factory_decisions.py::test_unbuilt_answers_reads_both_halves_from_disk` covers every case above, including a `BUILT` line inside a fence, one in a round at or before the raised round, and an unvouched directed record. It fails if any case reads the other way.

R2. A run from before the `- BUILT:` rule never reads as all-unbuilt. In its fixture, blocking lines were answered during the build and sent through `agent --task decided`, which leaves vouched directed records. No builder report holds a `BUILT` line. `unbuilt_answers()` must return none of those lines. A line answered at `stage: test` through `/sdlc-factory:decide`, which no builder was ever sent, must still be unbuilt. Check: `tests/test_factory_decisions.py::test_a_run_from_before_built_lines_reads_its_loop_answers_built`.

R3. `ask --answered` takes its `unbuilt` list from `unbuilt_answers()` over the whole ledger, not only the ids it is passed. While that list is non-empty and nothing is open, it says `next: rebuild`. Its `then` is `/sdlc-factory:build NNN` for a READY and for an ESCALATE. The ids passed are still checked as decided lines.
- `tests/test_factory_decisions.py::test_ask_reads_an_unbuilt_answer_it_was_not_passed`
- `tests/test_factory_decisions.py::test_ask_names_the_build_for_a_ready_too`

R4. `factory_records.reading(folder, ledger=None)` gives `unbuilt`, read by `unbuilt()`, a copy of `unbuilt_answers()`. Copies of `BUILT_RE` and `DIRECTED_RE` go beside the existing `KEPT_ANSWER` and `CONFIRMED`. Directed records count only when `ledger` vouches for them (`vouched_in()`). With no ledger they never count, which errs towards Needs you. `reading()` also gives `patch`: the newest patch round's `{round, state}`, where `state` is `running`, `done` or `stopped` with its `why`. A patch round counts only once the ledger vouches for its ask record. `status` and the board pass the records ledger's path. Check: `tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does` runs both on the R1 and R2 fixtures and fails if they differ.

R5. `sdlc.needs_of()` adds `build answers D<n>, …` at `stage: test`, for a READY and an ESCALATE alike, while `unbuilt` is non-empty and no patch round is `running`. A `stopped` patch round adds `patch round <k> stopped: <why>`. So `answered()` turns false and `column()` gives `needs-you`. A `running` patch round makes `column()` give `building`. `status --json` shows the same needs. Check: `tests/test_board.py::test_unbuilt_answers_send_a_ready_and_an_escalate_to_needs_you`, which also covers a running and a stopped patch round.

R6. In `/state.json`, the board's card for such a change carries the row text `Answers not built · build it first` and one hover line per unbuilt answer, `D<n> (<source>): <question>`. Its next step reads `/sdlc-factory:build NNN builds them, then /sdlc-factory:land`, unless a `decide` step comes first. `board.html` renders the row with `textContent`.
- `tests/test_board.py::test_the_card_names_its_unbuilt_answers`
- the `checks.md` section `## The board shows the row`, which greps `board.html` for the row's field

R7. `land_signals()` gives an `unbuilt` signal for each of these:
- the answers `unbuilt_answers()` returns;
- the newest landing round's kept lines when no patch round opened after that round names them;
- a vouched `runs/land-fix-carried` that no `done` patch round names;
- a newest patch round that is `stopped`.

  `unbuilt` sits in `SIGNAL_KINDS` where `fixed` and `kept` were. `RISK_WEIGHTS` gives it 3. A host's `[autopilot.risk_weights]` that names `fixed` or `kept` gets a warning that names it as retired, never a refusal. Checks:
- `tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself`
- `tests/test_autopilot.py`'s every-kind-reached test, with its fixture updated
- `tests/test_autopilot.py::test_a_retired_risk_weight_is_a_warning`

R8. The builder writes `- BUILT: D<n>: <what you built>` for every answer a round builds: changed answers, kept defaults of other roles, and a patch round's answers. The rule is stated in `agents/builder.md` and in the `decided`, `direct` and `patch` prompts. Check: the `checks.md` section `## The builder is told to write BUILT for every answer`.

**Another build round at stage test, the patch round (2026-12-19-13)**

R9. Behaviour of `start --for build` by stage:
- **`stage: test`, ESCALATE.** It gives a `patch` object, not `restart`, when every condition below holds. Otherwise the ESCALATE gets `restart` as today.
  - `unbuilt_answers()` is non-empty.
  - Nothing is open: no pending or assumed line, no unacknowledged look or Reconsider.
  - The decision has no `## Reconsider the approach` section.
- **`stage: test`, READY.** It always gives `patch`. With nothing to build, `words_required` is set.
- **`stage: shipped`, unlanded.** This is a change a train put back: no `Close` commit, with its landing commit in its worktree. It gives `patch` too. It names that change's kept landing lines and any carried fix, and is `words_required` when it has neither.

  The `patch` object names `round` (k), `answers`, `kept`, `carried` and whether a review is due on a sensitive path (R13). Its `question` and `preview` are worded by the script: `(yes / yes, <words> / no)`, or `(yes, <words> / no)` when `words_required`. `--model fable` on a patch is refused, because the builder's session is resumed.
- `tests/test_patch_round.py::test_start_offers_a_patch_round_where_the_build_is_behind_an_answer`
- `tests/test_patch_round.py::test_start_keeps_restart_for_an_escalate_with_nothing_to_patch`

R10. After the yes, `factory.py patch <NNN> [--words R<n>]` writes `build/patch-<k>.ask.md`, vouched before it is written. It holds:
- one `ANSWER: D<n>` line per unbuilt answer;
- `KEPT: land-<j>: <role>: <change>` lines;
- `DIRECTION: R<n>`, which is either the person's ticked `- [x] R<n> (person, patch): <words>` line or a carried fix's `(person, fix)` id;
- `BASE-TREE: <sha>`, the worktree's tree as the round opens, written through a temporary index;
- `UNTRACKED:` lines for the untracked paths outside the folder.

  It writes nothing else. It is refused, writing nothing, in an agent's session (`AGENT_SESSION_ENV`), under autopilot (`autopilot_running()`), while a patch round is `running`, and wherever `start` gives no `patch`. Check: `tests/test_patch_round.py::test_patch_records_what_the_round_is_sent_and_nothing_else`.

R11. `agent` gains four tasks:
- `patch`: the builder, resumed as `land-fix` was. Its report goes to `build/patch-<k>.md` and must end with `## Evidence`.
- `patch-fix`: the builder, resumed on a red gate.
- `patch-review`: each reviewer of the run's full depth, told its role, replying to `reviews/patch-<k>/<role>.md`.
- `patch-mend`: one mend of a role's reply, once a patch round.

  Each runs only when `patch-verdicts` names its step. Each is refused under autopilot. Their prompts are `prompts/patch.md` and `prompts/patch-review.md`, declared in `PROMPT_PARTS`. Their purposes in `costs.jsonl` are the existing `rework`, `gate-fix` and `mend`, never a new purpose.
- `tests/test_patch_round.py::test_patch_tasks_run_only_in_turn_and_never_under_autopilot`
- `tests/test_prompts.py`, extended for both files

R12. `gate <NNN> --patch` runs the base branch's `[commands] round_check` (else `check`) through `_run_check()`. It is told `SDLC_CHANGED`: the paths that differ from `BASE-TREE`. Each attempt is recorded in `build/patch-<k>.gate.md`, vouched, and holds machine slots as any gate does. A red gate goes back to the builder twice (`patch-fix`). A third red stops the round. Check: `tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths`.

R13. A patch round is reviewed only when one of these holds:
- its paths match the base branch's `[review] sensitive` (`risk_paths()`);
- its lines added and removed against `BASE-TREE` (`git diff --numstat`, a binary file counting as past) exceed the base branch's `.sdlc/factory.toml` `[patch] review_lines`. The default is 200, and 0 means always.

  The change's own `factory.toml` is never read for it. Check: `tests/test_patch_round.py::test_a_review_is_due_on_a_sensitive_path_or_past_the_base_branchs_size`, which includes a change that raises its own limit.

R14. `factory.py patch-verdicts <NNN> [--record]` names the round's next step, one of `PATCH_STEPS`: `build`, `gate`, `fix`, `review`, `mend`, `done` or `stop`.
- **`done`** needs all of these: the report reads and its `## Evidence` holds (`evidence_problems()`); the gate's newest attempt is a vouched PASS; and, when a review is due, every reviewer's verdict is PASS.
- **A `CHANGES` verdict** stops the round, with its change lines as the next round's `kept`. No arbiter runs.
- **Other stops** are an unreadable reply after its one mend, an agent's edit of `decisions.md` or `spec.md` (`edit_problems()`), an unvouched record, and a third red gate.

  With `--record`, it writes `build/patch-<k>.done.md`, with a snapshot `build/patch-<k>.snapshot`, or `build/patch-<k>.stop.md` holding `WHY:`. Both are vouched. `PATCH_STEPS` are each a row of the factory README's patch table. Checks:
- `tests/test_patch_round.py::test_patch_verdicts_walks_a_round_to_done_and_to_each_stop`
- the table pinned by `tests/test_patch_round.py::test_every_patch_step_has_a_readme_row`

R15. Once a patch round is `done`, `ask --answered`, `status` and the board read each answer its report says `BUILT` for as built. An answer it was sent but did not say `BUILT` for stays unbuilt. Check: `tests/test_patch_round.py::test_a_done_patch_builds_only_what_it_says_it_built`.

R16. A whole patch round, through `done` or a stop, leaves `decision.md`, `spec.md`, the intent's `stage:` line and every archived `decision-<n>.md` byte-for-byte as they were. It starts no approver session. Check: `tests/test_patch_round.py::test_the_decision_stands`.

R17. `land_unreviewed()` reads the newer of two snapshots: the newest complete build round's, and the newest `done` patch round's when that round was reviewed. A `done` patch round with no review leaves its paths in the `unreviewed` signal. Check: `tests/test_land.py::test_an_unreviewed_patch_is_unreviewed_at_the_landing`.

R18. For a change a train put back, which keeps its landing commit, `land` amends a `done` patch round's paths into that commit with `_amend_record(also=…)`. The commit message gets a paragraph `Patched (patch-<k>): <ids, kept lines, or the words>` just before its last paragraph. The amend refuses, naming them, any untracked path outside the folder that the ask record listed as there before the round. It records the amended paths in `build/patch-<k>.amended`, vouched, so a rerun amends nothing twice. The train's step 1 names `commit` for such a change before it sets `pre`, so a later put-back keeps the patch. Check: `tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit`.

**The landing never edits code**

R19. When a landing review keeps a change, `land_verdict()` stops with `the landing review kept <n> change(s): build them with /sdlc-factory:build NNN, then land it`. `_fix_tried()` and its ship-it-by-hand exclusion are removed. A landing round's full set of reviewers runs only when `runs/land-resolved` exists. Otherwise only the behaviour check runs, even when an old `build/land-<n>.ask.md` is present. Check: `tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review`.

R20. The landing's fix path is removed. That covers:
- the `land-fix` command and `cli_land_fix()`, and `land-fix` in `HELP_ORDER`;
- `cmd_land_fix()`, `_say_fixed()`, `_fix_made_path()`, `_fix_untracked_path()`, `_not_already_made()`, `_train_fix()`, `_stored_fixes()`' `--fix` half and `FIX_DOCS`;
- the `land-fix` task in `TASKS`, `TASK_ROLE`, `TASK_PURPOSE`, `LAND_TASKS`, `LAND_TASK_STEP`, `RESUMES`, `PROMPT_PARTS` and `TASK_PROMPTS`, and `prompts/land-fix.md`;
- `fix` in both copies of `LAND_STEPS`, in `TRAIN_STEPS` and in `RUN_STEPS`, and the board's `LAND_AT["fix"]` and `LAND_LABEL["fix"]`;
- `fixed` and `kept` in `SIGNAL_KINDS` and `RISK_WEIGHTS`, and `LANDING_FIXED` and `CARRIED_SAID`;
- `train --begin --fix`;
- the fix and carried-fix clauses of `land_question()`.

  `yes, with a change` is left giving another impact only. Check: the `checks.md` section `## The landing's fix path is gone`, which greps for each name and runs `factory.py train --begin --fix 1=R1` expecting argparse's refusal.

R21. Nothing in flight is stranded:
- **A carried fix.** A vouched `runs/land-fix-carried` makes `start` offer a patch round with its `R<n>` as the direction (R9). `train --begin` no longer stores or makes the fix, and the carried fix stays an `unbuilt` signal until a `done` patch round names it (R7).
- **A train state holding an unmade `fix`.** Such a state, written before this change, makes the train's reading stop with `<NNN> holds the fix R<n> the landing no longer makes: train --stop, then /sdlc-factory:build <NNN>`. `--stop` and `--eject` still carry it through `_carry_fix()`, kept for that reason alone.
- **A landing-step record naming `fix`.** It reads as not in flight, with no problem.
- `tests/test_train.py::test_a_train_holding_an_unmade_fix_stops_and_carries_it`
- `tests/test_patch_round.py::test_a_carried_fix_is_offered_as_a_patch`
- `tests/test_board.py::test_a_landing_record_naming_fix_is_not_in_flight`

R22. History readers keep reading the old records. `LAND_ASK_RE` and `land_asks()` still count `build/land-<n>.ask.md` in closed changes for the retrospective. Check: `tests/test_retro.py::test_landing_asks_from_history_still_count`.

R23. Autopilot never runs a patch round:
- `patch`, `gate --patch`, `patch-verdicts --record` and every `patch*` task are refused in its children;
- `autopilot.py`'s step table names none of them;
- `AGENTS.md`'s autopilot sentence ("it never upgrades a change, …") says so.
- `tests/test_autopilot.py::test_autopilot_never_runs_a_patch_round`
- the `checks.md` section `## AGENTS.md names the patch round`

R24. The skills say it:
- **`/sdlc-factory:build`.** The patch round's question, preview, `--words` line and step loop (`patch-verdicts`), with `Bash(...)` rules for `factory.py patch *` and `factory.py patch-verdicts *`.
- **`/sdlc-factory:decide`.** `rebuild` names `/sdlc-factory:build NNN` for a READY and an ESCALATE alike.
- **`/sdlc-factory:land`.** Its `Bash(...)` rules for `land-fix` and its text on fixes, `kept` offers and carried fixes are removed, and `yes, with a change` is impact only.

  The factory README and `docs/REFERENCE.md` say the same. Checks:
- `tests/test_skills.py`, with every command covered by a rule and every rule used
- the `checks.md` section `## The skills and docs name the patch round`, which greps the three skills, the factory README and `REFERENCE.md`

**Nits**

R25. (2026-12-19-3) `CLOSE_HIDDEN` adds `Cc`. A close key's value holding DEL (`\x7f`) or a C1 control (`\x85`), which `json.dumps` lets through, is shown as `\u007f` / `\u0085`. Check: `tests/test_land.py::test_a_close_key_shows_its_control_characters_escaped`.

R26. (2026-12-19-4) `start --model fable` and `fable` record, as `fable.round`, the same round `_start_out()` asks `fable_recorded()` about. That round is `first`: the restart's round, else `next_first()`, never `newest_round() + 1`. So a change whose newest round is past 1 with no restart shows its builder on Fable after `fable` writes. Check: `tests/test_factory_agent.py::test_fable_records_the_round_start_reads`, beside the existing `fable` tests.
R27. R27. Autopilot's `land_batch()` holds, and never lands, any change whose `land-check` entry has an `unbuilt` signal, as it held a carried fix before this change. The held reason names the signal (`an answer, kept change or patch round the build doesn't follow yet: <the signal>; only the person's patch round builds it`), and the rest of the batch lands. Check: `tests/test_autopilot.py::test_autopilot_holds_a_change_with_an_unbuilt_signal`. (added by D8)
R28. R28. A line the builder raised counts as built when the report of the round that raised it holds an unfenced `- BUILT: D<n>` line after the line that raised it (the builder's reply to `agent --task decided`, appended to that report). Check: `tests/test_factory_decisions.py::test_a_built_line_after_the_raise_in_its_own_round_counts`. (added by D9)

## Design

**One rule for "unbuilt", in two copies.** `unbuilt_answers()` in `factory.py` is the rule (R1). `factory_records.unbuilt()` is core's copy, under the factory's names and pinned by `tests/test_modules.py`, as the module's other copies are.

The rule has two halves:
- **Kept defaults.** The kept-default half is `unbuilt_defaults()`' existing test (218), widened to `CONFIRMED`. A default put back off a landing commit can carry the landing's tick.
- **Changed answers.** The changed-answer half is new.
  - A changed answer is built when a builder round after the round that raised it says `- BUILT:`, or any patch report does.
  - Failing that, it is built when a vouched directed record names it. `agent` writes that record (`record_directed()`, 273) only after a builder session was sent that answer and replied, inside the build loop, which a review and the approver then followed. `decided_after_decision()` refuses that path once `decision.md` exists. So an answer given at `/sdlc-factory:decide` on a change at `stage: test` is never in a directed record, and reads unbuilt, which is the case this change exists for.

  This also answers how a run from before the `BUILT` rule reads (R2): its loop-time answers have directed records, so they read built. Nothing else needs a cut-off date or a version marker.

`ask --answered` stops depending on which ids decide passes, which removes the missing record the intent names. It keeps checking the ids it is given.

**Core reads it where it reads the rest.** `reading()` already gives `needs_of()` its ledger fields. It gains `unbuilt` and `patch`, and an optional `ledger` path so it can check directed records and patch ask records the way `card_reading()` checks the unrun note. With no ledger, neither counts, so a change errs towards Needs you, never towards Ready.

`needs_of()` names `build answers …` at `test` for both decisions. Every other rule follows from that, unchanged in form:
- `answered()` is `ESCALATE and not needs_of()`;
- `column()` sends needs to Needs you;
- `decide_step()` still comes first when a decision is open.

A running patch round silences the `build answers` need and makes the column `building`. Without that, its own work would show as the person's. Like a landing, a round no session is running reads "wait for it, or /sdlc-factory:build NNN if its session ended". `stalled_of()` stays at `build` only.

**The patch round.** It is a mode of `/sdlc-factory:build NNN`. It is not a skill of its own and not a new stage. The change stays at `stage: test` (or `shipped`, for one a train put back), and `decision.md` is never touched. Its files are named apart from the loop's rounds, `build/patch-<k>.*` and `reviews/patch-<k>/`, the way landing rounds are `land-<n>`. So `verdicts`, `newest_round()`, `_rounds_at_depth()`, restarts' round counts and the retrospective's round figures never see them. The steps:

1. **Open.** `start` offers it (R9) and the person says yes. For `yes, <words>`, the skill writes the `(person, patch)` line, as it writes a restart's words. Then `patch` writes the ask record (R10). Its `BASE-TREE` is a tree object written through a temporary index (`GIT_INDEX_FILE`). Like ship's review blobs, it is unreferenced, so `git gc` prunes it, and it dirties no checkout and moves no ref.
2. **Build.** `agent --task patch` resumes the builder's newest session, as `land-fix` did. Its prompt names each answer with its words, each kept line, and the direction's words. It asks for a `- BUILT: D<n>` line for each answer built, and `## Evidence`. `session_edits()` applies as in every builder session, so an edit of `decisions.md` or `spec.md` is a stop.
3. **Gate.** `gate --patch` runs `round_check` on the patch's own paths, with two fixes (R12). It stands beside the train's tip gate and never replaces it. The landing still gates every change with `[commands] check`, so nothing lands less checked.
4. **Review, only when due (R13).** The run's full-depth reviewers read the patch's diff against `BASE-TREE`. There is no arbiter, because the person weighs any `CHANGES` lines when they start the next patch round, which offers them as `kept`. A patch round that isn't reviewed is still seen: its paths differ from the last reviewed snapshot, so the landing gives `unreviewed` (R17), and a batch with a signal never approves itself.
5. **End.** `patch-verdicts --record` writes `done` (with a snapshot) or `stop`.

**What the landing keeps and loses.** The landing gives up writing code. It keeps committing it:
- **A change at `stage: test`.** `land` commits the worktree, patch included, as it does today.
- **A change a train put back.** It already holds its landing commit, so `land` amends the `done` patch round's paths into that commit (R18). This reuses the amend and stray checks that `land-fix --commit` used, moved from after the builder at the landing to the commit step. The train names `commit` before it records `pre`, so a later put-back keeps the patch and no fix ever needs carrying again.

`land_verdict()` reviews in full only for a resolved conflict. When a landing review keeps a change, the eject names the patch round (R19). The kept lines then stay an `unbuilt` signal until a patch round built after them names them.

**Legacy.** `carried_fix()` stays as a reader, because a change may carry a fix when this lands. `_carry_fix()` stays as a writer only for a train state that already holds an unmade fix (R21). Both can go once no state or folder holds one. `land_asks()` and `LAND_ASK_RE` stay for good, as history readers. `factory_records.landing()` reads an old `STEP: fix` record as not in flight.

### Boundaries

- **Always:**
  - the patch round starts only behind the build skill's WAIT and the person's yes;
  - its ask record is vouched before it is written;
  - `decision.md` and the stage stay as they were;
  - the train's tip gate still runs.
- **Asks first:** a patch on a READY with nothing to build needs the person's words, and every patch is one question with a preview that names its answers, kept lines and words.
- **Never:**
  - an agent or autopilot opens or steps a patch round;
  - the landing builds;
  - an approver runs in a patch round;
  - a patch round lightens the base branch's review rule.

## Contracts touched

- **A skill's WAIT step (Always Tier 2).** Two WAITs change what they approve, which is a deliberate change to the plugin's main promise:
  - **`/sdlc-factory:land`.** `yes, with a change` no longer approves a fix, only another impact. The question's fix and carried-fix clauses go.
  - **`/sdlc-factory:build`.** It gains a form at `stage: test` and `shipped` that approves a patch round's paid sessions and gate.

  `/sdlc-factory:decide`'s WAIT is unchanged, and only its follow-on text moves.
- **No agent commits; landing is the one place the factory commits.** This still holds. The patch's builder edits the worktree, and `land` commits or amends it.
- **Only the builder and the resolver edit, and agents that judge have no Write.** The patch round runs the builder and reviewers only. The reviewers keep their read-only tools.
- **No agent edits an approved spec.** `session_edits()` and `edit_problems()` cover the patch builder as they cover every builder session (R14).
- **The decision is the approver's.** The patch round runs no approver and writes no decision (R16). This follows the intent's constraint.
- **Autopilot never makes the person's calls.** A patch is the person's (R23), the same as upgrade, move, amend and cases. Its `--by autopilot` rule is untouched, since no patch command takes `--by`. `AGENTS.md`'s autopilot sentence gains it.
- **Copies pinned in `factory_records.py`.** `unbuilt()`, `BUILT_RE`, `DIRECTED_RE` and the patch record names are copies, and `tests/test_modules.py` pins them (R4). Core still never imports `factory.py`.
- **Records are read as verdicts only while vouched.** Every new record is vouched before it is written: ask, gate, done, stop, snapshot and amended.
- **`[review] sensitive` is read from the base branch, so a change can't lighten its own review.** The patch round's sensitive and size rule reads `[review] sensitive` and `[patch] review_lines` from the base branch (R13).
- **The factory's host commands.** The patch gate is `factory.py gate`, through `_run_check()`, which is already the one place the factory runs `check` and `round_check`. No new place runs a host command.
- **Writes before a WAIT.** No new write. `start` stays read-only for the patch, and `patch` writes only after the yes.
- **A change to what a host already has means (Always Tier 2).** Three things a host may already have change meaning:
  - a host's `[autopilot.risk_weights]` naming `fixed` or `kept` stops weighing anything, and is warned about as retired (R7);
  - a train state or folder holding a fix is read as R21 says;
  - the landing step `fix` is no longer written.
- **Windows and git.** Every new write passes `newline="\n"` and every subprocess names `encoding="utf-8"`. `BASE-TREE` names no branch, and no git call names `main`.
- **Narrow `allowed-tools`.** The build skill gets a rule per new command and the land skill loses its `land-fix` rules (R24).

## Alternatives rejected

- **Keeping the landing's fix and only adding the `unbuilt` reading.** A READY's changed answer could then only be built by `/sdlc:ship` by hand, since `restart` refuses a READY. Code would still be written after the approver, inside a step whose question is about landing. The intent asks for the subtraction, and the reading alone doesn't give it.
- **Only the subtraction: retiring `land-fix` without a patch round.** That leaves no light way on for an unbuilt answer or a kept landing change. Every one would become a whole restart or a ship by hand.
- **Sending an answer back through `restart`.** A restart archives the decision and reruns every review and the approver. It is far heavier than one answer needs, and it refuses a READY.
- **A patch round that runs the approver again.** The intent keeps the approver's decision and adds no approve step. A patch that changes what was decided is a restart's work.
- **A skill of its own for the patch round.** It would need a second WAIT, a second set of agent and gate rules and a second place the person learns the build. `/sdlc-factory:build` already owns the builder's question at `stage: test` (restart, `--words`).
- **Numbering patch rounds as loop rounds (`build/round-<N+1>.md`).** `verdicts`, `newest_round()`, restarts, the gate history, `resolution_signals()` and the retrospective would all read a post-decision round as part of the run. Separate names keep every one of them as it is.
- **Counting an answer built only on a `BUILT` line.** Every run from before the rule would then show every loop-time answer as unbuilt. Trusting every answer would miss the decide-at-test case entirely. The vouched directed record separates the two with what the run already writes.
- **An arbiter in the patch round.** It would add a paid session to a round meant to be light. The person weighs the reviewers' lines at the next patch's question.
- **Replacing the train's tip gate with the patch's gate.** `round_check` is narrower by the host's own design, and the landing gating with `check` is what lets it be narrow.
- **Un-committing a put-back change back to `stage: test`.** That would rewrite what the put-back does in `landing.py`, a sensitive path, and the stage line a landing stamped. Amending the done patch round into the landing commit reuses the amend that already exists.

## Verification

- `./check.sh` ends with ruff, the formatter, pytest and `claude plugin validate --strict` all passing. pytest reports the new `tests/test_patch_round.py` tests passing and zero collected-nothing files.
- `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_modules.py tests/test_board.py tests/test_land.py tests/test_train.py tests/test_patch_round.py tests/test_autopilot.py tests/test_prompts.py tests/test_skills.py tests/test_retro.py -n auto --dist worksteal` passes.
- Each `checks.md` section's `sh` block exits 0 when run from the change's worktree. `factory.py precheck` passes them, since each command is a `grep` or the script's own refusal.
- For the person, outside the factory's checks:
  - start a patch round on a READY in a scratch host with `/sdlc-factory:build NNN`, and look at the question and preview;
  - on `sdlc.py board`, check that a change with a changed answer sits under Needs you with the `Answers not built · build it first` row and its hover. This is a rendered page.
  - Neither is a requirement's check.
- The skills' cases (`sdlc.py run-cases`) for the build, decide and land skills are a paid run and the person's. If they are in scope, run them before the landing.

