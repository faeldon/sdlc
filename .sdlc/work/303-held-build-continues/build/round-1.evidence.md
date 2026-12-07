# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3e6de652-103a-42a3-9c11-bd99c394f230
Task: build

### Call 1

Command:
    ls .sdlc/work/303-held-build-continues && cat .sdlc/work/303-held-build-continues/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Approving the build behind a spec drafted after the hold.** It would build on a spec no one read, which only autopilot may do.

    ## Verification

    Run from the change's worktree:

    ```bash
    ./check.sh
    uv run --group dev pytest -q tests/test_factory.py tests/test_land.py tests/test_train.py tests/test_modules.py tests/test_skills.py -n auto
    uv run --group dev pytest -q -m portable
    ```

    Healthy output: ruff and the formatter report nothing, pytest is all green (the new tests named in R1–R13 among them), and `claude plugin validate --strict` passes.

    The person's own check, a paid run: in a supervisor session, hold a small change on an open one with `yes, build once <n> land`. See `/sdlc:status` read `waits on <n> to land, then builds on its approved run`. Land the waited-on change with

    ?? .sdlc/work/303-held-build-continues/
    b4f8c091 Close 302-hold-by-overlap-degree
    f3742af0 Offer a hold only when an open change's overlap is more than a shared file
    57d2a31f Update 2026-11-22-26

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py scripts/*.py && grep -n "HOLDS\|def held\|HELD_RE\|def cmd_hold\|held_question\|def waits_on\|def dep_states\|def cmd_start\|def cmd_seed_start\|def build_question\|def build_preview\|def _base_check\|def _sensitive\|def vouched\|def _vouch\|HOLD_POLL\|def cmd_park\|def _pause\|def released_by\|def _change_trees" plugins/factory/scripts/*.py | head -80
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1656:def build_preview(
    plugins/factory/scripts/factory.py:1753:HELD_RE = re.compile(r"^HELD: (.+?)\s*$")
    plugins/factory/scripts/factory.py:1755:HOLDS = {(1, "plan"), (2, "plan"), (2, "design")}
    plugins/factory/scripts/factory.py:1763:def held(folder: Path) -> list[str] | None:
    plugins/factory/scripts/factory.py:1770:        if m := HELD_RE.match(line):
    plugins/factory/scripts/factory.py:1798:def _change_trees(root: Path) -> dict[str, dict]:
    plugins/factory/scripts/factory.py:1811:def dep_states(
    plugins/factory/scripts/factory.py:2090:def waits_on(
    plugins/factory/scripts/factory.py:2151:def cmd_start(root: Path, ident: str, purpose: str) -> int:
    plugins/factory/scripts/factory.py:2212:        fresh = (tier, stage) in HOLDS and not (out.get("restart") or out["upgraded"])
    plugins/factory/scripts/factory.py:2215:            out["question"], out["hold"] = held_question(
    plugins/factory/scripts/factory.py:4300:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    plugins/factory/scripts/factory.py:4328:def vouched(root: Path, folder: Path, path: Path) -> bool:
    plugins/factory/scripts/factory.py:4339:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    plugins/factory/scripts/factory.py:5396:def cmd_hold(root: Path, ident: str, on: str) -> int:
    plugins/factory/scripts/factory.py:5401:    autopilot run, for no such change, outside a fresh start (`HOLDS`), for no id, an id naming
    plugins/factory/scripts/factory.py:5413:    if (tier, meta.get("stage")) not in HOLDS:
    plugins/factory/scripts/factory.py:5414:        allowed = " or ".join(f"tier {t} at stage: {s}" for t, s in sorted(HOLDS))
    plugins/factory/scripts/factory.py:8793:def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    plugins/factory/scripts/factory.py:8878:        out["question"], out["hold"] = held_question(

### Call 3

Command:
    sed -n 1060,1110p plugins/factory/scripts/factory.py && sed -n 1480,1900p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def named_symbols(texts: list[str], tracked: list[str]) -> set[str]:
        """The functions, symbols and section names `texts` name (302 R2): each backticked span that
        is an identifier or a dotted name, maybe ending `()`, as its last dotted part; each backticked
        span starting `#`, its `#`s dropped; each single-asterisk italic, as a section name, which
        may wrap across one line (its whitespace read as one space) and keeps a code span's text, its
        backticks dropped, a `*` inside code opening or closing none. A span `named_paths()` takes as
        a tracked path is never a symbol."""
        found: set[str] = set()
        for text in texts:
            for span in NAMED_SPAN_RE.findall(text):
                span = span.strip()
                if any(named_paths(tracked, [f"`{span}`"])):
                    continue
                if span.startswith("#"):
                    if name := span.lstrip("#").strip():
                        found.add(name)
                elif m := SYMBOL_SPAN_RE.match(span):
                    found.add(m.group(1))

### Call 4

Command:
    sed -n 2085,2300p plugins/factory/scripts/factory.py
Exit: 0
Output:
                    continue
                at, m = answer
                after = lines[at + 1 :]
                changes = [c.group(1) for c in map(CHANGE_RE.match, after) if c]
                if m.group(1) == "CHANGES" and not changes:
                    # Nothing to verify or rework: a malformed reply, refused like one with no verdict.
                    problems.append(
                        f"reviews/{kind}-{n}/{role}.md says VERDICT: CHANGES but lists no - CHANGE: "
                        "line"
                    )
                    continue
                preexisting = [c.group(1) for c in map(PREEXISTING_RE.match, after) if c]
                nits = [read_nit(c.group(1)) for c in map(FINDING_NIT_RE.match, after) if c]
                reviews[role] = {"verdict": m.group(1), "changes": changes, "preexisting": preexisting,
                                 "nits": nits}  # fmt: skip
            verified, wrong = read_verified(
                path / VERIFIED, n, reviews, f"reviews/{kind}-{n}/{VERIFIED}"
            )
            problems += wrong
            complete = set(reviewers) <= set(reviews)

### Call 5

Command:
    sed -n 4290,4350p plugins/factory/scripts/factory.py && sed -n 5390,5480p plugins/factory/scripts/factory.py && sed -n 8790,8900p plugins/factory/scripts/factory.py
Exit: 0
Output:
                out["question"], out["waits_on"], f"NNN-{out['slug']}", seed=True,
                spec_on_release=hold_only,
            )  # fmt: skip
        out["preview"] = seed_preview(text, spec, out, check, setup=setup, waits=waits or None)
        shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if spec else None,
                 "ids": ids, "setup": setup, "hold_only": hold_only}  # fmt: skip
        (folder / SEED_SHOWN).write_text(json.dumps(shown) + "\n", encoding="utf-8", newline="\n")
        return emit(out)


    def _split_frontmatter(text: str) -> tuple[list[str], str] | None:
        """`text`'s frontmatter block, its `---` lines included, each with its line ending, and the
        rest, byte for byte; None when it opens with no closed block."""
        lines = text.splitlines(keepends=True)
        if not lines or lines[0].strip() != "---":
            return None
        end = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
        if end is None:
            return None
        return lines[: end + 1], "".join(lines[end + 1 :])

### Call 6

Command:
    cat plugins/factory/skills/build/SKILL.md | grep -n "hold\|Step\|WAIT\|fresh\|park" | head -80; wc -l plugins/factory/skills/build/*.md
Exit: 0
Output:
    410:(whose own holds the intent and the spec's Requirements), each exactly as printed, as the
    412:and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them
    415:parentheses, right after what the preview holds, and stop.
    422:there. It is the one write before this WAIT, by a named exception to confirm-before-writing, as
    423:ship's `findings.md` is: it writes only the change's own uncommitted folder, holds only the
    433:## Step 3 — Run it
    435:**On the hold's answer** (`hold.answer`, chosen or typed), open and hold the change, and start no
    437:`stage <NNN> design`, as below, and never `stage <NNN> build`. For a seed asked with `hold_only`,
    438:run `open-seed` and `hold` only, with no `write-spec` and no `stage`: the change stays a Tier 2 at
    439:`stage: plan`, and `/sdlc-factory:build NNN` drafts its spec once the hold is released. Then:
    442:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on>
    445:`--on` takes `hold.on`'s numbers joined by commas. `hold` adds them to the change's
    465:`/sdlc:intent`'s Step 5 does; writes the approved intent as the change's `intent.md` with its
    505:`parked` with `expired` true,** clear that park after the yes and before the first `verdicts`, so
    509:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --clear
    512:It refuses a park still within its deadline; a refusal is reported, and the run goes on to step 2,
    513:which reads the park as it stands. **On a rerun whose `start` gave `reask`,** the yes approved
    514:asking each of its `roles` afresh: after the yes and before step 2, run one for each role, in the
    521:Each is a fresh session of that role, told its own task for the round and what the script found
         820 plugins/factory/skills/build/SKILL.md

### Call 7

Command:
    sed -n 1,200p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    confirm-before-writing, as ship's `base` is: it moves only the change's own branch, never stashes,
    merges the base or forces, and prints the command that undoes it. Its `state`: `current`,
    `fast-forwarded`, `rebased` or `resolved`, each with `from`, `head` and `undo`; `held` for a run that
    stopped part way at `stage: build`, or one upgraded to Tier 2 at any stage, which moves nothing, since its rounds were gated and reviewed on
    the base they had and landing rebases and gates it again; or `refused`, with the worktree as it
    was. A conflict git can't settle is aborted and refused, naming its files: the person resolves it
    with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent before the run's yes.
    **If `fresh` refuses, show its refusal and stop.** Keep `fresh`'s `head`, not `start`'s: it is
    the `--head` every `verdicts` is given, and a run stops when `HEAD` moves.

    ## Step 1 — Show it

    **What the person sees first is the change itself, then the run.** Every time this step shows
    the run, open with the change's own words, quoted from its `intent.md`, never summarised or
    shortened: its `# ` title, then its `## Problem` and `## Outcome` sections as written, and for a
    Tier 1 its `## Approach` too, which is the spec its builder builds to. With a `restart` or
    `upgraded`, show the title alone, since the approver's reasons or the spec draft that follow say
    what it is for. The machinery comes after it, so a run is approved for its purpose.

    With `spec` true, first draft the spec, in the background:

### Call 8

Command:
    sed -n 360,520p plugins/factory/skills/build/SKILL.md; grep -n "park <NNN> --wait\|--wait" plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    ```

    Then go to step 2: `verdicts` names `build` at round `<R>`. **On a rerun whose `start` gave a
    `parked` with `expired` true,** clear that park after the yes and before the first `verdicts`, so
    the build is gated again rather than stopped again on the old deadline:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --clear
    ```

    It refuses a park still within its deadline; a refusal is reported, and the run goes on to step 2,
    which reads the park as it stands. **On a rerun whose `start` gave `reask`,** the yes approved
    asking each of its `roles` afresh: after the yes and before step 2, run one for each role, in the
    background, all together, then go to step 2 once each has exited:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task reask --role <a role in reask>
    ```

    588:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --wait

### Call 9

Command:
    sed -n 570,600p plugins/factory/skills/build/SKILL.md; sed -n 250,354p plugins/factory/scripts/parking.py; grep -n "def cmd_land_close" -A80 plugins/factory/scripts/landing.py | head -130
Exit: 0
Output:
    1941-        # Outside a train nothing rebases: a base that moved since the change was gated is the
    1942-        # train's to follow, never this command's.
    1943-        if _behind(root) > 0:
    1944-            base = factory._base(root) or "the base branch"
    1945-            why = (f"{base} moved since {folder.name} was gated: run /sdlc-factory:land again, "
    1946-                   "which stacks it on the base anew")  # fmt: skip
    1947-            return _close_stopped(root, folder, why)
    1948-        if why := _amend_record(root, folder):
    1949-            return _close_stopped(root, folder, why, _amend_plain(why, num))
    1950-    else:
    1951-        state, mine = named
    1952-        if (first := train_live(state)[0]) != folder.name:
    1953-            why = f"{folder.name} isn't the next change to close: {first} is"
    1954-            return factory.emit({"change": folder.name, "refusals": [why]}, 1)
    1955-        base = state["base"]
    1956-        tip = factory._git(root, "rev-parse", f"refs/heads/{base}") or ""
    1957-        head = factory._git(root, "rev-parse", "HEAD") or ""
    1958-        _write_train_record(root, folder, state, folder.name)
    1959-        merged = _is_ancestor(root, head, tip)  # a close that stopped after its merge, rerun
    1960-        if tip != state["expected"] and not merged:

### Call 10

Command:
    sed -n 1960,2080p plugins/factory/scripts/landing.py; grep -n "def _run_loop" -A10 plugins/factory/scripts/landing.py | head; grep -n "RUN_STEPS" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
        # A round a stack opened, which no reviewer has answered yet, takes the fix itself, so its
        # review reads it at the run's depth (154); one answered takes it only once it has passed.
        # A round counted, its folder gone by now, is one no reviewer has answered (nit -80).
        answered = n and (d := folder / "reviews" / f"land-{n}").is_dir() and any(d.iterdir())
        untouched = n and factory.land_ask(folder, n) is None and not answered
    3278:def _run_loop(main: Path) -> int:
    3279-    """Read the train, take the step it names, read again: until `done`, or the first stop
    3280-    (R4), a cancel between steps (R7), or the same step named twice with nothing changed."""
    3281-    where = factory._slot_dir(main)
    3282-    cancel = where / TRAIN_CANCEL if where else None
    3283-    if cancel is not None:
    3284-        cancel.unlink(missing_ok=True)  # one no loop read: the loop it was for is gone
    3285-    undos: list[dict] = []
    3286-    reading: dict = {}
    3287-    last = None
    30:`train --eject` and `--stop`, each printing its undo; the loop runs `RUN_STEPS` and no other
    3001:RUN_STEPS = {
    3032:# `RUN_STEPS`; a `reask` never.
    3183:    if nxt not in RUN_STEPS or not name or not reading.get("worktree"):
    3185:    templates = list(RUN_STEPS[nxt])

### Call 11

Command:
    sed -n 3160,3400p plugins/factory/scripts/landing.py
Exit: 0
Output:
        files = factory._conflicted(root)
        for _ in range(factory.RESOLVE_STEPS):
            if not (done.returncode and not files and factory._rebasing(root)):
                break
            done = subprocess.run(["git", "-C", str(root), "rebase", "--continue"],
                                  capture_output=True, encoding="utf-8", env=env)  # fmt: skip
            _settle_counter(root)
            files = factory._conflicted(root)
        return done, files


    # A train's resolution of a stack conflict (289 R4): `land-<n>`, then one line for each conflicted
    # path, `<stage-2 id> <stage-3 id> <resolved blob id> <path>` (`-` for a side or a result that
    # isn't there), the ids first so a path with a space reads. Vouched by the records ledger, kept in
    # the change's pre-train commit by a gate's ejection, and replayed on its next stack while each
    # path's sides are the same (`_replay()`).
    LAND_RESOLUTION = Path("runs") / "land-resolution"
    # The third line of `runs/land-resolved` when its round's resolution was replayed, for the
    # landing review's prompt: no resolver wrote a report that round.
    REPLAYED = "replayed"

### Call 12

Command:
    grep -n "held\|HELD" scripts/factory_records.py | head -30; grep -n "def held_step" -A40 scripts/sdlc.py; grep -rn "held" tests/test_modules.py | head
Exit: 0
Output:
    5958-
    5959-
    5960-# The board's columns, by the state of the work, the same for a change built by hand or by the
    5961-# factory (`board.html`'s `COLUMNS`, keyed as these): a stage's own column by its `stage:` line, or
    5962-# by `seen_stage()` for a change built by hand. `status` prints its sections by them too.
    5963-BY_STAGE = {"plan": "planned", "design": "designing", "build": "building", "ready": "ready"}
    5964-
    5965-
    5966-def column(entry: dict) -> str:
    5967-    """The board's column, by the state of the work, checked in this order: Needs you for a file
    tests/test_modules.py:785:    # 291: a change held until what it waits on lands.
    tests/test_modules.py:786:    "HELD", "HELD_RE", "held",
    tests/test_modules.py:810:    "UI_DEFAULTS", "_park_deadline_at", "mend_running", "waiting_on", "held_step",
    tests/test_modules.py:824:    "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",
    tests/test_modules.py:1386:# ---------------------------------------------------------------- 291: what a held change waits on
    tests/test_modules.py:1395:def test_the_held_record_is_one_name(tmp_path, text) -> None:
    tests/test_modules.py:1396:    """291 R11: core's `HELD` is the factory's path, and both `held()` readers read a record
    tests/test_modules.py:1398:    records = _load("factory_records_held", RECORDS_PY)
    tests/test_modules.py:1399:    factory = _load("factory_held", FACTORY_PY)
    tests/test_modules.py:1400:    assert records.HELD == factory.HELD and records.HELD.as_posix() == "runs/held.md"

### Call 13

Command:
    sed -n 290,315p scripts/factory_records.py; sed -n 770,830p tests/test_modules.py; sed -n 1380,1440p tests/test_modules.py; grep -n "held(\|held_step\|\"held\"\|'held'" scripts/sdlc.py scripts/board.py | head -20
Exit: 0
Output:
                f"updated: 2026-12-07\ndepends_on: {depends}\n---\n\n# {ident} — {slug}\n",
                encoding="utf-8", newline="\n",
            )  # fmt: skip
        return root

    scripts/sdlc.py:5927:def held_step(rec: dict) -> str | None:
    scripts/sdlc.py:5931:    if not rec.get("held") or rec.get("stage") not in ("plan", "design"):
    scripts/sdlc.py:11947:    elif step := held_step(rec):
    scripts/sdlc.py:12227:        rec["held"] = (
    scripts/sdlc.py:12228:            factory_records.held(Path(root, rec["dir"]))
    scripts/board.py:172:        if card.get("held"):
    scripts/board.py:201:    if train and train_run_held(home):
    scripts/board.py:206:def train_run_held(home: Path) -> bool:
    scripts/board.py:207:    """Whether another process holds the train's run lock now (`_lock_held()`)."""
    scripts/board.py:208:    return _lock_held(home, TRAIN_RUN_LOCK)
    scripts/board.py:216:def _lock_held(home: Path, name: str) -> bool:
    scripts/board.py:267:    if _lock_held(home, records.AUTOPILOT_RUN_LOCK):
    scripts/board.py:486:    entry["held"] = (
    scripts/board.py:488:             lambda: sdlc.factory_records.held(folder), None)
    scripts/board.py:956:    if step := sdlc.held_step(entry):

### Call 14

Command:
    sed -n 12215,12240p scripts/sdlc.py; sed -n 480,495p scripts/board.py; sed -n 165,180p scripts/board.py; grep -n "held_step\|_held_step\|def test_held" tests/*.py | head
Exit: 0
Output:
    def _mark_waits(changes: list[dict]) -> None:
        """Set `waits_on` on each card (291): what its `depends_on` names among the cards still open
        (`sdlc.waiting_on()`, the rule `status` reads), and a held card's next step from it."""
        alive = [c["change"] for c in changes if c["stage"] != "dropped"]
        for card in changes:
            card["waits_on"] = sdlc.waiting_on(card, alive)
            if card.get("held"):
                card["next"] = next_action(card)


    def register(root: Path, home: Path, cfg: dict) -> dict:
        """The register as `status` ranks it (287): one `next_up()` call on the open changes `status`
        passes it, reshaped and never re-ranked. `count` is its themes' counts summed (every ready or
        waiting idea and bug no open change builds, and every open nit), `groups` its `all`, in order,
        and `next` its first item, or None. A register that won't read is a `problem`, never a 500."""
    tests/test_autopilot.py:1450:def test_held_change_and_its_dependents_never_land(tmp_path, capsys, monkeypatch, cause) -> None:
    tests/test_modules.py:810:    "UI_DEFAULTS", "_park_deadline_at", "mend_running", "waiting_on", "held_step",
    tests/test_sdlc.py:2574:def test_held_entries_read_their_retirements_and_their_entries() -> None:
    tests/test_sdlc.py:3327:def test_held_by_rebase_walks_the_change_trees_once(tmp_path: Path, monkeypatch) -> None:

### Call 15

Command:
    grep -n "hold\|held" tests/test_factory.py | head -60; grep -n "def vouched\|def held_approves\|LEDGER" scripts/factory_records.py | head
Exit: 0
Output:
    595:    """302 R1: an `edits` wait keeps `change` and `why` as 291 gave them, and gains `hold` and
    599:    assert wait["hold"] is True, wait
    618:    """302 R5: the texts name a section the open change only rewraps: layout only, no hold."""
    623:    assert wait["hold"] is False, wait
    626:def test_a_hold_is_offered_only_for_the_same_code(tmp_path, capsys) -> None:
    628:    named function the open change leaves alone (`run_state.py`) and a rewrap don't hold; the
    632:    assert wait["overlap"][0]["named"] == [] and wait["hold"] is False, wait
    634:    assert wait["hold"] is False, wait
    636:    assert wait["hold"] is False, wait
    638:    assert wait["hold"] is True, wait
    49:LEDGER_FILE = "decisions.md"
    75:LEDGER_RE = re.compile(r"^- \[( |x)\] (D\d+) \(([^,)]+), (blocking|default|look)\): (.+?)\s*$")
    112:GARBLED_LEDGER = "decisions.md: an open line that doesn't read as a decision"
    515:        path = folder / LEDGER_FILE
    525:        m = LEDGER_RE.match(line)
    553:        found["problems"].append(GARBLED_LEDGER)
    575:    each unticked blocking line as `{"id", "by", "text", "line"}`, and `problems`: `GARBLED_LEDGER`
    580:    path = folder / LEDGER_FILE
    584:        found["problems"].append(f"{LEDGER_FILE}: {e}")
    588:        m = LEDGER_RE.match(line)

### Call 16

Command:
    sed -n 1,130p tests/test_factory.py; sed -n 215,412p tests/test_factory.py
Exit: 0
Output:
            monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        elif case == "no change":
            ident = "099"
        elif case == "empty":
            on = " , "
        elif case == "itself":
            on = "8"
        elif case == "closed":
            _close(root, "290-open-two")
        elif case == "dropped":
            _open(root, "291-dropped-one", stage="dropped")
            on = "291"
        elif case == "unknown":
            on = "777"
        files = _files(folder)
        code, out = _run(capsys, factory.cmd_hold, tree, ident, on)
        assert code == 1 and out["refusals"], out
        assert _files(folder) == files, "a refusal writes nothing"
        if case in ("closed", "dropped", "unknown"):
            assert "run start 008 again" in out["refusals"][0], out

### Call 17

Command:
    grep -n "^def main\|^def find_change\|^def load_config\|^def _pause\|^def behind_base\|^def record_closes\|^PARK_POLL\|^def _stamp_of\|^def _clock\|^def emit\|^def command\|^def arg" plugins/factory/scripts/factory.py
Exit: 0
Output:
    182:def arg(*names: str, **kwargs) -> tuple:
    192:def command(name: str, about: str, *specs: tuple):
    630:def load_config(root: Path) -> tuple[dict, list[str]]:
    924:def find_change(root: Path, ident: str) -> tuple[Path | None, str | None]:
    1424:def emit(out: dict, code: int = 0) -> int:
    1442:def behind_base(root: Path) -> dict:
    4494:def record_closes(root: Path, folder: Path) -> None:
    5113:def _clock() -> datetime:
    5122:def _stamp_of(when: datetime) -> str:
    5308:PARK_POLL = 5
    8233:def main_checkout(root: Path) -> Path:
    9777:def main() -> int:

### Call 18

Command:
    sed -n 630,660p plugins/factory/scripts/factory.py; sed -n 924,960p plugins/factory/scripts/factory.py; sed -n 9777,9794p plugins/factory/scripts/factory.py; sed -n 1424,1460p plugins/factory/scripts/factory.py
Exit: 0
Output:
        return cmd_config(root)


    def behind_base(root: Path) -> dict:
        """`base`, the branch the change lands on, and `behind`, how many of its commits `HEAD`
        lacks: both None when there is no base branch. Reads only."""
        base = _base(root)
        count = _git(root, "rev-list", "--count", f"HEAD..{base}") if base else None
        return {"base": base, "behind": int(count) if count and count.isdigit() else None}


    def _listed(names: list[str]) -> str:
        """`a`, `a and b`, `a, b and c`; `no reviewer` for none, which the config allows."""
        if not names:
            return "no reviewer"
        return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"


    # The most lines a WAIT's dialog preview shows before it is cut (210).
    PREVIEW_LINES = 40

### Call 19

Command:
    sed -n 660,720p plugins/factory/scripts/factory.py; grep -n "^def _base_factory" -A20 plugins/factory/scripts/factory.py; grep -n "^CONFIG_FILE" plugins/factory/scripts/factory.py
Exit: 0
Output:
    703-    set where the change can't edit it. Empty when there is none, or it won't parse."""
    704-    base = _base(root)
    705-    if not base:
    706-        return {}
    707-    try:
    708-        return tomllib.loads(_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") or "")
    709-    except tomllib.TOMLDecodeError:
    710-        return {}
    711-
    712-
    713-def _models(table: object) -> tuple[dict, list[str]]:
    714-    """`[models]`, the base branch's (`load_config()`): a change can't pick its own agents'
    715-    models, and a setting committed on the base branch reaches a change whose worktree predates
    716-    it. Each bad entry is a warning that leaves the role's rule (`model_for()`)."""
    717-    if not isinstance(table, dict):
    718-        return {}, ["models must be a table of role = model"]
    719-    out, warnings = {}, []
    720-    for role, model in table.items():
    721-        if role not in ROLES:
    505:CONFIG_FILE = Path(".sdlc") / "factory.toml"

### Call 20

Command:
    grep -n "_run_end(" plugins/factory/scripts/*.py | wc -l; grep -n "_run_end(" plugins/factory/scripts/*.py | grep -v "main, reading, undos"; grep -n "COPIED_NAMES\|def test_.*copies\|def test_every_copy" tests/test_modules.py | head
Exit: 0
Output:
           9
    plugins/factory/scripts/landing.py:3214:def _run_end(main: Path, reading: dict, undos: list[dict], stopped: dict | None = None) -> int:

### Call 21

Command:
    sed -n 700,720p tests/test_modules.py; grep -n "RECORD_NAMES\|^def test_" tests/test_modules.py | head -40
Exit: 0
Output:
    699:def test_every_host_command_gets_child_env() -> None:
    722:def test_one_env_builder() -> None:
    738:RECORD_NAMES = {
    882:def test_factory_records_is_pure_and_loaded_once() -> None:
    924:def test_the_board_and_close_read_records_through_sdlc() -> None:
    939:def test_the_record_readers_live_in_factory_records() -> None:
    943:    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    945:        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
    954:def test_no_factory_record_is_named_outside_its_reader() -> None:
    998:def test_no_seed_folder_is_named_outside_its_reader() -> None:
    1036:def test_the_seed_reader_is_a_pinned_copy(tmp_path) -> None:
    1080:def test_every_shared_name_is_the_factorys() -> None:
    1099:def test_the_park_records_names_stay_pinned() -> None:
    1136:def test_sub_lines_is_the_factorys(lines) -> None:
    1144:def test_reconsider_section_is_the_factorys(text) -> None:
    1180:def test_both_park_readers_read_a_record_alike(text) -> None:
    1187:def test_park_records_read_back_what_the_factory_writes() -> None:
    1198:def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    1215:def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    1229:def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:

### Call 22

Command:
    sed -n 1080,1100p tests/test_modules.py; sed -n 150,165p scripts/factory_records.py
Exit: 0
Output:
    def test_the_park_records_names_stay_pinned() -> None:
        """293 R4: the park record's names stay among those `test_every_shared_name_is_the_factorys`
    RESOURCE_RE = re.compile(r"^RESOURCE: (.+?)\s*$")
    HOLDER_RE = re.compile(r"^HOLDER: (.+?)\s*$")
    RETRY_RE = re.compile(r"^RETRY: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    DEADLINE_RE = re.compile(r"^DEADLINE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    ATTEMPTS_RE = re.compile(r"^ATTEMPTS: (\d+)\s*$")
    NOTE_RE = re.compile(r"^- NOTE: (.+?)\s*$")
    # A change held until what it waits on lands (291): `runs/held.md`, which only `factory.py hold`
    # writes, its ids on a `HELD:` line. Copies of `factory.py`'s, pinned (`tests/test_modules.py`).
    HELD = Path("runs") / "held.md"
    HELD_RE = re.compile(r"^HELD: (.+?)\s*$")
    # The steps that pause a run for the person, each recorded with `AFTER:`, the step it paused at.
    PAUSES = ("decide", "move", "upgrade", "spec")
    # A run upgraded to Tier 2 part way: `build/round-<P>.upgraded.md`, round P the upgraded run's
    # first, which `upgraded_build()` reads.
    UPGRADED_FILE_RE = re.compile(r"^round-(\d+)\.upgraded\.md$")
    # The step a landing is at, written by each landing command as it starts (`factory.py`'s

### Call 23

Command:
    grep -n "^## Step" plugins/factory/skills/land/SKILL.md; grep -n "hold\|held" plugins/factory/skills/land/SKILL.md plugins/factory/README.md docs/REFERENCE.md | head -30
Exit: 0
Output:
    docs/REFERENCE.md:251:`SLOT_WAIT` (an hour): past it a build round's gate parks the change on `memory` (held by `other
    docs/REFERENCE.md:282:paths and your scan's shapes as placeholders, and cut to 200 characters; a missing resource or
    docs/REFERENCE.md:283:holder is `unknown`, and an `UNTIL` that won't read is noted and ignored. The factory then parks the
    docs/REFERENCE.md:286:holder. A landing gate answered busy stops the train, never ejecting a change. `factory.py check`
    docs/REFERENCE.md:297:- **`docs.process`** (`.sdlc/SDLC.md`) holds your answers to the plugin's process guide
    docs/REFERENCE.md:299:  stops, what is always Tier 2 here, your gate, how a commit reaches your users. The guide holds
    docs/REFERENCE.md:302:- **`docs.review`** (`.sdlc/REVIEW.md`) holds what you add to the plugin's review guide
    docs/REFERENCE.md:307:  for it when it holds text of its own; any other is read after its parent's block in the guide;
    docs/REFERENCE.md:316:- **`docs.policy`** holds the invariants a design has to stay inside: `CLAUDE.md`, or `AGENTS.md`
    docs/REFERENCE.md:318:- **`docs.health`** (`.sdlc/HEALTH.md`) holds what each finding your scan can report
    docs/REFERENCE.md:321:- **`docs.insights`** (`.sdlc/INSIGHTS.md`) holds your own synthesis questions for the
    docs/REFERENCE.md:324:  holding text replaces its question, one with nothing under it only places what follows, a `###`
    docs/REFERENCE.md:347:`CLAUDE.md` holds no invariants of its own.
    docs/REFERENCE.md:371:own can add the sections its domain needs and prompts in its own words; keep the placeholders
    docs/REFERENCE.md:386:placeholders are `{{version}}`, `{{date}}` and `{{notes}}`, filled as plain text, so a brace in a
    docs/REFERENCE.md:390:`issue.md` here replaces the layout of the change's issue. Its placeholders are `{{title}}`,
    docs/REFERENCE.md:439:committed with the rest. It holds the plugin version, the config keys that version knew, a hash
    docs/REFERENCE.md:463:plugin doesn't read), a template override lacking a heading, frontmatter key or placeholder the script
    docs/REFERENCE.md:531:held in the change's own `.sdlc/work/NNN-slug/entries.md`, committed with it, and `/sdlc:close`
    docs/REFERENCE.md:538:the file before it merges, and refuses one it can't read or a held id the register holds with

### Call 24

Command:
    grep -n "held.md\|waits on\|depends_on" plugins/factory/README.md docs/REFERENCE.md | head -20; sed -n 351,400p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    `cause` `gate`, with its undo, or the person resumed past it; and what the person does next:
    `/sdlc-factory:land NNN` once fixed, or `/sdlc:ship NNN` from its worktree), put back by a stop,
    excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
    cases' score or why they were skipped (run before any stack), each undone item's disposition and
    where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
    what was pushed, or that nothing was, and that nothing was tagged.

    ## Out of scope

    - A change built by hand: `/sdlc:ship` and `/sdlc:close`.
    - Running a check or a case from this skill's own rules, or by `sdlc.py` directly: only through
      `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of
      checks the yes covered or both the list and the approver cleared.
    - Wording a disposition, a confirmation or `How to recover:` the approver didn't propose: a change
      that needs another goes to `/sdlc:ship`.
    - `--force`, a merge that isn't a fast-forward, a stash, or resolving a conflict any way but by
      the train's landing agent, reviewed again.
    - A step the train's reading didn't name, a step the loop is taking, or a second train or
      loop while one is under way.
    - Writing or editing a review, a verification or a decision an agent didn't return.

### Call 25

Command:
    sed -n 136,214p tests/test_factory.py; cat tests/factory_helpers.py | head -60; wc -l tests/test_factory.py
Exit: 0
Output:
    # 008 — Reopen saved drafts

    ## Problem

    Real prose, not a template.
    """


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
        )
        return out.stdout.strip()


    def _change(
        tmp_path: Path,
        tier: int = 2,
        stage: str = "design",
         796 tests/test_factory.py

### Call 26

Command:
    grep -rn "cmd_seed_start" tests/*.py | head; grep -n "^def _run\b\|^def _run(" -A12 tests/factory_helpers.py
Exit: 0
Output:
    tests/test_factory_seed.py:631:    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "spec")
    tests/test_factory_seed.py:661:    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    tests/test_factory_seed.py:666:    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    tests/test_factory_seed.py:674:    monkeypatch.setattr(factory, "cmd_seed_start", lambda *a: seen.append(a) or 0)
    tests/test_factory_seed.py:735:    code, out = _run(capsys, factory.cmd_seed_start, root, seed, "build")
    tests/test_factory_seed.py:847:    _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    tests/test_factory_seed.py:928:    code, out = _run(capsys, factory.cmd_seed_start, root, ids[0], "build")
    82:def _run(capsys, fn, *args) -> tuple[int, dict]:
    83-    code = fn(*args)
    84-    return code, json.loads(capsys.readouterr().out)
    85-
    86-
    87-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    88-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    89-    folder.mkdir(parents=True, exist_ok=True)
    90-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    91-    tail = EVIDENCE if role == "behaviour" else ""
    92-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    93-    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    94-    if role == "behaviour":

### Call 27

Command:
    sed -n 700,745p tests/test_factory_seed.py; grep -n "^def _" tests/test_factory_seed.py | head -30
Exit: 0
Output:
    74:def _host(tmp_path: Path, config: str = "") -> Path:
    88:def _tree(root: Path) -> dict[str, bytes]:
    97:def _git_state(root: Path) -> dict:
    112:def _outside(before: dict, after: dict, seed: str) -> dict:
    151:def _taken(root: Path, idea: str, body: str = "") -> None:
    167:def _folder_of(root: Path, *ids: str) -> None:
    175:def _refusal_case(root: Path, case: str) -> tuple[Path, str | list[str]]:
    362:def _draft(tier: int = 2, slug: str = "keep-drafts", serves: str = "none") -> str:
    380:def _seeded(
    489:def _start(tier: int = 2) -> dict:
    702:def _body(text: str) -> str:
    726:def _opened(
    740:def _change_of(root: Path, name: str) -> tuple[Path, Path]:
    919:def _group_opened(tmp_path: Path, capsys, ids: list[str], config: str = "") -> tuple[Path, Path]:
    933:def _line(text: str, key: str) -> str | None:
    1015:def _setup(marker: Path, tail: str = "") -> str:
    1214:def _status_commands(root: Path, monkeypatch) -> dict[str, str]:
    1257:def _bash_commands(text: str) -> list[tuple[int, str]]:
    1359:def _after_host(tmp_path: Path, config: str = "") -> Path:
    1444:def _waiting_seed(tmp_path: Path, capsys, ids: list[str], tier: int, depends: str) -> tuple:

### Call 28

Command:
    sed -n 1440,1560p tests/test_factory_seed.py
Exit: 0
Output:
        (folder / "runs" / "spec-draft.md").write_text(DRAFTED_SPEC, encoding="utf-8")
        code, out = _run(capsys, factory.cmd_open_seed, root, WAITS)
        assert code == 1 and any("appeared" in r for r in out["refusals"]), out
        (folder / "runs" / "spec-draft.md").unlink()

        code, out = _run(capsys, factory.cmd_open_seed, root, WAITS)
        assert code == 0 and out["refusals"] == [], out["refusals"]
        name = out["change"]
        number = name.split("-")[0]
        tree, change = _change_of(root, name)
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert (_line(text, "tier"), _line(text, "stage")) == ("2", "plan"), text
        assert _line(text, "depends_on") == "[009]", text
        assert factory._scaffold((change / "spec.md").read_text(encoding="utf-8"))
        assert not (change / "runs" / "spec-draft.md").exists()
        code, out = _run(capsys, factory.cmd_hold, tree, number, "009")
        assert code == 0, out
        assert factory.held(change) == ["009"]
        code, out = _run(capsys, factory.cmd_start, tree, number, "build")
        assert out["hold"] and out["hold"]["on"] == ["009"] and out["spec"] is True, out

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory.py")
    s = p.read_text()
    start = s.index("def test_a_held_question_puts_the_hold_first_in_four_answers_at_most")
    end = s.index("def test_nothing_waiting_leaves_the_question_as_it_was")
    new = '''OLD_HOLD = "starts no agent"
    APPROVES = (
        "once they have all closed, this answer starts {what} with no second question; it stops and "
        "asks instead if fresh can't bring the change up to date, if the base branch's factory config "
        "or gate has changed, or if a change it waits on was dropped."
    )


    def test_a_held_question_approves_the_run(tmp_path, capsys) -> None:
        """303 R1 (291 R3): on each of the four forms the hold comes first, worded as approving the
        run (`yes, build once …`, or `yes, draft the spec once …` with `spec_on_release`), `yes`
        second, the rest in their order, cut to four; the plain hold is last on `typed`; the hold
        names what it approves and the run's digest."""
        root = _host(tmp_path)
        _open(root, "288-open-one")
        tree = _open(root, "008-reopen-drafts", "plan", 1, depends="[288]")
        out = _waits(capsys, tree)
        hold = out["hold"]
        run = factory.run_digest(factory._run_fields(tree, 1), None, [])
        assert hold == {"on": ["288"], "answer": "yes, build once 288 land",
                        "plain": "hold until 288 land, then ask me",
                        "typed": ["hold until 288 land, then ask me"], "first": True,
                        "approves": "build", "run": run}, hold  # fmt: skip
        assert out["question"].startswith(
            "008-reopen-drafts waits on 288-open-one (depends_on), not yet closed: the hold sets 288 "
            "on its depends_on:; " + APPROVES.format(what="this run") + " Or run the factory on "
            "008-reopen-drafts: the builder plans and builds it"
        ), out["question"]
        assert OLD_HOLD not in out["question"]
        assert _answers(out["question"]) == [
            "yes, build once 288 land", "yes", "change the reviewers or rounds", "no"]  # fmt: skip

        root = _host(tmp_path / "spec")
        _open(root, "288-open-one")
        tree = _open(root, "008-reopen-drafts", "plan", 2, depends="[288]")
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        _write(folder / "spec.md", "# spec\\n\\n<Numbered requirements.>\\n<Design.>\\n")
        _write(folder / "runs" / "spec-draft.md", SPEC)
        out = _waits(capsys, tree)
        assert out["spec"] and out["question"].startswith("008-reopen-drafts waits on 288"), out
        assert "Or write this spec and run the factory on 008-reopen-drafts" in out["question"]
        assert OLD_HOLD not in out["question"]
        assert _answers(out["question"]) == [
            "yes, build once 288 land",
            "yes",
            "revise a requirement",
            "change the reviewers or rounds",
        ]
        # The spec is written before the hold, so the hold approves the build.
        assert out["hold"]["typed"] == ["no", "hold until 288 land, then ask me"], out["hold"]
        assert out["hold"]["approves"] == "build"
        assert out["hold"]["run"] == factory.run_digest(factory._run_fields(tree, 2), None, [])

        for tier, last, typed in ((2, "revise a requirement", "change the tier"),
                                  (1, "change the tier", "no")):  # fmt: skip
            start = _seed_start(tier)
            plain = factory.seed_question(start, None, [], None, "self", "local")
            question, hold = factory.held_question(
                plain, WAITS, "NNN-keep-drafts", seed=True, run="abc"
            )
            assert question.startswith(
                "NNN-keep-drafts waits on 288-open-one (depends_on) and 290-edits-script (edits "
                f"{SCRIPT}), not yet closed: the hold still opens the change (its number, worktree, "
                "issue and setup, and a Tier 2's spec), sets 288 and 290 on its depends_on:; "
                + APPROVES.format(what="this run") + " Or open 2026-12-07-8 as Tier"
            ), question
            assert _answers(question) == [
                "yes, build once 288 and 290 land",
                "yes",
                "edit the intent",
                last,
            ]
            assert hold == {"on": ["288", "290"], "answer": "yes, build once 288 and 290 land",
                            "plain": "hold until 288 and 290 land, then ask me",
                            "typed": [typed, "hold until 288 and 290 land, then ask me"],
                            "first": True, "approves": "build", "run": "abc"}  # fmt: skip

        plain = factory.seed_question(_seed_start(2), None, [], None, "self", "local")
        question, hold = factory.held_question(
            plain, WAITS[:1], "NNN-keep-drafts", seed=True, spec_on_release=True, run="abc"
        )
        assert APPROVES.format(
            what="only the spec-writer, whose draft is still shown and asked,"
        ) in question, question
        assert OLD_HOLD not in question
        assert _answers(question) == [
            "yes, draft the spec once 288 land", "draft the spec now", "edit the intent",
            "change the tier"]  # fmt: skip
        assert hold["approves"] == "spec" and hold["run"] == "abc", hold
        assert hold["typed"] == ["hold until 288 land, then ask me"], hold

        # No wait in the same code: the hold is typed only, the plain hold after it.
        question, hold = factory.held_question(
            plain, [{"change": "290-edits-script", "why": "edits x", "hold": False}],
            "NNN-keep-drafts", seed=True, run="abc",
        )  # fmt: skip
        assert hold["first"] is False and hold["typed"][-2:] == [
            "yes, build once 290 land", "hold until 290 land, then ask me"], hold  # fmt: skip
        assert OLD_HOLD not in question


    RUN_FIELDS = {
        "tier": 2, "reviewers": ["code"], "rounds": 3,
        "light": {"reviewers": ["code"], "rounds": 2, "chosen": False},
        "models_at": {"full": {"builder": "opus"}, "light": {"builder": "opus"}},
        "max_runs": 20, "mode": "auto", "ui": {}, "change": "ignored", "head": "ignored",
    }  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize("field", [
        "tier", "check", "sensitive", "reviewers", "rounds", "light", "models_at", "max_runs", "mode",
        "ui",
    ])  # fmt: skip
    def test_the_run_digest_names_every_field_the_question_names(field) -> None:
        """303 R2: a change to any one field the question and preview name changes the digest; a field
        they don't name changes nothing, and neither does key order."""
        check, sensitive = "./check.sh", ["scripts/"]
        digest = factory.run_digest(RUN_FIELDS, check, sensitive)
        assert len(digest) == 64
        other = {"tier": 1, "reviewers": ["code", "test"], "rounds": 2,
                 "light": {**RUN_FIELDS["light"], "rounds": 1},
                 "models_at": {"full": {"builder": "sonnet"}, "light": {"builder": "opus"}},
                 "max_runs": 21, "mode": "acceptEdits", "ui": {"serve": "npm run dev"}}  # fmt: skip
        if field == "check":
            assert factory.run_digest(RUN_FIELDS, "make check", sensitive) != digest
        elif field == "sensitive":
            assert factory.run_digest(RUN_FIELDS, check, ["docs/"]) != digest
        else:
            assert factory.run_digest({**RUN_FIELDS, field: other[field]}, check, sensitive) != digest
        rest = {**RUN_FIELDS, "change": "other", "head": "abc"}
        assert factory.run_digest(dict(reversed(list(rest.items()))), check, sensitive) == digest


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    grep -n "^def test_a_held_question\|^def test_the_run_digest" tests/test_factory.py
Exit: 0
Output:
    227:def test_a_held_question_approves_the_run(tmp_path, capsys) -> None:
    333:def test_the_run_digest_names_every_field_the_question_names(field) -> None:

### Call 30

Command:
    uv run --group dev pytest -q tests/test_factory.py -k "held_question_approves or run_digest" 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_factory.py::test_the_run_digest_names_every_field_the_question_names[models_at]
    FAILED tests/test_factory.py::test_the_run_digest_names_every_field_the_question_names[max_runs]
    FAILED tests/test_factory.py::test_the_run_digest_names_every_field_the_question_names[mode]
    FAILED tests/test_factory.py::test_the_run_digest_names_every_field_the_question_names[ui]
    11 failed, 32 deselected in 10.20s

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''def load_config(root: Path) -> tuple[dict, list[str]]:
        """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
        never quietly ignored: a reviewer spelled `secruity` would otherwise never run."""'''
    new = '''def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
        """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
        never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
        that is the file's text, read in place of this checkout's (`_run_fields()`)."""'''
    assert old in s; s = s.replace(old, new)
    old = '''    path = root / CONFIG_FILE
        if not path.is_file():
            return cfg, warnings
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))'''
    new = '''    path = root / CONFIG_FILE
        if text is None:
            if not path.is_file():
                return cfg, warnings
            text = path.read_text(encoding="utf-8")
        try:
            data = tomllib.loads(text)'''
    assert old in s; s = s.replace(old, new)

    old = '''def build_question(start: dict, check: str | None, sensitive: list[str]) -> str:'''
    new = '''# The fields of a run a build's yes approves, as its question and preview name them (303 R2): with
    # the base branch's `[commands] check` and `[review] sensitive`, `run_digest()` hashes them.
    RUN_KEYS = ("tier", "reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui")


    def run_digest(start: dict, check: str | None, sensitive: list[str]) -> str:
        """The SHA-256 of the run a yes approves (303 R2): a canonical JSON, keys sorted, of
        `start`'s `RUN_KEYS`, the gate `check` and the `sensitive` list. Any other field of `start`
        (the change, its head) changes nothing."""
        row = {k: start.get(k) for k in RUN_KEYS} | {"check": check, "sensitive": list(sensitive)}
        canon = json.dumps(row, sort_keys=True, ensure_ascii=False, default=str)
        return hashlib.sha256(canon.encode("utf-8")).hexdigest()


    def _run_fields(root: Path, tier: int | None) -> dict:
        """The run's `RUN_KEYS` for a change of `tier`, from the base branch's `factory.toml` alone,
        so a change and the seed it opened as read the same run, and a run approved before a fresh
        reads the base branch's config as a run started after it would."""
        base = _base(root)
        text = (_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") if base else None) or ""
        cfg, _ = load_config(root, text=text)
        return {
            "tier": tier, "reviewers": cfg["reviewers"], "rounds": cfg["rounds"],
            "light": {**cfg["light"], "reviewers": light_reviewers(cfg, tier)},
            "models_at": {
                level: {role: model_for(role, cfg, tier, level) for role in ROLES}
                for level in ("light", "full")
            },
            "max_runs": max_runs(cfg), "mode": cfg["mode"], "ui": cfg["ui"],
        }  # fmt: skip


    def build_question(start: dict, check: str | None, sensitive: list[str]) -> str:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    grep -n "^import\|^from" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    105:from __future__ import annotations
    107:import argparse
    108:import fnmatch
    109:import getpass
    110:import hashlib
    111:import importlib.util
    112:import json
    113:import keyword
    114:import os
    115:import re
    116:import shlex
    117:import shutil
    118:import socket
    119:import stat
    120:import subprocess
    121:import sys
    122:import tempfile
    123:import time
    124:import tomllib
    125:import uuid

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    start = s.index("def held_question(")
    end = s.index("def build_preview(")
    new = '''def held_question(
        question: str, waits: list[dict], who: str, seed: bool, spec_on_release: bool = False,
        run: str | None = None,
    ) -> tuple[str, dict]:  # fmt: skip
        """`question` with the hold, and the `hold` its yes runs: `on`, the numbers it waits on, in
        order; `answer`, `yes, build once <on> land` (`yes, draft the spec once <on> land` with
        `spec_on_release`), the hold that approves the run (303 R1); `plain`, `hold until <on> land,
        then ask me`, the hold that approves nothing and asks again; `typed`, each answer the dialog
        leaves out, still taken when typed, `plain` last; `first`, whether the hold is the first
        answer; `approves`, `build` or `spec`; and `run`, the digest of the run it approves
        (`run_digest()`), which `hold --run` checks.

        With any wait that holds (302 R6, `depends_on` or the same code), the hold is first (291 R3),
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
        first, and `answer` only on `typed`."""
        body, _, answers = question.rpartition(" (")
        holding = [w for w in waits if w.get("hold", True)] or (waits if spec_on_release else [])
        first = bool(holding)
        held_on = holding or waits
        on = [DIR_RE.match(w["change"]).group(1) for w in held_on]
        approves = "spec" if spec_on_release else "build"
        verb = "draft the spec" if spec_on_release else "build"
        answer = f"yes, {verb} once {_listed(on)} land"
        plain_hold = f"hold until {_listed(on)} land, then ask me"
        plain = answers.rstrip(")").split(" / ")
        if spec_on_release:
            shown = [answer, "draft the spec now", "edit the intent", "change the tier"]
        elif first:
            shown = [answer, "yes", *(a for a in plain if a != "yes")]
        else:
            shown = plain
        items = _listed([f"{w['change']} ({wait_text(w)})" for w in held_on])
        if spec_on_release:
            opens = (
                "still opens the change (its number, worktree, issue and setup) with no spec, held "
                "at stage: plan, its spec drafted when the hold is released, "
            )
        elif seed:
            opens = (
                "still opens the change (its number, worktree, issue and setup, and a Tier 2's spec), "
            )
        else:
            opens = ""
        what = (
            "only the spec-writer, whose draft is still shown and asked,"
            if spec_on_release
            else "this run"
        )
        sets = (
            f"the hold {opens}sets {_listed(on)} on its depends_on:; once they have all closed, this "
            f"answer starts {what} with no second question; it stops and asks instead if fresh can't "
            "bring the change up to date, if the base branch's factory config or gate has changed, "
            "or if a change it waits on was dropped."
        )
        hold = {"on": on, "answer": answer, "plain": plain_hold, "first": first,
                "approves": approves, "run": run}  # fmt: skip
        if not first:
            clause = (
                f"{who} overlaps {items}, not yet closed, but not in the same code: the landing train "
                f"absorbs that. Typed, `{answer}` holds it instead: {sets}"
            )
            hold["typed"] = [*shown[4:], answer, plain_hold]
            return f"{clause} {body} ({' / '.join(shown[:4])})", hold
        clause = f"{who} waits on {items}, not yet closed: {sets}"
        if rest := [w for w in waits if w not in holding]:
            others = _listed([f"{w['change']} ({wait_text(w)})" for w in rest])
            clause += (
                f" It also overlaps {others}, not in the same code: the landing train absorbs that."
            )
        hold["typed"] = [*shown[4:], plain_hold]
        return f"{clause} Or {body[:1].lower()}{body[1:]} ({' / '.join(shown[:4])})", hold


    '''
    s = s[:start] + new + s[end:]

    old = '''        if out["waits_on"] and fresh and not out.get(REASK):
                out["question"], out["hold"] = held_question(
                    out["question"], out["waits_on"], folder.name, seed=False
                )'''
    new = '''        if out["waits_on"] and fresh and not out.get(REASK):
                run = run_digest(_run_fields(root, tier), check, _sensitive(root, base))
                out["question"], out["hold"] = held_question(
                    out["question"], out["waits_on"], folder.name, seed=False, run=run
                )'''
    assert old in s; s = s.replace(old, new)
    old = '''        out["question"], out["hold"] = held_question(
                out["question"], out["waits_on"], f"NNN-{out['slug']}", seed=True,
                spec_on_release=hold_only,
            )  # fmt: skip'''
    new = '''        run = run_digest(_run_fields(main, tier), check, _sensitive(main, base))
            out["question"], out["hold"] = held_question(
                out["question"], out["waits_on"], f"NNN-{out['slug']}", seed=True,
                spec_on_release=hold_only, run=run,
            )  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory.py -k "held_question_approves or run_digest" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed, 32 deselected in 2.59s

### Call 33

Command:
    uv run --group dev pytest -q -n 8 tests/test_factory.py tests/test_factory_seed.py 2>&1 | grep -E "FAILED|passed|failed|Error" | head -20
Exit: 0
Output:
    E       AssertionError: 008-reopen-drafts waits on 288-open-one (edits src/run_state.py: src/run_state.py +1 -1 of 6 lines, same code: named_fn), not yet closed: the hold sets 288 on its depends_on:; once they have all closed, this answer s
    tests/test_factory.py:817: AssertionError
    E       AssertionError: {'on': ['288'], 'answer': 'yes, build once 288 land', 'plain': 'hold until 288 land, then ask me', 'first': False, ...}
    tests/test_factory.py:838: AssertionError
    E       AssertionError: {'on': ['009'], 'answer': 'yes, draft the spec once 009 land', 'plain': 'hold until 009 land, then ask me', 'first': True, ...}
    tests/test_factory_seed.py:1482: AssertionError
    FAILED tests/test_factory.py::test_a_mixed_wait_holds_only_on_the_same_code
    FAILED tests/test_factory.py::test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed
    FAILED tests/test_factory_seed.py::test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec
    3 failed, 102 passed in 26.61s

### Call 34

Command:
    sed -n 800,850p tests/test_factory.py
Exit: 0
Output:
        """302 R9: with waits and none in the same code, `hold` is still given, `first` false: the
        question names each overlap with its measure, says the train absorbs it and that typing
        `hold.answer` holds instead, then asks the plain question with its answers as they were,
        `yes` first; the preview opens with a `Waits on:` line, for a change and for a seed."""
        [wait] = _wait(tmp_path, capsys, SAME, EDIT_OTHER)
        tree = tmp_path / "host" / ".claude" / "worktrees" / "008-reopen-drafts"
        out = _waits(capsys, tree)
        hold = out["hold"]
        assert hold == {"on": ["288"], "answer": "yes, hold until 288 land",
                        "typed": ["yes, hold until 288 land"], "first": False}, hold  # fmt: skip
        plain = factory.build_question(out, None, [])
        assert _answers(out["question"]) == _answers(plain) and _answers(plain)[0] == "yes"
        assert out["question"].endswith(plain), out["question"]
        measure = factory.wait_text(wait)
        assert out["question"].startswith(
            f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, but not in the "
            "same code: the landing train absorbs that. Typed, `yes, hold until 288 land` holds it "
            "instead: the hold sets 288 on its depends_on: and starts no agent. "
        ), out["question"]
        assert out["preview"].startswith(f"Waits on: 288-open-one ({measure})\n"), out["preview"]

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory.py")
    s = p.read_text()
    old = '''    assert _answers(out["question"])[:2] == ["yes, hold until 288 land", "yes"], out["question"]'''
    new = '''    assert _answers(out["question"])[:2] == ["yes, build once 288 land", "yes"], out["question"]'''
    assert old in s; s = s.replace(old, new)
    old = '''    assert hold == {"on": ["288"], "answer": "yes, hold until 288 land",
                        "typed": ["yes, hold until 288 land"], "first": False}, hold  # fmt: skip'''
    new = '''    plain_hold = "hold until 288 land, then ask me"
        run = factory.run_digest(factory._run_fields(tree, 2), None, [])
        assert hold == {"on": ["288"], "answer": "yes, build once 288 land", "plain": plain_hold,
                        "typed": ["yes, build once 288 land", plain_hold], "first": False,
                        "approves": "build", "run": run}, hold  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    old = '''        "same code: the landing train absorbs that. Typed, `yes, hold until 288 land` holds it "
            "instead: the hold sets 288 on its depends_on: and starts no agent. "'''
    new = '''        "same code: the landing train absorbs that. Typed, `yes, build once 288 land` holds it "
            "instead: the hold sets 288 on its depends_on:; " + APPROVES.format(what="this run") + " "'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    p = Path("tests/test_factory_seed.py")
    s = p.read_text()
    old = '''    assert out["hold"]["on"] == ["009"] and out["hold"]["typed"] == [], out["hold"]'''
    new = '''    assert out["hold"]["on"] == ["009"] and out["hold"]["approves"] == "spec", out["hold"]
        assert out["hold"]["typed"] == ["hold until 009 land, then ask me"], out["hold"]'''
    assert old in s; s = s.replace(old, new)
    old = '''        "(yes, hold until 009 land / draft the spec now / edit the intent / change the tier)"'''
    new = '''        "(yes, draft the spec once 009 land / draft the spec now / edit the intent / change the "
            "tier)"'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 8 tests/test_factory.py tests/test_factory_seed.py 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_factory.py::test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed
    1 failed, 104 passed in 31.36s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_factory.py -k small_overlap 2>&1 | grep -E "^E" | head -5; grep -n "^def _code_host" -A12 tests/test_factory.py | head -20
Exit: 0
Output:
    E       AssertionError: {'on': ['288'], 'answer': 'yes, build once 288 land', 'plain': 'hold until 288 land, then ask me', 'first': False, ...}
    E       assert (['yes, build ... then ask me'] == ['yes, build once 288 land']
    E
    E         Left contains one more item: 'hold until 288 land, then ask me'
    E         Use -v to get more diff)
    623:def _code_host(tmp_path: Path, sensitive: str = "", extra: dict[str, bytes] | None = None) -> Path:
    624-    """`_host()` with two code files and a guide of sections on `main`, `extra` files (path to
    625-    bytes) beside them, and `sensitive` as its `[review] sensitive` when given."""
    626-    root = _host(tmp_path)
    627-    _write(root / "src" / "run_state.py", RUN_STATE)
    628-    _write(root / "src" / "evidence.py", EVIDENCE)
    629-    _write(root / "docs" / "guide.md", GUIDE)
    630-    for rel, data in (extra or {}).items():
    631-        (root / rel).parent.mkdir(parents=True, exist_ok=True)
    632-        (root / rel).write_bytes(data)
    633-    if sensitive:
    634-        _write(root / ".sdlc" / "config.toml", f'[review]\nsensitive = ["{sensitive}"]\n')
    635-    _git(root, "add", "-A")

### Call 37

Command:
    sed -n 855,880p tests/test_factory.py
Exit: 0
Output:
        assert "the hold still opens the change" in question, question
        draft = INTENT.format(id="NNN", slug="keep-drafts", tier=1, stage="plan", depends="",
                              problem="Keep them.")  # fmt: skip
        preview = factory.seed_preview(draft, None, _seed_start(1), None, waits=[wait])
        assert preview.startswith(f"Waits on: 288-open-one ({measure})\n"), preview


    @pytest.mark.portable
    def test_the_hold_rule_is_stated_where_it_is_read() -> None:
        """302 R11: `waits_on()`'s docstring, the build skill and the factory README say a hold is
        first only for the same code, and the skill says what `hold.first` false asks."""
        root = Path(__file__).resolve().parents[1] / "plugins" / "factory"
        skill = (root / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
        readme = (root / "README.md").read_text(encoding="utf-8")
        doc = " ".join(factory.waits_on.__doc__.split())
        for name in ("named_symbols()", "symbol_spans()", "layout_only", "same code"):
            assert name in doc, name
        flat = " ".join(skill.split())
        assert "same code" in flat and "hold.first" in flat, "the build skill"
        assert "same code" in " ".join(readme.split()), "the factory README"

### Call 38

Command:
    uv run --group dev pytest -q tests/test_factory.py -k small_overlap 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 42 deselected in 3.94s

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory.py")
    s = p.read_text()
    old = '''@pytest.mark.parametrize("case", ["autopilot", "no change", "stage", "empty", "itself",
                                      "closed", "dropped", "unknown"])  # fmt: skip
    def test_hold_refuses(tmp_path, capsys, monkeypatch, case) -> None:
        """R7: each case refuses, writing nothing; an id `start` wouldn't wait on now says to run
        `start` again."""
        tree = _held_tree(tmp_path, stage="build" if case == "stage" else "design")
        root = tmp_path / "host"
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        ident, on = "008", "290"
        if case == "autopilot":
            monkeypatch.setattr(factory, "autopilot_running", lambda root: True)'''
    new = '''@pytest.mark.parametrize("case", [
        "autopilot", "autopilot-approves", "autopilot-release", "autopilot-wait", "no change", "stage",
        "empty", "itself", "closed", "dropped", "unknown", "run changed", "approves without run",
        "run without approves", "approves off its stage", "build at plan",
    ])  # fmt: skip
    def test_hold_refuses(tmp_path, capsys, monkeypatch, case) -> None:
        """291 R7: each case refuses, writing nothing; an id `start` wouldn't wait on now says to run
        `start` again. 303 R3: an approving hold whose run changed since it was shown, or whose
        approval doesn't fit the change's stage, is refused too. 303 R12: every form of `hold` is
        refused under a live autopilot run."""
        stage = {"stage": "build", "approves off its stage": "plan"}.get(case, "design")
        tree = _held_tree(tmp_path, stage=stage)
        root = tmp_path / "host"
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        ident, on = "008", "290"
        run = factory.run_digest(factory._run_fields(tree, 2), None, [])
        kw: dict = {}
        if case.startswith("autopilot"):
            monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
            kw = {"autopilot-approves": {"approves": "build", "run": run},
                  "autopilot-release": {"release": True},
                  "autopilot-wait": {"wait": True}}.get(case, {})  # fmt: skip
            if kw.get("release") or kw.get("wait"):
                on = None
        elif case == "run changed":
            kw = {"approves": "build", "run": "0" * 64}
        elif case == "approves without run":
            kw = {"approves": "build"}
        elif case == "run without approves":
            kw = {"run": run}
        elif case == "approves off its stage":
            kw = {"approves": "build", "run": run}
        elif case == "build at plan":
            kw = {"approves": "spec", "run": run}'''
    assert old in s; s = s.replace(old, new)
    old = '''    files = _files(folder)
        code, out = _run(capsys, factory.cmd_hold, tree, ident, on)
        assert code == 1 and out["refusals"], out
        assert _files(folder) == files, "a refusal writes nothing"
        if case in ("closed", "dropped", "unknown"):
            assert "run start 008 again" in out["refusals"][0], out'''
    new = '''    files = _files(folder)
        code, out = _run(capsys, lambda *a: factory.cmd_hold(*a, **kw), tree, ident, on)
        assert code == 1 and out["refusals"], out
        assert _files(folder) == files, "a refusal writes nothing"
        if case in ("closed", "dropped", "unknown", "run changed"):
            assert "run start 008 again" in out["refusals"][0], out
        if case == "run changed":
            assert "the run changed since it was shown" in out["refusals"][0], out


    def _approved(tmp_path: Path, capsys, on: str = "288", stage: str = "design") -> tuple:
        """`_held_tree()` held on `on` by the hold `start` offered, its run approved: the host, the
        change's checkout and folder, and `start`'s `hold`."""
        tree = _held_tree(tmp_path, depends=f"[{on}]", stage=stage)
        hold = _waits(capsys, tree)["hold"]
        code, out = _run(capsys, factory.cmd_hold, tree, "008", on, hold["approves"], hold["run"])
        assert code == 0, out
        return tmp_path / "host", tree, tree / ".sdlc" / "work" / "008-reopen-drafts", hold


    def test_an_approving_hold_records_its_run_and_is_vouched(tmp_path, capsys) -> None:
        """303 R3: `hold --approves --run` writes `HELD:`, `SINCE:`, `APPROVES:` and `RUN:`, vouched
        by the records ledger; a rerun with the same ids, approval and run changes no byte; without
        `--approves` the record is 291's two lines."""
        root, tree, folder, hold = _approved(tmp_path, capsys)
        lines = (folder / "runs" / "held.md").read_text(encoding="utf-8").splitlines()
        assert lines[0] == "HELD: 288" and lines[1].startswith("SINCE: 20"), lines
        assert lines[2:] == ["APPROVES: build", f"RUN: {hold['run']}"], lines
        assert factory.vouched(tree, folder, folder / "runs" / "held.md")
        assert factory.held(folder) == ["288"] and factory.held_approves(folder) == "build"
        files = _files(folder)
        code, out = _run(capsys, factory.cmd_hold, tree, "008", "288", "build", hold["run"])
        assert code == 0 and _files(folder) == files, "a rerun changes no byte"

        tree = _held_tree(tmp_path / "plain")
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        code, out = _run(capsys, factory.cmd_hold, tree, "008", "288")
        assert code == 0, out
        lines = (folder / "runs" / "held.md").read_text(encoding="utf-8").splitlines()
        assert len(lines) == 2 and lines[0] == "HELD: 288", lines
        assert factory.held_approves(folder) is None


    def test_a_hold_from_before_asks_again(tmp_path, capsys) -> None:
        """303 R4: a record in 291's two-line form approves nothing: `start` gives `released: null`
        and the question it gives today, while the wait is open and once it has closed."""
        tree = _held_tree(tmp_path)
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        _write(folder / "runs" / "held.md", "HELD: 288\\nSINCE: 2026-12-07T05:00:00Z\\n")
        out = _waits(capsys, tree)
        assert out["released"] is None and out["hold"]["on"] == ["288"], out
        assert out["question"].startswith("008-reopen-drafts waits on 288-open-one"), out["question"]
        _close(tmp_path / "host", "288-open-one")
        out = _waits(capsys, tree)
        assert out["released"] is None and out["hold"] is None, out
        assert out["question"] == factory.build_question(out, None, [])'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 8 tests/test_factory.py -k "hold_refuses or approving_hold or from_before" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_factory.py::test_an_approving_hold_records_its_run_and_is_vouched
    FAILED tests/test_factory.py::test_a_hold_from_before_asks_again - KeyError: ...
    10 failed, 8 passed in 2.92s

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()

    # 1. Record regexes and readers.
    old = '''HELD = Path("runs") / "held.md"
    HELD_RE = re.compile(r"^HELD: (.+?)\\s*$")
    # Where a hold may start: a change no builder has started.'''
    new = '''HELD = Path("runs") / "held.md"
    HELD_RE = re.compile(r"^HELD: (.+?)\\s*$")
    # An approving hold (303): what its yes approves, the digest of the run it approved
    # (`run_digest()`), and when `hold --release` spent it. `factory_records.py` copies the first and
    # the last, pinned.
    SINCE_RE = re.compile(r"^SINCE: (\\S+)\\s*$")
    APPROVES_RE = re.compile(r"^APPROVES: (build|spec)\\s*$")
    RUN_RE = re.compile(r"^RUN: ([0-9a-f]{64})\\s*$")
    RELEASED_RE = re.compile(r"^RELEASED: (\\S+)\\s*$")
    # How often `hold --wait` reads what the hold waits on, and the most it waits in one call (under
    # the two hours a background command may run): past it, it prints the reading, still waiting.
    HOLD_POLL = 30
    HOLD_WAIT = 6600
    # Where a hold may start: a change no builder has started.'''
    assert old in s; s = s.replace(old, new)

    old = '''def depends_ids(text: str) -> list[str]:'''
    new = '''def held_record(folder: Path) -> dict | None:
        """`runs/held.md` read whole (303): `on`, the ids it waits on; `since`; `approves`, `build`,
        `spec` or None for a plain hold; `run`, the approved run's digest; `released`, the stamp
        `hold --release` wrote, or None; and `text`. None without a record with a `HELD:` line."""
        try:
            text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        on = held(folder)
        if on is None:
            return None
        found: dict = {"on": on, "text": text}
        for key, regex in (("since", SINCE_RE), ("approves", APPROVES_RE), ("run", RUN_RE),
                           ("released", RELEASED_RE)):  # fmt: skip
            found[key] = next((m.group(1) for m in map(regex.match, text.splitlines()) if m), None)
        return found


    def held_approves(folder: Path) -> str | None:
        """What an unspent hold approves (303 R9): `build` or `spec`, from its `APPROVES:` line, or
        None for a plain hold, one with no `HELD:` line, or one `hold --release` spent."""
        try:
            text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        lines = text.splitlines()
        if not any(HELD_RE.match(x) for x in lines) or any(RELEASED_RE.match(x) for x in lines):
            return None
        return next((m.group(1) for m in map(APPROVES_RE.match, lines) if m), None)


    def depends_ids(text: str) -> list[str]:'''
    assert old in s; s = s.replace(old, new, 1)

    # 2. Split cmd_start.
    old = '''def cmd_start(root: Path, ident: str, purpose: str) -> int:
        """Whether a factory step may start on this change now, and what it will run with."""
        cfg, warnings = load_config(root)'''
    new = '''def cmd_start(root: Path, ident: str, purpose: str) -> int:
        """Whether a factory step may start on this change now, and what it will run with
        (`_start_out()`); with none refused, what the change closes, recorded in the ledger."""
        out, folder = _start_out(root, ident, purpose)
        if not out["refusals"]:
            # What the change closes, fixed before any agent can edit its intent (219).
            try:
                record_closes(root, folder)
            except OSError as e:
                out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}")
        return emit(out, 1 if out["refusals"] else 0)


    def _start_out(root: Path, ident: str, purpose: str) -> tuple[dict, Path | None]:
        """`start`'s reading, and the change folder, writing nothing: `hold --release`, `hold --wait`
        and the landing's `released_by()` read a change as `start` would."""
        cfg, warnings = load_config(root)'''
    assert old in s; s = s.replace(old, new)
    old = '''    folder, refusal = find_change(root, ident)
        if refusal:
            out["refusals"].append(refusal)
            return emit(out, 1)
        meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
        stage = meta.get("stage") or None
        out.update(change=folder.name, folder=str(folder), worktree=str(root), tier=tier, stage=stage)'''
    new = '''    folder, refusal = find_change(root, ident)
        if refusal:
            out["refusals"].append(refusal)
            return out, None
        meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
        stage = meta.get("stage") or None
        out.update(change=folder.name, folder=str(folder), worktree=str(root), tier=tier, stage=stage)'''
    assert old in s; s = s.replace(old, new)
    old = '''    out["waits_on"], out["hold"] = [], None
        if purpose == "build" and not out["refusals"]:'''
    new = '''    out["waits_on"], out["hold"], out["released"] = [], None, None
        if purpose == "build" and not out["refusals"]:'''
    assert old in s; s = s.replace(old, new)
    old = '''        waits = out["waits_on"] if out["hold"] else None
            spec = _upgraded_spec(root, folder) if out["upgraded"] else None
            out["preview"] = build_preview(out, check, spec, _sensitive(root, base), waits=waits)
        if not out["refusals"]:
            # What the change closes, fixed before any agent can edit its intent (219).
            try:
                record_closes(root, folder)
            except OSError as e:
                out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}")
        return emit(out, 1 if out["refusals"] else 0)'''
    new = '''        waits = out["waits_on"] if out["hold"] else None
            spec = _upgraded_spec(root, folder) if out["upgraded"] else None
            out["preview"] = build_preview(out, check, spec, _sensitive(root, base), waits=waits)
            # An approving hold, read only where a hold may stand; a spent one approves nothing.
            record = held_record(folder) if (tier, stage) in HOLDS else None
            if record and record["approves"] and not record["released"]:
                out["released"] = release_state(root, folder, out)
        return out, folder'''
    assert old in s; s = s.replace(old, new)

    # 3. release_state after waits_on.
    old = '''def cmd_start(root: Path, ident: str, purpose: str) -> int:'''
    new = '''def release_state(root: Path, folder: Path, start: dict) -> dict | None:
        """Whether an approving hold starts its run now (303 R5), from `runs/held.md` and `start`'s
        reading of the change (`_start_out()`): `approves`, `on`, `since`, `starts` and `why`, each
        condition that failed in words. `starts` only when the record is vouched, unspent (no
        `RELEASED:`), every id it waits on reads `closed`, no other change waits (`start` offers no
        new hold), the run as it stands has the approved digest, and the change is still where a hold
        may stand, with no restart, upgrade or reask. None for no record, or a plain one."""
        record = held_record(folder)
        if record is None or record["approves"] is None:
            return None
        why = []
        if not vouched(root, folder, folder / HELD):
            why.append(f"{HELD.as_posix()} isn't one the script wrote: the records ledger doesn't "
                       "vouch for it")  # fmt: skip
        if record["released"]:
            why.append(f"its yes was spent: released {record['released']}")
        base = start.get("base") or _base(root)
        waiting = []
        for each, state, name in dep_states(root, base, record["on"], folder.name) if base else []:
            if state == "waits":
                waiting.append(each)
            elif state == "dropped":
                why.append(f"{each} was dropped, not landed")
            elif state == "unknown":
                why.append(f"{each} names no open or closed change")
            elif state == "self":
                why.append(f"{each} names {folder.name} itself")
        if waiting:
            why.append(f"still waits on {_listed(waiting)}")
        new = [w for w in start.get("waits_on") or []
               if not any(names_change(w["change"], i) for i in record["on"])]  # fmt: skip
        if new and start.get("hold"):
            why.append("a new wait the yes didn't weigh: " + _listed(
                [f"{w['change']} ({wait_text(w)})" for w in new]))  # fmt: skip
        tier, stage = start.get("tier"), start.get("stage")
        if base is None or run_digest(_run_fields(root, tier), _base_check(root, base),
                                      _sensitive(root, base)) != record["run"]:  # fmt: skip
            why.append(
                "the run the yes approved is not the run that would start now: the base branch's "
                "factory config or gate changed"
            )
        if (tier, stage) not in HOLDS:
            why.append(f"{folder.name} is tier {tier} at stage: {stage}, past where a hold stands")
        if start.get("restart") or start.get("upgraded") or start.get(REASK):
            why.append(f"{folder.name} has a restart, an upgrade or a reask under way")
        return {"approves": record["approves"], "on": record["on"], "since": record["since"],
                "starts": not why, "why": why}  # fmt: skip


    def cmd_start(root: Path, ident: str, purpose: str) -> int:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    start = s.index("def cmd_hold(root: Path, ident: str, on: str) -> int:")
    end = s.index("# `sdlc.py`'s scaffold rule, copied (never imported)")
    new = '''def cmd_hold(
        root: Path, ident: str, on: str | None, approves: str | None = None, run: str | None = None,
        release: bool = False, wait: bool = False,
    ) -> int:  # fmt: skip
        """Hold change `ident` until the changes `on` names land (291 R6), after the person's yes:
        its `depends_on:` set to the union of its ids and `on`'s, ascending, by `set_depends()`, and
        `runs/held.md` written with them and a UTC stamp, unless it already says them. No agent, no
        host command, no git write, no stage moved. Refused, writing nothing (R7), under a live
        autopilot run, for no such change, outside a fresh start (`HOLDS`), for no id, an id naming
        the change itself, or one `start` wouldn't wait on now (`dep_states()`).

        With `approves` (303 R3), the hold's answer approved the run `start` showed: the record adds
        `APPROVES:` (`build`, or `spec` for a Tier 2 at `stage: plan`, whose spec-writer alone it
        starts) and `RUN:`, `run`, which must be `run_digest()` of the run as it stands, and the
        records ledger vouches for it before it is written (`_vouch()`). Refused, writing nothing,
        for a `run` that isn't, `approves` without `run` or `run` without `approves`, and an approval
        off its stage. `release` (R6) spends an approving hold whose `release_state()` says it starts,
        adding `RELEASED:`, vouched, and refuses otherwise, naming why; `wait` (R7) waits it out
        (`hold_wait()`). Every form is refused under autopilot (R12)."""
        if autopilot_running(root):
            return emit({"refusals": ["a hold is the person's answer: never under autopilot"]}, 1)
        if release or wait:
            if on or approves or run or (release and wait):
                why = "--release and --wait each stand alone: no --on, --approves or --run"
                return emit({"refusals": [why]}, 1)
            return hold_wait(root, ident) if wait else hold_release(root, ident)
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        intent = folder / "intent.md"
        text = intent.read_text(encoding="utf-8")
        meta = frontmatter(text)
        tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
        stage = meta.get("stage")
        out: dict = {"change": folder.name, "refusals": []}
        if (tier, stage) not in HOLDS:
            allowed = " or ".join(f"tier {t} at stage: {s}" for t, s in sorted(HOLDS))
            out["refusals"].append(
                f"a hold is for {allowed}, before any builder; {folder.name} is tier {tier} at "
                f"stage: {stage}"
            )
        if bool(approves) != bool(run):
            out["refusals"].append(
                "--approves and --run go together: the run start showed, and what its yes approves"
            )
        elif approves == "spec" and (tier, stage) != (2, "plan"):
            out["refusals"].append(
                f"--approves spec is for a Tier 2 at stage: plan, whose spec is drafted once the hold "
                f"is released; {folder.name} is tier {tier} at stage: {stage}"
            )
        elif approves == "build" and (tier, stage) == (2, "plan"):
            out["refusals"].append(
                f"--approves build needs the spec written first: {folder.name} is a Tier 2 at "
                "stage: plan (write-spec, then stage design, then hold)"
            )
        ids = DEP_ID_RE.findall(on or "")
        base = _base(root)
        if not ids:
            out["refusals"].append("--on names no change to wait on")
        elif base is None:
            out["refusals"].append("no base branch: set [git] base in .sdlc/config.toml")
        if out["refusals"]:
            return emit(out, 1)
        if run and run != run_digest(_run_fields(root, tier), _base_check(root, base),
                                     _sensitive(root, base)):  # fmt: skip
            out["refusals"].append(f"the run changed since it was shown: run start {ident} again")
            return emit(out, 1)
        waited = []
        for each, state, name in dep_states(root, base, ids, folder.name):
            if state == "waits":
                waited.append(DIR_RE.match(name).group(1))
            elif state == "self":
                out["refusals"].append(f"{each} names {folder.name} itself")
            else:
                what = {"closed": f"{name} has closed", "dropped": f"{name} was dropped"}.get(
                    state, "no open change"
                )
                out["refusals"].append(
                    f"{each} names {what}: nothing to wait on; run start {ident} again"
                )
        if out["refusals"]:
            return emit(out, 1)
        merged: dict[int, str] = {}
        for each in [*depends_ids(text), *waited]:
            merged.setdefault(_id_key(each), each)
        ids = [merged[k] for k in sorted(merged)]
        held_text = set_depends(text, ids)
        record = folder / HELD
        now = held_record(folder)
        want = (ids, approves, run, None)
        body = None
        if now is None or (now["on"], now["approves"], now["run"], now["released"]) != want:
            body = f"HELD: {', '.join(ids)}\\nSINCE: {_stamp_of(_clock())}\\n"
            if approves:
                body += f"APPROVES: {approves}\\nRUN: {run}\\n"
                try:
                    _vouch(root, folder, record, body)
                except OSError as e:
                    why = f"couldn't vouch for {HELD.as_posix()}, so wrote nothing: {e}"
                    return emit({**out, "refusals": [why]}, 1)
        if held_text != text:
            intent.write_text(held_text, encoding="utf-8", newline="\\n")
        if body is not None:
            record.parent.mkdir(parents=True, exist_ok=True)
            record.write_text(body, encoding="utf-8", newline="\\n")
        out.update(depends_on=ids, held=record.relative_to(root).as_posix(), approves=approves)
        return emit(out)


    def hold_release(root: Path, ident: str) -> int:
        """`hold --release` (303 R6): spend an approving hold on the one run it approved, adding
        `RELEASED: <UTC stamp>`, vouched before it is written, only when `release_state()` says it
        starts; refused otherwise, writing nothing, naming each `why`."""
        start, folder = _start_out(root, ident, "build")
        if start["refusals"]:
            return emit({"change": start["change"], "refusals": start["refusals"]}, 1)
        out: dict = {"change": folder.name}
        state = release_state(root, folder, start)
        if state is None:
            why = f"{HELD.as_posix()} approves no run: a plain hold asks again at start"
            return emit({**out, "refusals": [why]}, 1)
        if not state["starts"]:
            return emit({**out, "released": state, "refusals": state["why"]}, 1)
        text = held_record(folder)["text"]
        stamp = _stamp_of(_clock())
        text = (text if text.endswith("\\n") else text + "\\n") + f"RELEASED: {stamp}\\n"
        path = folder / HELD
        try:
            _vouch(root, folder, path, text)
        except OSError as e:
            why = f"couldn't vouch for {HELD.as_posix()}, so wrote nothing: {e}"
            return emit({**out, "refusals": [why]}, 1)
        path.write_text(text, encoding="utf-8", newline="\\n")
        return emit({**out, "approves": state["approves"], "on": state["on"], "released": stamp})


    def _pause(seconds: float) -> None:
        """Sleep `seconds`: `hold --wait`'s one pause, which the tests stand in for."""
        time.sleep(max(0.0, seconds))


    def hold_wait(root: Path, ident: str) -> int:
        """`hold --wait` (303 R7): read `dep_states()` for the record's ids every `HOLD_POLL` seconds
        until none reads `waits`, the record is gone or won't read, the change's `(tier, stage)` has
        left `HOLDS`, or `HOLD_WAIT` seconds have passed; then print `start`'s `released`, the
        reading the build skill acts on. Writes nothing."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        bound = time.monotonic() + HOLD_WAIT
        base = _base(root)
        while base is not None:
            record = held_record(folder)
            meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
            tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
            if record is None or (tier, meta.get("stage")) not in HOLDS:
                break
            if not any(s == "waits" for _, s, _ in dep_states(root, base, record["on"], folder.name)):
                break
            if time.monotonic() >= bound:
                break
            _pause(HOLD_POLL)
        start, _ = _start_out(root, ident, "build")
        out = {"change": folder.name, "released": start.get("released")}
        if start["refusals"]:
            return emit({**out, "refusals": start["refusals"]}, 1)
        return emit(out)


    @command(
        "hold",
        "hold a change until what it waits on lands: its depends_on:, and no agent until then",
        arg("id"),
        arg("--on", help="the changes it waits on, by number: 288,290"),
        arg("--approves", choices=("build", "spec"),
            help="the hold's answer approved this run: it starts once what it waits on lands"),
        arg("--run", help="the digest of the run start showed (its hold.run)"),
        arg("--release", action="store_true",
            help="spend an approving hold on its run, once nothing waits and nothing changed"),
        arg("--wait", action="store_true",
            help="wait until nothing the hold waits on is open, then print start's released"),
    )  # fmt: skip
    def cli_hold(root: Path, args) -> int:
        return cmd_hold(root, args.id, args.on, args.approves, args.run, args.release, args.wait)


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 8 tests/test_factory.py -k "hold_refuses or approving_hold or from_before or hold_writes" 2>&1 | tail -3
Exit: 0
Output:
    ...................                                                      [100%]
    19 passed in 3.04s

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory.py")
    s = p.read_text()
    s = s.replace('"run without approves", "approves off its stage", "build at plan",', '"run without approves", "approves off its stage", "spec off plan",')
    s = s.replace('''    elif case == "approves off its stage":
            kw = {"approves": "build", "run": run}
        elif case == "build at plan":
            kw = {"approves": "spec", "run": run}''', '''    elif case == "approves off its stage":
            kw = {"approves": "build", "run": run}  # a Tier 2 at plan: its spec isn't written yet
        elif case == "spec off plan":
            kw = {"approves": "spec", "run": run}  # at design: its spec is written''')
    p.write_text(s)
    EOF
    grep -n '"spec off plan"' tests/test_factory.py
Exit: 0
Output:
    462:    "run without approves", "approves off its stage", "spec off plan",
    491:    elif case == "spec off plan":

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    s = p.read_text()
    old = '''    root, folder = _waiting_seed(tmp_path, capsys, [WAITS], 2, "[009]")
        code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
        assert code == 0 and out["hold_only"], out
        (folder / "runs").mkdir()'''
    new = '''    root, folder = _waiting_seed(tmp_path, capsys, [WAITS], 2, "[009]")
        code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
        assert code == 0 and out["hold_only"], out
        seed_hold = out["hold"]
        (folder / "runs").mkdir()'''
    assert old in s; s = s.replace(old, new)
    old = '''    code, out = _run(capsys, factory.cmd_hold, tree, number, "009")
        assert code == 0, out
        assert factory.held(change) == ["009"]
        code, out = _run(capsys, factory.cmd_start, tree, number, "build")
        assert out["hold"] and out["hold"]["on"] == ["009"] and out["spec"] is True, out'''
    new = '''    # 303 R2, R3: the seed's run is the opened change's, so its approving hold is taken.
        assert seed_hold["approves"] == "spec", seed_hold
        code, out = _run(capsys, factory.cmd_hold, tree, number, "009", "spec", seed_hold["run"])
        assert code == 0, out
        assert factory.held(change) == ["009"] and factory.held_approves(change) == "spec"
        code, out = _run(capsys, factory.cmd_start, tree, number, "build")
        assert out["hold"] and out["hold"]["on"] == ["009"] and out["spec"] is True, out
        assert out["hold"]["run"] == seed_hold["run"], "a seed and its change read one run"'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "held_seed_opens" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 60 deselected in 3.63s

### Call 44

Command:
    cat >> tests/test_factory.py <<'EOF'


    # ---------------------------------------------------------------- 303 R5, R6: a hold released


    RELEASE_CASES = {
        "all closed": None, "dropped": "290 was dropped, not landed",
        "unknown": "290 names no open or closed change", "still waiting": "still waits on 290",
        "rounds changed": "factory config or gate changed", "check changed": "factory config or gate",
        "new edits wait": "a new wait the yes didn't weigh: 291-edits-script",
        "unvouched": "records ledger doesn't vouch", "released": None,
    }  # fmt: skip


    @pytest.mark.parametrize("case", list(RELEASE_CASES))
    def test_a_released_hold_starts_only_when_nothing_changed(tmp_path, capsys, case) -> None:
        """303 R5: `start` gives `released.starts` true only when every id the approving hold waits on
        has closed and nothing has changed since the yes; otherwise `why` names what did, and a spent
        record approves nothing (`released: null`)."""
        two = case in ("dropped", "unknown", "still waiting")
        root, tree, folder, _ = _approved(tmp_path, capsys, "288,290" if two else "288")
        _close(root, "288-open-one")
        other = root / ".claude" / "worktrees" / "290-open-two"
        if case == "dropped":
            intent = other / ".sdlc" / "work" / "290-open-two" / "intent.md"
            intent.write_text(intent.read_text(encoding="utf-8").replace(
                "stage: build", "stage: dropped"), encoding="utf-8", newline="\n")  # fmt: skip
        elif case == "unknown":
            _git(root, "worktree", "remove", "--force", str(other))
        elif case == "rounds changed":
            _write(root / ".sdlc" / "factory.toml", "rounds = 2\n")
            _git(root, "add", "-A")
            _git(root, "commit", "-qm", "fewer rounds")
        elif case == "check changed":
            _write(root / ".sdlc" / "config.toml", '[commands]\ncheck = "make check"\n')
            _git(root, "add", "-A")
            _git(root, "commit", "-qm", "a gate")
        elif case == "new edits wait":
            intent = folder / "intent.md"
            intent.write_text(intent.read_text(encoding="utf-8").replace(
                "Real prose.", "It reads `factory.py`."), encoding="utf-8", newline="\n")  # fmt: skip
            _open(root, "291-edits-script", edits=(SCRIPT,))
        elif case == "unvouched":
            record = folder / "runs" / "held.md"
            record.write_text(record.read_text(encoding="utf-8").replace("SINCE: 20", "SINCE: 19"),
                              encoding="utf-8", newline="\n")  # fmt: skip
        elif case == "released":
            code, out = _run(capsys, factory.cmd_hold, tree, "008", None, None, None, True)
            assert code == 0, out
        out = _waits(capsys, tree)
        state = out["released"]
        if case == "all closed":
            assert state == {"approves": "build", "on": ["288"], "since": state["since"],
                             "starts": True, "why": []}, state  # fmt: skip
            assert out["hold"] is None
        elif case == "released":
            assert state is None, state
        else:
            assert state is not None and state["starts"] is False, state
            assert RELEASE_CASES[case] in " | ".join(state["why"]), state["why"]
        if case == "still waiting":
            assert out["hold"] and out["hold"]["on"] == ["290"], out["hold"]


    def test_a_release_is_spent_once(tmp_path, capsys) -> None:
        """303 R6: `hold --release` refuses while the hold still waits, writing nothing; once it can
        start it adds `RELEASED:`, vouched, and a second release is refused; `start` after it reads a
        plain hold."""
        root, tree, folder, _ = _approved(tmp_path, capsys)
        files = _files(folder)
        code, out = _run(capsys, factory.cmd_hold, tree, "008", None, None, None, True)
        assert code == 1 and "still waits on 288" in out["refusals"], out
        assert _files(folder) == files, "a refused release writes nothing"
        _close(root, "288-open-one")
        code, out = _run(capsys, factory.cmd_hold, tree, "008", None, None, None, True)
        assert code == 0 and out["approves"] == "build" and out["released"], out
        record = folder / "runs" / "held.md"
        assert record.read_text(encoding="utf-8").endswith(f"RELEASED: {out['released']}\n")
        assert factory.vouched(tree, folder, record)
        assert factory.held_approves(folder) is None
        files = _files(folder)
        code, out = _run(capsys, factory.cmd_hold, tree, "008", None, None, None, True)
        assert code == 1 and _files(folder) == files, out
        assert _waits(capsys, tree)["released"] is None
    EOF
    uv run --group dev pytest -q -n 8 tests/test_factory.py -k "released_hold_starts or spent_once" 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 42.53s

### Call 45

Command:
    cp plugins/factory/scripts/factory.py /tmp/factory303.bak && python3 -c "
    from pathlib import Path
    p=Path('plugins/factory/scripts/factory.py'); s=p.read_text()
    s=s.replace('\"starts\": not why, \"why\": why}','\"starts\": True, \"why\": why}'); p.write_text(s)" && uv run --group dev pytest -q -n 8 tests/test_factory.py -k "released_hold_starts or spent_once" 2>&1 | tail -2; cp /tmp/factory303.bak plugins/factory/scripts/factory.py && grep -c '"starts": not why' plugins/factory/scripts/factory.py
Exit: 0
Output:
    FAILED tests/test_factory.py::test_a_release_is_spent_once - AssertionError: ...
    8 failed, 2 passed in 6.08s
    1

### Call 46

Command:
    cat >> tests/test_factory.py <<'EOF'


    def test_hold_wait_returns_when_the_last_wait_closes(tmp_path, capsys, monkeypatch) -> None:
        """303 R7: `hold --wait` pauses while any id the hold waits on is open, returns once the last
        closes, writes nothing, and prints `start`'s `released`."""
        root, tree, folder, _ = _approved(tmp_path, capsys, "288,290")
        pauses: list[float] = []

        def pause(seconds: float) -> None:
            pauses.append(seconds)
            # Each pause, one more of the two closes: the wait returns only after the second.
            _close(root, ["288-open-one", "290-open-two"][len(pauses) - 1])

        monkeypatch.setattr(factory, "_pause", pause)
        files, head = _files(folder), _git(tree, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.cmd_hold, tree, "008", None, None, None, False, True)
        assert code == 0 and len(pauses) == 2 and pauses[0] == factory.HOLD_POLL, (out, pauses)
        assert _files(folder) == files and _git(tree, "rev-parse", "HEAD") == head, "writes nothing"
        assert out["released"] == _waits(capsys, tree)["released"], out
        assert out["released"]["starts"] is True, out

        # A record gone: it returns at once.
        (folder / "runs" / "held.md").unlink()
        pauses.clear()
        code, out = _run(capsys, factory.cmd_hold, tree, "008", None, None, None, False, True)
        assert code == 0 and pauses == [] and out["released"] is None, out
    EOF
    cp plugins/factory/scripts/factory.py /tmp/factory303.bak && python3 -c "
    from pathlib import Path
    p=Path('plugins/factory/scripts/factory.py'); s=p.read_text()
    s=s.replace('''        if not any(s == \"waits\" for _, s, _ in dep_states(root, base, record[\"on\"], folder.name)):
                break''','''        if not all(s == \"waits\" for _, s, _ in dep_states(root, base, record[\"on\"], folder.name)):
                break'''); p.write_text(s)" && uv run --group dev pytest -q tests/test_factory.py -k "hold_wait" 2>&1 | tail -2; cp /tmp/factory303.bak plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_factory.py -k "hold_wait" 2>&1 | tail -1
Exit: 0
Output:
    FAILED tests/test_factory.py::test_hold_wait_returns_when_the_last_wait_closes
    1 failed, 63 deselected in 2.97s
    1 passed, 63 deselected in 3.48s

### Call 47

Command:
    grep -n "cmd_land_close" tests/test_land.py | head -8; grep -n "_run_loop\|def test_the_loop\|def _loop\|_run_end" tests/test_train.py | head -20
Exit: 0
Output:
    272:    code, out = _run(capsys, factory.landing.cmd_land_close, second, "002")
    289:        code, out = _run(capsys, factory.landing.cmd_land_close, tree, tree.name[:3])
    1221:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    1395:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    1582:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    1639:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    1726:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    1873:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    1883:    ended = json.loads(_ran(capsys, factory.landing._run_end, root, last, []))
    2057:def _loop(root: Path, capsys) -> tuple[int, dict, str]:
    2148:def test_the_loop_runs_only_its_named_commands() -> None:
    2195:    code = factory.landing._run_loop(tmp_path)
    2263:    code = factory.landing._run_loop(tmp_path)
    2280:    code = factory.landing._run_loop(tmp_path)
    2307:    code = factory.landing._run_loop(tmp_path)
    2320:    code = factory.landing._run_loop(tmp_path)
    3438:def test_the_loop_rechecks_before_it_runs_accept(tmp_path, capsys) -> None:

### Call 48

Command:
    sed -n 1200,1240p tests/test_land.py; sed -n 1860,1890p tests/test_train.py; sed -n 2170,2275p tests/test_train.py
Exit: 0
Output:
        """268: a step that fails on git's lock (`index.lock` held by another git process) is run
        again after a wait, and the train goes on when it then succeeds."""
        locked = {"code": 1, "out": {"state": "refused", "refusals": [LOCKED]}}
        ran = _answers(monkeypatch, [locked, {}])
        readings = iter([_step("commit"), {"next": "done"}])
        monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
        capsys.readouterr()
        code = factory.landing._run_loop(tmp_path)
        out = json.loads(capsys.readouterr().out)
        assert code == 0 and out["done"], out
        assert [m[0][0] for m in ran] == [["land", "002-bb", "--by", "auto"]] * 2, ran


    @pytest.mark.portable
    def test_train_run_stops_naming_the_lock_once_its_tries_are_spent(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """268: a step that meets git's lock on every try stops after `LOCK_TRIES`, naming the lock
        as the cause, and the way on is to rerun the landing, never to eject or put back."""
        locked = {"code": 1, "said": LOCKED}

### Call 49

Command:
    sed -n 3001,3035p plugins/factory/scripts/landing.py; grep -n "^def _repo\|^def _ready" -A25 tests/test_land.py | head -70
Exit: 0
Output:
    193-    code, _, said = factory._sdlc(["new", slug, "--tier", "1", "--worktree"], root)
    194-    assert code == 0, said
    195-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    196-    folder = tree / ".sdlc" / "work" / tree.name
    197-    intent = folder / "intent.md"
    198-    intent.write_text(
    199-        intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test"), encoding="utf-8"
    200-    )
    201-    (folder / "decision.md").write_text(
    202-        f"DECISION: READY\n\nIt does what it says.\n\n- IMPACT: {impact} — a test change\n",
    203-        encoding="utf-8",
    204-    )
    205-    (tree / "README.md").write_text(f"{first_line}\ntwo\nthree\n", encoding="utf-8")
    206-    if reviewed:
    207-        (folder / "build").mkdir()
    208-        (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
    209-        hashes = factory._tree_hashes(tree, "main")
    210-        factory.snapshot_path(folder, 1).write_text(
    211-            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
    212-        )

### Call 50

Command:
    cat >> tests/test_land.py <<'EOF'


    @needs_uv
    def test_a_close_reports_the_holds_it_released(tmp_path, capsys) -> None:
        """303 R8: `land --close` gives `released`, each open change whose hold names the closed one
        and waits on nothing else: an approving hold with `starts` and `why`, a plain one with
        `approves` null; one still waiting on another open change is left out."""
        root = _repo(tmp_path)
        tree = _ready(root, "aa", "aa's one")
        held = {}
        for slug in ("held", "plain", "both"):
            code, _, said = factory._sdlc(["new", slug, "--tier", "1", "--worktree"], root)
            assert code == 0, said
            held[slug] = next(p for p in (root / ".claude" / "worktrees").iterdir()
                              if p.name.endswith(slug))  # fmt: skip
        run = factory.run_digest(factory._run_fields(held["held"], 1), None, [])
        for slug, ident, on, kw in (("held", "002", "001", ("build", run)), ("plain", "003", "001", ()),
                                    ("both", "004", "001,003", ("build", run))):  # fmt: skip
            code, out = _run(capsys, factory.cmd_hold, held[slug], ident, on, *kw)
            assert code == 0, out
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert (code, out["state"]) == (0, "committed"), out
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        assert code == 0 and "merge" in out["done"], out
        assert out["released"] == [
            {"change": "002-held", "approves": "build", "starts": True, "why": []},
            {"change": "003-plain", "approves": None},
        ], out["released"]
    EOF
    cat >> tests/test_train.py <<'EOF'


    @pytest.mark.portable
    def test_the_loop_reports_released_holds(tmp_path, capsys, monkeypatch) -> None:
        """303 R8: the loop's exit JSON carries `released`, every hold the closes it ran released, as
        each `land --close` gave it; none when it closed nothing."""
        released = [{"change": "003-held", "approves": "build", "starts": True, "why": []},
                    {"change": "004-plain", "approves": None}]  # fmt: skip
        result = {"out": {"done": ["merge"], "released": released}}
        code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
        assert code == 0 and out["done"], out
        assert ran[0][0][0] == ["land", "002-bb", "--close"], ran
        assert out["released"] == released, out
        code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("commit"))
        assert code == 0 and out["released"] == [], out
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py -k "released" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_train.py::test_the_loop_reports_released_holds - KeyError: ...
    FAILED tests/test_land.py::test_a_close_reports_the_holds_it_released - KeyEr...
    2 failed in 9.60s

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''def hold_release(root: Path, ident: str) -> int:'''
    new = '''def released_by(root: Path, closed: str) -> list[dict]:
        """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
        by name, whose `runs/held.md` names `closed` and has no id still waiting (`dep_states()`),
        as `change` and `approves` (None for a plain or spent hold), and, for an approving one,
        `starts` and `why` from `release_state()` on `start`'s reading of it (`_start_out()`).
        Reads only, and starts nothing."""
        base = _base(root)
        found = []
        for name, t in sorted(_change_trees(root).items()):
            folder = t["tree"] / work_rel(t["tree"]) / name
            record = held_record(folder)
            if base is None or t["stage"] == "dropped" or record is None:
                continue
            if not any(names_change(closed, i) for i in record["on"]):
                continue
            if any(s == "waits" for _, s, _ in dep_states(root, base, record["on"], name)):
                continue
            approves = held_approves(folder)
            item: dict = {"change": name, "approves": approves}
            if approves:
                start, _ = _start_out(t["tree"], DIR_RE.match(name).group(1), "build")
                state = None if start["refusals"] else release_state(t["tree"], folder, start)
                item["starts"] = bool(state and state["starts"])
                item["why"] = state["why"] if state else start["refusals"]
            found.append(item)
        return found


    def hold_release(root: Path, ident: str) -> int:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)

    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    if code and not (closed or {}).get("done") and folder.is_dir():
            plain = (closed or {}).get("refusals") or [
                f"sdlc.py close failed: run /sdlc:close {ident} by hand to see why"
            ]'''
    new = '''    if closed is not None and (not code or closed.get("done")):
            # Each hold this close released (303 R8): reported, never started, here.
            try:
                closed["released"] = factory.released_by(main, folder.name)
            except (OSError, ValueError) as e:
                closed["released"] = []
                closed["released_problem"] = f"couldn't read the holds it released: {e}"
        if code and not (closed or {}).get("done") and folder.is_dir():
            plain = (closed or {}).get("refusals") or [
                f"sdlc.py close failed: run /sdlc:close {ident} by hand to see why"
            ]'''
    assert old in s; s = s.replace(old, new)

    old = '''def _run_end(main: Path, reading: dict, undos: list[dict], stopped: dict | None = None) -> int:
        """The loop's exit JSON: the train as it now stands (`landed`, `live`, `moves`,
        `register_moves`, `gates`,
        `ungated`, `ejected` with each one's `reason` and `cause`), the undo of each ejection it
        made, and `done` or `stopped`.'''
    new = '''def _run_end(
        main: Path, reading: dict, undos: list[dict], stopped: dict | None = None,
        released: list[dict] | None = None,
    ) -> int:  # fmt: skip
        """The loop's exit JSON: the train as it now stands (`landed`, `live`, `moves`,
        `register_moves`, `gates`,
        `ungated`, `ejected` with each one's `reason` and `cause`), the undo of each ejection it
        made, `released`, each hold its closes released (303 R8), as `land --close` gave them, and
        `done` or `stopped`.'''
    assert old in s; s = s.replace(old, new)
    old = '''    out = {**summary, "undos": undos}
        if stopped is None:'''
    new = '''    out = {**summary, "undos": undos, "released": released or []}
        if stopped is None:'''
    assert old in s; s = s.replace(old, new)

    # In _run_loop: a closure, and gather each close's released.
    start = s.index("def _run_loop(main: Path) -> int:")
    end = s.index("def _settle_counter(")
    body = s[start:end]
    body = body.replace('''    undos: list[dict] = []
        reading: dict = {}
        last = None
    ''', '''    undos: list[dict] = []
        released: dict[str, dict] = {}
        reading: dict = {}
        last = None

        def end(stopped: dict | None = None) -> int:
            return _run_end(main, reading, undos, stopped, list(released.values()))

    ''', 1)
    n1 = body.count("return _run_end(main, reading, undos, ")
    n2 = body.count("return _run_end(main, reading, undos)")
    body = body.replace("return _run_end(main, reading, undos, ", "return end(")
    body = body.replace("return _run_end(main, reading, undos)", "return end()")
    old = '''                out = result["out"] or {}
                    if result["argv"][-1] == "--close" and out.get("push_failed"):'''
    new = '''                out = result["out"] or {}
                    if result["argv"][-1] == "--close":
                        released |= {r["change"]: r for r in out.get("released") or []}
                    if result["argv"][-1] == "--close" and out.get("push_failed"):'''
    assert old in body; body = body.replace(old, new)
    s = s[:start] + body + s[end:]
    p.write_text(s)
    print(n1, n2)
    EOF
    grep -n "_run_end(main, reading, undos" plugins/factory/scripts/landing.py; uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py -k "released" 2>&1 | tail -3
Exit: 0
Output:
    8 1
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_loop_reports_released_holds - TypeError:...
    1 failed, 1 passed in 8.74s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_train.py -k "released" 2>&1 | grep -E "Error|^E " | head -8
Exit: 0
Output:
    E       TypeError: _run_loop.<locals>.end() takes from 0 to 1 positional arguments but 2 were given
    plugins/factory/scripts/landing.py:3302: TypeError
    FAILED tests/test_train.py::test_the_loop_reports_released_holds - TypeError:...

### Call 53

Command:
    sed -n 3295,3305p plugins/factory/scripts/landing.py
Exit: 0
Output:
            cancel.unlink(missing_ok=True)  # one no loop read: the loop it was for is gone
        undos: list[dict] = []
        released: dict[str, dict] = {}
        reading: dict = {}
        last = None

        def end(stopped: dict | None = None) -> int:
            return end(stopped, list(released.values()))

        while True:
            if cancel is not None and cancel.is_file():

### Call 54

Command:
    uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_train.py tests/test_factory.py 2>&1 | tail -3
Exit: 0
Output:
    Command did not complete within its 120s timeout and was moved to the background (ID: bz1w3yjfg). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de65

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    old = '''    "HELD", "HELD_RE", "held",
    }  # fmt: skip'''
    new = '''    "HELD", "HELD_RE", "held",
        # 303: what an approving hold approves, until it is released.
        "APPROVES_RE", "RELEASED_RE", "held_approves",
    }  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    old = '''HELD_TEXTS = ["HELD: 288, 290\\nSINCE: 2026-12-07T05:00:00Z\\n", "HELD: 7\\n", "SINCE: x\\n", "",
                  "HELD:  \\n", "prose\\nHELD: 012,  13 \\n"]  # fmt: skip'''
    new = '''RUN = "a" * 64
    HELD_TEXTS = ["HELD: 288, 290\\nSINCE: 2026-12-07T05:00:00Z\\n", "HELD: 7\\n", "SINCE: x\\n", "",
                  "HELD:  \\n", "prose\\nHELD: 012,  13 \\n",
                  f"HELD: 288\\nSINCE: 2026-12-07T05:00:00Z\\nAPPROVES: build\\nRUN: {RUN}\\n",
                  f"HELD: 288\\nSINCE: 2026-12-07T05:00:00Z\\nAPPROVES: spec\\nRUN: {RUN}\\n",
                  f"HELD: 288\\nAPPROVES: build\\nRUN: {RUN}\\nRELEASED: 2026-12-08T05:00:00Z\\n",
                  "APPROVES: build\\n", "HELD: 288\\nAPPROVES: maybe\\n"]  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    old = '''    (tmp_path / "runs" / "held.md").write_text(text, encoding="utf-8", newline="\\n")
        assert records.held(tmp_path) == factory.held(tmp_path)'''
    new = '''    (tmp_path / "runs" / "held.md").write_text(text, encoding="utf-8", newline="\\n")
        assert records.held(tmp_path) == factory.held(tmp_path)
        # 303 R9: what an unspent hold approves, read alike.
        assert records.held_approves(tmp_path) == factory.held_approves(tmp_path)
        want = {2: None, 6: "build", 7: "spec"}.get(HELD_TEXTS.index(text))
        assert factory.held_approves(tmp_path) == want, text


    @pytest.mark.portable
    def test_held_step_names_an_approved_run() -> None:
        """303 R9: an approving, unreleased hold still waiting says it then builds on its approved
        run; once nothing waits, that `/sdlc-factory:build NNN` starts it with no question; a plain or
        spent hold reads as 291's."""
        sdlc = _load("sdlc_held_step", ROOT / "scripts" / "sdlc.py")
        rec = {"id": "008", "stage": "design", "held": ["288"], "waits_on": ["288"],
               "held_approves": "build"}  # fmt: skip
        assert sdlc.held_step(rec) == "waits on 288 to land, then builds on its approved run"
        assert sdlc.held_step({**rec, "waits_on": []}) == (
            "/sdlc-factory:build 008 starts its approved run, with no question"
        )
        assert sdlc.held_step({**rec, "held_approves": "spec", "stage": "plan", "waits_on": []}) == (
            "/sdlc-factory:build 008 starts its approved run, with no question"
        )
        plain = {**rec, "held_approves": None}
        assert sdlc.held_step(plain) == "waits on 288 to land, then /sdlc-factory:build 008"
        assert sdlc.held_step({**plain, "waits_on": []}) == "/sdlc-factory:build 008"'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^ROOT\|^RECORDS_PY\|^FACTORY_PY" tests/test_modules.py
Exit: 0
Output:
    19:ROOT = Path(__file__).resolve().parents[1]
    22:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    733:RECORDS_PY = ROOT / "scripts" / "factory_records.py"

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    s = p.read_text()
    old = '''HELD = Path("runs") / "held.md"
    HELD_RE = re.compile(r"^HELD: (.+?)\\s*$")
    '''
    new = '''HELD = Path("runs") / "held.md"
    HELD_RE = re.compile(r"^HELD: (.+?)\\s*$")
    # An approving hold (303): what its yes approves, until `hold --release` spends it.
    APPROVES_RE = re.compile(r"^APPROVES: (build|spec)\\s*$")
    RELEASED_RE = re.compile(r"^RELEASED: (\\S+)\\s*$")
    '''
    assert old in s; s = s.replace(old, new)
    old = '''def mending(folder: Path) -> dict | None:'''
    new = '''def held_approves(folder: Path) -> str | None:
        """What an unspent hold approves (303 R9): `build` or `spec`, from its `APPROVES:` line, or
        None for a plain hold, one with no `HELD:` line, or one `hold --release` spent. A copy of
        `factory.py`'s, pinned. Never raises."""
        try:
            text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        lines = text.splitlines()
        if not any(HELD_RE.match(x) for x in lines) or any(RELEASED_RE.match(x) for x in lines):
            return None
        return next((m.group(1) for m in map(APPROVES_RE.match, lines) if m), None)


    def mending(folder: Path) -> dict | None:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)

    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = '''def held_step(rec: dict) -> str | None:
        """A held change's next step (291), at `plan` or `design`, from `held` and `waits_on`:
        `waits on <ids> to land, then /sdlc-factory:build NNN` while anything does, else the build;
        None for a change not held. `status` and the board both name it."""
        if not rec.get("held") or rec.get("stage") not in ("plan", "design"):
            return None
        build = f"/sdlc-factory:build {rec['id']}"
        waits = rec.get("waits_on")
        return f"waits on {', '.join(waits)} to land, then {build}" if waits else build'''
    new = '''def held_step(rec: dict) -> str | None:
        """A held change's next step (291), at `plan` or `design`, from `held` and `waits_on`:
        `waits on <ids> to land, then /sdlc-factory:build NNN` while anything does, else the build;
        None for a change not held. With `held_approves` (303 R9), a hold whose yes approved the run:
        `waits on <ids> to land, then builds on its approved run`, then `/sdlc-factory:build NNN
        starts its approved run, with no question`. `status` and the board both name it."""
        if not rec.get("held") or rec.get("stage") not in ("plan", "design"):
            return None
        build = f"/sdlc-factory:build {rec['id']}"
        waits = rec.get("waits_on")
        if rec.get("held_approves"):
            if waits:
                return f"waits on {', '.join(waits)} to land, then builds on its approved run"
            return f"{build} starts its approved run, with no question"
        return f"waits on {', '.join(waits)} to land, then {build}" if waits else build'''
    assert old in s; s = s.replace(old, new)
    old = '''        rec["held"] = (
                factory_records.held(Path(root, rec["dir"]))
                if rec["stage"] in ("plan", "design")
                else None
            )'''
    new = '''        holding = rec["stage"] in ("plan", "design")
            rec["held"] = factory_records.held(Path(root, rec["dir"])) if holding else None
            rec["held_approves"] = (
                factory_records.held_approves(Path(root, rec["dir"])) if rec["held"] else None
            )'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)

    p = Path("scripts/board.py")
    s = p.read_text()
    old = '''    entry["held"] = (
            read(sdlc.factory_records.HELD.as_posix(),
                 lambda: sdlc.factory_records.held(folder), None)
            if rec["stage"] in ("plan", "design")
            else None
        )  # fmt: skip'''
    new = '''    entry["held"] = (
            read(sdlc.factory_records.HELD.as_posix(),
                 lambda: sdlc.factory_records.held(folder), None)
            if rec["stage"] in ("plan", "design")
            else None
        )  # fmt: skip
        # What an approving hold approves (303), so its next step names the approved run.
        entry["held_approves"] = (
            sdlc.factory_records.held_approves(folder) if entry["held"] else None
        )'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_modules.py -k "held or shared_name or record_readers" 2>&1 | tail -3
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed in 1.55s

### Call 57

Command:
    tail -3 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/bz1w3yjfg.output
Exit: 0
Output:
    (Bash completed with no output)

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    s = p.read_text()
    old = '''`design`, with no `restart`, `upgraded` or `reask`) that waits on anything also gets `hold`: `on`,
    the numbers it waits on; `answer`, the hold's answer; `typed`, each answer the four-answer dialog
    leaves out; and `first`. With `hold.first` true its `question` and `preview` put the hold first;
    with `hold.first` false (no wait in the same code) the landing train absorbs the overlap, and the
    hold is offered typed only. Show each wait with its measure, as the question and preview word it.
    '''
    new = '''`design`, with no `restart`, `upgraded` or `reask`) that waits on anything also gets `hold`: `on`,
    the numbers it waits on; `answer`, the hold's answer, which approves the run (`yes, build once
    288 land`, or `yes, draft the spec once 288 land` for a seed held with no spec); `plain`, the hold
    that approves nothing and asks again (`hold until 288 land, then ask me`); `typed`, each answer the
    four-answer dialog leaves out, `plain` last; `first`; `approves`, `build` or `spec`; and `run`, the
    digest of the run the question names. With `hold.first` true its `question` and `preview` put the
    hold first; with `hold.first` false (no wait in the same code) the landing train absorbs the
    overlap, and the hold is offered typed only. Show each wait with its measure, as the question and
    preview word it.

    **A hold whose yes approved the run.** On a change held by `hold.answer`, `start` also gives
    `released`: `approves`, `on`, `since`, `starts` and `why`; null for a change not held this way, a
    plain hold, or one already released. `released.starts` is true only when every change it waited on
    has closed and nothing changed since the yes: the record is the script's, unspent, no new wait,
    the same run (the base branch's factory config and gate), and the change still before any
    builder. **With `released.starts` true, ask no question:** that yes approved this run. Spend it,
    then bring the change up to date:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --release && \\
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
    ```

    `hold <NNN> --release` adds `RELEASED:` to `runs/held.md`, so one yes starts one run, and
    refuses, naming why, when anything changed since `start` read it. If either refuses, show the
    refusal, naming the change, and stop: the next `/sdlc-factory:build NNN` asks. Otherwise, with
    `released.approves` `spec`, run Step 1's spec-writer, and show its draft and ask Step 2's question
    as always: nothing builds on a spec the person hasn't read. With `build`, say `NNN-slug: <the
    changes> landed; starting the run the hold approved`, show the change and the run as Step 1 does,
    and go to Step 3 as after a yes without a spec draft: `stage <NNN> build`, then the run. **With
    `released.starts` false,** show each of `released.why`, naming the change, then go on as below,
    and ask `start`'s question.
    '''
    assert old in s; s = s.replace(old, new)

    old = '''**With a `hold`**, the question opens by naming what the change waits on. With `hold.first` true
    (a `depends_on:` wait, or one in the same code), its first answer is `hold.answer` (`yes, hold
    until 288 and 290 land`), with `yes` second. With `hold.first` false, its answers are the
    question's as printed, `yes` first: `hold.answer` is no option, and sits on `hold.typed`. That
    answer, chosen or typed, is the hold, never a `yes, <words>` direction: run Step 3's hold, and
    nothing after it.'''
    new = '''**With a `hold`**, the question opens by naming what the change waits on, and that the hold's
    answer approves the run to start, with no second question, once they have all closed. With
    `hold.first` true (a `depends_on:` wait, or one in the same code), its first answer is
    `hold.answer` (`yes, build once 288 and 290 land`), with `yes` second. With `hold.first` false,
    its answers are the question's as printed, `yes` first: `hold.answer` is no option, and sits on
    `hold.typed`. That answer, chosen or typed, is the hold, never a `yes, <words>` direction: run
    Step 3's hold, and nothing after it but its wait. `hold.plain` (`hold until 288 land, then ask
    me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again.'''
    assert old in s; s = s.replace(old, new)

    old = '''**On the hold's answer** (`hold.answer`, chosen or typed), open and hold the change, and start no
    agent. For a seed, run `open-seed` first, as below. With a spec draft, run `write-spec` and
    `stage <NNN> design`, as below, and never `stage <NNN> build`. For a seed asked with `hold_only`,
    run `open-seed` and `hold` only, with no `write-spec` and no `stage`: the change stays a Tier 2 at
    `stage: plan`, and `/sdlc-factory:build NNN` drafts its spec once the hold is released. Then:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on>
    ```

    `--on` takes `hold.on`'s numbers joined by commas. `hold` adds them to the change's
    `depends_on:`, writes `runs/held.md` and starts nothing. It refuses, writing nothing, for an id
    that no longer waits (a change closed since `start` asked): show the refusal, and run `start`
    again for the question as it now stands. Then report `NNN-slug: held until <numbers> land`, and
    that `/sdlc:status` and the board name `/sdlc-factory:build NNN` once they have. That ends the run
    for this change.'''
    new = '''**On the hold's answer** (`hold.answer`, chosen or typed, or `hold.plain`, typed), open and hold
    the change, and start no agent yet. For a seed, run `open-seed` first, as below. With a spec draft,
    run `write-spec` and `stage <NNN> design`, as below, and never `stage <NNN> build`. For a seed
    asked with `hold_only`, run `open-seed` and `hold` only, with no `write-spec` and no `stage`: the
    change stays a Tier 2 at `stage: plan`, and its spec is drafted once the hold is released. Then,
    on `hold.answer`:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on> --approves <hold.approves> --run <hold.run>
    ```

    or, on `hold.plain`:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on>
    ```

    `--on` takes `hold.on`'s numbers joined by commas. `hold` adds them to the change's
    `depends_on:` and writes `runs/held.md`; with `--approves`, it also records what the yes approved
    and the run's digest, vouched by the records ledger. It starts nothing. It refuses, writing
    nothing, for an id that no longer waits (a change closed since `start` asked), or a run that
    changed since it was shown: show the refusal, and run `start` again for the question as it now
    stands.

    After `hold.plain`, report `NNN-slug: held until <numbers> land`, and that `/sdlc:status` and the
    board name `/sdlc-factory:build NNN`, which asks again, once they have. That ends the run for
    this change. After `hold.answer`, report `NNN-slug: held until <numbers> land, then its run
    starts`, and wait for them, with `run_in_background`:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --wait
    ```

    It reads what the hold waits on every half minute and writes nothing. It returns once none is
    open, the hold is gone, or the change has moved on, or after nearly two hours with the hold still
    waiting. It prints `start`'s `released`. When it exits, run Step 0 again for this change: its
    `released` says whether the run starts with no question. If it still waits, run `hold <NNN>
    --wait` again. If this session ends first, nothing waits: the landing that closes the last of them
    reports the release, and `/sdlc:status` and the board name `/sdlc-factory:build NNN`, which
    starts the approved run with no question.'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_skills.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 98%]
    .........                                                                [100%]
    513 passed in 2.05s

### Call 59

Command:
    sed -n 40,70p plugins/factory/README.md; sed -n 545,556p plugins/factory/README.md; grep -n "held\|/sdlc-factory:build NNN" docs/REFERENCE.md | head
Exit: 0
Output:
                                    landing gate, build and accept record is
      runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
                                    deadline and the attempts: a busy host's park, vouched as a gate
                                    record is, removed by the next attempt that isn't busy
      runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; written
                                    by hold, read by status and the board at plan or design
      runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and
                                    session, WAS: its hash before and COPY: the copy of it as it was,
                                    runs/<name>.<session>.before, offered only while it still holds
                                    WAS: a builder or resolver session changed a file that is yours
    251:`SLOT_WAIT` (an hour): past it a build round's gate parks the change on `memory` (held by `other
    531:held in the change's own `.sdlc/work/NNN-slug/entries.md`, committed with it, and `/sdlc:close`
    538:the file before it merges, and refuses one it can't read or a held id the register holds with
    640:and every change's `entries.md`, and every commit that ever held either, so an id is never handed
    667:key, the open change that takes it on a `Nits taken in:` line or a held `Retire` line, else null.
    710:`/sdlc-factory:build NNN`, on a `→` line under its title; once a role's reply has used its mend and
    716:<resource>, held by <holder>;` line and, under it, its next retry and its deadline.
    734:/sdlc-factory:build NNN if no session runs it` for a mend or a reask past the agent's timeout), `parked past its deadline: free <resource>` for a park past its
    801:`build` names the session running `/sdlc-factory:build NNN`, which asks it again when rerun. A stop
    868:290` on its `/sdlc:status` line and its card. A change `/sdlc-factory:build` held until those land

### Call 60

Command:
    sed -n 862,875p docs/REFERENCE.md
Exit: 0
Output:
    any change exists (its folder under `.sdlc/reports/seeds/`) is a card of its own in Designing, by
    its ids and title, saying whether it is drafting its intent, its spec-writer is running (and for
    how long, until the agent's 3-hour timeout), its draft waits for your yes, or a Tier 2 has no
    spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card
    takes its place, or `seed --discard` removes the folder. A change whose `depends_on:` names an
    open change (one in `/sdlc:status`'s open or Landing lists, not dropped) carries `waits on 288,
    290` on its `/sdlc:status` line and its card. A change `/sdlc-factory:build` held until those land
    (its `runs/held.md`, at `plan` or `design`) stays in Planned or Designing, never Needs you. Its
    next step, on the card and as `/sdlc:status`'s `→` line, is `waits on 288, 290 to land, then
    /sdlc-factory:build NNN` while any is open, and `/sdlc-factory:build NNN` once none is. A
    click opens
    any file in the change's folder, a markdown file rendered (its text never parsed as HTML; a link
    followed only to the web, in a new tab, or to another file of the change) with a `Raw` toggle for
    its exact text. It writes nothing, answers only `GET` for the page, `/state.json`,

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = '''next step, on the card and as `/sdlc:status`'s `→` line, is `waits on 288, 290 to land, then
    /sdlc-factory:build NNN` while any is open, and `/sdlc-factory:build NNN` once none is. A
    click opens'''
    new = '''next step, on the card and as `/sdlc:status`'s `→` line, is `waits on 288, 290 to land, then
    /sdlc-factory:build NNN` while any is open, and `/sdlc-factory:build NNN` once none is. A hold
    whose yes approved the run (its record's `APPROVES:` line, not yet released) reads `waits on 288,
    290 to land, then builds on its approved run`, and then `/sdlc-factory:build NNN starts its
    approved run, with no question`. A
    click opens'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)

    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''builder has started, the question's first answer is `yes, hold until <numbers> land` for a
    `depends_on:` wait or one in the same code (the rule is `waits_on()`'s docstring). A smaller
    overlap is still shown, with its measure, but `yes` comes first: the landing train absorbs it,
    and the hold is taken only when typed. That answer opens the
    change, for a seed through `open-seed` and for a Tier 2 through `write-spec` and `stage design`.
    It then runs `hold <NNN> --on <numbers>`, which sets `depends_on:` in place, writes `runs/held.md`
    and starts no agent. `/sdlc:status` and the board show what the change waits on, and name
    `/sdlc-factory:build NNN` once the last of those has closed.'''
    new = '''builder has started, the question's first answer is `yes, build once <numbers> land` for a
    `depends_on:` wait or one in the same code (the rule is `waits_on()`'s docstring). A smaller
    overlap is still shown, with its measure, but `yes` comes first: the landing train absorbs it,
    and the hold is taken only when typed. That answer approves the run the question names (the
    gate, each depth's reviewers and rounds, every role's model, `max_runs`, the mode), to start once
    those changes land, with no second question. It opens the change, for a seed through `open-seed`
    and for a Tier 2 through `write-spec` and `stage design`. It then runs `hold <NNN> --on <numbers>
    --approves build --run <digest>`, which sets `depends_on:` in place and writes `runs/held.md`
    with `APPROVES:` and `RUN:`, the digest of that run (`run_digest()`), vouched by the records
    ledger, and starts no agent yet. The supervisor then runs `hold <NNN> --wait` in the background,
    which writes nothing and returns once none of those changes is open. `start` then gives
    `released`, and with `released.starts` the skill runs `hold <NNN> --release` (its `RELEASED:`
    line: one yes, one run), `fresh`, and the builder, asking nothing. A seed held with no spec
    (`yes, draft the spec once <numbers> land`) approves only its spec-writer, and its draft is still
    shown and asked. A released hold stops and asks instead, naming why, when `fresh` refuses, when
    the base branch's factory config or gate changed since the yes (the digest differs), when a change
    it waited on was dropped, or when a new wait has appeared. `hold until <numbers> land, then ask
    me`, typed, holds without approving, as a hold made before 303 reads. A landing that closes the
    last change a hold waits on reports it (`land --close`'s and `train --run`'s `released`), and
    `/sdlc:status` and the board show what the change waits on, and name `/sdlc-factory:build NNN`
    once the last of those has closed: for an approving hold, as starting its approved run with no
    question.'''
    assert old in s; s = s.replace(old, new)
    old = '''  runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; written
                                    by hold, read by status and the board at plan or design'''
    new = '''  runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; for a hold
                                    whose yes approved the run, APPROVES: build or spec and RUN: its
                                    digest, vouched, and RELEASED: once hold --release spent it;
                                    written by hold, read by start, the landing, status and the board
                                    at plan or design'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    echo done
Exit: 0
Output:
    done

### Call 62

Command:
    cat >> tests/test_factory.py <<'EOF'


    # ---------------------------------------------------------------- 303 R10, R11, R13: the words

    PLUGIN = Path(__file__).resolve().parents[1]


    def _flat(rel: str) -> str:
        return " ".join((PLUGIN / rel).read_text(encoding="utf-8").split())


    @pytest.mark.portable
    def test_the_build_skill_starts_a_released_hold_without_asking() -> None:
        """303 R10: the build skill runs the approving hold, waits it out in the background, and on
        `released.starts` spends it and starts the run with no question."""
        skill = _flat("plugins/factory/skills/build/SKILL.md")
        for name in ("hold <NNN> --wait", "hold <NNN> --release", "--approves <hold.approves>",
                     "--run <hold.run>", "released.starts", "hold.plain", "released.why"):  # fmt: skip
            assert name in skill, name
        assert "ask no question" in skill


    @pytest.mark.portable
    def test_the_land_skill_reports_released_holds() -> None:
        """303 R11: the land skill's Step 4 reports each of the loop's `released`."""
        skill = (PLUGIN / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
        step4 = " ".join(skill[skill.index("## Step 4") : skill.index("## Out of scope")].split())
        for name in ("`released`", "`/sdlc-factory:build NNN` asks", "`starts`", "`why`"):
            assert name in step4, name


    @pytest.mark.portable
    def test_the_docs_name_the_approving_hold() -> None:
        """303 R13: the factory README names the approving answer, its record and the wait; the
        reference names the step a released hold shows; both docstrings say what the hold approves."""
        readme = _flat("plugins/factory/README.md")
        for name in ("yes, build once", "APPROVES:", "hold <NNN> --wait", "RELEASED:", "RUN:"):
            assert name in readme, name
        assert "starts its approved run" in _flat("docs/REFERENCE.md")
        assert "approves" in factory.cmd_hold.__doc__ and "run_digest()" in factory.cmd_hold.__doc__
        assert "yes, build once" in " ".join(factory.held_question.__doc__.split())
    EOF
    uv run --group dev pytest -q -n 4 tests/test_factory.py -k "build_skill_starts or land_skill_reports or docs_name_the" 2>&1 | tail -2
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.39s

### Call 63

Command:
    tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/bz1w3yjfg.output
Exit: 0
Output:
    (Bash completed with no output)

### Call 64

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py scripts/sdlc.py scripts/board.py tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py scripts/sdlc.py scripts/board.py tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_modules.py
Exit: 1
Output:
        --> plugins/factory/scripts/factory.py:2269:22
         |
    2267 |     base = start.get("base") or _base(root)
    2268 |     waiting = []
    2269 |     for each, state, name in dep_states(root, base, record["on"], folder.name) if base else []:
         |                      ^^^^
    2270 |         if state == "waits":
    2271 |             waiting.append(each)
         |
    help: Rename unused `name` to `_name`
         |
    2268 |     waiting = []
         -     for each, state, name in dep_states(root, base, record["on"], folder.name) if base else []:
    2269 +     for each, state, _name in dep_states(root, base, record["on"], folder.name) if base else []:
    2270 |         if state == "waits":
         |
    note: This is an unsafe fix and may change runtime behavior

    Found 1 error.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 65

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py scripts/sdlc.py scripts/board.py tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py scripts/sdlc.py scripts/board.py tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_modules.py
Exit: 1
Output:
       --> tests/test_factory.py:283:47
        |
    282 |             "issue and setup, and a Tier 2's spec), sets 288 and 290 on its depends_on:; "
        -             + APPROVES.format(what="this run") + " Or open 2026-12-07-8 as Tier"
    283 +             + APPROVES.format(what="this run")
    284 +             + " Or open 2026-12-07-8 as Tier"
    285 |         ), question
    --------------------------------------------------------------------------------
    300 |     )
        -     assert APPROVES.format(
        -         what="only the spec-writer, whose draft is still shown and asked,"
        -     ) in question, question
    301 +     assert (
    302 +         APPROVES.format(what="only the spec-writer, whose draft is still shown and asked,")
    303 +         in question
    304 +     ), question
    305 |     assert OLD_HOLD not in question
        |

    2 files would be reformatted, 8 files already formatted

### Call 66

Command:
    uv run --group dev ruff format scripts/board.py tests/test_factory.py 2>&1 | tail -1 && git diff --stat
Exit: 0
Output:
    2 files reformatted
     docs/REFERENCE.md                     |   5 +-
     plugins/factory/README.md             |  33 ++-
     plugins/factory/scripts/factory.py    | 398 ++++++++++++++++++++++++++++++----
     plugins/factory/scripts/landing.py    |  40 +++-
     plugins/factory/skills/build/SKILL.md |  93 ++++++--
     plugins/factory/skills/land/SKILL.md  |   6 +
     scripts/board.py                      |   2 +
     scripts/factory_records.py            |  17 ++
     scripts/sdlc.py                       |  16 +-
     tests/test_factory.py                 | 367 ++++++++++++++++++++++++++++---
     tests/test_factory_seed.py            |  14 +-
     tests/test_land.py                    |  28 +++
     tests/test_modules.py                 |  33 ++-
     tests/test_train.py                   |  15 ++
     14 files changed, 940 insertions(+), 127 deletions(-)
    [This command modified 1 file you've previously read: tests/test_factory.py. Call Read before editing.]

### Call 67

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 303 > /tmp/check303.out 2>&1; echo "exit $?"; tail -40 /tmp/check303.out
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: bfmyeaxxt). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de65

### Call 68

Command:
    for i in $(seq 55); do grep -q "^exit " /tmp/check303.out 2>/dev/null && break; test -s /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/bfmyeaxxt.output && break; sleep 10; done; cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/bfmyeaxxt.output; tail -30 /tmp/check303.out
Exit: 0
Output:
    303-held-build-continues: waiting for a gate slot (1 of 1 in use)

### Call 69

Command:
    for i in $(seq 58); do grep -q "^exit " /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/bfmyeaxxt.output && break; sleep 10; done; tail -30 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/bfmyeaxxt.output; tail -30 /tmp/check303.out
Exit: 0
Output:
    [killed]
    303-held-build-continues: waiting for a gate slot (1 of 1 in use)

### Call 70

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_board.py tests/test_defaults.py tests/test_nothing_local.py tests/test_windows.py
Exit: 1
Output:
            before = {r["dir"]: set(r) for r in sdlc.analyze(repo)["open"]}
            _, a = _status(repo, monkeypatch, capsys)
            # 291 R12: what each waits on to land, and its hold.
            dispatch = {"behind", "touched_ago", "quiet", "stopped", "mending", "parked", "gate",
                        "shipping", "waits_on", "held"}  # fmt: skip
            for rec in a["open"]:
                gained = {"needs", "answered", "column", "mend_running"}
    >           assert set(rec) == before[rec["dir"]] | dispatch | gained, rec["dir"]
    E           AssertionError: .sdlc/work/001-reopen-drafts
    E           assert {'age_days', ...'column', ...} == {'age_days', ...'column', ...}
    E
    E             Extra items in the left set:
    E             'held_approves'
    E             Use -v to get more diff

    <path-to-clone>/.claude/worktrees/303-held-build-continues/tests/test_board.py:1993: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    FAILED tests/test_board.py::test_status_records_only_gain_keys - AssertionErr...
    2 failed, 1409 passed, 29 skipped in 111.86s (0:01:51)

### Call 71

Command:
    uv run --group dev pytest -q -n 6 tests/test_land.py tests/test_train.py tests/test_autopilot.py
Exit: none (it ran in the background)
Output:
    Command running in background with ID: btxboxcpy. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/btxboxcpy.ou

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    start = s.index("def released_by(root: Path, closed: str) -> list[dict]:")
    end = s.index("def hold_release(root: Path, ident: str) -> int:")
    s = s[:start] + s[end:]
    p.write_text(s)

    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''            closed["released"] = factory.released_by(main, folder.name)'''
    new = '''            closed["released"] = released_by(main, folder.name)'''
    assert old in s; s = s.replace(old, new)
    old = '''def _behind(root: Path) -> int:'''
    new = '''def released_by(root: Path, closed: str) -> list[dict]:
        """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
        by name, whose `runs/held.md` names `closed` and has no id still waiting (`dep_states()`),
        as `change` and `approves` (None for a plain or spent hold), and, for an approving one,
        `starts` and `why` from `release_state()` on `start`'s reading of it (`_start_out()`).
        Reads only, and starts nothing: the supervisor waiting on the hold, or the person, starts it."""
        base = factory._base(root)
        found = []
        for name, t in sorted(factory._change_trees(root).items()):
            folder = t["tree"] / factory.work_rel(t["tree"]) / name
            record = factory.held_record(folder)
            if base is None or t["stage"] == "dropped" or record is None:
                continue
            if not any(factory.names_change(closed, i) for i in record["on"]):
                continue
            states = factory.dep_states(root, base, record["on"], name)
            if any(s == "waits" for _, s, _ in states):
                continue
            approves = factory.held_approves(folder)
            item: dict = {"change": name, "approves": approves}
            if approves:
                ident = factory.DIR_RE.match(name).group(1)
                start, _ = factory._start_out(t["tree"], ident, "build")
                state = None if start["refusals"] else factory.release_state(t["tree"], folder, start)
                item["starts"] = bool(state and state["starts"])
                item["why"] = state["why"] if state else start["refusals"]
            found.append(item)
        return found


    def _behind(root: Path) -> int:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)

    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''        dispatch = {"behind", "touched_ago", "quiet", "stopped", "mending", "parked", "gate",
                        "shipping", "waits_on", "held"}  # fmt: skip'''
    new = '''        # 303 R9: what an approving hold approves.
            dispatch = {"behind", "touched_ago", "quiet", "stopped", "mending", "parked", "gate",
                        "shipping", "waits_on", "held", "held_approves"}  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "released_by" plugins/factory/README.md .sdlc/work/303-held-build-continues/plan.md tests/*.py | head
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 56, in <module>
    AssertionError
    .sdlc/work/303-held-build-continues/plan.md:24:    `held_approves()`, `release_state()` (R5), and `released_by()` (R8).
    .sdlc/work/303-held-build-continues/plan.md:64:6. **The landing (R8).** `released_by()`, then `land --close` and the loop's exit. Tests in

### Call 73

Command:
    sed -n 1985,1993p tests/test_board.py; grep -c "def released_by" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py
Exit: 0
Output:
        _needs_folders(repo)
        before = {r["dir"]: set(r) for r in sdlc.analyze(repo)["open"]}
        _, a = _status(repo, monkeypatch, capsys)
        # 291 R12: what each waits on to land, and its hold.
        dispatch = {"behind", "touched_ago", "quiet", "stopped", "mending", "parked", "gate",
                    "shipping", "waits_on", "held"}  # fmt: skip
        for rec in a["open"]:
            gained = {"needs", "answered", "column", "mend_running"}
            assert set(rec) == before[rec["dir"]] | dispatch | gained, rec["dir"]
    plugins/factory/scripts/landing.py:1
    plugins/factory/scripts/factory.py:0

### Call 74

Command:
    uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_board.py 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    1 failed, 494 passed, 29 skipped in 71.59s (0:01:11)

### Call 75

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "line_between_script_and_module_holds and landing" 2>&1 | grep -E "^E " | head -3; grep -n "^LANDING_NAMES\|landing.py.*names\|PAIRS = " tests/test_modules.py | head
Exit: 0
Output:
    E       AssertionError: only landing.py calls these; they should move: ['held_approves']
    E       assert not ['held_approves']
    75:LANDING_NAMES = {
    197:PAIRS = [

### Call 76

Command:
    grep -n 'record = held_record(folder) if (tier, stage) in HOLDS else None' -A2 plugins/factory/scripts/factory.py
Exit: 0
Output:
    2386:        record = held_record(folder) if (tier, stage) in HOLDS else None
    2387-        if record and record["approves"] and not record["released"]:
    2388-            out["released"] = release_state(root, folder, out)

### Call 77

Command:
    uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_factory.py 2>&1 | tail -2 && uv run --group dev ruff check plugins/factory/scripts/ scripts/ tests/ && uv run --group dev ruff format --check plugins/factory/scripts/ scripts/ tests/ 2>&1 | tail -1
Exit: 0
Output:
    .......................                                                  [100%]
    167 passed in 31.75s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    154 files already formatted

### Call 78

Command:
    for i in $(seq 55); do grep -qE "passed|failed" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/btxboxcpy.output && break; sleep 10; done; tail -4 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/btxboxcpy.output
Exit: 0
Output:
    FAILED tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names
    1 failed, 461 passed, 1 skipped in 459.90s (0:07:39)

    [exited with code 1]

### Call 79

Command:
    grep -n -B5 -A40 "_ test_the_train_driver_takes_every_step_a_reading_names _" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/3e6de652-103a-42a3-9c11-bd99c394f230/tasks/btxboxcpy.output | grep -E "^[0-9]+-E |Error|assert" | head -20
Exit: 0
Output:
    32->       assert {"commit", "stack", "gate", "build", "review", "close", "fix", "done"} <= emitted
    33-E       AssertionError: assert {'build', 'cl..., 'gate', ...} <= {'checks', 'e...gate', 'stop'}
    34-E
    35-E         Extra items in the left set:
    36-E         'review'
    37-E         'stack'
    38-E         'fix'
    39-E         'done'
    40-E         'build'
    41-E         'commit'
    42-E         'close'
    44-tests/test_train.py:2038: AssertionError

### Call 80

Command:
    sed -n 2020,2040p tests/test_train.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_the_train_driver_takes_every_step_a_reading_names() -> None:
        """147 R15: `TRAIN_STEPS` lists every `next` `_train_reading()` can emit (its own `done()`
        calls, `_train_gate()`'s and the landing round's, as `land_verdict()` names them), and both
        the shared test driver and the loop (`RUN_STEPS`, a stop in `RUN_STOPS`, or `done`) take
        each; no test file keeps a driver of its own."""
        emitted = set(
            re.findall(r'done\(\s*"(\w+)"', inspect.getsource(factory.landing._train_reading))
        )
        for steps in (factory.landing._train_gate, factory.landing._train_build):
            emitted |= set(re.findall(r'"next": "(\w+)"', inspect.getsource(steps)))
        emitted |= {"checks"}  # `checks_clearance()`'s `step`, named through `done()`
        verdicts = inspect.getsource(factory.landing.land_verdict)
        emitted |= set(re.findall(r'out\["next"\](?:, out\["\w+"\])? = \(?\s*"(\w+)"', verdicts))
        emitted |= {"eject", "stop"}  # `ejecting()` and `stopping()`
        emitted.discard("pass")  # a passing round goes on to the next change, never a step
        assert {"commit", "stack", "gate", "build", "review", "close", "fix", "done"} <= emitted
        assert emitted <= set(factory.landing.TRAIN_STEPS), emitted - set(factory.landing.TRAIN_STEPS)
        assert set(factory.landing.TRAIN_STEPS) <= DRIVER_STEPS

### Call 81

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names tests/test_train.py::test_the_loop_reports_released_holds tests/test_land.py::test_a_close_reports_the_holds_it_released
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 18.03s

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/303-held-build-continues/plan.md")
    s = p.read_text()
    old = '''  - New `held_record()` (ids, approves, run, released), `APPROVES_RE`, `RUN_RE`, `RELEASED_RE`,
        `held_approves()`, `release_state()` (R5), and `released_by()` (R8).'''
    new = '''  - New `held_record()` (ids, approves, run, released), `APPROVES_RE`, `RUN_RE`, `RELEASED_RE`,
        `held_approves()` (read by `_start_out()` too) and `release_state()` (R5).'''
    assert old in s; s = s.replace(old, new)
    old = '''- `plugins/factory/scripts/landing.py`: `cmd_land_close()` adds `released` after a close that's
      done. `_run_loop()`/`_run_end()` gather it into the exit JSON as `released`. `RUN_STEPS` is
      untouched (R8).'''
    new = '''- `plugins/factory/scripts/landing.py`: new `released_by()` (R8). It lives here, not in
      `factory.py`, because only the landing calls it (`test_the_line_between_script_and_module_holds`).
      `cmd_land_close()` adds `released` after a close that's done. `_run_loop()`/`_run_end()` gather
      it into the exit JSON as `released`. `RUN_STEPS` is untouched.'''
    assert old in s; s = s.replace(old, new)
    old = '''Reuse: `dep_states()`'''
    new = '''Where the build departs from the spec's Design:

    - **The digest reads `factory.toml` from the base branch** (`_run_fields()`). `load_config()`
      reads `reviewers` and `rounds` from the checkout, so a base-branch change of `rounds` (R5's
      case) would not show in a held change's worktree until `fresh`.
    - **`hold --wait` has a bound, `HOLD_WAIT`** (6600 s, under the two hours a background command
      may run). Past it, it prints the reading still waiting, and the skill runs it again.
    - **A new wait blocks whenever `start` offers a hold** on a change the record doesn't name. That
      includes a typed-only overlap, as R5 words it ("start itself offers no new hold").
    - **`hold.plain` is a key of its own**, beside its place last on `typed`, so the skill needn't
      match its words. `--run` without `--approves` is refused too.

    Reuse: `dep_states()`'''
    assert old in s; s = s.replace(old, new)
    old = '''6. **The landing (R8).** `released_by()`, then `land --close` and the loop's exit. Tests in
       `test_land.py` and `test_train.py`.'''
    new = '''6. **The landing (R8).** `released_by()` in `landing.py`, then `land --close` and the loop's exit.
       Tests in `test_land.py` and `test_train.py`.'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    cat > .sdlc/work/303-held-build-continues/notes.md <<'EOF'
    # Notes

    - [ ] A change that edits its own `.sdlc/factory.toml` gets a hold digest from the base branch's
      file (`_run_fields()`), not from the checkout's file its question was worded from. Both stay
      stable until the base branch changes, so a release still stops only on a base-branch change.
      Worth a line in `run_digest()`'s docstring if it ever matters.
    - [ ] `released_by()` runs `_start_out()` for each approving held change on every close. That is
      cheap for a few holds. A train closing many changes with many holds open would repeat it.
    - [ ] AGENTS.md's factory paragraph could name the approving hold beside autopilot as a second
      deferred approval. The spec leaves this open, so this change doesn't edit it.
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 83

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_board.py tests/test_defaults.py tests/test_nothing_local.py tests/test_windows.py 2>&1 | tail -1
Exit: 0
Output:
    1411 passed, 29 skipped in 77.39s (0:01:17)

### Call 84

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    382 files already formatted

### Call 85

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_board.py tests/test_defaults.py tests/test_nothing_local.py tests/test_windows.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ........................................................................ [ 15%]
    ........................................................................ [ 20%]
    ........................................................................ [ 25%]
    ........................................................................ [ 30%]
    ........................................................................ [ 35%]
    ........................................................................ [ 40%]
    .....................................s.sssssss.....................s.... [ 45%]
    ...........................s............................sssssss......... [ 50%]
    ......sssss.........s.......s......s.....s....s......................... [ 55%]
    ...................................................................ss... [ 60%]
    ........................................................................ [ 65%]
    ........................................................................ [ 70%]
    ........................................................................ [ 75%]
    ........................................................................ [ 80%]
    ........................................................................ [ 85%]
    ........................................................................ [ 90%]
    ........................................................................ [ 95%]
    ........................................................................ [100%]
    1411 passed, 29 skipped in 54.74s

## Run 2

Session: 3e6de652-103a-42a3-9c11-bd99c394f230
Task: fix

### Call 1

Command:
    grep -nE "FAILED|Error|^E " .sdlc/work/303-held-build-continues/build/round-1.gate.md | head -30
Exit: 0
Output:
    88:    E       AssertionError: factory.py: adapters not beside their handler: [('hold', 'cmd_hold', 'hold_release')]
    91:    tests/test_registry.py:112: AssertionError
    93:    FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[factory]

### Call 2

Command:
    sed -n 90,115p tests/test_registry.py
Exit: 0
Output:
        after = {a.name: b.name for a, b in zip(functions, functions[1:], strict=False)}
        misplaced = []
        for name, entry in mod.COMMANDS.items():
            adapter = _top(tree, entry.run.__name__)
            called = {
                node.func.id
                for node in ast.walk(adapter)
                if isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id.startswith("cmd_")
                and node.func.id in defined
            }
            if len(called) == 1:
                (handler,) = called
                if after.get(handler) != adapter.name:
                    misplaced.append((name, handler, after.get(handler)))
        assert not misplaced, f"{path.name}: adapters not beside their handler: {misplaced}"


    def test_main_runs_a_stand_in_handler(monkeypatch, tmp_path) -> None:

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = s.index("def hold_release(root: Path, ident: str) -> int:")
    b = s.index('@command(\n    "hold",')
    block = s[a:b]
    s = s[:a] + s[b:]
    c = s.index("def cmd_hold(\n")
    s = s[:c] + block + s[c:]
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_registry.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ................                                                         [100%]
    16 passed in 47.39s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 4

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 43%]
    ........................................................................ [ 86%]
    .......................                                                  [100%]
    167 passed in 23.73s

