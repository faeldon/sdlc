# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4463ad9a-07ea-4d9d-bc2f-a7ea6b30c6bd
Task: build

### Call 1

Command:
    ls .sdlc/work/290-spurious-stops-by-cause && cat .sdlc/work/290-spurious-stops-by-cause/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Append the cause to the `runs/mended` line.** `mended()` splits off the round with `partition(" ")` and requires the rest to be digits, so `builder 2 never-run` would not count as a mend and a second mend would be allowed. `land_mended(
    - **Classify in `retro`, from the reply files at the change's commit.** The verdict depends on the evidence record's vouching in the records ledger in the git common dir, which history doesn't hold, and on the code that judged at the time.
    - **Make `evidence_problems()` return tagged tuples.** It is the one judge, read by `verdicts`, `land-verdicts`, the mend prompts and the board's copies. Changing its return type would touch all of them for a figure only `retro` reads. Shar
    - **Count each mend once, under a single primary cause.** That needs a ranking of causes no one has chosen, and it hides the second cause of a multi-problem mend. Counting a mend under each of its causes, and saying so in the line, keeps ev
    - **Count reasks in `spurious_stops`.** That would change a series the last three retrospectives reported, in the middle of the series. Reask lines do record their cause, so a later change can count them without new data.
    - **Add a `Sdlc-Stops:` trailer at close.** It would duplicate what the change's commit already holds and extend the metrics contract for nothing.
    - **Delete the gate-record sentence from the brief.** The reviewer still needs to know where the suite's result is, so it stays, in prose.

    ## Verification

    - `./check.sh` passes: ruff, the format check, the full pytest run under xdist, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_factory_agent.py tests/test_retro.py tests/test_modules.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_land.py tests/test_skills.py -n auto` passes. The new tests pass, and
    - `uv run --quiet --script scripts/sdlc.py retro --json` on this repo, which writes only its report, shows `autonomy.spurious_stops.by_cause` holding only `unknown`. Every change in the window predates the record. `by_role` splits the same
    - `rg -n 'cat \.sdlc/work' plugins/factory/agents/` prints nothing.
    - **The person's:** after the next factory change that stops for a mend lands, open its `runs/mend-causes` and check that the cause matches the stop the board showed. At the next retrospective, read the spurious-stops line in `## Autonomy`

    ?? .sdlc/work/290-spurious-stops-by-cause/
    384732f0 File 2026-12-07-11
    cf8b3afd File 2026-12-07-10
    a945d19e File 2026-12-07-9

### Call 2

Command:
    ls .sdlc/work/290-spurious-stops-by-cause/runs; F=plugins/factory/scripts/factory.py; wc -l $F scripts/factory_records.py scripts/retro.py plugins/factory/scripts/*.py; grep -n "MENDED\|def mended\|def reasked\|_unrecord_mend\|def evidence_mend\|def evidence_problems\|READ_NOT_RUN\|NO_DECISION\b\|UNCARRIED\b\|NO_REASON\b\|def _no_verdict\|def read_verified\|def read_decision\|def _task\|def _land_task\|def cmd_agent" $F
Exit: 0
Output:
    2622:def read_decision(folder: Path, exhausted: bool = False) -> tuple[str | None, str | None]:
    2633:        return None, NO_DECISION
    3126:UNCARRIED = "decision.md is READY on an open default it may not carry to the landing"
    3130:NO_REASON = (
    3711:    failed session to put back (`_unrecord_mend()`). The last reading's limit, reviewers and depth
    3727:def _unrecord_mend(folder: Path, before: str | None) -> None:
    5971:MENDED = Path("runs") / "mended"
    6248:def mended(folder: Path) -> set[tuple[str, int]]:
    6252:    path = folder / MENDED
    6261:def reasked(folder: Path) -> set[tuple[str, int]]:
    6265:    path = folder / MENDED
    6631:def _task(
    6667:def _task_prompt(
    6903:        carried = [p[len(UNCARRIED) + 2 :] for p in state["problems"] if p.startswith(UNCARRIED)]
    6907:        if NO_REASON in state["problems"]:
    6975:def evidence_mend(problems: list[str], where: str) -> str:
    6983:def _land_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    7222:def cmd_agent(
    7389:            _unrecord_mend(folder, step_before)
    7426:        with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; sed -n 1810,1960p $F; echo ----; sed -n 2470,2640p $F; echo ---; sed -n 3120,3145p $F
Exit: 0
Output:
    UNCARRIED = "decision.md is READY on an open default it may not carry to the landing"
    # An ESCALATE that gives the person nothing the script reads to decide (246 R12): no open ledger
    # line, no escalated default, no `gate` or `look` reason and no `RECONSIDER` section. A stop the
    # approver mends once a round (`mend.md`'s `reason`), never a run handed on with nothing to decide.
    NO_REASON = (
        "decision.md is ESCALATE with no reason the script reads: give each reason its own "
        "`- ESCALATED:` line with its kind, never inside backticks"
    )


    def weigh_text(ledger: list[dict], sensitive: list[str] = (), closes: str | None = None) -> str:
        """What the approve prompt asks of the open defaults in `ledger`, named by id: one `SETTLED`,
        `CONFIRM` or `ESCALATED` line each, what it may never settle, and the options owed for each
        bare one it escalates; with no `CONFIRM` on offer, and why, when the diff touches `sensitive`
        paths or the change `closes` an issue (`no_confirm_why()`). Empty with none open."""
        open_ids = [d["id"] for d in ledger if d["kind"] == "default" and d["open"]]
        if not open_ids:
            return ""
        barred = no_confirm_why(list(sensitive), closes)
        if barred:

### Call 4

Command:
    F=plugins/factory/scripts/factory.py; sed -n 5960,5980p $F; sed -n 6240,6280p $F; echo ----; sed -n 6625,6670p $F; echo ---; sed -n 6970,7060p $F
Exit: 0
Output:
                        this=this,
                        title=title,
                        pre=each["pre"],
                        rel=rel_each,
                        spec=spec,
                    )  # fmt: skip
                )
            main = prompt_part(
                "train-resolve", "main", count=len(listed), base=base, change=folder.name,
                files=", ".join(files),
            )  # fmt: skip
            # A modify/delete conflict: which side deleted the file and where its content went.
            for each in deleted_sides(root):
                main += " " + prompt_part(
                    "train-resolve", "deleted", path=each["path"], side=each["side"],
                    commit=(each["commit"] or "a commit git didn't find")[:12], base=each["base"][:12],
                    kept=each["kept"], stage=each["stage"], moved=", ".join(each["moved"]) or "none",
                )  # fmt: skip
            return (
                head + main + "\n" + "\n".join(listed) + f"\n\n{check_line(folder)}",

### Call 5

Command:
    F=plugins/factory/scripts/factory.py; sed -n 7222,7440p $F; sed -n 3700,3745p $F
Exit: 0
Output:
    def _unrecord_mend(folder: Path, before: str | None) -> None:
        """Put `runs/step.md` back as it was before a mend whose session failed, so no card says
        `mending` while no session runs."""
        path = folder / STEP
        if before is None:
            path.unlink(missing_ok=True)
        else:
            path.write_text(before, encoding="utf-8", newline="\n")


    def read_land_step(text: str) -> dict | None:
        """`runs/land-step.md`'s fields, or None when it doesn't open with a `STEP:` line."""
        lines = text.splitlines()
        step = STEP_RE.match(lines[0]) if lines else None
        if not step:
            return None

        def field(regex: re.Pattern) -> str | None:
            found = [m.group(1) for m in map(regex.match, lines) if m]

### Call 6

Command:
    F=plugins/factory/scripts/factory.py; sed -n 6860,6975p $F; echo ----; sed -n 7060,7222p $F
Exit: 0
Output:
    def _spec_preview(root: Path, folder: Path) -> str | None:
        """The spec draft's `## Requirements`, the part the gate's yes approves, as its WAIT's dialog
        preview (210), cut against `runs/spec-draft.md`, which holds the rest. None with no draft."""
        path = folder / SPEC_DRAFT
        if not path.is_file():
            return None
        return _requirements_preview(path.read_text(encoding="utf-8"), path.relative_to(root))


    def _requirements_preview(text: str, path: Path) -> str:
        """`text`'s `## Requirements` section, heading and all, cut to `PREVIEW_LINES` against `path`;
        a line saying it has none when it has none."""
        body = _section(text, "## Requirements").strip("\n")
        if not body:
            return f"{path.as_posix()} has no ## Requirements section"
        return _preview_cut(f"## Requirements\n\n{body}", path.as_posix())


    def cmd_agent(

### Call 7

Command:
    grep -n "def \|_no_verdict\|UNCARRIED\|NO_REASON" plugins/factory/scripts/run_state.py | head -60; grep -n "def land_verdict\|def land_mended\|def land_reasked\|MENDED" plugins/factory/scripts/landing.py
Exit: 0
Output:
    111:def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    112:    """`[factory.NO_REASON]` when the decision is ESCALATE and gives no reason the script reads
    123:    return [] if factory.RECONSIDER in [line.strip() for line in lines] else [factory.NO_REASON]
    126:def loop_state(
    226:            mendable.setdefault(role, []).append(factory._no_verdict(last["round"], role))
    260:    def key(role: str) -> tuple[str, int]:
    360:def _docs_at(docs: dict | None, n: int | None) -> dict | None:
    365:def _reanswered(root: Path, folder: Path, ledger: list[dict], built: int) -> list[dict]:
    387:def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    408:def park_problem(park: dict) -> str:
    416:def _park_state(
    441:def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:
    468:def cheap_nits(r: dict) -> list[tuple[str, str]]:
    479:def read_gate(folder: Path, n: int) -> dict | None:
    485:def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:
    182:def land_mended(folder: Path, n: int) -> set[str]:
    185:    path = folder / factory.MENDED
    191:def land_reasked(folder: Path, n: int) -> set[str]:
    194:    path = folder / factory.MENDED
    3604:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:

### Call 8

Command:
    sed -n 180,200p plugins/factory/scripts/landing.py; sed -n 3604,3711p plugins/factory/scripts/landing.py; sed -n 180,300p plugins/factory/scripts/run_state.py
Exit: 0
Output:
            )  # fmt: skip
            if out["way"] == "mend":
                out["mend"] = left
            elif out["way"] == "reask":
                out["reask"] = spent
        elif out["pending"]:
            out["next"] = "decide"
        elif out["moving"]:
            out["next"] = "move"
        elif tier == 1 and not decision and (upgrade or factory.upgrade_answer(ledger)):
            # A record with the tier still 1 is an upgrade cut short: the same one, finished.
            out["next"] = "upgrade"
            out["upgrading"] = upgrade["decision"] if upgrade else factory.upgrade_answer(ledger)["id"]
        elif upgrade and upgrade["round"] > built and stage != "build" and not decision:
            out["next"], out["round"] = "spec", upgrade["round"]
            spec = folder / "spec.md"
            out["written"] = spec.is_file() and not factory._scaffold(spec.read_text(encoding="utf-8"))
        elif decision and stage == "build":
            # The move to `stage: test` is a step the loop names (272), never one to remember; only
            # `stage` writes it, so a change still at `build` reads `handback` until it has run.

### Call 9

Command:
    sed -n 126,180p plugins/factory/scripts/run_state.py; grep -n "_no_verdict\|NO_DECISION\|read_decision" plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
        tier, stage = factory.change_tier(folder), meta.get("stage") or None
        ledger = factory.read_ledger(folder)
        if tier == 2 and not decision:
            moving, unplaced = _moves(folder, ledger)
            out["moving"] = moving
            problems += unplaced
        out["pending"] = [d["id"] for d in ledger if d["kind"] == "blocking" and d["open"]]
        out["assumed"] = [d["id"] for d in ledger if d["kind"] == "default" and d["open"]]
        built = factory.build_round(folder)
        out["built"] = built
        # A build no review round has read yet is gated first; a reviewed one never is again.
        unreviewed = bool(built) and (last is None or last["round"] < built)
    1782:                problems.append(_no_verdict(n, role, kind))
    1817:def _no_verdict(n: int, role: str, kind: str = "round") -> str:
    2616:NO_DECISION = (
    2622:def read_decision(folder: Path, exhausted: bool = False) -> tuple[str | None, str | None]:
    2633:        return None, NO_DECISION
    2859:        decision, problem = read_decision(folder)
    3473:    decision, _ = read_decision(folder)
    7588:        decision, _ = read_decision(folder)

### Call 10

Command:
    grep -n "MENDED\|RENAMED\|def autonomy_counts\|^[A-Z_]* = " scripts/factory_records.py | head -60
Exit: 0
Output:
    121:PROBLEM_RE = re.compile(r"^- PROBLEM: (.+?)\s*$")
    124:STEP = Path("runs") / "step.md"
    125:STEP_RE = re.compile(r"^STEP: ([a-z]+)\s*$")
    126:STUCK_RE = re.compile(r"^- STUCK: (.+?)\s*$")
    127:UNTESTABLE_RE = re.compile(r"^\s*- UNTESTABLE:\s*(?!\s*(?i:none|n/?a)\.?\s*$)(.+?)\s*$")
    128:ROUND_RE = re.compile(r"^ROUND: ?(\d*)\s*$")
    129:LIMIT_RE = re.compile(r"^LIMIT: ?(\d*)\s*$")
    130:REVIEWERS_RE = re.compile(r"^REVIEWERS: ?(.*?)\s*$")
    133:DEPTH_RE = re.compile(r"^DEPTH: (full|light)\s*$")
    134:SINCE_RE = re.compile(r"^SINCE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    135:AFTER_RE = re.compile(r"^AFTER: ([a-z]+)\s*$")
    137:ROLE_RE = re.compile(r"^ROLE: ([a-z-]+)\s*$")
    138:AGENT_TIMEOUT = 3 * 3600
    142:PARKED = Path("runs") / "parked.md"
    143:PARKED_RE = re.compile(r"^PARKED: (gate)\s*$")
    144:RESOURCE_RE = re.compile(r"^RESOURCE: (.+?)\s*$")
    145:HOLDER_RE = re.compile(r"^HOLDER: (.+?)\s*$")
    146:RETRY_RE = re.compile(r"^RETRY: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    147:DEADLINE_RE = re.compile(r"^DEADLINE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    148:ATTEMPTS_RE = re.compile(r"^ATTEMPTS: (\d+)\s*$")

### Call 11

Command:
    grep -n "autonomy_counts\|RENAMED" scripts/factory_records.py scripts/retro.py; grep -n "RECORD_NAMES" -A40 tests/test_modules.py | head -80
Exit: 0
Output:
    706-    scripts = [*(ROOT / "scripts").glob("*.py"), *(ROOT / "scripts" / "trackers").glob("*.py")]
    707-    found = {
    708-        p.name: hits
    709-        for p in sorted(scripts)
    710-        if p != RECORDS_PY and (hits := _names_a_record(p.read_text(encoding="utf-8")))
    711-    }
    712-    assert not found, f"a factory record named outside factory_records.py: {found}"
    713-
    714-
    715-# 287 R7: a seed folder's names, which only the module spells: a string naming the folder or its
    716-# `entry.md`, and a path joined with any of the three. A bare `"seeds"` or `"opened"` is a word
    717-# core uses for its own (a dict key), so only a path join with one counts.
    718-SEED_NAMES = ("seeds/", "entry.md")
    719-SEED_PARTS = ("seeds", "entry.md", "opened")
    720-
    721-
    722-def _names_a_seed_file(source: str) -> list[str]:
    723-    """R7's checker: each string literal in `source`, outside a docstring and holding no
    724-    whitespace, that names SEED_NAMES, and each path joined with one of SEED_PARTS."""
    725-    tree = ast.parse(source)

### Call 12

Command:
    sed -n 527,560p tests/test_modules.py; sed -n 855,960p scripts/factory_records.py; grep -n "_names_a_record\b" -A25 tests/test_modules.py | sed -n 1,40p | grep -n "RECORD_FILES\|mended" 
Exit: 0
Output:
            return None
        body = " ".join(line.strip() for line in section.splitlines()[1:] if line.strip())
        first = re.match(r"(.+?[.!?])(?=\s|$)", body)
        sentence = first.group(1) if first else body
        return f"{RECONSIDER_LOOK} — {sentence}" if sentence else RECONSIDER_LOOK


    def spec_counts(show, listing) -> dict | None:
        """What a run left about its spec, for the `Sdlc-Spec` line (240): `draft`, the approved
        `SPEC_DRAFT`'s text or None; `writer`, whether a draft or a spec-writer session
        (`SPEC_SESSIONS`) exists; `models`, the distinct, sorted models of the `COSTS` rows whose role
        is `spec-writer`; `revisions`, the `REVISION_RE` lines in the ledger with a draft (0 for none),
        else None; `untestable`, the distinct `UNTESTABLE_RE` entries across every builder report
        (`build/round-<N>.md`), as a sorted list of their leading `R<n>` ids, or their whole text where
        they have none; `decisions`, the current decision and each archive (`ARCHIVE_RE`), each
        `{rel, escalate, said}`, `said` its `reasons()` text and its `reconsider_section()`, and a file
        `opening()` can't read never escalating; and `restarts`, the archive each restart record
        names (`RESTART_RE`). None when the folder holds no draft, spec-writer session or decision.
        Never raises: a read that fails reads as no file."""
    8:623-        and any(name in node.value for name in RECORD_FILES)

### Call 13

Command:
    grep -n "RECORD_FILES\s*=" -A8 tests/test_modules.py; grep -n "RECORD_NAMES" tests/test_modules.py; sed -n 640,690p tests/test_modules.py
Exit: 0
Output:
        naming it on their own, so they and `status` read through one module object; retro too (169
        R10)."""
        for path in (BOARD_PY, CLOSING_PY, RETRO_PY):
            tree = _tree(path)
            assert not _loads_of(tree, "factory_records"), f"{path.name} loads the module"
            assert "factory_records" not in _named(tree), f"{path.name} names it bare"
            assert "factory_records" in _reached(tree, "sdlc"), f"{path.name} reads no record"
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

### Call 14

Command:
    grep -rn "MENDED\b" tests/*.py | head; grep -rn "def test_.*copies\|def test_.*pinned\|records.RENAMED\|\.RENAMED ==" tests/*.py | head
Exit: 0
Output:
    tests/test_autopilot.py:1855:RECOMMENDED = "keep it"
    tests/test_autopilot.py:1858:    f"- DECISION: [blocking] Keep a crashed draft, or drop it? Recommend {RECOMMENDED}.\n"
    tests/test_autopilot.py:1859:    f"  - OPTION: {RECOMMENDED} — nothing lost; the list holds a broken entry\n"
    tests/test_autopilot.py:1943:    assert f"{factory.DECIDED_AUTOPILOT}{RECOMMENDED}" in ledger, ledger
    tests/test_factory_loop.py:1916:    (folder / factory.MENDED).parent.mkdir(parents=True, exist_ok=True)
    tests/test_factory_loop.py:1917:    (folder / factory.MENDED).write_text("approver 1\n", encoding="utf-8")
    tests/test_modules.py:499:    "LEDGER_FILE", "BUILDER_SESSIONS", "SESSIONS", "ARCHIVE_RE", "MENDED", "KEPT_ANSWER",
    tests/test_train.py:886:    mended = _git(trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/{factory.MENDED.as_posix()}")
    tests/train_driver.py:178:                with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
    tests/train_driver.py:189:                with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
    tests/test_factory_agent.py:961:def test_write_spec_copies_the_draft_byte_for_byte(tmp_path, capsys) -> None:
    tests/test_factory_agent.py:1199:    assert factory.RENAMED == {
    tests/test_metrics.py:1285:def test_sdlcs_copies_of_the_factorys_patterns_match_its_own() -> None:
    tests/test_registry.py:178:def test_the_registry_copies_match(name: str) -> None:
    tests/test_board.py:493:def test_the_factory_parsing_is_a_pinned_copy() -> None:
    tests/test_board.py:507:def test_the_boards_opening_is_a_pinned_copy() -> None:
    tests/test_board.py:979:def test_the_step_record_is_a_pinned_copy() -> None:
    tests/test_board.py:2469:def test_the_landing_step_record_is_a_pinned_copy() -> None:
    tests/test_board.py:2554:def test_the_run_lock_name_is_a_pinned_copy() -> None:
    tests/test_board.py:3117:def test_the_land_record_readers_are_pinned_copies() -> None:

### Call 15

Command:
    sed -n 1280,1310p tests/test_metrics.py; sed -n 490,507p tests/test_board.py; grep -n "MENDED\|mended" tests/test_board.py tests/test_metrics.py | head
Exit: 0
Output:
    @pytest.mark.portable
    def test_the_factory_parsing_is_a_pinned_copy() -> None:
        names = ("VERDICT_RE", "DECISION_RE", "CHANGE_RE", "KEPT_RE", "DROPPED_RE", "LEDGER_RE")
        for name in names:
            assert getattr(sdlc.factory_records, name).pattern == getattr(factory, name).pattern, name
        assert (
            sdlc.factory_records.VERIFIED == factory.VERIFIED
            and sdlc.factory_records.COSTS == factory.COSTS
        )
        assert sdlc.factory_records.RECONSIDER == factory.RECONSIDER
        assert sdlc.factory_records.STOPPED == factory.STOPPED
        assert sdlc.factory_records.SETTLED == factory.SETTLED


    @pytest.mark.portable
    def test_the_boards_opening_is_a_pinned_copy() -> None:
    tests/test_board.py:1773:    ), "a card being mended"
    tests/test_board.py:3602:def test_a_card_being_mended_is_building_with_a_mending_step(repo) -> None:
    tests/test_board.py:3651:def test_status_lists_a_change_being_mended_under_building(repo, monkeypatch, capsys) -> None:

### Call 16

Command:
    grep -n "getattr(factory\|factory\.\w* ==" tests/test_modules.py | head; grep -n "^def test_\|^FACTORY\|^factory\|^sdlc =" tests/test_modules.py | head -50
Exit: 0
Output:
    669:def test_the_board_and_close_read_records_through_sdlc() -> None:
    684:def test_the_record_readers_live_in_factory_records() -> None:
    699:def test_no_factory_record_is_named_outside_its_reader() -> None:
    743:def test_no_seed_folder_is_named_outside_its_reader() -> None:
    781:def test_the_seed_reader_is_a_pinned_copy(tmp_path) -> None:
    825:def test_every_shared_name_is_the_factorys() -> None:
    866:def test_sub_lines_is_the_factorys(lines) -> None:
    874:def test_reconsider_section_is_the_factorys(text) -> None:
    910:def test_both_park_readers_read_a_record_alike(text) -> None:
    917:def test_park_records_read_back_what_the_factory_writes() -> None:
    928:def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    944:def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    958:def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:
    969:def test_spec_sessions_is_the_spec_writers_file() -> None:
    979:def test_look_seen_is_the_decide_skills_answer() -> None:
    999:def test_preview_cut_is_a_pinned_copy() -> None:
    1007:def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    1032:def test_the_exit_rule_is_one_rule() -> None:
    1064:def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
    1096:def test_agents_md_names_every_state_write_and_factory_read() -> None:

### Call 17

Command:
    sed -n 825,862p tests/test_modules.py; sed -n 310,332p tests/test_modules.py
Exit: 0
Output:
        test_the_named_code_lives_in_its_module(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES)
        left = VERDICTS_NAMES - _defined(_tree(FACTORY_PY))
        assert not left, f"factory.py no longer defines {sorted(left)}"
        taken = VERDICTS_NAMES & _defined(_tree(RUN_STATE_PY))
        assert not taken, f"run_state.py took {sorted(taken)}"


    def test_run_state_defines_no_constant() -> None:
        """171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, where
        `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
        one top-level assignment is its binding."""
        assigned = [
            ast.unparse(node)
            for node in _tree(RUN_STATE_PY).body
            if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
        ]
        assert assigned == ["factory = None"], assigned


    @pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)

### Call 18

Command:
    sed -n 990,1110p scripts/retro.py; grep -n "spurious\|def _autonomy_text" scripts/retro.py
Exit: 0
Output:
        """One group's figures: its `n`, then each `SPEC_FIGURES` share over the changes that recorded
        its field (its own `n`), and the median drift over those that recorded drift; null where that
        `n` is 0, never 0."""

        def known(field: str) -> list[int]:
            return [r[field] for r in rows if isinstance(r.get(field), int)]

        out: dict = {"n": len(rows)}
        for name, field in SPEC_FIGURES:
            values = known(field)
            out[name] = {"share": _share(sum(1 for v in values if v > 0), len(values)),
                         "n": len(values)}  # fmt: skip
        drift = known("drift")
        out["drift_median"] = {"median": statistics.median(drift) if drift else None, "n": len(drift)}
        return out

    1062:        "spurious_stops": {
    1213:    to divide by. Mends are `autonomy.spurious_stops`', never counted twice. `changes`, each
    2268:def _autonomy_text(autonomy: dict | None, metrics: dict | None) -> str:
    2275:    auto, stops, looks = a["auto_landed"], a["spurious_stops"], a["looks"]

### Call 19

Command:
    sed -n 2268,2330p scripts/retro.py; grep -n "spurious\|autonomy_text\|def test_retro_autonomy_counts_auto_landed_from_the_change_commit\|def test_autonomy" tests/test_retro.py | head -30
Exit: 0
Output:
                ],
                [
                    [
                        t,
                        r["n"],
                        r["usd"]["median"],
                        r["usd"]["total"],
                        r["minutes"]["median"],
                        r["minutes"]["total"],
                    ]
                    for t, r in sorted(cost["per_change"].items())
                ],
            )  # fmt: skip
    3252:def test_autonomy_counts_are_none_for_a_change_built_by_hand() -> None:
    3260:def test_autonomy_counts_every_escalation_current_and_archived() -> None:
    3290:def test_autonomy_counts_read_each_ledger_answer_by_its_mark() -> None:
    3304:def test_autonomy_counts_tell_a_landing_mend_from_a_build_mend() -> None:
    3510:def test_retro_autonomy_counts_auto_landed_from_the_change_commit(tmp_path: Path) -> None:
    3529:    assert out["spurious_stops"] == {
    4234:    or percentile null, never 0; no `mends`, which `autonomy.spurious_stops` counts."""

### Call 20

Command:
    sed -n 3230,3320p tests/test_retro.py; sed -n 3440,3560p tests/test_retro.py
Exit: 0
Output:
        landing's confirmation and the approver's settled calls sit beside it."""
        root = _repo(tmp_path)
        _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": LEDGER})
        kept = _autonomy(root)["kept_default"]
        assert kept == {"kept": 1, "changed": 1, "rate": 0.5, "n": 2, "confirmed": 1, "settled": 1}
        # Nit 2026-11-19-20: with confirmed and settled lines outnumbering the rest, the rate's
        # denominator is still kept and changed alone: 2 of 3, never 2 of 8 or 2 of 5.
        _factory(root, "002-draft-titles", {"decision.md": READY, "decisions.md": MORE_CONFIRMED})
        kept = _autonomy(root)["kept_default"]
        assert kept == {"kept": 2, "changed": 1, "rate": 0.67, "n": 3, "confirmed": 3, "settled": 2}


    MORE_CONFIRMED = """\
    # Decisions

    - [x] D1 (builder round 1, default): Page at 50? → decided: the assumed default, confirmed
    - [x] D2 (builder round 1, default): Keep 30 days? → decided: the assumed default, confirmed when landing
    - [x] D3 (builder round 1, default): Sort by date? → decided: the assumed default, confirmed when landing
    - [x] D4 (builder round 2, default): Badge? → settled by the approver: the spec's R3 says so
    """  # noqa: E501

### Call 21

Command:
    grep -n "gate.md\|Read tool\|cat " plugins/factory/agents/reviewer-behaviour.md; sed -n 270,310p tests/test_factory_depth.py; grep -n "def test_the_behaviour_brief_cites_only_what_ran_in_a_shell" -A25 tests/*.py | head -40
Exit: 0
Output:
        _build_report(root, 2)
        assert _verdicts(root, capsys)["next"] == "review"


    def test_the_behaviour_check_owes_evidence_too(tmp_path, capsys) -> None:
    tests/test_evidence_record.py:955:def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
    tests/test_evidence_record.py-956-    """278: the behaviour check's brief says, where it asks for `## Evidence` and where it names
    tests/test_evidence_record.py-957-    the gate record, that a file read with the Read tool is no command: it is named in prose,
    tests/test_evidence_record.py-958-    never cited as a `$ ` line."""
    tests/test_evidence_record.py-959-    text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
    tests/test_evidence_record.py-960-    said = "cite only a command you ran in a shell"
    tests/test_evidence_record.py-961-    assert said in text, said
    tests/test_evidence_record.py-962-    assert (
    tests/test_evidence_record.py-963-        "A file you read with the Read tool is no command: name it in prose, never as a `$ ` line"
    tests/test_evidence_record.py-964-        in text
    tests/test_evidence_record.py-965-    )
    tests/test_evidence_record.py-966-    gate, evidence = text.index("## What you're given"), text.index("End with `## Evidence`")
    tests/test_evidence_record.py-967-    assert text.count("Read tool is no command") == 2, "said at the gate record and at Evidence"
    tests/test_evidence_record.py-968-    assert text.index("Read tool is no command") < text.index("## What to run"), gate
    tests/test_evidence_record.py-969-    assert text.rindex("Read tool is no command") > evidence

### Call 22

Command:
    sed -n 20,35p plugins/factory/agents/reviewer-behaviour.md; grep -n "spurious\|runs/mended" docs/REFERENCE.md docs/RETRO-SCORECARD.md | head; ls tests/test_factory_agent.py && grep -n "def _claude\|monkeypatch.setattr(factory, \"_claude\"\|def test_.*mend" tests/test_factory_agent.py | head -30
Exit: 0
Output:
    tests/test_factory_agent.py
    540:def test_a_reviewer_s_disagreeing_verdicts_are_mended_by_the_same_reviewer(
    580:def test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver(
    612:def test_a_verifier_s_unread_answers_are_mended_once(tmp_path, capsys, claude, monkeypatch):
    640:def test_a_build_mend_is_refused_when_verdicts_names_none(tmp_path, capsys, claude) -> None:
    662:def test_the_builder_s_evidence_is_mended_once_a_round(tmp_path, capsys, monkeypatch):
    688:def test_a_mend_records_its_step_before_its_session_runs(tmp_path, capsys, monkeypatch):
    706:    monkeypatch.setattr(factory, "_claude", session)
    722:def test_a_failed_mend_puts_the_step_record_back(tmp_path, capsys, monkeypatch):
    732:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    1185:def test_an_old_verifier_mend_counts_for_its_round(tmp_path, capsys) -> None:
    1241:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered it."], None, None))
    1399:def test_a_spent_mend_names_reask_not_rerun(tmp_path, capsys, case) -> None:
    1421:def test_a_mixed_stop_mends_first_then_reasks(tmp_path, capsys) -> None:
    1440:def test_a_spent_mend_beside_another_cause_stays_rerun(tmp_path, capsys) -> None:
    1460:def test_mend_and_reask_lines_are_counted_apart(tmp_path) -> None:
    1486:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    1497:    monkeypatch.setattr(factory, "_claude", session)
    1526:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: calls.append(argv) or (0, ["x"]))
    1589:    monkeypatch.setattr(factory, "_claude", session)

### Call 23

Command:
    sed -n 1,120p tests/test_factory_agent.py | grep -n "^def \|^from\|^import\|fixture\|^[A-Z]" ; sed -n 600,740p tests/test_factory_agent.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_failed_mend_puts_the_step_record_back(tmp_path, capsys, monkeypatch):
        """233: a mend whose session fails files nothing and leaves `runs/step.md` as the last
        reading wrote it, so no card says `mending` while no session runs."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _report(root, 1, "Built it. The gate passed.\n")
        (folder / "runs").mkdir()
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        text = factory.step_text({"next": "stop", "round": None, "limit": 3}, "2020-01-01T00:00:00Z")
        (folder / factory.STEP).write_text(text, encoding="utf-8")
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
        assert code == 1 and out["problem"] == "the session failed"
        assert (folder / factory.STEP).read_text(encoding="utf-8") == text
        (folder / factory.STEP).unlink()
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
        assert code == 1 and not (folder / factory.STEP).exists()

### Call 24

Command:
    sed -n 1380,1600p tests/test_factory_agent.py; grep -n "behaviour land-1" tests/test_land.py
Exit: 0
Output:
        def session(argv, cwd):
            seen.append(argv[argv.index("-p") + 1])
            return 0, [reply + EVIDENCE], None, None, said_calls(reply + EVIDENCE)

        monkeypatch.setattr(factory, "_claude", session)
        return seen


    def _kept(root: Path, n: int) -> None:
        """Round `n` reviewed, one change asked for and kept: the next step is a rework."""
        _round(root, n, code="CHANGES")
        _verified(root, n, kept=[f"code: code fix {n}"])


    @pytest.mark.portable
    def test_a_direction_written_mid_run_is_in_the_next_builder_prompt(tmp_path, capsys, monkeypatch):
    3107:    assert (folder / "runs" / "mended").read_text(encoding="utf-8") == "behaviour land-1\n"
    3178:        f.write("behaviour land-1\n")
    3194:    assert mended.read_text(encoding="utf-8").splitlines()[-1] == "behaviour land-1 reask"

### Call 25

Command:
    sed -n 3060,3200p tests/test_land.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 1 and "autopilot never asks one" in out["refusals"][0] and not calls
        monkeypatch.setattr(factory, "autopilot_running", lambda r: False)
        sessions = folder / "runs" / "reviewer-behaviour.sessions"
        before = sessions.read_text(encoding="utf-8") if sessions.is_file() else None
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/behaviour.md"), out
        [argv] = calls
        assert "--session-id" in argv and "--resume" not in argv
        assert "Review landing round 1" in argv[argv.index("-p") + 1]
        step = factory.read_land_step((folder / factory.LAND_STEP).read_text(encoding="utf-8"))
        assert step["step"] == "mend", step
        assert mended.read_text(encoding="utf-8").splitlines()[-1] == "behaviour land-1 reask"
        assert (sessions.read_text(encoding="utf-8") if sessions.is_file() else None) == before
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
        assert "/sdlc:ship 001" in out["problems"][-1], out["problems"]
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 1 and "not a reask for behaviour" in out["refusals"][0] and len(calls) == 1

### Call 26

Command:
    grep -n "def _land_gate_state" -A30 plugins/factory/scripts/landing.py | head -45; grep -n "def _accept_state" -A15 plugins/factory/scripts/landing.py | head -20
Exit: 0
Output:
    181-
    182-def land_mended(folder: Path, n: int) -> set[str]:
    183-    """The roles `agent` has mended in landing round `n`, from the `<role> land-<n>` lines of
    184-    `runs/mended`: a landing round's allowance, apart from every build round's (`mended()`)."""
    1264:def _accept_state(root: Path, folder: Path, settled: bool = False) -> str | None:
    1265-    """The latest accept attempt's verdict when it ran on the build as it stands, else None.
    1266-    `settled` reads a landing round already reviewed, as `_land_gate_state()` does: its verdict
    1267-    stands whatever `HEAD` is now, which the landing's own record and later rebases move."""
    1268-    record = factory.read_gate_file(factory.accept_path(folder)) or {"attempts": []}
    1269-    last = record["attempts"][-1] if record["attempts"] else None
    1270-    ran_on = last and (settled or last["build"] == factory.accept_build(root, folder))
    1271-    return last["verdict"] if ran_on else None
    1272-
    1273-
    1274-def _note_says(folder: Path, line_re: re.Pattern) -> bool:
    1275-    """Whether `findings.md`'s note, before its first finding, holds a line `line_re` reads."""
    1276-    path = folder / "findings.md"
    1277-    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    1278-        if line.startswith("## "):
    1279-            break

### Call 27

Command:
    sed -n 1096,1140p tests/test_modules.py; grep -n "^import\|^from" scripts/factory_records.py; grep -n "Spurious stops\|spurious" tests/*.py | grep -v "^tests/test_retro.py:35" | head; grep -nw "NO_EXIT\|NEVER_RAN\|PART_RUN\|RED_RUN\|NO_RECORD" plugins/factory/scripts/*.py | head
Exit: 0
Output:
                     "AUTOPILOT_RUN_LOCK", ".sdlc/reports/autopilot/"):  # fmt: skip
            assert name in agents, name
        updates = agents[agents.index("**Updates:") :]
        updates = " ".join(updates[: updates.index("\n\n")].split())
        assert "SHIP_MARKER" in updates and "three writes made with no WAIT" in updates
        # 251 R17: the marker also holds ship's review rounds, and a deep diff's blobs are said.
        assert "review rounds" in updates and "hash-object -w" in updates
        reads = agents[agents.index("**The factory:") :]
        reads = reads[: reads.index("\n\n")]
        assert "AUTOPILOT_STATE" in reads and "AUTOPILOT_RUN_LOCK" in reads
    34:from __future__ import annotations
    36:import getpass
    37:import hashlib
    38:import json
    39:import re
    40:import tempfile
    41:import time
    42:from datetime import UTC, datetime, timedelta
    43:from pathlib import Path
    tests/test_retro.py:4234:    or percentile null, never 0; no `mends`, which `autonomy.spurious_stops` counts."""

### Call 28

Command:
    grep -n "^def \|^[A-Z_]* = " tests/factory_helpers.py | head -80; sed -n 18,45p tests/test_factory_agent.py
Exit: 0
Output:
        _build_report,
        _change,
        _escalated,
        _files,
        _from_main,
        _git,
        _on_main,
        _report,
        _restart,
        _review,
        _round,
        _run,
        _verdicts,
        _verified,
        factory,
        said_calls,
        sdlc,
    )

    # ---------------------------------------------------------------- the supervisor

### Call 29

Command:
    sed -n 99,165p tests/factory_helpers.py; sed -n 200,215p tests/factory_helpers.py; grep -n "def unrecorded\|UNRECORDED\s*=" -A12 plugins/factory/scripts/factory.py | head -30; grep -n "def uncarried_text\|def unreasoned" -A12 plugins/factory/scripts/run_state.py | head -30
Exit: 0
Output:
    79-) -> list[tuple[str, str]]:
    80-    """The open defaults a READY decision may not carry to the landing, each (id, why): one the
    81-    approver gave no `- CONFIRM:` line alone (none at all, a SETTLED one the ledger never ticked,
    82-    an ESCALATED one, or both), and every CONFIRMed one when `factory.no_confirm_why()` bars it
    83-    (a sensitive path the diff touches, an issue the change closes). [] for any other decision,
    84-    which carries nothing."""
    --
    111:def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    112-    """`[factory.NO_REASON]` when the decision is ESCALATE and gives no reason the script reads
    113-    (246 R12): no open blocking or default line in the ledger, no escalated default
    114-    (`approver_weighing()`), no `gate` or `look` reason (`escalation_reasons()`), and no
    115-    `RECONSIDER` section; else []."""
    116-    if decision != "ESCALATE":
    117-        return []
    118-    if any(d["open"] and d["kind"] in ("blocking", "default") for d in ledger):
    119-        return []
    120-    if factory.approver_weighing(folder)[1] or factory.escalation_reasons(folder):
    121-        return []
    122-    lines = (folder / "decision.md").read_text(encoding="utf-8").splitlines()
    123-    return [] if factory.RECONSIDER in [line.strip() for line in lines] else [factory.NO_REASON]

### Call 30

Command:
    grep -n "^RUNS_THE_CHANGE\|^EVIDENCE_ROLES\|^EVIDENCE = \|^def _command_key\|^NEGATED" -A3 plugins/factory/scripts/factory.py; grep -n "run_state" tests/factory_helpers.py | head -3; grep -n "_part_run\b" -A3 plugins/factory/scripts/factory.py | head; grep -n "def _part_exit" -B2 -A30 plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    2416-        return None
    2417-    while i + 1 < len(parts) and seps[i + 1] == "|":
    2418-        i += 1
    2419-    after = [sep for sep in seps[i + 1 :] if sep != "|"]
    2420-    if not after and seps[first] in ("", ";"):
    2421-        return exit
    2422-    if exit == 0 and seps[first] in ("", ";", "&&") and all(sep == "&&" for sep in after):
    2423-        return 0
    2424-    return None
    2425-
    2426-
    2427-def _part_run(calls: list[dict], key: str) -> tuple[dict, int | None, bool] | None:
    2428-    """The last call one of whose parts (`command_parts()`, an echoed exit dropped first) has
    2429-    `key`, with or without a `2>&1` that only merges its output, and whose exit tells that part's
    2430-    (`_part_exit()`), else the last such call at all (263): `(call, known, piped)`, `known` the
    2431-    part's own exit as the call tells it, None when it doesn't or the call has none, `piped` when
    2432-    the part is a pipeline's earlier stage with no pipefail (`_piped()`). None when no call has
    2433-    such a part."""
    2434-    untelling = None
    2435-    for call in reversed(calls):

### Call 31

Command:
    grep -n "^run_state\|^landing\|run_state = \|^    run_state" plugins/factory/scripts/factory.py | head; grep -rn "factory.run_state\." tests/*.py | head -3
Exit: 0
Output:
    9730:landing = _load_landing()
    9746:run_state = _load_run_state()
    tests/test_factory_depth.py:755:    assert factory.run_state.cheap_nits(_verdicts(root, capsys)["rounds"][-1]), "a cheap nit"
    tests/test_factory_gate.py:89:    assert [a["verdict"] for a in factory.run_state.read_gate(folder, 1)["attempts"]] == [
    tests/test_factory_gate.py:136:        (a["verdict"], a["exit"]) for a in factory.run_state.read_gate(folder, 1)["attempts"]

### Call 32

Command:
    cat >> tests/test_factory_agent.py <<'EOF'


    # ---------------------------------------------------------------- a mend's cause (290)


    def _cited(folder: Path, rel: str, cited: str, calls: list[dict]) -> Path:
        """The reply at `rel` citing `cited` under `## Evidence`, with a vouched record of `calls`."""
        reply = folder / rel
        reply.parent.mkdir(parents=True, exist_ok=True)
        text = "VERDICT: PASS\n\nIt ran.\n" if rel.startswith("reviews/") else "Built it.\n"
        reply.write_text(f"{text}\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
        factory.write_evidence_record(folder.parents[2], folder, reply, "s-test", "build", calls)
        return reply


    def _call(command: str, exit: int | None = 0) -> dict:
        return {"command": command, "exit": exit, "why": None if exit is not None else "backgrounded",
                "output": ""}  # fmt: skip


    def _stop(folder: Path, cause: str) -> tuple[str, list[str]]:
        """The role and the problems a stop of `cause` is, each made by the function that makes it."""
        root = folder.parents[2]
        report, check = "build/round-1.md", "reviews/round-1/behaviour.md"

        def judged(rel: str, role: str) -> list[str]:
            return factory.evidence_problems(root, folder, folder / rel, role)

        if cause == "no-evidence":
            reply = _cited(folder, report, "true", [])
            reply.write_text("Built it.\n", encoding="utf-8")
            return "builder", judged(report, "builder")
        if cause == "no-record":
            (folder / "build").mkdir(parents=True, exist_ok=True)
            (folder / report).write_text("Built it.\n" + EVIDENCE, encoding="utf-8")
            return "builder", judged(report, "builder")
        if cause == "read-cited":
            # R4: the gate record read with Read, then cited as the brief once asked (2026-12-07-5).
            gate = f"cat .sdlc/work/{NAME}/build/round-1.gate.md"
            _cited(folder, check, gate, [_call("uv run pytest -q tests/test_a.py")])
            return "behaviour", judged(check, "behaviour")
        if cause == "never-run":
            _cited(folder, report, "uv run pytest -q tests/test_a.py", [_call("./check.sh")])
            return "builder", judged(report, "builder")
        if cause == "no-exit":
            _cited(folder, report, "./check.sh", [_call("./check.sh", None)])
            return "builder", judged(report, "builder")
        if cause == "red-run":
            _cited(folder, report, "./check.sh", [_call("./check.sh", 1)])
            return "builder", judged(report, "builder")
        if cause == "part-run":
            _cited(folder, report, "./check.sh", [_call("./check.sh | tail -3")])
            return "builder", judged(report, "builder")
        if cause == "verdict-lines":
            return "code", [factory._no_verdict(1, "code")]
        if cause == "decision-lines":
            (folder / "decision.md").write_text("So:\n\nDECISION: ESCALATE\nDECISION: READY\n", "utf-8")
            return "approver", [factory.read_decision(folder)[1]]
        if cause == "uncarried-default":
            return "approver", [factory.run_state.uncarried_text("D1", "no CONFIRM line names it")]
        if cause == "no-reason":
            (folder / "decision.md").write_text("DECISION: ESCALATE\n\nIt's hard.\n", "utf-8")
            return "approver", factory.run_state.unreasoned(folder, [], "ESCALATE")
        assert cause == "arbiter-answers", cause
        path = folder / "reviews" / "round-1" / "verified.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("- **KEPT:** code: C1: code fix 1\n", encoding="utf-8")
        reviews = {"code": {"verdict": "CHANGES", "changes": ["code fix 1"]}}
        return "arbiter", factory.read_verified(path, 1, reviews)[1]


    @pytest.mark.portable
    @pytest.mark.parametrize("cause", [c for c in factory.MEND_CAUSE_NAMES if c != "other"])
    def test_each_mend_cause_comes_from_its_own_stop(tmp_path, cause) -> None:
        """290 R3, R4: each problem a mend answers, made by the real function that makes it, is named
        by its own cause; a citation of a file read with Read is `read-cited`, never `never-run`."""
        folder = _change(tmp_path) / ".sdlc" / "work" / NAME
        role, problems = _stop(folder, cause)
        assert problems and all(problems), (cause, problems)
        assert factory.mend_causes(role, problems) == [cause], problems


    @pytest.mark.portable
    def test_a_mend_cause_of_no_known_shape_is_other() -> None:
        """290 R3: a problem of no known shape is `other`, and so is a mend no problem names; the
        causes come once each, in `MEND_CAUSE_NAMES` order."""
        assert factory.mend_causes("builder", ["build/round-1.md: something new"]) == ["other"]
        assert factory.mend_causes("builder", []) == ["other"]
        assert factory.mend_causes("arbiter", []) == ["other"]
        exit_ = "build/round-1.md: `a`: its last run has no exit (x)"
        never = "build/round-1.md: `b`: the session never ran it"
        assert factory.mend_causes("builder", [exit_, never, exit_]) == ["never-run", "no-exit"]
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "mend_cause" 2>&1 | tail -5
Exit: 0
Output:
    E   AttributeError: module 'factory_under_test' has no attribute 'MEND_CAUSE_NAMES'
    =========================== short test summary info ============================
    ERROR tests/test_factory_agent.py - AttributeError: module 'factory_under_tes...
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.70s

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)

    rep('''def _flipped(exit: int, flip: bool) -> str | None:
        """What's wrong with a run that exited `exit`, `flip` when its citation expects non-zero
        (`_expected_run()`): None when it did what was expected."""
        if flip:
            return None if exit else "its last run exited 0, where `!` expects a non-zero exit"
        return f"its last run exited {exit}" if exit else None
    ''', '''def _flipped(exit: int, flip: bool) -> str | None:
        """What's wrong with a run that exited `exit`, `flip` when its citation expects non-zero
        (`_expected_run()`): None when it did what was expected."""
        if flip:
            return None if exit else f"{CITED_RED_RUN} 0, where `!` expects a non-zero exit"
        return f"{CITED_RED_RUN} {exit}" if exit else None


    # The words each evidence problem is said in (`evidence_problems()`), which `mend_causes()` reads
    # back as its cause (290): each wording lives here once.
    EVIDENCE_NO_SECTION = f"has no `{EVIDENCE}` section"
    EVIDENCE_CITES_NOTHING = f"`{EVIDENCE}` cites no command"
    EVIDENCE_NO_RECORD = "evidence record"
    CITED_NEVER_RAN = "the session never ran it"
    CITED_NO_EXIT = "its last run has no exit"
    CITED_PART_RUN = "it ran only as part of"
    CITED_RED_RUN = "its last run exited"
    ''')
    rep('''        return [f"{where}: its session's evidence record wasn't written ({why}): {unchecked}"]
        named = f", {record.relative_to(folder).as_posix()}" if record else ""
        if record is None or not record.is_file():
            return [f"{where}: it has no evidence record{named}: {unchecked}"]
        if not vouched(root, folder, record):
            return [f"{where}: its evidence record{named}, isn't one the script wrote: {unchecked}"]''',
    '''        return [f"{where}: its session's {EVIDENCE_NO_RECORD} wasn't written ({why}): {unchecked}"]
        named = f", {record.relative_to(folder).as_posix()}" if record else ""
        if record is None or not record.is_file():
            return [f"{where}: it has no {EVIDENCE_NO_RECORD}{named}: {unchecked}"]
        if not vouched(root, folder, record):
            return [f"{where}: its {EVIDENCE_NO_RECORD}{named}, isn't one the script wrote: {unchecked}"]''')
    rep('''        return [f"{where} has no `{EVIDENCE}` section: each command your claims rest on, as "
                    "`$ <command>`"]  # fmt: skip''', '''        return [f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
                    "`$ <command>`"]  # fmt: skip''')
    rep('''problems.append(f"{where}: `{shown}`: its last run has no exit ({call['why']})")''',
        '''problems.append(f"{where}: `{shown}`: {CITED_NO_EXIT} ({call['why']})")''', 2)
    rep('''problems.append(f"{where}: `{shown}`: it ran only as part of `{whole}`, whose "''',
        '''problems.append(f"{where}: `{shown}`: {CITED_PART_RUN} `{whole}`, whose "''', 2)
    rep('''problems.append(f"{where}: `{shown}`: the session never ran it{ran}{read}")''',
        '''problems.append(f"{where}: `{shown}`: {CITED_NEVER_RAN}{ran}{read}")''')
    rep('''problems.append(f"{where}'s `{EVIDENCE}` cites no command (`$ <command>`)")''',
        '''problems.append(f"{where}'s {EVIDENCE_CITES_NOTHING} (`$ <command>`)")''')

    rep('''MENDED = Path("runs") / "mended"
    REASK = "reask"
    ''', '''MENDED = Path("runs") / "mended"
    REASK = "reask"
    # Each mend's and reask's cause (290), its `runs/mended` line then the causes, `,`-joined in
    # `MEND_CAUSE_NAMES` order: `builder 2 never-run,no-exit`. Written by `agent` alone, just before
    # its `runs/mended` line, and read only by the retrospective (`factory_records.py`'s copy): no
    # step of the run reads it. `mend_causes()` names each cause from the stop's problems.
    MEND_CAUSES = Path("runs") / "mend-causes"
    MEND_CAUSE_NAMES = (
        "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
        "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers", "other",
    )  # fmt: skip
    ''')
    p.write_text(s)
    EOF
    grep -n "^def evidence_mend" plugins/factory/scripts/factory.py
Exit: 0
Output:
    6995:def evidence_mend(problems: list[str], where: str) -> str:

### Call 34

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "mend_cause" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .............                                                            [100%]
    13 passed, 136 deselected in 1.18s

### Call 35

Command:
    cat >> tests/test_factory_agent.py <<'EOF'


    @pytest.mark.portable
    def test_a_mend_records_its_cause_beside_its_line(tmp_path, capsys, monkeypatch) -> None:
        """290 R1, R2: a mend and a reask each append their `runs/mended` line and, just before it,
        that line with the stop's causes to `runs/mend-causes`; `runs/mended` holds no cause, and a
        failed session writes neither."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _report(root, 1, "Built it. The gate passed.\n")
        (folder / "runs").mkdir()
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        causes, mended = folder / factory.MEND_CAUSES, folder / factory.MENDED
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
        assert code == 1 and not causes.exists() and not mended.exists(), out
        # The mended reply cites a command its session never ran: the reask's cause, not the mend's.
        again = "Built it.\n\n## Evidence\n\n$ ./check.sh\n"
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [again], None, None, []))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
        assert code == 0, out
        assert causes.read_text(encoding="utf-8") == "builder 1 no-record\n"
        assert mended.read_text(encoding="utf-8") == "builder 1\n"
        assert _verdicts(root, capsys)["way"] == "reask"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)
        assert code == 0, out
        assert causes.read_text(encoding="utf-8").splitlines() == [
            "builder 1 no-record", "builder 1 reask never-run"
        ]  # fmt: skip
        assert mended.read_text(encoding="utf-8") == "builder 1\nbuilder 1 reask\n"
        assert not set(factory.MEND_CAUSE_NAMES) & set(mended.read_text(encoding="utf-8").split())


    @pytest.mark.portable
    def test_mend_causes_decide_nothing(tmp_path, capsys) -> None:
        """290 R10: `runs/mend-causes`, garbled or not, changes no reading of the run, and only
        `agent`'s writer names it."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _report(root, 1, "Built it. The gate passed.\n")
        (folder / "runs").mkdir()
        (folder / factory.MENDED).write_text("code 1\n", encoding="utf-8")
        before = (_verdicts(root, capsys), factory.mended(folder), factory.reasked(folder))
        assert before[0]["way"] == "mend", before[0]
        (folder / factory.MEND_CAUSES).write_text("builder 1\nbuilder 1 reask x\n\0 ,,\n", "utf-8")
        after = (_verdicts(root, capsys), factory.mended(folder), factory.reasked(folder))
        assert after == before
        named = re.compile(r"\bMEND_CAUSES\b")
        source = FACTORY_PY.read_text(encoding="utf-8")
        assert len(named.findall(source)) == 2, "its definition and agent's writer"
        writer = source[source.index("def cmd_agent(") :]
        assert named.search(writer[: writer.index("\ndef ")]), "the writer is agent's"
        for path in FACTORY_PY.parent.glob("*.py"):
            if path != FACTORY_PY:
                assert not named.search(path.read_text(encoding="utf-8")), path.name
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "records_its_cause or decide_nothing" 2>&1 | tail -8
Exit: 0
Output:
    E        +  where None = <built-in method search of re.Pattern object at 0x10a42e3e0>('def cmd_agent(\n    root: Path,\n    ident: str,\n    task: str,\n    role: str | None,\n    decided: str | None,\n  ...n in decisions.md (R1), for spec"
    E        +    where <built-in method search of re.Pattern object at 0x10a42e3e0> = re.compile('\\bMEND_CAUSES\\b').search

    tests/test_factory_agent.py:1857: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_a_mend_records_its_cause_beside_its_line
    FAILED tests/test_factory_agent.py::test_mend_causes_decide_nothing - Asserti...
    2 failed, 149 deselected in 1.05s

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep("""    order. Pure: `agent` records it in `MEND_CAUSES`, and nothing in the run reads it back.\"\"\"""",
        """    order. Pure: `agent` records it in `runs/mend-causes`, which nothing in the run reads.\"\"\"""")
    rep('''def evidence_mend(problems: list[str], where: str) -> str:''',
    '''def mend_problems(
        root: Path, folder: Path, cfg: dict, state: dict, task: str, target: Path
    ) -> list[str]:
        """The problems a mend or reask of the reply at `target` answers: those of the verdict state
        its prompt is built from (`state`, the build loop's; `land_verdict()`'s for a landing) that
        start with its path, the rule `evidence_mend()` keeps (290 R3)."""
        if task in LAND_TASKS:
            state = landing.land_verdict(root, folder, cfg, land_round(folder))
        where = target.relative_to(folder).as_posix()
        return [p for p in state["problems"] if p.startswith(where)]


    def evidence_mend(problems: list[str], where: str) -> str:''')
    rep('''    prompt, target, append = planned
        # Under autopilot alone,''', '''    prompt, target, append = planned
        # A mend's causes are the stop it answers, read before its session changes the reply (290).
        mending = task in ("mend", "land-mend", REASK, "land-reask")
        if mending:
            causes = mend_causes(role, mend_problems(root, folder, cfg, state, task, target))
        # Under autopilot alone,''')
    rep('''    if task in ("mend", "land-mend", REASK, "land-reask"):
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / MENDED).open("a", encoding="utf-8", newline="\\n") as f:
                f.write(f"{role} {rnd}{kind}\\n")''', '''    if mending:
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / MEND_CAUSES).open("a", encoding="utf-8", newline="\\n") as f:
                f.write(f"{role} {rnd}{kind} {','.join(causes)}\\n")
            with (folder / MENDED).open("a", encoding="utf-8", newline="\\n") as f:
                f.write(f"{role} {rnd}{kind}\\n")''')
    p.write_text(s)
    EOF
    grep -n "^LAND_TASKS" plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_factory_agent.py -k "records_its_cause or decide_nothing or mend_cause" 2>&1 | tail -8
Exit: 0
Output:
    5969:LAND_TASKS = (
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............                                                          [100%]
    15 passed, 136 deselected in 18.09s

### Call 37

Command:
    sed -n 5969,5974p plugins/factory/scripts/factory.py; grep -n "^NO_EXIT\|^PASSED\|^def _replies\|^def _landing\|^def _folder" -A12 tests/test_land.py | head -70
Exit: 0
Output:
    2969-    tree = _ready(root, "mended", "mended's one")
    2970-    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    2971-    _git(root, "add", "elsewhere.txt")
    2972-    _git(root, "commit", "-q", "-m", "main moves on")
    2973-    out = _stack(root, tree, capsys)
    2974-    assert (out["state"], out["round"]) == ("stacked", 1), out
    --
    2978:def _replies(
    2979-    monkeypatch, reply: str, figures: dict | None = None, ran: str | None = None
    2980-) -> list[list[str]]:
    2981-    """A stand-in for `claude -p` that replies `reply`, reporting `figures`, its session's stream
    2982-    the calls `ran` says it ran (`reply`'s own when None, `said_calls()`); the argv of each call,
    2983-    in order."""
    2984-    calls: list[list[str]] = []
    2985-
    2986-    def fake(argv: list[str], cwd: Path):
    2987-        calls.append(argv)
    2988-        return 0, [reply], None, figures, said_calls(reply if ran is None else ran)
    2989-
    2990-    monkeypatch.setattr(factory, "_claude", fake)

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    anchor = "@needs_uv\ndef test_a_landing_mend_is_once_a_role_a_round("
    assert s.count(anchor) == 1
    new = '''@needs_uv
    def test_a_landing_mend_records_its_cause_beside_its_line(tmp_path, capsys, monkeypatch) -> None:
        """290 R1, R2: a landing mend and a landing reask each write `runs/mend-causes`'s line, the
        `runs/mended` line it explains and the stop's causes, read from the landing's own verdict
        before the session runs; `runs/mended` keeps its shape."""
        root, tree = _landing(tmp_path, capsys)
        folder = _folder(tree)
        (folder / "reviews" / "land-1" / "behaviour.md").write_text(NO_EXIT, encoding="utf-8")
        # The session runs nothing its reply cites: the mend answers a missing record, the reask a
        # citation never run.
        _replies(monkeypatch, NO_EXIT, ran="")
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
        assert code == 0, out
        causes, mended = folder / factory.MEND_CAUSES, folder / factory.MENDED
        assert causes.read_text(encoding="utf-8") == "behaviour land-1 no-record\\n"
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "reask", out
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 0, out
        assert causes.read_text(encoding="utf-8").splitlines() == [
            "behaviour land-1 no-record", "behaviour land-1 reask never-run"
        ]  # fmt: skip
        assert mended.read_text(encoding="utf-8") == "behaviour land-1\\nbehaviour land-1 reask\\n"


    '''
    s = s.replace(anchor, new + anchor)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "records_its_cause or landing_mend_writes or reasks_once" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 131 deselected in 8.86s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_land.py -k "records_its_cause" 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_landing_mend_records_its_cause_beside_its_line
    1 failed, 133 deselected in 2.27s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_land.py -k "records_its_cause" 2>&1 | tail -2; git diff --stat
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 133 deselected in 2.85s
     plugins/factory/scripts/factory.py |  89 ++++++++++++++++++----
     tests/test_factory_agent.py        | 147 +++++++++++++++++++++++++++++++++++++
     tests/test_land.py                 |  25 +++++++
     3 files changed, 248 insertions(+), 13 deletions(-)

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    anchor = "\n\n# ---------------------------------------------------------------- where specs fail (240)"
    assert s.count(anchor) == 1
    new = '''


    def test_autonomy_counts_read_each_mend_cause() -> None:
        """290 R5: each build and landing mend counts under every cause its `runs/mend-causes` line
        names, `unknown` with none (a record from before), `other` for a token no cause is; a cause
        line no mend line has, and a reask's, count nothing; `roles` counts the mends by role, a
        renamed one as its name now."""
        fr = sdlc.factory_records
        before = {"decision.md": READY, "runs/mended": "builder 1\\nverifier 1\\ncode land-1\\n"}
        counts = fr.autonomy_counts(*_run(before))
        assert counts["causes"] == {"unknown": 3}, counts
        assert counts["roles"] == {"builder": 1, "arbiter": 1, "code": 1}, counts
        mixed = {
            "decision.md": READY,
            "runs/mended": "builder 1\\nbuilder 1 reask\\nbehaviour land-1\\napprover 2\\n",
            "runs/mend-causes": "builder 1 never-run,no-exit\\nbuilder 1 reask red-run\\n"
            "behaviour land-1 read-cited\\ncode 3 no-record\\napprover 2 made-up,also-made-up\\n",
        }
        counts = fr.autonomy_counts(*_run(mixed))
        assert counts["mends"] == {"build": 2, "landing": 1}
        assert counts["causes"] == {"never-run": 1, "no-exit": 1, "read-cited": 1, "other": 1}
        assert counts["roles"] == {"builder": 1, "behaviour": 1, "approver": 1}
        plain = fr.autonomy_counts(*_run({"decision.md": READY}))
        assert (plain["causes"], plain["roles"]) == ({}, {})
        assert fr.MEND_CAUSES.as_posix() == "runs/mend-causes" and "unknown" not in fr.MEND_CAUSE_NAMES'''
    s = s.replace(anchor, new + anchor)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "read_each_mend_cause" 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_autonomy_counts_read_each_mend_cause - KeyEr...
    1 failed, 295 deselected in 0.34s

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''MENDED = Path("runs") / "mended"
    ''', '''MENDED = Path("runs") / "mended"
    # Each mend's cause (290): its `MENDED` line, a space, then its causes `,`-joined.
    MEND_CAUSES = Path("runs") / "mend-causes"
    MEND_CAUSE_NAMES = (
        "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
        "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers", "other",
    )  # fmt: skip
    ''')
    rep('''    by its mark, and the mends (`MENDED`), a build's apart from a landing's. A decision file whose
        answer `opening()` can't read is listed in `unread` and never counted. None for a change built
        by hand (no `decision.md`). Never raises."""''', '''    by its mark, and the mends (`MENDED`), a build's apart from a landing's; and those mends by
        `causes`, each under every cause its `MEND_CAUSES` line names (`unknown` with none, as a record
        from before has, `other` for a token no cause is), and by `roles` (`RENAMED` applied). A
        reask counts in neither. A decision file whose answer `opening()` can't read is listed in
        `unread` and never counted. None for a change built by hand (no `decision.md`). Never
        raises."""''')
    rep('''    mends = {"build": 0, "landing": 0}
        for line in (show(MENDED.as_posix()) or "").splitlines():
            if re.fullmatch(r"\\S+ \\d+", line):
                mends["build"] += 1
            elif re.fullmatch(r"\\S+ land-\\d+", line):
                mends["landing"] += 1
        return {
            "escalations": escalations, "unread": unread, "blocking": blocking,
            "defaults": defaults, "looks": looks, "mends": mends,
        }  # fmt: skip''', '''    mends = {"build": 0, "landing": 0}
        said = {}
        for line in (show(MEND_CAUSES.as_posix()) or "").splitlines():
            head, _, names = line.rpartition(" ")
            said[head] = names.split(",")
        causes: dict[str, int] = {}
        roles: dict[str, int] = {}
        for line in (show(MENDED.as_posix()) or "").splitlines():
            if re.fullmatch(r"\\S+ \\d+", line):
                mends["build"] += 1
            elif re.fullmatch(r"\\S+ land-\\d+", line):
                mends["landing"] += 1
            else:
                continue
            role = line.split(" ", 1)[0]
            roles[RENAMED.get(role, role)] = roles.get(RENAMED.get(role, role), 0) + 1
            named = said.get(line, ["unknown"])
            for cause in dict.fromkeys(
                c if c in MEND_CAUSE_NAMES or c == "unknown" and c is named[0] else "other"
                for c in named
            ):
                causes[cause] = causes.get(cause, 0) + 1
        return {
            "escalations": escalations, "unread": unread, "blocking": blocking,
            "defaults": defaults, "looks": looks, "mends": mends, "causes": causes, "roles": roles,
        }  # fmt: skip''')
    p.write_text(s)
    EOF
    grep -n "^RENAMED" scripts/factory_records.py
Exit: 0
Output:
    173:RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}

### Call 43

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "mend" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 294 deselected in 0.05s

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    old = '''    "seed_entries", "seed_draft", "seed_drafts",
    }  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, '''    "seed_entries", "seed_draft", "seed_drafts",
        # 290: each mend's cause, for the retrospective.
        "MEND_CAUSES", "MEND_CAUSE_NAMES",
    }  # fmt: skip''')
    old2 = '''    assert {"LEDGER_RE", "STOPPED", "LAND_STEPS", "NO_DECISION", "REVIEWERS", "RENAMED",
                "TAIL_RE"} <= shared, shared  # fmt: skip'''
    assert s.count(old2) == 1
    s = s.replace(old2, '''    assert {"LEDGER_RE", "STOPPED", "LAND_STEPS", "NO_DECISION", "REVIEWERS", "RENAMED",
                "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES"} <= shared, shared  # fmt: skip''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -n auto 2>&1 | tail -3
Exit: 0
Output:
    .................................................................        [100%]
    65 passed in 1.36s

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    old = '''    assert out["spurious_stops"] == {
            "build": 1, "landing": 1, "changes": 1, "per_change": 0.67, "n": 3,
        }  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, '''    assert out["spurious_stops"] == {
            "build": 1, "landing": 1, "changes": 1, "per_change": 0.67, "n": 3,
            "by_cause": {"unknown": 2}, "by_role": {"builder": 1, "code": 1},
        }  # fmt: skip''')
    anchor = "\n\ndef test_retro_autonomy_rates_kept_defaults_without_the_landings_yes("
    assert s.count(anchor) == 1
    new = '''


    def test_retro_autonomy_names_stops_by_cause(tmp_path: Path) -> None:
        """290 R6: `spurious_stops` sums each change's causes and roles over the window, commonest
        first, ties in `MEND_CAUSE_NAMES` order and `unknown` last; its other figures are as before."""
        root = _repo(tmp_path)
        _factory(root, "001-keep-one-draft", {
            "decision.md": READY, "runs/mended": "builder 1\\nbehaviour land-1\\n",
            "runs/mend-causes": "builder 1 red-run,never-run\\nbehaviour land-1 read-cited\\n",
        })  # fmt: skip
        _factory(root, "002-draft-titles", {"decision.md": READY, "runs/mended": "builder 1\\n",
                 "runs/mend-causes": "builder 1 red-run\\n"})  # fmt: skip
        _factory(root, "003-draft-dates", {"decision.md": READY, "runs/mended": "code 1\\ncode 2\\n"})
        stops = _autonomy(root)["spurious_stops"]
        assert (stops["build"], stops["landing"], stops["changes"], stops["n"]) == (4, 1, 3, 3)
        assert list(stops["by_cause"].items()) == [
            ("red-run", 2), ("read-cited", 1), ("never-run", 1), ("unknown", 2)
        ]  # fmt: skip
        assert list(stops["by_role"].items()) == [("builder", 2), ("code", 2), ("behaviour", 1)]


    def test_autonomy_text_names_stops_by_cause() -> None:
        """290 R7: the spurious-stops line names the causes as `by_cause` orders them, saying a mend
        with two causes counts under each, then the roles; with no mends it has neither clause."""
        zero = {"total": 0, "changes": 0, "per_change": None, "n": 0}
        stops = {"build": 3, "landing": 1, "changes": 2, "per_change": 2.0, "n": 2,
                 "by_cause": {"never-run": 2, "red-run": 2, "unknown": 3},
                 "by_role": {"builder": 3, "behaviour": 1}}  # fmt: skip
        autonomy = {
            "factory": 2, "by_hand": 0, "escalations": zero,
            "asked": {"blocking": 0, "default": 0, "look": 0, "per_change": None, "n": 2},
            "kept_default": {"kept": 0, "changed": 0, "rate": None, "n": 0, "confirmed": 0,
                             "settled": 0},
            "auto_landed": {"auto": 0, "person": 0, "autopilot": 0, "shipped": 2, "share": 0.0,
                            "n": 2},
            "spurious_stops": stops,
            "looks": {"seen": 0, "checked": 0, "open": 0, "seen_share": None, "n": 0},
        }  # fmt: skip
        text = sdlc.retro._autonomy_text(autonomy, None)
        [line] = [x for x in text.splitlines() if x.startswith("- Spurious stops:")]
        assert line.endswith(
            "(2 per change); by cause, a mend with two counted under each: never-run 2, red-run 2, "
            "unknown 3; by role: builder 3, behaviour 1."
        ), line
        none = {**stops, "build": 0, "landing": 0, "changes": 0, "by_cause": {}, "by_role": {}}
        text = sdlc.retro._autonomy_text({**autonomy, "spurious_stops": none}, None)
        [line] = [x for x in text.splitlines() if x.startswith("- Spurious stops:")]
        assert "by cause" not in line and "by role" not in line and line.endswith("change)."), line
        old = {k: v for k, v in stops.items() if not k.startswith("by_")}
        sdlc.retro._autonomy_text({**autonomy, "spurious_stops": old}, None)  # a report from before'''
    s = s.replace(anchor, new + anchor)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "by_cause or auto_landed_from_the_change_commit" 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_retro_autonomy_counts_auto_landed_from_the_change_commit
    FAILED tests/test_retro.py::test_retro_autonomy_names_stops_by_cause - KeyErr...
    FAILED tests/test_retro.py::test_autonomy_text_names_stops_by_cause - Asserti...
    3 failed, 295 deselected in 3.59s

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''def _autonomy(home: Path, changes: list[dict]) -> tuple[dict, list[str]]:''',
    '''def _stop_order(counts: Counter, names: tuple[str, ...] = ()) -> dict:
        """`counts` as a dict, commonest first (290 R6): ties in `names`' order, then by name, and
        `unknown`, a mend recorded before its cause was, last whatever its count."""
        rank = {name: i for i, name in enumerate(names)}

        def key(item: tuple[str, int]) -> tuple:
            name, count = item
            return name == "unknown", -count, rank.get(name, len(rank)), name

        return dict(sorted(counts.items(), key=key))


    def _autonomy(home: Path, changes: list[dict]) -> tuple[dict, list[str]]:''')
    rep('''    mends = get("mends", "build") + get("mends", "landing")
        return {''', '''    mends = get("mends", "build") + get("mends", "landing")
        causes, roles = Counter(), Counter()
        for _, c in found:
            causes.update(c.get("causes") or {})
            roles.update(c.get("roles") or {})
        return {''')
    rep('''            "per_change": _share(mends, n),
                "n": n,
            },
            "looks": {''', '''            "per_change": _share(mends, n),
                "n": n,
                # Each mend under every cause its record names (290): `unknown` before it was kept.
                "by_cause": _stop_order(causes, sdlc.factory_records.MEND_CAUSE_NAMES),
                "by_role": _stop_order(roles),
            },
            "looks": {''')
    rep('''        f"- Spurious stops: build {stops['build']}, landing {stops['landing']}, in "
            f"{stops['changes']} of {stops['n']} changes ({_num(stops['per_change'])} per change).",''',
    '''        f"- Spurious stops: build {stops['build']}, landing {stops['landing']}, in "
            f"{stops['changes']} of {stops['n']} changes ({_num(stops['per_change'])} per change)"
            f"{_stops_by(stops)}.",''')
    rep('''def _cost_text(cost: dict | None) -> str:''', '''def _stops_by(stops: dict) -> str:
        """The spurious-stops line's causes and roles, as `by_cause` and `by_role` order them (290 R7);
        empty with no mend, or for a report from before they were counted."""
        if not stops.get("by_cause") or not stops["build"] + stops["landing"]:
            return ""

        def listed(counts: dict) -> str:
            return ", ".join(f"{k} {v}" for k, v in counts.items())

        return (
            f"; by cause, a mend with two counted under each: {listed(stops['by_cause'])}; by role: "
            f"{listed(stops.get('by_role') or {})}"
        )


    def _cost_text(cost: dict | None) -> str:''')
    p.write_text(s)
    EOF
    grep -n "^from collections\|^import collections\|Counter" scripts/retro.py | head -3; uv run --group dev pytest -q tests/test_retro.py -k "by_cause or auto_landed_from_the_change_commit or mend" 2>&1 | tail -5
Exit: 0
Output:
    33:from collections import Counter
    490:    counts = Counter(rec["work"]["class"] for rec in changes if rec["work"]["class"])
    516:    why: Counter = Counter()
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed, 293 deselected in 3.21s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_retro.py -n auto 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 96%]
    ..........                                                               [100%]
    298 passed in 31.15s

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    s = p.read_text()
    old = '''    assert "round-N.gate.md` in a shell and cite it as you ran it" in behaviour
    '''
    assert s.count(old) == 1
    s = s.replace(old, '''    # 290 R9: the gate record is named in prose alone, never a `cat` to cite (2026-12-07-5).
        assert "cat .sdlc/work" not in behaviour
        after = behaviour[behaviour.index("gate.md") :]
        assert "in a shell" not in after.split("A file you read")[0], after
        assert "cite it as you ran it" not in behaviour
    ''')
    s = s.replace('''    244 every agent whose reply ends with `## Evidence` cites each command exactly as it ran it,
        the script reading its exit from the session, and the gate record is cited like any command."""''',
    '''    244 every agent whose reply ends with `## Evidence` cites each command exactly as it ran it,
        the script reading its exit from the session, and the gate record is named in prose (290)."""''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py -k "read_leave_its_exit_off" 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_no_agent_prompt_lets_a_read_leave_its_exit_off
    1 failed, 64 deselected in 0.08s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py tests/test_evidence_record.py tests/test_skills.py -n auto 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 94%]
    ....................................                                     [100%]
    612 passed in 7.27s

### Call 50

Command:
    cat >> tests/test_retro.py <<'EOF'


    def test_the_reference_names_stops_by_cause() -> None:
        """290 R11: the reference's `autonomy` paragraph and the scorecard's spurious stops name the
        cause record and the split it gives."""
        reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        scorecard = (ROOT / "docs" / "RETRO-SCORECARD.md").read_text(encoding="utf-8")
        stops = scorecard[scorecard.index("### Supporting: spurious stops") :]
        stops = stops[: stops.index("\n### ")]
        for name, text in (("REFERENCE.md", reference), ("RETRO-SCORECARD.md", stops)):
            for said in ("mend-causes", "by_cause", "by_role"):
                assert said in text, (name, said)
        assert "`unknown`" in reference
    EOF
    grep -n "^ROOT" tests/test_retro.py | head -2; uv run --group dev pytest -q tests/test_retro.py -k "reference_names_stops" 2>&1 | tail -2; sed -n 1488,1510p docs/REFERENCE.md; sed -n 274,290p docs/RETRO-SCORECARD.md
Exit: 0
Output:
    `seen_share`. `overturned` has no count: no record holds an approver's settled call the person
    overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is. The
    report's *Autonomy* section shows each, with its `n`.
      and its share.

    ### Supporting: spurious stops and looks
    - **What:** stops that turned out to need nothing (a misread record, a false stop like
      2026-11-18-95), and looks per change.
    - **Why:** every false stop teaches the person to stop reading stops.
    - **Where:** `runs/stopped.md`, looks in `decisions.md`, `runs/mended`.
    - **Status:** captured: `autonomy.spurious_stops`, at build and at landing, per change, and
      `autonomy.looks`.

    ### Supporting: the person's experience
    - **What:** one question at each retrospective's approval, "how did this window feel: focused,
      interrupted, overloaded?", as a 1–5 rating and a line.
    - **Why:** numbers can't see frustration or cognitive load (SPACE, DevEx). A window can score well
      and still be exhausting.
    - **Where:** the retrospective itself, recorded in its report.
    - **Status:** captured: the rating and line in the report's `## Experience`, against the last

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = '''without the person, a build's (`build`) apart from a landing's (`landing`), the changes with any,
    and `per_change`. `looks`:'''
    assert s.count(old) == 1
    s = s.replace(old, '''without the person, a build's (`build`) apart from a landing's (`landing`), the changes with any,
    and `per_change`; then `by_cause`, the mends by the cause the factory recorded for each in
    `runs/mend-causes` (a missing `## Evidence`, a citation never run, a file read with Read cited as
    run, verdict or decision lines, an arbiter's unread answers and the rest), a mend with two causes
    counted under each and a mend recorded before causes were (no line) as `unknown`, and `by_role`,
    the same mends by the role mended; each commonest first. `looks`:''')
    p.write_text(s)
    p = Path("docs/RETRO-SCORECARD.md")
    s = p.read_text()
    old = '''- **Where:** `runs/stopped.md`, looks in `decisions.md`, `runs/mended`.
    - **Status:** captured: `autonomy.spurious_stops`, at build and at landing, per change, and
      `autonomy.looks`.'''
    assert s.count(old) == 1
    s = s.replace(old, '''- **Where:** `runs/stopped.md`, looks in `decisions.md`, `runs/mended`, and each mend's cause in
      `runs/mend-causes`.
    - **Status:** captured: `autonomy.spurious_stops`, at build and at landing, per change, by cause
      (`by_cause`, `unknown` for a mend from before the causes were kept) and by role (`by_role`), and
      `autonomy.looks`.''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "reference_names_stops" 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 298 deselected in 0.04s

### Call 52

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py scripts/factory_records.py scripts/retro.py tests/test_factory_agent.py tests/test_land.py tests/test_retro.py tests/test_modules.py tests/test_factory_depth.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py scripts/retro.py tests/test_factory_agent.py tests/test_land.py tests/test_retro.py tests/test_modules.py tests/test_factory_depth.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files reformatted, 6 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, tests/test_retro.py. Call Read before editing.]

### Call 53

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 290 2>&1 | tail -30
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/290-spurious-stops-by-cause/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 54

Command:
    head -20 check.sh; git status --short
Exit: 0
Output:
    # the share of the machine a gate gives in `SDLC_CPUS`, else one per core. The summary's `skipped`
    # count is expected: the pairs of board states that can't overlap, and the `browser` tests on a
    # machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}"
    # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    # optional factory is a plugin of its own.
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory
     M docs/REFERENCE.md
     M docs/RETRO-SCORECARD.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M scripts/retro.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/290-spurious-stops-by-cause/

### Call 55

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_retro.py tests/test_modules.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_land.py tests/test_skills.py 2>&1 | tail -2
Exit: 0
Output:
    .....................................                                    [100%]
    1261 passed in 217.63s (0:03:37)

### Call 56

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_retro.py tests/test_modules.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_land.py tests/test_skills.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 17%]
    ........................................................................ [ 22%]
    ........................................................................ [ 28%]
    ........................................................................ [ 34%]
    ........................................................................ [ 39%]
    ........................................................................ [ 45%]
    ........................................................................ [ 51%]
    ........................................................................ [ 57%]
    ........................................................................ [ 62%]
    ........................................................................ [ 68%]
    ........................................................................ [ 74%]
    ........................................................................ [ 79%]
    ........................................................................ [ 85%]
    ........................................................................ [ 91%]
    ........................................................................ [ 97%]
    .....................................                                    [100%]
    1261 passed in 206.61s (0:03:26)

### Call 57

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && ! git grep -n "cat \.sdlc/work" -- plugins/factory/agents
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    376 files already formatted

