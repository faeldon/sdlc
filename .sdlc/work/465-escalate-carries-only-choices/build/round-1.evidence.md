# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0abce046-ad93-4805-995e-5cfa3eae7dc2
Task: build

### Call 1

Command:
    ls .sdlc/work/465-escalate-carries-only-choices/ && cat .sdlc/work/465-escalate-carries-only-choices/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    465-escalate-carries-only-choices: memory stayed short for 301.2s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/465-escalate-carries-only-choices/ && git status --short && git log --oneline -3
Exit: 75
Output:
    465-escalate-carries-only-choices: memory stayed short for 301.3s, so the command didn't run

### Call 3

Command:
    git status --short
Exit: 75
Output:
    465-escalate-carries-only-choices: memory stayed short for 301.3s, so the command didn't run

### Call 4

Command:
    git status --short
Exit: 0
Output:
    ?? .sdlc/work/465-escalate-carries-only-choices/

### Call 5

Command:
    wc -l plugins/factory/scripts/*.py scripts/sdlc.py scripts/factory_records.py scripts/board.py plugins/factory/agents/approver.md plugins/factory/skills/decide/SKILL.md plugins/factory/skills/land/SKILL.md && ls .sdlc/work/465-escalate-carries-only-choices/ && echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
        2065 plugins/factory/scripts/autopilot.py
        1324 plugins/factory/scripts/evidence.py
       14751 plugins/factory/scripts/factory.py
         886 plugins/factory/scripts/holding.py
        5162 plugins/factory/scripts/landing.py
         362 plugins/factory/scripts/parking.py
         599 plugins/factory/scripts/run_state.py
       14278 scripts/sdlc.py
        3024 scripts/factory_records.py
        1474 scripts/board.py
         161 plugins/factory/agents/approver.md
         175 plugins/factory/skills/decide/SKILL.md
         435 plugins/factory/skills/land/SKILL.md
       44696 total
    intent.md
    plan.md
    runs
    spec.md
    SDLC_CPUS=1

### Call 6

Command:
    grep -n "def escalation_reasons\|def reconsider_look\|def look_current\|LOOK_SEEN\|def cmd_decisions\|REASON_KINDS =\|DECISION_LINE_RE =\|LEDGER_RE =\|def read_ledger\|def unbuilt_answers\|def patch_offer\|def cmd_ask\|def escalation_lines\|def person_steps\|def person_lines\|AUTOPILOT_LOOKS\|def unwrapped\|def question_lines\|NO_REASON\b" plugins/factory/scripts/*.py scripts/*.py | head -80
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3704:def escalation_reasons(folder: Path) -> list[dict]:
    plugins/factory/scripts/factory.py:3728:def look_current(folder: Path, source: str, text: str) -> bool:
    plugins/factory/scripts/factory.py:3791:NO_REASON = (
    plugins/factory/scripts/factory.py:3878:def cmd_decisions(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:4206:def unbuilt_answers(root: Path, folder: Path) -> list[dict]:
    plugins/factory/scripts/factory.py:4283:def cmd_ask(root: Path, ident: str, answered: str | None) -> int:
    plugins/factory/scripts/factory.py:4383:    default (`KEPT_ANSWER`), a look `LOOK_SEEN`, a blocking line the first `- OPTION:` its raiser
    plugins/factory/scripts/factory.py:4389:        return LOOK_SEEN, None
    plugins/factory/scripts/factory.py:8890:def patch_offer(root: Path, folder: Path, stage: str | None) -> tuple[dict | None, str | None]:
    plugins/factory/scripts/factory.py:11054:        if NO_REASON in state["problems"]:
    plugins/factory/scripts/factory.py:11123:    (NO_DECISION, "decision-lines"), (UNCARRIED, "uncarried-default"), (NO_REASON, "no-reason"),
    plugins/factory/scripts/landing.py:716:def escalation_lines(root: Path, folder: Path, ledger: list[dict] | None = None) -> list[str]:
    plugins/factory/scripts/run_state.py:118:    """`[factory.NO_REASON]` when the decision is ESCALATE and gives no reason the script reads
    plugins/factory/scripts/run_state.py:129:    return [] if factory.RECONSIDER in [line.strip() for line in lines] else [factory.NO_REASON]
    scripts/factory_records.py:87:LEDGER_RE = re.compile(
    scripts/factory_records.py:101:REASON_KINDS = ("gate", "look")
    scripts/factory_records.py:122:LOOK_SEEN = "seen"
    scripts/factory_records.py:722:def unwrapped(line: str) -> str:
    scripts/factory_records.py:1621:            mark = "open" if e.group(1) == " " else "seen" if answer == LOOK_SEEN else "checked"
    scripts/factory_records.py:1708:def reconsider_look(text: str) -> str | None:

### Call 7

Command:
    grep -rln "LOOK_SEEN\|acknowledge D\|, look)\|reconsider_look\|RECONSIDER_LOOK" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/\|^./.claude" ; echo ---; grep -rn "LOOK_SEEN\|acknowledge \|RECONSIDER_LOOK\|reconsider_look\|\"look\"\|'look'" scripts/ plugins/factory/scripts/ | grep -v "^plugins/factory/scripts/factory.py:3[4-9]" 
Exit: 0
Output:
    plugins/factory/scripts/factory.py:8908:                d for d in ledger if d["open"] and d["kind"] in ("blocking", "default", "look")
    plugins/factory/scripts/landing.py:729:        said = "acknowledged" if d["kind"] == "look" else "decided"
    scripts/factory_records.py:101:REASON_KINDS = ("gate", "look")
    scripts/factory_records.py:122:LOOK_SEEN = "seen"
    scripts/factory_records.py:132:RECONSIDER_LOOK = "reconsider the approach"
    scripts/factory_records.py:734:    (`reconsider_look()`)."""
    scripts/factory_records.py:744:            found.append({"kind": "look", "text": f"{word}: {text}"})
    scripts/factory_records.py:745:    if look := reconsider_look("\n".join(lines)):
    scripts/factory_records.py:746:        found.append({"kind": "look", "text": look})
    scripts/factory_records.py:753:    `reconsider_look()`, the person hasn't acknowledged), the ledger's open blocking (`pending`)
    scripts/factory_records.py:778:    looked = {r["text"] for r in given if r["kind"] == "look"}
    scripts/factory_records.py:786:        if m.group(4) == "look":
    scripts/factory_records.py:807:             "cleared": r["kind"] == "look" and r["text"] in seen}
    scripts/factory_records.py:812:    note = reconsider_look("\n".join(lines))
    scripts/factory_records.py:1048:        if not m or m.group(1) != " " or m.group(4) in ("look", "finding"):
    scripts/factory_records.py:1174:        if m and m.group(4) in ("look", "finding"):
    scripts/factory_records.py:1591:        reason = "look" if e.group(4) == "look" else said_reasons.get(e.group(2), "unknown")
    scripts/factory_records.py:1621:            mark = "open" if e.group(1) == " " else "seen" if answer == LOOK_SEEN else "checked"
    scripts/factory_records.py:1708:def reconsider_look(text: str) -> str | None:
    scripts/factory_records.py:1718:    return f"{RECONSIDER_LOOK} — {sentence}" if sentence else RECONSIDER_LOOK

### Call 8

Command:
    grep -n "reason\|confirm" plugins/factory/prompts/mend.md | head -20; grep -n "^def \(land_parts\|land_shown\|land_question\|land_signals\|land_message\|_dispose\|escalation_lines\|cmd_land_check\)\b" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py; grep -n "def hold_causes\|def finish\|LOOK\|look" plugins/factory/scripts/autopilot.py | head -30; grep -n "def unbuilt\|def autonomy_counts\|def patch_reading" scripts/factory_records.py; grep -n "def next_action" scripts/board.py
Exit: 0
Output:
    38:Your decision is READY, but it rests on open defaults it may not carry to the landing: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it: ESCALATE, or give each default named a lin
    40:## reason
    42:Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and n
    plugins/factory/scripts/landing.py:601:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    plugins/factory/scripts/landing.py:716:def escalation_lines(root: Path, folder: Path, ledger: list[dict] | None = None) -> list[str]:
    plugins/factory/scripts/landing.py:753:def land_shown(batch: list[dict]) -> str:
    plugins/factory/scripts/landing.py:1245:def land_signals(
    plugins/factory/scripts/landing.py:1434:def land_question(
    plugins/factory/scripts/landing.py:1553:def cmd_land_check(root: Path, idents: list[str]) -> int:
    plugins/factory/scripts/landing.py:2044:def land_message(
    plugins/factory/scripts/landing.py:2139:def _dispose(root: Path, folder: Path, pre: dict) -> tuple[list[str], str | None]:
    14:answers an escalated default as its default, a look as seen and a blocking line with its raiser's
    60:DEBT_WEIGHTS = {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}
    827:def finish(main: Path, name: str, mine: dict, tree: Path, num: str) -> dict:
    830:    its decision; else its open defaults and looks answered as autopilot, and set at `stage:
    875:def hold_causes(main: Path, tree: Path, folder: Path, mine: dict) -> list[str]:
    897:def unbuilt(folder: Path, ledger: Path | None = None) -> list[dict]:
    993:def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:
    1547:def autonomy_counts(show, listing) -> dict | None:
    1121:def next_action(entry: dict) -> str:

### Call 9

Command:
    grep -n "acknowledge\|LOOK_SEEN\|reconsider_look\|RECONSIDER_LOOK\|, look)\|\"look\"\|look:" tests/*.py | awk -F: '{print $1}' | sort | uniq -c; grep -n "def test.*look\|def test.*reconsider\|def test.*acknowledg" tests/*.py
Exit: 0
Output:
    tests/test_factory_decisions.py:2121:def test_only_the_person_ticks_a_look_line(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2143:def test_ask_lists_look_items_and_the_gate(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2165:def test_ask_says_ship_once_a_look_is_seen_and_no_gate_is_owed(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2173:def test_a_restart_makes_a_look_line_history(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2201:def test_an_answered_reconsider_note_leaves_needs_you(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2224:def test_a_reconsider_note_is_never_filed_from_an_archive(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2249:def test_the_reconsider_look_is_the_sections_first_sentence(section, look) -> None:
    tests/test_factory_loop.py:1361:def test_an_exhausted_run_must_escalate_and_ask_to_reconsider(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2092:def test_an_escalate_with_one_look_reason_is_done(tmp_path, capsys, body) -> None:
    tests/test_modules.py:2025:def test_reconsider_section_is_the_factorys(text) -> None:
    tests/test_modules.py:2153:def test_look_seen_is_the_decide_skills_answer() -> None:
    tests/test_push.py:354:def test_status_never_counts_a_commit_that_only_looks_like_a_close(tmp_path, capsys, monkeypatch):
    tests/test_retro.py:2118:def test_hotspots_look_back_past_the_retrospective_while_size_stays_in_it(tmp_path) -> None:
    tests/test_retro.py:7652:def test_lookback_reads_only_the_changes_the_window_did_not_size(
    tests/test_sdlc.py:2196:def test_the_project_doc_names_each_field_and_its_lookup(tmp_path: Path) -> None:
    tests/test_sdlc.py:2251:def test_lookup_echoes_a_list_and_runs_a_command(tmp_path: Path, capsys) -> None:
    tests/test_sdlc.py:2269:def test_a_failing_lookup_command_is_that_fields_error(tmp_path: Path, capsys) -> None:
    tests/test_skills.py:2213:def test_the_approver_raises_a_look_only_for_what_no_one_approved() -> None:
    tests/test_skills.py:2239:def test_decide_names_what_a_look_asks_to_see() -> None:
    tests/test_skills.py:2247:def test_decide_asks_each_look_and_runs_nothing_for_a_gate() -> None:

### Call 10

Command:
    grep -n "\"blocking\"\|'blocking'" scripts/factory_records.py scripts/sdlc.py scripts/closing.py scripts/board.py scripts/retro.py | head -40; echo ---; sed -n 11040,11060p plugins/factory/scripts/factory.py; sed -n 11110,11135p plugins/factory/scripts/factory.py
Exit: 0
Output:
        where = f"reviews/round-{reviewed}/{role}.md"
        reply = folder / where
        told = reviewer_told(state["problems"], folder, reply)
        return f"{head}{prompt_part('review', 'main', round=reviewed)} {told}", reply, False


    # Each problem's marker and the cause it is (290 R3), the first that a problem holds naming it, so
    # a more specific marker comes before one it holds (`READ_NOT_RUN` before `CITED_NEVER_RAN`).
    MEND_MARKERS = (
        (NO_DECISION, "decision-lines"), (UNCARRIED, "uncarried-default"), (NO_REASON, "no-reason"),
        (UNRUN_MARK, "unrun"), ("holds no VERDICT", "verdict-lines"),
        (NO_CHANGE_LINE, "change-lines"),
        (evidence.EVIDENCE_NO_SECTION, "no-evidence"),
        (evidence.EVIDENCE_CITES_NOTHING, "no-evidence"), (evidence.EVIDENCE_NO_RECORD, "no-record"),
        (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_REFUSED, "refused"),
        (evidence.CITED_HOOK_REFUSED, "hook-refused"),
        (evidence.CITED_COPIED, "copied"), (evidence.CITED_NEVER_RAN, "never-run"),
        (evidence.CITED_NO_EXIT, "no-exit"), (evidence.CITED_PART_RUN, "part-run"),
        (evidence.CITED_RED_RUN, "red-run"),
    )  # fmt: skip

### Call 11

Command:
    grep -n "unreasoned\|NO_REASON\|UNCARRIED" plugins/factory/scripts/*.py | grep -v "^plugins/factory/scripts/factory.py:37[89]" 
Exit: 0
Output:
    plugins/factory/scripts/factory.py:11050:        carried = [p[len(UNCARRIED) + 2 :] for p in state["problems"] if p.startswith(UNCARRIED)]
    plugins/factory/scripts/factory.py:11054:        if NO_REASON in state["problems"]:
    plugins/factory/scripts/factory.py:11123:    (NO_DECISION, "decision-lines"), (UNCARRIED, "uncarried-default"), (NO_REASON, "no-reason"),
    plugins/factory/scripts/run_state.py:8:an ESCALATE with no reason the script reads (`unreasoned()`), and the gate as it stands
    plugins/factory/scripts/run_state.py:80:    return f"{factory.UNCARRIED}: {ident}: {why}"
    plugins/factory/scripts/run_state.py:117:def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    plugins/factory/scripts/run_state.py:118:    """`[factory.NO_REASON]` when the decision is ESCALATE and gives no reason the script reads
    plugins/factory/scripts/run_state.py:129:    return [] if factory.RECONSIDER in [line.strip() for line in lines] else [factory.NO_REASON]
    plugins/factory/scripts/run_state.py:319:    if reasonless := unreasoned(folder, ledger, decision):

### Call 12

Command:
    grep -n "^def _escalated_for\|^def _decision\|^def _change\|^LOOK_REASON\|^GATE_REASON\|^def _answer\|^def _round\|^def _run\b\|^def _ledger_text\|^def _verdicts\|^NAME\|^import\|^from\|^factory =\|^sdlc =" tests/test_factory_decisions.py
Exit: 0
Output:
    9:from __future__ import annotations
    11:import json
    12:import re
    13:from pathlib import Path
    15:import pytest
    16:from factory_helpers import (
    241:def _ledger_text(root: Path) -> str:
    648:def _decision(root: Path, *lines: str, head: str = "DECISION: ESCALATE") -> None:
    1031:def _answer(root: Path, ident: str, answer: str) -> None:
    1973:GATE_REASON = "- ESCALATED: gate: tests/test_nothing_local.py fails on the behaviour record\n"
    1974:LOOK_REASON = "- ESCALATED: look: the drafts page reads oddly at phone width\n"
    1977:def _escalated_for(tmp_path: Path, capsys, *reasons: str) -> Path:
    2488:NAMED_NIT = "2026-12-10-1"
    2768:def _decision_in(tmp_path: Path, monkeypatch, text: str | None) -> tuple[Path, list]:

### Call 13

Command:
    sed -n 16,60p tests/test_factory_decisions.py; sed -n 641,660p tests/test_factory_decisions.py; sed -n 1028,1045p tests/test_factory_decisions.py; sed -n 1975,1988p tests/test_factory_decisions.py
Exit: 0
Output:
    def test_ask_says_rebuild_when_an_answer_overturns_a_default(tmp_path, capsys) -> None:
        """137 R14: with a line open, `decide`; once all are answered, an answer that isn't the kept
        default means a rebuild, by `build` for an ESCALATE and, 456 R3, for a READY too."""
        root = _weighed(tmp_path, capsys)
        _answer(root, "D1", factory.KEPT_ANSWER)


    def _escalated_for(tmp_path: Path, capsys, *reasons: str) -> Path:
        """A change at `test` the approver escalated for `reasons`, round 1 built and reviewed, its
        ledger filed by `decisions`."""
        root = _change(tmp_path, stage="test")
        _round(root, 1)
        _decision(root, *reasons)
        _run(capsys, factory.cmd_decisions, root, "008")
        return root


    def test_escalation_reasons_read_the_current_decision_alone(tmp_path) -> None:
        """145 R2: each `gate` and `look` line in order; an unknown word is a look; a `D<n>` line is

### Call 14

Command:
    cat plugins/factory/prompts/mend.md | head -60; grep -n "def prompt_part" -A15 plugins/factory/scripts/factory.py | head -30; grep -n "PERSON_RE =\|BEFORE_BUILD_RE =" plugins/factory/scripts/factory.py
Exit: 0
Output:
    The script couldn't read your answers: ${problems}. Reply again, the whole reply, answering each change exactly once as plain text with no emphasis, `- KEPT: <role>: C<n>: <why>` or `- DROPPED: <role>: C<n>: <the change> — <why>`.
    9625:def prompt_part(name: str, key: str, /, **values: object) -> str:
    9626-    """Part `key` of prompt file `name`, its placeholders filled with `values`, each as it is: the
    9627-    filled text is never read for placeholders. `_task()` has refused a file that doesn't match
    9628-    before any part is asked for, so a mismatch here is the script's own bug. `name` and `key`
    9629-    are positional, so a placeholder may be called either."""
    9630-    parts = _prompt_file(name)
    9631-    if isinstance(parts, str):
    9632-        raise ValueError(parts)
    9633-    if values.keys() != PROMPT_PARTS[name][key]:
    9634-        raise ValueError(f"prompts/{name}.md, part {key}: filled with {sorted(values)}")
    9635-    return Template(parts[key]).substitute({k: str(v) for k, v in values.items()})
    9636-
    9637-
    9638-# The person's words for a revised spec draft, written to `decisions.md` before the run's gate:
    9639-# the only way free text reaches an agent session, never through a shell argument.
    9640-REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    385:PERSON_RE = re.compile(r"^\s*- PERSON:\s*(?!\s*(?i:none|n/?a)\.?\s*$)(.+?)\s*$")
    389:BEFORE_BUILD_RE = re.compile(r"^`?\[\s*before\s+build\s*\]`?\s*", re.I)

### Call 15

Command:
    grep -n "\"mend\": {" -A25 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    9536-                          "change": "name this title pre rel spec", "this": "",
    9537-                          "deleted": "path side commit base kept stage moved"},
    9538-        "land-review": {"main": "round what diff", "rebased": "base why", "resolved": "round",
    9539-                        "replayed": "", "clean": ""},
    9540-        "land-arbitrate": {"main": "round diff"},
    9541-        "land-checks": {"main": "approved current changed removed"},
    9542-        "patch": {"main": "round rel", "answers": "answers", "kept": "kept",
    9543-                  "direction": "id words", "fix": "round rel"},
    9544-        "patch-review": {"main": "round base paths"},
    9545-        "autopilot": {"wave": "brief", "intent": "brief seed template"},
    9546-    }.items()
    9547-}  # fmt: skip
    9548-# The files each task's prompt reads beyond `common`: a mend reads a review's opening, a landing's
    9549-# mend the landing review's.
    9550-TASK_PROMPTS = {
    9551-    "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
    9552-    "reask": ("reask", "mend", "review", "approve", "arbitrate"),
    9553-    "land-reask": ("mend", "land-review", "land-arbitrate"),
    9554-    "patch": ("patch",), "patch-fix": ("patch",), "patch-review": ("patch-review",),
    9555-    "patch-mend": ("mend", "patch-review"),

### Call 16

Command:
    sed -n 395,405p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # An answer may open with its change's id, `C<n>`, as the arbitrate prompt numbers them
    # (`asked_changes()`), then say the change in its own words.
    ID_RE = re.compile(r"^C(\d+):\s*(.*)$")
    # What an approver must write when the rounds ran out with changes still kept.
    RECONSIDER = "## Reconsider the approach"
    # The text that opens the look line a `RECONSIDER` section is filed as (`reconsider_look()`).
    RECONSIDER_LOOK = "reconsider the approach"
    # An escalated change sent back to the factory: its `decision.md` kept as `decision-<n>.md`, and
    # `build/round-<R>.restart.md`, written by `restart` beside the gate files, marking round R as the
    # new run's first. Its first line names the archive; `WORDS:` the person's own words, when they gave
    # any, as a ticked `R<k> (person, restart)` line in `decisions.md`, which the ledger reads past.

### Call 17

Command:
    grep -n "pending" plugins/factory/scripts/run_state.py plugins/factory/scripts/holding.py plugins/factory/scripts/autopilot.py | head -20; grep -n "pending" plugins/factory/skills/build/*.md | head -20
Exit: 0
Output:
    plugins/factory/scripts/run_state.py:223:    out["pending"] = [d["id"] for d in ledger if d["kind"] == "blocking" and d["open"]]
    plugins/factory/scripts/run_state.py:360:    elif out["pending"]:
    plugins/factory/scripts/autopilot.py:781:        return {**out, **answer_calls(main, name, tree, num, reading.get("pending") or [], True)}
    178:hold's `RELEASED:` line, spending its yes (below). Reading a change whose hold only still waits
    861:   - **`decide`**: a blocking decision is waiting (`pending`). Ask the person with
    862:     `AskUserQuestion`, one question per pending decision (up to four at once, all of one change:

### Call 18

Command:
    grep -n "NO_REASON\|no-reason" tests/*.py | head; grep -n "^def _verdicts\|^def _escalated\b\|^def _round\|^RECONSIDERED" -A12 tests/factory_helpers.py | head -60
Exit: 0
Output:
    333:RECONSIDERED = (
    334-    "DECISION: ESCALATE\n\nThe export kept failing review.\n\n"
    335-    "## Reconsider the approach\n\nSplit the writer from the format.\nThen build the CSV first.\n\n"
    336-    "## Notes\n\nNothing else.\n"
    337-)
    338-
    339-
    340:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    341-    """A run whose rounds ran out with a change kept every round, escalated by the approver."""
    342-    for n in range(1, rounds + 1):
    343-        _round(root, n, code="CHANGES")
    344-        _verified(root, n, kept=[f"code: code fix {n}"])
    345-    folder = root / ".sdlc" / "work" / NAME
    346-    (folder / "decision.md").write_text(decision, encoding="utf-8")
    347-    return folder
    348-
    349-
    350-def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    351-    return _run(capsys, factory.cmd_restart, root, "008", words)
    352-

### Call 19

Command:
    sed -n 2055,2110p tests/test_factory_loop.py; sed -n 270,295p tests/test_prompts.py
Exit: 0
Output:
        return c.task(state, "mend", "approver")


    def _mend_reason(c: Case) -> str:
        """246 R12: an ESCALATE with no reason the script reads is asked again for its reasons."""
        state = _reviewed(1, next="stop", problems=[factory.NO_REASON], mend=["approver"])
        return c.task(state, "mend", "approver")


    def _mend(c: Case, role: str) -> str:
        problems = ["reviews/round-1/verified.md: C2 answered twice", "build/round-1.md: no evidence",
                    "reviews/round-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
        c.preamble = role == "code"
        state = _reviewed(1, next="stop", problems=problems, mend=[role])
        return c.task(state, "mend", role)


    def _mend_unanswered(c: Case, role: str) -> str:
        """301: a reply holding no answer line at all, the reviewer's verdict or the approver's
        decision run on after prose, is asked again for one, told which the script found."""

### Call 20

Command:
    grep -n "MEND_MARKERS" plugins/factory/scripts/*.py | head; grep -n "def _task_prompt" plugins/factory/scripts/factory.py; sed -n 2250,2280p tests/test_factory_agent.py
Exit: 0
Output:
                "So:\n\nDECISION: ESCALATE\nDECISION: READY\n", "utf-8", newline="\n"
            )
            return "approver", [factory.read_decision(folder)[1]]
        if cause == "uncarried-default":
            return "approver", [factory.run_state.uncarried_text("D1", "no CONFIRM line names it")]
        if cause == "no-reason":
            (folder / "decision.md").write_text(
                "DECISION: ESCALATE\n\nIt's hard.\n", "utf-8", newline="\n"
            )
            return "approver", factory.run_state.unreasoned(folder, [], "ESCALATE")
        assert cause == "arbiter-answers", cause
        path = folder / "reviews" / "round-1" / "verified.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("- **KEPT:** code: C1: code fix 1\n", encoding="utf-8", newline="\n")
        reviews = {"code": {"verdict": "CHANGES", "changes": ["code fix 1"]}}
        return "arbiter", factory.read_verified(path, 1, reviews)[1]


    @pytest.mark.portable
    @pytest.mark.parametrize("cause", [c for c in factory.MEND_CAUSE_NAMES if c != "other"])

### Call 21

Command:
    sed -n 11270,11295p plugins/factory/scripts/factory.py; sed -n 10926,10945p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _task_prompt(
        root: Path,
        folder: Path,
        state: dict,
        task: str,
        role: str,
        decided: str | None,
        revise: str | None = None,
        recheck: bool = False,
    ) -> tuple[str, Path | None, bool] | str:
        rel = folder.relative_to(root).as_posix()
        head = prompt_part("common", "head", rel=rel, root=root) + " "
        step = TASK_STEP.get(task)
        if step and state["next"] != step:
            return f"verdicts says {state['next']!r}, not {step!r}"
        rnd = state["round"]
        reviews_dir = folder / "reviews" / f"round-{rnd}"
        if task in LAND_TASKS:
            return _land_task(root, folder, task, role)
        if task in PATCH_TASKS:

### Call 22

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "shown_lines_read or shown_notes_alone or look_risk_reads or without_its_risk" 2>&1 | tail -40
Exit: 0
Output:
    >       assert sdlc.factory_records.reasons(lines) == reasons
    E       AssertionError: assert [{'kind': 'lo... test fails'}] == [{'kind': 'lo... test fails'}]
    E
    E         At index 0 diff: {'kind': 'look', 'text': 'the copy'} != {'kind': 'look', 'text': 'the copy', 'risk': None}
    E         Use -v to get more diff

    tests/test_factory_decisions.py:2343: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_shown_lines_read_in_every_shape[DECISION: READY]
    FAILED tests/test_factory_decisions.py::test_shown_lines_read_in_every_shape[DECISION: ESCALATE]
    FAILED tests/test_factory_decisions.py::test_a_look_risk_reads_in_every_shape[mixed-case]
    FAILED tests/test_factory_decisions.py::test_a_look_risk_reads_in_every_shape[wrapped]
    FAILED tests/test_factory_decisions.py::test_a_look_risk_reads_in_every_shape[after-bullet]
    FAILED tests/test_factory_decisions.py::test_a_look_risk_reads_in_every_shape[joined]
    FAILED tests/test_factory_decisions.py::test_a_look_risk_reads_in_every_shape[blank-line]
    FAILED tests/test_factory_decisions.py::test_a_look_risk_reads_in_every_shape[bad-word]
    FAILED tests/test_factory_decisions.py::test_a_look_risk_reads_in_every_shape[not-under]
    FAILED tests/test_factory_decisions.py::test_a_look_risk_reads_in_every_shape[no-colon]
    FAILED tests/test_factory_decisions.py::test_a_look_risk_reads_in_every_shape[none]
    11 failed, 2 passed, 173 deselected in 2.57s

### Call 23

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "shown_lines_read" 2>&1 | grep -E "^E " | head -20
Exit: 0
Output:
    E       AssertionError: assert ['the copy on...t reads flat'] == ['the copy on...nge may take']
    E
    E         At index 0 diff: 'the copy on the drafts page — it reads flat SHOWN: where the reading comes from — the log, not the board' != 'the copy on the drafts page — it reads flat'
    E         Left contains one more item: 'the copy on the drafts page — it reads flat'
    E         Use -v to get more diff
    E       AssertionError: assert ['the copy on...t reads flat'] == ['the copy on...nge may take']
    E
    E         At index 0 diff: 'the copy on the drafts page — it reads flat SHOWN: where the reading comes from — the log, not the board' != 'the copy on the drafts page — it reads flat'
    E         Left contains one more item: 'the copy on the drafts page — it reads flat'
    E         Use -v to get more diff

### Call 24

Command:
    grep -n "def question_lines\|def newest_round\|def _text_or_empty\|def card_reading\|def open_ledger\|def specifying" scripts/factory_records.py; sed -n 1025,1060p scripts/factory_records.py; sed -n 1160,1190p scripts/factory_records.py
Exit: 0
Output:
            garbled = garbled or not m and line.startswith(OPEN_BOX)
            # A look line is the approver's reason, read with the decision (`reading()`); a finding
            # asks nothing (378 R7), and `reading()` gives it.
            if m and m.group(4) in ("look", "finding"):
                continue
            ledger_lines += bool(m) and SETTLED not in line
            if m and m.group(1) == " ":
                item = {"id": m.group(2), "by": m.group(3), "text": m.group(5)}
                (pending if m.group(4) == "blocking" else assumed).append(item)
        if garbled:
            problems.append(GARBLED_LEDGER)
        # The approver's `gate` and `look` reasons, the look lines still open and whether it still
        # asks to reconsider the approach, as `status` reads them: `reading()` itself, so the card
        # and `status` can't say two things.
        read = reading(folder, ledger)
        return {
            "rounds": rounds, "built": built, "decision": decision, "pending": pending,
            "assumed": assumed, "cost": cost(folder), "reconsider": read["reconsider"],
            "ledger_lines": ledger_lines, "reasons": read["reasons"], "looks": read["looks"],
            "accept": accept_verdict(folder), "specifying": read["specifying"],

### Call 25

Command:
    sed -n 1240,1265p scripts/factory_records.py
Exit: 0
Output:
        )
        decision = None
        path = folder / DECISION_FILE
        if path.is_file():
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
            answer = opening(lines, DECISION_RE)
            m = answer[1] if answer else None
            decision = m.group(1) if m else None
            if not m:
                problems.append(NO_DECISION)
        pending, assumed, ledger_lines, garbled = [], [], 0, False
        for line in _text_or_empty(folder / LEDGER_FILE).splitlines():
            m = LEDGER_RE.match(line)
            garbled = garbled or not m and line.startswith(OPEN_BOX)
            # A look line, or the reconsider line (465 R9), is the approver's reason, read with the
            # decision (`reading()`, which gives the reconsider line while current); a finding asks
            # nothing (378 R7), and `reading()` gives it.
            if m and (m.group(4) == "finding" or approver_line(m.group(3), m.group(4))):
                continue
            ledger_lines += bool(m) and SETTLED not in line

### Call 26

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "shown_lines_read or shown_notes_alone or look_risk_reads or without_its_risk" 2>&1 | tail -5
Exit: 0
Output:
    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_shown_lines_read_in_every_shape[DECISION: READY]
    1 failed, 12 passed, 173 deselected in 1.88s

### Call 27

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py tests/test_factory_loop.py 2>&1 | tail -25
Exit: 0
Output:
    >       assert out["next"] == "done" and factory.NO_REASON not in out["problems"], out
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'PASS', 'chan...changes': [], 'preexisting': [], 'nits': []}}, 'complete': True, ...}], 'decision': 'ESCALATE',
    E       assert ('stop' == 'done'
    E
    E         - done
    E         + stop)

    tests/test_factory_loop.py:2098: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_ledger_without_alternatives_reads_as_before
    FAILED tests/test_factory_decisions.py::test_escalation_reasons_read_the_current_decision_alone
    FAILED tests/test_factory_decisions.py::test_a_backticked_look_line_is_a_reason[whole-line]
    FAILED tests/test_factory_decisions.py::test_a_backticked_look_line_is_a_reason[after-bullet]
    FAILED tests/test_factory_decisions.py::test_an_answered_reconsider_note_leaves_needs_you
    FAILED tests/test_factory_decisions.py::test_a_reconsider_note_is_never_filed_from_an_archive
    FAILED tests/test_factory_loop.py::test_a_build_after_the_decision_stops_the_run[build-ESCALATE]
    FAILED tests/test_factory_loop.py::test_a_build_after_the_decision_stops_the_run[test-ESCALATE]
    FAILED tests/test_factory_loop.py::test_an_escalate_with_one_look_reason_is_done[look]
    FAILED tests/test_factory_loop.py::test_an_escalate_with_one_look_reason_is_done[backticked-look]
    10 failed, 361 passed in 72.80s (0:01:12)

### Call 28

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py tests/test_factory_loop.py -k "without_alternatives_reads or build_after_the_decision_stops" 2>&1 | grep -E "^E |^tests.*Error" | head -20; grep -n "def test_a_build_after_the_decision_stops_the_run" -B12 tests/test_factory_loop.py | head -30
Exit: 0
Output:
    E         At index 0 diff: {'id': 'D1', 'source': 'builder round 1', 'kind': 'default', 'text': 'Page at 50.', 'decided': False, 'open': True, 'answer': None, 'current': True, 'decided_by': None, 'superseded_by': None, 'settled': None, 'opt
    E         Use -v to get more diff
    tests/test_factory_decisions.py:271: AssertionError
    E       AssertionError: assert 'stop' in ('handback', 'done')
    tests/test_factory_loop.py:313: AssertionError
    E       AssertionError: assert 'stop' in ('handback', 'done')
    tests/test_factory_loop.py:313: AssertionError
    293-
    294-
    295-def _late_build_stop(out: dict, n: int) -> None:
    296-    """The reading of a builder report written after `decision.md` (406 R5)."""
    297-    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    298-    [late] = [p for p in out["problems"] if f"build/round-{n}.md" in p]
    299-    assert "after decision.md" in late and "no gate or reviewer" in late, late
    300-    assert "/sdlc:ship 008" in late, late
    301-
    302-
    303-@pytest.mark.parametrize("decision", ["READY", "ESCALATE"])
    304-@pytest.mark.parametrize("stage", ["build", "test"])
    305:def test_a_build_after_the_decision_stops_the_run(tmp_path, capsys, stage, decision) -> None:

### Call 29

Command:
    sed -n 305,315p tests/test_factory_loop.py; sed -n 255,275p tests/test_factory_decisions.py
Exit: 0
Output:
            {"option": "100", "notes": "fewer pages; a slower first paint"},
        ]
        assert d1["why"] == "the spec's list view shows 50"


    def test_a_ledger_without_alternatives_reads_as_before(tmp_path) -> None:
        """137 R2: a ledger written before alternatives existed gives the same records, plus the new
        fields, empty."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50.\n"
            "- [x] D2 (code round 1, blocking): Keep 30 days? → decided: 30 days\n",
            encoding="utf-8",
        )
        assert factory.read_ledger(folder) == [
            {"id": "D1", "source": "builder round 1", "kind": "default", "text": "Page at 50.",
             "decided": False, "open": True, "answer": None, "superseded_by": None,
             "settled": None, "options": [], "why": None, "current": True, "decided_by": None,
             "version": None},

### Call 30

Command:
    sed -n 276,285p tests/test_factory_decisions.py; grep -n "^DECIDED = \|^DECIDED\b" -A6 tests/test_factory_loop.py tests/factory_helpers.py | head -12
Exit: 0
Output:
            {"id": "D2", "source": "code round 1", "kind": "blocking", "text": "Keep 30 days?",
             "decided": True, "open": False, "answer": "30 days", "superseded_by": None,
             "settled": None, "options": [], "why": None, "current": True, "decided_by": "person",
             "version": None},
        ]  # fmt: skip


    REWORDED = (
        "- DECISION: [default] I reworded more than R7 and R9 list:\n"
        '  - "gate" meaning a yes became approval;\n'
    tests/test_factory_loop.py:289:DECIDED = {
    tests/test_factory_loop.py-290-    "READY": "DECISION: READY\n\nAll pass.\n",
    tests/test_factory_loop.py-291-    "ESCALATE": "DECISION: ESCALATE\n\nWhy.\n\n- ESCALATED: look: the drawer reads oddly\n",
    tests/test_factory_loop.py-292-}
    tests/test_factory_loop.py-293-
    tests/test_factory_loop.py-294-
    tests/test_factory_loop.py-295-def _late_build_stop(out: dict, n: int) -> None:

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_loop.py")
    t = p.read_text()
    t = t.replace('''    "ESCALATE": "DECISION: ESCALATE\\n\\nWhy.\\n\\n- ESCALATED: look: the drawer reads oddly\\n",
    }''', '''    "ESCALATE": (
            "DECISION: ESCALATE\\n\\nWhy.\\n\\n- ESCALATED: look: the drawer reads oddly\\n"
            "  - RISK: low: a phone user squints\\n"
        ),
    }''', 1)
    t = t.replace('''        "- ESCALATED: look: the drafts page reads oddly at 390px\\n",
            "`- ESCALATED: look: the drafts page reads oddly at 390px`\\n",
            "## Reconsider the approach\\n\\nSplit it.\\n",''', '''        "- ESCALATED: look: the drafts page reads oddly at 390px\\n  - RISK: low: it squints\\n",
            "`- ESCALATED: look: the drafts page reads oddly at 390px`\\n  `- RISK: low: it squints`\\n",
            "## Reconsider the approach\\n\\nSplit it.\\n",''', 1)
    t = t.replace('''    """246 R12: one readable look reason, or a `## Reconsider the approach` section alone, is a
        reason: the run is done, never stopped for `NO_REASON`."""''', '''    """246 R12: one readable look reason (with its risk, 465 R5), or a `## Reconsider the approach`
        section alone, is a reason: the run is done, never stopped for `NO_REASON`."""''', 1)
    p.write_text(t)
    p = Path("tests/test_factory_decisions.py")
    t = p.read_text()
    old = '''         "version": None},
        ]  # fmt: skip


    REWORDED = ('''
    assert t.count('"version": None},') >= 2
    t = t.replace('''         "settled": None, "options": [], "why": None, "current": True, "decided_by": None,
             "version": None},''', '''         "settled": None, "options": [], "why": None, "current": True, "decided_by": None,
             "version": None, "risk": None},''', 1)
    t = t.replace('''         "settled": None, "options": [], "why": None, "current": True, "decided_by": "person",
             "version": None},''', '''         "settled": None, "options": [], "why": None, "current": True, "decided_by": "person",
             "version": None, "risk": None},''', 1)
    t = t.replace('''        {"kind": "look", "text": "taste: the copy is flat"},
            {"kind": "look", "text": "the drafts page reads oddly at phone width"},
        ]''', '''        {"kind": "look", "text": "taste: the copy is flat", "risk": None},
            {"kind": "look", "text": "the drafts page reads oddly at phone width", "risk": None},
        ]''', 1)
    t = t.replace('''    assert factory.escalation_reasons(folder) == [{"kind": "look", "text": text}]''', '''    assert factory.escalation_reasons(folder) == [{"kind": "look", "text": text, "risk": None}]''', 1)
    p.write_text(t)
    EOF
    grep -n "1.5.R\|test_the_reconsider_look_is\|\"look\", \"text\"" tests/test_factory_decisions.py | head
Exit: 0
Output:
    107:    """105 R5: a later default naming the one it replaces ticks that line, and only that line, as
    170:    """105 R6: the new default is added, unmarked and listed with why; no line is marked."""
    194:    """105 R7: only the default that replaced it is assumed; the landing sees no open decision once
    1988:    """145 R2: each `gate` and `look` line in order; an unknown word is a look; a `D<n>` line is
    2004:        {"kind": "look", "text": "taste: the copy is flat", "risk": None},
    2005:        {"kind": "look", "text": "the drafts page reads oddly at phone width", "risk": None},
    2029:    assert factory.escalation_reasons(folder) == [{"kind": "look", "text": text, "risk": None}]
    2064:    """145 R3: a look reason becomes one `look` line, sourced by the newest round; a gate reason
    2077:    """145 R3, R6: after a restart, the new decision's reason is a new line even with the same
    2095:    """145 R4: a look line is never pending, assumed or garbled, on the factory's, status's and

### Call 32

Command:
    grep -n "def is_reconsider" -A5 plugins/factory/scripts/factory.py
Exit: 0
Output:
    3596:def is_reconsider(source: str, kind: str) -> bool:
    3597-    """Whether a ledger line is the one a `## Reconsider the approach` section is filed as (465
    3598-    R9): a blocking line an approver's round filed, the only blocking line one ever files."""
    3599-    return kind == "blocking" and bool(LOOK_SOURCE_RE.match(source))
    3600-
    3601-

### Call 33

Command:
    sed -n 1233,1275p scripts/board.py; grep -n "reconsider" scripts/board.py scripts/sdlc.py | head -20
Exit: 0
Output:
            # A change held until what it waits on lands (291): the wait, then the factory's build.
            return step
        if stage == "plan" and tier == 2 and entry.get("upgraded"):
            # A run upgraded to Tier 2 (401): its spec-writer drafts the spec, asked in its build.
            return (
                "its factory run drafts the spec: follow it in the session running "
                f"/sdlc-factory:build {entry['id']} (rerun it if that session ended)"
            )
        if stage == "plan":
            return "/sdlc:spec" if tier == 2 else "plan mode, then build it"
        if stage == "design":
            return "plan mode, then build it"
        if stage == "build":
            return "build it, then /sdlc:ship"
        return "/sdlc:ship"

    scripts/sdlc.py:7592:    `now` (a park and the caller's clock, as stamps), `land_stop`, `decision`, `reconsider`,
    scripts/sdlc.py:7652:        if rec.get("reconsider"):
    scripts/sdlc.py:7653:            needs.append("reconsider the approach")
    scripts/sdlc.py:7655:            # The person chose to reconsider the approach (465 R9): a restart, never a patch.

### Call 34

Command:
    grep -n "\"looks\"\|'looks'\|\[\"reconsider\"\]\|reconsider=" scripts/sdlc.py scripts/board.py | head
Exit: 0
Output:
    scripts/sdlc.py:7658:        needs += [f"decide {d['id']}" for d in rec.get("looks") or []]

### Call 35

Command:
    grep -n "factory_records.reading(\|card_reading(" scripts/sdlc.py scripts/board.py | head; 
Exit: 0
Output:
    scripts/sdlc.py:14166:            factory_records.reading(folder, ledger)
    scripts/board.py:538:        entry.update(sdlc.factory_records.card_reading(folder, problems, ledger))

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    t = p.read_text()
    start = t.index("def test_an_answered_reconsider_note_leaves_needs_you")
    end = t.index("@pytest.mark.parametrize(\n    (\"section\", \"look\"),")
    new = '''RECONSIDER_FILED = (
        f"- [ ] D1 (approver round 1, blocking): {RECONSIDER_LOOK}\\n"
        "  - OPTION: restart — the decision kept, the run started again from the spec on another "
        "approach; every round is run again\\n"
        "  - OPTION: keep as built — the build stands as it is; the approach is never reconsidered\\n"
        "  - WHY: the approver's `## Reconsider the approach` section in decision.md says why\\n"
    )


    def test_reconsider_is_filed_as_a_restart_choice(tmp_path, capsys) -> None:
        """465 R9: a `## Reconsider the approach` section is filed as a blocking line, its options
        `restart` then `keep as built`, never a look, and never a question the running build stops
        for; while open it is `decide D1`; answered with a restart, `ask` says restart, `needs_of()`
        names the build and no patch round is offered; answered `keep as built`, nothing more."""
        root = _escalated_for(tmp_path, capsys, RECONSIDER_NOTE)
        folder = root / ".sdlc" / "work" / NAME
        assert _ledger_text(root) == f"# Decisions\\n\\n{RECONSIDER_FILED}"
        assert _run(capsys, factory.cmd_decisions, root, "008")[1]["pending"] == []
        assert _verdicts(root, capsys)["pending"] == [], "the loop never stops for it"
        out = _run(capsys, factory.cmd_ask, root, "008", None)[1]
        assert [(i["id"], i["kind"], i["reply"], i["question"]) for i in out["items"]] == [
            ("D1", "blocking", "decision.md", RECONSIDER_LOOK)
        ], out
        assert [o["option"] for o in out["items"][0]["options"]] == ["restart", "keep as built"]
        rec = {"stage": "test", "id": "008", "problems": [], **sdlc.factory_records.reading(folder)}
        rec["needs"] = sdlc.needs_of(rec)
        assert rec["needs"] == ["decide D1", "reconsider the approach"]
        assert sdlc.decide_step(rec) == "/sdlc-factory:decide 008" and not sdlc.answered(rec)
        # A patch round never stands in for a restart, however the build is answered.
        _answer(root, "D1", "restart")
        path = folder / "decisions.md"
        path.write_text(path.read_text(encoding="utf-8")
                        + "- [x] D2 (code round 1, default): page at 50 → decided: 100\\n",
                        encoding="utf-8")  # fmt: skip
        out = _run(capsys, factory.cmd_ask, root, "008", "D1")[1]
        assert (out["next"], out["then"]) == ("restart", "/sdlc-factory:build 008"), out
        assert "D1" not in [u["id"] for u in out["unbuilt"]], "a restart is never an unbuilt answer"
        assert "D1" not in [u["id"] for u in sdlc.factory_records.unbuilt(folder)]
        rec = {"stage": "test", "id": "008", "problems": [], **sdlc.factory_records.reading(folder)}
        rec["needs"] = sdlc.needs_of(rec)
        assert "restart it: /sdlc-factory:build 008" in rec["needs"], rec["needs"]
        assert not sdlc.answered(rec)
        assert factory.patch_offer(root, folder, "test") == (None, None)
        path.write_text(path.read_text(encoding="utf-8").replace("→ decided: restart",
                                                                 "→ decided: keep as built"),
                        encoding="utf-8")  # fmt: skip
        rec = {"stage": "test", "id": "008", "problems": [], **sdlc.factory_records.reading(folder)}
        assert not any(n.startswith(("restart", "reconsider")) for n in sdlc.needs_of(rec))
        out = _run(capsys, factory.cmd_ask, root, "008", "D1")[1]
        assert out["next"] == "rebuild", "kept as built, the other answer is a patch round's"
        offer, _ = factory.patch_offer(root, folder, "test")
        assert offer is not None and [a["id"] for a in offer["answers"]] == ["D2"], offer


    def test_an_old_reconsider_line_is_history_after_a_restart(tmp_path, capsys) -> None:
        """465 R9: a restart archives the decision; the reconsider line it filed is history, never
        pending, never open to ship, never unbuilt; the new decision's section is filed again for its
        own round."""
        root = _escalated_for(tmp_path, capsys, RECONSIDER_NOTE)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").rename(folder / "decision-1.md")
        assert factory.escalation_reasons(folder) == []
        assert [(d["id"], d["open"], d["current"]) for d in factory.read_ledger(folder)] == [
            ("D1", False, False)
        ]
        reading = sdlc.factory_records.reading(folder)
        assert (reading["reconsider"], reading["pending"], reading["restart"]) == (False, [], False)
        assert sdlc.factory_records.open_ledger(folder)["blocking"] == []
        _round(root, 2)
        _decision(root, RECONSIDER_NOTE)
        assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == ["D2"]
        assert [d["id"] for d in sdlc.factory_records.reading(folder)["pending"]] == ["D2"]
        assert [d["id"] for d in sdlc.factory_records.open_ledger(folder)["blocking"]] == ["D2"]


    '''
    t = t[:start] + new + t[end:]
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "reconsider or look" 2>&1 | tail -25
Exit: 0
Output:
            whether it is cleared; with `--answered`, a look never means rebuild, and an uncleared gate
            reason alone means `gate`."""
            root = _escalated_for(tmp_path, capsys, GATE_REASON, LOOK_REASON)
            code, out = _run(capsys, factory.cmd_ask, root, "008", None)
            assert code == 0, out
    >       assert out["items"] == [{
                "id": "D1", "kind": "look", "source": "approver round 1", "reply": "decision.md",
                "question": "the drafts page reads oddly at phone width", "options": [], "why": None,
                "escalated": None, "confirm": None,
            }]  # fmt: skip
    E       AssertionError: assert [{'id': 'D1',...ion.md', ...}] == [{'id': 'D1',...ion.md', ...}]
    E
    E         At index 0 diff: {'id': 'D1', 'kind': 'look', 'source': 'approver round 1', 'reply': 'decision.md', 'question': 'the drafts page reads oddly at phone width', 'options': [], 'why': None, 'escalated': None, 'confirm': None, 'risk':
    E
    E         ...Full output truncated (2 lines hidden), use '-vv' to show

    tests/test_factory_decisions.py:2150: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_ask_lists_look_items_and_the_gate
    1 failed, 24 passed, 161 deselected in 3.53s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    t = p.read_text()
    old = '''        "question": "the drafts page reads oddly at phone width", "options": [], "why": None,
            "escalated": None, "confirm": None,
        }]  # fmt: skip
        assert out["gate"] == {'''
    new = '''        "question": "the drafts page reads oddly at phone width", "options": [], "why": None,
            "escalated": None, "confirm": None, "risk": None, "choices": factory.LOOK_CHOICES,
        }]  # fmt: skip
        assert out["gate"] == {'''
    assert old in t
    t = t.replace(old, new, 1)
    anchor = "def test_ask_says_ship_once_a_look_is_seen_and_no_gate_is_owed"
    add = '''def test_ask_gives_each_look_its_risk_and_choices(tmp_path, capsys) -> None:
        """465 R6: each open look item carries its risk (null for a look filed before risk lines) and
        three fixed choices, each with what it records; `seen` is offered no more."""
        root = _escalated_for(tmp_path, capsys, RISKY_LOOK, "- ESCALATED: look: an old look\\n")
        path = root / ".sdlc" / "work" / NAME / "decisions.md"
        assert path.read_text(encoding="utf-8").count("  - RISK:") == 1
        out = _run(capsys, factory.cmd_ask, root, "008", None)[1]
        assert [(i["id"], i["risk"]) for i in out["items"]] == [
            ("D1", {"severity": "medium", "breaks": "a phone user can't read the drafts list"}),
            ("D2", None),
        ], out["items"]
        assert out["items"][0]["choices"] == [
            {"choice": "accept as built", "records": "accepted as built"},
            {"choice": "file it", "records": (
                "file as seed: <title> or file as bug: <severity>: <path>[, <path>…]: <title>"
            )},
            {"choice": "fix it", "records": "fix: <words>"},
        ]  # fmt: skip
        assert all("seen" not in str(c) for c in out["items"][0]["choices"])


    '''
    t = t.replace(anchor, add + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "ask_gives_each_look or ask_lists_look" 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 185 deselected in 0.47s

### Call 38

Command:
    grep -ln "PATCH_RECORDS\|patch_path" tests/*.py; grep -n "^def _\w*patch\w*\|^def _done\w*\|^def _vouch\w*" tests/*.py | head -20
Exit: 0
Output:
    tests/test_factory_decisions.py
    tests/test_land.py
    tests/test_modules.py
    tests/test_patch_round.py
    tests/test_train.py
    tests/test_board.py:1435:def _patched(root: Path, folder: Path, k: int = 1, report: str = BUILT_ALL) -> None:
    tests/test_board.py:6014:def _vouch(repo: Path, folder: Path, rel: str, text: str) -> None:
    tests/test_patch_round.py:49:def _patch(root: Path, capsys, words: str | None = None) -> tuple[int, dict]:
    tests/test_prompts.py:390:def _patch(c: Case, task: str, role: str, problems: tuple = ()) -> str:
    tests/test_retro.py:7683:def _patches(root: Path, days: tuple[str, ...], files: tuple[str, ...]) -> list[str]:
    tests/test_train.py:4365:def _patched(tree: Path, capsys, fixed: str, text: str = "said more\n") -> None:

### Call 39

Command:
    sed -n 1420,1460p tests/test_board.py; grep -n "unbuilt" tests/test_modules.py | head
Exit: 0
Output:
        _escalated(repo, "023-esc-back", "build")
        stopped = _worktree(repo, "024-stop-shipped", 1, "shipped", commit=["src/c.py"], factory=True)
        _write(stopped / factory.STOPPED, factory.stop_text("024", "rerun", STOP_PROBLEMS))
        pending = _worktree(repo, "025-pend-shipped", 1, "shipped", commit=["src/d.py"], factory=True)
        _write(pending / "decisions.md", "- [ ] D1 (code round 1, blocking): purge after 30 days?\n")
        at_test = _worktree(repo, "027-pend-test", 1, "test", commit=["src/f.py"], factory=True)
        _write(at_test / "decisions.md", "- [ ] D1 (code round 1, blocking): purge after 30 days?\n")
        answered = _escalated(repo, "028-esc-answered", "test", commit=["src/g.py"])
        _write(answered / "decisions.md", TICKED)
        cards = _cards(repo)
    2550:def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:
    2551:    """456 R4: `factory_records.unbuilt()` reads the R1, R2 and R28 fixtures as `factory.py`'s
    2552:    `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record or
    2559:    records = _load("factory_records_unbuilt_pin", RECORDS_PY)
    2560:    root, folder = decisions._unbuilt_fixture(tmp_path / "r1")
    2562:    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    2563:    without = {u["id"] for u in records.unbuilt(folder)}
    2565:    assert without - {u["id"] for u in factory.unbuilt_answers(root, folder)} == {"D6", "D9", "D18"}
    2570:    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    2571:    assert records.unbuilt(folder) == factory.unbuilt_answers(root, folder)

### Call 40

Command:
    sed -n 2540,2600p tests/test_modules.py; grep -n "def _vouch" -A15 tests/test_board.py | head -20; grep -n "def _unbuilt_fixture\|def _records_vouch\|RECORDS_LEDGER\|def _vouch" tests/test_factory_decisions.py tests/factory_helpers.py | head
Exit: 0
Output:
        for text in cases:
            assert list(records.unfenced_lines(text)) == list(factory.unfenced_lines(text)), text
    6014:def _vouch(repo: Path, folder: Path, rel: str, text: str) -> None:
    6015-    """Record `rel` written in change `folder`, vouched in the records ledger as the script does."""
    6016-    records = sdlc.factory_records
    6017-    _write(folder / rel, text)
    6018-    with (repo / ".git" / records.RECORDS_LEDGER).open("a", encoding="utf-8", newline="\n") as f:
    6019-        f.write(records.ledger_line(folder.name, rel, text))
    6020-
    6021-
    6022-def _unbuilt_ready(repo: Path, name: str) -> Path:
    6023-    """A READY at `test` whose reviewer's default the person answered otherwise at decide."""
    6024-    folder = _worktree(repo, name, 2, "test", commit=["src/ready.py"], factory=True)
    6025-    _write(folder / "build" / "round-1.md", "Built.\n\n## Evidence\n\n$ ./check.sh\nexit: 0\n")
    6026-    _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    6027-    _write(folder / "decision.md", "DECISION: READY\n\nIt does what the spec says.\n")
    6028-    _write(folder / "decisions.md", "# Decisions\n\n"
    6029-           "- [x] D1 (code round 1, default): page at 50 → decided: 100\n")  # fmt: skip
    tests/test_factory_decisions.py:842:    ledger = factory._slot_dir(root) / factory.RECORDS_LEDGER
    tests/test_factory_decisions.py:1167:def _unbuilt_fixture(tmp_path: Path) -> tuple[Path, Path]:

### Call 41

Command:
    grep -n "^def _vouch" -A12 plugins/factory/scripts/factory.py | head -16; sed -n 1167,1200p tests/test_factory_decisions.py
Exit: 0
Output:
            "Patched.\n- BUILT: D9: trimmed\n", encoding="utf-8", newline="\n"
        )
        for record, text in (("ask", "BASE-TREE: " + "a" * 40 + "\n"), ("done", "DONE\n")):
            path = factory.patch_path(folder, 1, record)
            factory._vouch(root, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\n")
        # R15: a round with no done record builds nothing, whatever its report says.
        factory._vouch(root, folder, factory.patch_path(folder, 2, "ask"), "BASE-TREE: " + "b" * 40)
        factory.patch_path(folder, 2, "ask").write_text("BASE-TREE: " + "b" * 40, encoding="utf-8")
        (folder / "build" / "patch-2.md").write_text("- BUILT: D17: done\n", encoding="utf-8")
        assert factory.record_directed(root, folder, 1, ["D6", "D14"])
        (folder / "build" / "round-3.directed.md").write_text("DIRECTED: D7\n", encoding="utf-8")
        # What a first `agent --task decided` leaves (456 R2): an answered record, vouched or not.
        answered = factory.answered_text(["D18"], "report")
        factory._vouch(root, folder, factory.answered_path(folder, 2), answered)
        factory.answered_path(folder, 2).write_text(answered, encoding="utf-8", newline="\n")
        factory.answered_path(folder, 3).write_text(
            factory.answered_text(["D19"], "report"), encoding="utf-8", newline="\n"
        )
        return root, folder

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    t = p.read_text()
    anchor = "# ---------------------------------------------------------------- the version a decision approved"
    add = '''LOOK_ANSWERS = {
        "D1": "fix: widen the list to the screen",
        "D2": "accepted as built",
        "D3": "file as seed: tidy the drafts copy",
        "D4": "seen",
        "D5": "checked it at 390px: it reads fine",
    }


    def _look_fix_fixture(tmp_path: Path, capsys) -> tuple[Path, Path]:
        """465 R8: an ESCALATE whose five looks are answered each way, and an older round's look,
        history, answered `fix:` too."""
        looks = [f"- ESCALATED: look: look {n}\\n  - RISK: low: a thing breaks\\n" for n in range(1, 6)]
        root = _escalated_for(tmp_path, capsys, *looks)
        folder = root / ".sdlc" / "work" / NAME
        for ident, answer in LOOK_ANSWERS.items():
            _answer(root, ident, answer)
        path = folder / "decisions.md"
        path.write_text(path.read_text(encoding="utf-8")
                        + "- [x] D6 (approver round 0, look): look 1 → decided: fix: an old one\\n",
                        encoding="utf-8")  # fmt: skip
        return root, folder


    def _patch_done(root: Path, folder: Path, k: int, report: str) -> None:
        """Patch round `k` done, its ask and done records vouched, its report `report`."""
        for record, text in (("ask", "BASE-TREE: " + "a" * 40 + "\\n"), ("done", "DONE\\n")):
            path = factory.patch_path(folder, k, record)
            factory._vouch(root, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\\n")
        factory.patch_path(folder, k, "report").write_text(report, encoding="utf-8", newline="\\n")


    def test_a_look_answered_fix_is_built_by_a_patch_round(tmp_path, capsys) -> None:
        """465 R8: a current look answered `fix:` is an answer the build doesn't follow until a done
        patch round's report says `- BUILT:` for it; accepted, filed, `seen` or other words never are,
        nor a look a restart made history. Until then `ask` says rebuild, `patch_offer()` offers the
        round on the ESCALATE, and core's reading says `build answers D1`."""
        root, folder = _look_fix_fixture(tmp_path, capsys)
        assert [(u["id"], u["why"]) for u in factory.unbuilt_answers(root, folder)] == [
            ("D1", "changed")
        ]
        out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2,D3,D4,D5")[1]
        assert (out["next"], out["then"]) == ("rebuild", "/sdlc-factory:build 008"), out
        offer, _ = factory.patch_offer(root, folder, "test")
        assert [(a["id"], a["answer"]) for a in offer["answers"]] == [("D1", LOOK_ANSWERS["D1"])]
        ledger = factory._slot_dir(root) / factory.RECORDS_LEDGER
        rec = {"stage": "test", "id": "008", "problems": [], "decision": "ESCALATE",
               **sdlc.factory_records.reading(folder, ledger)}  # fmt: skip
        assert sdlc.needs_of(rec) == ["build answers D1"], sdlc.needs_of(rec)
        _patch_done(root, folder, 1, "Patched.\\n- BUILT: D1: widened the list\\n")
        assert factory.unbuilt_answers(root, folder) == []
        assert sdlc.factory_records.unbuilt(folder, ledger) == []
        assert _run(capsys, factory.cmd_ask, root, "008", "D1")[1]["next"] == "ship"


    '''
    t = t.replace(anchor, add + anchor, 1)
    p.write_text(t)

    p = Path("tests/test_modules.py")
    t = p.read_text()
    anchor = "def test_answer_tasks_are_the_factorys() -> None:"
    add = '''def test_unbuilt_copies_agree_on_a_look_fix(tmp_path, capsys) -> None:
        """465 R8: core's `unbuilt()` reads a look answered `fix:` as `factory.py`'s
        `unbuilt_answers()` does, before and after the patch round that builds it, with the records
        ledger and without."""
        import test_factory_decisions as decisions
        from factory_helpers import factory

        records = _load("factory_records_look_fix_pin", RECORDS_PY)
        root, folder = decisions._look_fix_fixture(tmp_path, capsys)
        ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
        assert [u["id"] for u in records.unbuilt(folder)] == ["D1"]
        decisions._patch_done(root, folder, 1, "Patched.\\n- BUILT: D1: widened\\n")
        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder) == []


    '''
    t = t.replace(anchor, add + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py tests/test_modules.py -k "look_fix or look_answered_fix" 2>&1 | tail -15
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 355 deselected in 2.26s

### Call 43

Command:
    sed -n 3130,3215p tests/test_board.py; grep -n "acknowledge" tests/test_board.py tests/test_sdlc.py tests/test_metrics.py tests/test_ship_ledger.py tests/test_preflight.py tests/test_autopilot.py tests/test_land.py tests/test_factory_loop.py
Exit: 75
Output:
    465-escalate-carries-only-choices: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    start = t.index("def test_a_look_is_acknowledged_and_clears(repo) -> None:")
    end = t.index("def test_a_hand_gate_record_is_no_land_gate_sample")
    new = '''def test_an_open_look_needs_a_decision(repo) -> None:
        """465 R11 (145 R9): a look reason needs `decide D<n>`, named in `decide` as a blocking line
        is, never `acknowledge`; once the person answers it the escalation is answered."""
        folder = _escalated(repo, "041-esc-look", "test", commit=["src/look.py"])
        _write(folder / "decision.md", f"DECISION: ESCALATE\\n\\nLook at it.\\n\\n{LOOK_WHY}")
        line = "- [ ] D1 (approver round 1, look): the drafts page reads oddly at phone width\\n"
        _write(folder / "decisions.md", "# Decisions\\n\\n" + line + "  - RISK: low: it squints\\n")
        card = _cards(repo)["041-esc-look"]
        assert (card["column"], card["needs"]) == ("needs-you", ["decide D1"]), card
        assert not any(n.startswith("acknowledge") for n in card["needs"])
        assert sdlc.decide_step(card) == "/sdlc-factory:decide 041"
        assert card["next"] == (
            "/sdlc-factory:decide 041 for D1, then /sdlc:ship, or /sdlc-factory:land with the others "
            "ready"
        )
        assert card["pending"] == [] and card["assumed"] == [] and card["problems"] == []
        ticked = line.replace("[ ]", "[x]").rstrip() + " → decided: accepted as built\\n"
        _write(folder / "decisions.md", "# Decisions\\n\\n" + ticked)
        card = _cards(repo)["041-esc-look"]
        assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True), card


    def test_a_ready_with_shown_notes_is_ready(repo, monkeypatch, capsys) -> None:
        """465 R2: a READY whose decision holds `- SHOWN:` notes stays in Ready, on the board and in
        `status` alike: they ask nothing of the person until the landing."""
        folder = _escalated(repo, "042-ready-shown", "test", commit=["src/shown.py"])
        _write(folder / "decision.md", "DECISION: READY\\n\\nFine.\\n\\n"
               "- SHOWN: the copy on the drafts page — it reads flat\\n"
               "- SHOWN: a test leans on the session's settings — it may flake\\n")  # fmt: skip
        card = _cards(repo)["042-ready-shown"]
        assert (card["column"], card["needs"]) == ("ready", []), card
        assert len(card["shown"]) == 2
        rec = {"stage": "test", "id": "042", "problems": [],
               **sdlc.factory_records.reading(folder)}  # fmt: skip
        assert sdlc.needs_of(rec) == [] and sdlc.column(rec | {"needs": []}) == "ready"
        assert "042" not in _status(repo, monkeypatch, capsys)[0].split("■ Needs you")[1]


    def test_a_reconsider_look_from_before_still_clears(repo) -> None:
        """465 R9, R13: a ledger from before, its reconsider section filed as a look line and answered
        `seen`, still clears the section: no reconsider, no restart, nothing needed."""
        folder = _escalated(repo, "043-esc-old", "test", commit=["src/old.py"])
        _write(folder / "decision.md", "DECISION: ESCALATE\\n\\nWhy.\\n\\n"
               "## Reconsider the approach\\n\\nSplit it.\\n")  # fmt: skip
        line = "- [ ] D1 (approver round 1, look): reconsider the approach — Split it.\\n"
        _write(folder / "decisions.md", "# Decisions\\n\\n" + line)
        card = _cards(repo)["043-esc-old"]
        assert card["column"] == "needs-you"
        assert card["needs"] == ["reconsider the approach", "decide D1"], card["needs"]
        ticked = line.replace("[ ]", "[x]").rstrip() + " → decided: seen\\n"
        _write(folder / "decisions.md", "# Decisions\\n\\n" + ticked)
        card = _cards(repo)["043-esc-old"]
        assert (card["column"], card["needs"], card["reconsider"], card["restart"]) == (
            "ready", [], False, False
        ), card


    '''
    t = t[:start] + new + t[end:]
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "open_look_needs or shown_notes_is_ready or reconsider_look_from_before" 2>&1 | tail -15
Exit: 0
Output:
            stage = entry["stage"]
            if entry["problems"] or entry.get("needs"):
                return "needs-you"
            if entry.get("stalled"):
                return "stalled"
            if stage in ("shipped", "dropped") or entry.get("in_flight") or entry.get("shipping"):
                return "landing"
    >       if stage == "test" and entry["mode"] == "factory":
                                   ^^^^^^^^^^^^^
    E       KeyError: 'mode'

    scripts/sdlc.py:7799: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_ready_with_shown_notes_is_ready - KeyError...
    1 failed, 2 passed, 575 deselected in 2.05s

### Call 45

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "open_look_needs or shown_notes_is_ready or reconsider_look_from_before" 2>&1 | tail -3
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 575 deselected in 2.03s

### Call 46

Command:
    grep -n "SIGNAL_KINDS" plugins/factory/scripts/*.py | head; grep -n "SIGNAL_KINDS = " -A20 plugins/factory/scripts/landing.py; grep -n "change risk\|change_risk\|RISK_WEIGHTS\|signal_weight" plugins/factory/scripts/autopilot.py | head
Exit: 0
Output:
    921-    base = factory._base(root)
    922-    command = factory._base_command(root, base, "land_deploy") if base else None
    923-    return re.sub(r"^!\s*", "", command) if command else None
    924-
    925-
    926-def base_cleanup(root: Path) -> str | None:
    927-    """The base branch's `[commands] close_cleanup` (452 R8), its leading `!` dropped, `{id}` left
    928-    in, only while its `close_cleanup_runs` is TOML `true`, as `sdlc.py` keeps a non-bool as off;
    929-    None otherwise, or with no base branch or a config that won't parse. Run by `sdlc.py close` as
    930-    its last step, never by the factory: the landing only names it, never as a signal."""
    17:already detects, never a model (`review_debt()`, `change_risk()`, R24–R26).
    66:RISK_WEIGHTS = {"sensitive": 3, "impact": 3, "escalated": 3, "resolved": 2, "unbuilt": 3,
    174:    risk weights over `DEBT_WEIGHTS` and `RISK_WEIGHTS`, and what was wrong with it: a change in
    199:    base_risk = {**{k: RISK_OTHER for k in factory.landing.SIGNAL_KINDS}, **RISK_WEIGHTS}
    540:def change_risk(state: dict) -> dict:
    541:    """The run's change risk over the changes it landed (R26): for each, its signal kinds'
    579:    debt, risk = review_debt(state), change_risk(state)
    583:        why.append(f"change risk {risk['spent']} reached its limit {risk['limit']}")
    1773:        "debt": review_debt(state), "risk": change_risk(state),
    1899:        f"reaches {cfg['debt']} or change risk {cfg['risk']}, or you turn it off: it plans "

### Call 47

Command:
    grep -n "person_steps\|\"person\"\|severity_words\|def bad_bugs" plugins/factory/scripts/autopilot.py plugins/factory/scripts/landing.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:1346:        elif any(k == "person" for k, _ in pairs):
    plugins/factory/scripts/landing.py:481:def bad_bugs(undone: list[dict], words: list[str]) -> list[str]:
    plugins/factory/scripts/landing.py:502:def severity_words(worktree: Path) -> tuple[list[str] | None, str]:
    plugins/factory/scripts/landing.py:605:    (`factory.person_steps()`, never a check), its skills' cases with the cap, its undone notes,
    plugins/factory/scripts/landing.py:667:        "person": factory.person_steps(folder),
    plugins/factory/scripts/landing.py:782:        lines += listed("Person's steps", c.get("person") or [])
    plugins/factory/scripts/landing.py:913:    "person", "cases", "probe", "deploy", "commands", "nits", "held", "unread",
    plugins/factory/scripts/landing.py:1318:        words, said = severity_words(worktree)
    plugins/factory/scripts/landing.py:1369:    if n := len(parts["person"]):
    plugins/factory/scripts/landing.py:1370:        add("person", f"person's steps to run or confirm: {n}")
    plugins/factory/scripts/landing.py:1479:    if any(c.get("person") for c in batch):
    plugins/factory/scripts/landing.py:2335:        if by in ("person", "autopilot"):
    plugins/factory/scripts/landing.py:2914:    if not named or named[0].get("by") != "person" or not named[1].get("relanded"):
    plugins/factory/scripts/landing.py:3484:    if impacts and by != "person":

### Call 48

Command:
    sed -n 481,530p plugins/factory/scripts/landing.py; sed -n 1335,1355p plugins/factory/scripts/autopilot.py; sed -n 2325,2345p plugins/factory/scripts/landing.py
Exit: 0
Output:
            flags, why, plain = _ship_args(root, folder)
            if why:
                return _land_refused(root, folder, out, why, plain)
            if not _set_impact(folder / "intent.md", impact):
                return factory.emit(
                    {**out, "refusals": ["no impact to set: intent.md has no impact: line"]}, 1
                )
            # Autopilot's yes approved the run, so it disposes as the person's yes does: each undone
            # note and nit as the approver proposed it (216), recorded as its own on the commit.
            if by in ("person", "autopilot"):
                out["filed_nits"], refused = _dispose(root, folder, pre)
                if refused:
                    return factory.emit({**out, "refusals": [refused]}, 1)
            if (pre.get("risk") or {}).get("deep") and not _note_says(folder, factory.FRESH_RE):
                factory._note_line(folder, factory.FRESH_RE, factory.FRESH_SKIPPED)
            nits = factory.named_nits(root, folder)
            # Before ship stages the change's paths, so the step goes into the change's commit.
            factory._record_land(root, folder, "ship")
            code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
            if code:

### Call 49

Command:
    grep -n "def entry_problems" -A40 scripts/sdlc.py | head -60
Exit: 75
Output:
    465-escalate-carries-only-choices: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 50

Command:
    grep -n "def entry_problems" -A40 scripts/sdlc.py | head -60
Exit: 0
Output:
    2518-            out[e["id"]] = [f"{f}: {gap_step(kind)} writes it" for f in found]
    2519-    return out
    2520-
    2521-
    2522-def severity_rank(severity: str | None, words: list[str]) -> int:
    2523-    """Where a severity sorts: its place among the words, an unknown one last."""
    2524-    return words.index(severity) if severity in words else len(words)
    2525-
    2526-
    2527-def bugs_summary(bugs: list[dict], words: list[str], today: date) -> dict:
    2528-    """How many bugs are open, by severity in the process doc's order, and the oldest's age."""
    2529-    by = Counter(b["severity"] or "unset" for b in bugs)
    2530-    order = [w for w in words if by[w]] + sorted(k for k in by if k not in words)
    2531-    ages = [_age_days({"created": b["reported"]}, today) for b in bugs]
    2532-    return {
    2533-        "open": len(bugs),
    2534-        "by_severity": {k: by[k] for k in order},
    2535-        "oldest_days": max((a for a in ages if a is not None), default=None),
    2536-    }
    2537-

### Call 51

Command:
    grep -n "land_parts(" plugins/factory/scripts/*.py; grep -n '"nits": \|\*\*parts\|parts\["nits"\]' plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    plugins/factory/scripts/landing.py:601:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    plugins/factory/scripts/landing.py:804:    it (275 R1), then each part `land_parts()` gives it, only those it
    plugins/factory/scripts/landing.py:871:    approver: <reason>)`, each of the last two only when `land_parts()` has it."""
    plugins/factory/scripts/landing.py:1314:    checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3),
    plugins/factory/scripts/landing.py:1368:    parts = land_parts(folder, pre, worktree, cfg)
    plugins/factory/scripts/landing.py:1617:    with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
    plugins/factory/scripts/landing.py:1657:            "intent": intent_parts(folder), **land_parts(folder, pre or {}, worktree, cfg),
    plugins/factory/scripts/landing.py:2208:    (`land_parts()`'s `nits`) as a `[nit]` with its
    plugins/factory/scripts/landing.py:2216:    parts = land_parts(folder, pre, root, cfg)
    678:        "nits": nits,
    1452:    if n := len(parts["nits"]):
    2220:    nits = parts["nits"]

### Call 52

Command:
    grep -n "_dispose(\|land_message(\|land_question(\|land_shown(\|def _ready\b\|def _landable\|^def _\w*(" tests/test_land.py | head -60
Exit: 0
Output:
    1334:def _given(root: Path, capsys, tree: Path, *impacts: str) -> dict:
    1344:def _landed_impact(tree: Path) -> str:
    1387:    message = factory.landing.land_message(
    1446:    answers = factory.landing.land_question([_entry("001-a")], "main").rsplit(" (", 1)[1]
    1533:def _hook(root: Path, says: str | None) -> None:
    1639:def _ship_calls(monkeypatch) -> list[list[str]]:
    1741:def _flags(args: list[str], flag: str) -> list[str]:
    1948:def _taken_in_forms(tmp_path: Path, read) -> None:
    2096:def _gated(tmp_path: Path) -> Path:
    2106:def _verdict(role: str, verdict: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    2289:def _staged(folder: Path, stage: str) -> None:
    2297:def _at_build(root: Path, slug: str, checks: str | None = CHECKS) -> tuple[Path, Path]:
    2518:    shown = factory.landing.land_shown([{"change": folder.name, **parts}])
    2520:    asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
    2523:    mixed = factory.landing.land_question(
    2701:    assert "passed on the build" not in factory.landing.land_shown([{"change": "x", **parts}])
    2702:    asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
    2707:def _ledger_rows(tree: Path) -> list[dict]:
    2764:def _forge(path: Path, head: str, build: str) -> None:
    2872:def _a_failed_run(root: Path, name: str = "cases-2026-11-18-1") -> str:

### Call 53

Command:
    grep -n "^STEP\|^from\|^import\|^needs_uv\|^REVIEWED\|^def _recorded\|^intents" tests/test_land.py | head -20; sed -n 729,760p tests/test_land.py
Exit: 0
Output:
        )


    def _held(tree: Path) -> Path:
        """134: a root whose register is the change's `entries.md`, so `sdlc.py`'s own readers read
        what the landing holds for close to file."""
        held = tree.parent / f"{tree.name}-held"
        (held / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
        source = _folder(tree) / factory.landing.ENTRIES
        text = source.read_text(encoding="utf-8") if source.is_file() else ""
        (held / ".sdlc" / "work" / "inbox.md").write_text(text, encoding="utf-8")
        return held


    def _config(root: Path, text: str) -> None:
        """The base branch's `.sdlc/config.toml`, committed on main before any change is made."""
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "config")

### Call 54

Command:
    grep -n "STEP =" tests/test_land.py tests/factory_helpers.py; grep -n "_held(" tests/test_land.py | head -5; grep -n "_held(tree)" -A6 tests/test_land.py | head -20
Exit: 0
Output:
    3040:        return notes, decisions, sdlc.inbox_entries(_held(tree))
    3041-
    3042-    notes, decisions, entries = written()
    3043-    assert [(e["status"], e["title"]) for e in entries] == [("idea", "Page the list")]
    3044-    seed = entries[0]["id"]
    3045-    assert f"- [x] Page the list → seed: {seed}\n" in notes
    3046-    assert "- [x] Rename the flag → dropped: the flag went away in round 2\n" in notes
    --
    3100:    entry = next(e for e in sdlc.inbox_entries(_held(tree)) if e["status"] == "idea")
    3101-    assert CARRIED in " ".join(entry["text"]), entry
    3102-    notes = (folder / "notes.md").read_text(encoding="utf-8")
    3103-    assert f"- [x] Page the drafts list. Fifty a page would match the → seed: {entry['id']}\n" in (
    3104-        notes
    3105-    )
    3106-    assert "  search results, which page at fifty.\n  Nobody asked yet.\n" in notes
    --
    3596:    bugs, problems = sdlc.bug_entries(_held(tree))
    3597-    assert problems == [] and len(bugs) == 1
    3598-    [bug] = bugs
    3599-    assert (bug["title"], bug["severity"], bug["paths"]) == (

### Call 55

Command:
    sed -n 3570,3600p tests/test_land.py; grep -n "^import sdlc\|^sdlc =\|sdlc = " tests/test_land.py | head -3
Exit: 0
Output:
            said = " ".join(batch["excluded"][0]["excluded"])
            assert why in said and "ship it by hand" in said, said
        decision.write_text(head + BUG)
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = batch["batch"]
        assert entry["undone"][0]["shown"].startswith("filed as a bug, med: The second line")
        assert "filed as bugs" in batch["question"]
        assert f"- {PRE} → filed as a bug, med: The second line" in batch["shown"], batch["shown"]

        (folder / "findings.md").write_text(OPEN_FINDING, encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "sdlc.py ship refused" in out["refusals"][0], out
        bugs, problems = sdlc.bug_entries(_held(tree))
        assert problems == [] and len(bugs) == 1
        [bug] = bugs
        assert (bug["title"], bug["severity"], bug["paths"]) == (
            "The second line is never read",
    41:sdlc = _load("sdlc_for_landing", ROOT / "scripts" / "sdlc.py")
    1876:    sdlc = _load("sdlc_for_landing", ROOT / "scripts" / "sdlc.py")
    2079:    sdlc = _load("sdlc_for_resolutions", ROOT / "scripts" / "sdlc.py")

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    anchor = "def _entry(name: str, **parts) -> dict:"
    add = '''# ---------------------------------------------------------------- what the approver shows (465)

    SHOWN_NOTES = (
        "- SHOWN: the copy on the drafts page — it reads flat\\n"
        "- `SHOWN: a test leans on the session's settings — it may flake`\\n"
    )


    def _shown(root: Path) -> tuple[Path, Path]:
        """A READY change whose approver shows two notes at the landing (465 R1)."""
        tree = _ready(root, "shown", "shown's one")
        folder = _folder(tree)
        decision = folder / "decision.md"
        decision.write_text(decision.read_text(encoding="utf-8") + SHOWN_NOTES, encoding="utf-8")
        return tree, folder


    @needs_uv
    def test_shown_notes_are_asked_shown_and_committed(tmp_path, capsys) -> None:
        """465 R3: `land_parts()` gives the notes, the dialog lists them under `Shown at landing:`,
        the question records them seen, a `shown` signal names them, and the commit carries them in a
        `Shown at landing:` paragraph, a rerun's message the same, `Sdlc-Landed: by=` saying whose yes
        saw them."""
        root = _repo(tmp_path)
        tree, folder = _shown(root)
        notes = ["the copy on the drafts page — it reads flat",
                 "a test leans on the session's settings — it may flake"]  # fmt: skip
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = batch["batch"]
        assert entry["shown"] == notes, entry
        assert f"  Shown at landing:\\n  - {notes[0]}\\n  - {notes[1]}" in batch["shown"], batch["shown"]
        assert "its approver's notes seen as shown" in batch["question"], batch["question"]
        assert (entry["signal_kinds"], entry["signals"]) == (
            ["shown"], ["notes to see at landing: 2"]
        ), entry
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        message = _git(tree, "log", "-1", "--format=%B")
        assert f"Shown at landing:\\n- {notes[0]}\\n- {notes[1]}\\n" in message, message
        assert "Sdlc-Landed: by=person" in message
        again = factory.landing.land_message(tree, folder, "person", False)
        assert again == factory.landing.land_message(tree, folder, "person", False)
        assert f"Shown at landing:\\n- {notes[0]}\\n- {notes[1]}" in again
        plain = factory.landing.land_question([_entry("001-a")], "main")
        assert "notes seen" not in plain and "looks filed" not in plain


    @needs_uv
    def test_a_shown_note_keeps_the_batch_from_passing_itself(tmp_path, capsys) -> None:
        """465 R3: a batch holding a SHOWN note is never clear, and `land --by auto` refuses it: only
        a yes that saw the note records it as seen."""
        root = _repo(tmp_path)
        tree, _ = _shown(root)
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert batch["clear"] is False, batch
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "notes to see at landing: 2" in out["refusals"][0], out
        assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B")


    LOOKS_FILED = (
        "# Decisions\\n\\n"
        "- [x] D1 (approver round 1, look): the empty state reads bare → decided: file as seed: "
        "Word the empty drafts state\\n"
        "  - RISK: low: a new user sees a blank page\\n"
        "- [x] D2 (approver round 1, look): an open Medium finding → decided: file as bug: med: "
        "README.md, docs/a.md: The second line is never read\\n"
        "  - RISK: medium: a reader misses the second line\\n"
        "- [x] D3 (approver round 1, look): the copy → decided: accepted as built\\n"
        "  - RISK: low: it reads flat\\n"
        "- [x] D4 (approver round 0, look): an older look → decided: file as seed: Keep the old one\\n"
    )


    @needs_uv
    def test_a_look_answered_file_is_held_for_close_once(tmp_path, capsys) -> None:
        """465 R7: each look answered `file as …`, current or not, is listed as `filed`, shown under
        `Looks filed:`, worded in the question, and held at the person's yes in `entries.md`, never
        the register: a seed as an `[idea]`, a bug as a `[bug]` with `Severity:` and `Paths:`, each
        once however often the landing reruns, its id from the same `next-entry` call; the commit's
        `Carried forward:` names each with its entry's id."""
        root = _repo(tmp_path)
        tree = _ready(root, "looked", "looked's one")
        folder = _folder(tree)
        (folder / "decision.md").write_text(
            "DECISION: ESCALATE\\n\\nTwo looks to file.\\n\\n- IMPACT: minor — a test change\\n"
            "- ESCALATED: look: the empty state reads bare\\n  - RISK: low: a new user sees a blank page\\n"
            "- ESCALATED: look: an open Medium finding\\n"
            "  - RISK: medium: a reader misses the second line\\n"
            "- ESCALATED: look: the copy\\n  - RISK: low: it reads flat\\n",
            encoding="utf-8",
        )
        (folder / "decisions.md").write_text(LOOKS_FILED, encoding="utf-8")
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = batch["batch"]
        assert [(f["id"], "bug" in f, f.get("seed")) for f in entry["filed"]] == [
            ("D1", False, "Word the empty drafts state"),
            ("D2", True, None),
            ("D4", False, "Keep the old one"),
        ], entry["filed"]
        assert (
            "  Looks filed:\\n  - D1: the empty state reads bare → seed: Word the empty drafts state\\n"
            "  - D2: an open Medium finding → filed as a bug, med: The second line is never read "
            "(README.md, docs/a.md)\\n  - D4: an older look → seed: Keep the old one"
        ) in batch["shown"], batch["shown"]
        assert "its looks filed as shown" in batch["question"], batch["question"]
        register = root / ".sdlc" / "work" / "inbox.md"
        before = register.read_text(encoding="utf-8") if register.is_file() else None
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        after = register.read_text(encoding="utf-8") if register.is_file() else None
        assert after == before, "the register is close's to write"
        held = (folder / factory.landing.ENTRIES).read_text(encoding="utf-8")
        entries = sdlc.inbox_entries(_held(tree))
        assert [(e["status"], e["title"]) for e in entries] == [
            ("idea", "Word the empty drafts state"), ("bug", "The second line is never read"),
            ("idea", "Keep the old one"),
        ], entries  # fmt: skip
        bugs, problems = sdlc.bug_entries(_held(tree))
        assert problems == [] and [(b["severity"], b["paths"]) for b in bugs] == [
            ("med", ["README.md", "docs/a.md"])
        ]
        ids = [e["id"] for e in entries]
        message = _git(tree, "log", "-1", "--format=%B")
        assert (
            f"Carried forward:\\n- D1: the empty state reads bare → seed: {ids[0]}\\n"
            f"- D2: an open Medium finding → bug: {ids[1]}\\n- D4: an older look → seed: {ids[2]}\\n"
        ) in message, message
        # A rerun holds nothing twice.
        factory.landing._dispose(tree, folder, {"undone": {"items": []}, "checks": {"checks": []},
                                                "cases": {}})  # fmt: skip
        assert (folder / factory.landing.ENTRIES).read_text(encoding="utf-8") == held


    def test_a_bad_bug_answer_is_held_as_a_seed_saying_why(tmp_path, monkeypatch) -> None:
        """465 R7: a bug answer whose severity isn't a word of the process doc's, or that names no
        paths, is a seed saying why, never a refusal; an answer that reads as neither form is a seed
        titled by the look's target; a good bug stays a bug."""
        monkeypatch.setattr(factory.landing, "severity_words", lambda root: (["high", "low"], ""))
        answers = {
            "D1": "file as bug: severe: src/a.py: Severe isn't a word",
            "D2": "file as bug: high: : No paths at all",
            "D3": "file as bug: just words",
            "D4": "file as seed: A plain seed",
            "D5": "file as bug: high: src/a.py, src/b.py: A good bug",
        }
        ledger = [
            {"id": i, "kind": "look", "text": f"look {i}", "decided_by": "person", "answer": a}
            for i, a in answers.items()
        ]
        filed = factory.landing.look_filings(tmp_path, ledger)
        assert [f["shown"] for f in filed] == [
            "D1: look D1 → seed: Severe isn't a word (asked to file as a bug, but severe isn't one of "
            "high, low)",
            "D2: look D2 → seed: No paths at all (asked to file as a bug, but it names no paths)",
            "D3: look D3 → seed: look D3 (the answer reads as neither filing's form)",
            "D4: look D4 → seed: A plain seed",
            "D5: look D5 → filed as a bug, high: A good bug (src/a.py, src/b.py)",
        ], filed
        assert filed[4]["bug"] == {"severity": "high", "paths": ["src/a.py", "src/b.py"],
                                   "title": "A good bug"}  # fmt: skip
        autopilot = [{**ledger[3], "decided_by": "autopilot"}]
        assert factory.landing.look_filings(tmp_path, autopilot) == [], "the person's answer alone"


    @needs_uv
    def test_an_approvers_person_step_is_a_landing_step(tmp_path, capsys) -> None:
        """465 R10: the approver's `- PERSON:` lines are read after the builder's, each step once, a
        `[before build]` mark dropped; the landing shows them and its `person` signal fires, which
        autopilot holds for; `person_lines()` never reads `decision.md`, so nothing is raised."""
        root = _repo(tmp_path)
        tree = _stepped(root, "stepped")
        folder = _folder(tree)
        decision = folder / "decision.md"
        eval_step = "run the paid eval, the maintainer"
        decision.write_text(
            decision.read_text(encoding="utf-8")
            + f"- PERSON: {STEP}\\n- `PERSON: [before build] {eval_step}`\\n",
            encoding="utf-8",
        )
        assert factory.person_steps(folder) == [STEP, eval_step]
        assert [s for _, s, _ in factory.person_lines(folder)] == [STEP]
        assert factory.before_build_raises(folder) == []
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = batch["batch"]
        assert entry["person"] == [STEP, eval_step]
        assert f"  Person's steps:\\n  - {STEP}\\n  - {eval_step}" in batch["shown"], batch["shown"]
        assert entry["signal_kinds"] == ["person"], entry


    '''
    t = t.replace(anchor, add + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "shown_notes or shown_note_keeps or look_answered_file or bad_bug_answer or approvers_person_step" 2>&1 | tail -30
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 275 deselected in 4.52s

### Call 57

Command:
    sed -n 1,30p plugins/factory/scripts/autopilot.py; sed -n 55,70p plugins/factory/scripts/autopilot.py; grep -n "LOOK_SEEN\|looks\b\|as seen" plugins/factory/scripts/*.py | head
Exit: 0
Output:
    # Change risk's weight for each signal kind (R26), every other kind 1, and the factors a landing
    # is multiplied by when its close pushed and when its train held more than one change:
    # `[autopilot.risk_weights]`. `impact` weighs 3 only for a major impact.
    RISK_WEIGHTS = {"sensitive": 3, "impact": 3, "escalated": 3, "resolved": 2, "unbuilt": 3,
                    "unreviewed": 2, "issue": 2}  # fmt: skip
    # The kinds the landing no longer gives, since it never edits code (456 R7): a host's weight for
    # one is a warning naming it retired, never a refusal.
    RETIRED_RISK = ("fixed", "kept")
    plugins/factory/scripts/autopilot.py:14:answers an escalated default as its default, a look as seen and a blocking line with its raiser's
    plugins/factory/scripts/autopilot.py:830:    its decision; else its open defaults and looks answered as autopilot, and set at `stage:
    plugins/factory/scripts/autopilot.py:882:    `read_only_command()` refuses, an open finding (378 R14), which no person has seen, an open
    plugins/factory/scripts/autopilot.py:906:    # Autopilot never ticks a finding, so an open one is one no person has seen; and a requirement
    plugins/factory/scripts/autopilot.py:910:            causes.append(f"a finding no person has seen: {d['id']}")
    plugins/factory/scripts/evidence.py:168:# no reader of rounds or reviews looks (`evidence_record()`). A `## Run <k>` section a run,
    plugins/factory/scripts/factory.py:311:# The model each role runs on unless `factory.models` sets one: what builds, decides or looks for
    plugins/factory/scripts/factory.py:531:# ledger line; the landing's yes records it as seen.
    plugins/factory/scripts/factory.py:4106:    # finding the person has seen is in the ledger by that text already.
    plugins/factory/scripts/factory.py:10167:# rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346. So a

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    t = p.read_text()
    t = t.replace("""answers an escalated default as its default, a look as seen and a blocking line with its raiser's
    first option, always as `→ decided by autopilot:`, never the person's (R5, R17); it holds what it""", """answers an escalated default as its default and a blocking line with its raiser's first option,
    always as `→ decided by autopilot:`, never the person's (R5, R17), and never a look or the
    reconsider line, the person's choices (465 R12); it holds what it""", 1)
    t = t.replace("""    its decision; else its open defaults and looks answered as autopilot, and set at `stage:""", """    its decision; else its open defaults and blocking lines answered as autopilot (an open look
        is a hold first, 465 R12), and set at `stage:""", 1)
    t = t.replace("""# Review debt's weight for each kind of call autopilot makes (R24): `[autopilot.debt_weights]`.
    # Not `[autopilot.debt]`, which TOML can't hold beside the limit `[autopilot] debt`.""", """# Review debt's weight for each kind of call autopilot makes (R24): `[autopilot.debt_weights]`.
    # Not `[autopilot.debt]`, which TOML can't hold beside the limit `[autopilot] debt`. `look` stays
    # readable, but no call of autopilot's carries it since 465 R12: it never answers a look.""", 1)
    p.write_text(t)
    EOF
    grep -n "LOOK_SEEN\|acknowledge" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:520:# `sdlc.py gate`) or `look` (the person acknowledges it in `/sdlc-factory:decide`). A word that is
    plugins/factory/scripts/factory.py:3968:        return f"{target} is the person's to acknowledge"
    plugins/factory/scripts/factory.py:4043:    round <R>, look)`, for the person to acknowledge. A rerun writes nothing. Like `cmd_answer()`,
    plugins/factory/scripts/factory.py:4145:    # its own, whatever its words, so an old acknowledgement never answers a new build.
    scripts/factory_records.py:128:# acknowledged as it stood, as the decide skill worded it before 465, which the retrospective
    scripts/factory_records.py:133:LOOK_SEEN = "seen"
    scripts/factory_records.py:824:    `reconsider_look()`, the person hasn't acknowledged), the ledger's open blocking (`pending`)
    scripts/factory_records.py:829:    and `cleared` (a look acknowledged; a gate never here: `needs_of()` reads the hand gate), and
    scripts/factory_records.py:1737:            mark = "open" if e.group(1) == " " else "seen" if answer == LOOK_SEEN else "checked"
    scripts/sdlc.py:7762:    cleared by a current green hand gate, and any `Reconsider` section's look acknowledged."""

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    edits = {
     "plugins/factory/scripts/factory.py": [
      ("# `sdlc.py gate`) or `look` (the person acknowledges it in `/sdlc-factory:decide`). A word that is",
       "# `sdlc.py gate`) or `look` (the person decides it in `/sdlc-factory:decide`, 465). A word that is"),
      ('        return f"{target} is the person\'s to acknowledge"', '        return f"{target} is the person\'s to decide"'),
      ("    round <R>, look)`, for the person to acknowledge. A rerun writes nothing.",
       "    round <R>, look)`, its `- RISK:` line under it (465 R5), for the person to decide, and its\n    Reconsider section as a blocking line, `restart` or `keep as built` (R9). A rerun writes nothing."),
      ("    # its own, whatever its words, so an old acknowledgement never answers a new build.",
       "    # its own, whatever its words, so an old answer never answers a new build."),
     ],
     "scripts/factory_records.py": [
      ("    `reconsider_look()`, the person hasn't acknowledged), the ledger's open blocking (`pending`)",
       "    `reconsider_look()`, the person hasn't answered), the ledger's open blocking (`pending`)"),
      ("    and `cleared` (a look acknowledged; a gate never here: `needs_of()` reads the hand gate), and",
       "    and `cleared` (a look answered; a gate never here: `needs_of()` reads the hand gate), and"),
     ],
     "scripts/sdlc.py": [
      ("    cleared by a current green hand gate, and any `Reconsider` section's look acknowledged.\"\"\"",
       "    cleared by a current green hand gate, and any `Reconsider` section's line answered.\"\"\""),
     ],
    }
    for f, pairs in edits.items():
        p = Path(f); t = p.read_text()
        for a, b in pairs:
            assert a in t, (f, a)
            t = t.replace(a, b, 1)
        p.write_text(t)
    p = Path("tests/test_factory_decisions.py"); t = p.read_text()
    t = t.replace("D1 is the person's to acknowledge", "D1 is the person's to decide"); p.write_text(t)
    EOF
    sed -n 4038,4050p plugins/factory/scripts/factory.py
Exit: 0
Output:
        options, and never again (`bare` lists the open defaults still short of two). The approver's
        `- SETTLED: D<n>: <reason>`, read from the current `decision.md` alone, ticks an open default
        with ` → settled by the approver: <reason>`, never the person's mark; one naming any other line,
        or an id named twice, marks nothing and is listed in `unsettled` with why. Each `look` reason of
        the current decision (`escalation_reasons()`) is filed once for the newest round, `(approver
        round <R>, look)`, its `- RISK:` line under it (465 R5), for the person to decide, and its
        Reconsider section as a blocking line, `restart` or `keep as built` (R9). A rerun writes nothing. Like `cmd_answer()`,
        it rewrites the ledger with no lock, safe only while no other writer of the same change's ledger
        runs beside it, which autopilot's loop keeps (228 R5)."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        ledger = read_ledger(folder)

### Call 60

Command:
    grep -n "look\|LOOK" tests/test_autopilot.py | head -20; grep -n "^def _\w*(" tests/test_autopilot.py | head -40
Exit: 0
Output:
    883:def _repo(tmp_path: Path, toml: str = ENABLED) -> Path:
    1002:def _plan_reply(brief: str, wave: list[str], leave: dict | None = None) -> str:
    1018:def _begin(root: Path, capsys, usd: float = 50.0, **kw) -> dict:
    1035:def _loop(root: Path, capsys) -> tuple[int, dict]:
    1296:def _named(argv: list[str]) -> bool:
    1362:def _landing_state(near_for: float | None, ready: int = 1, wait: int = 30) -> dict:
    1418:def _one_change(tmp_path, capsys, monkeypatch, readings, toml: str = ENABLED, draft=None) -> tuple:
    1432:def _only(root: Path) -> tuple[str, dict, Path]:
    1452:def _writes_ledger(text: str):
    1734:def _stage_of(folder: Path) -> str | None:
    1738:def _held_change(tmp_path, capsys, monkeypatch, readings, refuse_test: int = 0) -> tuple:
    1998:def _fake_env(monkeypatch, tmp_path) -> tuple[str, str]:
    2347:def _whole_host(tmp_path: Path) -> tuple[Path, Path]:
    2370:def _autopilot(root: Path, *args: str) -> subprocess.CompletedProcess:
    2709:def _goal_state(goal: dict | None, level: int = 2) -> dict:
    2727:def _reply(tmp_path: Path, text: str) -> dict:
    2890:def _register(root: Path, *ids: str) -> None:
    3039:def _own_root(root: Path, monkeypatch) -> Path:
    3049:def _a_change_editing(tmp_path, monkeypatch, *edits: str) -> list[str]:
    3078:def _own_repo(tmp_path: Path, monkeypatch, toml: str = ENABLED) -> tuple[Path, Path]:

### Call 61

Command:
    grep -n "hold_causes(\|change_risk(\|def test.*finding" tests/test_autopilot.py | head; sed -n 535,575p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
                else:
                    total += weights.get(kind, RISK_OTHER)
            if mine.get("pushed"):
                total *= weights["pushed"]
            if mine.get("stacked"):
                total *= weights["stacked"]
            by_change[name] = round(total, 2)
        spent = round(sum(by_change.values()), 2)
        return {"spent": spent, "limit": state["config"]["risk"], "by_change": by_change}


    def run_usd(main: Path, state: dict) -> float:
        """What the run cost: each change it opened's `runs/costs.jsonl`, and its own sessions'."""
        total = factory.run_cost(run_path(main, state))["usd"]
        for mine in (state.get("changes") or {}).values():
            tree = Path(mine["worktree"])
            folder = tree / factory.work_rel(tree) / mine["name"]
            if folder.is_dir():
                total += factory.run_cost(folder)["usd"]
        return round(total, 4)

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    t = p.read_text()
    old_doc = '''    """R5: `answer --by autopilot` ticks an open default with the kept answer, a look as seen and
        a blocking with its first option; `read_ledger()` reads each as decided by autopilot, never as
        the person's, and never as open. An upgrade, or a blocking with no option, is refused."""'''
    new_doc = '''    """R5: `answer --by autopilot` ticks an open default with the kept answer and a blocking with
        its first option; `read_ledger()` reads each as decided by autopilot, never as the person's,
        and never as open. An upgrade, a blocking with no option, and a look (465 R12) are refused."""'''
    assert old_doc in t; t = t.replace(old_doc, new_doc, 1)
    old = '''    for ident in ("D1", "D2", "D3"):
            code, out = _run(capsys, factory.cmd_answer, root, "008", ident, "autopilot")
            assert code == 0, out
        code, out = _run(capsys, factory.cmd_answer, root, "008", "D4", "autopilot")'''
    new = '''    for ident in ("D1", "D2"):
            code, out = _run(capsys, factory.cmd_answer, root, "008", ident, "autopilot")
            assert code == 0, out
        code, out = _run(capsys, factory.cmd_answer, root, "008", "D3", "autopilot")
        assert (code, out["refusals"]) == (1, [factory.AUTOPILOT_LOOKS]), out
        code, out = _run(capsys, factory.cmd_answer, root, "008", "D4", "autopilot")'''
    assert old in t; t = t.replace(old, new, 1)
    old = '''    assert ledger["D3"]["answer"] == "seen"
        for ident in ("D1", "D2", "D3"):'''
    new = '''    assert ledger["D3"]["open"] and ledger["D3"]["answer"] is None
        for ident in ("D1", "D2"):'''
    assert old in t; t = t.replace(old, new, 1)

    anchor = "def test_autopilot_holds_its_own_amendment_answer(tmp_path) -> None:"
    add = '''def test_autopilot_holds_an_open_look_and_never_answers_one(tmp_path, capsys, monkeypatch) -> None:
        """465 R12: an open current look is held by id before `finish()` answers anything, and
        `answer --by autopilot` refuses it, and the reconsider line, writing nothing; once the person
        answers the look, it holds no more."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "build").mkdir()
        (folder / "build" / "round-1.md").write_text("Built.\\n", encoding="utf-8")
        (folder / "decision.md").write_text(
            "DECISION: ESCALATE\\n\\n- ESCALATED: look: an open Medium finding\\n"
            "  - RISK: medium: a reader misses the second line\\n\\n"
            "## Reconsider the approach\\n\\nSplit it.\\n",
            encoding="utf-8",
        )
        _run(capsys, factory.cmd_decisions, root, "008")
        path = folder / "decisions.md"
        assert "D1 (approver round 1, look)" in path.read_text(encoding="utf-8")
        assert "D2 (approver round 1, blocking)" in path.read_text(encoding="utf-8")
        causes = ap.hold_causes(root, root, folder, {"guards": []})
        assert "a look only the person answers: D1" in causes, causes
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        before = path.read_text(encoding="utf-8")
        for ident, why in (("D1", factory.AUTOPILOT_LOOKS), ("D2", factory.AUTOPILOT_RECONSIDERS)):
            code, out = _run(capsys, factory.cmd_answer, root, "008", ident, "autopilot")
            assert (code, out["refusals"]) == (1, [why]), out
        assert path.read_text(encoding="utf-8") == before
        path.write_text(before.replace("- [ ] D1 (approver round 1, look): an open Medium finding",
                                       "- [x] D1 (approver round 1, look): an open Medium finding"
                                       " → decided: accepted as built"), encoding="utf-8")  # fmt: skip
        assert not any("a look" in c for c in ap.hold_causes(root, root, folder, {"guards": []}))


    def test_autopilot_lands_shown_notes_as_its_own(tmp_path) -> None:
        """465 R12: a change autopilot lands with SHOWN notes carries `Sdlc-Landed: by=autopilot`,
        never the person's, and the `shown` signal counts in its change risk."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text(
            "DECISION: READY\\n\\nFine.\\n\\n- SHOWN: the copy — it reads flat\\n", encoding="utf-8"
        )
        text = factory.landing.land_message(root, folder, "autopilot", False)
        assert "Shown at landing:\\n- the copy — it reads flat" in text
        assert sdlc.metrics.parse_trailers(text)["landed"]["by"] == "autopilot"
        assert "shown" in factory.landing.SIGNAL_KINDS
        signals = [("shown", "notes to see at landing: 1")]
        changes = {"008-a": {"place": "landed", "signals": signals}}
        risk = ap.change_risk({"config": _config(), "changes": changes})
        assert risk["by_change"] == {"008-a": ap.RISK_OTHER}, risk
        quiet = ap.change_risk({"config": _config(), "changes": {"008-a": {"place": "landed"}}})
        assert quiet["by_change"] == {"008-a": 0}


    '''
    t = t.replace(anchor, add + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "open_look_and_never or shown_notes_as_its_own or decision_is_ticked or records_are_never" 2>&1 | tail -15
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 132 deselected in 1.60s

### Call 63

Command:
    grep -n "looks" scripts/retro.py | head -20; sed -n 1215,1255p scripts/retro.py
Exit: 0
Output:
                counts.update(c.get(f"asked_{split}") or {})
        reasons = (*sdlc.factory_records.QUESTION_REASONS, "other", "look")
        return {
            "factory": n,
            "by_hand": len(changes) - n,
            "escalations": {
                "total": esc,
                "changes": sum(1 for c in read if c["escalations"]),
                "per_change": _share(esc, len(read)),
                "n": len(read),
            },
            "asked": {
                "blocking": get("blocking", "answered"),
                "default": ruled,
                "look": looked,
                "per_change": _share(asked, n),
                "n": n,
                # A hand-built change asks the person nothing the records count (189 R11).
                "missing_because": {"built by hand": len(changes) - n} if len(changes) > n else {},
                "questions": asked,

### Call 64

Command:
    sed -n 1290,1310p scripts/retro.py; sed -n 3055,3080p scripts/retro.py
Exit: 0
Output:
        )
        lines = [
            f"- Escalations: {esc['total']} in {esc['changes']} of {esc['n']} changes "
            f"({_num(esc['per_change'])} per change).",
            f"- Questions answered: blocking {asked['blocking']}, defaults {asked['default']}, looks "
            f"{asked['look']} ({_num(asked['per_change'])} per change, over {asked['n']}).",
            *_asked_by(asked),
            f"- Defaults kept: {kept['kept']} of {kept['n']} (rate {_num(kept['rate'])}); changed "
            f"{kept['changed']}, confirmed {kept['confirmed']}, settled {kept['settled']}.",
            f"- Auto-landed: {auto['auto']} of {auto['n']} (share {_num(auto['share'])}); by the "
            f"person {auto['person']}, by autopilot {auto['autopilot']}, shipped {auto['shipped']}.",
            f"- Spurious stops: build {stops['build']}, landing {stops['landing']}, in "
            f"{stops['changes']} of {stops['n']} changes ({_num(stops['per_change'])} per change)"
            f"{_stops_by(stops)}.",
            f"- Looks: seen {looks['seen']}, checked {looks['checked']}, open {looks['open']} (seen "
            f"share {_num(looks['seen_share'])}, over {looks['n']}).",
        ]
        # A report from before 307 has no autopilot figure, and gets no line.
        if over := a.get("autopilot_overturned"):
            lines.append(

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py"); t = p.read_text()
    pairs = [
    ('''    def get(part: str, key: str) -> int:
            return sum(c[part][key] for _, c in found)

        asked = get("blocking", "answered") + get("defaults", "kept") + get("defaults", "changed")
        asked += get("looks", "seen") + get("looks", "checked")
        ruled = get("defaults", "kept") + get("defaults", "changed")
        looked = get("looks", "seen") + get("looks", "checked")''',
    '''    def get(part: str, key: str) -> int:
            return sum(c[part].get(key, 0) for _, c in found)

        # Every look mark the person gave (465 R13): `seen` and `checked` before 465, `accepted`,
        # `filed` and `fixed` since.
        looked = sum(get("looks", k) for k in sdlc.factory_records.LOOK_ASKED)
        asked = get("blocking", "answered") + get("defaults", "kept") + get("defaults", "changed")
        asked += looked
        ruled = get("defaults", "kept") + get("defaults", "changed")'''),
    ('''        "looks": {
                "seen": get("looks", "seen"),
                "checked": get("looks", "checked"),
                "open": get("looks", "open"),''',
    '''        "looks": {
                **{k: get("looks", k) for k in sdlc.factory_records.LOOK_ASKED},
                "open": get("looks", "open"),'''),
    ('''        f"- Looks: seen {looks['seen']}, checked {looks['checked']}, open {looks['open']} (seen "
            f"share {_num(looks['seen_share'])}, over {looks['n']}).",''',
    '''        f"- Looks: seen {looks['seen']}, checked {looks['checked']}, accepted "
            f"{looks.get('accepted', 0)}, filed {looks.get('filed', 0)}, fixed {looks.get('fixed', 0)}, "
            f"open {looks['open']} (seen share {_num(looks['seen_share'])}, over {looks['n']}).",'''),
    ]
    for a, b in pairs:
        assert a in t, a[:60]
        t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    grep -n "Looks: seen\|\"looks\": {" tests/test_retro.py | head
Exit: 0
Output:
    3944:          "looks": {"seen": 1, "checked": 1, "open": 1, "autopilot": 0}}),
    4239:        "looks": {"seen": 0, "checked": 0, "open": 0, "seen_share": None, "n": 0},
    4323:        "looks": {"seen": 0, "checked": 0, "open": 0, "seen_share": None, "n": 0},
    4388:        "looks": {"seen": 1, "checked": 0, "open": 0, "seen_share": 1.0, "n": 1},

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py"); t = p.read_text()
    old = '''          "looks": {"seen": 1, "checked": 1, "open": 1, "autopilot": 0}}),'''
    new = '''          "looks": {"seen": 1, "checked": 1, "accepted": 0, "filed": 0, "fixed": 0, "open": 1,
                        "autopilot": 0}}),'''
    assert old in t; t = t.replace(old, new, 1)
    anchor = "def test_autonomy_counts_read_an_old_ledger_as_before() -> None:"
    add = '''LOOK_MARKS_LEDGER = """# Decisions

    - [x] D1 (approver round 1, look): old one → decided: seen
    - [x] D2 (approver round 1, look): old two → decided: checked it at 390px
    - [x] D3 (approver round 2, look): new one → decided: accepted as built
      - RISK: low: it reads flat
    - [x] D4 (approver round 2, look): new two → decided: file as seed: Word the empty state
      - RISK: low: a blank page
    - [x] D5 (approver round 2, look): new three → decided: file as bug: high: src/a.py: It breaks
    - [x] D6 (approver round 2, look): new four → decided: fix: widen the list
    - [ ] D7 (approver round 2, look): still open
    - [x] D8 (approver round 1, look): autopilot's → decided by autopilot: seen
    """


    def test_look_marks_old_and_new_are_counted(tmp_path) -> None:
        """465 R13: a look is counted by its mark, `seen` and `checked` for a ledger's old answers,
        `accepted`, `filed` and `fixed` for the new ones, `autopilot` apart; `asked` sums every mark
        but `open` and `autopilot`, and the retrospective's figures name each."""
        fr = sdlc.factory_records
        counts = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": LOOK_MARKS_LEDGER}))
        assert counts["looks"] == {"seen": 1, "checked": 1, "accepted": 1, "filed": 2, "fixed": 1,
                                   "open": 1, "autopilot": 1}, counts["looks"]  # fmt: skip
        assert counts["asked_reasons"] == {"look": 6}, counts["asked_reasons"]
        assert fr.LOOK_ASKED == ("seen", "checked", "accepted", "filed", "fixed")


    '''
    t = t.replace(anchor, add + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "look_marks or autonomy" 2>&1 | tail -15
Exit: 0
Output:
                                    "by_role": {"builder": 3, "approver": 2}, "by_round": {"first": 5},
                                    "by_reason": {"look": 2, "unknown": 3}}  # fmt: skip
    >       assert out["looks"] == {"seen": 1, "checked": 1, "open": 1, "seen_share": 0.5, "n": 2}
    E       AssertionError: assert {'seen': 1, '...iled': 0, ...} == {'seen': 1, '...re': 0.5, ...}
    E
    E         Omitting 5 identical items, use -vv to show
    E         Left contains 3 more items:
    E         {'accepted': 0, 'filed': 0, 'fixed': 0}
    E         Use -v to get more diff

    tests/test_retro.py:4314: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_autonomy_counts_read_each_ledger_answer_by_its_mark
    FAILED tests/test_retro.py::test_retro_autonomy_counts_auto_landed_from_the_change_commit
    2 failed, 19 passed, 379 deselected in 8.96s

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("tests/test_retro.py"); t = p.read_text()
    n0 = t.count('"seen_share"')
    t2 = re.sub(r'\{"seen": (\d+), "checked": (\d+), "open": (\d+), "seen_share"',
                r'{"seen": \1, "checked": \2, "accepted": 0, "filed": 0, "fixed": 0, "open": \3, "seen_share"', t)
    print(n0, t.count('{"seen": '), t2.count('"accepted": 0, "filed": 0'))
    p.write_text(t2)
    EOF
    grep -n '"looks"\]\s*==\|\["looks"\] ==' tests/test_retro.py | head; uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "look_marks or autonomy" 2>&1 | tail -15
Exit: 0
Output:
    5 7 5
    3789:    assert counts["looks"] == {"seen": 1, "checked": 1, "open": 1, "autopilot": 0}
    3952:    assert counts["looks"] == {"seen": 1, "checked": 1, "accepted": 1, "filed": 2, "fixed": 1,
    4314:    assert out["looks"] == {"seen": 1, "checked": 1, "accepted": 0, "filed": 0, "fixed": 0, "open": 1, "seen_share": 0.5, "n": 2}
                "autopilot": 0,
            }  # fmt: skip
            assert counts["blocking"] == {"answered": 1, "open": 1, "autopilot": 0}
    >       assert counts["looks"] == {"seen": 1, "checked": 1, "open": 1, "autopilot": 0}
    E       AssertionError: assert {'seen': 1, '...iled': 0, ...} == {'seen': 1, '...autopilot': 0}
    E
    E         Omitting 4 identical items, use -vv to show
    E         Left contains 3 more items:
    E         {'accepted': 0, 'filed': 0, 'fixed': 0}
    E         Use -v to get more diff

    tests/test_retro.py:3789: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_autonomy_counts_read_each_ledger_answer_by_its_mark
    1 failed, 20 passed, 379 deselected in 8.67s

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py"); t = p.read_text()
    t = t.replace('''    assert counts["looks"] == {"seen": 1, "checked": 1, "open": 1, "autopilot": 0}''',
    '''    assert counts["looks"] == {"seen": 1, "checked": 1, "accepted": 0, "filed": 0, "fixed": 0,
                                   "open": 1, "autopilot": 0}''', 1)
    t = t.replace('''    assert out["looks"] == {"seen": 1, "checked": 1, "accepted": 0, "filed": 0, "fixed": 0, "open": 1, "seen_share": 0.5, "n": 2}''',
    '''    assert out["looks"] == {"seen": 1, "checked": 1, "accepted": 0, "filed": 0, "fixed": 0,
                                "open": 1, "seen_share": 0.5, "n": 2}''', 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff format tests/test_retro.py tests/test_land.py tests/test_autopilot.py tests/test_board.py tests/test_factory_decisions.py tests/test_modules.py tests/test_factory_loop.py scripts plugins/factory/scripts >/dev/null; git diff --stat
Exit: 0
Output:
     plugins/factory/prompts/mend.md      |   6 +-
     plugins/factory/scripts/autopilot.py |  19 ++-
     plugins/factory/scripts/factory.py   | 304 +++++++++++++++++++++++++++++------
     plugins/factory/scripts/landing.py   | 150 ++++++++++++++---
     plugins/factory/scripts/run_state.py |  17 +-
     scripts/board.py                     |  13 +-
     scripts/factory_records.py           | 209 +++++++++++++++++++-----
     scripts/retro.py                     |  16 +-
     scripts/sdlc.py                      |  20 ++-
     tests/test_autopilot.py              |  66 +++++++-
     tests/test_board.py                  |  52 +++++-
     tests/test_factory_decisions.py      | 287 ++++++++++++++++++++++++++++++---
     tests/test_factory_loop.py           |  13 +-
     tests/test_land.py                   | 191 ++++++++++++++++++++++
     tests/test_modules.py                |  16 ++
     tests/test_retro.py                  |  57 ++++++-
     16 files changed, 1251 insertions(+), 185 deletions(-)
    [This command modified 5 files you've previously read: tests/test_retro.py, tests/test_land.py, plugins/factory/scripts/landing.py, tests/test_factory_decisions.py, tests/test_board.py. Call Read before editing.]

### Call 69

Command:
    grep -n "def test_every_shared_name_is_the_factorys\|def test_look_seen_is_the_decide_skills_answer\|def test_reasons\|reasons(\|def test_reconsider_section_is_the_factorys\|LOOK_SEEN\|RECONSIDER_LOOK" tests/test_modules.py
Exit: 0
Output:
    1399:    "CONFIRMED", "SUPERSEDED", "LOOK_SEEN", "PURPOSES", "WASTE", "EJECTIONS", "PARTS",
    1432:    "RECONSIDER_LOOK", "reconsider_look",
    1868:def test_every_shared_name_is_the_factorys() -> None:
    2025:def test_reconsider_section_is_the_factorys(text) -> None:
    2153:def test_look_seen_is_the_decide_skills_answer() -> None:
    2154:    """169 R10: `LOOK_SEEN` is core's own name for the answer the decide skill writes on a look the
    2158:    assert f"`→ decided: {records.LOOK_SEEN}`" in skill

### Call 70

Command:
    sed -n 1385,1450p tests/test_modules.py; sed -n 1868,1905p tests/test_modules.py; sed -n 2015,2040p tests/test_modules.py; sed -n 2150,2162p tests/test_modules.py
Exit: 0
Output:
    # take from each attempt: a record from before the `Command:` line, a tail, and two attempts.
    GATE_RECORDS = [
        "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\nExit: 0\n",
        "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: ./check.sh\nBuild: abc\nExit: 1\n"
        "Seconds: 3.0\n\nLast 80 lines of its output:\n\n    3 failed, 9 passed\n    \n"
        "    Exit: 7\n",
        "GATE: PASS\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: make check\nExit: timeout\n\n"
        assert factory.TASK_ROLE["spec"] == "spec-writer"


    def test_look_seen_is_the_decide_skills_answer() -> None:
        """169 R10: `LOOK_SEEN` is core's own name for the answer the decide skill writes on a look the
        person acknowledged as it stood, so it is pinned to that skill's words, not to `factory.py`."""
        records = _load("factory_records_look", RECORDS_PY)
        skill = (ROOT / "plugins" / "factory" / "skills" / "decide" / "SKILL.md").read_text("utf-8")
        assert f"`→ decided: {records.LOOK_SEEN}`" in skill
        assert f"`{records.KEPT_ANSWER}`" in skill


    def _source_of(path: Path, name: str) -> str:

### Call 71

Command:
    grep -n "RECORD_NAMES" tests/test_modules.py | head; grep -n "^DECISIONS = " -A3 tests/test_modules.py
Exit: 0
Output:
    1386:RECORD_NAMES = {
    1615:    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    1617:        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
    1997:DECISIONS = [
    1998-    "DECISION: ESCALATE\n\n- ESCALATED: gate: R7 is untestable\n\n## Reconsider the approach\n\n"
    1999-    "R7 needs a person.\n  Split it.\n",
    2000-    "DECISION: READY\n\nThe build holds.\n",

### Call 72

Command:
    sed -n 1605,1625p tests/test_modules.py
Exit: 0
Output:
        sdlc = _load("sdlc_records_bound_test", SDLC_PY)
        assert sdlc.factory_records is sdlc._load_board().sdlc.factory_records
        assert sdlc.factory_records is sdlc.closing.sdlc.factory_records
        assert sdlc.factory_records is sdlc.retro.sdlc.factory_records


    def test_the_record_readers_live_in_factory_records() -> None:
        """163 R3, R4: every copy is defined in the module and nowhere else, under no old name, and
        core's own rules over the records stay in `sdlc.py`."""
        defined = _defined(_tree(RECORDS_PY))
        assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
        for path in (SDLC_PY, CLOSING_PY, BOARD_PY, RETRO_PY):
            left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
            left -= {name for script, name in UNRELATED if script == path.name}
            assert not left, f"{path.name} still defines {sorted(left)}"
        script = _defined(_tree(SDLC_PY))
        assert not CONSUMER_NAMES - script, f"sdlc.py lacks {sorted(CONSUMER_NAMES - script)}"
        moved = CONSUMER_NAMES & defined
        assert not moved, f"the module took core's own rules: {sorted(moved)}"

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text()
    old = '''    # 262: a Reconsider section, filed as a look.
        "RECONSIDER_LOOK", "reconsider_look",'''
    new = '''    # 262: a Reconsider section, filed as a look.
        "RECONSIDER_LOOK", "reconsider_look",
        # 465: a look's risk and answers, the approver's notes shown at landing, the reconsider line.
        "RISK_RE", "RISK_WORDS", "SHOWN_RE", "LOOK_ACCEPTED", "LOOK_FILE_RE", "LOOK_FIX_RE",
        "RECONSIDER_KEEP", "look_risk", "question_lines", "shown_items", "approver_line",
        "LOOK_ASKED", "look_mark",'''
    assert old in t; t = t.replace(old, new, 1)

    start = t.index("def test_look_seen_is_the_decide_skills_answer() -> None:")
    end = t.index("def _source_of(path: Path, name: str) -> str:")
    new_test = '''def test_look_seen_is_the_old_decide_answer() -> None:
        """169 R10, 465 R13, R16: `LOOK_SEEN` is core's own name for the answer the decide skill wrote
        on a look before 465, which the retrospective still counts; the skill offers it no more, and
        writes the look answers core's copies read, and the kept default's."""
        records = _load("factory_records_look", RECORDS_PY)
        skill = (ROOT / "plugins" / "factory" / "skills" / "decide" / "SKILL.md").read_text("utf-8")
        assert records.LOOK_SEEN == "seen"
        assert f"`→ decided: {records.LOOK_SEEN}`" not in skill
        assert f"`{records.LOOK_ACCEPTED}`" in skill
        assert "`file as seed: " in skill and "`file as bug: " in skill and "`fix: " in skill
        assert f"`{records.KEPT_ANSWER}`" in skill


    # The shapes a decision's look, risk and SHOWN lines come in (465 R1, R5, R14).
    LOOK_DECISIONS = [
        "DECISION: ESCALATE\\n\\n- ESCALATED: look: the copy\\n  - RISK: High: it reads flat,\\n"
        "    and no one notices\\n- ESCALATED: gate: a test fails\\n",
        "DECISION: ESCALATE\\n\\n`- ESCALATED: look: the copy`\\n  `- RISK: low: a flake`\\n"
        "- ESCALATED: taste: the colours\\n\\n  - RISK: medium: after a blank\\n",
        "DECISION: ESCALATE\\n\\n- ESCALATED: look: no risk\\n- RISK: high: not under it\\n"
        "- ESCALATED: look: a bad word\\n  - RISK: severe: x\\n\\n## Reconsider the approach\\n\\nSplit.\\n",
        "DECISION: READY\\n\\n- SHOWN: one — why\\n  - SHOWN: two — deeper\\n- `SHOWN: three — x`\\n"
        "- SHOWN: four — wraps\\n    onto a line\\n- SHOWN: one — why\\n",
    ]


    @pytest.mark.parametrize("text", LOOK_DECISIONS)
    def test_look_readers_are_the_factorys(tmp_path, text) -> None:
        """465 R14: core's `reasons()` (with each look's risk and the reconsider kind),
        `shown_items()`, `look_risk()` and `question_lines()` read every shape as `factory.py`'s
        do; `approver_line()` is the factory's `is_reconsider()` for a blocking line; `look_mark()`
        reads the factory's look answers."""
        records = _load("factory_records_looks", RECORDS_PY)
        factory = _load("factory_looks_theirs", FACTORY_PY)
        (tmp_path / "decision.md").write_text(text, encoding="utf-8")
        lines = text.splitlines()
        assert records.reasons(lines) == factory.escalation_reasons(tmp_path)
        assert records.shown_items(lines) == factory.shown_items(tmp_path)
        for i, line in enumerate(lines):
            assert records.look_risk(line, lines[i + 1 :]) == factory.look_risk(line, lines[i + 1 :])
            assert records.question_lines(line, lines[i + 1 :]) == factory.question_lines(
                line, lines[i + 1 :]
            )
        for source in ("approver round 2", "builder round 2", "code round 1"):
            assert records.approver_line(source, "blocking") == factory.is_reconsider(
                source, "blocking"
            )
        assert records.look_mark("x", factory.LOOK_ACCEPTED) == "accepted"
        assert records.look_mark("x", "file as bug: high: a.py: t") == "filed"
        assert records.look_mark("x", "fix: widen it") == "fixed"
        assert records.RECONSIDER_KEEP == factory.RECONSIDER_KEEP


    '''
    t = t[:start] + new_test + t[end:]
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py 2>&1 | tail -15
Exit: 0
Output:
            intent = folder / "intent.md"
            intent.write_text(re.sub(r"(?m)^stage: \S+$", "stage: test", intent.read_text()))
    >       assert [u["id"] for u in factory.unbuilt_answers(root, folder)] == ["D3"]
    E       AssertionError: assert [] == ['D3']
    E
    E         Right contains one more item: 'D3'
    E         Use -v to get more diff

    tests/test_factory_decisions.py:1300: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[run_state]
    FAILED tests/test_modules.py::test_look_seen_is_the_old_decide_answer - Asser...
    FAILED tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does
    4 failed, 169 passed in 23.78s

### Call 74

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py -k "line_between_script" 2>&1 | grep -E "^E " | head -10; sed -n 1270,1300p tests/test_factory_decisions.py
Exit: 0
Output:
        _round(root, 1)
        (folder / "decisions.md").write_text(
            "# Decisions\n\n"
            "- [x] D1 (code round 1, blocking): Soft delete or hard? → decided: soft\n"
            "- [x] D2 (code round 1, blocking): Page at 50 or 100? → decided: 50\n",
            encoding="utf-8", newline="\n",
        )  # fmt: skip
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8", newline="\n")
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered it."], None, None))
        for decided in ("D1", "D2"):
            code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, decided)
            assert code == 0, out
        assert not any("BUILT" in p.read_text() for p in (folder / "build").glob("round-*.md"))
        assert factory.unbuilt_answers(root, folder) == []
        with (folder / "decisions.md").open("a", encoding="utf-8", newline="\n") as f:
            f.write("- [x] D3 (approver round 2, blocking): Log it? → decided: no\n")
        intent = folder / "intent.md"
        intent.write_text(re.sub(r"(?m)^stage: \S+$", "stage: test", intent.read_text()))
        assert [u["id"] for u in factory.unbuilt_answers(root, folder)] == ["D3"]

### Call 75

Command:
    grep -n "is_reconsider(\|approver_line(" plugins/factory/scripts/*.py scripts/*.py tests/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3579:            look = m.group(4) == "look" or is_reconsider(m.group(3), m.group(4))
    plugins/factory/scripts/factory.py:3604:def is_reconsider(source: str, kind: str) -> bool:
    plugins/factory/scripts/factory.py:3612:    line (`is_reconsider()`), each replying to `decision.md`."""
    plugins/factory/scripts/factory.py:3613:    return d["kind"] == "look" or is_reconsider(d["source"], d["kind"])
    plugins/factory/scripts/factory.py:3620:        is_reconsider(d["source"], d["kind"]) and d["current"] and d["decided"]
    plugins/factory/scripts/factory.py:4152:        if d["kind"] == "look" or is_reconsider(d["source"], d["kind"])
    plugins/factory/scripts/factory.py:4188:               and not is_reconsider(d["source"], d["kind"])]  # fmt: skip
    plugins/factory/scripts/factory.py:4385:        if not d["decided"] or is_reconsider(d["source"], d["kind"]):
    plugins/factory/scripts/factory.py:4572:    if is_reconsider(entry["source"], entry["kind"]):
    plugins/factory/scripts/factory.py:9099:                is_reconsider(d["source"], d["kind"]) and d["current"] and d["decided"]
    plugins/factory/scripts/run_state.py:233:        if d["kind"] == "blocking" and d["open"] and not factory.is_reconsider(d["source"], d["kind"])
    scripts/factory_records.py:814:def approver_line(source: str, kind: str) -> bool:
    scripts/factory_records.py:817:    `is_reconsider()`."""
    scripts/factory_records.py:863:        if approver_line(m.group(3), m.group(4)):
    scripts/factory_records.py:1026:        if m.group(4) == "blocking" and approver_line(m.group(3), m.group(4)):
    scripts/factory_records.py:1157:        if approver_line(m.group(3), m.group(4)) and not any(
    scripts/factory_records.py:1286:        if m and (m.group(4) == "finding" or approver_line(m.group(3), m.group(4))):
    tests/test_modules.py:2187:    do; `approver_line()` is the factory's `is_reconsider()` for a blocking line; `look_mark()`
    tests/test_modules.py:2201:        assert records.approver_line(source, "blocking") == factory.is_reconsider(

### Call 76

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text()
    t = t.replace('''def is_reconsider(source: str, kind: str) -> bool:
        """Whether a ledger line is the one a `## Reconsider the approach` section is filed as (465
        R9): a blocking line an approver's round filed, the only blocking line one ever files."""
        return kind == "blocking" and bool(LOOK_SOURCE_RE.match(source))''', '''def is_reconsider(source: str, kind: str, text: str) -> bool:
        """Whether a ledger line is the one a `## Reconsider the approach` section is filed as (465
        R9): a blocking line an approver's round filed, its text opening with `RECONSIDER_LOOK`."""
        return (
            kind == "blocking" and bool(LOOK_SOURCE_RE.match(source))
            and text.startswith(RECONSIDER_LOOK)
        )  # fmt: skip''', 1)
    t = t.replace('is_reconsider(m.group(3), m.group(4))', 'is_reconsider(m.group(3), m.group(4), text.strip())')
    t = t.replace('is_reconsider(d["source"], d["kind"])', 'is_reconsider(d["source"], d["kind"], d["text"])')
    t = t.replace('is_reconsider(entry["source"], entry["kind"])', 'is_reconsider(entry["source"], entry["kind"], entry["text"])')
    p.write_text(t)
    p = Path("plugins/factory/scripts/run_state.py"); t = p.read_text()
    t = t.replace('''    out["pending"] = [
            d["id"] for d in ledger
            if d["kind"] == "blocking" and d["open"] and not factory.is_reconsider(d["source"], d["kind"])
        ]  # fmt: skip''', '''    out["pending"] = [
            d["id"] for d in ledger
            if d["kind"] == "blocking" and d["open"]
            and not factory.is_reconsider(d["source"], d["kind"], d["text"])
        ]  # fmt: skip''', 1)
    p.write_text(t)
    p = Path("scripts/factory_records.py"); t = p.read_text()
    t = t.replace('''def approver_line(source: str, kind: str) -> bool:''', '''def approver_line(source: str, kind: str, text: str) -> bool:''', 1)
    t = t.replace('''    return kind == "look" or (kind == "blocking" and bool(LOOK_SOURCE_RE.match(source)))''',
    '''    return kind == "look" or (
            kind == "blocking" and bool(LOOK_SOURCE_RE.match(source))
            and text.startswith(RECONSIDER_LOOK)
        )  # fmt: skip''', 1)
    t = t.replace('approver_line(m.group(3), m.group(4))', 'approver_line(m.group(3), m.group(4), m.group(5))')
    p.write_text(t)
    p = Path("tests/test_modules.py"); t = p.read_text()
    t = t.replace('''    for source in ("approver round 2", "builder round 2", "code round 1"):
            assert records.approver_line(source, "blocking") == factory.is_reconsider(
                source, "blocking"
            )''', '''    for source in ("approver round 2", "builder round 2", "code round 1"):
            for said in ("reconsider the approach — Split.", "Log it?"):
                assert records.approver_line(source, "blocking", said) == factory.is_reconsider(
                    source, "blocking", said
                )''', 1)
    p.write_text(t)
    EOF
    grep -n "is_reconsider(\|approver_line(" plugins/factory/scripts/*.py scripts/*.py | grep -v "def "
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3579:            look = m.group(4) == "look" or is_reconsider(m.group(3), m.group(4), text.strip())
    plugins/factory/scripts/factory.py:3615:    line (`is_reconsider()`), each replying to `decision.md`."""
    plugins/factory/scripts/factory.py:3616:    return d["kind"] == "look" or is_reconsider(d["source"], d["kind"], d["text"])
    plugins/factory/scripts/factory.py:3623:        is_reconsider(d["source"], d["kind"], d["text"]) and d["current"] and d["decided"]
    plugins/factory/scripts/factory.py:4155:        if d["kind"] == "look" or is_reconsider(d["source"], d["kind"], d["text"])
    plugins/factory/scripts/factory.py:4191:               and not is_reconsider(d["source"], d["kind"], d["text"])]  # fmt: skip
    plugins/factory/scripts/factory.py:4388:        if not d["decided"] or is_reconsider(d["source"], d["kind"], d["text"]):
    plugins/factory/scripts/factory.py:4575:    if is_reconsider(entry["source"], entry["kind"], entry["text"]):
    plugins/factory/scripts/factory.py:9102:                is_reconsider(d["source"], d["kind"], d["text"]) and d["current"] and d["decided"]
    plugins/factory/scripts/run_state.py:234:        and not factory.is_reconsider(d["source"], d["kind"], d["text"])
    scripts/factory_records.py:817:    `is_reconsider()`."""
    scripts/factory_records.py:866:        if approver_line(m.group(3), m.group(4), m.group(5)):
    scripts/factory_records.py:1029:        if m.group(4) == "blocking" and approver_line(m.group(3), m.group(4), m.group(5)):
    scripts/factory_records.py:1160:        if approver_line(m.group(3), m.group(4), m.group(5)) and not any(
    scripts/factory_records.py:1289:        if m and (m.group(4) == "finding" or approver_line(m.group(3), m.group(4), m.group(5))):

### Call 77

Command:
    grep -n "shown_items\|no_risk_text" plugins/factory/scripts/*.py tests/*.py | grep -v "records.shown_items\|factory_records.shown_items"
Exit: 0
Output:
    plugins/factory/scripts/factory.py:530:# — <why>`, read from the current `decision.md` alone (`shown_items()`), never a reason, never a
    plugins/factory/scripts/factory.py:3835:def shown_items(folder: Path) -> list[str]:
    plugins/factory/scripts/factory.py:3931:# the problem naming the look and the exact line that fixes it (`no_risk_text()`).
    plugins/factory/scripts/factory.py:3935:def no_risk_text(look: str) -> str:
    plugins/factory/scripts/landing.py:682:        "shown": factory.shown_items(folder),
    plugins/factory/scripts/landing.py:2150:    shown = [f"- {s}" for s in factory.shown_items(folder)]
    plugins/factory/scripts/run_state.py:122:    decision with no risk that reads (`look_risk()`, R5), `no_risk_text()`'s, under the same
    plugins/factory/scripts/run_state.py:127:    if risky := [factory.no_risk_text(r["text"]) for r in reasons
    tests/test_factory_decisions.py:2349:    assert factory.shown_items(folder) == SHOWN_READ
    tests/test_factory_decisions.py:2363:    assert factory.shown_items(folder) == []
    tests/test_factory_decisions.py:2428:    assert out["problems"] == [factory.no_risk_text("the copy")], out["problems"]
    tests/test_modules.py:1435:    "RECONSIDER_KEEP", "look_risk", "question_lines", "shown_items", "approver_line",
    tests/test_modules.py:2186:    `shown_items()`, `look_risk()` and `question_lines()` read every shape as `factory.py`'s

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    fp = Path("plugins/factory/scripts/factory.py"); f = fp.read_text()
    s = f.index("def shown_items(folder: Path) -> list[str]:")
    e = f.index("\n\n\ndef ", s) + 3
    func = f[s:e]
    f = f[:s] + f[e:]
    s2 = f.index("def no_risk_text(look: str) -> str:")
    e2 = f.index("\n\n\n", s2) + 3
    nr = f[s2:e2]
    f = f[:s2] + f[e2:]
    f = f.replace("# — <why>`, read from the current `decision.md` alone (`shown_items()`), never a reason, never a",
                  "# — <why>`, read from the current `decision.md` alone (`landing.shown_items()`), never a reason, never a")
    f = f.replace("# the problem naming the look and the exact line that fixes it (`no_risk_text()`).",
                  "# the problem naming the look and the exact line that fixes it (`run_state.no_risk_text()`).")
    fp.write_text(f)
    func = func.replace("unwrapped(", "factory.unwrapped(").replace("SHOWN_RE.", "factory.SHOWN_RE.").replace("question_lines(", "factory.question_lines(").replace("(`factory.unwrapped()`)", "(`unwrapped()`)").replace("(`factory.question_lines()`)", "(`question_lines()`)")
    lp = Path("plugins/factory/scripts/landing.py"); l = lp.read_text()
    anchor = "def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:"
    l = l.replace(anchor, func + anchor, 1)
    l = l.replace("factory.shown_items(folder)", "shown_items(folder)")
    lp.write_text(l)
    nr = nr.replace("f\"{NO_RISK}:", "f\"{factory.NO_RISK}:").replace("`NO_RISK`", "`factory.NO_RISK`")
    rp = Path("plugins/factory/scripts/run_state.py"); r = rp.read_text()
    anchor = "def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:"
    r = r.replace(anchor, nr + anchor, 1)
    r = r.replace("factory.no_risk_text(", "no_risk_text(")
    rp.write_text(r)
    for tp in ("tests/test_factory_decisions.py", "tests/test_modules.py"):
        p = Path(tp); t = p.read_text()
        t = t.replace("factory.shown_items(", "factory.landing.shown_items(").replace("factory.no_risk_text(", "factory.run_state.no_risk_text(")
        p.write_text(t)
    print(func[:300]); print(nr)
    EOF
    grep -n "def no_risk_text" -A10 plugins/factory/scripts/run_state.py
Exit: 0
Output:
        """The problem a look with no readable risk is (465 R5): `factory.NO_RISK`, the look, and the line to
        put straight under it."""
        return (
            f"{factory.NO_RISK}: `{look}`: put `  - RISK: <critical|high|medium|low>: <what breaks if it is "
            "wrong>` straight under its `- ESCALATED: look:` line, indented, as plain text"
        )



    117:def no_risk_text(look: str) -> str:
    118-    """The problem a look with no readable risk is (465 R5): `factory.NO_RISK`, the look, and the line to
    119-    put straight under it."""
    120-    return (
    121-        f"{factory.NO_RISK}: `{look}`: put `  - RISK: <critical|high|medium|low>: <what breaks if it is "
    122-        "wrong>` straight under its `- ESCALATED: look:` line, indented, as plain text"
    123-    )
    124-
    125-
    126-def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    127-    """`[factory.NO_REASON]` when the decision is ESCALATE and gives no reason the script reads

### Call 79

Command:
    uv run --group dev ruff format scripts plugins/factory/scripts tests >/dev/null; uv run --group dev ruff check scripts plugins/factory/scripts tests 2>&1 | tail -20
Exit: 0
Output:
         |
    4366 |                         "n": 2},
    4367 |         "spurious_stops": stops,
    4368 |         "looks": {"seen": 0, "checked": 0, "accepted": 0, "filed": 0, "fixed": 0, "open": 0, "seen_share": None, "n": 0},
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^
    4369 |     }  # fmt: skip
    4370 |     text = sdlc.retro._autonomy_text(autonomy, None)
         |

    E501 Line too long (120 > 100)
        --> tests/test_retro.py:4433:101
         |
    4431 |                         "n": 2},
    4432 |         "spurious_stops": {"build": 0, "landing": 0, "changes": 0, "per_change": None, "n": 2},
    4433 |         "looks": {"seen": 1, "checked": 0, "accepted": 0, "filed": 0, "fixed": 0, "open": 0, "seen_share": 1.0, "n": 1},
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^
    4434 |     }  # fmt: skip
         |

    Found 7 errors.

### Call 80

Command:
    uv run --group dev ruff check scripts plugins/factory/scripts tests 2>&1 | grep -E "^\s+--> " 
Exit: 0
Output:
       --> plugins/factory/scripts/factory.py:530:101
        --> scripts/factory_records.py:1778:101
        --> scripts/retro.py:3077:101
        --> tests/test_land.py:1085:101
        --> tests/test_retro.py:4275:101
        --> tests/test_retro.py:4368:101
        --> tests/test_retro.py:4433:101

### Call 81

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("tests/test_retro.py"); t = p.read_text()
    t = re.sub(r'(\s+)"looks": \{"seen": (\d+), "checked": (\d+), "accepted": 0, "filed": 0, "fixed": 0, "open": (\d+), "seen_share": ([^,]+), "n": (\d+)\},',
               lambda m: f'{m.group(1)}"looks": {{"seen": {m.group(2)}, "checked": {m.group(3)}, "accepted": 0, "filed": 0, "fixed": 0,{m.group(1)}          "open": {m.group(4)}, "seen_share": {m.group(5)}, "n": {m.group(6)}}},', t)
    p.write_text(t)
    EOF
    sed -n 528,532p plugins/factory/scripts/factory.py; sed -n 1776,1780p scripts/factory_records.py; sed -n 3075,3079p scripts/retro.py; sed -n 1083,1087p tests/test_land.py
Exit: 0
Output:
    RISK_WORDS = ("critical", "high", "medium", "low")
    # What the approver shows the person at the landing, on either decision (465 R1): `- SHOWN: <what>
    # — <why>`, read from the current `decision.md` alone (`landing.shown_items()`), never a reason, never a
    # ledger line; the landing's yes records it as seen.
    SHOWN_RE = re.compile(r"^\s*- SHOWN:\s*(.+?)\s*$")


    # A look's marks the person gave (465 R13): before 465, `seen` and any other words (`checked`); since,
    # accepted as built, filed or sent back for a fix. The retrospective's `asked` sums them all.
    LOOK_ASKED = ("seen", "checked", "accepted", "filed", "fixed")
            f"{_stops_by(stops)}.",
            f"- Looks: seen {looks['seen']}, checked {looks['checked']}, accepted "
            f"{looks.get('accepted', 0)}, filed {looks.get('filed', 0)}, fixed {looks.get('fixed', 0)}, "
            f"open {looks['open']} (seen share {_num(looks['seen_share'])}, over {looks['n']}).",
        ]
        (folder / "decision.md").write_text(
            "DECISION: ESCALATE\n\nTwo looks to file.\n\n- IMPACT: minor — a test change\n"
            "- ESCALATED: look: the empty state reads bare\n  - RISK: low: a new user sees a blank page\n"
            "- ESCALATED: look: an open Medium finding\n"
            "  - RISK: medium: a reader misses the second line\n"

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    edits = {
    "plugins/factory/scripts/factory.py": [(
    """# What the approver shows the person at the landing, on either decision (465 R1): `- SHOWN: <what>
    # — <why>`, read from the current `decision.md` alone (`landing.shown_items()`), never a reason, never a
    # ledger line; the landing's yes records it as seen.""",
    """# What the approver shows the person at the landing, on either decision (465 R1): `- SHOWN: <what>
    # — <why>`, read from the current `decision.md` alone (`landing.shown_items()`), never a reason,
    # never a ledger line; the landing's yes records it as seen.""")],
    "scripts/factory_records.py": [(
    """# A look's marks the person gave (465 R13): before 465, `seen` and any other words (`checked`); since,
    # accepted as built, filed or sent back for a fix. The retrospective's `asked` sums them all.""",
    """# A look's marks the person gave (465 R13): before 465, `seen` and any other words (`checked`);
    # since, accepted as built, filed or sent back for a fix. The retrospective's `asked` sums them.""")],
    "scripts/retro.py": [(
    """        f"- Looks: seen {looks['seen']}, checked {looks['checked']}, accepted "
            f"{looks.get('accepted', 0)}, filed {looks.get('filed', 0)}, fixed {looks.get('fixed', 0)}, "
            f"open {looks['open']} (seen share {_num(looks['seen_share'])}, over {looks['n']}).",""",
    """        f"- Looks: seen {looks['seen']}, checked {looks['checked']}, accepted "
            f"{looks.get('accepted', 0)}, filed {looks.get('filed', 0)}, fixed "
            f"{looks.get('fixed', 0)}, open {looks['open']} (seen share "
            f"{_num(looks['seen_share'])}, over {looks['n']}).",""")],
    "tests/test_land.py": [(
    """        "- ESCALATED: look: the empty state reads bare\\n  - RISK: low: a new user sees a blank page\\n\"""",
    """        "- ESCALATED: look: the empty state reads bare\\n"
            "  - RISK: low: a new user sees a blank page\\n\"""")],
    }
    for f, pairs in edits.items():
        p = Path(f); t = p.read_text()
        for a, b in pairs:
            assert a in t, (f, a[:50]); t = t.replace(a, b, 1)
        p.write_text(t)
    EOF
    uv run --group dev ruff format scripts plugins/factory/scripts tests >/dev/null; uv run --group dev ruff check scripts plugins/factory/scripts tests 2>&1 | tail -3
Exit: 0
Output:
    All checks passed!
    [This command modified 4 files you've previously read: scripts/factory_records.py, scripts/retro.py, tests/test_land.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 83

Command:
    grep -n "look\|Reconsider\|PERSON\|SHOWN\|ESCALATED" plugins/factory/agents/approver.md plugins/factory/prompts/approve.md plugins/factory/prompts/common.md 2>/dev/null | head -50
Exit: 0
Output:
    plugins/factory/agents/approver.md:42:`→ nit:` or `→ dropped:`, and one missing from `notes.md` is a look (below) naming the nit.
    plugins/factory/agents/approver.md:44:**ESCALATE** when a person needs to look before anything else happens: a Critical or High finding
    plugins/factory/agents/approver.md:53:**What the person already approved is no look.** A published interface the approved spec's
    plugins/factory/agents/approver.md:60:destructive operation and a secret stay looks, whatever the spec says. A requirement a sound
    plugins/factory/agents/approver.md:61:`checks.md` section proves has its test: no look and no ESCALATE on that ground.
    plugins/factory/agents/approver.md:78:- `- ESCALATED: D<n>: <why only the person can decide>` when the person must decide it before
    plugins/factory/agents/approver.md:88:intent `closes:` an issue: the prompt says when, and then each default is SETTLED or ESCALATED. A
    plugins/factory/agents/approver.md:93:`## Reconsider the approach` section saying what kept coming back, round to round, and whether the
    plugins/factory/agents/approver.md:109:  then each open default's `- SETTLED:`, `- CONFIRM:` or `- ESCALATED:` line (above).
    plugins/factory/agents/approver.md:112:  - `- ESCALATED: gate: <why>` for something a green `[commands] check` on the change would show is
    plugins/factory/agents/approver.md:115:  - `- ESCALATED: look: <what to look at> — <why>` for anything else the person must look at: a
    plugins/factory/agents/approver.md:124:  person can't clear without a rebuild, so give each its line, and keep `## Reconsider the
    plugins/factory/agents/approver.md:125:  approach` for a run that can't converge. That section is filed as one more look, its text the
    plugins/factory/agents/approver.md:127:- **For the person at ship**: what to look at first in the diff, and each published interface
    plugins/factory/prompts/common.md:22:Weigh each open default in decisions.md, ${ids}, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the spec, the code or a round answers it>`; `- CONFIRM: D<n>: <what the build assu
    plugins/factory/prompts/common.md:26:Weigh each open default in decisions.md, ${ids}, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the spec, the code or a round answers it>`, or `- ESCALATED: D<n>: <why only the p
    plugins/factory/prompts/common.md:30:These have no options yet: ${ids}. Under the ESCALATED line of each you escalate, give two to four indented `  - OPTION: <option> — <pros and cons>` lines, the default first, then one `  - WHY: <why the

### Call 84

Command:
    sed -n "$(grep -n 'def test_the_approver_raises_a_look_only_for_what_no_one_approved' tests/test_skills.py | cut -d: -f1),+70p" tests/test_skills.py
Exit: 0
Output:
        assert "with its `- OPTION:` and `- WHY:` lines as the ledger holds them" in assumed


    def test_ship_shows_carried_defaults() -> None:
        """202 R11: ship still shows every unticked default (`assumed.md` since 254), with the
        approver's CONFIRM reason beside a carried one (`factory.md`), and says the approval confirms
        it."""
        flat = " ".join((ROOT / "skills" / "ship" / "factory.md").read_text(encoding="utf-8").split())
        assumed = " ".join((ROOT / "skills" / "ship" / "assumed.md").read_text("utf-8").split())
        assert "every decision in `decisions.md` still unticked" in assumed
        assert "`- CONFIRM: D<n>: <reason>`" in flat
        assert "the approval below confirms it" in assumed


    def test_ship_s_assumed_branch_confirms_and_changes_by_the_script() -> None:
        """254 R12: `assumed.md` shows each open default with its alternatives, asks a change again
        with `--changed`, ticks a changed one with the person's words and confirms the rest with
        `--confirmed`, and stops on an open blocking line; `factory.md` no longer says it twice, and
        `SKILL.md` names the pieces."""
        steps = _steps("ship", "assumed.md")

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/approver.md"); t = p.read_text()
    pairs = [
    ("""When in doubt, ESCALATE: a person's minute is cheaper than a wrong change on `main`.
    """,
    """**Information is no reason to escalate.** An ESCALATE carries only choices the person makes. What
    they need only see (a question's wording to read, where a reading comes from, a cause written up
    with no fix, a test that leans on the session's settings) never makes the decision ESCALATE: give
    it on the decision, READY or ESCALATE, as a `- SHOWN:` line (below), which the landing shows and
    its yes records as seen. An open finding of any severity is never a SHOWN line: it is a look the
    person decides, to accept as built, file in the register or send back for a fix. A check only the
    person can run is a `- PERSON:` line (below), shown by the landing as a person's step, never a
    look. What escalates still escalates: an open Critical or High finding, a disagreement, a
    departure from the spec, a requirement with no test that would fail without it, a destructive
    operation, a secret, or a published interface the person hasn't approved.

    When in doubt, ESCALATE: a person's minute is cheaper than a wrong change on `main`.
    """),
    ("""  - `- ESCALATED: look: <what to look at> — <why>` for anything else the person must look at: a
        Critical or High finding still open, a disagreement, a departure from the spec, a requirement
        with neither a test that would fail without it nor a `checks.md` check that proves it (only a
        revert could fail it), or what touches a destructive operation, a secret or a published interface the
        person hasn't approved. Start with its target, the file, function or contract to see
        (`scripts/drafts.py: purge()`), then ` — ` and why it needs their eyes. The person
        acknowledges it in `/sdlc-factory:decide`, where the question names that target.
    """,
    """  - `- ESCALATED: look: <what to look at> — <why>` for anything else the person must decide: a
        Critical or High finding still open, a disagreement, a departure from the spec, a requirement
        with neither a test that would fail without it nor a `checks.md` check that proves it (only a
        revert could fail it), or what touches a destructive operation, a secret or a published interface the
        person hasn't approved; any other open finding you won't let land unseen, a Medium among them,
        the same way. Start with its target, the file, function or contract to see
        (`scripts/drafts.py: purge()`), then ` — ` and why it needs their choice. Straight under it,
        indented, give its risk, `  - RISK: <critical|high|medium|low>: <what breaks if it is wrong>`:
        the finding's own severity when it is one of the four, else your judgement. A look with no
        risk the script reads is asked again, once. The person decides it in `/sdlc-factory:decide`,
        where the question names that target and its risk, and offers to accept it as built, file it
        in the register, or send it back for a fix.
    """),
    ("""  An open ledger line keeps its own form (above). A reason with no line of its own is one the
      person can't clear without a rebuild, so give each its line, and keep `## Reconsider the
      approach` for a run that can't converge. That section is filed as one more look, its text the
      section's first sentence, so make that sentence the one the person most needs to read.
    """,
    """  An open ledger line keeps its own form (above). A reason with no line of its own is one the
      person can't clear without a rebuild, so give each its line, and keep `## Reconsider the
      approach` for a run that can't converge. That section asks for a restart: it is filed as a
      blocking line whose options are `restart` and `keep as built`, its text the section's first
      sentence, so make that sentence the one the person most needs to read.
    - **What the person should see at the landing**, on either decision, one line each:
      `- SHOWN: <what> — <why it is worth seeing>`. Information only, never a reason to escalate and
      never an open finding: the landing's question shows it, and its yes records it as seen.
    - **A check only the person runs** that the builder's reports didn't name, one line each:
      `- PERSON: <what, who runs it>`. The landing shows it among the person's steps, never as a look.
    """),
    ]
    for a, b in pairs:
        assert a in t, a[:60]; t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    wc -l plugins/factory/skills/decide/SKILL.md
Exit: 0
Output:
         175 plugins/factory/skills/decide/SKILL.md

### Call 86

Command:
    grep -n "def test_decide_names_what_a_look_asks_to_see" -A40 tests/test_skills.py; grep -n "def test_decide_asks_each_look_and_runs_nothing_for_a_gate" -A30 tests/test_skills.py
Exit: 0
Output:
    2258-    """137 R12: ship shows a settled line as its own list with its reason, and each open default
    2259-    with its alternatives (`assumed.md` since 254, for a run with or without its decision)."""
    2260-    flat = " ".join((ROOT / "skills" / "ship" / "factory.md").read_text(encoding="utf-8").split())
    2261-    assert "`- [x] … → settled by the approver: <reason>`" in flat
    2262-    assert "neither decided nor assumed, never an open item and never the person's word" in flat
    2263-    assumed = " ".join((ROOT / "skills" / "ship" / "assumed.md").read_text("utf-8").split())
    2264-    assert "with its `- OPTION:` and `- WHY:` lines as the ledger holds them" in assumed
    2265-
    2266-
    2267-def test_ship_shows_carried_defaults() -> None:
    2268-    """202 R11: ship still shows every unticked default (`assumed.md` since 254), with the
    2269-    approver's CONFIRM reason beside a carried one (`factory.md`), and says the approval confirms
    2270-    it."""
    2271-    flat = " ".join((ROOT / "skills" / "ship" / "factory.md").read_text(encoding="utf-8").split())
    2272-    assumed = " ".join((ROOT / "skills" / "ship" / "assumed.md").read_text("utf-8").split())
    2273-    assert "every decision in `decisions.md` still unticked" in assumed
    2274-    assert "`- CONFIRM: D<n>: <reason>`" in flat
    2275-    assert "the approval below confirms it" in assumed
    2276-
    2277-

### Call 87

Command:
    grep -n "def test_look_seen_is_the_old_decide_answer" -A25 tests/test_modules.py; grep -n "seen" .sdlc/work/465-escalate-carries-only-choices/spec.md
Exit: 0
Output:
    2176-    "DECISION: ESCALATE\n\n- ESCALATED: look: no risk\n- RISK: high: not under it\n"
    2177-    "- ESCALATED: look: a bad word\n  - RISK: severe: x\n\n## Reconsider the approach\n\nSplit.\n",
    2178-    "DECISION: READY\n\n- SHOWN: one — why\n  - SHOWN: two — deeper\n- `SHOWN: three — x`\n"
    2179-    "- SHOWN: four — wraps\n    onto a line\n- SHOWN: one — why\n",
    2180-]
    2181-
    2182-
    21:- `/sdlc-factory:decide` answers a look with `seen` or with words of the person's own.
    22:- Today autopilot answers every look `seen` (`autopilot_answer()`, `LOOK_SEEN`). It lands an ESCALATE unless the approver asks to reconsider the approach or gives a `gate` reason (`hold_causes()`).
    32:R3. The landing shows SHOWN lines, and its yes records them as seen:
    35:- `land_question()` adds the clause `its approver's notes seen as shown`, only when some change in the batch has one.
    54:`seen` is offered no more. `test_ask_gives_each_look_its_risk_and_choices` (tests/test_factory_decisions.py) fails otherwise.
    66:R8. A current look answered `fix: <words>` is an answer the build doesn't follow yet. `unbuilt_answers()` treats it as `changed` until a `done` patch round's report holds `- BUILT: D<n>`. Until then, `ask --answered` says `rebuild`, `pat
    74:- A reconsider look line from before this change, answered `seen`, still clears the section.
    90:R13. Old ledgers still read. A look line answered `seen`, or answered with other words, in a ledger written before this change is still cleared by `reading()` and `read_ledger()`. `autonomy_counts()` counts look marks as follows:
    91:- Old answers: `seen` and `checked`.
    109:R16. `plugins/factory/skills/decide/SKILL.md` asks a look with its risk and its three choices, and offers no `seen`. It asks the reconsider line as `restart` or `keep as built`, showing the whole section, and names `restart` among the `
    123:- `- SHOWN: <what> — <why>`, on either decision: information for the landing. It needs no answer and has no ledger line. `decision.md` itself is its record until the landing's commit says it was seen.
    136:decide's Step 3 `Edit` writes these, as it writes every answer today. Any other answer reads as accepted, the way a legacy `seen` or a person's own words do.
    182:- **Autopilot answering an actionable look `accepted as built`**, today's `seen` under a new name. The intent rules this out: an actionable look is the person's choice.

### Call 88

Command:
    sed -n 40,140p .sdlc/work/465-escalate-carries-only-choices/spec.md
Exit: 0
Output:
    **What the approver writes, by kind.** `decision.md` gains two line shapes, and the look's meaning narrows:

    - `- SHOWN: <what> — <why>`, on either decision: information for the landing. It needs no answer and has no ledger line. `decision.md` itself is its record until the landing's commit says it was seen.
    - `- ESCALATED: look: <target> — <why>` with `  - RISK: <severity>: <what breaks if it is wrong>` under it: an actionable look. The kinds that must escalate are unchanged: an open Critical or High finding, a disagreement, a departure from t
    - `- PERSON: <step>`: a check only the person runs, which the builder's reports didn't name.
    - `## Reconsider the approach`: unchanged in `decision.md`, filed now as a blocking line whose options are a restart or keeping the build.

    **Reading.** `factory.py` gets `shown_items()`, `look_risk()` (read straight after each reason line in `escalation_reasons()`), and the reconsider line's currency, which generalises `look_current()` to approver-sourced lines. `escalation_re

    **Filing.** `cmd_decisions()` keeps filing looks once a round, now with their `RISK` sub-line. It files the reconsider section as a blocking line with fixed `- OPTION:` lines, where the `- WHY:` line points to the section in `decision.md`.

    - `accepted as built` (`LOOK_ACCEPTED`)
    - `file as seed: <title>` or `file as bug: <severity>: <paths>: <title>` (`LOOK_FILE_RE`)
    - `fix: <words>` (`LOOK_FIX_RE`)

    decide's Step 3 `Edit` writes these, as it writes every answer today. Any other answer reads as accepted, the way a legacy `seen` or a person's own words do.

    **Deciding.** `cmd_ask()` adds `risk` and `choices` to look items, and `restart` to `next`. The decide skill's three look answers fit `AskUserQuestion`'s two to four. `file it` and `fix it` then ask for their words as text, before the WAIT,

    **Building a fix.** `unbuilt_answers()` and `factory_records.unbuilt()` include a current look answered `fix:`. The patch round (456) then builds it from the look's text and the person's words through `patch_offer()`'s `answers`, with no ne

### Call 89

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/decide/SKILL.md"); t = p.read_text()
    pairs = [
    ("""escalates the rest, with any other reason it escalates for: a `look`, filed in the
    ledger for the person to acknowledge, or a `gate`, which the hand gate clears once it is green on
    the change as it stands.""",
    """escalates the rest, with any other reason it escalates for: a `look`, filed in the
    ledger for the person to decide (accept it as built, file it in the register, or send it back for
    a fix), a request to reconsider the approach, filed as a blocking line asking for a restart, or a
    `gate`, which the hand gate clears once it is green on the change as it stands. What the approver
    only shows (`- SHOWN:`) is no item here: the landing shows it."""),
    ("""`items`, each open line in id order (`id`, `kind`, `source`, `reply`, `question`, `options`, `why`,
    `escalated`, `confirm`), `settled`,""",
    """`items`, each open line in id order (`id`, `kind`, `source`, `reply`, `question`, `options`, `why`,
    `escalated`, `confirm`, and for a look its `risk` and `choices`), `settled`,"""),
    ("""- A `look` item (`kind: look`, the approver's reason in `question`, its `reply` `decision.md`): read
      the decision around it, and ask whether they have looked. The question names what to look at:
      the reason's text before ` — `, the file, function or contract the approver put first (the whole
      reason, when it has no ` — `), then why. Its answers are `seen` and `checked something`, and the
      question says what each means: `seen` records it as acknowledged and accepted as built, without
      claiming they verified anything; `checked something` records what they verified, so for it, ask
      what they checked, as text. A look is never answered for them, and never by an agent. The
      approver's `## Reconsider the approach` section is filed as one of them, its question
      `reconsider the approach — <the section's first sentence>`: show the whole section with it.
    """,
    """- A `look` item (`kind: look`, the approver's reason in `question`, its `reply` `decision.md`): read
      the decision around it, and ask what to do with it. The question names what to look at: the
      reason's text before ` — `, the file, function or contract the approver put first (the whole
      reason, when it has no ` — `), then why, and its `risk`: the severity and what breaks if it is
      wrong (`risk` null is a look filed before risks, so say none was given). Its answers are the
      three `choices`, in order, each with what it records as its description:
      - `accept as built` records `accepted as built`: the person takes it as it is.
      - `file it` records `file as seed: <title>`, or `file as bug: <severity>: <path>[, <path>…]:
        <title>`, a severity from the process doc's Bugs section: ask which and its words, as text.
        The landing holds it in the change's `entries.md`, and close files it in the register.
      - `fix it` records `fix: <words>`: ask what to change, as text. The build doesn't follow it yet,
        so `ask --answered` says `rebuild`, and a patch round builds it.

      A look is never answered for them, and never by an agent; autopilot leaves it for them too.
    - The approver's `## Reconsider the approach` line (`kind: blocking`, its `source` the approver's,
      its question `reconsider the approach — <the section's first sentence>`): show the whole section
      from `decision.md` with it. Its answers are its two options, `restart`, which sends the change
      back for another build from its spec, and `keep as built`, which keeps the build and its other
      answers.
    """),
    ("""  read it yet. Show its words and who raised it, and ask whether they have read it, as a look is
      asked: `seen`, or their own words on it, as text.""",
    """  read it yet. Show its words and who raised it, and ask whether they have read it: `seen`, or
      their own words on it, as text."""),
    ("""A look's answer is `→ decided: seen`, or the words they gave for what they checked; a finding's is
    `→ decided: seen`, or the words they gave on it.""",
    """A look's answer is exactly what its choice records: `accepted as built`, `file as seed: <title>`,
    `file as bug: <severity>: <path>[, <path>…]: <title>`, or `fix: <words>`; a finding's is `seen`, or
    the words they gave on it."""),
    ("""- `gate`: every item is answered, and a `gate` reason isn't cleared yet.""",
    """- `restart`: the person asked to reconsider the approach. Run `then`, `/sdlc-factory:build NNN`:
      it sends the change back for another build from its spec, never a patch round.
    - `gate`: every item is answered, and a `gate` reason isn't cleared yet."""),
    ]
    for a, b in pairs:
        assert a in t, a[:60]; t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    grep -n "restart\|\"next\"\|next =" plugins/factory/scripts/factory.py | grep -n "next" | head -20
Exit: 0
Output:
    25:2418:    if refusal or state.get("next") != "stop" or state.get("way") != REASK:
    31:2630:    first = restart["round"] if restart else next_first(folder)
    77:4492:            out["next"] = "decide"
    80:4495:            out["next"], out["then"] = "restart", f"/sdlc-factory:build {number}"
    81:4498:            out["next"], out["then"] = "rebuild", f"/sdlc-factory:build {number}"
    82:4500:            out["next"], out["then"] = "gate", f"sdlc.py gate {number}"
    83:4502:            out["next"] = "ship"
    84:4699:    same = old and old["step"] == out["next"] and old["round"] == out.get("round")
    85:4702:    if out["next"] in PAUSES and old:
    86:4721:    out = {"next": "mend", "round": rnd, "limit": old.get("limit"), "role": role,
    87:4743:    step = out["next"]
    88:4755:    step = "mend" if out["next"] == "stop" and out.get("way") == "mend" else out["next"]
    89:4774:    return {"next": step.group(1), "round": int(rnd) if rnd else None, "owed": owed,
    90:5012:        if out["next"] == "stop":
    104:8260:    if state["next"] != "upgrade":
    105:8311:    if state["next"] != "move":
    106:8354:    if state["next"] != "amend":
    128:9231:    out: dict = {"change": folder.name, "round": None, "next": None, "why": None,
    129:9237:        return {**out, "next": "stop", "why": f"no patch round is open: /sdlc-factory:build {num}"}
    130:9241:        return {**out, "next": nxt, "why": state["why"], "recorded": True}

### Call 90

Command:
    grep -n "Escalated\|Person's steps\|Carried forward\|nits\b\|look" plugins/factory/skills/land/SKILL.md | head -40
Exit: 0
Output:
    3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carried o
    83:lines its commit will carry) and `nits` (each agent nit `carry` recorded to file, at most five a
    91:(each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
    92:decisions, `How to recover:` lines and agents' nits to file); and `clear`, true when no change in the batch has a
    156:parse; which autopilot never lands), undone notes, nits to file (and how many fell past the cap of
    170:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    252:  `Raised by: <change>`, ticked `→ nit: <id>`, in its `filed_nits`;
    254:  `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:` lines (its `filed_nits`, ids from the
    263:  spec's Requirements (its `retired_nits`; an id anywhere else retires nothing), and commits with the change's composed message
    264:  (`Retired nits:`, `Carried forward:`, `Dropped:` and `How to recover:` in it, as ship's). The
    266:  seed, the bugs and the nits, in its `Close` commit.

### Call 91

Command:
    sed -n 80,100p plugins/factory/skills/land/SKILL.md; sed -n 150,175p plugins/factory/skills/land/SKILL.md; sed -n 245,270p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
      an approver's nit held there as a `[nit]` with its `Theme:`, `Paths:`, `Cost:`, `Value:` and
      `Raised by: <change>`, ticked `→ nit: <id>`, in its `filed_nits`;
      a dropped one ticked `→ dropped: <reason>`), files each nit to file as a `[nit]` entry with its
      `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:` lines (its `filed_nits`, ids from the
      same `next-entry` call; one already filed for the change is never filed twice), and ticks each
      assumed decision confirmed. Then it sets the impact the person gave, where they gave one, else
      the approver's, runs `sdlc.py ship` (stamped
      shipped, the change's files staged; an untracked file the newest build round's snapshot doesn't
      name, or any with no snapshot, refuses, naming it, as a ship by hand does; one the base
      branch's ignore rules ignore is left in the worktree, neither staged nor counted, here or at
      the record's amend), adds a `Retire`
      line to `entries.md` for each open nit on a `Nits taken in:` line in its intent's Approach or
      spec's Requirements (its `retired_nits`; an id anywhere else retires nothing), and commits with the change's composed message
      (`Retired nits:`, `Carried forward:`, `Dropped:` and `How to recover:` in it, as ship's). The
      change's branch never edits the register: close files what `entries.md` holds, and retires the
      seed, the bugs and the nits, in its `Close` commit.
    - **`stack`**: `resolve <NNN> --onto <onto>`, the change rebased onto the stacked commit of the
      change before it (the base branch's tip for the first), its records amended in first;
      `.sdlc/last-id` settles itself (the higher number).
    - **`resolve`**: the stack conflicts. The resolver, an agent of its own in a fresh session, told

### Call 92

Command:
    grep -rn "fullest\|its agents' nits filed as shown" tests/*.py | head; grep -n "def land_question" -A60 plugins/factory/scripts/landing.py | grep -n "shown\|looks\|nits" 
Exit: 0
Output:
    tests/test_land.py:3845:    assert "its agents' nits filed as shown" in batch["question"]
    tests/test_land.py:3868:        "its undone notes carried or dropped as shown, its agents' nits filed as shown, " in notes
    tests/test_skills.py:973:    assert "its agents' nits filed as shown" in land.split("## Step 2")[1].split("## Step 3")[0]
    tests/test_skills.py:1729:    assert clause in wait, "the question's fullest form names the gate"
    tests/test_skills.py:1971:    """365 R9: the land skill lists the host's probe among Step 1's signals, and Step 2's fullest
    11:1526-    (passed as shown, and run again as stacked, when every change with checks has them `passed`,
    12:1527-    308 R11; else run as shown, and again as stacked), the person's steps (run or confirmed by
    15:1530-    shown, for a host probe's refusal or unread answer approved as shown (365 R9), for the
    16:1531-    dispositions and confirmations, for the agents' nits to file, for the looks filed and the
    35:1550-    parts = ["each shipped with its approver's impact as shown, or the one you give"]
    43:1558-        parts.append("its acceptance checks passed as shown, and run again as stacked")
    46:1561-        parts.append("its acceptance checks run as shown, and again as stacked")
    48:1563-        parts.append("its person's steps run or confirmed by you as shown")
    50:1565-        parts.append(f"its skills' cases run as shown (at most ${_usd(ceiling)}{unknown})")
    56:1571-                     "cases approved as shown")  # fmt: skip
    58:1573-        parts.append("its host probe's refusals approved as shown")

### Call 93

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md"); t = p.read_text()
    old_q = "its agents' nits filed as shown, with how to recover shown,"
    assert t.count(old_q) == 1
    t = t.replace(old_q, "its agents' nits filed as shown, its looks filed as shown, its approver's notes seen as shown, with how to recover shown,")
    pairs = [
    ("""decisions, `How to recover:` lines and agents' nits to file); and `clear`, true when no change in the batch has a
    signal.""",
    """decisions, `How to recover:` lines, agents' nits to file, `Shown at landing:`, the approver's
    `- SHOWN:` notes, information it gives the person to see, which the yes records as seen and the
    commit carries under `Shown at landing:`, and `Looks filed:`, each look the person answered `file
    as seed: …` or `file as bug: …` in `/sdlc-factory:decide`, with the entry it is held as); and
    `clear`, true when no change in the batch has a signal (a change with `- SHOWN:` notes has the
    `shown` signal, so the person sees them)."""),
    ("""  same `next-entry` call; one already filed for the change is never filed twice), and ticks each
      assumed decision confirmed.""",
    """  same `next-entry` call; one already filed for the change is never filed twice), holds each look
      the person answered `file as …` there too, a seed as an `[idea]` and a bug with its `Severity:`
      and `Paths:` (a bug with a severity the process doc doesn't name, or no paths, held as a seed
      saying why; one already held for the change and its `D<n>` never held twice; each named with
      its entry id under `Carried forward:`), and ticks each assumed decision confirmed."""),
    ]
    for a, b in pairs:
        assert a in t, a[:60]; t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    grep -n "def land_question" -A75 plugins/factory/scripts/landing.py | sed -n 55,75p
Exit: 0
Output:
    1571-                     "cases approved as shown")  # fmt: skip
    1572-    if any(c.get("probe") for c in batch):
    1573-        parts.append("its host probe's refusals approved as shown")
    1574-    undone = any(c["undone"] for c in batch)
    1575-    assumed = any(c["assumed"] for c in batch)
    1576-    filed = [kind for kind in ("bug", "nit")
    1577-             if any(kind in u for c in batch for u in c["undone"])]  # fmt: skip
    1578-    notes = (
    1579-        "its undone notes carried, filed as bugs or nits, or dropped" if len(filed) == 2
    1580-        else f"its undone notes carried, filed as {filed[0]}s or dropped" if filed
    1581-        else "its undone notes carried or dropped"
    1582-    )  # fmt: skip
    1583-    if undone and assumed:
    1584-        parts.append(f"{notes} and its assumed decisions confirmed as shown")
    1585-    elif undone:
    1586-        parts.append(f"{notes} as shown")
    1587-    elif assumed:
    1588-        parts.append("its assumed decisions confirmed as shown")
    1589-    if any(c.get("nits") for c in batch):
    1590-        parts.append("its agents' nits filed as shown")

### Call 94

Command:
    grep -n "acknowledge\|look\b\|looks\b\|\`seen\`\|Reconsider\|reconsider" docs/REFERENCE.md | head -40; echo ---; grep -n "acknowledge\|look\b\|looks\b\|\`seen\`\|Reconsider\|reconsider\|debt_weights\|look =" plugins/factory/README.md | head -40
Exit: 0
Output:
    2631:*Reconsider the approach* section name one of the spec's requirement ids as a whole word (a ledger
    ---
    139:  weighed and why it chose the default, asked in a dialog with the default first, and each `look`
    140:  the approver escalated for (its `## Reconsider the approach` note one of them), naming what to
    141:  look at (`seen`, acknowledged and accepted as built,
    142:  or what you checked). The approver files no look for a published interface you already approved
    292:- **`/sdlc-factory:review [paths…]`**: has the code and security reviewers look at code no change
    579:  ESCALATE and say, under `## Reconsider the approach`, what kept coming back.
    585:  ESCALATE, naming under `## Reconsider the approach` the next step it would take: a requirement to
    713:ESCALATE whose only reasons are answers to build (nothing open, no `## Reconsider the approach`),
    860:at `test`, `/sdlc-factory:decide` asks it as it asks a look, `seen` or your words, and an answer
    874:| `reviewer-ui` | how the change looks: theme fit, spacing, contrast, overflow at phone width, from screenshots | no |
    933:recommends, naming why, when the approver wrote `## Reconsider the approach`, the rounds ran out,
    1004:                                process the agent left running can write after the second look
    1202:[autopilot.debt_weights]                   # each call's weight in review debt
    1204:look = 2                                   # a look taken as seen
    1293:a look as seen, a blocking call with its raiser's first option (`answer --by autopilot`), each
    1337:approver's ESCALATE that asks to reconsider the approach or gives a `gate` reason; an open default
    1355:(`[autopilot.debt_weights]`), and change risk sums each landed change's signal kinds' weights
    1444:(`escapes`), the slice of code to look at (`slice`), a report folder (`report-dir`) and the eval's

### Call 95

Command:
    sed -n 995,1060p docs/REFERENCE.md; echo ----; sed -n 1968,1978p docs/REFERENCE.md; echo ----; sed -n 2395,2405p docs/REFERENCE.md
Exit: 0
Output:
    as run, verdict or decision lines, an arbiter's unread answers and the rest), a mend with two causes
    counted under each and a mend recorded before causes were (no line) as `unknown`, and `by_role`,
    the same mends by the role mended; each commonest first. `looks`: `seen` (answered `seen`),
    `checked` (any other answer) and `open`, with
    `seen_share`. `overturned` has no count: no record holds an approver's settled call the person
    overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is.
    `autopilot_overturned` counts autopilot's calls, each `D<n>` its change's `runs/autopilot.md`
    records as `decided by autopilot:` (the last line for an id), by the landed ledger's line for it:
    ----
      `tell` does.
    - **Findings.** What an agent tells the person at once, asking nothing, is a `- FINDING: <text>`
      line in its reply. Any of the builder, a reviewer, the behaviour check or the arbiter may write
      one, and `decisions` files each once by its text as `- [ ] D<n> (<source>, finding): <text>`,
      a fourth kind beside `blocking`, `default` and `look`. It stops nothing and is never pending,
      assumed or a reason. `verdicts` lists the open ones in `findings`, the supervisor reports each
      when first seen, and the board and `status` show `read finding D<n>` under Needs you. Only the
      person clears one, by ticking it: at `build` through `tell NNN --to D<n>`, at `test` through
      `/sdlc-factory:decide`, `seen` or their words.
    - **Requirements added.** At Tier 2, a direction asking for what no numbered requirement covers
      comes back as a blocking decision offering `add a requirement: <words>`. The person's answer

### Call 96

Command:
    git diff scripts/retro.py; grep -n "LOOK_ASKED\|def autonomy_counts" -A3 scripts/factory_records.py | head -40
Exit: 0
Output:
    --
    1699:    looks = dict.fromkeys((*LOOK_ASKED, "open", "autopilot"), 0)
    1700-    by_id = {}
    1701-    ledger_lines = (show(LEDGER_FILE) or "").splitlines()
    1702-    said_reasons = ledger_reasons(ledger_lines)
    --
    1744:        if mark in ("answered", "kept", "changed", *LOOK_ASKED):
    1745-            asked(e)
    1746-    mends = {"build": 0, "landing": 0}
    1747-    said = {}
    --
    1780:LOOK_ASKED = ("seen", "checked", "accepted", "filed", "fixed")
    1781-
    1782-
    1783-def look_mark(box: str, answer: str) -> str:
    --
    1785:    `LOOK_ASKED`'s word for the answer, `checked` for words of the person's own."""
    1786-    if box == " ":
    1787-        return "open"
    1788-    if answer == LOOK_SEEN:

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); t = p.read_text()
    pairs = [
    ("""an ESCALATE at `test`, `decide D<n>`, `confirm N defaults`, `reconsider the
    approach` (its `decision.md` holds that section, until the person acknowledges the look it is
    filed as, `reconsider the approach — <the section's first sentence>`), `acknowledge D<n>` for each
    `look` the approver escalated for (`- ESCALATED: look: <what to look at> — <why>`, filed in the
    ledger as `(approver round <R>, look)`, its decide question quoting the target before ` — `),""",
    """an ESCALATE at `test`, `decide D<n>`, `confirm N defaults`, `reconsider the
    approach` (its `decision.md` holds that section, until the person answers the blocking line it is
    filed as, `(approver round <R>, blocking): reconsider the approach — <the section's first
    sentence>`, `restart` or `keep as built`; answered `restart`, the change needs `restart it:
    /sdlc-factory:build NNN`, which sends it back for another build from its spec, never a patch
    round), `decide D<n>` for each `look` the approver escalated for (`- ESCALATED: look: <what to
    look at> — <why>`, its risk under it, `  - RISK: <critical|high|medium|low>: <what breaks if it
    is wrong>`, filed in the ledger as `(approver round <R>, look)` with that `RISK` line, its decide
    question quoting the target before ` — ` and its risk, and offering `accept as built`, recorded
    `accepted as built`, `file it`, recorded `file as seed: <title>` or `file as bug: <severity>:
    <path>[, <path>…]: <title>`, which the landing holds in the change's `entries.md` for close to
    file, or `fix it`, recorded `fix: <words>`, which a patch round builds; a look answered `seen`
    before these choices still reads as answered),"""),
    ("""an ESCALATE at `test` while its ledger holds an unticked line, a look is unacknowledged (its
    reconsider note's among them), a gate reason isn't green,""",
    """an ESCALATE at `test` while its ledger holds an unticked line, a look is undecided, its
    reconsider line unanswered or answered `restart`, a gate reason isn't green,"""),
    ("""An escalation whose every reason is cleared (each ledger line ticked, each look acknowledged in
    `/sdlc-factory:decide`, each gate reason by a current green hand gate)""",
    """An escalation whose every reason is cleared (each ledger line ticked, each look decided in
    `/sdlc-factory:decide`, each gate reason by a current green hand gate)"""),
    ("""`looks`: `seen` (answered `seen`),
    `checked` (any other answer) and `open`, with
    `seen_share`.""",
    """`looks`: `seen` (answered `seen`,
    the answer before 465), `checked` (words of the person's own), `accepted` (`accepted as built`),
    `filed` (`file as …`), `fixed` (`fix: …`), `open` and `autopilot` (a look autopilot answered
    before it stopped answering any), with `seen_share`, over every answer but `open` and
    `autopilot`."""),
    ("""  `/sdlc-factory:decide`, `seen` or their words.
    """,
    """  `/sdlc-factory:decide`, `seen` or their words.
    - **What the approver shows, and what it asks.** An ESCALATE carries only choices the person makes.
      Information the person need only see is a `- SHOWN: <what> — <why>` line on the approver's
      decision, READY or ESCALATE, never a reason to escalate: an ESCALATE whose only reasons are
      SHOWN lines is mended once, as one with no reason. The landing lists them under `Shown at
      landing:`, a change with any carries the `shown` signal so the batch never passes itself, its
      question says `its approver's notes seen as shown`, and its commit keeps them under `Shown at
      landing:`. An open finding of any severity is never a SHOWN line: it is a look, with its risk,
      that the person decides. A look the person answered `file as seed: …` or `file as bug: …` is
      listed under `Looks filed:` at the landing, its question says `its looks filed as shown`, and
      its yes holds it in the change's `entries.md`, once for the change and its `D<n>`, a bug with
      a severity the process doc doesn't name or no paths held as a seed saying why, close filing it
      in the register. A check only the person runs is the approver's `- PERSON: <step>` line, shown
      among the landing's person's steps. Autopilot never answers a look or a reconsider line, holds
      a change with an open look (`a look only the person answers: D<n>`), and lands SHOWN notes as
      its own call, `Sdlc-Landed: by=autopilot`.
    """),
    ]
    for a, b in pairs:
        assert a in t, a[:60]; t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    sed -n 132,146p plugins/factory/README.md; sed -n 855,864p plugins/factory/README.md; sed -n 1198,1206p plugins/factory/README.md; sed -n 1288,1296p plugins/factory/README.md; sed -n 1333,1340p plugins/factory/README.md
Exit: 0
Output:
    look = 2                                   # a look taken as seen
    blocking = 3                               # a blocking call answered with its recommendation
    spec = 2                                   # a spec copied unseen
    `opened_by: autopilot`; and
    lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    waiting up to `wait` minutes for a change nearly ready when landing them together saves a run.

    **No WAIT stops it, and none of its calls is yours.** An open default is answered as its default,
    a look as seen, a blocking call with its raiser's first option (`answer --by autopilot`), each
    ticked `→ decided by autopilot:`, each in the change's `runs/autopilot.md` and the run's
    `escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`. `--by autopilot` is
    refused to any process but the run's own children, which the lock tells (`autopilot_running()`).
    later steps would run; a change touching a path in `guards` (unset, the policy and review docs,
    `[review] irreversible` and `[review] sensitive`); one any agent's reply says can only
    be built by breaking a contract (`- CONTRACT:`) or would be far simpler with one relaxed
    (`- RELAX:`), which the spec-writer, builder and approver are asked for only under autopilot; an
    approver's ESCALATE that asks to reconsider the approach or gives a `gate` reason; an open default
    a reviewer or the approver raised that no later builder round says it built (`- BUILT: D<n>`,
    outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check`
    excludes or the train stops on; one with an acceptance check the read-only list refuses, or with

### Call 98

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); t = p.read_text()
    pairs = [
    ("""  weighed and why it chose the default, asked in a dialog with the default first, and each `look`
      the approver escalated for (its `## Reconsider the approach` note one of them), naming what to
      look at (`seen`, acknowledged and accepted as built,
      or what you checked).""",
    """  weighed and why it chose the default, asked in a dialog with the default first, and each `look`
      the approver escalated for, naming what to look at and its risk (`- RISK: <critical|high|medium|
      low>: <what breaks>`), with three choices: `accept as built`, `file it` (a seed or a bug the
      landing holds for close to file in the register) or `fix it` (your words, which a patch round
      builds). Its `## Reconsider the approach` note is asked as `restart` (another build from the
      spec, `/sdlc-factory:build NNN`) or `keep as built`. What the approver only shows you
      (`- SHOWN:`) asks nothing: the landing shows it, under `Shown at landing:`, and its yes records
      it as seen; a check only you can run is its `- PERSON:` line, among the landing's person's
      steps."""),
    ("""at `test`, `/sdlc-factory:decide` asks it as it asks a look, `seen` or your words,""",
    """at `test`, `/sdlc-factory:decide` asks whether you have read it, `seen` or your words,"""),
    ("""look = 2                                   # a look taken as seen
    """,
    """look = 2                                   # unused since autopilot stopped answering looks:
                                               # no call of autopilot's carries it any more
    """),
    ("""An open default is answered as its default,
    a look as seen, a blocking call with its raiser's first option""",
    """An open default is answered as its default,
    a blocking call with its raiser's first option"""),
    ("""`escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`.""",
    """`escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`, the approver's `- SHOWN:`
    notes landed as its call. A look and a reconsider line are yours alone: autopilot never answers
    one, and holds a change with an open look (`a look only the person answers: D<n>`)."""),
    ]
    for a, b in pairs:
        assert a in t, a[:60]; t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    grep -n "acknowledge" plugins/factory/README.md docs/*.md plugins/factory/skills/*/*.md plugins/factory/agents/*.md skills/*/*.md README.md | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 99

Command:
    grep -rn "look as seen\|looks as seen\|answered \`seen\`\|LOOK_SEEN\|decided: seen" --include=*.md --include=*.py . | grep -v "^./.sdlc/work/\|^./.claude" | head -30
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md

### Call 100

Command:
    git grep -n "look as seen\|looks as seen\|answered \`seen\`\|LOOK_SEEN\|decided: seen" -- . ':!.sdlc/work' | head -30
Exit: 0
Output:
    scripts/factory_records.py:133:LOOK_SEEN = "seen"
    scripts/factory_records.py:1788:    if answer == LOOK_SEEN:
    tests/test_autopilot.py:3314:                    + " → decided: seen\n", encoding="utf-8")  # fmt: skip
    tests/test_board.py:2052:        TICKED + f"- [x] D3 (approver round 1, look): {look} → decided: seen\n",
    tests/test_board.py:3210:    ticked = line.replace("[ ]", "[x]").rstrip() + " → decided: seen\n"
    tests/test_board.py:4913:        "- [x] D2 (code round 1, finding): R4 names no table. → decided: seen\n",
    tests/test_factory_decisions.py:1157:    "- [x] D13 (code round 1, finding): the spec's scope is wide → decided: seen\n"
    tests/test_factory_decisions.py:2513:    "- [x] D7 (approver round 1, look): Check the drawer → decided: seen @ v4\n"
    tests/test_land.py:5675:    ledger.write_text(text.replace("oddly\n", "oddly → decided: seen\n"), encoding="utf-8")
    tests/test_metrics.py:1547:        "# Decisions\n\n- [x] D1 (approver round 1, look): odd → decided: seen\n",
    tests/test_modules.py:1399:    "CONFIRMED", "SUPERSEDED", "LOOK_SEEN", "PURPOSES", "WASTE", "EJECTIONS", "PARTS",
    tests/test_modules.py:2158:    """169 R10, 465 R13, R16: `LOOK_SEEN` is core's own name for the answer the decide skill wrote
    tests/test_modules.py:2163:    assert records.LOOK_SEEN == "seen"
    tests/test_modules.py:2164:    assert f"`→ decided: {records.LOOK_SEEN}`" not in skill
    tests/test_retro.py:3764:- [x] D9 (approver round 1, look): the screenshot → decided: seen
    tests/test_retro.py:3780:        "- [x] D13 (builder round 1, finding): the import path is missed → decided: seen\n"
    tests/test_retro.py:3895:- [x] D7 (approver round 1, look): the screenshot → decided: seen
    tests/test_retro.py:3911:- [x] D17 (code round 1, finding): R2 assumes one draft → decided: seen
    tests/test_retro.py:3941:- [x] D1 (approver round 1, look): old one → decided: seen
    tests/test_skills.py:2252:    assert "→ decided: seen" in flat

### Call 101

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py"); t = p.read_text()
    old1 = '''def test_decide_names_what_a_look_asks_to_see() -> None:
        """182: decide's look question names the look's target and says what each answer records."""
        flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
        assert "names what to look at" in flat and "the reason's text before ` — `" in flat
        assert "`seen` records it as acknowledged and accepted as built" in flat
        assert "`checked something` records what they verified" in flat
    '''
    new1 = '''def test_decide_names_what_a_look_asks_to_see() -> None:
        """182, 465 R16: decide's look question names the look's target and its risk, and says what
        each of its three choices records."""
        flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
        assert "names what to look at" in flat and "the reason's text before ` — `" in flat
        assert "and its `risk`" in flat
        assert "`accept as built` records `accepted as built`" in flat
        assert "`file it` records `file as seed: <title>`" in flat
        assert "`fix it` records `fix: <words>`" in flat
    '''
    old2 = '''def test_decide_asks_each_look_and_runs_nothing_for_a_gate() -> None:
        """145 R12: a look item is asked in a dialog of its own, `seen` or `checked something`, and
        recorded as the person's words; a gate reason is told, never run."""
        flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
        assert "`seen` and `checked something`" in flat
        assert "→ decided: seen" in flat
    '''
    new2 = '''def test_decide_asks_each_look_and_runs_nothing_for_a_gate() -> None:
        """145 R12, 465 R16: a look item is asked in a dialog of its own, its three choices and never
        `seen`; a reconsider line is asked `restart` or `keep as built`; a gate reason is told, never
        run."""
        flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
        assert "`seen` and `checked something`" not in flat
        assert "Its answers are its two options, `restart`" in flat and "`keep as built`" in flat
        assert "- `restart`: the person asked to reconsider the approach." in flat
    '''
    for a, b in ((old1, new1), (old2, new2)):
        assert a in t; t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    grep -n "Reconsider\|acknowledge\|look" tests/test_skills.py | head -40
Exit: 0
Output:
    1691:    assert "## Reconsider the approach" in step3
    1710:    assert "## Reconsider the approach" in approver and "verified.md" in approver
    2203:    ledger line by its id or its `- ESCALATED: D<n>:` line, else `gate:` or `look:`."""
    2207:        and "`- ESCALATED: look: <what to look at> — <why>`" in flat
    2213:def test_the_approver_raises_a_look_only_for_what_no_one_approved() -> None:
    2215:    already cover is named for ship, not filed as a look; the kinds that stay looks stay; each
    2216:    look's reason starts with what to look at."""
    2223:        "proves it (only a revert could fail it), a destructive operation and a secret stay looks"
    2226:    assert "`- ESCALATED: look: <what to look at> — <why>`" in flat
    2239:def test_decide_names_what_a_look_asks_to_see() -> None:
    2240:    """182, 465 R16: decide's look question names the look's target and its risk, and says what
    2243:    assert "names what to look at" in flat and "the reason's text before ` — `" in flat
    2250:def test_decide_asks_each_look_and_runs_nothing_for_a_gate() -> None:
    2251:    """145 R12, 465 R16: a look item is asked in a dialog of its own, its three choices and never

### Call 102

Command:
    uv run --quiet --script scripts/sdlc.py accept -h
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    options:
      -h, --help  show this help message and exit
      --shipping  a step of /sdlc:ship: mark the change as being shipped, for the
                  board

### Call 103

Command:
    uv run --quiet --script scripts/sdlc.py accept 465
Exit: 1
Output:
          "command": "f=plugins/factory/skills/decide/SKILL.md\ntr -s '[:space:]' ' ' < \"$f\" | grep -qF '`accept as built` records `accepted as built`' &&\ntr -s '[:space:]' ' ' < \"$f\" | grep -qF '`file it` records `file as seed: <title>`'
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs say what a look and a shown note are",
          "command": "land=plugins/factory/skills/land/SKILL.md\nref=docs/REFERENCE.md\nreadme=plugins/factory/README.md\ntr -s '[:space:]' ' ' < \"$land\" | grep -qF '`Shown at landing:`, the approver' &&\ntr -s '[:space:]' ' ' < \"$land\" | g
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "problems": []
    }

### Call 104

Command:
    f=plugins/factory/agents/approver.md; for s in 'Information is no reason to escalate' 'An open finding of any severity is never a SHOWN line' '`- SHOWN: <what> — <why it is worth seeing>`' '`- RISK: <critical|high|medium|low>: <what breaks if it is wrong>`' '`- PERSON: <what, who runs it>`' 'That section asks for a restart' 'What escalates still escalates'; do tr -s '[:space:]' ' ' < "$f" | grep -qF "$s" || echo "MISSING: $s"; done
Exit: 0
Output:
    MISSING: `- RISK: <critical|high|medium|low>: <what breaks if it is wrong>`

### Call 105

Command:
    uv run --quiet --script scripts/sdlc.py accept 465 | grep '"passed"'
Exit: 0
Output:
          "passed": true,
          "passed": true,
          "passed": true,
      "passed": true,

### Call 106

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_skills.py tests/test_modules.py tests/test_retro.py tests/test_board.py 2>&1 | tail -25
Exit: 0
Output:
            card = _cards(repo)["040-esc-done"]
            assert card["column"] == "needs-you" and card["answered"] is False
    >       assert card["needs"] == ["reconsider the approach", "read the escalation"], "not filed yet"
    E       AssertionError: not filed yet
    E       assert ['reconsider the approach'] == ['reconsider ...e escalation']
    E
    E         Right contains one more item: 'read the escalation'
    E         Use -v to get more diff

    tests/test_board.py:2044: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[escalation pending-acknowledge pending]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[defaults to confirm-acknowledge pending]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[acknowledge pending-acknowledge pending]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[acknowledge pending-approver decided]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[acknowledge pending-red gate]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[acknowledge pending-held]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[acknowledge pending-its stage's step]
    FAILED tests/test_board.py::test_an_answered_escalation_is_ready_to_ship - As...
    8 failed, 1648 passed, 68 skipped in 329.87s (0:05:29)

### Call 107

Command:
    sed -n 2010,2075p tests/test_board.py; grep -n "def test_a_card_in_two_states_names_the_higher_ones_step" -B60 tests/test_board.py | grep -n "acknowledge" 
Exit: 0
Output:
        "# Decisions\n\n"
        "- [x] D1 (code round 1, default): log the draft id? → settled by the approver: spec R4\n"
        "- [ ] D2 (builder round 1, default): page at 50\n"
        "  - OPTION: 50 — one screen; a second page past it\n"
        "  - WHY: the list view shows 50\n"
    )


    @pytest.mark.portable
    def test_a_ledger_with_alternatives_is_not_garbled(repo) -> None:
        """137 R2 on the board: the indented OPTION and WHY lines are no open box."""
        folder = _escalated(repo, "044-esc-weighed", "test", commit=["src/weighed.py"])
        _write(folder / "decisions.md", WEIGHED)
        card = _cards(repo)["044-esc-weighed"]
        assert card["problems"] == [] and card["needs"] == ["confirm 1 default"], card


    29:1621-    ("escalation pending", "acknowledge pending"):
    32:1624-    ("defaults to confirm", "acknowledge pending"):
    37:1629-    ("acknowledge pending", "gate owed"): "sdlc.py gate 016, once its gate's fault is fixed",

### Call 108

Command:
    grep -n "read the escalation" scripts/sdlc.py scripts/factory_records.py | head; grep -n "def needs_of" scripts/sdlc.py
Exit: 75
Output:
    465-escalate-carries-only-choices: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 109

Command:
    grep -n "read the escalation" scripts/sdlc.py scripts/factory_records.py | head; grep -n "def needs_of" scripts/sdlc.py
Exit: 0
Output:
    scripts/sdlc.py:7666:            needs.append("read the escalation")
    7589:def needs_of(rec: dict) -> list[str]:

### Call 110

Command:
    sed -n 7630,7675p scripts/sdlc.py
Exit: 0
Output:
                needs.append(f"restart it: /sdlc-factory:build {rec.get('id')}")
            # A look is the person's choice to make (465 R11), asked in decide as a blocking line is.
            needs += [f"decide {d['id']}" for d in rec.get("looks") or []]
            reasons = rec.get("reasons") or []
            gate = rec.get("gate") or {}
            green = bool(gate.get("current")) and gate.get("verdict") == "PASS"
            if any(r["kind"] == "gate" for r in reasons) and not green:
                needs.append("gate it green")
            unfiled = any(r["kind"] == "look" and not r.get("filed") for r in reasons)
            if (not reasons and not rec.get("ledger_lines")) or unfiled:
                needs.append("read the escalation")
        elif stage == "plan" and rec.get("tier") == 2 and rec.get("spec_filled"):
            needs.append("approve its spec")
        if stage == "test":
            # An answer the build doesn't follow, READY or ESCALATE alike (456 R5): a patch round
            # builds it, so none is the person's while one runs; a stopped one is.
            patch = rec.get("patch") or {}
            if patch.get("state") == "stopped":
                needs.append(f"patch round {patch['round']} stopped: {patch.get('why')}")
            if (unbuilt := rec.get("unbuilt")) and patch.get("state") != "running":

### Call 111

Command:
    grep -n '"filed"\|\["filed"\]\|filed=' scripts/factory_records.py | head
Exit: 0
Output:
    896:        r | {"filed": r["kind"] == "gate" or r["text"] in filed,
    1303:    ledger_lines += sum(r["kind"] == "reconsider" and r["filed"] for r in read["reasons"])
    1780:LOOK_ASKED = ("seen", "checked", "accepted", "filed", "fixed")
    1793:        return "filed"

### Call 112

Command:
    sed -n 880,905p scripts/factory_records.py
Exit: 0
Output:
            if m.group(4) == "finding":
                # What an agent told the person (378 R7): no decision, never pending or assumed.
                if m.group(1) == " ":
                    found["findings"].append({"id": m.group(2), "by": m.group(3), "text": m.group(5)})
                continue
            found["ledger_lines"] += SETTLED not in line
            if m.group(1) == " ":
                item = {"id": m.group(2), "by": m.group(3), "text": m.group(5)}
                found["pending" if m.group(4) == "blocking" else "assumed"].append(item)
        found["reasons"] = [
            r | {"filed": r["kind"] == "gate" or r["text"] in filed,
                 "cleared": r["kind"] != "gate" and r["text"] in seen}
            for r in given
        ]  # fmt: skip
        # The approver's Reconsider section asks for the approach to be reconsidered only until the
        # person answers its line (262, 465 R9).
        note = reconsider_look("\n".join(lines))
        found["reconsider"] = note is not None and note not in seen
        found["shown"] = shown_items(lines)
        if garbled:

### Call 113

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py"); t = p.read_text()
    old = '''    # 262: filed as a look, it is asked; acknowledged, it leaves Needs you.
        look = "reconsider the approach — The store is wrong."
        _write(folder / "decisions.md", TICKED + f"- [ ] D3 (approver round 1, look): {look}\\n")
        card = _cards(repo)["040-esc-done"]
        assert card["needs"] == ["reconsider the approach", "acknowledge D3"]
        _write(
            folder / "decisions.md",
            TICKED + f"- [x] D3 (approver round 1, look): {look} → decided: seen\\n",
        )
        card = _cards(repo)["040-esc-done"]
        assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True)
    '''
    new = '''    # 262, 465 R9: filed as a blocking restart choice, it is decided; kept as built, it leaves
        # Needs you; answered `restart`, the change needs its restart.
        look = "reconsider the approach — The store is wrong."
        line = f"- [ ] D3 (approver round 1, blocking): {look}\\n"
        _write(folder / "decisions.md", TICKED + line)
        card = _cards(repo)["040-esc-done"]
        assert card["needs"] == ["decide D3", "reconsider the approach"]
        kept = line.replace("[ ]", "[x]").rstrip() + " → decided: keep as built\\n"
        _write(folder / "decisions.md", TICKED + kept)
        card = _cards(repo)["040-esc-done"]
        assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True)
        restart = line.replace("[ ]", "[x]").rstrip() + " → decided: restart\\n"
        _write(folder / "decisions.md", TICKED + restart)
        card = _cards(repo)["040-esc-done"]
        assert card["column"] == "needs-you"
        assert card["needs"] == ["restart it: /sdlc-factory:build 040"]
        # A look line from before 465: decided in decide, and `seen` still clears it.
        _write(folder / "decisions.md", TICKED + f"- [ ] D3 (approver round 1, look): {look}\\n")
        card = _cards(repo)["040-esc-done"]
        assert card["needs"] == ["reconsider the approach", "decide D3"]
        _write(
            folder / "decisions.md",
            TICKED + f"- [x] D3 (approver round 1, look): {look} → decided: seen\\n",
        )
        card = _cards(repo)["040-esc-done"]
        assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True)
    '''
    assert old in t; t = t.replace(old, new, 1); p.write_text(t)
    EOF
    sed -n 1590,1680p tests/test_board.py
Exit: 0
Output:
            pytest.skip(f"{high[0]} and {low[0]} are two readings of one record")
        assert board.next_action(entry) == BOTH.get((high[0], low[0]), high[2])


    @pytest.mark.portable
    def test_a_card_with_a_problem_and_a_decision_names_both(repo) -> None:
        """2026-11-17-57: a `build` card with a reply that won't read and a blocking decision says
        the decision waits too, never only the problem."""
        four = _cards(repo)["004-draft-purge"]
        assert four["problems"] and four["needs"][-1] == "decide D1", four["needs"]
        assert four["next"] == (
            "decide D1 in the session running /sdlc-factory:build 004 (rerun it if that session "
            "ended), and fix what its problems name"
        )


    @pytest.mark.portable
    def test_an_escalation_names_the_decision_it_still_needs_first(repo) -> None:
        """2026-11-17-70: the next step follows the `needs you:` line, so an escalation that still
        needs `decide D2` names it before ship or land; one with nothing to decide names ship."""

### Call 114

Command:
    grep -n '"acknowledge pending"' -A4 tests/test_board.py | head; git diff scripts/board.py
Exit: 0
Output:
         (`PRECEDENCE` and `BOTH` in `tests/test_board.py` pin every pair)."""
    @@ -1220,12 +1221,14 @@ def next_action(entry: dict) -> str:
             return decide
         if step := sdlc.decide_step(entry):
             # An escalation at `test` is answered one item at a time in the factory's `decide`, a
    -        # look acknowledged there too.
    -        seen = [n.removeprefix("acknowledge ") for n in entry["needs"]
    -                if n.startswith("acknowledge ")]  # fmt: skip
    +        # look decided there too (465 R11).
             asked = [n.removeprefix("confirm ") for n in entry["needs"] if n.startswith("confirm ")]
    -        what = " and ".join(filter(None, [", ".join(ids + seen), *asked]))
    +        what = " and ".join(filter(None, [", ".join(ids), *asked]))
             return f"{step} for {what}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
    +    if stage == "test" and (restart := [n for n in entry.get("needs") or []
    +                                        if n.startswith("restart it: ")]):  # fmt: skip
    +        # The approach to reconsider, answered with a restart (465 R9): its build offers it.
    +        return f"{restart[0].removeprefix('restart it: ')} restarts it from its spec"
         if stage == "test" and (entry.get("patch") or {}).get("state") == "running":
             # A patch round under way (456 R5): the factory's, as a landing in flight is.
             return (

### Call 115

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py"); t = p.read_text()
    t = t.replace('''    ("acknowledge pending",
         {"stage": "test", "decision": "ESCALATE", "needs": ["acknowledge D4"]},''', '''    # 465 R11: a look is decided in decide, as a blocking line is.
        ("look pending",
         {"stage": "test", "decision": "ESCALATE", "needs": ["decide D4"]},''')
    t = t.replace('"acknowledge pending"', '"look pending"')
    old = '''@pytest.mark.portable
    def test_a_card_with_a_problem_and_a_decision_names_both(repo) -> None:'''
    new = '''@pytest.mark.portable
    def test_a_restart_the_person_chose_names_its_build() -> None:
        """465 R9: an escalation whose reconsider line the person answered `restart` names the build
        that restarts it, never ship or a patch round."""
        entry = _in_states({"stage": "test", "decision": "ESCALATE",
                            "needs": ["restart it: /sdlc-factory:build 016"]})  # fmt: skip
        assert board.next_action(entry) == "/sdlc-factory:build 016 restarts it from its spec"


    ''' + old
    assert old in t; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    grep -n "acknowledge" tests/test_board.py tests/test_sdlc.py tests/test_factory_loop.py tests/test_metrics.py tests/test_ship_ledger.py tests/test_preflight.py tests/test_land.py tests/test_autopilot.py tests/test_factory_decisions.py | head -20
Exit: 0
Output:
    tests/test_board.py:1574:    # 145 R9: a look to acknowledge, in `decide`; a gate reason alone, by the hand gate.
    tests/test_board.py:3188:    is, never `acknowledge`; once the person answers it the escalation is answered."""
    tests/test_board.py:3195:    assert not any(n.startswith("acknowledge") for n in card["needs"])
    tests/test_sdlc.py:3402:        ({"reasons": [LOOK], "looks": LOOKS}, ["acknowledge D4"]),
    tests/test_sdlc.py:3409:         ["decide D1", "acknowledge D4", "gate it green"]),
    tests/test_sdlc.py:3425:        n.startswith(("decide ", "confirm ", "acknowledge ")) for n in needs
    tests/test_metrics.py:1525:    """145 R14: every reason cleared (a look acknowledged, a gate green by hand) leaves the
    tests/test_land.py:5684:        "D2: acknowledged: seen",
    tests/test_land.py:5688:    assert "  Escalated:\n  - D1: decided: 30 days\n  - D2: acknowledged: seen\n" in batch["shown"]
    tests/test_land.py:5774:    assert card["decision"] == "ESCALATE" and "acknowledge D1" in card["needs"], card
    tests/test_factory_decisions.py:2187:    """145 R11: a look acknowledged in the person's own words is no rebuild."""

### Call 116

Command:
    sed -i '' 's/    # 145 R9: a look to acknowledge, in `decide`; a gate reason alone, by the hand gate./    # 145 R9, 465 R11: a look to decide, in `decide`; a gate reason alone, by the hand gate./' tests/test_board.py; sed -n 5660,5695p tests/test_land.py; sed -n 5760,5780p tests/test_land.py; sed -n 3390,3430p tests/test_sdlc.py; git diff plugins/factory/scripts/landing.py | grep -n "acknowledged" 
Exit: 0
Output:
        ],
        ids=["ledger", "reconsider", "look", "seen", "gate", "gate-green", "gate-stale", "gate-red",
             "all", "unfiled", "old-decision", "ticked"],
    )  # fmt: skip
    def test_needs_of_an_escalation_by_its_reasons(fields, needs) -> None:
        """145 R9: an ESCALATE at `test` needs what its ledger and its reasons still hold, a gate
        reason cleared only by a current green hand gate; one that needs nothing is answered."""
        rec = _rec(stage="test", decision="ESCALATE") | fields
        assert sdlc.needs_of(rec) == needs
        assert sdlc.answered(rec) == (needs == [])
        step = sdlc.decide_step(rec | {"id": "008", "needs": needs})
        assert (step is not None) == any(
            n.startswith(("decide ", "confirm ", "acknowledge ")) for n in needs
        )


    # ---------------------------------------------------------------- opened (162)

    100:-    `D7: acknowledged: <words>`, each `gate` reason `gate: green on the build as it stands
    110:-        said = "acknowledged" if d["kind"] == "look" else "decided"

### Call 117

Command:
    git diff plugins/factory/scripts/landing.py | sed -n 90,125p
Exit: 0
Output:
    @@ -726,9 +799,9 @@ def escalation_lines(root: Path, folder: Path, ledger: list[dict] | None = None)
         for d in factory.read_ledger(folder) if ledger is None else ledger:
             if d["settled"] or d["superseded_by"] or not d["current"] or d["kind"] == "finding":
                 continue
    -        said = "acknowledged" if d["kind"] == "look" else "decided"
    -        lines.append(f"{d['id']}: {said}: {d['answer']}" if d["decided"]
    -                     else f"{d['id']}: not cleared")  # fmt: skip
    +        # A look by its answer (465 R6): accepted as built, filed, or fixed.
    +        said = f"{d['id']}: " if d["kind"] == "look" else f"{d['id']}: decided: "
    +        lines.append(f"{said}{d['answer']}" if d["decided"] else f"{d['id']}: not cleared")
         if any(r["kind"] == "gate" for r in factory.escalation_reasons(folder)):
             state = factory.hand_gate_state(root, folder)
             green = f"gate: green on the build as it stands (attempt {state['attempt']})"
    @@ -760,8 +833,9 @@ def land_shown(batch: list[dict]) -> str:
         R6), each undone note with its disposition,
         each assumed decision with what the build assumed and the approver's reason
         (`_assumed_shown()`), each default the approver settled with its reason, its `How to
    -    recover:` lines, the agents' nits to file, by their `shown` line, and for an escalation how
    -    each of its reasons was cleared."""
    +    recover:` lines, the agents' nits to file, by their `shown` line, the approver's notes

### Call 118

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); t = p.read_text()
    t = t.replace('''        "D2: acknowledged: seen",''', '''        "D2: seen",''', 1)
    t = t.replace('''"  Escalated:\\n  - D1: decided: 30 days\\n  - D2: acknowledged: seen\\n"''', '''"  Escalated:\\n  - D1: decided: 30 days\\n  - D2: seen\\n"''', 1)
    t = t.replace('''"acknowledge D1" in card["needs"]''', '''"decide D1" in card["needs"]''', 1)
    p.write_text(t)
    p = Path("tests/test_sdlc.py"); t = p.read_text()
    t = t.replace('''({"reasons": [LOOK], "looks": LOOKS}, ["acknowledge D4"]),''', '''({"reasons": [LOOK], "looks": LOOKS}, ["decide D4"]),''')
    t = t.replace('''["decide D1", "acknowledge D4", "gate it green"]),''', '''["decide D1", "decide D4", "gate it green"]),''')
    t = t.replace('''n.startswith(("decide ", "confirm ", "acknowledge ")) for n in needs''', '''n.startswith(("decide ", "confirm ")) for n in needs''')
    p.write_text(t)
    EOF
    grep -n "acknowledged: seen\|acknowledge D" tests/*.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 119

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py tests/test_sdlc.py tests/test_land.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_autopilot.py 2>&1 | tail -25
Exit: 0
Output:
            # them again as stacked.
            if n := sum(not c["passed"] for c in parts["checks"]):
                add("checks", f"acceptance checks to run: {n}")
            if n := len(parts["person"]):
                add("person", f"person's steps to run or confirm: {n}")
            # The approver's notes, which only the person's yes records as seen (465 R3): a batch holding
            # one never passes itself.
    >       if n := len(parts["shown"]):
                        ^^^^^^^^^^^^^^
    E       KeyError: 'shown'

    plugins/factory/scripts/landing.py:1451: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[problems-look pending]
    FAILED tests/test_land.py::test_a_carried_fix_it_cant_vouch_for_is_none[unvouched]
    FAILED tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change
    FAILED tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself
    FAILED tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - KeyError: 'shown'
    6 failed, 1634 passed, 68 skipped in 517.95s (0:08:37)

### Call 120

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[problems-look pending]" tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change "tests/test_land.py::test_a_carried_fix_it_cant_vouch_for_is_none[unvouched]" 2>&1 | grep -E "^E |Error|parts\[|def |assert" | head -40
Exit: 0
Output:
    tests/test_board.py:1663: AssertionError
        def test_land_check_signals_or_excludes_a_kept_change(tmp_path, capsys, monkeypatch) -> None:
        def land_signals(
            def add(kind: str, *texts: str) -> None:
            undone = parts["undone"]
            if n := sum(not c["passed"] for c in parts["checks"]):
            if n := len(parts["person"]):
    >       if n := len(parts["shown"]):
    E       KeyError: 'shown'
    plugins/factory/scripts/landing.py:1451: KeyError
        def test_a_carried_fix_it_cant_vouch_for_is_none(tmp_path, capsys, monkeypatch, vouch, ticked):
                assert L.carried_fix(root, folder) is None
        def land_signals(
            def add(kind: str, *texts: str) -> None:
            undone = parts["undone"]
            if n := sum(not c["passed"] for c in parts["checks"]):
            if n := len(parts["person"]):
    >       if n := len(parts["shown"]):
    E       KeyError: 'shown'
    plugins/factory/scripts/landing.py:1451: KeyError

### Call 121

Command:
    grep -n 'parts\["shown"\]\|parts\["filed"\]\|c\["shown"\]\|c\["filed"\]\|\["filed"\]\|\["shown"\]' plugins/factory/scripts/landing.py
Exit: 0
Output:
    653:            part["shown"] = f"filed as a bug, {severity}: {title} ({', '.join(paths)})"
    657:            part["shown"] = f"seed: {title} (proposed as a nit, but {why})"
    662:            part["shown"] = (
    751:        item["shown"] = f"{d['id']}: {d['text']} → {said_as}"
    884:        lines += listed("Agents' nits to file", [n["shown"] for n in c.get("nits") or []])
    888:        lines += listed("Looks filed", [f["shown"] for f in c.get("filed") or []])
    1451:    if n := len(parts["shown"]):
    2277:    nits, looks = parts["nits"], parts["filed"]

### Call 122

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    t = t.replace('    if n := len(parts["shown"]):', '    if n := len(parts.get("shown") or []):', 1)
    t = t.replace('    nits, looks = parts["nits"], parts["filed"]', '    nits, looks = parts["nits"], parts.get("filed") or []', 1)
    p.write_text(t)
    EOF
    sed -n 1180,1225p scripts/board.py
Exit: 0
Output:
            return (
                f"the factory is landing it, at {landing.get('step')}: wait for it, or "
                f"/sdlc-factory:land {entry['id']} if its session ended"
            )
        if stage in CLOSED:
            return f"/sdlc:close {entry['id']}"
        if entry.get("stopped"):
            if mend := sdlc.mend_running(entry):
                # A stop its supervisor is mending (233): the person waits, unless its session ended.
                return (
                    f"the factory is mending the {mend['role']}: wait for it, or "
                    f"/sdlc-factory:build {entry['id']} if its session ended"
                )
            return entry["stopped"]["next"]
        if ids and stage == "build":
            return decide
        if step := sdlc.decide_step(entry):
            # An escalation at `test` is answered one item at a time in the factory's `decide`, a
            # look decided there too (465 R11).
            asked = [n.removeprefix("confirm ") for n in entry["needs"] if n.startswith("confirm ")]

### Call 123

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step tests/test_board.py::test_a_restart_the_person_chose_names_its_build tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_land.py::test_a_carried_fix_it_cant_vouch_for_is_none tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory tests/test_autopilot.py::test_every_signal_has_a_kind 2>&1 | tail -15
Exit: 0
Output:
            )
            assert len(kinds) == len(signals), list(zip(kinds, signals, strict=False))
            assert set(kinds) <= set(L.SIGNAL_KINDS)
    >       assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
    E       AssertionError: every kind reached
    E       assert {'assumed', '...s', 'ci', ...} == {'assumed', '...s', 'ci', ...}
    E
    E         Extra items in the right set:
    E         'shown'
    E         Use -v to get more diff

    tests/test_autopilot.py:312: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - AssertionError...
    1 failed, 238 passed, 68 skipped in 11.41s

### Call 124

Command:
    sed -n 270,312p tests/test_autopilot.py
Exit: 0
Output:
            "closes": {"closes": "12"},
            "undone": {"items": [{"text": "x"}]},
            "checks": {"checks": [{"name": "c"}]},
            "cases": {"scope": ["skills/x"]},
            "ci": {"state": "red", "branch": "main", "sha": "abcdef1234567890", "url": "https://ci/1"},
        }
        kinds: list[str] = []
        signals, _ = L.land_signals(
            folder,
            root,
            "ESCALATE",
            {"land": {"auto": False, "probe": "sh probe.sh {checkout}"}},
            pre,
            unreviewed=None,
            kinds=kinds,
            behind=(25, ["src/a.py"]),
        )
        assert len(kinds) == len(signals), list(zip(kinds, signals, strict=False))
        assert set(kinds) <= set(L.SIGNAL_KINDS)
        assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"

### Call 125

Command:
    sed -n 240,270p tests/test_autopilot.py
Exit: 0
Output:
        state = {"config": _config(), "calls": calls}
        debt = ap.review_debt(state)
        assert debt["spent"] == 1 + 2 + 3 + 2 + 1 and debt["limit"] == 40
        assert debt["by_kind"] == {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}
        heavy = {"config": _config(debt_weights={**ap.DEBT_WEIGHTS, "look": 10}), "calls": calls}
        assert ap.review_debt(heavy)["spent"] == 1 + 10 + 3 + 2 + 1, "a weight is read"


    def test_every_signal_has_a_kind(tmp_path, capsys, monkeypatch) -> None:
        """R25: every string `land_signals()` gives comes with its kind, in order, each one of
        `SIGNAL_KINDS`; and `land-check` prints them as `signal_kinds`."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        L = factory.landing
        cases = {"failed": [{"case": "c1", "graders": []}], "skipped": "over budget"}
        parts = {"undone": [], "nits": ["2026-11-01-1"], "cases": cases, "person": ["R4: run it, me"],
                 "checks": [{"name": "c", "command": "x", "passed": False}]}  # fmt: skip
        monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
        monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: ["one", "two"])
        monkeypatch.setattr(L, "nit_findings", lambda root, folder, cfg: [])

### Call 126

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py"); t = p.read_text()
    old = '''    parts = {"undone": [], "nits": ["2026-11-01-1"], "cases": cases, "person": ["R4: run it, me"],
                 "checks": [{"name": "c", "command": "x", "passed": False}]}  # fmt: skip
        monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
        monkeypatch.setattr(L, "resolution_signals"'''
    new = '''    parts = {"undone": [], "nits": ["2026-11-01-1"], "cases": cases, "person": ["R4: run it, me"],
                 "checks": [{"name": "c", "command": "x", "passed": False}],
                 "shown": ["the copy — reads flat"]}  # fmt: skip
        monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
        monkeypatch.setattr(L, "resolution_signals"'''
    assert old in t; p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py::test_every_signal_has_a_kind 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - AssertionError...
    1 failed in 2.10s

### Call 127

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py::test_every_signal_has_a_kind 2>&1 | grep -E "^E " | head
Exit: 0
Output:
    E       AssertionError: in order
    E       assert ['sensitive',...'impact', ...] == ['sensitive',...'impact', ...]
    E
    E         At index 18 diff: 'shown' != 'cases'
    E         Use -v to get more diff

### Call 128

Command:
    sed -n 313,325p tests/test_autopilot.py
Exit: 0
Output:
        assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
        assert list(dict.fromkeys(kinds)) == [k for k in L.SIGNAL_KINDS if k in kinds], "in order"
        assert L.SIGNAL_KINDS.index("commands") == L.SIGNAL_KINDS.index("deploy") + 1
        assert kinds[signals.index('sets what a close runs: git.push: unset → ["close"]')] == "commands"
        assert kinds[signals.index("impact: major")] == "impact"
        kept = "the landing review kept 1 change(s) in land-2: /sdlc-factory:build 008 builds them"
        assert kinds[signals.index(kept)] == "unbuilt", signals
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (None, "boom"))
        kinds = []
        signals, _ = L.land_signals(folder, root, "READY", {"land": {"auto": True}}, kinds=kinds)
        assert kinds == ["unread"] and len(signals) == 1
        # `land-check` prints each change's kinds beside its signals.
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (pre, ""))

### Call 129

Command:
    grep -n "^SIGNAL_KINDS" -A12 plugins/factory/scripts/landing.py
Exit: 0
Output:
    988:SIGNAL_KINDS = (
    989-    "sensitive", "irreversible", "issue", "ci", "behind", "impact", "escalated", "open", "finding",
    990-    "assumed", "settled", "resolved", "unbuilt", "unreviewed", "auto_off", "undone", "checks",
    991-    "person", "cases", "probe", "deploy", "commands", "nits", "held", "unread", "shown",
    992-)  # fmt: skip
    993-
    994-
    995-def base_deploy(root: Path) -> str | None:
    996-    """The base branch's `[commands] land_deploy` (448 R12), its leading `!` dropped, `{id}` left
    997-    in; None when unset or there is no base branch. Run by `sdlc.py close`, never by the factory:
    998-    the landing only names it."""
    999-    base = factory._base(root)
    1000-    command = factory._base_command(root, base, "land_deploy") if base else None

### Call 130

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    "person", "cases", "probe", "deploy", "commands", "nits", "held", "unread", "shown",
    )'''
    new = '''    "person", "shown", "cases", "probe", "deploy", "commands", "nits", "held", "unread",
    )'''
    assert old in t; p.write_text(t.replace(old, new, 1))
    EOF
    grep -rn "SIGNAL_KINDS\|\"unread\"" scripts/*.py plugins/factory/scripts/autopilot.py | head
Exit: 0
Output:
    scripts/factory_records.py:1770:        "escalations": escalations, "unread": unread, "blocking": blocking,
    scripts/factory_records.py:1822:    out = {"stood": 0, "overturned": 0, "unread": 0}
    scripts/factory_records.py:1831:            out["unread"] += 1
    scripts/retro.py:1209:        for rel in (counts or {}).get("unread") or []:
    scripts/retro.py:1215:    read = [c for _, c in found if not c["unread"]]
    scripts/retro.py:1276:            "unread": get("autopilot_calls", "unread"),
    scripts/sdlc.py:5614:        return {"scope": [], "unread": why}
    scripts/sdlc.py:5687:            return out | {"scope": [], "unread": f"no merge base with {trunk!r}"}
    scripts/sdlc.py:5691:            return out | {"scope": [], "unread": NO_CHECKOUT.format(key="scope")}
    scripts/sdlc.py:5694:                return out | {"scope": [], "unread": _no_tree(host["commit"])}

### Call 131

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py tests/test_land.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 69%]
    ........................................................................ [ 86%]
    ........................................................                 [100%]
    416 passed in 258.77s (0:04:18)

### Call 132

Command:
    uv run --group dev ruff format scripts plugins/factory/scripts tests && uv run --group dev ruff check scripts plugins/factory/scripts tests
Exit: 0
Output:
    2 files reformatted, 195 files left unchanged
    All checks passed!
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 133

Command:
    grep -n "^## \|^### " .sdlc/work/465-escalate-carries-only-choices/plan.md; ls .sdlc/work/465-escalate-carries-only-choices/
Exit: 0
Output:
    14:## Files to change
    59:## Work order
    77:## Tests
    101:## Rollback
    checks.md
    intent.md
    plan.md
    runs
    spec.md

### Call 134

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 465
Exit: 1
Output:
                seen.add((name, key))
                return real(name, key, **values)

            monkeypatch.setattr(factory, "prompt_part", spy)
            for name in CASES:
                _render(name, tmp_path, monkeypatch)
            declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
    >       assert declared - seen == set()
    E       AssertionError: assert {('mend', 'risk')} == set()
    E
    E         Extra items in the left set:
    E         ('mend', 'risk')
    E         Use -v to get more diff

    tests/test_prompts.py:657: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-reason]
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    3 failed, 7124 passed, 69 skipped in 441.40s (0:07:21)

### Call 135

Command:
    grep -n '"mend-reason"\|"mend-' -A12 tests/test_prompts.py | head -60; grep -n "def test_look_marks_old_and_new_are_counted" -A3 tests/test_retro.py
Exit: 0
Output:
    522:    "mend-no-change": lambda c: _mend_reviewer(c, "no-change"),
    523:    "mend-unrun": lambda c: _mend_reviewer(c, "unrun"),
    524:    "mend-builder": lambda c: _mend(c, "builder"),
    525:    "mend-behaviour": lambda c: _mend(c, "behaviour"),
    526-    "reask-builder": lambda c: _reask(c, "builder"),
    527-    "reask-verdict": lambda c: _reask(c, "code"),
    528-    "land-reask-evidence": lambda c: _land_reask(c, "behaviour"),
    529-    "resolve": lambda c: _resolve(c, gone=False),
    530-    "resolve-inbox": lambda c: _resolve(c, gone=True),
    531-    "train-resolve": lambda c: c.land("train-resolve", "resolver"),
    532-    "train-resolve-deleted": _train_resolve_deleted,
    533-    "land-review": lambda c: _land_review(c, "clean"),
    534-    "land-review-resolved": lambda c: _land_review(c, "resolved"),
    535-    "land-review-replayed": lambda c: _land_review(c, "replayed"),
    536-    "land-arbitrate": _land_arbitrate,
    537-    "land-checks": _land_checks,
    3954:def test_look_marks_old_and_new_are_counted(tmp_path) -> None:
    3955-    """465 R13: a look is counted by its mark, `seen` and `checked` for a ledger's old answers,
    3956-    `accepted`, `filed` and `fixed` for the new ones, `autopilot` apart; `asked` sums every mark
    3957-    but `open` and `autopilot`, and the retrospective's figures name each."""

### Call 136

Command:
    grep -n "def _mend_reason" -A22 tests/test_prompts.py; sed -n 3954,3975p tests/test_retro.py | grep -n tmp_path
Exit: 0
Output:
    283-
    284-
    285-def _mend(c: Case, role: str) -> str:
    286-    problems = ["reviews/round-1/verified.md: C2 answered twice", "build/round-1.md: no evidence",
    287-                "reviews/round-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
    288-    c.preamble = role == "code"
    289-    state = _reviewed(1, next="stop", problems=problems, mend=[role])
    290-    return c.task(state, "mend", role)
    291-
    292-
    293-def _mend_unanswered(c: Case, role: str) -> str:
    294-    """301: a reply holding no answer line at all, the reviewer's verdict or the approver's
    295-    decision run on after prose, is asked again for one, told which the script found."""
    296-    if role == "approver":
    297-        c.write("decision.md", "Every round passed. DECISION: READY\n")
    298-        problems = [factory.NO_DECISION]
    299-    else:
    300-        c.write(f"reviews/round-1/{role}.md", "I'll start by reading the diff.\n")
    301-        problems = [factory._no_verdict(1, role)]
    1:def test_look_marks_old_and_new_are_counted(tmp_path) -> None:

### Call 137

Command:
    grep -n "def no_risk_text" -A10 plugins/factory/scripts/run_state.py; grep -n "risky\|NO_RISK" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    117:def no_risk_text(look: str) -> str:
    118-    """The problem a look with no readable risk is (465 R5): `factory.NO_RISK`, the look, and the
    119-    line to put straight under it."""
    120-    return (
    121-        f"{factory.NO_RISK}: `{look}`: put `  - RISK: <critical|high|medium|low>: <what breaks if "
    122-        "it is wrong>` straight under its `- ESCALATED: look:` line, indented, as plain text"
    123-    )
    124-
    125-
    126-def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    127-    """`[factory.NO_REASON]` when the decision is ESCALATE and gives no reason the script reads
    3909:NO_RISK = "decision.md escalates a look with no risk the script reads"
    11221:        risky = [p[len(NO_RISK) + 2 :] for p in state["problems"] if p.startswith(NO_RISK)]
    11222:        if risky:
    11223:            told = prompt_part("mend", "risk", problems="; ".join(risky))
    11293:    (NO_RISK, "no-reason"), (UNRUN_MARK, "unrun"), ("holds no VERDICT", "verdict-lines"),

### Call 138

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py"); t = p.read_text()
    old = '''def _mend(c: Case, role: str) -> str:
        problems = ['''
    new = '''def _mend_risk(c: Case) -> str:
        """465 R5: a look with no risk the script reads is asked again, told the exact line."""
        problems = [factory.run_state.no_risk_text("the copy — it reads flat")]
        state = _reviewed(1, next="stop", problems=problems, mend=["approver"])
        return c.task(state, "mend", "approver")


    def _mend(c: Case, role: str) -> str:
        problems = ['''
    assert old in t; t = t.replace(old, new, 1)
    old = '''    "mend-reason": _mend_reason,
    '''
    assert old in t; t = t.replace(old, old + '''    "mend-risk": _mend_risk,
    ''', 1)
    p.write_text(t)
    p = Path("tests/test_retro.py"); t = p.read_text()
    old = "def test_look_marks_old_and_new_are_counted(tmp_path) -> None:"
    assert old in t; p.write_text(t.replace(old, "def test_look_marks_old_and_new_are_counted() -> None:", 1))
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:randomly "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-reason]" "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-risk]" 2>&1 | tail -3; git status --short tests/
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.07s
     M tests/prompts/mend-reason.txt
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_prompts.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_skills.py
    ?? tests/prompts/mend-risk.txt

### Call 139

Command:
    git diff tests/prompts/mend-reason.txt | tail -6; tail -c 700 tests/prompts/mend-risk.txt
Exit: 0
Output:
    +++ b/tests/prompts/mend-reason.txt
    @@ -1 +1 @@
    -Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and nev
    \ No newline at end of file
    +Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and nev
    \ No newline at end of file
    Your decision escalates a look with no risk the script reads: `the copy — it reads flat`: put `  - RISK: <critical|high|medium|low>: <what breaks if it is wrong>` straight under its `- ESCALATED: look:` line, indented, as plain text. Reply

### Call 140

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_prompts.py tests/test_suite_shape.py tests/test_retro.py::test_look_marks_old_and_new_are_counted
Exit: 0
Output:
    ........................................................................ [ 66%]
    .....................................                                    [100%]
    109 passed in 6.26s

### Call 141

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 465
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/465-escalate-carries-only-choices/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 142

Command:
    uv run --quiet --script scripts/sdlc.py accept 465
Exit: 0
Output:
          "command": "f=plugins/factory/skills/decide/SKILL.md\ntr -s '[:space:]' ' ' < \"$f\" | grep -qF '`accept as built` records `accepted as built`' &&\ntr -s '[:space:]' ' ' < \"$f\" | grep -qF '`file it` records `file as seed: <title>`'
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs say what a look and a shown note are",
          "command": "land=plugins/factory/skills/land/SKILL.md\nref=docs/REFERENCE.md\nreadme=plugins/factory/README.md\ntr -s '[:space:]' ' ' < \"$land\" | grep -qF '`Shown at landing:`, the approver' &&\ntr -s '[:space:]' ' ' < \"$land\" | g
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 143

Command:
    git status --short && git log -1 --format=%h
Exit: 0
Output:
     M plugins/factory/skills/decide/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/prompts/mend-reason.txt
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_prompts.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_skills.py
    ?? .sdlc/work/465-escalate-carries-only-choices/
    ?? tests/prompts/mend-risk.txt
    2c5de36c

## Run 2

Session: 0abce046-ad93-4805-995e-5cfa3eae7dc2
Task: mend
Replaced: 108783acf170b855

### Call 1

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py tests/test_land.py
Exit: 0
Output:
    ........................................................................ [ 17%]
    ........................................................................ [ 34%]
    ........................................................................ [ 51%]
    ........................................................................ [ 69%]
    ........................................................................ [ 86%]
    ........................................................                 [100%]
    416 passed in 308.82s (0:05:08)

### Call 2

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_prompts.py tests/test_suite_shape.py tests/test_retro.py::test_look_marks_old_and_new_are_counted
Exit: 0
Output:
    ........................................................................ [ 66%]
    .....................................                                    [100%]
    109 passed in 8.43s

### Call 3

Command:
    uv run --group dev ruff format scripts plugins/factory/scripts tests && uv run --group dev ruff check scripts plugins/factory/scripts tests
Exit: 0
Output:
    197 files left unchanged
    All checks passed!

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py accept 465
Exit: 0
Output:
          "command": "f=plugins/factory/skills/decide/SKILL.md\ntr -s '[:space:]' ' ' < \"$f\" | grep -qF '`accept as built` records `accepted as built`' &&\ntr -s '[:space:]' ' ' < \"$f\" | grep -qF '`file it` records `file as seed: <title>`'
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs say what a look and a shown note are",
          "command": "land=plugins/factory/skills/land/SKILL.md\nref=docs/REFERENCE.md\nreadme=plugins/factory/README.md\ntr -s '[:space:]' ' ' < \"$land\" | grep -qF '`Shown at landing:`, the approver' &&\ntr -s '[:space:]' ' ' < \"$land\" | g
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

