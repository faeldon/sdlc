---
id: 479
slug: findings-never-hold-a-change
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 479 — An informational finding never holds a change in Needs you; the landing lists it and its yes records it as seen · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. `needs_of()` (`scripts/sdlc.py`) never names `read finding D<n>`, at any stage. A record whose `findings` list holds an open finding gets the needs it would get with an empty list, and nothing else. This holds at `build` with no stop, at `build` stopped, at `build` with a pending `D2`, at `test` READY, at `test` ESCALATE with `ledger_lines: 1` and at `shipped`. The check is `test_an_open_finding_is_never_a_need` (`tests/test_sdlc.py`), which replaces `test_an_open_finding_is_a_need_at_build_and_test`. It fails if any case's needs differ from the same record with `findings: []`.
2. On the board and in `status`, a factory change whose only open ledger line is a finding sits where its work puts it:
   - at `stage: test` with `DECISION: READY`, its card's `column` is `ready`, `needs` is `[]` and `yours()`'s state is `approved`, and `status` places it under `■ Ready`;
   - at `stage: build` with no stop, its column is `building`.
   
   An ESCALATE whose every decision line is ticked, with a finding still open, reads `answered` and Ready. The check is `test_a_finding_alone_never_holds_a_card` (`tests/test_board.py`, using `_cards()` and `_status()`/`_placed()`). It fails if the card is in `needs-you` or `status` lists it under `■ Needs you`.
3. An ESCALATE whose `- ESCALATED: D<n>:` reason names an open finding still needs `read the escalation`, the 471 rule unchanged, and nothing more. The check is `test_an_escalation_on_answered_lines_is_ready` (`tests/test_board.py`), its line 2110 assertion edited to `["read the escalation"]`. It fails if the card leaves Needs you, or if `read finding D1` comes back.
4. `decide_step()` returns None for a change at `test` whose only open lines are findings, and still returns `/sdlc-factory:decide NNN` when its needs hold a `decide ` or `confirm ` item. Its `asks` tuple loses `"read finding "`. The check is `test_decide_step_never_names_decide_for_findings_alone` (`tests/test_sdlc.py`), which fails if the findings-only case returns a step.
5. `land_parts()` (`plugins/factory/scripts/landing.py`) gives each change a `findings` part: each open `finding` line of `decisions.md`, in ledger order, as `{"id", "by", "text"}`. A finding already ticked is never listed, whether by `/sdlc-factory:decide` (`seen` or the person's words), by `tell`, or by an earlier landing. The check is `test_land_parts_lists_only_open_findings` (`tests/test_land.py`), which fails if a ticked finding is listed or an open one is missing.
6. `land_shown()` lists a change's findings under `  Findings to read:`, one line each: `  - D<n> (<by>): <text>`. The block comes right after `Shown at landing:` and before `Looks filed:`, and is absent when the change has none. `land_question()` adds the clause `its agents' findings read as shown` right after `its approver's notes seen as shown` only when some change in the batch has a finding. The question for a batch with none is unchanged word for word. The check is `test_findings_are_listed_and_named_in_the_question` (`tests/test_land.py`), plus the unchanged exact-text asserts of `test_the_landing_question_names_only_what_the_batch_holds`.
7. `train --begin` records, on each change's entry in the train state, `findings`: the ids of the finding lines open in its `decisions.md` as it begins. This mirrors how it records `checks_sha` (185 R1). The check is `test_train_begin_records_the_findings_its_yes_saw` (`tests/test_train.py`), which fails if the entry lacks the key or lists a ticked finding.
8. `land --by person` at `stage: test` ticks, before `sdlc.py ship`, each finding that is both in its train entry's `findings` and still open. Each becomes `- [x] D<n> (<by>, finding): <text> → decided: seen at landing`, edited by line, with every other line of `decisions.md` byte for byte as it was. It ticks none:
   - with `--by autopilot` (or `auto`, which the `finding` signal already refuses);
   - with no live train entry;
   - for a finding filed after `--begin`;
   - for one the person already answered in `decide`, which keeps their words.
   
   The check is `test_land_by_person_ticks_only_the_findings_its_yes_saw` (`tests/test_land.py`). It fails on any of these cases, and if a `seen` answered earlier is overwritten.
9. The landing's commit message (`land_message()`) carries a `Findings seen:` paragraph after `Shown at landing:`. It holds one `- D<n> (<by>): <text>` line for each finding line in `decisions.md` answered exactly `seen at landing`, in ledger order. There is no paragraph when there are none. `land_message()` called again on the same folder returns the same text. The check is `test_the_commit_lists_the_findings_seen_at_landing` (`tests/test_land.py`), which fails if the paragraph is missing, lists a finding answered in `decide`, or differs on a rerun.
10. What already guards a finding stays as it is:
    - the `finding` landing signal (`a finding no person has read: D<n>`), so a batch holding one is never clear and `land --by auto` is refused;
    - autopilot never answers a finding and holds a change carrying one;
    - `verdicts` lists open findings beside any step;
    - `ask` offers them at `test`.
    
    The checks are `test_the_landing_reads_an_unread_finding_as_no_decision` (`tests/test_factory_decisions.py`), `test_autopilot_never_answers_a_finding` and `test_autopilot_holds_an_unseen_finding` (`tests/test_autopilot.py`), `test_verdicts_lists_open_findings_beside_any_step` (`tests/test_factory_loop.py`) and `test_ask_lists_open_findings`. Each runs unedited and fails if its guard is removed.
11. The docs no longer say a finding holds a change, and the land skill names what its yes now records. The check is the `checks.md` section `Findings never hold a change, in the docs`. It is one `sh` block that exits 0 while all of these hold:
    - `docs/REFERENCE.md`, `plugins/factory/README.md` and `scripts/sdlc.py` hold no `read finding D`;
    - `plugins/factory/skills/land/SKILL.md` holds `its agents' findings read as shown`, `Findings to read` and `Findings seen:`;
    - `plugins/factory/skills/build/SKILL.md` names the landing beside `/sdlc-factory:decide` for a finding open at `stage: test`;
    - `docs/REFERENCE.md` holds `seen at landing`.

## Design

**Core: findings leave the column rule.** In `needs_of()`, the `findings` list and the final `if stage in ("build", "test"): needs += findings` go, along with the docstring's closing clause on findings (378 R9). `column()`, `answered()`, `status`'s `■ Needs you` and the board's `yours()`/`next_action()` all read `needs_of()`, so each follows with no edit of its own. This is the reason the rule lives in one place. The ESCALATE branch is untouched. `reading()` and `card_reading()` already keep findings out of `ledger_lines`, `pending` and `assumed` (`factory_records.py` lines 917–921, 1321), so the ESCALATE branch never counted them. An ESCALATE with no reason and only finding lines still says `read the escalation`, and one whose `- ESCALATED: D<n>:` names an open finding still does too (471's `refs` rule; R3). In `decide_step()`, `"read finding "` leaves `asks` and its docstring loses "or a finding to read". Board.py's `next_action()` then never builds `"… for , then /sdlc:ship …"` for a findings-only change, which it would today. `factory_records.reading()` still returns `findings` (its docstring's "378 R9" becomes "378 R7"). The board card's own meta line (`board.html` `card()`: `N open finding(s)`) reads `c.findings` directly, not the needs, so the card still shows an unread finding without moving it.

**Factory: the landing lists them.** `land_parts()` reads the ledger it already reads (`factory.read_ledger(folder)`). It adds `"findings": [{"id": d["id"], "by": d["source"], "text": d["text"]} for d in ledger if d["open"] and d["kind"] == "finding"]`. `land-check` passes each part through to its batch entry, as it does `shown`. `land_shown()` adds `listed("Findings to read", [f"{f['id']} ({f['by']}): {f['text']}" for f in c.get("findings") or []])` after the `Shown at landing` block. `land_question()` adds `if any(c.get("findings") for c in batch): parts.append("its agents' findings read as shown")` right after the approver's-notes clause. `land_signals()` keeps its `finding` signal unchanged (R10). Its wording, `a finding no person has read`, is still true at that point.

**What the yes covered: recorded at `--begin`.** `cmd_train()`'s `--begin` already records what the yes covered of each change's checks (`checks_sha`, `checks`) in the train state in the git common dir, never in a tree. Beside them it records `findings`: the ids of `read_ledger()`'s open finding lines. This is the only new train-state key. Nothing in core reads it (`deploys_of()` reads `order` alone).

**The tick: `land --by person` only.** A new `_see_findings(root, folder)` in `landing.py` reads the change's train entry through `train_names()`, as `persons_impact()` does. With none it does nothing. Otherwise, for each ledger line matched by `factory.LEDGER_RE` that is open, of kind `finding`, and has its id in the entry's `findings`, it writes `"- [x]" + line.rstrip()[5:] + factory.DECIDED + SEEN_AT_LANDING`. That is the same by-line edit `_dispose()` makes for an assumed default, with `newline="\n"`. `SEEN_AT_LANDING = "seen at landing"` is a constant in `landing.py`. `_land_step()` calls it inside the `stage == "test"` branch, after `_dispose()` and before `sdlc.py ship`, under `if by == "person":` alone. `_dispose()` is not used because autopilot reaches it too. Because ship stages the change's own paths, `decisions.md` with its ticks goes into the landing commit.

How each way out ends:
- **A rerun after a refused ship.** It finds the findings ticked, so nothing is open and it writes nothing.
- **A commit that failed.** The `_commit_failed` branch runs no disposal, and the message reads the ticks already there.
- **An ejection.** The change keeps its landing commit, ticks included, which is right: that yes saw them.
- **A landing round's reviewer raising a new finding after the commit.** It is a finding of a shipped change. `needs_of()` already returns early at `shipped`, so that is unchanged.

**The commit.** `land_message()` builds `seen = [f"- {d['id']} ({d['source']}): {d['text']}" for d in factory.read_ledger(folder) if d["kind"] == "finding" and d["decided_by"] == "person" and d["answer"] == SEEN_AT_LANDING]`. It adds `("Findings seen:", seen)` after `("Shown at landing:", shown)` in its loop of paragraphs. The paragraph is read from the file, as `Shown at landing:` is, so a rerun's message is the same. A finding answered `seen` in `decide` is the person's own reading, not the landing's, and is never listed. It already sits in the committed ledger with their words.

**Skills and docs.**
- `plugins/factory/skills/land/SKILL.md`:
  - its `land-check` paragraph names the `findings` part and `Findings to read:`, which the yes records as seen and the commit carries under `Findings seen:`;
  - Step 1 lists each finding by id, who raised it and its words;
  - the WAIT's fullest form gains the clause in the script's place.
- `plugins/factory/skills/build/SKILL.md`'s *Findings* paragraph ends: a finding still open at `stage: test` is offered by `/sdlc-factory:decide`, and otherwise listed at the landing, whose yes records it seen.
- `docs/REFERENCE.md` (the `■ Needs you` list, the board's Needs-you list, *Findings*) and `plugins/factory/README.md` (*A finding reaches you at once*) lose `read finding D<n>` and the claim that a READY change with a finding is in Needs you. They say instead that the card keeps its `open finding` line, the landing lists it, and the yes ticks it `seen at landing`.
- `decide/SKILL.md` already reads true: a finding there is optional to answer first.

**Tests edited, not only added:**
- `test_an_open_finding_is_a_need_at_build_and_test`, replaced by R1;
- `tests/test_board.py` lines 2110, 6636–6639 and 6650, which list `read finding D<n>` among needs and the row's words;
- any `land_shown`/`land_message` exact-text test only if a fixture there holds an open finding.

## Contracts touched

- **A skill's WAIT step is always Tier 2** (`.sdlc/SDLC.md`). `/sdlc-factory:land`'s yes now also records findings as seen. This change is Tier 2, and the question says so in its own clause (`its agents' findings read as shown`), worded by the script (`land_question()`), never by the skill. The preview shows each finding (`land_shown()`, which is `land-check`'s `shown`, the dialog's preview), so `test_every_wait_asks_in_a_dialog` and `test_every_wait_names_its_preview` hold unchanged. The one WAIT heading is untouched.
- **The ledger's line shape** (`LEDGER_RE`, `DECIDED`, copied in `factory_records.py` and pinned by `tests/test_modules.py`). The tick is an ordinary `- [x] … → decided: <answer>`, so no copy changes. `read_ledger()` reads it as `decided_by: "person"`, which it is: the person's yes. `factory_records`' decision counts skip `finding` lines (line 1750), so no metric moves.
- **Autopilot's calls are always its own, and it never answers a finding.** The tick runs under `by == "person"` alone, never in `_dispose()`, which autopilot shares. `hold_causes()` and `autopilot_answer()` are untouched (R10).
- **`Sdlc-Landed:` and the trailers stay as they are.** `Findings seen:` is a body paragraph beside `Shown at landing:`. It is not a trailer, adds no `Sdlc-Findings`, and changes no existing key. This is an additive new line of a file the plugin writes, so it changes no meaning a host's history reads.
- **`needs_of()` is the one rule** that `status` and the board share (AGENTS.md, *The board*). The edit stays inside it, so the two can't disagree.
- **`factory.py` never imports `sdlc.py`; core's copies of records live in `factory_records.py` alone.** Core gains no record name. The new train-state key is the factory's, read only by `landing.py`.
- **Writes before a WAIT.** None is added. The ticks are written after the yes, in the change's own worktree, by `land`, as the assumed-default ticks already are.
- **Windows.** The ledger edit passes `encoding="utf-8"` and `newline="\n"`.
- **Review doc, "A state an off-path end leaves that no step clears."** A finding no longer adds a Needs-you reason, so there is no reason to clear. The finding line itself clears on every way out: `decide`, `tell`, or the landing's yes. A ship by hand leaves it open in the committed ledger, where nothing reads it as a need (`needs_of()` returns at `shipped`).
- **Review doc, "A doc's claim the change made false."** `read finding D<n>` is grepped out of the docs, and R11's `checks.md` section pins it.

## Alternatives rejected

- **Drop the `finding` landing signal too (the subtraction).** With findings gone from `needs_of()`, the signal is the last thing that keeps a finding from landing unseen. Without it a READY batch holding only a finding would be `clear` and land `--by auto`, recorded as nobody's reading. The constraint forbids that.
- **Remove the `finding` ledger kind and make agents' findings `- SHOWN:` notes.** SHOWN is the approver's channel, read from `decision.md`, with no mid-run answer. It would lose `tell` at `build`, `decide`'s offer, the supervisor's first-seen report and autopilot's hold. It would also change a ledger kind that `factory_records.py`'s copies and the metrics read.
- **Tick in `_dispose()` beside the assumed defaults.** `_dispose()` runs for `--by autopilot` too, so autopilot's yes would record a finding as seen.
- **Tick every finding open at `land` time, as the defaults are, with no record at `--begin`.** It is simpler, but it would tick a finding filed between the dialog and the commit as seen by a yes that never showed it. `--begin` already records what the yes covered of the checks, so recording the finding ids there costs one key.
- **Tick at `train --begin` itself.** That writes into each change's worktree before its commit, including a change `--begin` then leaves out as too far behind. That change's next landing would show its findings as already read.
- **One shared `Shown at landing:` paragraph.** The two come from different files (`decision.md`'s `- SHOWN:` lines; the ledger's ticked findings) and different speakers (the approver; any agent). Tests pin `Shown at landing:`'s exact text. Mixing them would make the commit say the approver showed what a builder raised.
- **Keep findings in Needs you at `build` only, or at `test` only.** Either way a card still waits on a note that asks nothing, which is the intent's whole problem.
- **A new badge or state for an unread finding on the card.** The card's meta line already shows `N open finding(s)` from `c.findings` (`board.html`, 378), independent of the column.
- **Show the ledger's findings in `/sdlc:ship`'s question too.** The intent names only the landing. See the open questions.

## Verification

- `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict` all pass. pytest reports no failures, and the new tests from R1, R2, R4–R9 show in the run.
- `uv run --group dev pytest -q tests/test_sdlc.py -k "finding or decide_step"`, `uv run --group dev pytest -q tests/test_board.py -k "finding or answered_lines"`, `uv run --group dev pytest -q tests/test_land.py -k "finding or shown"`, `uv run --group dev pytest -q tests/test_train.py -k findings`, `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_autopilot.py tests/test_factory_loop.py -k finding`: each passes, and none is deselected to zero.
- `uv run --group dev pytest -q -m portable`: passes. The `needs_of()` test stays `portable`.
- `grep -rn "read finding D" docs/ plugins/factory/README.md scripts/`: prints nothing.
- The `checks.md` section `Findings never hold a change, in the docs` exits 0, through `sdlc.py accept`, or the factory's `accept`/`precheck`.
- **The person's** (not a requirement's check), in a scratch host with the factory:
  1. Build a change whose builder report carries a `- FINDING:` line until it is at `stage: test` READY.
  2. Confirm `/sdlc:status` lists it under `■ Ready` with no `needs you:` line, and `/sdlc:dashboard` shows it in Ready with its `1 open finding` meta line.
  3. Run `/sdlc-factory:land` and see `Findings to read:` in the dialog's preview and the clause in its question.
  4. After the yes, see `→ decided: seen at landing` on the ledger line and `Findings seen:` in `git log -1`.

