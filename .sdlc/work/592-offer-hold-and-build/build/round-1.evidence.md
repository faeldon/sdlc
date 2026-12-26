# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 57867627-1b20-41e8-9e91-66f499a69ebc
Task: build

### Call 1

Command:
    ls .sdlc/work/592-offer-hold-and-build && cat .sdlc/work/592-offer-hold-and-build/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Which answer drops to typed to fit four? Recommended: `revise a requirement` for a Tier 2 seed
      (`change the tier` already typed), `change the tier` for a Tier 1 seed, and `change the reviewers
      or rounds` for a change.

    ## Approach

    In `held_question()`, when no wait holds (`first` false) but there is an overlap, build the answers
    as `[answer, "yes", …rest]` when any overlap is in the same code, and `["yes", answer, …rest]`
    otherwise; keep the first four in the dialog and put the rest, then `plain_hold`, on `typed`.
    Return `recommended` (`"hold"` or `"yes"`) in `hold`. The question's clause keeps naming each
    overlap and whether it is in the same code, and words the recommendation's reason in one line
    (`Recommended: hold, since it reaches the same code as <change>'s <symbols>`). In the build skill's
    Step 2, replace the sentence saying `hold.answer` is no option with overlaps alone: both are
    offered, in the order printed, the `recommended` one marked `(Recommended)`. Update the README's
    wording of the overlap question and the tests that pin `shown` and `typed` for an overlap.
    ?? .sdlc/work/592-offer-hold-and-build/
    a6e21422 File 2026-12-26-18
    171282bc File 2026-12-26-17
    1ae9d29e File 2026-12-26-16

### Call 2

Command:
    grep -n "def held_question" -A 140 plugins/factory/scripts/holding.py; grep -n "def same_code" -A 30 plugins/factory/scripts/holding.py
Exit: 0
Output:
    97-    whether it is the same code, `in the same code as <change>'s <symbols>` (460 R4), or `not in
    98-    the same code`; `closed` adds `not yet closed`, as the question with no hold first says it."""
    99-
    100-    def listed(group: list[dict]) -> str:
    101-        return factory._listed([f"{w['change']} ({wait_text(w)})" for w in group])
    102-
    103-    same = [w for w in ws if same_code(w)]
    104-    other = [w for w in ws if not same_code(w)]
    105-    yet = ", not yet closed" if closed else ""
    106-    if not same:
    107-        return f"{listed(other)}{yet}, {'but ' if closed else ''}not in the same code"
    108-    code = "in the same code as " + factory._listed(
    109-        [f"{w['change']}'s {factory._listed(same_code(w))}" for w in same]
    110-    )
    111-    if not other:
    112-        return f"{listed(same)}{yet}, {code}"
    113-    tail = ", none yet closed" if closed else ""
    114-    return f"{listed(same)}, {code}, and {listed(other)}, not in the same code{tail}"
    115-
    116-

### Call 3

Command:
    grep -rn "held_question\|\"typed\"\|\['typed'\]\|hold\[.typed.\]\|landing train absorbs that" --include=*.py plugins scripts tests | grep -v "^plugins/factory/scripts/holding.py:1[2-9][0-9]:" | head -60
Exit: 0
Output:
    tests/test_holding.py:1018:    assert hold["typed"] == [hold["answer"], hold["plain"]] and hold["first"] is False, hold
    tests/test_holding.py:1349:    assert "yes, build once" in " ".join(factory.holding.held_question.__doc__.split())
    tests/test_short_questions.py:60:        long, hold = factory.holding.held_question(long, waits, NAME, seed=False, run="r")
    tests/test_short_questions.py:71:        long, hold = factory.holding.held_question(
    tests/test_short_questions.py:171:    return {"opening": opening, "eye": eye, "typed": typed, "ask": last}
    tests/test_short_questions.py:180:    named = [t for t in got["typed"] if t != "no"]
    tests/test_short_questions.py:182:        line = " ".join(parts["typed"])
    tests/test_short_questions.py:185:        assert parts["typed"] == [], parts["typed"]
    tests/test_short_questions.py:201:    own = [t for t in hold.get("typed", []) if t in (hold.get("answer"), hold.get("plain"))]
    tests/test_short_questions.py:202:    today += [t for t in hold.get("typed", []) if t not in own and t not in today]
    tests/test_short_questions.py:206:    assert dialog + got["typed"] == expected, (dialog, got["typed"])
    tests/test_short_questions.py:207:    assert set(hold.get("typed", [])) <= set(got["typed"]), (hold, got["typed"])
    tests/test_short_questions.py:222:    assert (_dialog(got["question"]), got["typed"]) == (dialog, typed)
    tests/test_short_questions.py:352:    assert (_dialog(out["question"]), out["typed"]) == (dialog, typed)
    tests/test_short_questions.py:355:    assert code == 1 and (out["question"], out["details"], out["typed"]) == (None, None, None)
    tests/test_modules.py:384:    "held_record", "held_question", "wait_text", "_measure_text",
    tests/test_factory_seed.py:1674:    assert out["hold"]["typed"] == ["hold until 009 land, then ask me"], out["hold"]
    tests/test_factory_seed.py:1685:    assert out["typed"] == ["change the tier", "hold until 009 land, then ask me"]
    tests/test_land.py:7531:                             "over_limit", "preview", "question", "shown", "typed",
    tests/test_land.py:8183:    keys = ("shown", "question", "details", "typed")

### Call 4

Command:
    sed -n 2460,2500p plugins/factory/scripts/factory.py; echo ----; sed -n 2770,2840p plugins/factory/scripts/factory.py; echo ---; sed -n 13700,13760p plugins/factory/scripts/factory.py
Exit: 0
Output:
        out.update(ask_fields(long, opening, eye, out["hold"]))
        out["preview"] = seed_preview(
            text, spec, out, check, setup=setup, waits=waits or None, notes=out["notes"],
            sensitive=sensitive,
        )  # fmt: skip
        if out["fable"]:
            out["fable"]["preview"] = out["preview"]
        shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if spec else None,
                 "ids": ids, "setup": setup, "hold_only": hold_only,
                 "notes": _sha(notes) if notes.is_file() else None}  # fmt: skip
        (folder / SEED_SHOWN).write_text(json.dumps(shown) + "\n", encoding="utf-8", newline="\n")
        return emit(out)


    def _split_frontmatter(text: str) -> tuple[list[str], str] | None:
        """`text`'s frontmatter block, its `---` lines included, each with its line ending, and the
        rest, byte for byte; None when it opens with no closed block."""
        lines = text.splitlines(keepends=True)
        if not lines or lines[0].strip() != "---":
            return None

### Call 5

Command:
    sed -n 2420,2462p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # `show the details` prints and the yes approves whether or not it was opened; `typed` holds the
    # answers left out of the dialog, still taken when typed.
    DETAILS_ANSWER = "show the details"
    SHORT_ASK = "Approve, on the full terms show the details prints?"
    # What opens each `⚠ ` line: a fact on this run that needs the person's eye (R4).
    EYE = "⚠ "
    TYPED_LEAD = "Also, typed: "
    DIALOG_MAX = 4


    def dialog_answers(answers: list[str], typed_only: list[str] = ()) -> tuple[list[str], list[str]]:
        """The dialog's answers and the typed ones (499 R5): the answers starting `yes` first, in
        their order, then `DETAILS_ANSWER`, then the rest in their order, the first `DIALOG_MAX` the
        dialog's and the rest typed, then each of `typed_only` (a hold's answers the long question
        already leaves to typing), which never enter the dialog."""
        kept = [a for a in answers if a not in typed_only]
        yes = [a for a in kept if a.startswith("yes")]
        ordered = [*yes, DETAILS_ANSWER, *(a for a in kept if not a.startswith("yes"))]
        typed = ordered[DIALOG_MAX:] + [a for a in typed_only if a not in ordered]
        return ordered[:DIALOG_MAX], typed

### Call 6

Command:
    sed -n 225,340p tests/test_holding.py; echo ----; sed -n 900,1025p tests/test_holding.py
Exit: 0
Output:
        assert _answers(plain)[0] == "yes"
        assert _answers(out["question"]) == factory.dialog_answers(_answers(plain))[0]
        assert out["details"].endswith(_upto(plain)), out["details"]
        measure = factory.holding.wait_text(wait)
        assert out["details"].startswith(
            f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, but not in the "
            "same code: the landing train absorbs that. Typed, `yes, build once 288 land` holds it "
            "instead: the hold sets 288 on its depends_on:; " + APPROVES.format(what="this run") + " "
        ), out["details"]
        assert out["preview"].startswith(f"Waits on: 288-open-one ({measure})\n"), out["preview"]

        seed_plain = factory.seed_question(_seed_start(1), None, [], None, "self", "local")
        question, hold = factory.holding.held_question(seed_plain, [wait], "NNN-keep-drafts", seed=True)
        assert _answers(question) == _answers(seed_plain) and _answers(question)[0] == "yes"
        assert hold["typed"] == [hold["answer"], hold["plain"]] and hold["first"] is False, hold
        assert "the hold still opens the change" in question, question
        draft = INTENT.format(id="NNN", slug="keep-drafts", tier=1, stage="plan", depends="",
                              problem="Keep them.")  # fmt: skip
        preview = factory.seed_preview(draft, None, _seed_start(1), None, waits=[wait])
        assert preview.startswith(f"Waits on: 288-open-one ({measure})\n"), preview

### Call 7

Command:
    grep -n "hold" plugins/factory/skills/build/SKILL.md | head -40; echo ---; grep -n "overlap" plugins/factory/README.md | head -40
Exit: 0
Output:
    263:typed in Other. `hold.answer`, when offered, is a yes option and carries the same preview as
    264:`yes`. A seed's `hold_only` question
    265:has no plain `yes`: its answers are `hold.answer`, `draft the spec now`, `edit the intent` and
    266:`change the tier`, and `hold.answer`, its one yes, carries `start`'s `preview`.
    272:(whose own holds the intent and the spec's Requirements), each exactly as printed, as the
    274:and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them
    277:parentheses, right after what the preview holds, and stop.
    285:ship's `findings.md` is: it writes only the change's own uncommitted folder, holds only the
    298:`rerun.md` says; on the hold's answer, take only the steps `hold.md` gives; for a seed, open the
    390:     `drop R<n>`, when they answer once the reading holds a `decision`, or when `verdicts` names
    456:     names: a missing `## Evidence`, a cited command that doesn't hold, a reviewer's verdict lines
    ---
    33:needs your eye (no gate, a role on Fable, a paid reask, each wait and overlap, a nit taken in, a
    73:An overlap, the same code included, is shown with its measure, but `yes` comes first: the
    75:overlap is in the same code, so a real clash (two changes giving one function different
    91:it waited on was dropped, or when a new `depends_on:` wait has appeared (a new overlap is shown
    92:as the run starts: a new overlap stops nothing); `start` spends the yes before that
    1255:                                digest and SEEN: every overlap the yes was told the train
    1256:                                absorbs, the same code included (a new overlap stops nothing:
    1833:overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live

### Call 8

Command:
    sed -n 225,280p plugins/factory/skills/build/SKILL.md; echo ----; sed -n 60,95p plugins/factory/README.md; ls plugins/factory/skills/build/
Exit: 0
Output:
    `released`, and with `released.starts` the skill runs `hold <NNN> --release` (its `RELEASED:`
    line: one yes, one run), `fresh`, and the builder, asking nothing. A seed held with no spec
    (`yes, draft the spec once <numbers> land`) approves only its spec-writer, and its draft is still
    shown and asked. A released hold stops and asks instead, naming why, when `fresh` refuses, when
    the base branch's factory config or gate changed since the yes (the digest differs, and since
    454 it also covers each role's effort and the builder's Fable, so a hold approved before that
    asks once again instead of starting by itself), when a change
    it waited on was dropped, or when a new `depends_on:` wait has appeared (a new overlap is shown
    as the run starts: a new overlap stops nothing); `start` spends the yes before that
    question (`released.voided`), so its answer is the one that counts, and a cause that clears later
    starts nothing. A hold that only still waits on its changes is no such stop: `start` reads it
    without spending its yes, and the run still starts by itself once they land. `hold until <numbers> land, then ask
    answers.md
    hold.md
    park.md
    patch-round.md
    rerun.md
    seed.md
    SKILL.md
    words.md

### Call 9

Command:
    git grep -n -i "hold.*typed\|typed.*hold\|only when typed\|is no option\|yes. comes first\|yes first" -- '*.md' '*.py' | grep -v "^tests/" | grep -v "^.sdlc/work/592-offer-hold-and-build"
Exit: 0
Output:
    plugins/factory/scripts/holding.py:194:            f"Typed, `{answer}` holds it instead: {sets}"
    plugins/factory/scripts/holding.py:196:        hold["typed"] = [*shown[4:], answer, plain_hold]
    plugins/factory/scripts/holding.py:203:    hold["typed"] = [*shown[4:], plain_hold]
    plugins/factory/skills/autopilot/SKILL.md:171:file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
    plugins/factory/skills/build/SKILL.md:235:(the answers past the dialog's four, a hold's typed answers among them), typed, is taken as that
    plugins/factory/skills/build/SKILL.md:259:option, and sits on `hold.typed`; the question says which overlap is in the same code.
    plugins/factory/skills/build/SKILL.md:260:That answer, chosen or typed, is the hold, never a `yes, <words>` direction: run
    plugins/factory/skills/build/SKILL.md:262:me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again. An answer in `hold.typed` is left out of the dialog, and is still taken when
    plugins/factory/skills/build/SKILL.md:263:typed in Other. `hold.answer`, when offered, is a yes option and carries the same preview as
    plugins/factory/skills/build/hold.md:40:**On the hold's answer** (`hold.answer`, chosen or typed, or `hold.plain`, typed), open and hold the
    plugins/factory/skills/decide/SKILL.md:121:description. Hold each answer: the option the person chose, or their words when they typed one.
    plugins/factory/skills/eval/SKILL.md:61:above" when no file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other,
    skills/bug/SKILL.md:265:file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
    skills/close/SKILL.md:157:file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
    skills/drop/SKILL.md:95:file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
    skills/idea/SKILL.md:249:file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
    skills/retro/SKILL.md:533:after what the preview holds, and stop; a rating typed after the yes is the rating's answer.
    skills/spec/SKILL.md:143:when no file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
    skills/uninstall/SKILL.md:69:file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
    skills/update/SKILL.md:59:when no file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;

### Call 10

Command:
    sed -n 40,90p tests/test_short_questions.py; sed -n 175,225p tests/test_short_questions.py
Exit: 0
Output:
        assert dialog + got["typed"] == expected, (dialog, got["typed"])
        assert set(hold.get("typed", [])) <= set(got["typed"]), (hold, got["typed"])


    @pytest.mark.parametrize("form, dialog, typed", [
        ("plain", ["yes", DET, "change the reviewers or rounds", "no"], []),
        ("seed, Tier 2", ["yes", DET, "edit the intent", "revise a requirement"],
         ["change the tier"]),
        ("seed, Tier 1", ["yes", DET, "edit the intent", "change the tier"], ["no"]),
        ("landing", ["yes", "yes, with a change", DET, "leave one out"], ["no"]),
        ("patch, words required", ["yes, <words>", DET, "no"], []),
    ])  # fmt: skip
    def test_the_answers_the_spec_names(form, dialog, typed) -> None:
        """R5's own cases: `no` leaves the Tier 1 seed's and landing's dialogs, a Tier 2 seed's
        `change the tier` goes to `typed`, a patch round needing words keeps `no`."""
        got = FORMS[form]()
        assert (_dialog(got["question"]), got["typed"]) == (dialog, typed)


    # ---------------------------------------------------------------- R3: the same every run stays out

### Call 11

Command:
    git grep -n "(Recommended)" | head; git grep -n "recommended" plugins/factory/skills/build/*.md | head
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:248:reasons, when `fable.recommended`; second, with no recommendation, otherwise. It carries

### Call 12

Command:
    grep -n -i "overlap\|first" plugins/factory/skills/build/hold.md plugins/factory/skills/build/seed.md plugins/factory/skills/build/answers.md | head -30; git grep -n "302 R9\|460 R4" -- '*.md' | grep -v "^.sdlc/work/592-offer-hold-and-build" | head
Exit: 0
Output:
    plugins/factory/skills/build/hold.md:11:`hold.first` says whether the hold comes first.
    plugins/factory/skills/build/hold.md:41:change, and start no agent yet. For a seed, run `open-seed` first, as `seed.md` says. With a spec
    plugins/factory/skills/build/hold.md:62:starts`, and that it starts by itself only while this session stays open; if it ends first,
    plugins/factory/skills/build/hold.md:71:When it exits, read the `released` it prints first. When its `why` still says only `still waits on`,
    plugins/factory/skills/build/seed.md:4:first section takes the place of `SKILL.md`'s Steps 0 and 1; Step 2's question is `SKILL.md`'s, and
    plugins/factory/skills/build/seed.md:10:The ids are one group, opened as one change. The first is its lead: `<folder>` below is
    plugins/factory/skills/build/seed.md:79:change. A seed's `preview` puts the drafts first, so when it ends in "… more lines" the run is what
    plugins/factory/skills/build/seed.md:107:**For a seed, first open the change** the yes approved, with `run_in_background`, since the repo's
    plugins/factory/skills/build/answers.md:14:`preview` the ticked line alone. A typed correction is shown again first, and a dismissed or empty

### Call 13

Command:
    grep -n "^def _answers\|^def _wait\b\|^def _wait(\|^def _upto" -A 8 tests/test_holding.py
Exit: 0
Output:
    205-
    206:def _upto(question: str) -> str:
    207-    """A long question up to its answers: what `start`'s `details` holds (499 R1)."""
    208-    return question.rpartition(" (")[0]
    209-
    210-
    211-def _seed_start(tier: int) -> dict:
    212-    """`start`'s run fields as the seed form gives them, without a repo."""
    213-    cfg, _ = factory.load_config(Path("/nonexistent"))
    214-    light = {**cfg["light"], "reviewers": factory.light_reviewers(cfg, tier)}
    --
    751:def _wait(
    752-    tmp_path: Path, capsys, problem: str, edits: dict[str, str | bytes | None],
    753-    depends: str = "", sensitive: str = "", extra: dict[str, bytes] | None = None,
    754-    config: tuple[tuple[str, str], ...] = (), commit: bool = False,
    755-) -> list[dict]:  # fmt: skip
    756-    """The waits `start` gives 008, whose intent says `problem`, while 288 has `edits` (path to
    757-    new text, or bytes, or None to delete it) in its worktree, uncommitted unless `commit`, with
    758-    each of `config` set in the repo's git config."""
    759-    root = _code_host(tmp_path, sensitive, extra)

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_holding.py")
    s = p.read_text()
    old_a = s[s.index("def test_a_same_code_overlap_asks_yes_first_and_says_so"):s.index("def test_a_mixed_wait_holds_only_on_depends_on")]
    new_a = '''def test_a_same_code_overlap_offers_the_hold_first_and_recommends_it(tmp_path, capsys) -> None:
        """592 (460 R4): with an overlap in the same code and no `depends_on:`, `hold` is given with
        `first` false and `recommended` `hold`: the dialog offers the hold first and `yes` second,
        then `show the details`; the hold is on no `typed`, its plain hold is; the question says the
        overlap is in the same code as the open change's named function, never `not in the same
        code`, and why the hold is recommended; the preview opens with its `Waits on:` line; a seed's
        held question the same."""
        [wait] = _wait(tmp_path, capsys, SAME, EDIT_NAMED)
        tree = tmp_path / "host" / ".claude" / "worktrees" / "008-reopen-drafts"
        out = _waits(capsys, tree)
        hold = out["hold"]
        assert hold["first"] is False and hold["on"] == ["288"], hold
        assert hold["recommended"] == "hold", hold
        assert hold["answer"] not in hold["typed"] and hold["typed"][-1] == hold["plain"], hold
        plain = factory.build_question(out, None, [])
        assert _answers(out["question"]) == [
            "yes, build once 288 land", "yes", "show the details", "change the reviewers or rounds"
        ], out["question"]  # fmt: skip
        assert out["typed"] == ["no", hold["plain"]], out["typed"]
        assert out["details"].endswith(_upto(plain)), out["details"]
        measure = factory.holding.wait_text(wait)
        assert "same code: named_fn" in measure, measure
        approves = APPROVES.format(what="this run")
        assert out["details"].startswith(
            f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, in the same code "
            "as 288-open-one's named_fn: the landing train absorbs that, or `yes, build once 288 "
            f"land` holds it instead: the hold sets 288 on its depends_on:; {approves} Recommended: "
            "hold, since it reaches the same code as 288-open-one's named_fn. "
        ), out["details"]
        assert "not in the same code" not in out["details"], out["details"]
        assert "in the same code as 288-open-one's named_fn" in out["question"], "499 R4"
        assert "Recommended: hold, since it reaches the same code" in out["question"], "the short form"
        assert out["preview"].startswith(f"Waits on: 288-open-one ({measure})\\n"), out["preview"]

        for tier in (1, 2):
            seed_plain = factory.seed_question(_seed_start(tier), None, [], None, "self", "local")
            question, hold = factory.holding.held_question(
                seed_plain, [wait], "NNN-keep-drafts", seed=True
            )
            assert _answers(question)[:2] == [hold["answer"], "yes"], question
            assert hold["recommended"] == "hold" and hold["first"] is False, hold
            assert hold["typed"][-1] == hold["plain"] and hold["answer"] not in hold["typed"], hold
            assert question.startswith(
                f"NNN-keep-drafts overlaps 288-open-one ({measure}), not yet closed, in the same code "
                "as 288-open-one's named_fn: the landing train absorbs that, or"
            ), question
            assert "not in the same code" not in question, question


    '''
    s = s.replace(old_a, new_a)
    old_b = s[s.index("def test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed"):]
    old_b = old_b[:old_b.index("\ndef ", 10) + 1]
    new_b = '''def test_a_small_overlap_offers_yes_first_and_the_hold_second(tmp_path, capsys) -> None:
        """592 (302 R9): with waits and none in the same code, `hold` is given, `first` false and
        `recommended` `yes`: the question names each overlap with its measure, says the train absorbs
        it or `hold.answer` holds it, and why `yes` is recommended; the dialog offers `yes` first and
        the hold second, the plain hold typed; the preview opens with a `Waits on:` line, for a change
        and for a seed."""
        [wait] = _wait(tmp_path, capsys, SAME, EDIT_OTHER)
        tree = tmp_path / "host" / ".claude" / "worktrees" / "008-reopen-drafts"
        out = _waits(capsys, tree)
        hold = out["hold"]
        plain_hold = "hold until 288 land, then ask me"
        run = factory.run_digest(factory._run_fields(tree, 2), None, [])
        assert hold == {"on": ["288"], "answer": "yes, build once 288 land", "plain": plain_hold,
                        "typed": ["no", plain_hold], "first": False, "recommended": "yes",
                        "approves": "build", "run": run}, hold  # fmt: skip
        plain = factory.build_question(out, None, [])
        assert _answers(out["question"]) == [
            "yes", "yes, build once 288 land", "show the details", "revise a requirement"
        ], out["question"]  # fmt: skip
        assert out["details"].endswith(_upto(plain)), out["details"]
        measure = factory.holding.wait_text(wait)
        assert out["details"].startswith(
            f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, but not in the "
            "same code: the landing train absorbs that, or `yes, build once 288 land` holds it "
            "instead: the hold sets 288 on its depends_on:; " + APPROVES.format(what="this run")
            + " Recommended: yes, since it only shares files with 288-open-one. "
        ), out["details"]
        assert out["preview"].startswith(f"Waits on: 288-open-one ({measure})\\n"), out["preview"]

        seed_plain = factory.seed_question(_seed_start(1), None, [], None, "self", "local")
        question, hold = factory.holding.held_question(seed_plain, [wait], "NNN-keep-drafts", seed=True)
        assert _answers(question) == ["yes", hold["answer"], "edit the intent", "change the tier"]
        assert hold["typed"] == ["no", hold["plain"]] and hold["first"] is False, hold
        assert hold["recommended"] == "yes", hold
        assert "the hold still opens the change" in question, question
        draft = INTENT.format(id="NNN", slug="keep-drafts", tier=1, stage="plan", depends="",
                              problem="Keep them.")  # fmt: skip
        preview = factory.seed_preview(draft, None, _seed_start(1), None, waits=[wait])
        assert preview.startswith(f"Waits on: 288-open-one ({measure})\\n"), preview


    '''
    s = s.replace(old_b, new_b)
    p.write_text(s)
    EOF
    grep -n "No wait in the same code" -A 8 tests/test_holding.py
Exit: 0
Output:
    326:    # No wait in the same code: the hold is typed only, the plain hold after it.
    327-    question, hold = factory.holding.held_question(
    328-        plain, [{"change": "290-edits-script", "why": "edits x", "hold": False}],
    329-        "NNN-keep-drafts", seed=True, run="abc",
    330-    )  # fmt: skip
    331-    assert hold["first"] is False and hold["typed"][-2:] == [
    332-        "yes, build once 290 land", "hold until 290 land, then ask me"], hold  # fmt: skip
    333-    assert OLD_HOLD not in question
    334-

### Call 15

Command:
    uv run --group dev pytest -q tests/test_holding.py -k "overlap or approves_the_run" -p no:randomly 2>&1 | tail -30
Exit: 0
Output:
            run = factory.run_digest(factory._run_fields(tree, 2), None, [])
    >       assert hold == {"on": ["288"], "answer": "yes, build once 288 land", "plain": plain_hold,
                            "typed": ["no", plain_hold], "first": False, "recommended": "yes",
                            "approves": "build", "run": run}, hold  # fmt: skip
    E       AssertionError: {'on': ['288'], 'answer': 'yes, build once 288 land', 'plain': 'hold until 288 land, then ask me', 'first': False, ...}
    E       assert {'on': ['288'...': False, ...} == {'on': ['288'...ask me'], ...}
    E
    E         Omitting 6 identical items, use -vv to show
    E         Differing items:
    E         {'typed': ['yes, build once 288 land', 'hold until 288 land, then ask me']} != {'typed': ['no', 'hold until 288 land, then ask me']}
    E         Right contains 1 more item:
    E         {'recommended': 'yes'}
    E         Use -v to get more diff

    tests/test_holding.py:1015: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_holding.py::test_a_held_question_approves_the_run - Asserti...
    FAILED tests/test_holding.py::test_a_same_code_overlap_offers_the_hold_first_and_recommends_it
    FAILED tests/test_holding.py::test_a_small_overlap_offers_yes_first_and_the_hold_second
    3 failed, 2 passed, 78 deselected in 2.25s

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/holding.py")
    s = p.read_text()
    old = '''    if spec_on_release:
            shown = [answer, "draft the spec now", "edit the intent", "change the tier"]
        elif first:
            shown = [answer, "yes", *(a for a in plain if a != "yes")]
        else:
            shown = plain
    '''
    new = '''    rest = [a for a in plain if a != "yes"]
        recommended = "hold" if first or any(same_code(w) for w in held_on) else "yes"
        if spec_on_release:
            shown = [answer, "draft the spec now", "edit the intent", "change the tier"]
        elif recommended == "hold":
            shown = [answer, "yes", *rest]
        else:
            shown = ["yes", answer, *rest]
    '''
    assert old in s; s = s.replace(old, new)
    old = '''    if not first:
            clause = (
                f"{who} overlaps {_overlaps(held_on, closed=True)}: the landing train absorbs that. "
                f"Typed, `{answer}` holds it instead: {sets}"
            )
            hold["typed"] = [*shown[4:], answer, plain_hold]
            return f"{clause} {body} ({' / '.join(shown[:4])})", hold
    '''
    new = '''    if not first:
            clause = (
                f"{who} overlaps {_overlaps(held_on, closed=True)}: the landing train absorbs that, "
                f"or `{answer}` holds it instead: {sets} {_recommended(held_on)}"
            )
            hold["recommended"] = recommended
            hold["typed"] = [*shown[4:], plain_hold]
            return f"{clause} {body} ({' / '.join(shown[:4])})", hold
    '''
    assert old in s; s = s.replace(old, new)
    old = '''def held_question(
    '''
    new = '''def _recommended(ws: list[dict]) -> str:
        """The overlap question's recommendation and its reason, in one sentence (592): the hold when
        any of `ws` is in the same code (`same_code()`), naming each open change's symbols it
        reaches; `yes` when they only share files."""
        if same := [w for w in ws if same_code(w)]:
            reach = factory._listed([f"{w['change']}'s {factory._listed(same_code(w))}" for w in same])
            return f"Recommended: hold, since it reaches the same code as {reach}."
        return f"Recommended: yes, since it only shares files with {factory._listed([w['change'] for w in ws])}."


    def held_question(
    '''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_holding.py -k "overlap or approves_the_run" 2>&1 | tail -30
Exit: 0
Output:
            out = _waits(capsys, tree)
            hold = out["hold"]
            plain_hold = "hold until 288 land, then ask me"
            run = factory.run_digest(factory._run_fields(tree, 2), None, [])
    >       assert hold == {"on": ["288"], "answer": "yes, build once 288 land", "plain": plain_hold,
                            "typed": ["no", plain_hold], "first": False, "recommended": "yes",
                            "approves": "build", "run": run}, hold  # fmt: skip
    E       AssertionError: {'on': ['288'], 'answer': 'yes, build once 288 land', 'plain': 'hold until 288 land, then ask me', 'first': False, ...}
    E       assert {'on': ['288'...': False, ...} == {'on': ['288'...ask me'], ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Differing items:
    E         {'typed': ['hold until 288 land, then ask me']} != {'typed': ['no', 'hold until 288 land, then ask me']}
    E         Use -v to get more diff

    tests/test_holding.py:1015: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_holding.py::test_a_same_code_overlap_offers_the_hold_first_and_recommends_it
    FAILED tests/test_holding.py::test_a_small_overlap_offers_yes_first_and_the_hold_second
    2 failed, 3 passed, 78 deselected in 1.66s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_holding.py -k "same_code_overlap" 2>&1 | grep -E "^E" | head -12
Exit: 0
Output:
    E       AssertionError: the short form
    E       assert 'Recommended: hold, since it reaches the same code' in 'Yes builds 008-reopen-drafts in the factory: the builder plans and builds it, reviewers check it, and it is left unco...ll terms show the details prints? (yes, build onc

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/holding.py")
    s = p.read_text()
    old = '''    for w in (w for w in waits if w not in holding):
            code = same_code(w)
            where = (
                f"in the same code as {w['change']}'s {factory._listed(code)}"
                if code
                else "not in the same code"
            )
            lines.append(
                f"Overlaps {w['change']} ({wait_text(w)}), {where}: the landing train absorbs it."
            )
        return lines
    '''
    new = '''    for w in (w for w in waits if w not in holding):
            code = same_code(w)
            where = (
                f"in the same code as {w['change']}'s {factory._listed(code)}"
                if code
                else "not in the same code"
            )
            lines.append(
                f"Overlaps {w['change']} ({wait_text(w)}), {where}: the landing train absorbs it."
            )
        if not holding:
            lines.append(
                f"Or `{hold['answer']}` sets depends_on: and starts this run once they all close, "
                f"with no second question. {_recommended(waits)}"
            )
        return lines
    '''
    assert old in s; s = s.replace(old, new)
    s = s.replace('''the open change's symbols (`same_code()`) or not in the same code, absorbed by the train."""''',
     '''the open change's symbols (`same_code()`) or not in the same code, absorbed by the train, and,
        with overlaps alone, that `hold.answer` holds instead, with the recommendation (592)."""''')
    p.write_text(s)
    p = Path("tests/test_holding.py")
    t = p.read_text()
    t = t.replace('''                    "typed": ["no", plain_hold], "first": False, "recommended": "yes",''','''                    "typed": [plain_hold], "first": False, "recommended": "yes",''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_holding.py -k "overlap or approves_the_run" 2>&1 | grep -E "^E|passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: Yes builds 008-reopen-drafts in the factory: the builder plans and builds it, reviewers check it, and it is left uncommitted for you to land.
    E         ⚠ No gate configured: nothing checks a build before its reviewers read it.
    E         ⚠ Overlaps 288-open-one (edits src/run_state.py: src/run_state.py +1 -1 of 6 lines, names named_fn, untouched), not in the same code: the landing train absorbs it.
    E         ⚠ Or `yes, build once 288 land` sets depends_on: and starts this run once they all close, with no second question. Recommended: yes, since it only shares files with 288-open-one.
    E         Also, typed: `hold until 288 land, then ask me`.
    E         Approve, on the full terms show the details prints? (yes / yes, build once 288 land / show the details / change the reviewers or rounds)
    E       assert ['yes', 'yes,...rs or rounds'] == ['yes', 'yes,... requirement']
    E
    E         At index 3 diff: 'change the reviewers or rounds' != 'revise a requirement'
    E         Use -v to get more diff
    1 failed, 4 passed, 78 deselected in 1.74s

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_holding.py")
    t = p.read_text()
    old = '''        "yes", "yes, build once 288 land", "show the details", "revise a requirement"
        ], out["question"]  # fmt: skip
    '''
    new = '''        "yes", "yes, build once 288 land", "show the details", "change the reviewers or rounds"
        ], out["question"]  # fmt: skip
        assert out["typed"] == ["no", plain_hold], out["typed"]
        assert "Recommended: yes, since it only shares files" in out["question"], "the short form"
    '''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_holding.py tests/test_short_questions.py tests/test_factory_seed.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 25%]
    ........................................................................ [ 51%]
    ........................................................................ [ 77%]
    ...............................................................          [100%]
    279 passed in 107.43s (0:01:47)

### Call 20

Command:
    uv run --group dev pytest -q tests/test_holding.py -k "same_code_overlap_offers or small_overlap_offers" 2>&1 | grep -E "^E  .*Assert|passed|failed"
Exit: 0
Output:
    E       AssertionError: {'on': ['288'], 'answer': 'yes, build once 288 land', 'plain': 'hold until 288 land, then ask me', 'first': False, ...}
    E       AssertionError: {'on': ['288'], 'answer': 'yes, build once 288 land', 'plain': 'hold until 288 land, then ask me', 'first': False, ...}
    2 failed, 81 deselected in 0.65s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_holding.py -k "same_code_overlap_offers or small_overlap_offers" 2>&1 | grep -E "^E  .*Assert|passed|failed"
Exit: 0
Output:
    E       AssertionError: the short form
    E       AssertionError: the short form
    2 failed, 81 deselected in 1.73s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_holding.py -k "overlap or approves_the_run" 2>&1 | tail -1; sed -n 122,165p plugins/factory/scripts/holding.py
Exit: 0
Output:
        on the holding waits alone: the question opens by naming each, worded by `wait_text()`, saying
        the hold sets `depends_on:` and, once they have all closed, starts this run (or only the
        spec-writer, whose draft is still asked) with no second question, stopping to ask instead when
        `fresh` can't bring it up to date, the base branch's factory config or gate changed, or a wait
        was dropped (and, for a seed, that it still opens the change); it names any other wait as an
        overlap the landing train absorbs, then asks `question` as it was, its answers after the
        hold's and `yes` first, cut to four. With `spec_on_release` (a Tier 2 seed with no spec draft,
        294 R9) the hold opens the change with no spec, and its answers are the hold's, `draft the
        spec now`, `edit the intent` and `change the tier`, with no plain `yes`. With none that holds
        (302 R9), `first` is false: the question names each overlap, says the train absorbs it and
        that `answer`, typed, holds instead, then asks `question` with its answers as they were, `yes`
        first, and `answer` only on `typed`. Either way an overlap that doesn't hold is named in the
        same code as the open change's symbols it reaches (`same_code()`, 460 R4), or not in the same
        code (`_overlaps()`)."""
        body, _, answers = question.rpartition(" (")
        holding = [w for w in waits if w.get("hold", True)] or (waits if spec_on_release else [])
        first = bool(holding)
        held_on = holding or waits
        on = [factory.DIR_RE.match(w["change"]).group(1) for w in held_on]
        approves = "spec" if spec_on_release else "build"

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/holding.py")
    s = p.read_text()
    old = '''    return f"Recommended: yes, since it only shares files with {factory._listed([w['change'] for w in ws])}."
    '''
    new = '''    shared = factory._listed([w["change"] for w in ws])
        return f"Recommended: yes, since it only shares files with {shared}."
    '''
    assert old in s; s = s.replace(old, new)
    old = '''    leaves out, still taken when typed, `plain` last; `first`, whether the hold is the first
        answer; `approves`, `build` or `spec`; and `run`, the digest of the run it approves
        (`run_digest()`), which `hold --run` checks.
    '''
    new = '''    leaves out, still taken when typed, `plain` last; `first`, whether a wait holds;
        `recommended`, with overlaps alone, `hold` or `yes`, the answer offered first (592);
        `approves`, `build` or `spec`; and `run`, the digest of the run it approves (`run_digest()`),
        which `hold --run` checks.
    '''
    assert old in s; s = s.replace(old, new)
    old = '''    (302 R9), `first` is false: the question names each overlap, says the train absorbs it and
        that `answer`, typed, holds instead, then asks `question` with its answers as they were, `yes`
        first, and `answer` only on `typed`. Either way'''
    new = '''    (302 R9), `first` is false and the overlap holds nothing unless the hold is chosen (592): the
        question names each overlap, says the train absorbs it or `answer` holds instead, and gives
        the recommendation (`_recommended()`), then asks `question` with both offered, `answer` then
        `yes` when any overlap is in the same code (`recommended` `hold`), `yes` then `answer` when
        they only share files (`recommended` `yes`), the rest after them, cut to four. Either way'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/holding.py tests/test_holding.py && uv run --group dev ruff check plugins/factory/scripts/holding.py tests/test_holding.py
Exit: 1
Output:
    1 file reformatted, 1 file left unchanged
    E501 Line too long (138 > 100)
       --> plugins/factory/scripts/holding.py:161:101
        |
    159 | …`question` with both offered, `answer` then
    160 | …mmended` `hold`), `yes` then `answer` when
    161 | …rest after them, cut to four. Either way an overlap that doesn't hold is named in the
        |                                                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    162 | … (`same_code()`, 460 R4), or not in the same
    163 | …
        |

    Found 1 error.

### Call 24

Command:
    uv run --group dev ruff check plugins/factory/scripts/holding.py tests/test_holding.py && uv run --group dev ruff format --check plugins/factory/scripts/holding.py tests/test_holding.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 25

Command:
    git grep -n -i "typing the hold\|hold is taken only\|is no option\|answer. only on .typed\|holds it instead" -- '*.md' '*.py' ':!.sdlc/work'
Exit: 0
Output:
    plugins/factory/scripts/holding.py:210:            f"or `{answer}` holds it instead: {sets} {_recommended(held_on)}"
    tests/test_holding.py:945:        f"land` holds it instead: the hold sets 288 on its depends_on:; {approves} Recommended: "

### Call 26

Command:
    git grep -n -i "overlap" -- docs README.md | grep -i "hold\|typed\|yes" ; git grep -n "hold.first\|hold\.typed" -- '*.md' ':!.sdlc/work'
Exit: 0
Output:
    docs/FEATURES.md:119:- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds i
    docs/FEATURES.md:123:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans
    plugins/factory/skills/build/SKILL.md:114:puts the hold first (`hold.first`). An overlap, in the same code or not, holds nothing: the landing
    plugins/factory/skills/build/SKILL.md:255:`hold.first` true, which is
    plugins/factory/skills/build/SKILL.md:257:`hold.answer` (`yes, build once 288 and 290 land`), with `yes` second. With `hold.first` false,
    plugins/factory/skills/build/SKILL.md:264:me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again. An answer in `hold.typed` is left out of the dialog, and is still taken when
    plugins/factory/skills/build/hold.md:11:`hold.first` says whether the hold comes first.

### Call 27

Command:
    sed -n 110,118p plugins/factory/skills/build/SKILL.md; sed -n 5,14p plugins/factory/skills/build/hold.md
Exit: 0
Output:
    back), read `patch-round.md`: it says how the patch round is shown, asked and run.

    **What the change waits on.** Show each of `start`'s `waits_on` with its measure, as the question
    and preview word it. Only a `depends_on` wait, or a path git couldn't read, holds the change and
    puts the hold first (`hold.first`). An overlap, in the same code or not, holds nothing: the landing
    train absorbs it.

    **Once `start` gives a `hold`, or a `released` that isn't null, or when the person answers
    `hold.answer` or `hold.plain`,** read `hold.md`: it says what the hold and its release mean, and
    3 is what runs on the hold's answer.

    ## Step 0 — the hold

    `hold.answer` approves the run, or a seed's spec draft (`hold.approves`), to start once `hold.on` has
    landed; `hold.plain` approves nothing and asks again then. `start`'s question words both, and
    `hold.first` says whether the hold comes first.

    **A hold whose yes approved the run.** `start` gives such a change `released`.

### Call 28

Command:
    uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_holding.py tests/test_short_questions.py tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 840 passed in 13.20s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets 2>&1 | grep -E "^E" | head; git diff --stat
Exit: 0
Output:
    E           AssertionError: sdlc-factory:build's SKILL.md is 31679 bytes, past its 31500
    E           assert 31679 <= 31500
     plugins/factory/README.md             | 14 +++---
     plugins/factory/scripts/holding.py    | 53 ++++++++++++++------
     plugins/factory/skills/build/SKILL.md | 10 ++--
     plugins/factory/skills/build/hold.md  |  3 +-
     tests/test_holding.py                 | 92 +++++++++++++++++++++--------------
     5 files changed, 110 insertions(+), 62 deletions(-)

### Call 30

Command:
    git show HEAD:plugins/factory/skills/build/SKILL.md | wc -c; sed -n 253,270p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
       31497
    **With a `hold`**, the question opens by naming what the change waits on, and that the hold's
    answer approves the run to start, with no second question, once they have all closed. With
    `hold.first` true, which is
    only for a `depends_on:` wait (or a path git couldn't read), its first answer is
    `hold.answer` (`yes, build once 288 and 290 land`), with `yes` second. With `hold.first` false,
    overlaps alone, both `hold.answer` and `yes` are offered, in the order printed, and the one
    `hold.recommended` names (`hold` for `hold.answer`, `yes` for `yes`) is labelled with
    ` (Recommended)` after it, which is no part of the answer; the question says which overlap is in
    the same code, and why the recommendation is made.
    That answer, chosen or typed, is the hold, never a `yes, <words>` direction: run
    `hold.md`'s hold, and nothing after it but its wait. `hold.plain` (`hold until 288 land, then ask
    me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again. An answer in `hold.typed` is left out of the dialog, and is still taken when
    typed in Other. `hold.answer`, when offered, is a yes option and carries the same preview as
    `yes`. A seed's `hold_only` question
    has no plain `yes`: its answers are `hold.answer`, `draft the spec now`, `edit the intent` and
    `change the tier`, and `hold.answer`, its one yes, carries `start`'s `preview`.

    Ask it with `AskUserQuestion`: the text before its last line's parentheses as the question, each

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    s = p.read_text()
    old = s[s.index("**With a `hold`**, the question opens"):s.index("That answer, chosen or typed, is the hold")]
    new = """**With a `hold`**, the question opens by naming what the change waits on, and that the hold's
    answer approves the run to start, with no second question, once they have all closed. With
    `hold.first` true (a `depends_on:` wait, or a path git couldn't read), `hold.answer` (`yes, build
    once 288 and 290 land`) is first, `yes` second. With it false, overlaps alone, both are offered as
    printed, the one `hold.recommended` names (`hold` or `yes`) labelled ` (Recommended)`, which is no
    part of the answer; the question says which overlap is in the same code.
    """
    s = s.replace(old, new)
    s = s.replace("""`yes`. A seed's `hold_only` question""", """`yes`. A seed's `hold_only` question""")
    s = s.replace("""typed in Other. `hold.answer`, when offered, is a yes option and carries the same preview as
    `yes`.""", """typed in Other. `hold.answer` is a yes option and carries the same preview as `yes`.""")
    p.write_text(s)
    EOF
    wc -c plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
       31502 plugins/factory/skills/build/SKILL.md

### Call 32

Command:
    wc -c plugins/factory/skills/build/SKILL.md && git diff plugins/factory/skills/build/SKILL.md && uv run --group dev pytest -q -n 4 tests/test_skills.py 2>&1 | tail -1
Exit: 0
Output:
     answer approves the run to start, with no second question, once they have all closed. With
    -`hold.first` true, which is
    -only for a `depends_on:` wait (or a path git couldn't read), its first answer is
    -`hold.answer` (`yes, build once 288 and 290 land`), with `yes` second. With `hold.first` false,
    -overlaps alone, its answers are the question's as printed, `yes` first: `hold.answer` is no
    -option, and sits on `hold.typed`; the question says which overlap is in the same code.
    +`hold.first` true (a `depends_on:` wait, or a path git couldn't read), `hold.answer` (`yes, build
    +once 288 and 290 land`) is first, `yes` second. With it false, overlaps alone, both are offered as
    +printed, the one `hold.recommended` names (`hold` or `yes`) labelled ` (Recommended)`, which is no
    +part of the answer; the question says which overlap is in the same code.
     That answer, chosen or typed, is the hold, never a `yes, <words>` direction: run
     `hold.md`'s hold, and nothing after it but its wait. `hold.plain` (`hold until 288 land, then ask
     me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again. An answer in `hold.typed` is left out of the dialog, and is still taken when
    -typed in Other. `hold.answer`, when offered, is a yes option and carries the same preview as
    -`yes`. A seed's `hold_only` question
    +typed in Other. `hold.answer` is a yes option and carries the same preview as `yes`. A seed's `hold_only` question
     has no plain `yes`: its answers are `hold.answer`, `draft the spec now`, `edit the intent` and
     `change the tier`, and `hold.answer`, its one yes, carries `start`'s `preview`.

    644 passed in 14.07s

### Call 33

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 592 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/592-offer-hold-and-build/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 34

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 592 > /tmp/592-check.log 2>&1; echo "exit $?"; grep -E "passed|failed" /tmp/592-check.log | tail -3
Exit: 0
Output:
    exit 0
    Remote gate passed: run 51893648886
    ✔ Validation passed
    ✔ Validation passed

### Call 35

Command:
    uv run --group dev pytest -q -n 4 tests/test_holding.py tests/test_short_questions.py tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 26%]
    ........................................................................ [ 35%]
    ........................................................................ [ 44%]
    ........................................................................ [ 52%]
    ........................................................................ [ 61%]
    ........................................................................ [ 70%]
    ........................................................................ [ 79%]
    ........................................................................ [ 88%]
    ........................................................................ [ 96%]
    ..........................                                               [100%]
    818 passed in 13.11s

### Call 36

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 592
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/592-offer-hold-and-build/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

