# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b0cc346f-e2a4-4bfb-8c63-99277f067907
Task: build

### Call 1

Command:
    ls .sdlc/work/831-notes-stop-holding-a-landing && cat .sdlc/work/831-notes-stop-holding-a-landing/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **The script judging a note's words** (a regex for "didn't check", "not reviewed"). The rough count shows that some such notes go on to say what covers the gap, so words alone misjudge both ways. The approver, who read the rounds, makes t
    - **A new signal kind, `unchecked`.** It would need a new `LANDED_SIGNALS` word, a new `[autopilot.risk_weights]` key, `tune`'s list and the metrics pin. It would also split one fact across two words in retro's history. Keeping `shown` keep
    - **A version on every decision, to read old ones by the old rule.** This adds a field and a reader for a few days of decisions. The intent recommends the new rule for all of them.
    - **A commit heading that depends on who landed** (`Shown at landing:` for a person, something else for `auto`). `by=` already says whether a person saw the notes. A heading true for every landing needs no rule about who landed, and nothing
    - **Keeping `Shown at landing` as the dialog's head.** It is true in the dialog, but then the docs and the skill would carry two names for one list. One vocabulary costs a one-time `changed` diff.

    ## Verification

    - `./check.sh`: ruff, format check, `pytest --static` (budgets and shapes, `FACTORY_BUDGETS` unchanged), the suite, and `claude plugin validate --strict`. Healthy output is every step green, with the tests R2–R11 name collected and passing.
    - `uv run --group dev pytest -q tests/test_land_question.py tests/test_factory_decisions.py tests/test_train.py tests/test_autopilot.py -n auto --dist worksteal`: all pass, with none skipped for want of `uv`.
    - The change's `checks.md` sections, through `factory.py accept` (or `sdlc.py accept` by hand): each exits 0.
    - `git grep -n -e 'Shown at landing' -e 'notes to see at landing' -- plugins docs scripts` prints nothing, and `git grep -n -- '- UNCHECKED:' plugins docs scripts` shows the approver's prompt, the README, REFERENCE, the land skill's mention
    - The person's, with no requirement resting on it: the next `/sdlc-factory:land` whose batch's only signal would have been plain notes says `the batch is clear: landing without asking`, and its report lists the notes. A landing whose approv

    **Boundaries.** The change always keeps every note: on the commit, in the dialog when it asks, and in the report when it doesn't. It asks first before adding any stop or signal kind, which the intent forbids. It never changes another signal

    ?? .sdlc/work/
    0ac45beeb Close 833-base-branch-missing-or-asked-twice
    e87f4ae4d `retro` works with no base branch, and worktrees ask once which branch it is
    3dcb5903b Close 817-a-landing-records-what-made-it-ask

### Call 2

Command:
    ls .sdlc/work/831-notes-stop-holding-a-landing/build .sdlc/work/831-notes-stop-holding-a-landing/runs; git grep -n -e 'shown' -e 'SHOWN' -- plugins/factory/scripts/landing.py scripts/run_records.py | head -80; echo; git grep -n -e 'Shown at landing' -e 'notes to see at landing' -- plugins docs scripts tests
Exit: 0
Output:
    tests/test_autopilot.py:4239:    assert "Shown at landing:\n- the copy — it reads flat" in text
    tests/test_autopilot.py:4242:    signals = [("shown", "notes to see at landing: 1")]
    tests/test_land_question.py:99:    """465 R3: `land_parts()` gives the notes, the dialog lists them under `Shown at landing:`,
    tests/test_land_question.py:101:    `Shown at landing:` paragraph, a rerun's message the same, `Sdlc-Landed: by=` saying whose yes
    tests/test_land_question.py:110:    assert f"  Shown at landing:\n  - {notes[0]}\n  - {notes[1]}" in batch["shown"], batch["shown"]
    tests/test_land_question.py:114:        ["notes to see at landing: 2"],
    tests/test_land_question.py:119:    assert f"Shown at landing:\n- {notes[0]}\n- {notes[1]}\n" in message, message
    tests/test_land_question.py:123:    assert f"Shown at landing:\n- {notes[0]}\n- {notes[1]}" in again
    tests/test_land_question.py:137:    assert code == 1 and "notes to see at landing: 2" in out["refusals"][0], out
    tests/test_land_question.py:175:    `Findings to read:` right after `Shown at landing:` and before `Looks filed:`, and the
    tests/test_land_question.py:190:    assert batch["shown"].index("Shown at landing:") < batch["shown"].index("Findings to read:")
    tests/test_land_question.py:198:    at = [shown.index(h) for h in ("Shown at landing:", "Findings to read:", "Looks filed:")]
    tests/test_land_question.py:343:    """479 R9: the landing's message carries `Findings seen:` right after `Shown at landing:`,
    tests/test_land_question.py:365:    assert message.index("Shown at landing:") < message.index("Findings seen:"), message
    tests/test_land_question.py:1923:        "  + Shown at landing: the copy on the drafts page reads flat",
    tests/test_land_question.py:2048:        "  − Shown at landing: a test may flake",
    tests/test_land_question.py:2057:        "  + Shown at landing: the copy reads well",
    tests/test_land_question.py:2058:        "  − Shown at landing: the copy reads flat",
    tests/test_land_question.py:2191:    `Skills' cases` head; the same words under another head (a `Shown at landing` note) leave it
    tests/test_land_question.py:2198:    elsewhere = [*head, "  Shown at landing:", f"  - {result}"]

### Call 3

Command:
    grep -n -e 'SHOWN' -e 'def shown_items' -e 'shown' scripts/run_records.py | head -40
Exit: 0
Stages: 0 0
Output:
    164:SHOWN_AT_LANDING_RE = re.compile(r"^\s+- SHOWN AT LANDING\s*$")
    1083:def shown_items(lines: list[str]) -> list[str]:
    1084:    """A decision's `- SHOWN:` notes (465 R1), from its lines: each line's text in order, each
    1087:    an ESCALATE alike; never a reason and never a ledger line; a deeper `- SHOWN:` line is one of
    1089:    (`landing.decision_shown()`, 515 R6)."""
    1093:        if m := SHOWN_RE.match(line):
    1095:            stop = next((j for j, x in enumerate(rest) if SHOWN_RE.match(x)), len(rest))
    1131:    anything but `RECONSIDER_KEEP`. `shown` is the decision's `- SHOWN:` notes (R1), which ask
    1139:             "restart": False, "shown": [], "refs": []}  # fmt: skip
    1199:    found["shown"] = shown_items(lines)
    2244:    With no ledger to ask, the note is read as it stands: its replies are never shown as a
    2323:        "restart": read["restart"], "shown": read["shown"],
    2338:        "reconsider": False, "restart": False, "shown": [], "ledger_lines": 0, "reasons": [],
    2845:    `shown`, the settled lines a person's landing yes marked plus those overturned, and
    2952:            "shown": sum(v in ("shown", "overturned") for v in marks.values()),
    3017:    in decide (`overturned_reason()`), `shown` for a line still settled with
    3018:    `SHOWN_AT_LANDING_RE` among the indented lines straight under it, as a person's landing yes
    3031:            and any(SHOWN_AT_LANDING_RE.match(x) for x in indented_run(under))
    3033:            found[m.group(2)] = "shown"
    4126:def shown_wait(ticket: dict) -> dict | None:

### Call 4

Command:
    sed -n 125,170p scripts/run_records.py; sed -n 1075,1210p scripts/run_records.py
Exit: 0
Output:
                 "cleared": r["kind"] != "gate" and r["text"] in seen}
            for r in given
        ]  # fmt: skip
        found["refs"] = [{"id": d, "ticked": d in ticked} for d in ledger_refs(lines)]
        # The approver's Reconsider section asks for the approach to be reconsidered only until the
        # person answers its line (262, 465 R9).
        note = reconsider_look("\n".join(lines))
        found["reconsider"] = note is not None and note not in seen
        found["shown"] = shown_items(lines)
        if garbled:
            found["problems"].append(GARBLED_LEDGER)
        found["specifying"] = specifying(folder)
        found["unbuilt"] = unbuilt(folder, ledger)
        found["patch"] = patch_reading(folder, ledger)
        return found


    # A builder report's line saying it built a default another role raised (218): `- BUILT: D8: ...`.
    BUILT_RE = re.compile(r"^\s*- BUILT:\s*(D\d+)\b")
    # A decision an agent can't make: a person's call. `blocking` stops the run until they answer;

### Call 5

Command:
    grep -n -e 'shown_items' -e 'SHOWN' -e '465 R4' -e 'NO_REASON' tests/test_factory_decisions.py | head -40; grep -n 'SHOWN_RE' tests/test_modules.py
Exit: 0
Output:
    2890:    "- SHOWN: the copy on the drafts page — it reads flat\n"
    2891:    "  `- SHOWN: where the reading comes from — the log, not the board`\n"
    2892:    "- `SHOWN: a test leans on the session's settings — it may flake`\n"
    2893:    "- SHOWN: a cause written up — with no fix,\n"
    2895:    "- SHOWN: the copy on the drafts page — it reads flat\n"
    2897:SHOWN_READ = [
    2907:    """465 R1: each `- SHOWN:` line of the current decision, in order and once, at any indent,
    2912:    _decision(root, SHOWN_LINES, RISKY_LOOK if head.endswith("ESCALATE") else "", head=head)
    2914:        "DECISION: ESCALATE\n\n- SHOWN: an old note — from a restart\n", encoding="utf-8"
    2916:    assert factory.landing.decision_shown(folder) == SHOWN_READ
    2917:    assert all(r["kind"] != "gate" and "SHOWN" not in r["text"]
    2922:    assert "SHOWN" not in filed and "copy on the drafts" not in filed, filed
    2924:        sdlc.run_records.shown_items(
    2927:        == SHOWN_READ
    2934:    """465 R4: an ESCALATE whose only lines are `- SHOWN:` notes is `NO_REASON`, the approver's to
    2935:    mend under `no-reason`, whose prompt says a SHOWN line goes on a READY."""
    2938:    _decision(root, SHOWN_LINES)
    2941:    assert out["problems"] == [factory.NO_REASON], out["problems"]
    2944:    assert "`- SHOWN:`" in said and "READY" in said, said
    2498:    "RISK_RE", "RISK_WORDS", "SHOWN_RE", "LOOK_ACCEPTED", "LOOK_FILE_RE", "LOOK_FIX_RE",

### Call 6

Command:
    sed -n 2860,2960p tests/test_factory_decisions.py; sed -n 2485,2510p tests/test_modules.py
Exit: 0
Output:
        # 246: a reason line in backticks.
        "WRAPPED_RE", "unwrapped",
        # 254: ship's reader of a run's open ledger lines, with each default's alternatives.
        "OPTION_RE", "WHY_RE", "sub_lines", "open_ledger", "confirmed_defaults",
        # 262: a Reconsider section, filed as a look.
        "RECONSIDER_LOOK", "reconsider_look",
        # 465: a look's risk and answers, the approver's notes shown at landing, the reconsider line.
        "RISK_RE", "RISK_WORDS", "SHOWN_RE", "LOOK_ACCEPTED", "LOOK_FILE_RE", "LOOK_FIX_RE",
        "RECONSIDER_KEEP", "look_risk", "question_lines", "shown_items", "approver_line",
        "LOOK_ASKED", "look_mark",
        # 287: a seed's private folder, for the board's seed cards.
        "SEEDS", "SEED_ENTRY", "SEED_OPENED", "ENTRY_RE", "DRAFT_TITLE_RE", "ENTRY_TITLE_RE",
        "seed_entries", "seed_draft", "seed_drafts",
        # 290: each mend's cause, for the retrospective.
        "MEND_CAUSES", "MEND_CAUSE_NAMES",
        # 490: each citation a mend refused as never ran, and its shapes, for the retrospective.
        "NEVER_RAN", "NEVER_RAN_SHAPES",
        # 291: a change held until what it waits on lands.
        "HELD", "HELD_RE", "held",
        # 307: autopilot's log of its calls in a change, for the overturned figure.

### Call 7

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k both_kinds 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    tests/test_factory_decisions.py:2956: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_both_kinds_of_note_read_apart[shown-under-unchecked]
    FAILED tests/test_factory_decisions.py::test_both_kinds_of_note_read_apart[unchecked-under-shown]
    FAILED tests/test_factory_decisions.py::test_both_kinds_of_note_read_apart[backticks]
    FAILED tests/test_factory_decisions.py::test_both_kinds_of_note_read_apart[wrapped]
    FAILED tests/test_factory_decisions.py::test_both_kinds_of_note_read_apart[repeated]
    5 failed, 241 deselected in 1.15s

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    s = p.read_text()
    old_re = '''SHOWN_RE = re.compile(r"^\\s*- SHOWN:\\s*(.+?)\\s*$")
    '''
    new_re = '''SHOWN_RE = re.compile(r"^\\s*- SHOWN:\\s*(.+?)\\s*$")
    # The approver's note on what no reviewer checked (831 R1): `- UNCHECKED: <what> — <why>`, read
    # as `SHOWN_RE` is (`unchecked_items()`), never a reason; the one kind of note the landing asks for.
    UNCHECKED_RE = re.compile(r"^\\s*- UNCHECKED:\\s*(.+?)\\s*$")
    '''
    assert s.count(old_re) == 1
    s = s.replace(old_re, new_re)
    old = s[s.index("def shown_items("):s.index("def approver_line(")]
    new = '''def shown_items(lines: list[str]) -> list[str]:
        """A decision's `- SHOWN:` notes (465 R1), the plain ones, which ask nothing (831 R3), by
        `_note_items()`'s rule. On a READY or an ESCALATE alike; never a reason and never a ledger
        line. The one rule: the landing reads the current `decision.md` through it
        (`landing.decision_shown()`, 515 R6)."""
        return _note_items(lines, SHOWN_RE)


    def unchecked_items(lines: list[str]) -> list[str]:
        """A decision's `- UNCHECKED:` notes (831 R2), by `_note_items()`'s rule, read by the landing
        through `landing.decision_unchecked()`: never a reason and never a ledger line."""
        return _note_items(lines, UNCHECKED_RE)


    def _note_items(lines: list[str], note: re.Pattern) -> list[str]:
        """The approver's notes of one kind, from a decision's lines: each `note` line's text in order,
        each once, read at any indent and unwrapped from one pair of backticks (`unwrapped()`), the
        lines indented deeper under it joined to it with single spaces (`question_lines()`). A deeper
        note of either kind (`SHOWN_RE`, `UNCHECKED_RE`) is one of its own, never joined (831 R2)."""
        lines = [unwrapped(line) for line in lines]
        found: list[str] = []
        for i, line in enumerate(lines):
            if m := note.match(line):
                rest = lines[i + 1 :]
                stop = next(
                    (j for j, x in enumerate(rest) if SHOWN_RE.match(x) or UNCHECKED_RE.match(x)),
                    len(rest),
                )
                more, _ = question_lines(line, rest[:stop])
                text = " ".join([m.group(1), *more])
                if text not in found:
                    found.append(text)
        return found


    '''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py -k 'both_kinds or shown_lines' 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .......                                                                  [100%]
    7 passed, 239 deselected in 0.25s

### Call 9

Command:
    grep -n -B3 -A30 'def test.*run_records' tests/test_modules.py | grep -n -e 'def test' -e '_NAMES' -e 'private' -e 'startswith("_")' | head; grep -n '"_' tests/test_modules.py | sed -n 1,10p
Exit: 0
Stages: 0 0
Output:
    4:2638:def test_run_records_is_pure_and_loaded_twice() -> None:
    39:2993:def test_the_record_readers_live_in_run_records() -> None:
    43:2997-    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    45:2999-        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
    49:3003-    assert not CONSUMER_NAMES - script, f"sdlc.py lacks {sorted(CONSUMER_NAMES - script)}"
    50:3004-    moved = CONSUMER_NAMES & defined
    54:3008-def test_no_factory_record_is_named_outside_its_reader() -> None:
    74:3885:def test_run_records_reads_file_or_empty_through_one_helper() -> None:
    54:    "_msvcrt_lock",
    55:    "_msvcrt_unlock",
    56:    "_flock_lock",
    57:    "_flock_unlock",
    58:    "_lock",
    59:    "_unlock",
    60:    "_lock_path",
    61:    "_LOCK_DEPTH",
    65:    "_inherited",
    66:    "_hand_back",

### Call 10

Command:
    uv run --group dev pytest -q tests/test_modules.py -k 'run_records or record' -n 4 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ............................                                             [100%]
    28 passed in 4.08s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k 'both_kinds' 2>&1 | grep -e '^E ' -e passed -e failed | head -8
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: assert ['the CSV pat...t reads flat'] == ['the CSV pat...iewer ran it']
    E
    E             At index 0 diff: 'the CSV path — no reviewer ran it SHOWN: the copy — it reads flat' != 'the CSV path — no reviewer ran it'
    E             Use -v to get more diff
    E           AssertionError: assert ['the copy — ...o one ran it'] == ['the copy — it reads flat']
    E
    E             At index 0 diff: 'the copy — it reads flat UNCHECKED: the CSV path — no one ran it' != 'the copy — it reads flat'
    E             Use -v to get more diff

### Call 12

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k 'both_kinds' 2>&1 | tail -1; git diff --stat; sed -n 610,630p plugins/factory/scripts/landing.py; sed -n 740,800p plugins/factory/scripts/landing.py
Exit: 0
Output:
        """`{"replaces": [...]}`, the lines the default `ident` replaced, each `{id, source}`, the
        one it superseded first and then back through the chain, its `source` the ledger's words for
        who raised it; `{}` when it replaced none."""
        replaced, seen = [], {ident}
        while prev := next(
            (d for d in ledger if d["superseded_by"] == ident and d["id"] not in seen), None
        ):
            replaced.append({"id": prev["id"], "source": prev["source"]})
            seen.add(ident := prev["id"])
        return {"replaces": replaced} if replaced else {}


    def open_findings(ledger: list[dict]) -> list[dict]:
        """Each finding line of `ledger` still open, in ledger order, as `{id, by, text}` (479 R5):
        one ticked in decide, by `tell` or at an earlier landing is never listed."""
        return [{"id": d["id"], "by": d["source"], "text": d["text"]}
                for d in ledger if d["open"] and d["kind"] == "finding"]  # fmt: skip


    def look_filings(root: Path, ledger: list[dict]) -> list[dict]:

### Call 13

Command:
    sed -n 1,210p tests/test_land_question.py
Exit: 0
Output:
        clauses = "its approver's notes seen as shown, its agents' findings read as shown"
        assert clauses in batch["details"], batch["details"]
        # The order among the blocks, on the pure function: before `Looks filed:`.
        shown = factory.landing.land_shown([_entry(
            "001-a", shown=["a note"], findings=OPEN_FOUND[:1],
            filed=[{"shown": "D7: a look → seed: t"}],
        )])  # fmt: skip
        at = [shown.index(h) for h in ("Shown at landing:", "Findings to read:", "Looks filed:")]
        assert at == sorted(at), shown
        plain = factory.landing.land_shown([_entry("001-a")])
        assert "Findings" not in plain, plain
        alone = factory.landing.land_question([_entry("001-a", findings=OPEN_FOUND)], "main")
        assert "give, its agents' findings read as shown, committed" in alone, alone
        none = factory.landing.land_question([_entry("001-a", findings=[])], "main")
        assert none == factory.landing.land_question([_entry("001-a")], "main")
        assert "findings" not in none, none


    # The findings alone: `_dispose()` ticks an open default under either yes, which isn't 479's.
    FINDINGS_ONLY = FINDINGS_LEDGER.replace(

### Call 14

Command:
    sed -n 925,1015p plugins/factory/scripts/landing.py; sed -n 1990,2045p plugins/factory/scripts/landing.py; sed -n 2100,2125p plugins/factory/scripts/landing.py; sed -n 2180,2205p plugins/factory/scripts/landing.py
Exit: 0
Output:
            else f"its undone notes carried, filed as {filed[0]}s or dropped" if filed
            else "its undone notes carried or dropped"
        )  # fmt: skip
        if undone and assumed:
            parts.append(f"{notes} and its assumed decisions confirmed as shown")
        elif undone:
            parts.append(f"{notes} as shown")
        elif assumed:
            parts.append("its assumed decisions confirmed as shown")
        if any(c.get("nits") for c in batch):
            parts.append("its agents' nits filed as shown")
        if any(c.get("filed") for c in batch):
            parts.append("its looks filed as shown")
        if any(c.get("shown") for c in batch):
            parts.append("its approver's notes seen as shown")
        if any(c.get("findings") for c in batch):
            parts.append("its agents' findings read as shown")
        if any(c.get("behind") for c in batch):
            parts.append(f"its far-behind changes {BEHIND_SAID.replace('the base', base, 1)}")
        if any(c["recover"] for c in batch):

### Call 15

Command:
    sed -n 3135,3215p plugins/factory/scripts/landing.py; grep -n 'def _entry' -A25 tests/land_helpers.py | head -40
Exit: 0
Stages: 0 0
Output:
    140-
    141-
    142-def _hook(root: Path, says: str | None) -> None:
    143-    """A `commit-msg` hook in the scratch repo, shared by its worktrees, that prints `says` and
    144-    refuses every commit; None removes it."""
    145-    hook = Path(_git(root, "rev-parse", "--git-common-dir"))
    146-    hook = (hook if hook.is_absolute() else root / hook) / "hooks" / "commit-msg"
    147-    if says is None:
    148-        hook.unlink()
    149-        return
    150-    hook.parent.mkdir(parents=True, exist_ok=True)
    151-    hook.write_text(f"#!/bin/sh\necho '{says}' >&2\nexit 1\n", encoding="utf-8")
    152-    hook.chmod(0o755)
    153-
    154-
    155-REGISTER = """# Ideas
    156-
    157-> The register.
    158-
    159-## [2026-11-17-1] [nit] A nit no change names

### Call 16

Command:
    sed -n 1380,1400p plugins/factory/scripts/landing.py; grep -n '"shown"' plugins/factory/scripts/*.py scripts/*.py | grep -v 'landing.py:7[0-2]' ; grep -n 'def landed_signals_field' -A25 plugins/factory/scripts/landing.py | head -30; grep -n 'clear"\] is True\|"clear"\]) ==\|clear.. is True' tests/test_land_question.py | head
Exit: 0
Stages: 0 0
Output:
    3127-    kinds, why = signal_kinds_read(entry.get("signals"))
    3128-    if kinds is None:
    3129-        said = entry.get("signals_unread")
    3130-        return "unknown", said if said in SIGNALS_WHYS else why
    3131-    return ",".join(kinds) or "none", None
    3132-
    3133-
    3134-def land_message(
    3135-    root: Path,
    3136-    folder: Path,
    3137-    by: str,
    3138-    refs: bool,
    3139-    nits: list[str] = (),
    3140-    unreviewed: list[str] | None = (),
    3141-    persons: str | None = None,
    1212:    assert (entry["impact"], batch["clear"]) == ("breaking", False)
    1469:    assert _run(capsys, factory.landing.cmd_land_check, root, [])[1]["clear"] is True
    1740:    assert (code, out["clear"]) == (0, False), out
    1825:    assert (code, out["clear"]) == (0, True), out
    1829:    assert (code, out["clear"]) == (0, False), out

### Call 17

Command:
    sed -n 1455,1475p tests/test_land_question.py; sed -n 1815,1830p tests/test_land_question.py
Exit: 0
Output:
        assert batch["clear"] is False
        assert batch["batch"][0]["signals"] == ["nits to file: 5, 2 past the cap of 5"]
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "the gate is the person's: nits to file: 5" in out["refusals"][0]
    def test_asking_records_only_a_question_asked(tmp_path, capsys) -> None:
        """510 R2: `--asking` writes the record and the text file only for a question it asks: never
        for an empty batch, nor a clear one, which approves itself."""
        root = _repo(tmp_path)
        record, text = _shown_files(root)
        code, out = _asked(capsys, root)
        assert (code, out["batch"], out["preview"]) == (0, [], None), out
        assert not record.exists() and not text.exists(), "an empty batch asks nothing"
        clear = _ready(root, "clear", "clear's one")
        code, out = _asked(capsys, root)
        assert (code, out["clear"]) == (0, True), out
        assert not record.exists() and not text.exists(), "a clear batch asks nothing"
        asked = _signalled(root, "asked")
        code, out = _asked(capsys, root, [asked.name[:3]])
        assert (code, out["clear"]) == (0, False), out
        assert record.is_file() and text.is_file()

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_question.py")
    s = p.read_text()
    start = s.index('SHOWN_NOTES = (\n')
    end = s.index('# A ledger holding findings in every state (479)')
    new = '''SHOWN_NOTES = (
        "- SHOWN: the copy on the drafts page — it reads flat\\n"
        "- `SHOWN: a test leans on the session's settings — it may flake`\\n"
    )
    PLAIN = ["the copy on the drafts page — it reads flat",
             "a test leans on the session's settings — it may flake"]  # fmt: skip
    UNCHECKED_NOTE = "- UNCHECKED: the CSV export — no reviewer ran it\\n"
    UNCHECKED = ["the CSV export — no reviewer ran it"]
    UNCHECKED_SAID = "notes on what went unchecked: 1"


    def _shown(root: Path, notes: str = SHOWN_NOTES) -> tuple[Path, Path]:
        """A READY change whose approver writes `notes` (465 R1, 831 R1): two plain ones by default."""
        tree = _ready(root, "shown", "shown's one")
        folder = _folder(tree)
        decision = folder / "decision.md"
        decision.write_text(decision.read_text(encoding="utf-8") + notes, encoding="utf-8")
        return tree, folder


    def _notes_said(shown: list[str], unchecked: list[str], indent: str = "") -> str:
        """The two paragraphs of the approver's notes, unchecked first (831 R6, R7)."""
        return "\\n".join([
            f"{indent}Approver's notes on what went unchecked:", *(f"{indent}- {n}" for n in unchecked),
            f"{indent}Approver's notes:", *(f"{indent}- {n}" for n in shown),
        ])  # fmt: skip


    @needs_uv
    def test_shown_notes_are_asked_shown_and_committed(tmp_path, capsys) -> None:
        """831 R6 (465 R3): `land_parts()` gives both kinds of note, the dialog lists the unchecked
        ones under `Approver's notes on what went unchecked:` and then the plain ones under
        `Approver's notes:`, never `Shown at landing`, the question records them seen, only the
        unchecked one signals, and the commit carries both paragraphs, a rerun's message the same."""
        root = _repo(tmp_path)
        tree, folder = _shown(root, UNCHECKED_NOTE + SHOWN_NOTES)
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = batch["batch"]
        assert (entry["shown"], entry["unchecked"]) == (PLAIN, UNCHECKED), entry
        assert _notes_said(PLAIN, UNCHECKED, "  ") in batch["shown"], batch["shown"]
        assert "Shown at landing" not in batch["shown"], batch["shown"]
        assert "its approver's notes seen as shown" in batch["details"], batch["details"]
        assert (entry["signal_kinds"], entry["signals"]) == (["shown"], [UNCHECKED_SAID]), entry
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        message = _git(tree, "log", "-1", "--format=%B")
        assert _notes_said(PLAIN, UNCHECKED) + "\\n" in message, message
        assert "Sdlc-Landed: by=person" in message
        again = factory.landing.land_message(tree, folder, "person", False)
        assert again == factory.landing.land_message(tree, folder, "person", False)
        assert _notes_said(PLAIN, UNCHECKED) in again
        # The clause for either kind alone, and for neither.
        for parts in ({"shown": PLAIN}, {"unchecked": UNCHECKED}):
            said = factory.landing.land_question([_entry("001-a", **parts)], "main")
            assert "its approver's notes seen as shown" in said, (parts, said)
        plain = factory.landing.land_question([_entry("001-a")], "main")
        assert "notes seen" not in plain and "looks filed" not in plain


    @needs_uv
    def test_plain_notes_alone_let_the_batch_pass_itself(tmp_path, capsys) -> None:
        """831 R3: a change whose decision holds two `- SHOWN:` notes and nothing else has no signal,
        its batch is clear, and `land --by auto` commits it, the notes on the commit all the same."""
        root = _repo(tmp_path)
        tree, _ = _shown(root)
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = batch["batch"]
        assert (entry["signal_kinds"], entry["signals"]) == ([], []), entry
        assert batch["clear"] is True, batch
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert (code, out["state"]) == (0, "committed"), out
        message = _git(tree, "log", "-1", "--format=%B")
        assert "Sdlc-Landed: by=auto" in message and "Approver's notes:\\n- " in message, message


    @needs_uv
    def test_an_unchecked_note_keeps_the_batch_from_passing_itself(tmp_path, capsys) -> None:
        """831 R4: a batch holding one `- UNCHECKED:` note is never clear, its signal is `shown`,
        worded for the unchecked notes, and `land --by auto` refuses it with that text."""
        root = _repo(tmp_path)
        tree, _ = _shown(root, UNCHECKED_NOTE)
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = batch["batch"]
        assert batch["clear"] is False, batch
        assert (entry["signal_kinds"], entry["signals"]) == (["shown"], [UNCHECKED_SAID]), entry
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and UNCHECKED_SAID in out["refusals"][0], out
        assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B")


    @needs_uv
    @pytest.mark.parametrize("by", ["person", "auto", "autopilot"])
    def test_the_commit_words_the_notes_alike_whoever_landed(tmp_path, by) -> None:
        """831 R7: the landing's message carries the unchecked notes' paragraph and then the plain
        ones', before `Findings seen:`, worded the same whoever landed it, never `Shown at landing`,
        and a rerun's message is the same."""
        root = _repo(tmp_path)
        tree, folder = _shown(root, SHOWN_NOTES + UNCHECKED_NOTE)
        (folder / "decisions.md").write_text(
            "# Decisions\\n\\n- [x] D1 (code round 1, finding): the copy reads flat → decided: "
            f"{factory.landing.SEEN_AT_LANDING}\\n",
            encoding="utf-8",
        )
        message = factory.landing.land_message(tree, folder, by, False)
        assert message == factory.landing.land_message(tree, folder, by, False)
        assert _notes_said(PLAIN, UNCHECKED) + "\\n\\nFindings seen:" in message, message
        assert "Shown at landing" not in message, message


    '''
    s = s[:start] + new + s[end:]
    s = s.replace('''    assert batch["shown"].index("Shown at landing:") < batch["shown"].index("Findings to read:")''',
    '''    assert batch["shown"].index("Approver's notes:") < batch["shown"].index("Findings to read:")''')
    s = s.replace('''    """479 R6: `land-check` carries each change's findings, the dialog lists them under
        `Findings to read:` right after `Shown at landing:` and before `Looks filed:`, and the''',
    '''    """479 R6: `land-check` carries each change's findings, the dialog lists them under
        `Findings to read:` right after the approver's notes (831 R6) and before `Looks filed:`, and the''')
    s = s.replace('''        "001-a", shown=["a note"], findings=OPEN_FOUND[:1],
            filed=[{"shown": "D7: a look → seed: t"}],
        )])  # fmt: skip
        at = [shown.index(h) for h in ("Shown at landing:", "Findings to read:", "Looks filed:")]''',
    '''        "001-a", shown=["a note"], unchecked=["an unrun path"], findings=OPEN_FOUND[:1],
            filed=[{"shown": "D7: a look → seed: t"}],
        )])  # fmt: skip
        heads = ("Approver's notes on what went unchecked:", "Approver's notes:", "Findings to read:",
                 "Looks filed:")  # fmt: skip
        at = [shown.index(h) for h in heads]''')
    p.write_text(s)
    EOF
    sed -n 335,380p tests/test_land_question.py | grep -n '' | sed -n 1,60p
Exit: 0
Stages: 0 0 0
Output:
    27:    path = folder / "decisions.md"
    28:    later = "- [x] D3 (code round 1, default): Trim it? → settled by the approver: spec R5\n"
    29:    path.write_text(SETTLED_ONLY + later, encoding="utf-8")
    30:    code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name[:3], "person")
    31:    assert (code, out["state"]) == (0, "committed"), out
    32:    want = (
    33:        SETTLED_ONLY.replace(
    34:            "  - OPTION: yes — easier tracing\n",
    35:            f"  - OPTION: yes — easier tracing\n{SHOWN_MARK}\n",
    36:        )
    37:        + later
    38:    )
    39:    assert path.read_text(encoding="utf-8") == want
    40:    rel = path.relative_to(tree).as_posix()
    41:    assert _git(tree, "show", f"HEAD:{rel}") + "\n" == want, "the marks are in its commit"
    42:    assert factory.landing._see_settled(tree, folder) == []
    43:    assert path.read_text(encoding="utf-8") == want, "a rerun adds nothing twice"
    44:
    45:
    46:@needs_uv

### Call 19

Command:
    grep -n 'Findings seen:` right after\|def test_findings_seen' -A25 tests/test_land_question.py | head -40; grep -n 'SEEN_AT_LANDING =' plugins/factory/scripts/*.py
Exit: 0
Output:
    402-    (folder / "decisions.md").write_text(
    403-        FINDINGS_LEDGER.replace(
    404-            "- [ ] D5 (security round 2, finding): the token reaches the log",
    405-            "- [x] D5 (security round 2, finding): the token reaches the log"
    406-            " → decided: seen at landing",
    407-        ),
    408-        encoding="utf-8",
    409-    )
    410-    message = factory.landing.land_message(tree, folder, "person", False)
    411-    seen = (
    412-        "Findings seen:\n"
    413-        "- D5 (security round 2): the token reaches the log\n"
    414-        "- D6 (builder round 1): an earlier one"
    415-    )
    416-    assert seen in message, message
    417-    assert message.index("Shown at landing:") < message.index("Findings seen:"), message
    418-    assert "D2 (" not in message and "D4 (" not in message, "a decide answer is never listed"
    419-    assert factory.landing.land_message(tree, folder, "person", False) == message
    420-
    plugins/factory/scripts/landing.py:3386:SEEN_AT_LANDING = "seen at landing"

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_question.py")
    s = p.read_text()
    s = s.replace('''    """479 R9: the landing's message carries `Findings seen:` right after `Shown at landing:`,''',
    '''    """479 R9: the landing's message carries `Findings seen:` right after `Approver's notes:`,''')
    s = s.replace('''    assert message.index("Shown at landing:") < message.index("Findings seen:"), message''',
    '''    assert message.index("Approver's notes:") < message.index("Findings seen:"), message''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land_question.py -n 4 -k 'notes or findings or unchecked or passing' 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    >       assert message.index("Approver's notes:") < message.index("Findings seen:"), message
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       ValueError: substring not found

    tests/test_land_question.py:417: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_land_question.py::test_the_commit_words_the_notes_alike_whoever_landed[auto]
    FAILED tests/test_land_question.py::test_the_commit_words_the_notes_alike_whoever_landed[autopilot]
    FAILED tests/test_land_question.py::test_an_unchecked_note_keeps_the_batch_from_passing_itself
    FAILED tests/test_land_question.py::test_shown_notes_are_asked_shown_and_committed
    FAILED tests/test_land_question.py::test_the_commit_words_the_notes_alike_whoever_landed[person]
    FAILED tests/test_land_question.py::test_findings_are_listed_and_named_in_the_question
    FAILED tests/test_land_question.py::test_plain_notes_alone_let_the_batch_pass_itself
    FAILED tests/test_land_question.py::test_the_commit_lists_the_findings_seen_at_landing
    8 failed, 3 passed in 3.77s

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)

    rep('''def decision_shown(folder: Path) -> list[str]:
        """What the current `decision.md` shows the person at the landing (465 R1), never an archived
        decision's: its `- SHOWN:` notes as `run_records.shown_items()` reads them (515 R6), the file
        read strictly as UTF-8. [] without a decision."""
        path = folder / "decision.md"
        if not path.is_file():
            return []
        return factory.run_records.shown_items(path.read_text(encoding="utf-8").splitlines())
    ''', '''def decision_shown(folder: Path) -> list[str]:
        """The current `decision.md`'s plain notes (465 R1, 831 R3), never an archived decision's: its
        `- SHOWN:` notes as `run_records.shown_items()` reads them (515 R6), the file read strictly as
        UTF-8. [] without a decision."""
        return _decision_notes(folder, factory.run_records.shown_items)


    def decision_unchecked(folder: Path) -> list[str]:
        """The current `decision.md`'s notes on what no reviewer checked (831 R3): its `- UNCHECKED:`
        notes as `run_records.unchecked_items()` reads them, as `decision_shown()` reads the plain."""
        return _decision_notes(folder, factory.run_records.unchecked_items)


    def _decision_notes(folder: Path, read) -> list[str]:
        path = folder / "decision.md"
        if not path.is_file():
            return []
        return read(path.read_text(encoding="utf-8").splitlines())
    ''')
    rep('''        # The approver's notes to see at the landing (465 R1, R3), and each look the person asked
            # to file (R7).
            "shown": decision_shown(folder),
    ''', '''        # The approver's notes, plain and on what went unchecked (465 R1, 831 R3), and each look
            # the person asked to file (465 R7).
            "shown": decision_shown(folder),
            "unchecked": decision_unchecked(folder),
    ''')
    rep('''    their `shown` line, the approver's notes
        `Shown at landing:`, the agents' unread findings `Findings to read:` (479 R6) and the `Looks
        filed:` (465 R3, R7), and for an escalation how each of its reasons was cleared."""''',
    '''    their `shown` line, the approver's notes, `Approver's notes on what went unchecked:` and then
        `Approver's notes:` (831 R6), the agents' unread findings `Findings to read:` (479 R6) and the
        `Looks filed:` (465 R7), and for an escalation how each of its reasons was cleared."""''')
    rep('''        # What the approver shows at the landing, and the looks the person asked to file (465 R3,
            # R7): the yes records the first as seen and holds the second for close to file.
            lines += listed("Shown at landing", c.get("shown") or [])
    ''', '''        # The approver's notes, unchecked first (831 R6), and the looks the person asked to file
            # (465 R7): the yes records the first as seen and holds the second for close to file.
            lines += listed("Approver's notes on what went unchecked", c.get("unchecked") or [])
            lines += listed("Approver's notes", c.get("shown") or [])
    ''')
    rep('''    # The approver's notes, which only the person's yes records as seen (465 R3): a batch holding
        # one never passes itself.
        if n := len(parts.get("shown") or []):
            add("shown", f"notes to see at landing: {n}")
    ''', '''    # A note on what no reviewer checked (831 R3, R4): a batch holding one never passes itself. A
        # plain note is no signal: the commit, and a report when nobody asked, carry it.
        if n := len(parts.get("unchecked") or []):
            add("shown", f"notes on what went unchecked: {n}")
    ''')
    rep('''    if any(c.get("shown") for c in batch):
            parts.append("its approver's notes seen as shown")''',
    '''    if any(c.get("shown") or c.get("unchecked") for c in batch):
            parts.append("its approver's notes seen as shown")''')
    rep('''    and `How to recover:` paragraphs, `Shown at landing:` (465 R3) and `Findings seen:` (479 R9),
        each when it holds anything (read from `notes.md`'s ticks, the look filings `entries.md` holds
        (`held_looks()`, R7), `decision.md`'s `- RECOVER:` and `- SHOWN:` lines, and the ledger's''',
    '''    and `How to recover:` paragraphs, `Approver's notes on what went unchecked:` and then
        `Approver's notes:` (831 R7, the same whoever landed it), and `Findings seen:` (479 R9),
        each when it holds anything (read from `notes.md`'s ticks, the look filings `entries.md` holds
        (`held_looks()`, 465 R7), `decision.md`'s `- RECOVER:`, `- UNCHECKED:` and `- SHOWN:` lines,
        and the ledger's''')
    rep('''    # The approver's notes the yes saw (465 R3), from `decision.md`, so a rerun's is the same.
        shown = [f"- {s}" for s in decision_shown(folder)]
    ''', '''    # The approver's notes (831 R7), from `decision.md`, so a rerun's is the same.
        unchecked = [f"- {s}" for s in decision_unchecked(folder)]
        shown = [f"- {s}" for s in decision_shown(folder)]
    ''')
    rep('''                        ("Shown at landing:", shown), ("Findings seen:", seen)):  # fmt: skip''',
    '''                        ("Approver's notes on what went unchecked:", unchecked),
                            ("Approver's notes:", shown), ("Findings seen:", seen)):  # fmt: skip''')
    p.write_text(s)
    EOF
    sed -n 3155,3175p plugins/factory/scripts/landing.py
    uv run --group dev pytest -q tests/test_land_question.py -n 4 -k 'notes or findings or unchecked or passing' 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
        for a change the marshal added to a train under way (`joined`, 604 R11), with
        `impact=<persons> proposed=<the approver's, or unset>` when the person gave the impact (275
        R5), then `unreviewed=<n|unknown>` when anything is, then `signals=`, the kinds of the reading
        that decided the landing (`landed_signals_field()`, from its train `entry`, 817 R5), with
        `Landing signals unrecorded: <why>.` in the body for `unknown`. No `Sdlc-Findings`: the
    E         - a test leans on the session's settings — it may flake
    E
    E         Landing signals unrecorded: it landed outside a train.
    E
    E         Sdlc-Landed: by=person signals=unknown
    E       assert ("Approver's notes on what went unchecked:\n- the CSV export — no reviewer ran it\nApprover's notes:\n- the copy on the drafts page — it reads flat\n- a test leans on the session's settings — it may flake" + '\n') in "shown\n
    E        +  where "Approver's notes on what went unchecked:\n- the CSV export — no reviewer ran it\nApprover's notes:\n- the copy on the drafts page — it reads flat\n- a test leans on the session's settings — it may flake" = _notes_said(['t

    tests/test_land_question.py:128: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land_question.py::test_the_commit_words_the_notes_alike_whoever_landed[auto]
    FAILED tests/test_land_question.py::test_the_commit_words_the_notes_alike_whoever_landed[autopilot]
    FAILED tests/test_land_question.py::test_the_commit_words_the_notes_alike_whoever_landed[person]
    FAILED tests/test_land_question.py::test_shown_notes_are_asked_shown_and_committed
    4 failed, 7 passed in 3.71s

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_question.py")
    s = p.read_text()
    old = s[s.index('def _notes_said('):s.index('@needs_uv\ndef test_shown_notes_are_asked_shown_and_committed')]
    new = '''def _notes_said(shown: list[str], unchecked: list[str], indent: str = "") -> str:
        """The two lists of the approver's notes, unchecked first (831 R6, R7): the dialog's, each
        line indented by `indent`, or with none the commit's, a blank line between its paragraphs."""
        heads = ("Approver's notes on what went unchecked:", "Approver's notes:")
        said = ["\\n".join([f"{indent}{head}", *(f"{indent}- {n}" for n in notes)])
                for head, notes in zip(heads, (unchecked, shown), strict=True)]  # fmt: skip
        return ("\\n" if indent else "\\n\\n").join(said)


    '''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land_question.py -n 4 -k 'notes or findings or unchecked or passing' 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 3.79s

### Call 23

Command:
    echo "cpus=$SDLC_CPUS"; uv run --group dev pytest -q tests/test_land_question.py -n ${SDLC_CPUS:-4} 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    cpus=1
    E       AssertionError: What changed since each change's last landing question (its full terms below):
    E         - 001-gone (shown 2027-01-01T16:39:18Z): 0 added, 1 gone
    E           − Approver's notes: a test may flake
    E       assert 'What changed...est may flake' == 'What changed...est may flake'
    E
    E         Skipping 130 identical leading characters in diff, use -v to show
    E            gone
    E         -   − Shown at landing: a test may flake
    E         +   − Approver's notes: a test may flake

    tests/test_land_question.py:2098: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land_question.py::test_land_check_names_a_line_gained_between_two_questions
    FAILED tests/test_land_question.py::test_land_check_names_a_line_gone_and_one_changed
    2 failed, 95 passed in 88.67s (0:01:28)

### Call 24

Command:
    grep -n 'Shown at landing' tests/test_land_question.py
Exit: 0
Output:
    115:    `Approver's notes:`, never `Shown at landing`, the question records them seen, only the
    123:    assert "Shown at landing" not in batch["shown"], batch["shown"]
    177:    ones', before `Findings seen:`, worded the same whoever landed it, never `Shown at landing`,
    189:    assert "Shown at landing" not in message, message
    1976:        "  + Shown at landing: the copy on the drafts page reads flat",
    2101:        "  − Shown at landing: a test may flake",
    2110:        "  + Shown at landing: the copy reads well",
    2111:        "  − Shown at landing: the copy reads flat",
    2244:    `Skills' cases` head; the same words under another head (a `Shown at landing` note) leave it
    2251:    elsewhere = [*head, "  Shown at landing:", f"  - {result}"]

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_question.py")
    lines = p.read_text().split("\n")
    for i in (1975, 2100, 2109, 2110, 2243, 2250):
        assert "Shown at landing" in lines[i], i
        lines[i] = lines[i].replace("Shown at landing", "Approver's notes")
    p.write_text("\n".join(lines))
    EOF
    sed -n 2240,2255p tests/test_land_question.py; uv run --group dev pytest -q tests/test_land_question.py -k 'gained_between or gone_and_one or cases_head or skills' 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    @pytest.mark.portable
    def test_a_cases_result_is_seen_only_under_its_own_head(tmp_path) -> None:
        """636: a cases result counts as seen only when the last question showed it under the change's
        `Skills' cases` head; the same words under another head (a `Approver's notes` note) leave it
        unseen, as no record or no entry does."""
        folder = tmp_path / "001-a"
        folder.mkdir()
        factory._note_line(folder, factory.CASES_RE, "Skill evals: skipped, declined at landing")
        result = "skipped: declined at landing"
        head = ["001-a — a title", "  Impact: none proposed"]
        elsewhere = [*head, "  Approver's notes:", f"  - {result}"]
        under = [*head, "  Skills' cases (at most $5): one", f"  - {result}"]

        def unseen(lines: list[str] | None) -> list[str]:
            record = None if lines is None else {"changes": {"001-a": {"lines": lines}}}
    ..                                                                       [100%]
    2 passed, 95 deselected in 2.84s

### Call 26

Command:
    sed -i '' "s/(a \`Approver's notes\` note)/(an \`Approver's notes\` note)/" tests/test_land_question.py 2>/dev/null; grep -n "an \`Approver's notes\` note" tests/test_land_question.py; uv run --group dev pytest -q tests/test_land_question.py -k 'cases_result or gained_between or gone_and_one' 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    2244:    `Skills' cases` head; the same words under another head (an `Approver's notes` note) leave it
    3 passed, 94 deselected in 1.90s
    [This command modified 1 file you've previously read: tests/test_land_question.py. Call Read before editing.]

### Call 27

Command:
    git status --short; grep -n 'def _run_end' -A60 plugins/factory/scripts/train.py | head -90
Exit: 0
Stages: 0 0
Output:
    4230-        summary = {k: reading.get(k) for k in keys} | {"proposed": []}
    4231-    # From the last reading, which alone adds or takes out a change (604 R12), even once `done`.
    4232-    summary |= {"joined": reading.get("joined") or [], "next": reading.get("next_landing") or []}
    4233-    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
    4234-           "gates_reused": gates_reused or [], "marshal": marshal or [],
    4235-           "fixes_unknown": fixes_unknown or []}  # fmt: skip
    4236-    if released_problems:
    4237-        out["released_problem"] = "; ".join(released_problems)
    4238-    if stopped is None:
    4239-        return factory.emit({**out, "done": True})
    4240-    record = stopped.pop("record", False)
    4241-    tree = Path(reading["worktree"]) if reading.get("worktree") else None
    4242-    if record and stopped.get("change") and tree is not None:
    4243-        folder = tree / factory.work_rel(tree) / stopped["change"]
    4244-        if folder.is_dir():
    4245-            factory._record_land(tree, folder, "stop", [stopped["reason"], stopped["way_on"]])
    4246-    print(f"train: stopped at {stopped['next']}: {stopped['reason']}", file=sys.stderr, flush=True)
    4247-    return factory.emit({**out, "stopped": stopped}, 0 if stopped.get("waiting") else 1)
    4248-
    4249-

### Call 28

Command:
    grep -n '\["landed"\] =\|"landed": \|landed=\|\.get("by")\|\["by"\]' plugins/factory/scripts/train.py plugins/factory/scripts/landing.py | head -40
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/train.py:1116:        "landed": None, "ejected": None, "failed": None, "fault": None,
    plugins/factory/scripts/train.py:1322:        "under_way": True, "next": None, "change": None, "worktree": None, "by": state["by"],
    plugins/factory/scripts/train.py:1324:        "landed": [n for n in state["order"] if state["changes"][n].get("landed")],
    plugins/factory/scripts/train.py:1462:    if state["by"] in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:1529:            by = mine.get("by") or state["by"]
    plugins/factory/scripts/train.py:1544:            return done("commit", name, before=[], by=mine.get("by") or state["by"])
    plugins/factory/scripts/train.py:1606:        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:1634:        if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:1818:    if state["by"] not in TRAIN_PATCHERS or upper not in train_live(state) or upper not in trees:
    plugins/factory/scripts/train.py:1921:    if state["by"] not in TRAIN_PATCHERS or factory.autopilot_running(main):
    plugins/factory/scripts/train.py:2009:    if state["by"] not in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:3490:    if call is None or state.get("by") not in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:3535:    if state.get("by") == "autopilot":
    plugins/factory/scripts/train.py:4096:    fill = {"change": name, "by": reading.get("by"), "onto": reading.get("onto"),
    plugins/factory/scripts/train.py:4216:            "landed": [n for n in state["order"] if state["changes"][n].get("landed")],
    plugins/factory/scripts/train.py:4401:                    if reading.get("by") == "autopilot" or spent >= MERGE_WAIT:
    plugins/factory/scripts/landing.py:4387:            mine["landed"] = state["expected"] = tip
    plugins/factory/scripts/landing.py:4872:    mine["landed"] = close
    plugins/factory/scripts/landing.py:4945:    if not named or named[0].get("by") != "person" or not named[1].get("relanded"):

### Call 29

Command:
    sed -n 4330,4400p plugins/factory/scripts/landing.py; sed -n 4850,4880p plugins/factory/scripts/landing.py
Exit: 0
Output:
        """A proposed change GitHub merged and close finished, or one a direct close landed (686 R8),
        recorded `landed` at its `Close` commit (R12), the direct close's mark gone. The train expects
        that commit as the base's tip only when the change's merged commits sit right on the tip it
        expected before and nothing came after (R13), or only a move of the register alone
        (`register_only()`); else the base moved under it, counted against `[land] moves`, and every
        live change stacks and is gated again on the new tip, as `_train_moved()` does, before the
        next is proposed."""
        base = state["base"]
        tip = factory._git(main, "rev-parse", f"refs/heads/{base}") or ""
        k = int((mine.get("proposed") or mine.get("direct") or {}).get("commits") or 0)
        on = factory._git(main, "rev-parse", f"{close}~{k + 1}") if k else None
        mine["landed"] = close
        mine.pop("direct", None)
        live = [state["changes"][n] for n in factory.train.train_live(state)]
        if on and on == state["expected"] and (tip == close or register_only(main, close, tip, live)):
            if tip != close:
                state["register_moves"] = state.get("register_moves", 0) + 1
            state["expected"] = tip
            state["base_tip"] = mine["stacked"]
        else:

### Call 30

Command:
    grep -n 'land_message(' plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:13659:# A notes.md item a landing (or ship) gave its disposition, as `land_message()` reads it back.
    plugins/factory/scripts/landing.py:3146:def land_message(
    plugins/factory/scripts/landing.py:3592:    commit with `land_message()`; `filed_nits`, the `[nit]` entries the person's yes filed
    plugins/factory/scripts/landing.py:3663:        # holds it and `land_message()` names the round (480); vouched, so a rerun writes none.
    plugins/factory/scripts/landing.py:3827:    """The landing's one commit of what `sdlc.py ship` staged, with `land_message()`: None, or
    plugins/factory/scripts/landing.py:3833:    message = land_message(
    plugins/factory/scripts/patch_round.py:1209:    are in its landing commit, oldest first: the rounds `land_message()` names (480)."""

### Call 31

Command:
    sed -n 3815,3880p plugins/factory/scripts/landing.py; grep -n '_commit_landing\|def _land_commit' plugins/factory/scripts/landing.py | head
Exit: 0
Stages: 0 0
Output:
        while i < len(entries):
            entry = entries[i]
            if len(entry) > 3:
                found.append((entry[:2], entry[3:]))
                if entry[0] in "RC":
                    i += 1
                    if olds and i < len(entries) and entries[i]:
                        found.append((entry[:2], entries[i]))
            i += 1
        return found


    def _z_listing(root: Path, *args: str) -> list[str] | None:
        """The `\\0`-separated fields a git listing prints in `root`, read as git printed them: never
        through `_git()`, whose strip takes a leading space. None when git fails."""
        return factory._git_z(root, *args)


    def _counted_dirty(root: Path, folder: Path, entries: list[tuple[str, str]]) -> list[str]:
    3818:def _land_commit(

### Call 32

Command:
    grep -n '_land_commit(\|train_names(' plugins/factory/scripts/landing.py | head; grep -n 'def train_names' -A20 plugins/factory/scripts/train.py
Exit: 0
Output:
    297-    """The train under way and change `folder`'s entry in it, while it is live; else None."""
    298-    state = factory.read_train(root)
    299-    if state is None or folder.name not in train_live(state):
    300-        return None
    301-    return state, state["changes"][folder.name]
    302-
    303-
    304-def _worktree_print(tree: Path, folder: Path) -> str | None:
    305-    """A print of change `folder`'s worktree `tree` as a refusal leaves it (400 R7): sha256 over
    306-    its `HEAD`, its `_status_entries()`, `git diff --binary HEAD` and the contents of each
    307-    untracked file, which that diff leaves out: the change's own folder is untracked until the
    308-    train's `commit` (538). A link is read as where it points, a directory (a nested repo) as its
    309-    path alone. The change's `runs/` is left out of all of them, since every refusal rewrites
    310-    `runs/land-step.md` and a reading writes into other changes' copies. None when git, or an
    311-    untracked file, can't be read."""
    312-    runs = folder.relative_to(tree).as_posix() + "/runs"
    313-    head = factory._git(tree, "rev-parse", "HEAD")
    314-    entries = factory.landing._status_entries(tree)
    315-    if not head or entries is None:
    316-        return None

### Call 33

Command:
    sed -n 3640,3720p plugins/factory/scripts/landing.py
Exit: 0
Output:
                return _land_refused(root, folder, out, why, plain)
            # The nits it takes in, retired as the first run would have, whether or not it got that far.
            nits = factory.named_nits(root, folder)
            if nits:
                retire_nits(folder, nits)
                _stage(root, (folder / ENTRIES).relative_to(root).as_posix())
            if why := _land_commit(root, folder, by, nits, unreviewed, **whose):
                plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
                return _land_refused(root, folder, out, why, plain)
        elif meta.get("stage") == "shipped" and factory.patch_round.patch_unamended(root, folder):
            # A change a train put back, with a done patch round: amended into its landing commit
            # (456 R18), so a later put-back keeps it.
            if why := _amend_patch(root, folder):
                return _land_refused(root, folder, out, why, None)
        # Else landed before, its commit made: it stands, and the train stacks it.
        if landing_:
            _train_cleared(root, folder)  # the commit this run made: a refusal before it is done with
        out.update(head=factory._git(root, "rev-parse", "--short", "HEAD"), retired_nits=nits)
        out.update(state="committed", round=factory.land_round(folder) or None)
        return factory.emit(out)

### Call 34

Command:
    grep -n 'landing_ =' plugins/factory/scripts/landing.py; grep -n 'def _train_cleared' -A22 plugins/factory/scripts/landing.py
Exit: 0
Output:
    5117-    any retry (400 R7, R10), and the fault its reading made of it, so its next reading goes on
    5118-    (279). Read afresh, and only while the
    5119-    change is live: an ejection, the person's choice, is never undone."""
    5120-    named = factory.train.train_names(root, folder)
    5121-    if named is None:
    5122-        return
    5123-    state, mine = named
    5124-    if not mine.get("failed") and mine.get("fault_cause") != "refusal" and not mine.get("retried"):
    5125-        return
    5126-    mine.update(failed=None, failed_print=None, failed_in_rebase=None, retried=None)
    5127-    if mine.get("fault_cause") == "refusal":
    5128-        mine["fault"], mine["fault_cause"] = None, None
    5129-    factory.train.write_train(root, state)
    5130-
    5131-
    5132-def _is_ancestor(root: Path, older: str, newer: str) -> bool:
    5133-    return (
    5134-        bool(older and newer)
    5135-        and factory._git(root, "merge-base", "--is-ancestor", older, newer) is not None
    5136-    )

### Call 35

Command:
    grep -n '^def test\|^from\|^import\|joined' tests/test_train.py | head -80; wc -l tests/test_train.py
Exit: 0
Output:
    1295:def test_each_landing_step_opens_one_memo_for_its_call(tmp_path, capsys, monkeypatch) -> None:
    1323:def test_a_hosts_check_empties_the_memo(tmp_path) -> None:
    1337:def test_a_landing_gate_keeps_nothing_across_its_slot_wait(tmp_path, capsys, monkeypatch) -> None:
    1366:def test_a_build_rounds_gate_reads_a_tip_moved_in_its_slot_wait(tmp_path, capsys, monkeypatch):
    1424:def test_the_step_memos_change_no_step(tmp_path, capsys, monkeypatch) -> None:
    1485:def test_only_the_persons_train_records_a_relanded_landing_as_theirs(tmp_path) -> None:
    1520:def test_a_relanded_close_never_commits_a_staged_stray(tmp_path, capsys) -> None:
    1555:def test_a_landed_change_with_its_worktree_standing_is_finished_first(
    1579:def test_a_landed_change_whose_close_the_base_lost_is_refused_never_closed_again(
    1619:def test_a_finish_asked_for_another_deploy_stops_before_close(
    1651:def test_stop_leaves_a_landed_unfinished_change_and_names_it(tmp_path, capsys, monkeypatch) -> None:
    1671:def test_a_train_holding_an_unmade_fix_stops_and_carries_it(tmp_path, capsys, how) -> None:
    1727:def test_train_run_stops_after_a_close_whose_deploy_stopped(
    1763:def test_train_run_stops_at_a_waiting_deploy(tmp_path, capsys, monkeypatch, deploy, said) -> None:
    1789:def test_deploy_said_agrees_with_deploy_line(deploy) -> None:
    1797:def test_a_refused_push_and_a_stopped_deploy_are_both_named(tmp_path, capsys, monkeypatch) -> None:
    1815:def test_a_ran_false_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    1825:def test_a_done_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    1832:def test_no_train_begins_in_pr_mode_with_a_prerequisite_unmet(tmp_path, capsys) -> None:
        1843 tests/test_train.py

### Call 36

Command:
    sed -n 24,80p tests/test_train.py; sed -n 194,290p tests/test_train.py; grep -n 'def drive_train' -A40 tests/train_driver.py | head -60
Exit: 0
Stages: 0 0
Output:
    92-    one over those worktrees' changes `by` auto or person, unless one is under way, by the person
    93-    once the question is asked (`ask_first()`).
    94-    `resolve(tree, files)` writes a resolution, unless the reading says it was `replayed` or
    95-    `retried`;
    96-    `review(folder, n, role)` a verdict (PASS by default); `arbitrate(folder, verdict)` the
    97-    arbiter's answer (every change dropped by default);
    98-    `mend(folder, n, role)` the role's reply again (a passing one by default), recorded in
    99-    `runs/mended` as `agent --task land-mend` records it; `reask(folder, n, role)` the reply a
    100-    fresh session gives when the person chose to ask it afresh (`mend`'s by default), recorded as
    101-    `agent --task land-reask` records it (264); `checks(folder, n)` the approver's
    102-    judgement of a changed `checks.md` under the `Judged:` line the script writes (`CHECKS:
    103-    HARMLESS` by default). A patch round the train opens (581) runs as the loop runs it:
    104-    `builder(tree, folder, k, reading)` stands in for the builder at `patch-build` and `patch-fix`
    105-    (it edits the worktree, and returns the report's text, `Patched.` with its evidence when it
    106-    returns None), `patch_review(folder, k, role)` for a reviewer at `patch-check` (PASS by
    107-    default), each reply recorded with the build it read, and `patch_arbitrate(folder, k,
    108-    verdict)` for its arbiter (every change dropped by default). A pair's upper round (614) takes
    109-    its step, under the reading's `with`, right after the lower's, and `patch-aside` runs `train
    110-    --aside`. `marshal(reading)` is the
    111-    marshal's reply to the call a reading names (596), filed where `agent --task marshal` files it

### Call 37

Command:
    grep -n 'def _loop\|def _stubbed_loop\|def _three\|def _ready\|def _begin' -A22 tests/train_helpers.py | head -140
Exit: 0
Stages: 0 0
Output:
    339-    """`train --run` over a train that names `reading` once and `done` after, its steps' commands
    340-    answering `result` (exit 0 and no JSON when None), with no process started: the loop's own
    341-    stops, apart from the commands they follow. Returns its exit, its JSON and the groups run."""
    342-    readings = iter([reading, {"next": "done"}])
    343-    ran: list = []
    344-    monkeypatch.setattr(factory.train, "_run_one", lambda main, argv, cwd: (0, next(readings), ""))
    345-
    346-    def group(main: Path, members: list) -> list[dict]:
    347-        ran.append(members)
    348-        answer = {"code": 0, "said": "", "out": None, **(result or {})}
    349-        return [{"argv": argv, **answer} for argv, _ in members]
    350-
    351-    monkeypatch.setattr(factory.train, "_run_group", group)
    352-    capsys.readouterr()
    353-    code = factory.train._run_loop(tmp_path)
    354-    return code, json.loads(capsys.readouterr().out), ran
    355-
    356-
    357-def _step(nxt: str, **parts) -> dict:
    358-    return {"next": nxt, "change": "002-bb", "worktree": "nowhere", "by": "auto", **parts}

### Call 38

Command:
    grep -n '_loop(root, capsys)' tests/*.py | head -20; ls tests | grep -i train
Exit: 0
Stages: 0 0
Output:
    tests/test_autopilot.py:2005:    _loop(root, capsys)
    tests/test_autopilot.py:2032:    _loop(root, capsys)
    tests/test_autopilot.py:2084:    code, out = _loop(root, capsys)
    tests/test_autopilot.py:2090:    code, out = _loop(root, capsys)
    tests/test_autopilot.py:2095:    code, out = _loop(root, capsys)
    tests/test_autopilot.py:2154:    _loop(root, capsys)
    tests/test_autopilot.py:2229:    code, out = _loop(root, capsys)
    tests/test_autopilot.py:2251:    _loop(root, capsys)
    tests/test_autopilot.py:2287:    _loop(root, capsys)
    tests/test_autopilot.py:2310:    _loop(root, capsys)
    test_land_direct_train.py
    test_train_gate.py
    test_train_lifecycle.py
    test_train_loop.py
    test_train_marshal.py
    test_train_patch.py
    test_train_resolve.py
    test_train.py
    train_driver.py
    train_helpers.py

### Call 39

Command:
    grep -n '_loop(\|^def test' tests/test_train_loop.py | head -40; grep -n 'joined' tests/test_train_marshal.py | head -20
Exit: 0
Stages: 0 0
Output:
    471:    code, out, _ = _loop(root, capsys)
    477:    code, out, err = _loop(root, capsys)
    483:def test_a_refused_commit_whose_stray_is_removed_commits(tmp_path, capsys) -> None:
    506:def test_a_refusal_with_nothing_changed_stays_an_eject_naming_it(tmp_path, capsys) -> None:
    523:def test_a_refusal_records_its_worktree_print(tmp_path, capsys) -> None:
    544:def test_a_refusal_fixed_in_the_uncommitted_folder_is_retried(tmp_path, capsys) -> None:
    569:def test_the_worktree_print_reads_untracked_files_and_never_runs(tmp_path) -> None:
    1021:    002's commits say `by=person` and 003's `by=auto joined=mid-train`; the checked record, the
    1022:    reading's `adds` and the loop's exit JSON say it joined."""
    1028:    assert settled["marshal"][0]["adds"] == [{"change": names[2], "outcome": "joined"}], settled
    1035:    assert (mine["by"], mine["joined"]) == ("auto", {"call": 1, "on": names[0]}), mine
    1036:    assert f"ADD: {names[2]}: joined\n" in _checked(root, names[0], 1)
    1040:    assert out["landed"] == names and out["joined"] == [names[2]] and out["next"] == [], out
    1048:    assert _landed_line(root, names[2]).startswith("Sdlc-Landed: by=auto joined=mid-train"), (
    1119:    assert out["landed"] == names[:2] and out["joined"] == [], out
    1211:        {"change": made[0].name, "outcome": "joined"}
    1218:    assert _landed_line(root, made[0].name).startswith("Sdlc-Landed: by=auto joined=mid-train")
    1222:def test_a_joined_change_refused_at_its_commit_leaves_the_train(tmp_path, capsys) -> None:
    1223:    """604 R10: a change that joined clear, then touched a sensitive path before its commit, is
    1233:    assert _adds(readings) == [{"change": names[2], "outcome": "joined"}]

### Call 40

Command:
    sed -n 985,1060p tests/test_train_marshal.py; sed -n 140,182p tests/test_train_loop.py
Exit: 0
Output:
            ("commit", trees[1]),
            ("stack", trees[1]),
            ("gate", trees[1]),
            ("review", trees[1]),
            ("close", trees[0]),
            ("close", trees[1]),
        ):
            assert any(ln.startswith(f"train: {step} {tree.name}") for ln in lines), (step, err)
        for k, tree in enumerate(trees, 1):
            step = _committed_step(root, tree.name)
            assert step["step"] == "close" and step["train"] == {"k": k, "n": 2}, step
        review = _git(
            root,
            "show",
            f"{_closes(root)[trees[1].name]}:.sdlc/work/{trees[1].name}/reviews/land-1/behaviour.md",
        )
        assert review.startswith("VERDICT: PASS"), review


    @pytest.mark.portable

### Call 41

Command:
    sed -n 120,170p tests/train_helpers.py; grep -n 'def _ready' -A40 tests/land_helpers.py | grep -n 'decision\|_recorded' 
Exit: 0
Stages: 0 0
Output:
    def _reviewed(folder: Path, light: bool = False) -> None:
        """Round 1's reviews, every reviewer passing it, each vouched as a factory run leaves it; with
        `light`, the light depth's panel and those beside it, no security reviewer."""
        (folder / "reviews" / "round-1").mkdir(parents=True)
        for role in [r for r in REVIEWED if not (light and r == "security")]:
            (folder / "reviews" / "round-1" / f"{role}.md").write_text(
                verdict(factory, role), "utf-8", newline="\n"
            )
            _recorded(folder / "reviews" / "round-1" / f"{role}.md")


    def _move(root: Path, n: int) -> None:
        """The base branch moves on, touching nothing a change does."""
        (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
        _git(root, "add", f"elsewhere-{n}.txt")
        _git(root, "commit", "-q", "-m", f"main moves on, {n}")

    15:59-    (folder / "decision.md").write_text(
    32:76-            _recorded(folder / "reviews" / "round-1" / f"{role}.md")

### Call 42

Command:
    grep -n '_closes\b' -A8 tests/train_helpers.py | head -12; sed -n 1,12p tests/test_train.py
Exit: 0
Output:
    247:def _closes(root: Path) -> dict[str, str]:
    248-    """Each landed change's own commit, by name, from its `Close` on the first-parent line."""
    249-    log = _git(root, "log", "--first-parent", "--format=%H %s", "main").splitlines()
    250-    return {
    251-        line.split(" ", 1)[1][len("Close ") :]: _git(root, "rev-parse", f"{line.split()[0]}^")
    252-        for line in log
    253-        if line.split(" ", 1)[1].startswith("Close ")
    254-    }
    255-
    """139: the landing train. A batch is stacked, in `land-check`'s order, each change on the one
    before; the changes are closed in order, each by `sdlc.py close`'s fast-forward, so the base
    branch's first-parent line reads as a one-at-a-time landing. Here: the train's repo, its question,
    stacking and closing, the person's impact, the base moving under it, waiting its turn, the one
    driver, ejections and their records, kept changes, the host's deploy, and how often its readings
    and steps ask git. The gate, the loop, the marshal, patch rounds and conflicts each have a file
    of their own beside this one.

    Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does.
    Nothing here runs an agent: a review or a resolution is written as the agent would reply.
    """

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    old = "driver, ejections and their records, kept changes, the host's deploy, and how often its readings\nand steps ask git."
    assert old in s
    s = s.replace(old, "driver, ejections and their records, kept changes, the host's deploy, the notes of a landing\nnobody saw, and how often its readings and steps ask git.")
    anchor = "@needs_uv\ndef test_a_rerun_resumes_the_train_and_a_second_refuses("
    add = '''NOTES = "- SHOWN: the copy — it reads flat\\n- SHOWN: a test may flake — it leans on a clock\\n"


    def _noted(tree: Path, notes: str = NOTES) -> None:
        """The approver's `notes` appended to change `tree`'s decision (831 R1)."""
        decision = _folder(tree) / "decision.md"
        decision.write_text(decision.read_text(encoding="utf-8") + notes, encoding="utf-8")


    def _committed_notes(root: Path, name: str) -> dict:
        """The approver's notes change `name`'s landing commit carries, as `{shown, unchecked}`."""
        body = _git(root, "log", "-1", "--format=%B", _closes(root)[name])
        heads = {"Approver's notes:": "shown", "Approver's notes on what went unchecked:": "unchecked"}
        found = {"shown": [], "unchecked": []}
        for paragraph in body.split("\\n\\n"):
            head, *items = paragraph.splitlines() or [""]
            if head in heads:
                found[heads[head]] = [i.removeprefix("- ") for i in items]
        return found


    @needs_uv
    @pytest.mark.parametrize("by", ["auto", "person"])
    def test_the_loops_end_reports_the_notes_of_a_landing_nobody_saw(
        tmp_path, capsys, monkeypatch, by
    ) -> None:
        """831 R8: the loop's exit JSON's `notes` holds one item for each landed change no person's
        yes covered, `{change, shown, unchecked}` exactly as its landing commit carries them, and none
        for a change with no notes; a person's train gives `[]`."""
        root, trees = _three(tmp_path, check="true", n=2)
        _noted(trees[0])
        _begin(root, capsys, by)
        fake_claude(tmp_path, monkeypatch)
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        names = [t.name for t in trees]
        assert out["landed"] == names, out
        committed = _committed_notes(root, names[0])
        assert committed["shown"] == ["the copy — it reads flat",
                                      "a test may flake — it leans on a clock"], committed  # fmt: skip
        want = [{"change": names[0], **committed}] if by == "auto" else []
        assert out["notes"] == want, out["notes"]


    '''
    assert anchor in s
    s = s.replace(anchor, add + anchor, 1)
    p.write_text(s)
    EOF
    grep -n '_loop,\|    _closes,\|    _loop' tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
    41:    _closes,
    49:    _loop,
    59:    _stubbed_loop,

### Call 44

Command:
    uv run --group dev pytest -q tests/test_train.py -k loops_end_reports 2>&1 | grep -e '^E ' -e passed -e failed | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'notes'
    E       KeyError: 'notes'
    2 failed, 79 deselected in 8.80s

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    # Else landed before, its commit made: it stands, and the train stacks it.
        if landing_:
            _train_cleared(root, folder)  # the commit this run made: a refusal before it is done with
    '''
    new = '''    # Else landed before, its commit made: it stands, and the train stacks it.
        if landing_:
            _train_cleared(root, folder)  # the commit this run made: a refusal before it is done with
        _train_notes(root, folder)
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''def _train_cleared(root: Path, folder: Path) -> None:'''
    new = '''def _train_notes(root: Path, folder: Path) -> None:
        """The approver's notes its landing commit carries, `{shown, unchecked}`, recorded on change
        `folder`'s train entry (831 R8), read from the same `decision.md` the commit's message was, so
        the loop's report of a landing nobody saw and the commit never differ. Read afresh; nothing
        outside a train, and nothing written when the entry already holds them."""
        named = factory.train.train_names(root, folder)
        if named is None:
            return
        state, mine = named
        notes = {"shown": decision_shown(folder), "unchecked": decision_unchecked(folder)}
        if mine.get("notes") != notes:
            mine["notes"] = notes
            factory.train.write_train(root, state)


    def _train_cleared(root: Path, folder: Path) -> None:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)

    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    old = '''            "ejected": [{"change": e["change"], "reason": e["reason"],
                             "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
            }  # fmt: skip
        else:
            keys = ("landed", "live", "moves", "register_moves", "gates", "ungated", "ejected")
            summary = {k: reading.get(k) for k in keys} | {"proposed": []}
    '''
    new = '''            "ejected": [{"change": e["change"], "reason": e["reason"],
                             "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
                "notes": unseen_notes(state),
            }  # fmt: skip
        else:
            keys = ("landed", "live", "moves", "register_moves", "gates", "ungated", "ejected")
            summary = {k: reading.get(k) for k in keys} | {"proposed": [], "notes": []}
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''def _run_end('''
    new = '''def unseen_notes(state: dict) -> list[dict]:
        """The approver's notes of each landed change no person's yes covered (831 R8): its entry's
        `by`, else the train's, `auto` or `autopilot`, a change the marshal joined included, each as
        `{change, shown, unchecked}` as its landing recorded them (`landing._train_notes()`), in the
        train's order; a change with no notes is left out."""
        found = []
        for name in state["order"]:
            mine = state["changes"][name]
            notes = mine.get("notes") or {}
            if not mine.get("landed") or (mine.get("by") or state["by"]) == "person":
                continue
            if notes.get("shown") or notes.get("unchecked"):
                found.append({"change": name, "shown": notes.get("shown") or [],
                              "unchecked": notes.get("unchecked") or []})  # fmt: skip
        return found


    def _run_end('''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    `deploys`, each close's deploy as it reported it (448 R13), `gates_reused`, each round gate a'''
    new = '''    `deploys`, each close's deploy as it reported it (448 R13), `notes`, the approver's notes of
        each landing no person's yes covered (`unseen_notes()`, 831 R8), `gates_reused`, each round gate a'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k loops_end_reports 2>&1 | grep -e '^E ' -e passed -e failed | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: []
    E       assert [] == [{'change': '...checked': []}]
    E
    E         Right contains one more item: {'change': '001-aa', 'shown': ['the copy — it reads flat', 'a test may flake — it leans on a clock'], 'unchecked': []}
    E         Use -v to get more diff
    1 failed, 1 passed, 79 deselected in 8.88s

### Call 46

Command:
    grep -n 'def write_train' -A25 plugins/factory/scripts/train.py | head -40
Exit: 0
Stages: 0 0
Output:
    262-    if state is None:
    263-        try:
    264-            began = json.loads(path.read_text(encoding="utf-8")).get("began")
    265-        except (OSError, ValueError, AttributeError):
    266-            began = None
    267-        path.unlink(missing_ok=True)
    268-        if began:
    269-            _log_train(root, {"began": began, "ended": factory._utc_now()})
    270-        return
    271-    path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8", newline="\n")
    272-
    273-
    274-def train_live(state: dict) -> list[str]:
    275-    """The changes still in the train, in its order: neither ejected nor landed."""
    276-    member_state = factory.run_records.member_state
    277-    return [n for n in state["order"] if member_state(state, n) == "live"]
    278-
    279-
    280-def train_onto(state: dict, name: str) -> str | None:
    281-    """What change `name` stacks on: the stacked commit of the live change before it, or, first

### Call 47

Command:
    cat > /tmp/dbg831.py <<'EOF'
    EOF
    uv run --group dev pytest -q tests/test_train.py -k 'loops_end_reports and auto' 2>&1 | grep -n 'notes\|by' | head -20
Exit: 0
Stages: 1 0 0
Output:
    3:______ test_the_loops_end_reports_the_notes_of_a_landing_nobody_saw[auto] ______
    8:by = 'auto'
    11:    @pytest.mark.parametrize("by", ["auto", "person"])
    12:    def test_the_loops_end_reports_the_notes_of_a_landing_nobody_saw(
    13:        tmp_path, capsys, monkeypatch, by
    15:        """831 R8: the loop's exit JSON's `notes` holds one item for each landed change no person's
    17:        for a change with no notes; a person's train gives `[]`."""
    20:        _begin(root, capsys, by)
    26:        committed = _committed_notes(root, names[0])
    29:        want = [{"change": names[0], **committed}] if by == "auto" else []
    30:>       assert out["notes"] == want, out["notes"]
    39:FAILED tests/test_train.py::test_the_loops_end_reports_the_notes_of_a_landing_nobody_saw[auto]

### Call 48

Command:
    grep -n 'write_train(.*None)' plugins/factory/scripts/*.py; sed -n 1310,1345p plugins/factory/scripts/train.py
Exit: 0
Output:
                         "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
            "moves": state["moves"], "register_moves": state.get("register_moves", 0),
            "limit": cfg["land"]["moves"], "gates": len(state["gates"]),
            "ungated": _ungated(main, base, state), "problems": [], "marshal": [],
        }  # fmt: skip

        def done(step: str, name: str | None = None, **more) -> int:
            tree = trees.get(name) if name else None
            if name and step not in ("eject", "stop"):
                _train_waits(state, trees, name)
            out.update(next=step, change=name, worktree=str(tree) if tree else None, **more)
            out["changes"] = {
                n: {k: c.get(k) for k in ("pre", "on", "stacked", "landed", "ejected", "failed")}
                for n, c in state["changes"].items()
            }
            # What the marshal added and proposed (604 R12), here too since `done` removes the state.
            out["joined"] = [n for n in state["order"] if state["changes"][n].get("joined")]
            out["next_landing"] = list(state.get("next") or [])
            write_train(main, None if step == "done" else state)
            return factory.emit(out)

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''        out["next_landing"] = list(state.get("next") or [])
            write_train(main, None if step == "done" else state)''',
    '''        out["next_landing"] = list(state.get("next") or [])
            # What no person's yes saw, for the loop's report (831 R8), as `done` removes the state.
            out["notes"] = unseen_notes(state)
            write_train(main, None if step == "done" else state)''')
    rep('''        summary = {k: reading.get(k) for k in keys} | {"proposed": [], "notes": []}''',
    '''        summary = {k: reading.get(k) for k in keys} | {"proposed": []}
            summary["notes"] = reading.get("notes") or []''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k loops_end_reports 2>&1 | grep -e '^E ' -e passed -e failed | head -12
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 79 deselected in 8.01s

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train_marshal.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''    002's commits say `by=person` and 003's `by=auto joined=mid-train`; the checked record, the
        reading's `adds` and the loop's exit JSON say it joined."""
        root, trees, names = _of_two(tmp_path, capsys)
    ''', '''    002's commits say `by=person` and 003's `by=auto joined=mid-train`; the checked record, the
        reading's `adds` and the loop's exit JSON say it joined.

        831 R8: the exit JSON's `notes` names 003's plain notes alone, which no person's yes saw, and
        never 001's, which the person's did."""
        root, trees, names = _of_two(tmp_path, capsys)
        for tree in (trees[0], trees[2]):
            decision = tree / ".sdlc" / "work" / tree.name / "decision.md"
            note = f"- SHOWN: {tree.name}'s copy — it reads flat\\n"
            decision.write_text(decision.read_text(encoding="utf-8") + note, encoding="utf-8")
    ''')
    rep('''    assert out["landed"] == names and out["joined"] == [names[2]] and out["next"] == [], out
    ''', '''    assert out["landed"] == names and out["joined"] == [names[2]] and out["next"] == [], out
        seen = [f"{names[2]}'s copy — it reads flat"]
        assert out["notes"] == [{"change": names[2], "shown": seen, "unchecked": []}], out["notes"]
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train_marshal.py -k marshal_adds_a_change_that_became 2>&1 | grep -e '^E ' -e passed -e failed | head -12
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 57 deselected in 6.12s

### Call 51

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_train_marshal.py -k 'loops_end_reports or marshal_adds_a_change_that_became' 2>&1 | grep -e '^E  .*assert' -e passed -e failed | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       assert [{'change': '...checked': []}] == []
    E       assert [{'change': '...checked': []}] == [{'change': '...checked': []}]
    2 failed, 1 passed, 136 deselected in 13.37s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_train.py -k 'loops_end_reports' 2>&1 | grep -e '^E  .*assert' -e passed -e failed | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       assert [] == [{'change': '...checked': []}]
    1 failed, 1 passed, 79 deselected in 7.61s

### Call 53

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_train_marshal.py -k 'loops_end_reports or marshal_adds_a_change_that_became' 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    3 passed, 136 deselected in 14.75s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_land_question.py -k 'plain_notes_alone or unchecked_note_keeps' 2>&1 | grep -e '^E  .*assert' -e passed -e failed | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       assert (['shown'], [...nchecked: 2']) == ([], [])
    E       assert True is False
    2 failed, 95 deselected in 0.88s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_land_question.py -k 'plain_notes_alone or unchecked_note_keeps or shown_notes_are_asked or findings_are_listed' 2>&1 | grep -e '^E  .*assert' -e passed -e failed | head -12
Exit: 0
Stages: 1 0 0
Output:
    E           Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)
    E       assert "  Approver's notes on what went unchecked:\n  - the CSV export — no reviewer ran it\n  Approver's notes:\n  - the copy on the drafts page — it reads flat\n  - a test leans on the session's settings — it may flake" in "001-sh
    E       assert [63, 32, 124, 203] == [32, 63, 124, 203]
    2 failed, 2 passed, 93 deselected in 1.95s

### Call 56

Command:
    uv run --group dev pytest -q tests/test_land_question.py -k 'shown_notes_are_asked' 2>&1 | grep -e '^E  .*assert' -e passed -e failed | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           assert "its approver's notes seen as shown" in "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, or the one you give, committed,...ated or reviewed again), and closed in order, pushed as git.
    1 failed, 96 deselected in 0.85s

### Call 57

Command:
    uv run --group dev pytest -q tests/test_land_question.py -k 'commit_words_the_notes_alike' 2>&1 | grep -e '^E  .*assert' -e passed -e failed | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert ("Approver's notes on what went unchecked:\n- the CSV export — no reviewer ran it\n\nApprover's notes:\n- the copy on the drafts page — it reads flat\n- a test leans on the session's settings — it may flake" + '\n\nFindings s
    E       assert ("Approver's notes on what went unchecked:\n- the CSV export — no reviewer ran it\n\nApprover's notes:\n- the copy on the drafts page — it reads flat\n- a test leans on the session's settings — it may flake" + '\n\nFindings s
    E       assert ("Approver's notes on what went unchecked:\n- the CSV export — no reviewer ran it\n\nApprover's notes:\n- the copy on the drafts page — it reads flat\n- a test leans on the session's settings — it may flake" + '\n\nFindings s
    3 failed, 94 deselected in 0.58s

### Call 58

Command:
    uv run --group dev pytest -q tests/test_land_question.py -k 'notes or findings or unchecked or passing' 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    11 passed, 86 deselected in 5.63s

### Call 59

Command:
    grep -n '^def reasons' -A40 scripts/run_records.py | head -50; grep -n 'def _verdicts\|def _decision' -A12 tests/test_factory_decisions.py | head -30
Exit: 0
Stages: 0 0
Output:
    660-    stays open, its options filed from the approver's reply; `decision.md` is never edited."""
    661-    root = _change(tmp_path)
    662-    _build_report(root, 1, PAGING, "- DECISION: [default] Log the draft id? Assuming no.\n")
    663-    _run(capsys, factory.cmd_decisions, root, "008")
    664-    _decision(
    665-        root,
    --
    3765:def _decision_in(tmp_path: Path, monkeypatch, text: str | None) -> tuple[Path, list]:
    3766-    """Round 1 built and passed, D1 (a builder's default) decided by the person, the builder's
    3767-    session on record, `decision.md` holding `text` (none when None), and a stand-in `_claude`
    3768-    that records each call."""
    3769-    root = _change(tmp_path, stage="build")
    3770-    _round(root, 1)
    3771-    folder = _write_ledger(root, DECIDED_D1)
    3772-    (folder / "runs").mkdir(exist_ok=True)
    3773-    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8", newline="\n")
    3774-    if text is not None:
    3775-        (folder / "decision.md").write_text(text, encoding="utf-8", newline="\n")
    3776-    calls: list = []
    3777-    reply = "Answered it.\n" + EVIDENCE

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    s = p.read_text()
    old = s[s.index("def test_an_escalate_of_shown_notes_alone_is_no_reason"):]
    old = old[:old.index("\n\n\n") + 3]
    new = '''UNCHECKED_LINES = (
        "- UNCHECKED: the CSV export — no reviewer ran it\\n"
        "  `- UNCHECKED: the phone layout — nobody looked`\\n"
    )


    @pytest.mark.parametrize(
        "notes", [SHOWN_LINES, UNCHECKED_LINES, UNCHECKED_LINES + SHOWN_LINES],
        ids=["shown", "unchecked", "both"],
    )  # fmt: skip
    def test_an_escalate_of_shown_notes_alone_is_no_reason(tmp_path, capsys, notes) -> None:
        """465 R4, 831 R5: an ESCALATE whose only lines are `- SHOWN:` or `- UNCHECKED:` notes is
        `NO_REASON`, the approver's to mend under `no-reason`, whose prompt says a SHOWN line goes on a
        READY; neither kind is a gate or a look reason, and neither files a ledger line."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _round(root, 1)
        _decision(root, notes)
        assert factory.escalation_reasons(folder) == [], factory.escalation_reasons(folder)
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
        assert out["problems"] == [factory.NO_REASON], out["problems"]
        assert factory.unreasoned(folder) == [factory.NO_REASON], factory.unreasoned(folder)
        assert factory.mend_causes("approver", out["problems"]) == ["no-reason"]
        _run(capsys, factory.cmd_decisions, root, "008")
        ledger = folder / "decisions.md"
        filed = ledger.read_text(encoding="utf-8") if ledger.is_file() else ""
        assert "SHOWN" not in filed and "UNCHECKED" not in filed and "CSV" not in filed, filed
        said = factory.prompt_part("mend", "reason")
        assert "`- SHOWN:`" in said and "READY" in said, said


    '''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n 'def unreasoned' -A8 plugins/factory/scripts/factory.py | head -12; uv run --group dev pytest -q tests/test_factory_decisions.py -k 'escalate_of_shown' 2>&1 | grep -e '^E  ' -e passed -e failed | head
Exit: 0
Stages: 1 0 0
Output:
    E       AttributeError: module 'factory_under_test' has no attribute 'unreasoned'
    E       AttributeError: module 'factory_under_test' has no attribute 'unreasoned'
    E       AttributeError: module 'factory_under_test' has no attribute 'unreasoned'
    3 failed, 245 deselected in 0.62s

### Call 61

Command:
    grep -rn 'def unreasoned\|def _unreasoned\|NO_REASON =' plugins/factory/scripts/ scripts/ | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/run_state.py:133:def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    plugins/factory/scripts/factory.py:4243:NO_REASON = (

### Call 62

Command:
    sed -n 125,160p plugins/factory/scripts/run_state.py; grep -n 'run_state.unreasoned\|unreasoned(' plugins/factory/scripts/factory.py tests/*.py | head -5
Exit: 0
Stages: 0 0
Output:
        if risky := [no_risk_text(r["text"]) for r in reasons
                     if r["kind"] == "look" and r["risk"] is None]:  # fmt: skip
            return risky
        if any(d["open"] and d["kind"] in ("blocking", "default") for d in ledger):
            return []
        if factory.approver_weighing(folder)[1] or reasons:
            return []
        lines = (folder / "decision.md").read_text(encoding="utf-8").splitlines()
        return (
            []
            if factory.run_records.RECONSIDER in [line.strip() for line in lines]
            else [factory.NO_REASON]
        )


    def prechecked(root: Path, folder: Path) -> bool:
        """Whether change `folder` needs no `precheck` (308 R8): it has no `checks.md`, or its
        vouched `build/land-accept.md` holds an attempt (a pass, a failure or a held one) on the build
    tests/test_factory_agent.py:2367:        return "approver", factory.run_state.unreasoned(folder, [], "ESCALATE")
    tests/test_factory_decisions.py:2981:    assert factory.unreasoned(folder) == [factory.NO_REASON], factory.unreasoned(folder)

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    s = p.read_text()
    old = '''    assert factory.unreasoned(folder) == [factory.NO_REASON], factory.unreasoned(folder)
    '''
    new = '''    unreasoned = factory.run_state.unreasoned(folder, factory.read_ledger(folder), "ESCALATE")
        assert unreasoned == [factory.NO_REASON], unreasoned
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    p = Path("plugins/factory/scripts/run_state.py")
    s = p.read_text()
    old = "`RECONSIDER` section, a `- SHOWN:` line being no reason (465 R4); else each look of the"
    assert s.count(old) == 1
    s = s.replace(old, "`RECONSIDER` section, a `- SHOWN:` or `- UNCHECKED:` note being no reason (465 R4, 831 R5);\n    else each look of the")
    p.write_text(s)
    EOF
    sed -n 133,141p plugins/factory/scripts/run_state.py; uv run --group dev pytest -q tests/test_factory_decisions.py -k 'escalate_of_shown' 2>&1 | grep -e '^E  ' -e passed -e failed | head
Exit: 0
Stages: 0 0 0
Output:
    def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
        """`[factory.NO_REASON]` when the decision is ESCALATE and gives no reason the script reads
        (246 R12): no open blocking or default line in the ledger, no escalated default
        (`approver_weighing()`), no `gate` or `look` reason (`escalation_reasons()`), and no
        `RECONSIDER` section, a `- SHOWN:` or `- UNCHECKED:` note being no reason (465 R4, 831 R5);
        else each look of the
        decision with no risk that reads (`look_risk()`, R5), `no_risk_text()`'s, under the same
        `no-reason` mend; else []."""
        if decision != "ESCALATE":
    3 passed, 245 deselected in 0.52s

### Call 64

Command:
    grep -n 'def escalation_reasons' -A25 plugins/factory/scripts/factory.py
Exit: 0
Output:
    4189-    path = folder / "decision.md"
    4190-    if not path.is_file():
    4191-        return []
    4192-    found = []
    4193-    raw = path.read_text(encoding="utf-8")
    4194-    lines = [run_records.unwrapped(line) for line in raw.splitlines()]
    4195-    for i, line in enumerate(lines):
    4196-        m = run_records.REASON_RE.match(line)
    4197-        if not m or re.fullmatch(r"D\d+", m.group(1)):
    4198-            continue
    4199-        word, text = m.group(1), m.group(2)
    4200-        if word == "gate":
    4201-            found.append({"kind": word, "text": text})
    4202-            continue
    4203-        said = text if word == "look" else f"{word}: {text}"
    4204-        found.append(
    4205-            {"kind": "look", "text": said, "risk": run_records.look_risk(line, lines[i + 1 :])}
    4206-        )
    4207-    if look := run_records.reconsider_look(raw):
    4208-        found.append({"kind": "reconsider", "text": look})

### Call 65

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k 'escalate_of_shown' 2>&1 | grep -e '^E  .*assert' -e passed -e failed | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert [{'kind': 'lo...'risk': None}] == []
    E       assert [{'kind': 'lo...'risk': None}] == []
    2 failed, 1 passed, 245 deselected in 0.53s

### Call 66

Command:
    git diff --stat -- plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_factory_decisions.py -k 'escalate_of_shown or both_kinds or shown_lines' 2>&1 | tail -1; grep -n 'def test_autopilot_lands_shown_notes_as_its_own' -B5 -A45 tests/test_autopilot.py
Exit: 0
Output:
    4256-    folder = root / ".sdlc" / "work" / NAME
    4257-    line = "- [x] D2 (builder round 1, blocking): Add one? → decided{}: add a requirement: X"
    4258-    path = _ledger(folder, line.format(" by autopilot"))
    4259-    causes = ap.hold_causes(root, root, folder, {"guards": []})
    4260-    assert "a requirement only the person adds: D2" in causes, causes
    4261-    path.write_text(f"# Decisions\n\n{line.format('')}\n", encoding="utf-8")
    4262-    assert not any("requirement" in c for c in ap.hold_causes(root, root, folder, {"guards": []}))
    4263-
    4264-
    4265-# ---------------------------------------------------------------- 440: autopilot's replies redacted
    4266-
    4267-HOST_PATTERN = r"(?i)\bwidget-\d+\b"
    4268-REDACTS = f"[evidence]\nredact = ['{HOST_PATTERN}']\n"
    4269-
    4270-
    4271-@pytest.mark.parametrize("task", ["wave", "intent"])
    4272-@pytest.mark.parametrize("redact", [True, False])
    4273-def test_autopilots_replies_are_filed_redacted(tmp_path, capsys, monkeypatch, task, redact) -> None:
    4274-    """440: with the base branch's `[evidence] redact` set, the planner's `waves/wave-<n>.md` and
    4275-    the intent-writer's `intents/<seed>.md` hold no match of it, each written `<redacted>` as a

### Call 67

Command:
    grep -n 'def land_signals' -A30 plugins/factory/scripts/landing.py | head -45; grep -n 'land_signals(' plugins/factory/scripts/*.py tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    1904-    the base branch's tip (preflight's `ci`), and what the build doesn't follow yet
    1905-    (`unbuilt_signals()`, 456 R7). The exclusions
    1906-    are an irreversible path the approver proposed no way back for, a bug it proposed that
    1907-    `bad_bugs()` refuses, and an open default the build doesn't follow yet
    1908-    (`factory.unfollowed_defaults()`, 693 R7), which no yes may confirm.
    1909-    A nit to file is a signal, so no agent's nit is filed without the person's yes. `unreviewed` is
    1910-    `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
    1911-    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
    1912-    the same order (216 R25). `behind` is how far the change's branch is behind the base branch
    1913-    and the paths both changed since they parted (`_behind_base()`), a signal at `[land] behind`
    plugins/factory/scripts/factory.py:4572:# The terms the landing showed, by kind, as `land_signals()` words each (581 R13).
    plugins/factory/scripts/landing.py:1398:# Each signal's kind (216 R25), in the order `land_signals()` can give them: what autopilot's
    plugins/factory/scripts/landing.py:1883:def land_signals(
    plugins/factory/scripts/landing.py:2494:    `land_signals()` reads them only there (817 R12). (0, []) when git can't tell."""
    plugins/factory/scripts/landing.py:2523:    signals, excluded = land_signals(
    plugins/factory/scripts/landing.py:3565:    signals, excluded = land_signals(
    plugins/factory/scripts/patch_round.py:900:    and what changed as `land_signals()` words it, or None: a path, key, case or open ledger line
    tests/test_autopilot.py:274:    """R25: every string `land_signals()` gives comes with its kind, in order, each one of
    tests/test_autopilot.py:315:    signals, _ = L.land_signals(
    tests/test_autopilot.py:336:    signals, _ = L.land_signals(folder, root, "READY", {"land": {"auto": True}}, kinds=kinds)

### Call 68

Command:
    sed -n 270,345p tests/test_autopilot.py
Exit: 0
Output:
        assert set(kinds) <= set(L.SIGNAL_KINDS)
        assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
        assert list(dict.fromkeys(kinds)) == [k for k in L.SIGNAL_KINDS if k in kinds], "in order"
        assert L.SIGNAL_KINDS.index("commands") == L.SIGNAL_KINDS.index("deploy") + 1
        assert kinds[signals.index('sets what a close runs: git.push: unset → ["close"]')] == "commands"
        assert kinds[signals.index("impact: breaking")] == "impact"
        kept = "the landing review kept 1 change(s) in land-2: /sdlc-factory:build 008 builds them"
        assert kinds[signals.index(kept)] == "unbuilt", signals
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (None, "boom"))
        kinds = []
        signals, _ = L.land_signals(folder, root, "READY", {"land": {"auto": True}}, kinds=kinds)
        assert kinds == ["unread"] and len(signals) == 1
        # `land-check` prints each change's kinds beside its signals.
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (pre, ""))
        monkeypatch.setattr(
            factory.parking,
            "ready",
            lambda root: [{"change": NAME, "worktree": str(root), "decision": "READY", "overlaps": []}],
        )
        monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg, owners=None: [])

### Call 69

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k 'every_signal_has_a_kind or lands_shown_notes' 2>&1 | grep -e '^E  .*assert' -e passed -e failed | head; grep -n '^def _change\|^def _config' -A12 tests/test_autopilot.py | head -30
Exit: 0
Stages: 0 0
Output:
            cases = {"failed": [{"case": "c1", "graders": []}], "skipped": "over budget"}
                     "checks": [{"name": "c", "command": "x", "passed": False}],
    E       assert {'assumed', '...s', 'ci', ...} == {'assumed', '...s', 'ci', ...}
    E       assert 'Shown at landing:\n- the copy — it reads flat' in "Reopen saved drafts\n\nReal prose, not a template. See .sdlc/work/008-reopen-drafts/.\n\nApprover's notes:\n- the cop...it reads flat\n\nLanding signals unrecorded: it lande
    2 failed, 234 deselected in 0.50s
    244:def _config(**over) -> dict:
    245-    cfg = dict(ap.CONFIG)
    246-    cfg["debt_weights"] = dict(ap.DEBT_WEIGHTS)
    247-    base = {k: factory.run_records.RISK_OTHER for k in factory.landing.SIGNAL_KINDS}
    248-    cfg["risk_weights"] = {**base, **ap.RISK_WEIGHTS, **ap.RISK_FACTORS}
    249-    cfg["guards"] = []
    250-    return {**cfg, **over}
    251-
    252-
    253-def test_review_debt_is_counted_by_kind() -> None:
    254-    """R24: each kind at its weight, a call named twice counted once, a kind with no weight
    255-    counted at none."""
    256-    calls = [

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''             "shown": ["the copy — reads flat"]}  # fmt: skip
        monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)''',
    '''             "shown": ["the copy — reads flat"], "unchecked": ["the CSV — no one ran it"]}  # fmt: skip
        monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)''')
    old = s[s.index("def test_autopilot_lands_shown_notes_as_its_own"):s.index("def test_autopilot_holds_its_own_amendment_answer")]
    new = '''@pytest.mark.parametrize(
        ("notes", "weighs"),
        [("- SHOWN: the copy — it reads flat\\n", False),
         ("- UNCHECKED: the CSV — no reviewer ran it\\n", True),
         ("- SHOWN: the copy — it reads flat\\n- UNCHECKED: the CSV — no reviewer ran it\\n", True)],
        ids=["plain", "unchecked", "both"],
    )  # fmt: skip
    def test_autopilot_lands_shown_notes_as_its_own(tmp_path, notes, weighs) -> None:
        """465 R12, 831 R10: a change autopilot lands with notes carries `Sdlc-Landed: by=autopilot`,
        never the person's; an `- UNCHECKED:` note gives the `shown` signal, which counts in its change
        risk, and `- SHOWN:` notes alone give none; `shown` stays a kind."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text(f"DECISION: READY\\n\\nFine.\\n\\n{notes}", encoding="utf-8")
        L = factory.landing
        text = L.land_message(root, folder, "autopilot", False)
        assert "Approver's notes" in text and "Shown at landing" not in text, text
        assert sdlc.metrics.parse_trailers(text)["landed"]["by"] == "autopilot"
        assert "shown" in L.SIGNAL_KINDS and "shown" in sdlc.metrics.LANDED_SIGNALS
        parts = {"undone": [], "nits": [], "cases": {}, "person": [], "checks": [],
                 "shown": L.decision_shown(folder), "unchecked": L.decision_unchecked(folder)}  # fmt: skip
        kinds: list[str] = []
        signals, _ = L.land_signals(folder, root, "READY", {"land": {"auto": True}}, {}, kinds=kinds,
                                    probe=False, parts=parts)  # fmt: skip
        shown = [(k, s) for k, s in zip(kinds, signals, strict=True) if k == "shown"]
        assert shown == ([("shown", "notes on what went unchecked: 1")] if weighs else []), signals
        changes = {"008-a": {"place": "landed", "signals": shown}}
        risk = factory.run_records.change_risk({"config": _config(), "changes": changes})
        want = factory.run_records.RISK_OTHER if weighs else 0
        assert risk["by_change"] == {"008-a": want}, risk


    '''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k 'every_signal_has_a_kind or lands_shown_notes' 2>&1 | grep -e '^E  ' -e passed -e failed | head
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'reviewers'
    E       KeyError: 'reviewers'
    E       KeyError: 'reviewers'
    3 failed, 1 passed, 234 deselected in 1.28s

### Call 71

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k 'lands_shown_notes and plain' 2>&1 | grep -B12 "KeyError: 'reviewers'" | head -30
Exit: 0
Stages: 1 0 0
Output:
            newer of the two; and the docs round's reading (`docs_round`, or None, 271), a round complete
            once its docs reviewer replied and never beyond `[light]`; and the replies `runs/unrun` lists
            (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`,
            `UNRUN_CHANGED`); and at the light depth the panel its builder laid out (`panel`,
            `panel_reading()`, 569), its skipped reviewers out of `reviewers` before the joining ones
            are added, so every reader of the run's reviewers sees one panel. Each round carries
            `expected`, the reviewers it was judged against, and `finished`, true while it is `complete` or
            a vouched mark says it was (`finished_marked()`, 747 R12), for the findings' readers alone."""
            unrun, forged = unrun_replies(root, folder)
            record = trial.taken(root, folder, 1)
    >       rounds, problems = read_rounds(folder, cfg["reviewers"], unrun=unrun, trial_record=record)
                                                   ^^^^^^^^^^^^^^^^
    E       KeyError: 'reviewers'

### Call 72

Command:
    grep -n 'factory.config(\|factory.load_config\|factory.read_config\|def config(' tests/test_autopilot.py plugins/factory/scripts/factory.py | head -5
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 73

Command:
    grep -n 'cfg = factory\.[a-z_]*(' plugins/factory/scripts/landing.py | head -5
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 74

Command:
    sed -n 2505,2530p plugins/factory/scripts/landing.py
Exit: 0
Output:
        from it, and a train's `addition_refusal()` reads a change the marshal adds by it, with no
        `probe` (604 R3), which `land --by auto` runs before its commit."""
        worktree = Path(r["worktree"])
        folder = worktree / factory.work_rel(worktree) / r["change"]
        pre, said = _preflight(folder, worktree)
        owners = factory.round_edits.put_back_owners(worktree, folder)
        unreviewed = _unreviewed_at_test(worktree, folder, cfg, owners)
        base = factory._base(worktree)
        bound = cfg["land"].get("behind", factory.DEFAULTS["land"]["behind"])
        kinds: list[str] = []
        named: list[dict] = []
        parts: dict = {}
        signals, excluded = land_signals(
            folder,
            worktree,
            r["decision"],
            cfg,
            pre or {},
            unreviewed=unreviewed,
            kinds=kinds,

### Call 75

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    old = '''    signals, _ = L.land_signals(folder, root, "READY", {"land": {"auto": True}}, {}, kinds=kinds,
                                    probe=False, parts=parts)  # fmt: skip'''
    new = '''    cfg = json.loads(json.dumps(factory.DEFAULTS))
        signals, _ = L.land_signals(folder, root, "READY", cfg, {}, kinds=kinds, probe=False,
                                    parts=parts)  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n '^import json' tests/test_autopilot.py; uv run --group dev pytest -q tests/test_autopilot.py -k 'lands_shown_notes' 2>&1 | grep -e '^E  ' -e passed -e failed | head
Exit: 0
Stages: 0 0 0
Output:
    13:import json
    3 passed, 235 deselected in 0.58s

### Call 76

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k 'lands_shown_notes' 2>&1 | grep -e '^E  .*assert' -e passed -e failed | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert [('shown', 'n...nchecked: 1')] == []
    E       assert [] == [('shown', 'n...nchecked: 1')]
    2 failed, 1 passed, 235 deselected in 0.46s

### Call 77

Command:
    sed -n 4205,4228p tests/test_autopilot.py
Exit: 0
Output:
            "  - RISK: medium: a reader misses the second line\n\n"
            "## Reconsider the approach\n\nSplit it.\n",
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

### Call 78

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k 'notes_add_no_hold' 2>&1 | grep -e '^E  ' -e passed -e failed | head
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 238 deselected in 1.49s

### Call 79

Command:
    grep -n 'def hold_causes' -A40 plugins/factory/scripts/autopilot.py | grep -n 'return\|causes = \|causes.append' | head
Exit: 0
Stages: 0 0 0
Output:
    12:1124-    causes = contract_lines(folder)
    17:1129-        causes.append(f"touches guarded paths: {', '.join(touched[:5])}")
    19:1131-        causes.append(f"touches the code this run runs: {', '.join(runs[:5])} (held whatever "
    24:1136-            causes.append("the approver asks to reconsider the approach")
    26:1138-            causes.append("the approver escalated on the gate")
    31:1143-        causes.append(f"a reviewer's or the approver's default no build made: {ids}")
    36:1148-            causes.append(f"a finding no person has seen: {d['id']}")
    39:1151-            causes.append(f"a look only the person answers: {d['id']}")
    41:1153-        causes.append(f"a requirement only the person adds: {d['id']}")

### Call 80

Command:
    sed -n 1120,1130p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        `read_only_command()` refuses, an open finding (378 R14), which no person has seen, an open
        current look (465 R12), the person's choice, or a blocking line autopilot answered `add a
        requirement:`. Skills' cases, and what `land-check`
        excludes, are read at landing (`land_batch()`)."""
        causes = contract_lines(folder)
        base = factory._base(tree)
        changed = factory._changed_paths(tree, base) if base else []
        touched = factory.risk_paths(changed, mine["guards"])
        if touched:
            causes.append(f"touches guarded paths: {', '.join(touched[:5])}")
        if runs := factory.risk_paths(changed, own_paths(main)):

### Call 81

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k 'notes_add_no_hold' 2>&1 | grep -e '^E  .*assert' -e passed -e failed | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert ['a look only... answers: D1'] == ['the CSV — n... answers: D1']
    E       assert ['a look only... answers: D1'] == ['the CSV — n... answers: D1']
    2 failed, 238 deselected in 1.33s

### Call 82

Command:
    grep -n 'SHOWN\|^#\|information' plugins/factory/agents/approver.md
Exit: 0
Output:
    8:# Approver
    18:## What you're given
    47:## How to decide
    80:it on the decision, READY or ESCALATE, as a `- SHOWN:` line (below), which the landing shows and
    81:its yes records as seen. An open finding of any severity is never a SHOWN line: it is a look the
    90:## Weigh each open default
    130:## What you return
    163:  `- SHOWN: <what> — <why it is worth seeing>`. Information only, never a reason to escalate and

### Call 83

Command:
    sed -n 70,90p plugins/factory/agents/approver.md; sed -n 130,200p plugins/factory/agents/approver.md
Exit: 0
Output:
      the plugin's process guide), judged as `/sdlc:bug` would, and the paths the fault is in. Never
      guess a word: with none that fits, carry it as a seed. A word that isn't the doc's, no paths, or
      a bug on any other item keeps the change out of the landing, for `/sdlc:ship`. Use
      `- UNDONE: <item text> → nit: <path>[, <path>…]: <title> {<theme> <cost> <value>}` rather
      than `→ seed:` for a small, local fix on named paths that a later change on those paths can
      take in, weighed as a reviewer weighs a nit, its cost `S` or `M` and its value `med` or `low`:
      it is filed as a `[nit]`, offered to the next change on its paths. One with no path, no weights,
      or weights outside those is carried as a seed, saying why. A long line may
      wrap onto lines indented under it, its `→` and disposition among them: they are read joined with
      single spaces, up to the first line that isn't indented deeper or starts `- UNDONE:` or
      `- RECOVER:`. `/sdlc-factory:land` shows them in its question and writes them on the person's yes; an item
      with no line is carried as a seed titled by its own text, never dropped or filed as a bug.
    - **How to recover**, when the prompt names irreversible paths the diff touches: one line per path
      or group, `- RECOVER: <path or glob>: <the way back>`, the command that reverses it or
      `fix forward:` and what the follow-up change would do. The subject is a path, a directory ending
      in `/`, a glob, a comma-separated list of them, or a brace list (`skills/{intent,spec}/SKILL.md`);
      a `(…)` note after one is ignored. A way back that takes steps ends its line with a colon and
      gives them as a list indented under it, each step on its own line; every indented line is shown
      and committed with the item. Start from `plan.md`'s Rollback where there is one, else from the
      paths actually touched and the reviews, always checked against those paths. It goes into the

### Call 84

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/approver.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''it on the decision, READY or ESCALATE, as a `- SHOWN:` line (below), which the landing shows and
    its yes records as seen. An open finding of any severity is never a SHOWN line: it is a look the''',
    '''it on the decision, READY or ESCALATE, as a `- SHOWN:` line, or `- UNCHECKED:` (below), which the
    landing shows and its yes records as seen. An open finding of any severity is never a SHOWN line: it is a look the''')
    rep('''- **What the person should see at the landing**, on either decision, one line each:
      `- SHOWN: <what> — <why it is worth seeing>`. Information only, never a reason to escalate and
      never an open finding: the landing's question shows it, and its yes records it as seen.
    ''', '''- **What the person should see at the landing**, on either decision, one line each, of two kinds.
      Both are information only, never a reason to escalate, never an `- ESCALATED:` line, never a
      look and never an open finding; the landing shows both, and the commit keeps them:
      - `- SHOWN: <what> — <why it is worth seeing>`, a plain note, which lets the landing go ahead
        without asking.
      - `- UNCHECKED: <what no reviewer checked> — <why it is worth seeing>`, for a note that says a
        reviewer didn't read, run or check something (a diff no reviewer read, a test nobody ran, a
        path the rounds left out). It makes the landing ask. When unsure which kind a note is, use
        `- UNCHECKED:`.
    ''')
    p.write_text(s)
    EOF
    sed -n 76,84p plugins/factory/agents/approver.md
Exit: 0
Output:
    **Information is no reason to escalate.** An ESCALATE carries only choices the person makes. What
    they need only see (a question's wording to read, where a reading comes from, a cause written up
    with no fix, a test that leans on the session's settings) never makes the decision ESCALATE: give
    it on the decision, READY or ESCALATE, as a `- SHOWN:` line, or `- UNCHECKED:` (below), which the
    landing shows and its yes records as seen. An open finding of any severity is never a SHOWN line: it is a look the
    person decides, to accept as built, file in the register or send back for a fix. A check only the
    person can run is a `- PERSON:` line (below), shown by the landing as a person's step, never a
    look. What escalates still escalates: an open Critical or High finding, a disagreement, a

### Call 85

Command:
    sed -n 76,90p plugins/factory/agents/approver.md; git diff plugins/factory/agents/approver.md | head -60
Exit: 0
Stages: 0 0
Output:
     departure from the spec, a requirement with no test that would fail without it, a destructive
    @@ -159,9 +160,15 @@ even a sentence of your own. Then:
       approach` for a run that can't converge. That section asks for a restart: it is filed as a
       blocking line whose options are `restart` and `keep as built`, its text the section's first
       sentence, so make that sentence the one the person most needs to read.
    -- **What the person should see at the landing**, on either decision, one line each:
    -  `- SHOWN: <what> — <why it is worth seeing>`. Information only, never a reason to escalate and
    -  never an open finding: the landing's question shows it, and its yes records it as seen.
    +- **What the person should see at the landing**, on either decision, one line each, of two kinds.
    +  Both are information only, never a reason to escalate, never an `- ESCALATED:` line, never a
    +  look and never an open finding; the landing shows both, and the commit keeps them:
    +  - `- SHOWN: <what> — <why it is worth seeing>`, a plain note, which lets the landing go ahead
    +    without asking.
    +  - `- UNCHECKED: <what no reviewer checked> — <why it is worth seeing>`, for a note that says a
    +    reviewer didn't read, run or check something (a diff no reviewer read, a test nobody ran, a
    +    path the rounds left out). It makes the landing ask. When unsure which kind a note is, use
    +    `- UNCHECKED:`.
     - **A check only the person runs** that the builder's reports didn't name, one line each:
       `- PERSON: <what, who runs it>`. The landing shows it among the person's steps, never as a look.
     - **For the person at ship**: what to look at first in the diff, and each published interface

### Call 86

Command:
    wc -c plugins/factory/skills/land/SKILL.md; grep -n 'shown\|Shown\|clear\|^## \|^### ' plugins/factory/skills/land/SKILL.md | head -60
Exit: 0
Stages: 0 0
Output:
    112:`preview`, the dialog's text, `changed` then `shown`, cut past 40 lines (`--asking`, run only in
    114:`clear`, true when no change in the batch has a signal (a change with `- SHOWN:` notes has the
    115:`shown` signal, so the person sees them).
    117:## Step 1 — Show it
    126:disposition (`→ seed: <title>`, `→ dropped: <reason>`, or a bug's `shown` line, `filed as a bug,
    133:nit to file, its `shown` line, `[nit] <title> (<theme>, <cost>, <value>; <paths>)`; the
    147:**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    163:each change from a fresh checkout of the base branch, its reason in the host's words, shown under
    176:## Step 2 — WAIT for explicit approval
    178:Only when the batch isn't clear. Run `land-check` once more with `--asking`, recording what this
    185:Ask from that run's output alone (`clear` true approves itself, as Step 1 says; a refusal stops).
    198:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    208:`land-check --asking`'s `preview` (`shown`, led by what changed since, cut by the script), as
    210:ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet.
    220:`patch` or `none`) from what they typed, asking as plain text when either is unclear: no second
    223:## Step 3 — The train, unattended
    243:On `yes, land directly`, add `--way direct` (`pr.md`). A clear batch, which approves itself, never
    294:## Step 4 — Report and stop
    321:## Out of scope
    326:  checks the yes covered or both the list and the approver cleared.

### Call 87

Command:
    sed -n 88,116p plugins/factory/skills/land/SKILL.md; sed -n 294,320p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    its undo, or the person resumed past it; and what the person does next: for a `patch` or
    `marshal` cause or changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,
    then `/sdlc-factory:land <NNN>`; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
    from its worktree only where the reason says `ship it by hand`), put back by a stop,
    excluded, or not reached. For a landed change, each acceptance check and its result, passed, failed or timed out (and again as stacked), the
    cases' score or why they were skipped (run before any stack), each undone item's disposition and
    where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
    what was pushed, or that nothing was, and that nothing was tagged.

    Then each hold the landing released, from the loop's `released`, naming the change: each open
    change held on one that closed here, with nothing left to wait on. A plain hold (`approves`
    null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
    in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
    whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks. When an
    item's `instructions` names a line, show its `id` and `words` with the released change before
    saying it may start. A `released_problem` is said
    as it is worded.

    Then each of the loop's `fixes_unknown`, a landed or proposed change whose close recorded a bug
    it fixes as `unknown`: name the change, the bug's `ids` and its `why`, as worded.

### Call 88

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''decisions, `How to recover:` lines, agents' nits to file, `Shown at landing:`, the approver's
    `- SHOWN:` notes, information it gives the person to see, which the yes records as seen and the
    commit carries under `Shown at landing:`, `Findings to read`, its `findings` part: each finding''',
    '''decisions, `How to recover:` lines, agents' nits to file, `Approver's notes on what went
    unchecked:` and `Approver's notes:`, its `unchecked` and `shown` parts, the approver's
    `- UNCHECKED:` and `- SHOWN:` notes, information it gives the person to see, which the yes records
    as seen and the commit carries under the same heads, `Findings to read`, its `findings` part: each finding''')
    rep('''`clear`, true when no change in the batch has a signal (a change with `- SHOWN:` notes has the
    `shown` signal, so the person sees them).''',
    '''`clear`, true when no change in the batch has a signal (of the approver's notes, only an
    unchecked one makes a change ask: its `shown` signal, `notes on what went unchecked: <n>`).''')
    rep('''where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
    what was pushed, or that nothing was, and that nothing was tagged.''',
    '''where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
    what was pushed, or that nothing was, and that nothing was tagged. List each item of the loop's
    `notes`, a change no person's yes covered, under its change: its `unchecked` notes as unchecked,
    then its `shown` ones as the approver's notes.''')
    p.write_text(s)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md; grep -c 'notes on what went unchecked' plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       27748 plugins/factory/skills/land/SKILL.md
    1

### Call 89

Command:
    git grep -n -e 'Shown at landing' -e 'notes to see at landing' -- plugins docs scripts README.md; echo ---; git grep -n -e 'SHOWN:' -- README.md docs plugins/factory/README.md plugins/factory/skills plugins/factory/prompts | grep -v 'SHOWN AT LANDING'
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:180:  (`- SHOWN:`) asks nothing: the landing shows it, under `Shown at landing:`, and its yes records
    ---
    docs/REFERENCE.md:4033:  Information the person need only see is a `- SHOWN: <what> — <why>` line on the approver's
    plugins/factory/README.md:180:  (`- SHOWN:`) asks nothing: the landing shows it, under `Shown at landing:`, and its yes records
    plugins/factory/README.md:2114:`escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`, the approver's `- SHOWN:`
    plugins/factory/prompts/mend.md:50:Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on i
    plugins/factory/skills/decide/SKILL.md:25:only shows (`- SHOWN:`) is no item here: the landing shows it. This skill asks the person what is left, on one change, one item
    plugins/factory/skills/land/SKILL.md:105:`- UNCHECKED:` and `- SHOWN:` notes, information it gives the person to see, which the yes records

### Call 90

Command:
    sed -n 172,186p plugins/factory/README.md; echo ----; sed -n 2108,2120p plugins/factory/README.md; echo ----; sed -n 4020,4045p docs/REFERENCE.md; echo ---; sed -n 20,28p plugins/factory/skills/decide/SKILL.md
Exit: 0
Output:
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
    ---
    question (`- CONFIRM:`, on a READY: the landing's yes confirms them, so this skill shows them and
    asks none unless the person names it), and escalates the rest, with any other reason it escalates for: a `look`, filed in the
    ledger for the person to decide (accept it as built, file it in the register, or send it back for
    a fix), a request to reconsider the approach, filed as a blocking line asking for a restart, or a
    `gate`, which the hand gate clears once it is green on the change as it stands. What the approver
    only shows (`- SHOWN:`) is no item here: the landing shows it. This skill asks the person what is left, on one change, one item
    at a time, with what they need to judge it in front of them, and records their answers where the
    supervisor records its own: `- [x] … → decided: <answer>`.

### Call 91

Command:
    sed -n 4045,4050p docs/REFERENCE.md
Exit: 0
Output:
      a change with an open look (`a look only the person answers: D<n>`), and lands SHOWN notes as
      its own call, `Sdlc-Landed: by=autopilot`.
    - **Requirements added.** At Tier 2, a direction asking for what no numbered requirement covers
      comes back as a blocking decision offering `add a requirement: <words>`. The person's answer
      starting with those words makes `verdicts` name `amend`, and `factory.py amend NNN` adds one line
      to `spec.md`'s `## Requirements`, `R<k>. <words> (added by D<n>)`, editing nothing else, before

### Call 92

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path)
        s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, (path, old)
            s = s.replace(old, new)
        p.write_text(s)

    edit("docs/REFERENCE.md", [(
    '''- **What the approver shows, and what it asks.** An ESCALATE carries only choices the person makes.
      Information the person need only see is a `- SHOWN: <what> — <why>` line on the approver's
      decision, READY or ESCALATE, never a reason to escalate: an ESCALATE whose only reasons are
      SHOWN lines is mended once, as one with no reason. The landing lists them under `Shown at
      landing:`, a change with any carries the `shown` signal so the batch never passes itself, its
      question says `its approver's notes seen as shown`, and its commit keeps them under `Shown at
      landing:`. An open finding of any severity is never a SHOWN line: it is a look, with its risk,''',
    '''- **What the approver shows, and what it asks.** An ESCALATE carries only choices the person makes.
      Information the person need only see is a note on the approver's decision, READY or ESCALATE,
      never a reason to escalate, of two kinds: a plain `- SHOWN: <what> — <why>` line, and an
      `- UNCHECKED: <what no reviewer checked> — <why>` line for what a reviewer didn't read, run or
      check, the kind the approver uses when unsure. An ESCALATE whose only reasons are notes is
      mended once, as one with no reason. The landing lists them under `Approver's notes on what went
      unchecked:` and then `Approver's notes:`, and its question says `its approver's notes seen as
      shown`. Only an unchecked note makes a change ask: it carries the `shown` signal (`notes on what
      went unchecked: <n>`), so its batch never passes itself, while plain notes alone let a clear
      batch land without asking, its report listing them. Either way its commit keeps them under the
      same two heads, whoever landed it. A decision written before the unchecked kind holds plain
      notes alone. An open finding of any severity is never a SHOWN line: it is a look, with its risk,'''),
    ('''  a change with an open look (`a look only the person answers: D<n>`), and lands SHOWN notes as
      its own call, `Sdlc-Landed: by=autopilot`.''',
    '''  a change with an open look (`a look only the person answers: D<n>`), and lands a change with
      unchecked notes as its own call, `Sdlc-Landed: by=autopilot`.''')])

    edit("plugins/factory/README.md", [(
    '''  spec, `/sdlc-factory:build NNN`) or `keep as built`. What the approver only shows you
      (`- SHOWN:`) asks nothing: the landing shows it, under `Shown at landing:`, and its yes records
      it as seen; a check only you can run is its `- PERSON:` line, among the landing's person's
      steps.''',
    '''  spec, `/sdlc-factory:build NNN`) or `keep as built`. What the approver only shows you asks
      nothing here: a plain note (`- SHOWN:`) is listed under `Approver's notes:` and lets a clear
      landing go ahead without asking, its report and commit keeping it, and a note on what no
      reviewer checked (`- UNCHECKED:`) is listed under `Approver's notes on what went unchecked:` and
      makes the landing ask, its yes recording it as seen; a check only you can run is its
      `- PERSON:` line, among the landing's person's steps.'''),
    ('''`escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`, the approver's `- SHOWN:`
    notes landed as its call.''',
    '''`escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`, the approver's
    `- UNCHECKED:` notes landed as its call.''')])

    edit("plugins/factory/skills/decide/SKILL.md", [(
    '''only shows (`- SHOWN:`) is no item here: the landing shows it.''',
    '''only shows (`- SHOWN:`, `- UNCHECKED:`) is no item here: the landing shows it.''')])

    edit("plugins/factory/prompts/mend.md", [(
    '''A `- SHOWN:` line is no reason: what the person need only see goes on a READY as a `- SHOWN:` line, which the landing shows and its yes records as seen.''',
    '''A `- SHOWN:` or `- UNCHECKED:` line is no reason: what the person need only see goes on a READY as a `- SHOWN:` line, or an `- UNCHECKED:` line for what no reviewer checked, which the landing shows and its commit keeps.''')])
    EOF
    git grep -n -e 'Shown at landing' -e 'notes to see at landing' -- plugins docs scripts; echo "exit $?"
Exit: 0
Output:
    exit 1

### Call 93

Command:
    git grep -n -i -e 'shown. signal' -e 'SHOWN notes' -e 'SHOWN line' -e 'shown notes' -e "approver's notes" -- README.md docs plugins scripts ':!*.py' | grep -v 'SHOWN AT LANDING' 
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:4037:  mended once, as one with no reason. The landing lists them under `Approver's notes on what went
    docs/REFERENCE.md:4038:  unchecked:` and then `Approver's notes:`, and its question says `its approver's notes seen as
    docs/REFERENCE.md:4039:  shown`. Only an unchecked note makes a change ask: it carries the `shown` signal (`notes on what
    docs/REFERENCE.md:4043:  notes alone. An open finding of any severity is never a SHOWN line: it is a look, with its risk,
    plugins/factory/README.md:180:  nothing here: a plain note (`- SHOWN:`) is listed under `Approver's notes:` and lets a clear
    plugins/factory/README.md:182:  reviewer checked (`- UNCHECKED:`) is listed under `Approver's notes on what went unchecked:` and
    plugins/factory/agents/approver.md:81:landing shows and its commit keeps. An open finding of any severity is never a SHOWN line: it is a
    plugins/factory/skills/land/SKILL.md:103:decisions, `How to recover:` lines, agents' nits to file, `Approver's notes on what went
    plugins/factory/skills/land/SKILL.md:104:unchecked:` and `Approver's notes:`, its `unchecked` and `shown` parts, the approver's
    plugins/factory/skills/land/SKILL.md:115:`clear`, true when no change in the batch has a signal (of the approver's notes, only an
    plugins/factory/skills/land/SKILL.md:116:unchecked one makes a change ask: its `shown` signal, `notes on what went unchecked: <n>`).
    plugins/factory/skills/land/SKILL.md:199:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as
    plugins/factory/skills/land/SKILL.md:310:then its `shown` ones as the approver's notes.

### Call 94

Command:
    sed -n 42,52p plugins/factory/scripts/landing.py; grep -n 'def land_parts' -A22 plugins/factory/scripts/landing.py | grep -n -i 'shown\|note\|"""' 
Exit: 0
Stages: 0 0
Output:
    Before the yes, `land-check` (and `land --by auto`'s recheck) runs one more, the base branch's
    `[land] probe`, from a fresh base tree, read-only, its answer a signal alone (`run_probe()`, 365).
    The host's deploy, the base branch's `[commands] land_deploy`, is never one of the factory's: `land
    --close` runs it through `sdlc`'s close, which runs it once after the change lands (448). Here it
    is only named: a `deploy` signal on every change (`base_deploy()`), so no batch that deploys
    passes itself, the question's clause and `shown`'s line, and the loop's stop after a close whose
    deploy stopped, in any state but done, the change landed (`train.py`'s `_deploy_stop()`, 488),
    with each close's deploy in the exit JSON's `deploys`.

    Where the base branch's committed `[git] land` is `"pr"` (`through_pr()`, 555), `land-check` and
    `train --begin` refuse first by `sdlc.py pr-check` (`pr_refusals()`), but for a base only behind,
    2:674-    """What the batch's yes approves for change `folder`, each part empty when it has none: its
    7:679-    (`factory.person_steps()`, never a check), its skills' cases with the cap, its undone notes,
    8:680-    each with its whole text (`note_items()`) and the disposition the approver proposed for its
    9:681-    first line or its whole text (a seed titled by the note's first sentence when none was; a bug
    23:695-    rebase and a green gate (`trim`, `trim_round()`, 651 R4, else None): shown, never a risk

### Call 95

Command:
    sed -n 674,700p plugins/factory/scripts/landing.py
Exit: 0
Output:
        first line or its whole text (a seed titled by the note's first sentence when none was; a bug
        with what the question shows of it; a nit with its weights and what the question shows of it,
        or, when it can't be filed, a seed saying why, 371), its assumed decisions (the open
        defaults, each with what the build assumed, its first `- OPTION:`, and the approver's
        `- CONFIRM:` reason, each None when it has none, and `replaces`, the lines it replaced and who
        raised each, only when it replaced one, `_replaced()`; never one the build doesn't follow
        yet, `factory.unfollowed_defaults()`, 693 R7), the defaults the approver settled, each with its
        reason, never among those to confirm, those it settled that the person overturned
        (`overturned`, each `{id, text, reason, answer}`, R15), the `How to recover:` lines its commit
        will carry, and, read from its worktree `root` with `cfg`, the agents' nits to file as `[nit]`
        entries (`nit_findings()`'s `file`, with the line the question shows of each); the reviewers
        its builder's panel skipped, each with its reason (`skipped_reviewers()`, 569 R12), the UI
        reviewers its last round left out (`left_out_reviewers()`, 651 R14), and the
        round whose full-depth behaviour review lets the landing leave its own out after a clean
        rebase and a green gate (`trim`, `trim_round()`, 651 R4, else None): shown, never a risk
        signal; and for an ESCALATE, how each of its reasons was cleared
        (`escalation_lines()`)."""
        proposed, recover = read_proposals(folder)
        notes = note_items(folder)
        undone = []

### Call 96

Command:
    grep -n 'def land_signals' -A45 plugins/factory/scripts/landing.py | sed -n 14,45p
Exit: 0
Stages: 0 0
Output:
    1909-    (`factory.unfollowed_defaults()`, 693 R7), which no yes may confirm.
    1910-    A nit to file is a signal, so no agent's nit is filed without the person's yes. `unreviewed` is
    1911-    `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
    1912-    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
    1913-    the same order (216 R25). `behind` is how far the change's branch is behind the base branch
    1914-    and the paths both changed since they parted (`_behind_base()`), a signal at `[land] behind`
    1915-    commits or more (289 R1), never an exclusion: `train --begin` brings such a change up to date
    1916-    before its first stack (`_bring_up_behind()`, 415). With `probe`, the base branch's
    1917-    `[land] probe` runs once for the change when set (`run_probe()`, 365 R7): a refusal, or an
    1918-    answer it couldn't read, is a signal, never an exclusion (R8). The close keys the change's own
    1919-    config sets (`close_keys_set()`, 452 R1) are one `commands` signal, a config that won't parse
    1920-    one too (R3); `named`, when given, gets each key the reader named, as `kinds` gets kinds.
    1921-    `owners` is the caller's `put_back_owners()`, read once for every reader here (789). `parts`,
    1922-    when given, is updated with the `land_parts()` answer read here, so `change_entry()` reads it
    1923-    once (817 R13)."""
    1924-    signals, excluded = [], []
    1925-    kinds = [] if kinds is None else kinds
    1926-
    1927-    def add(kind: str, *texts: str) -> None:
    1928-        signals.extend(texts)

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    A nit to file is a signal, so no agent's nit is filed without the person's yes. `unreviewed` is'''
    new = '''    A nit to file is a signal, so no agent's nit is filed without the person's yes, and so is an
        approver's note on what went unchecked, never a plain one (831 R3). `unreviewed` is'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    old = '''    parts = {"undone": [], "nits": [], "cases": {}, "person": [], "checks": [],
                 "shown": L.decision_shown(folder), "unchecked": L.decision_unchecked(folder)}  # fmt: skip
        kinds: list[str] = []
        cfg = json.loads(json.dumps(factory.DEFAULTS))
        signals, _ = L.land_signals(folder, root, "READY", cfg, {}, kinds=kinds, probe=False,
                                    parts=parts)  # fmt: skip
    '''
    new = '''    kinds: list[str] = []
        parts: dict = {}
        cfg = json.loads(json.dumps(factory.DEFAULTS))
        signals, _ = L.land_signals(folder, root, "READY", cfg, {}, kinds=kinds, probe=False,
                                    parts=parts)  # fmt: skip
        assert len(parts["shown"]) + len(parts["unchecked"]) == notes.count("\\n"), parts
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k 'lands_shown_notes or every_signal_has_a_kind or notes_add_no_hold' 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    6 passed, 234 deselected in 1.86s

### Call 98

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Stages: 0 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 99

Command:
    uv run --quiet --script scripts/sdlc.py accept 831 2>&1 | tail -20; git status --short
Exit: 0
Output:
        "checks.md: ## No doc says a plain note makes the landing ask: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file
      ]
    }
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/approver.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/decide/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/run_records.py
     M tests/test_autopilot.py
     M tests/test_factory_decisions.py
     M tests/test_land_question.py
     M tests/test_modules.py
     M tests/test_train.py
     M tests/test_train_marshal.py
    ?? .sdlc/work/

### Call 100

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/831-notes-stop-holding-a-landing/checks.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep("""grep -cF -- '- UNCHECKED: <what no reviewer checked> — <why it is worth seeing>' plugins/factory/agents/approver.md | grep -qx 1
    """, """grep -ozE 'UNCHECKED:[[:space:]]+<what[[:space:]]+no[[:space:]]+reviewer[[:space:]]+checked>[[:space:]]+—[[:space:]]+<why[[:space:]]+it[[:space:]]+is[[:space:]]+worth[[:space:]]+seeing>' plugins/factory/agents/approver.md | tr '\\0' '\\n' | grep -c 'seeing>' | grep -qx 1
    """)
    rep("""grep -cF 'notes on what went unchecked' plugins/factory/skills/land/SKILL.md | grep -qx 1
    """, """grep -ozE 'notes[[:space:]]+on[[:space:]]+what[[:space:]]+went[[:space:]]+unchecked' plugins/factory/skills/land/SKILL.md | tr '\\0' '\\n' | grep -c 'unchecked' | grep -qx 1
    """)
    rep("""git grep -l -e 'Shown at landing' -e 'notes to see at landing' -- plugins docs scripts | grep -c . | grep -qx 0
    grep -qF -- '- UNCHECKED:' plugins/factory/README.md
    grep -qF -- '- UNCHECKED:' docs/REFERENCE.md
    grep -qF "Approver's notes:" plugins/factory/README.md
    grep -qF "Approver's notes:" docs/REFERENCE.md
    """, """grep -rlzE --include='*.py' --include='*.md' --include='*.toml' -e 'Shown[[:space:]]+at[[:space:]]+landing' -e 'notes[[:space:]]+to[[:space:]]+see[[:space:]]+at[[:space:]]+landing' plugins docs scripts | grep -c . | grep -qx 0
    grep -qF -- '- UNCHECKED:' plugins/factory/README.md
    grep -qF -- '- UNCHECKED:' docs/REFERENCE.md
    grep -qzE "Approver's[[:space:]]+notes:" plugins/factory/README.md
    grep -qzE "Approver's[[:space:]]+notes:" docs/REFERENCE.md
    """)
    p.write_text(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 831 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["passed"], d["problems"], d["warnings"], [(c["name"], c["passed"]) for c in d["checks"]])'
Exit: 0
Stages: 1 0
Output:
    False [] ["checks.md: ## The approver's prompt defines the unchecked note once: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:spac

### Call 101

Command:
    grep -n 'greps a phrase in a .md file line by line' scripts/*.py | head -3
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:2282:    "greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't "

### Call 102

Command:
    sed -n 2270,2340p scripts/sdlc.py
Exit: 0
Output:
        fed = False
        for stage in stages:
            words = [w for w in stage if w != "!" and not re.match(r"^\w+=", w)]
            if words and words[0] == "git":  # `git grep`
                words = words[1:]
            if not words:
                continue
            if words[0] in {"tr", "echo", "printf"}:  # joins the lines, or names a file unread
                fed = False
                continue
            if words[0] in {"grep", "egrep", "fgrep"}:
                files = _grep_phrase_files(words[1:])
                if files is not None and (any(_is_doc(f) for f in files) or (fed and not files)):
                    return True
            fed = fed or any(_is_doc(w) for i, w in enumerate(words) if words[i - 1 : i] != [">"])
        return False


    def _is_doc(word: str) -> bool:
        return word.lower().endswith(".md")

### Call 103

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, re
    spec = importlib.util.spec_from_file_location("s", "scripts/sdlc.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    text = open(".sdlc/work/831-notes-stop-holding-a-landing/checks.md").read()
    for block in re.findall(r"```sh\n(.*?)```", text, re.S):
        for line in block.splitlines():
            if m._greps_a_phrase(line): print("FLAG:", line[:90])
    EOF
    sh -c "grep -ozE 'notes[[:space:]]+on[[:space:]]+what[[:space:]]+went[[:space:]]+unchecked' plugins/factory/skills/land/SKILL.md | tr '\0' '\n' | cat -v | head"
Exit: 0
Output:
    FLAG: grep -qzE 'When[[:space:]]+unsure[[:space:]]+which[[:space:]]+kind[[:space:]]+a[[:space:]]
    FLAG: grep -qzE 'never[[:space:]]+a[[:space:]]+reason[[:space:]]+to[[:space:]]+escalate,[[:space
    FLAG: grep -qzE 'as[[:space:]]+a[[:space:]]+`- SHOWN:`[[:space:]]+line,[[:space:]]+or[[:space:]]
    FLAG: grep -qF -- '- UNCHECKED:' plugins/factory/README.md
    FLAG: grep -qF -- '- UNCHECKED:' docs/REFERENCE.md
    notes on what went
    unchecked
    notes on what went unchecked

### Call 104

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md")
    s = p.read_text()
    old = '''decisions, `How to recover:` lines, agents' nits to file, `Approver's notes on what went
    unchecked:` and `Approver's notes:`, its `unchecked` and `shown` parts, the approver's
    `- UNCHECKED:` and `- SHOWN:` notes, information it gives the person to see, which the yes records
    as seen and the commit carries under the same heads, `Findings to read`, its `findings` part: each finding'''
    new = '''decisions, `How to recover:` lines, agents' nits to file, the approver's notes, its `unchecked`
    and `shown` parts (`- UNCHECKED:` and `- SHOWN:` lines, information it gives the person to see,
    each kind under its own head, the unchecked first), which the yes records as seen and the commit
    carries under the same heads, `Findings to read`, its `findings` part: each finding'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    p = Path(".sdlc/work/831-notes-stop-holding-a-landing/checks.md")
    s = p.read_text()
    s = s.replace("`- UNCHECKED:`", "`-[[:space:]]+UNCHECKED:`").replace("`- ESCALATED:`", "`-[[:space:]]+ESCALATED:`").replace("`- SHOWN:`", "`-[[:space:]]+SHOWN:`")
    s = s.replace("grep -qF -- '- UNCHECKED:' plugins/factory/README.md", "grep -qzE -- '-[[:space:]]+UNCHECKED:' plugins/factory/README.md")
    s = s.replace("grep -qF -- '- UNCHECKED:' docs/REFERENCE.md", "grep -qzE -- '-[[:space:]]+UNCHECKED:' docs/REFERENCE.md")
    p.write_text(s)
    EOF
    grep -n 'UNCHECKED\|SHOWN\|ESCALATED' .sdlc/work/831-notes-stop-holding-a-landing/checks.md; uv run --quiet --script scripts/sdlc.py accept 831 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["passed"], d["problems"], d["warnings"], [(c["name"], c["passed"]) for c in d["checks"]])'; git status --short | grep -v '^ M'
Exit: 0
Stages: 0 0
Output:
    15:R1: the prompt gives the `-[[:space:]]+UNCHECKED:` line's form exactly once, says to use it when unsure, and
    19:grep -ozE 'UNCHECKED:[[:space:]]+<what[[:space:]]+no[[:space:]]+reviewer[[:space:]]+checked>[[:space:]]+—[[:space:]]+<why[[:space:]]+it[[:space:]]+is[[:space:]]+worth[[:space:]]+seeing>' plugins/factory/agents/approver.md | tr '\0' '\n'
    20:grep -qzE 'When[[:space:]]+unsure[[:space:]]+which[[:space:]]+kind[[:space:]]+a[[:space:]]+note[[:space:]]+is,[[:space:]]+use[[:space:]]+`-[[:space:]]+UNCHECKED:`' plugins/factory/agents/approver.md
    21:grep -qzE 'never[[:space:]]+a[[:space:]]+reason[[:space:]]+to[[:space:]]+escalate,[[:space:]]+never[[:space:]]+an[[:space:]]+`-[[:space:]]+ESCALATED:`[[:space:]]+line,[[:space:]]+never[[:space:]]+a[[:space:]]+look' plugins/factory/agents
    22:grep -qzE 'as[[:space:]]+a[[:space:]]+`-[[:space:]]+SHOWN:`[[:space:]]+line,[[:space:]]+or[[:space:]]+`-[[:space:]]+UNCHECKED:`[[:space:]]+\(below\)' plugins/factory/agents/approver.md
    43:grep -qzE -- '-[[:space:]]+UNCHECKED:' plugins/factory/README.md
    44:grep -qzE -- '-[[:space:]]+UNCHECKED:' docs/REFERENCE.md
    True [] [] [("The approver's prompt defines the unchecked note once", True), ('The land skill reports the notes of a landing nobody saw', True), ('No doc says a plain note makes the landing ask', True)]
    ?? .sdlc/work/

### Call 105

Command:
    mkdir -p /tmp/p831 && for f in plugins/factory/agents/approver.md plugins/factory/skills/land/SKILL.md plugins/factory/README.md; do git show "HEAD:$f" > "/tmp/p831/$(echo $f | tr / _)"; done; ls /tmp/p831; python3 - <<'EOF'
    import re, subprocess
    text = open(".sdlc/work/831-notes-stop-holding-a-landing/checks.md").read()
    blocks = re.findall(r"^## (.*?)\n.*?```sh\n(.*?)```", text, re.S | re.M)
    swap = {0: ("plugins/factory/agents/approver.md", "plugins_factory_agents_approver.md"),
            1: ("plugins/factory/skills/land/SKILL.md", "plugins_factory_skills_land_SKILL.md"),
            2: ("plugins/factory/README.md", "plugins_factory_README.md")}
    for i, (name, block) in enumerate(blocks):
        path, base = swap[i]
        reverted = block.replace(path, "/tmp/p831/" + base)
        r = subprocess.run(["sh", "-ec", reverted], capture_output=True, text=True)
        print(name, "-> exit", r.returncode, "(against the base's", path + ")")
    EOF
Exit: 0
Output:
    plugins_factory_agents_approver.md
    plugins_factory_README.md
    plugins_factory_skills_land_SKILL.md
    The approver's prompt defines the unchecked note once -> exit 1 (against the base's plugins/factory/agents/approver.md)
    The land skill reports the notes of a landing nobody saw -> exit 1 (against the base's plugins/factory/skills/land/SKILL.md)
    No doc says a plain note makes the landing ask -> exit 1 (against the base's plugins/factory/README.md)

### Call 106

Command:
    git grep -n -e 'notes to see at landing' -e 'Shown at landing' -e '- SHOWN:' -- tests | grep -v 'tests/test_land_question.py:1[0-9][0-9]:\|test_factory_decisions.py:29' | head -30
Exit: 0
Stages: 0 0 0
Output:
    tests/test_autopilot.py:4232:    [("- SHOWN: the copy — it reads flat\n", False),
    tests/test_autopilot.py:4234:     ("- SHOWN: the copy — it reads flat\n- UNCHECKED: the CSV — no reviewer ran it\n", True)],
    tests/test_autopilot.py:4240:    risk, and `- SHOWN:` notes alone give none; `shown` stays a kind."""
    tests/test_autopilot.py:4246:    assert "Approver's notes" in text and "Shown at landing" not in text, text
    tests/test_autopilot.py:4274:    for notes in ("", "- UNCHECKED: the CSV — no reviewer ran it\n- SHOWN: the copy — flat\n"):
    tests/test_board.py:4078:    """465 R2: a READY whose decision holds `- SHOWN:` notes stays in Ready, on the board and in
    tests/test_board.py:4082:           "- SHOWN: the copy on the drafts page — it reads flat\n"
    tests/test_board.py:4083:           "- SHOWN: a test leans on the session's settings — it may flake\n")  # fmt: skip
    tests/test_factory_decisions.py:2890:    "- SHOWN: the copy on the drafts page — it reads flat\n"
    tests/test_factory_decisions.py:2891:    "  `- SHOWN: where the reading comes from — the log, not the board`\n"
    tests/test_factory_decisions.py:2893:    "- SHOWN: a cause written up — with no fix,\n"
    tests/test_factory_decisions.py:2895:    "- SHOWN: the copy on the drafts page — it reads flat\n"
    tests/test_land_question.py:83:    "- SHOWN: the copy on the drafts page — it reads flat\n"
    tests/test_land_question.py:1775:    """Add `- SHOWN:` notes to the change's `decision.md`: lines its `shown` gains."""
    tests/test_land_question.py:1777:    said = "".join(f"- SHOWN: {n}\n" for n in notes)
    tests/test_land_question.py:2096:    decision.write_text(said.replace("- SHOWN: a test may flake\n", ""), encoding="utf-8")
    tests/test_modules.py:3371:    "DECISION: READY\n\n- SHOWN: one — why\n  - SHOWN: two — deeper\n- `SHOWN: three — x`\n"
    tests/test_modules.py:3372:    "- SHOWN: four — wraps\n    onto a line\n- SHOWN: one — why\n",
    tests/test_train.py:288:NOTES = "- SHOWN: the copy — it reads flat\n- SHOWN: a test may flake — it leans on a clock\n"
    tests/test_train_marshal.py:1029:        note = f"- SHOWN: {tree.name}'s copy — it reads flat\n"

### Call 107

Command:
    git grep -n 'tests/prompts\|"prompts"' -- tests/*.py | head -5; sed -n 1765,1800p tests/test_land_question.py; sed -n 3360,3385p tests/test_modules.py
Exit: 0
Output:
        "    and no one notices\n- ESCALATED: gate: a test fails\n",
        "DECISION: ESCALATE\n\n`- ESCALATED: look: the copy`\n  `- RISK: low: a flake`\n"
        "- ESCALATED: taste: the colours\n\n  - RISK: medium: after a blank\n",
        "DECISION: ESCALATE\n\n- ESCALATED: look: no risk\n- RISK: high: not under it\n"
        "- ESCALATED: look: a bad word\n  - RISK: severe: x\n\n## Reconsider the approach\n\nSplit.\n",
        "DECISION: READY\n\n- SHOWN: one — why\n  - SHOWN: two — deeper\n- `SHOWN: three — x`\n"
        "- SHOWN: four — wraps\n    onto a line\n- SHOWN: one — why\n",
    ]


    @pytest.mark.parametrize("text", LOOK_DECISIONS)
    def test_look_readers_are_the_factorys(tmp_path, text) -> None:
        """465 R14: core's `reasons()` (with each look's risk and the reconsider kind) reads every
        shape as `factory.py`'s does; `approver_line()` is the factory's `is_reconsider()` for a
        blocking line; `look_mark()` reads the factory's look answers. `shown_items()` is one
        definition the landing reads through (515 R6), so nothing is compared for it."""
        records = _load("run_records_looks", RECORDS_PY)
        factory = _load("factory_looks_theirs", FACTORY_PY)
        (tmp_path / "decision.md").write_text(text, encoding="utf-8")
        lines = text.splitlines()

### Call 108

Command:
    git grep -n "mend-\|PROMPTS_DIR\|/ \"prompts\"" -- tests/*.py | head -8
Exit: 0
Stages: 141 0
Output:
    tests/test_factory_agent.py:1687:    assert not (factory.PROMPTS_DIR / "resolve.md").exists()
    tests/test_factory_agent.py:2414:    that line with the stop's causes to `runs/mend-causes`; `runs/mended` holds no cause, and a
    tests/test_factory_agent.py:2483:    """290 R10: `runs/mend-causes`, garbled or not, changes no reading of the run, and only
    tests/test_factory_agent.py:2513:    a command no call ran, writes `no-evidence` alone to `runs/mend-causes`, no
    tests/test_factory_depth.py:299:    prompts = sorted((FACTORY / "agents").glob("*.md")) + [FACTORY / "prompts" / "mend.md"]
    tests/test_factory_depth.py:318:    mend = (FACTORY / "prompts" / "mend.md").read_text(encoding="utf-8")
    tests/test_factory_seed.py:2665:    prompts = FACTORY_PY.parent.parent / "prompts"
    tests/test_factory_tune.py:492:        "runs/mend-causes": "builder 1 no-evidence,red-run\n",

### Call 109

Command:
    git grep -n 'tests" / "prompts"\|"tests/prompts\|prompts/{\|GOLDEN' -- tests | head -8; ls tests/prompts | head -40
Exit: 0
Stages: 0 0
Output:
    build-restart-reconsider-words.txt
    build-restart-reconsider.txt
    build-restart-words.txt
    build-restart.txt
    build-skip.txt
    build-upgraded.txt
    build.txt
    decided-builder.txt
    decided-other.txt
    decided-version.txt
    direct.txt
    fix-checks.txt
    fix.txt
    land-arbitrate.txt
    land-checks.txt
    land-mend-arbiter.txt
    land-mend-evidence.txt
    land-mend-verdict.txt
    land-reask-evidence.txt
    land-review-replayed.txt

### Call 110

Command:
    grep -n 'regen\|UPDATE\|golden\|write_text' tests/test_prompts.py | head -12
Exit: 0
Stages: 0 0
Output:
    8:writing them, never passing for a checked one (502 R14). The golden test runs against any copy of
    94:        (self.folder / "intent.md").write_text(INTENT, encoding="utf-8", newline="\n")
    144:        path.write_text(text, encoding="utf-8", newline="\n")
    172:    (c.folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    435:            (folder / "intent.md").write_text(f"# {name[:3]} — {name[4:]}\n", encoding="utf-8")
    437:    (c.root / ".sdlc" / "work" / "007-keep-tabs" / "build" / "round-1.gate.md").write_text("")
    449:    (newer / "intent.md").write_text("---\nstage: test\n---\n\n# 010 — sort-tabs\n", "utf-8")
    609:    notes.write_text("# Design notes\n\nOne table.\n", encoding="utf-8", newline="\n")
    795:        path.write_text(told, encoding="utf-8", newline="\n")
    821:    """A recorded copy no case renders is a branch the golden test no longer covers."""
    878:    """164 R4: every part of every file is sent by some golden case, and every file and part on
    909:    path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")

### Call 111

Command:
    sed -n 1,20p tests/test_prompts.py; sed -n 780,800p tests/test_prompts.py
Exit: 0
Output:
        return text.replace(str(root), "<root>").replace(root.as_posix(), "<root>")


    def _render(name: str, tmp_path: Path, monkeypatch) -> str:
        case = Case(tmp_path / name, monkeypatch)
        return _marked(CASES[name](case), case.root)


    def _check_recorded(told: str, path: Path, record: bool) -> None:
        """`told` against its recorded copy at `path`; with `record`, the copy written from `told`
        first and the test failed, so a recorded run never reads as a passing one: the new copy is
        reviewed in the diff, then the suite run again without it (502 R14)."""
        if record:
            path.parent.mkdir(exist_ok=True)
            path.write_text(told, encoding="utf-8", newline="\n")
            pytest.fail(f"recorded {path.name}: review it in the diff, then run again unrecorded")
        assert told == path.read_text(encoding="utf-8")


    @pytest.mark.parametrize("name", sorted(CASES))

### Call 112

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -3; git diff --stat -- tests/prompts; uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[train-resolve-deleted]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[train-resolve-split]
    93 failed, 27 passed in 1.83s
     tests/prompts/mend-reason.txt | 2 +-
     1 file changed, 1 insertion(+), 1 deletion(-)
    120 passed in 0.85s

### Call 113

Command:
    git diff tests/prompts/mend-reason.txt | tail -3 | cut -c1-400 | tail -c 600; uv run --group dev ruff format --check $(git diff --name-only -- '*.py') ; uv run --group dev ruff check $(git diff --name-only -- '*.py')
Exit: 1
Output:
        |
    280 |     parts = {"undone": [], "nits": ["2026-11-01-1"], "cases": cases, "person": ["R4: run it, me"],
    281 |              "checks": [{"name": "c", "command": "x", "passed": False}],
    282 |              "shown": ["the copy — reads flat"], "unchecked": ["the CSV — no one ran it"]}  # fmt: skip
        |                                                                                                     ^^^
    283 |     monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
    284 |     monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: ["one", "two"])
        |

    E501 Line too long (134 > 100)
     --> tests/test_train.py:6:101
      |
    4 | stacking and closing, the person's impact, the base moving under it, waiting its turn, the one
    5 | driver, ejections and their records, kept changes, the host's deploy, the notes of a landing
    6 | nobody saw, and how often its readings and steps ask git. The gate, the loop, the marshal, patch rounds and conflicts each have a file
      |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    7 | of their own beside this one.
      |

    Found 3 errors.

### Call 114

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); s = p.read_text(); assert s.count(old) == 1, (path, old); p.write_text(s.replace(old, new))
    rep("plugins/factory/scripts/train.py",
    """    `deploys`, each close's deploy as it reported it (448 R13), `notes`, the approver's notes of
        each landing no person's yes covered (`unseen_notes()`, 831 R8), `gates_reused`, each round gate a
        reading said a landing gate stood on (484 R6),""",
    """    `deploys`, each close's deploy as it reported it (448 R13), `notes`, the approver's notes of
        each landing no person's yes covered (`unseen_notes()`, 831 R8), `gates_reused`, each round
        gate a reading said a landing gate stood on (484 R6),""")
    rep("tests/test_autopilot.py",
    """             "shown": ["the copy — reads flat"], "unchecked": ["the CSV — no one ran it"]}  # fmt: skip""",
    """             "shown": ["the copy — reads flat"],
                 "unchecked": ["the CSV — no one ran it"]}  # fmt: skip""")
    rep("tests/test_train.py",
    """driver, ejections and their records, kept changes, the host's deploy, the notes of a landing
    nobody saw, and how often its readings and steps ask git. The gate, the loop, the marshal, patch rounds and conflicts each have a file
    of their own beside this one.""",
    """driver, ejections and their records, kept changes, the host's deploy, the notes of a landing
    nobody saw, and how often its readings and steps ask git. The gate, the loop, the marshal, patch
    rounds and conflicts each have a file of their own beside this one.""")
    EOF
    sed -n 4219,4226p plugins/factory/scripts/train.py
Exit: 0
Output:
        `; `, only when one gave one (764), `fixes_unknown`, each change whose close, or its
        proposal's, recorded a fixed bug as `unknown`, with the bug's `ids` and `why` (780),
        `deploys`, each close's deploy as it reported it (448 R13), `notes`, the approver's notes of
        each landing no person's yes covered (`unseen_notes()`, 831 R8), `gates_reused`, each round
        gate a reading said a landing gate stood on (484 R6), `proposed`, each change waiting on its pull
        request with its `number` and `url` (555), `joined`, each change the marshal added, in order,
        and `next`, each it proposed for the next landing with why (604 R12), `marshal`, each call to
        the marshal a reading of

### Call 115

Command:
    uv run --group dev ruff format $(git diff --name-only -- '*.py') && uv run --group dev ruff check $(git diff --name-only -- '*.py') 2>&1 | tail -12
Exit: 0
Output:
    1 file reformatted, 9 files left unchanged
    E501 Line too long (101 > 100)
        --> tests/test_factory_decisions.py:2958:101
         |
    2956 |         ),
    2957 |         (
    2958 |             "- UNCHECKED: the CSV — unrun\n- SHOWN: the copy — flat\n- UNCHECKED: the CSV — unrun\n",
         |                                                                                                     ^
    2959 |             ["the copy — flat"],
    2960 |             ["the CSV — unrun"],
         |

    Found 2 errors.
    [This command modified 1 file you've previously read: tests/test_factory_decisions.py. Call Read before editing.]

### Call 116

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    s = p.read_text()
    start = s.index('@pytest.mark.parametrize(\n    ("text", "shown", "unchecked"),')
    end = s.index('def test_both_kinds_of_note_read_apart')
    new = '''@pytest.mark.parametrize(
        ("text", "shown", "unchecked"),
        [
            ("- UNCHECKED: the CSV — no reviewer ran it\\n  - SHOWN: the copy — it reads flat\\n",
             ["the copy — it reads flat"], ["the CSV — no reviewer ran it"]),
            ("- SHOWN: the copy — it reads flat\\n  - UNCHECKED: the CSV — no one ran it\\n",
             ["the copy — it reads flat"], ["the CSV — no one ran it"]),
            ("  `- UNCHECKED: the diff's tail — unread`\\n- `SHOWN: a flake — maybe`\\n",
             ["a flake — maybe"], ["the diff's tail — unread"]),
            ("- UNCHECKED: the layout — nobody looked,\\n    which a shot would show\\n"
             "- SHOWN: the copy — flat\\n",
             ["the copy — flat"], ["the layout — nobody looked, which a shot would show"]),
            ("- UNCHECKED: the CSV — unrun\\n- SHOWN: the copy — flat\\n- UNCHECKED: the CSV — unrun\\n",
             ["the copy — flat"], ["the CSV — unrun"]),
        ],
        ids=["shown-under-unchecked", "unchecked-under-shown", "backticks", "wrapped", "repeated"],
    )  # fmt: skip
    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    uv run --group dev ruff format $(git diff --name-only -- '*.py') && uv run --group dev ruff check $(git diff --name-only -- '*.py') 2>&1 | tail -12; uv run --group dev pytest -q tests/test_factory_decisions.py -k 'both_kinds or escalate_of_shown or shown_lines' 2>&1 | tail -1
Exit: 0
Output:
    10 files left unchanged
    E501 Line too long (102 > 100)
        --> plugins/factory/scripts/train.py:4224:101
         |
    4222 |     each landing no person's yes covered (`unseen_notes()`, 831 R8), `gates_reused`, each round
    4223 |     gate a reading said a landing gate stood on (484 R6), `proposed`, each change waiting on its
    4224 |     pull request with its `number` and `url` (555), `joined`, each change the marshal added, in order,
         |                                                                                                     ^^
    4225 |     and `next`, each it proposed for the next landing with why (604 R12), `marshal`, each call to
    4226 |     the marshal a reading of
         |

    Found 1 error.
    10 passed, 238 deselected in 0.76s
    [This command modified 1 file you've previously read: tests/test_factory_decisions.py. Call Read before editing.]

### Call 117

Command:
    uv run --group dev ruff format --check . | tail -1 && uv run --group dev ruff check . | tail -2; git diff --stat
Exit: 0
Output:
    562 files already formatted
    All checks passed!
     docs/REFERENCE.md                      |  21 +++---
     plugins/factory/README.md              |  14 ++--
     plugins/factory/agents/approver.md     |  22 +++---
     plugins/factory/prompts/mend.md        |   2 +-
     plugins/factory/scripts/landing.py     |  82 +++++++++++++++-------
     plugins/factory/scripts/run_state.py   |   6 +-
     plugins/factory/scripts/train.py       |  32 +++++++--
     plugins/factory/skills/decide/SKILL.md |   2 +-
     plugins/factory/skills/land/SKILL.md   |  15 ++--
     scripts/run_records.py                 |  32 +++++++--
     tests/prompts/mend-reason.txt          |   2 +-
     tests/test_autopilot.py                |  64 ++++++++++++-----
     tests/test_factory_decisions.py        |  53 +++++++++++++--
     tests/test_land_question.py            | 121 ++++++++++++++++++++++++---------
     tests/test_modules.py                  |   2 +
     tests/test_train.py                    |  50 +++++++++++++-
     tests/test_train_marshal.py            |  11 ++-
     17 files changed, 402 insertions(+), 129 deletions(-)

### Call 118

Command:
    git grep -n -e 'fixes_unknown' -e 'gates_reused' -- README.md docs plugins/factory/README.md plugins/factory/skills | head; git grep -n '_train_notes\|unseen_notes\|decision_unchecked\|unchecked_items' -- tests/test_modules.py plugins/factory/README.md docs/CONTRIBUTING.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:284:  every later run's `fixes_unknown`, the one that finishes the change included, as the loop's exit
    plugins/factory/skills/land/SKILL.md:321:Then each of the loop's `fixes_unknown`, a landed or proposed change whose close recorded a bug
    plugins/factory/skills/land/pr.md:77:the one that proposes it. A bug its close recorded as `unknown` (`fixes_unknown`) is reported by the
    tests/test_modules.py:2502:    "UNCHECKED_RE", "unchecked_items", "_note_items",

### Call 119

Command:
    git grep -n '`shown`' -- README.md docs plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:2911:the reworked change's close, by the plugin version it closed with, a version `shown` or `not_yet` as
    docs/REFERENCE.md:2952:`horizon_days` (28) of their change's close, a version `shown` only once its newest change closed
    docs/REFERENCE.md:4039:  shown`. Only an unchecked note makes a change ask: it carries the `shown` signal (`notes on what
    plugins/factory/README.md:2131:the question and `shown` name the goal, so the yes approves it, and another goal is a new
    plugins/factory/README.md:2158:as unranked as it was). `--preview` reads it into `ranking` and `shown`, which gives the bounds,

### Call 120

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 831 > /tmp/p831/check.out 2>&1; echo "exit $?"; tail -30 /tmp/p831/check.out
Exit: 0
Output:
    remote-gate-time 4.362 tests/test_next_up.py
    remote-gate-time 3.785 tests/test_nits.py
    remote-gate-time 1.576 tests/test_prompts.py
    remote-gate-time 4.120 tests/test_push.py
    remote-gate-time 97.585 tests/test_register_github.py
    remote-gate-time 80.024 tests/test_release_pull_request.py
    remote-gate-time 0.276 tests/test_risk.py
    remote-gate-time 23.115 tests/test_sdlc.py
    remote-gate-time 1.856 tests/test_ship_ledger.py
    remote-gate-time 2.695 tests/test_ship_marker.py
    remote-gate-time 3.455 tests/test_status.py
    remote-gate-time 1.218 tests/test_suite_cost.py
    remote-gate-time 6.958 tests/test_supervisor.py
    remote-gate-time 17.738 tests/test_train_lifecycle.py
    remote-gate-time 168.387 tests/test_train_marshal.py
    remote-gate-time 3.041 tests/test_worktree_lock.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out - AssertionError: ['landing._train_notes reads the state: list it', 'train.unseen_notes reads the state: list it']
    Remote gate red (red at gate (2): pytest): run 53169324054

### Call 121

Command:
    grep -n 'def test_no_reader_of_either_state_is_left_out' -B5 -A30 tests/test_train_lifecycle.py | head -60
Exit: 0
Stages: 0 0
Output:
    996-
    997-
    998-@pytest.mark.portable
    999:def test_no_reader_of_either_state_is_left_out() -> None:
    1000-    """R9: every function in the scripts that reads the train's state or a change's in it is
    1001-    listed, and none that no longer does. The finder is shown to catch a sample."""
    1002-    sample = (
    1003-        "def asked(root):\n    return factory.read_train(root)\n"
    1004-        "def carded(card):\n    return card.get('loop_idle')\n"
    1005-        "def taken(state):\n    return state['ejected']\n"
    1006-        "def other(state):\n    return state['order']\n"
    1007-    )
    1008-    assert lifecycles.found_in("train", sample, _reads) == {
    1009-        "train.asked", "train.carded", "train.taken"
    1010-    }  # fmt: skip
    1011-    assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
    1012-    left = lifecycles.unlisted(
    1013-        lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
    1014-    )
    1015-    assert not left, left

### Call 122

Command:
    grep -n '^TRAIN_READERS\|^MEMBER_READERS\|^PASSES_ON\|^SCHEDULES' -A6 tests/test_train_lifecycle.py | head -50; grep -n '_train_cleared\|"landing.finished"\|train._run_end\|_run_end' tests/test_train_lifecycle.py | head
Exit: 0
Stages: 0 0
Output:
    --
    870:PASSES_ON = {
    871-    "run_records.in_train": "whether a landing's own record gives it a place in a train",
    872-    "train.run_lock": "takes the run lock, or tries it for `train_running()`",
    873-    "board._entry": "puts `in_train()` on the card, for `_mark_loops()`",
    874-    "board.state": "calls `_mark_loops()` on the cards it made",
    875-    "sdlc.cli_status": "puts `_loop_reading()`'s answer on each change, for `needs_of()`, and "
    876-    "`train_of()`'s in what it shows",
    --
    897:SCHEDULES = {
    898-    "train._train_reading": "names the next step, over the live changes in order",
    899-    "train._train_gate": "whether the tip's gate is reused, or named",
    900-    "train._named_gate": "the prefix of live changes to gate, and the one at fault",
    901-    "train._tip_red": "the live tip's newest red that isn't a bisect, which a bisect is told",
    902-    "train.bisect_for": "what a live prefix below a red tip runs in `check`'s place",
    903-    "train._gating": "the live changes the gate reads, a change added above a red waiting (604)",
    655:    "landing._train_cleared": (
    657:            root, lambda: factory.landing._train_cleared(root, _folder(root))),
    916:    "train._run_end": "the loop's exit JSON: who landed, who is live, who was ejected",
    933:    "landing.finished": "records a merged change landed, unstacking the live ones if the base "

### Call 123

Command:
    sed -n 640,680p tests/test_train_lifecycle.py; sed -n 905,945p tests/test_train_lifecycle.py
Exit: 0
Output:
        "train._fault_proof": "which of two live changes each line of a fault's evidence proves, by "
        "the paths only one of them edits (614)",
        "train.pair_open": "whether a live upper change's round opens beside the lower's (614)",
        "train._paired_above": "the live change whose round runs beside a live change's (614)",
        "train._round_step": "a set-aside round waits for every live change below it to restack (614)",
        "train._train_aside": "sets aside a live change's paired round the reading named (614)",
        "landing._train_moved": "unstacks every live change once the base moved",
        "landing.finished": "records a merged change landed, unstacking the live ones if the base "
        "moved",
    }
    ASKED = {
        "read_train", "train_live", "_gating", "train_names", "train_running", "train_run_held",
        "_train_order",
        "train_order", "in_train", "train_state", "member_state", "run_lock", "_loop_reading",
        "_mark_loops", "train_members", "train_of", "_train_lines",
    }  # fmt: skip


    def _reads(module: str, fn: ast.AST) -> bool:
        """Whether a function reads the train's state or a change's in it: it is one of the readers

### Call 124

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py -k 'left_out' 2>&1 | tail -1; grep -c FAILED /tmp/p831/check.out; grep -n 'passed\|failed' /tmp/p831/check.out | tail -5
Exit: 0
Stages: 0 0
Output:
    1 passed, 43 deselected in 2.39s
    2
    3:9 passed, 786 deselected in 1.78s
    90:1 failed, 2561 passed in 360.11s (0:06:00)

### Call 125

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 831 > /tmp/p831/check2.out 2>&1; echo "exit $?"; grep -n 'passed\|failed\|FAILED\|error\|green\|Remote' /tmp/p831/check2.out | tail -12
Exit: 0
Stages: 0 0
Output:
    exit 0
    3:9 passed, 786 deselected in 1.93s
    5:Remote gate run 53170471961 dispatched
    7:Remote gate passed: run 53170471961
    57:✔ Validation passed
    102:✔ Validation passed

### Call 126

Command:
    sed -n 1,12p /tmp/p831/check2.out; grep -n ' passed in\| passed,' /tmp/p831/check2.out | tail -3; git status --short
Exit: 0
Output:
    3:9 passed, 786 deselected in 1.93s
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/approver.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/decide/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/run_records.py
     M tests/prompts/mend-reason.txt
     M tests/test_autopilot.py
     M tests/test_factory_decisions.py
     M tests/test_land_question.py
     M tests/test_modules.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
     M tests/test_train_marshal.py
    ?? .sdlc/work/

## Run 2

Session: b0cc346f-e2a4-4bfb-8c63-99277f067907
Task: fix

### Call 1

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/831-notes-stop-holding-a-landing/checks.md")
    s = p.read_text()
    for old, new in [(" | tr '\\0' '\\n' | grep -c 'seeing>' | grep -qx 1", " | grep -zc 'seeing>$' | grep -qx 1"),
                     (" | tr '\\0' '\\n' | grep -c 'unchecked' | grep -qx 1", " | grep -zc 'unchecked$' | grep -qx 1")]:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n 'grep -zc' .sdlc/work/831-notes-stop-holding-a-landing/checks.md | cut -c1-60; grep -rn 'def read_only_command' plugins/factory/scripts/*.py | head -2
Exit: 0
Stages: 0 0
Output:
    19:grep -ozE 'UNCHECKED:[[:space:]]+<what[[:space:]]+no[[:sp
    32:grep -ozE 'notes[[:space:]]+on[[:space:]]+what[[:space:]]
    plugins/factory/scripts/landing.py:2806:def read_only_command(text: str, checkout: Path) -> str | None:

### Call 2

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, re, sys
    from pathlib import Path
    sys.argv = ["factory.py"]
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py"); f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    text = open(".sdlc/work/831-notes-stop-holding-a-landing/checks.md").read()
    for name, block in re.findall(r"^## (.*?)\n.*?```sh\n(.*?)```", text, re.S | re.M):
        print(name, "->", f.landing.read_only_command(block, Path(".").resolve()))
    EOF
    uv run --quiet --script scripts/sdlc.py accept 831 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["passed"], d["problems"], d["warnings"], [(c["name"], c["passed"]) for c in d["checks"]])'
    python3 - <<'EOF'
    import re, subprocess
    text = open(".sdlc/work/831-notes-stop-holding-a-landing/checks.md").read()
    blocks = re.findall(r"^## (.*?)\n.*?```sh\n(.*?)```", text, re.S | re.M)
    swap = [("plugins/factory/agents/approver.md", "plugins_factory_agents_approver.md"),
            ("plugins/factory/skills/land/SKILL.md", "plugins_factory_skills_land_SKILL.md")]
    for (name, block), (path, base) in zip(blocks, swap):
        r = subprocess.run(["sh", "-ec", block.replace(path, "/tmp/p831/" + base)], capture_output=True)
        print(name, "against the base -> exit", r.returncode)
    # a second copy of the form, and of the signal's words, must fail the once-counts
    for path, line, extra in [("plugins/factory/agents/approver.md", 0, "\n- UNCHECKED: <what no reviewer checked> — <why it is worth seeing>\n"),
                              ("plugins/factory/skills/land/SKILL.md", 1, "\nnotes on what\nwent unchecked\n")]:
        dup = "/tmp/p831/dup.md"
        open(dup, "w").write(open(path).read() + extra)
        i = 0 if line == 0 else 1
        cmd = [l for l in blocks[i][1].splitlines() if "grep -zc" in l][0].replace(path, dup)
        print(path, "with a second copy -> exit", subprocess.run(["sh", "-ec", cmd]).returncode)
    EOF
    git status --short | grep -v '^ M'
Exit: 0
Stages: 0 0
Output:
    The approver's prompt defines the unchecked note once -> an empty command between separators
    The land skill reports the notes of a landing nobody saw -> an empty command between separators
    No doc says a plain note makes the landing ask -> an empty command between separators
    True [] [] [("The approver's prompt defines the unchecked note once", True), ('The land skill reports the notes of a landing nobody saw', True), ('No doc says a plain note makes the landing ask', True)]
    The approver's prompt defines the unchecked note once against the base -> exit 1
    The land skill reports the notes of a landing nobody saw against the base -> exit 1
    plugins/factory/agents/approver.md with a second copy -> exit 0
    plugins/factory/skills/land/SKILL.md with a second copy -> exit 0
    ?? .sdlc/work/

### Call 3

Command:
    grep -n 'read_only_command(' plugins/factory/scripts/*.py | head; printf 'a seeing>\nx\na seeing>\n' > /tmp/p831/t.md; grep -ozE 'a[[:space:]]+seeing>' /tmp/p831/t.md | od -c | head; grep --version | head -1
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/autopilot.py:1120:    `read_only_command()` refuses, an open finding (378 R14), which no person has seen, an open
    plugins/factory/scripts/autopilot.py:1158:        if refused := factory.landing.read_only_command(check["command"], tree):
    plugins/factory/scripts/factory.py:5992:    """Each of change `folder`'s acceptance checks `landing.read_only_command()` refuses, as the
    plugins/factory/scripts/factory.py:6006:        if why := landing.read_only_command(command, root):
    plugins/factory/scripts/factory.py:11647:    checks' read-only list (`landing.read_only_command()`), or `sed -n` printing lines by number
    plugins/factory/scripts/factory.py:11684:            elif landing.read_only_command(shlex.join(words), here):
    plugins/factory/scripts/landing.py:40:`read_only_command()` passes and the approver judged harmless, never the approver alone) and
    plugins/factory/scripts/landing.py:2806:def read_only_command(text: str, checkout: Path) -> str | None:
    plugins/factory/scripts/landing.py:2942:    `read_only_command()` (`off_list` names those that don't, which stops it before any agent),
    plugins/factory/scripts/landing.py:2970:        if why := read_only_command(c["command"], tree):
    0000000    a       s   e   e   i   n   g   >  \n   a       s   e   e   i
    0000020    n   g   >  \n
    0000024
    ugrep 7.8.4 aarch64-apple-macosx +neon/AArch64; -P:pcre2jit; -z:zlib,bzip2,zstd,brotli,7z,tar/pax/cpio/zip

### Call 4

Command:
    sed -n 5990,6012p plugins/factory/scripts/factory.py
Exit: 0
Output:
        precheck judges it, read through `sdlc.py checks` as `check_warnings()` reads them, with
        `name`, `command` and the list's `why`, but one naming `"$SDLC_BASE"` (`NAMES_BASE_RE`).
        [] with no `checks.md`; None when the call fails, which is never a refusal."""
        if not (folder / "checks.md").is_file():
            return []
        code, found, _ = _sdlc(["checks", folder.name], root)
        if code or found is None:
            return None
        out = []
        for check in found.get("checks") or []:
            command = str(check.get("command") or "")
            if NAMES_BASE_RE.search(command):
                continue
            if why := landing.read_only_command(command, root):
                out.append({"name": check.get("name"), "command": command,
                            "why": _placeholders(" ".join(why.split()), root)})  # fmt: skip
        return out


    def record_off_list(root: Path, folder: Path, n: int) -> list[str]:

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/831-notes-stop-holding-a-landing/checks.md")
    s = p.read_text()
    form = "UNCHECKED:[[:space:]]+<what[[:space:]]+no[[:space:]]+reviewer[[:space:]]+checked>[[:space:]]+—[[:space:]]+<why[[:space:]]+it[[:space:]]+is[[:space:]]+worth[[:space:]]+seeing>"
    old = f"grep -ozE '{form}' plugins/factory/agents/approver.md | grep -zc 'seeing>$' | grep -qx 1\n"
    new = (f"grep -qzE '{form}' plugins/factory/agents/approver.md\n"
           f"grep -czE '{form}(.|[[:space:]])*{form}' plugins/factory/agents/approver.md | grep -qx 0\n")
    assert s.count(old) == 1; s = s.replace(old, new)
    words = "notes[[:space:]]+on[[:space:]]+what[[:space:]]+went[[:space:]]+unchecked"
    old = f"grep -ozE '{words}' plugins/factory/skills/land/SKILL.md | grep -zc 'unchecked$' | grep -qx 1\n"
    new = (f"grep -qzE '{words}' plugins/factory/skills/land/SKILL.md\n"
           f"grep -czE '{words}(.|[[:space:]])*{words}' plugins/factory/skills/land/SKILL.md | grep -qx 0\n")
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev python - <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    sys.argv = ["factory.py"]
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py"); f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    root = Path(".").resolve()
    print("refused:", f.off_list_checks(root, root / ".sdlc/work/831-notes-stop-holding-a-landing"))
    EOF
    uv run --quiet --script scripts/sdlc.py accept 831 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["passed"], d["problems"], d["warnings"], [(c["name"], c["passed"]) for c in d["checks"]])'
Exit: 0
Stages: 0 0
Output:
    refused: []
    True [] [] [("The approver's prompt defines the unchecked note once", True), ('The land skill reports the notes of a landing nobody saw', True), ('No doc says a plain note makes the landing ask', True)]

### Call 6

Command:
    ls /opt/homebrew/bin/ggrep /usr/bin/grep 2>/dev/null; /usr/bin/grep --version 2>&1 | head -1; python3 - <<'EOF'
    import re, subprocess, shutil
    text = open(".sdlc/work/831-notes-stop-holding-a-landing/checks.md").read()
    blocks = re.findall(r"^## (.*?)\n.*?```sh\n(.*?)```", text, re.S | re.M)
    cases = [(0, "plugins/factory/agents/approver.md", "plugins_factory_agents_approver.md",
              "\n- UNCHECKED: <what no reviewer checked> — <why it is\n  worth seeing>\n"),
             (1, "plugins/factory/skills/land/SKILL.md", "plugins_factory_skills_land_SKILL.md",
              "\nits notes on what\nwent unchecked\n")]
    greps = [g for g in ("grep", "/usr/bin/grep", shutil.which("ggrep")) if g]
    for g in dict.fromkeys(greps):
        for i, path, base, extra in cases:
            block = blocks[i][1].replace("grep ", f"{g} ")
            dup = "/tmp/p831/dup.md"
            open(dup, "w").write(open(path).read() + extra)
            run = lambda b: subprocess.run(["sh", "-ec", b], capture_output=True).returncode
            print(g, blocks[i][0][:40], "| as is:", run(block), "| base:", run(block.replace(path, "/tmp/p831/" + base)),
                  "| second copy:", run(block.replace(path, dup)))
    EOF
Exit: 0
Output:
    /usr/bin/grep
    grep (BSD grep, GNU compatible) 2.6.0-FreeBSD
    grep The approver's prompt defines the unchec | as is: 0 | base: 1 | second copy: 1
    grep The land skill reports the notes of a la | as is: 0 | base: 1 | second copy: 1
    /usr/bin/grep The approver's prompt defines the unchec | as is: 0 | base: 1 | second copy: 1
    /usr/bin/grep The land skill reports the notes of a la | as is: 0 | base: 1 | second copy: 1

