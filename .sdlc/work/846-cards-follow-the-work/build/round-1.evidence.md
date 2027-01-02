# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 00931b20-2951-48a0-9e76-1fb5d48c59f8
Task: build

### Call 1

Command:
    ls .sdlc/work/846-cards-follow-the-work/ && cat .sdlc/work/846-cards-follow-the-work/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    # 846 — A change being fixed after a stopped landing shows as building, then ready, and a retired seed's draft leaves the board

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Two kinds of card stay where they were after the work has moved on, on the board and in
    `/sdlc:status`.

    - **A change whose landing stopped stays under Needs you (2027-01-02-7).** A patch round fixes it,
      and the change still asks for its person, though nothing is theirs to do. Once the round is done,
      the card says `Landing stopped at gate · fix it, then land again`, when the fix is made and only
      the landing is left. A person using the plugin in another repo reported it, and both were
      reproduced in a scratch repo. The stop is recorded in `runs/land-step.md`, which a patch round
      never changes, and `needs_of()` in `scripts/sdlc.py` asks for the person whenever that record
      exists.
    - **A change a train put back shows less still.** With no recorded stop, it is under Landing while a
    ...
    </persisted-output>

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/846-cards-follow-the-work/.sdlc/work/846-cards-follow-the-work && cat intent.md spec.md
Exit: 0
Output:
      and the change still asks for its person, though nothing is theirs to do. Once the round is done,
      the card says `Landing stopped at gate · fix it, then land again`, when the fix is made and only
      the landing is left. A person using the plugin in another repo reported it, and both were
      reproduced in a scratch repo. The stop is recorded in `runs/land-step.md`, which a patch round
      never changes, and `needs_of()` in `scripts/sdlc.py` asks for the person whenever that record
      exists.
    - **A change a train put back shows less still.** With no recorded stop, it is under Landing while a
      patch round runs and after it is done. When its patch round stops, no need names the round or
      why.
    - **A retired seed's draft stays under Designing (2027-01-02-2).** Retiring a seed whose build was
      being prepared leaves its draft folder behind. Its card stays on the board, and a seed still open
      in the same draft reads `held by seed <id>'s draft`, so the factory won't build it on its own.
      `run_records.seed_draft()` decides from the folder alone and never looks at the register.

    ## Outcome

    On the board and in `/sdlc:status` alike:

    ...
    </persisted-output>

### Call 3

Command:
    cat plan.md; ls -R build runs; git -C ../../.. status --short; git -C ../../.. log --oneline -3
Exit: 0
Output:
    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    build:
    base-shots.md

    runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/
    6f0c7ab54 Close 839-gate-records-hide-what-they-should
    8f3fe9611 Gate and acceptance-check records hide credentials and the text a repo says never to commit
    e40cf4e70 Close 831-notes-stop-holding-a-landing

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/846-cards-follow-the-work && wc -l scripts/sdlc.py scripts/board.py scripts/run_records.py plugins/factory/scripts/*.py scripts/board.html && grep -n "^def needs_of\|^def column\|^def patching_step\|^def seed_context\|^def cli_status\|^def next_up\|^def seed_command\|^def _accept_attempt\|^def cmd_accept\|^def put_back\|^def _close_line\|^def _nit_claims\|^def cmd_status" scripts/sdlc.py
Exit: 0
Output:
         425 plugins/factory/scripts/parking.py
        1214 plugins/factory/scripts/patch_round.py
         268 plugins/factory/scripts/round_edits.py
         812 plugins/factory/scripts/run_state.py
        4881 plugins/factory/scripts/train.py
        1141 plugins/factory/scripts/trial.py
         463 plugins/factory/scripts/tuning.py
        2185 scripts/board.html
       66847 total
    4989:def cmd_accept(root: Path, ident: str, base: str | None = None) -> int:
    8732:def put_back(home: Path, branch: str, trunk: str | None) -> bool:
    9705:def needs_of(rec: dict) -> list[str]:
    9891:def patching_step(rec: dict) -> str | None:
    9925:def column(entry: dict) -> str:
    13547:def seed_command(
    13582:def seed_context(home: Path, reading=_UNREAD) -> tuple[bool, bool, dict[str, list[str]]]:
    13595:def next_up(home: Path, cfg: dict, holding: list[dict], today: date, reading=_UNREAD) -> dict:
    14860:def _nit_claims(home: Path, ids: list[str], listed=_UNREAD) -> dict[str, str]:
    18433:def _close_line(rec: dict, a: dict) -> str:
    18853:def cli_status(root: Path, home: Path, args) -> int:

### Call 5

Command:
    grep -n "def open_changes\|def _status_rec\|put_back(\|in_flight\|land_stop\|patch_reading\|patch_amended" scripts/sdlc.py | head -80
Exit: 0
Stages: 0 0
Output:
    12744:    elif base["register"]["backend"] == "issues" and not in_flight:
    12754:    if not in_flight and (why := _base_land_refusal(home, cfg)):
    12760:    if land != LAND_MODES[0] or in_flight:
    17160:    land, in_flight = _base_land(home, cfg), "setup" in record_proposals(home)
    17161:    if not in_flight and (why := _base_land_refusal(home, cfg)):
    17165:    if land != LAND_MODES[0] or in_flight:
    17183:        if code == 0 and in_flight:
    18280:def _print_units(rel: dict, a: dict, in_flight: list) -> None:
    18282:    for one the release `in_flight` holds, which has its own line."""
    18286:    for u in [u for u in rel["units"] if u["name"] not in in_flight]:
    18435:    stopped train put back (`put_back()`, 487): marked dropped, or behind the base branch while its
    18744:    in_flight = said["units"] if said else []
    18746:    if rdue and rdue["due"] and None not in in_flight:
    18749:            if (u.get("due") or {}).get("due") and u["name"] not in in_flight]  # fmt: skip
    18963:            "land_stop": run_records.read_land_stop(folder) if rec["stage"] == "test" else None,
    18969:        reading["in_flight"], problem = run_records.landing(folder, rec["stage"])
    19002:        # `shipped`, `needs_of()` reads only `problems`, `land_stop` and `loop_idle` (with `id`): a
    19009:            "land_stop": run_records.read_land_stop(folder),
    19015:        rec["put_back"] = rec["kind"] == "shipped" and put_back(home, rec["branch"], a["trunk"])
    19019:        rec["patch"] = where and run_records.patch_reading(

### Call 6

Command:
    grep -n "^def \|^[A-Z_]* = " scripts/run_records.py | grep -in "land\|patch\|seed\|vouch\|amend\|STOP\|BEGIN" 
Exit: 0
Stages: 0 0
Output:
    305:2548:GATE_RECORD_RE = re.compile(r"^build/(?:(?:round|land)-\d+\.gate|gate|land-accept)\.md$")
    306:2550:TONES = {"PASS": "pass", "CHANGES": "changes", "FAIL": "stop", "READY": "pass", "ESCALATE": "stop"}
    313:2671:def read_land_step(text: str) -> dict | None:
    314:2697:def read_land_times(text: str) -> list[dict]:
    345:3396:def land_asks(listing) -> int:
    354:3538:def land_sinces(text: str) -> list[datetime]:
    355:3543:def landing_accepts(text: str) -> int:
    372:3700:SCOPE_RE = re.compile(r"^Scope: (round|land_rest|bisect|pr_rest|pr)\s*$")
    373:3704:REMOTE_RE = re.compile(r"^Remote: (round_remote|land_remote|bisect_remote)\s*$")
    382:3759:def vouched_in(ledger: Path, change: str, record: str, text: str) -> bool:
    396:3964:PRIVATE_BEGIN = <redacted> [A-Z0-9 ]*PRIVATE KEY-----"
    412:4106:QUEUE_LEVELS = ("land", "urgent", "normal")
    494:5069:SEEDS = REPORTS / "seeds"
    495:5070:SEED_ENTRY = "entry.md"
    496:5071:SEED_OPENED = "opened"
    500:5077:SEED_STATES = ("intent", "specifying", "waits", "undrafted")
    504:5088:SPIKE_ROW_KEYS = ("seed", "started", "ended", "kept", "base", "figures", "why")
    506:5111:def seed_entries(text: str) -> list[tuple[str, str]]:
    508:5137:def seed_draft(folder: Path, now: float) -> dict | None:
    509:5187:def seed_drafts(home: Path, now: float) -> list[dict]:

### Call 7

Command:
    sed -n 295,352p scripts/run_records.py; sed -n 740,805p scripts/run_records.py; sed -n 2665,2700p scripts/run_records.py; sed -n 5060,5194p scripts/run_records.py
Exit: 0
Output:
            if (read(SPEC_SESSIONS.as_posix()) or "").split():
                read(COSTS.as_posix())
            if (started := spec_running(folder, now)) is not None:
                state, since = "specifying", started
            elif (folder / SPEC_DRAFT).is_file():
                state = "waits"
            else:
                state = "undrafted"
        return {"seed": folder.name, "ids": [i for i, _ in entries], "title": title, "tier": tier,
                "state": state, "since": since, "problems": problems}  # fmt: skip


    def seed_drafts(home: Path, now: float) -> list[dict]:
        """Every seed folder under the main checkout's SEEDS that is still a draft (`seed_draft()`), in
        name order; none when the folder isn't there or won't list."""
        try:
            folders = sorted(p for p in (home / SEEDS).iterdir() if p.is_dir())
        except OSError:
            return []
        return [card for f in folders if (card := seed_draft(f, now)) is not None]

### Call 8

Command:
    grep -n "def _record_land\|def read_land_step\|def patch_rounds\|def patch_amended\|def _other_folders\|def _seed_items\|def cmd_seed\b\|def cmd_seed(" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4567:def patch_rounds(folder: Path) -> list[int]:
    plugins/factory/scripts/factory.py:5391:def _record_land(
    plugins/factory/scripts/factory.py:14945:def _seed_items(main: Path) -> tuple[list[dict], list[str] | None, str | None, dict]:
    plugins/factory/scripts/factory.py:15144:def _other_folders(main: Path, lead: str, ids: list[str]) -> list[str]:
    plugins/factory/scripts/factory.py:15168:def cmd_seed(
    plugins/factory/scripts/patch_round.py:1207:def patch_amended(root: Path, folder: Path) -> list[int]:

### Call 9

Command:
    F=plugins/factory/scripts/factory.py; sed -n 4560,4585p $F; sed -n 5380,5470p $F; grep -n "^def read_land_step" -A30 $F
Exit: 0
Output:
    def cmd_verdicts(
        root: Path, ident: str, head: str | None, record: bool = False, now: datetime | None = None
    ) -> int:
        """The review rounds and the decision so far, and the step the loop takes next:

        - `build`: no builder report yet: run the builder (`build/round-1.md`).
        - `gate`: run `gate` on `round`'s build, which no attempt has judged as it stands now.
        - `parked`: the host answered `round`'s gate busy (`runs/parked.md`, `parked`): wait until its
          `retry` (`park --wait`), then read again; past its `deadline` the park is a `stop` whose
          way is `parked`.
        - `fix`: the gate is red on `round`'s build: resume the builder with
          `build/round-<round>.gate.md`; its report is added to `build/round-<round>.md`. A red gate
          more than `GATE_FIXES` times in a round is a `stop`.
        - `review`: run the reviewers for `round` (all of them, or the `missing` ones), once its
          gate is green or the base branch names none (`gate` null, `gate_why`).
        - `arbitrate`: run the arbiter on `round`'s changes, before any rework.
        - `rework`: resume the builder with `round`'s kept changes; its report is
          `build/round-<round+1>.md`. Never when the round stopped the run early (`early_stop()`):
          `stuck`, the changes its arbiter kept two rounds running, or `untestable`, the requirements
          its builder report says no test can show. A person's step (`person`, `person_steps()`)

### Call 10

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def read_land_step\|def land_step_text" -A32 $F | head -80
Exit: 0
Stages: 0 0
Output:
    5379-        lines.append(f"TRAIN: {placed['k']} of {placed['n']}")
    5380-    if waits := out.get("waits"):
    5381-        lines.append(f"WAITS: {waits}")
    5382-    if after:
    5383-        lines.append(f"AFTER: {after}")
    5384-    lines += [
    5385-        f"LEFT-OUT: {s['role']}: {' '.join(s['why'].split())}" for s in out.get("left_out") or []
    5386-    ]
    5387-    lines += [f"- PROBLEM: {' '.join(p.split())}" for p in problems]
    5388-    return "\n".join(line.rstrip() for line in lines) + "\n"
    5389-
    5390-
    5391-def _record_land(
    5392-    root: Path,
    5393-    folder: Path,
    5394-    step: str,
    5395-    problems: list[str] = (),
    5396-    waits: str | None = None,
    5397-    after: str | None = None,
    5398-    left_out: list[dict] | None = None,

### Call 11

Command:
    grep -rn "read_land_step\|land_step_text" plugins/factory/scripts/ scripts/ tests/ | grep -v "^.*#" | head -40; grep -n "STEP_RE\|AFTER_RE\|PROBLEM_RE\|WAITS_RE\|TRAIN_RE =" scripts/run_records.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_land_base.py:1595:        factory.land_step_text(earlier, "2000-01-01T00:00:00Z"), encoding="utf-8", newline="\n"
    tests/test_land_base.py:1886:    step = factory.run_records.read_land_step(
    tests/test_land_base.py:1918:    step = factory.run_records.read_land_step(
    tests/test_land_base.py:3270:    step = factory.run_records.read_land_step(
    tests/test_land_base.py:3453:    assert factory.run_records.read_land_step(text)["problems"] == [
    tests/test_train_loop.py:100:    return factory.run_records.read_land_step(
    tests/test_train_loop.py:444:    step = factory.run_records.read_land_step(
    tests/test_train_loop.py:845:    step = factory.run_records.read_land_step(
    tests/test_board.py:2277:    """133: each landing record in the fixture is what `land_step_text()` writes for its fields."""
    tests/test_board.py:2282:        rec = factory.run_records.read_land_step(text)
    219:PROBLEM_RE = re.compile(r"^- PROBLEM: (.+?)\s*$")
    222:STEP_RE = re.compile(r"^STEP: ([a-z]+)\s*$")
    237:AFTER_RE = re.compile(r"^AFTER: ([a-z]+)\s*$")
    364:TRAIN_RE = re.compile(r"^TRAIN: (\d+) of (\d+)\s*$")
    367:WAITS_RE = re.compile(r"^WAITS: (.+?)\s*$")
    446:    found = [m.group(1) for m in map(PROBLEM_RE.match, lines) if m]
    761:    step = STEP_RE.match(lines[0]) if lines else None
    764:    after = [m.group(1) for m in map(AFTER_RE.match, lines) if m]
    767:        "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
    785:    step = STEP_RE.match(lines[0]) if lines else None

### Call 12

Command:
    sed -n 2265,2300p tests/test_board.py; sed -n 1260,1330p scripts/board.py; sed -n 830,860p scripts/run_records.py
Exit: 0
Output:
            return False
        return bool(rec and rec["train"])


    def _train_table(text: str) -> dict | None:
        """The train state's `text` parsed, exactly when `factory.py`'s `read_train()` would accept it:
        a dict with a list `order` and a dict `changes`; else None."""
        try:
            data = json.loads(text)
        except ValueError:
            return None
        ok = isinstance(data, dict) and isinstance(data.get("order"), list)
        return data if ok and isinstance(data.get("changes"), dict) else None


    def train_order(text: str) -> list | None:
        """The train state's `order` from its `text`, exactly when `factory.py`'s `read_train()` would
        accept it (`_train_table()`), else None (463 R10). Opens no file: the caller reads
        `TRAIN_STATE`."""
        train = _train_table(text)

### Call 13

Command:
    grep -n "land_stop\|put_back\|in_flight\|patch_reading\|\"patch\"\|needs_of\|sdlc.column\|def yours\|def next_action\|YOURS_WHY\|PATCHING_WHY\|landing-stopped\|seed_drafts\|def register\|def state\|patching_step\|patch_amended\|_patch_rounds\|WAITING" scripts/board.py
Exit: 0
Output:
    778:    entry["land_stop"] = (
    810:    entry["needs"] = sdlc.needs_of(entry)
    814:    entry["column"] = sdlc.column(entry)
    874:WAITING = ("needs-you", "stalled", "ready")
    875:# An escalation's own needs at `test` (`sdlc.needs_of()`'s words), the open escalation's row.
    879:YOURS_WHY = {
    880:    "landing-stopped": "The landing stopped at a step, and waits for you to fix what it names.",
    890:PATCHING_WHY = "The landing stopped, and patch round {} is running to fix it: wait for it."
    893:def yours(entry: dict) -> dict | None:
    899:    are `needs_of()`'s own, its `fix:` ones counted as one; a need a named state's words leave out
    909:    if column not in WAITING:
    917:    stop = entry.get("land_stop")
    924:        state, icon = "landing-stopped", "stop"
    928:            why = PATCHING_WHY.format(patching["round"])
    979:        "why": why or YOURS_WHY[state],
    1483:    if not (stage == "test" or stage == "shipped" and entry.get("put_back")):
    1504:def next_action(entry: dict) -> str:
    1506:    decision and the decisions its `needs` still holds (`sdlc.needs_of()`, so the step follows what
    1568:    if step := sdlc.patching_step(entry):
    1623:            if entry.get("put_back")

### Call 14

Command:
    sed -n 195,260p scripts/board.py; sed -n 338,420p scripts/board.py
Exit: 0
Output:
                    card["progress"]["unattended"] = True
            return
        for card in train:
            card["loop_idle"] = True
            card["needs"] = sdlc.needs_of(card)
            card["answered"] = sdlc.answered(card)
            card["next"] = next_action(card)
            card["column"] = sdlc.column(card)
            card["yours"] = yours(card)


    def train_run_held(home: Path) -> bool:
        """Whether another process holds the train's run lock now (`sdlc.train_run_held()`, which
        `status` asks too)."""
        return sdlc.train_run_held(home)


    def _common_dir(home: Path) -> Path | None:
        """`home`'s git common dir, None outside git: `sdlc.git_common_dir()`, the one reader (413)."""
        return sdlc.git_common_dir(home)

### Call 15

Command:
    sed -n 640,830p scripts/board.py
Exit: 0
Output:
        entry["answered"] = sdlc.answered(entry)
        entry.update(unbuilt_row(entry))
        entry["next"] = next_action(entry)
        entry["column"] = sdlc.column(entry)
        # Its one row of what it waits on (457), read last, from what is set above.
        entry["yours"] = yours(entry)
        return entry


    def _opened(folder: Path, rec: dict) -> tuple[str | None, float | None]:
        """When the change was opened (455 R9), as text and as a timestamp: its intent's `opened:`
        stamp when it parses (`sdlc.opened_at()`), else its `created:` date from its midnight UTC,
        else `(None, None)`."""
        text = (folder / "intent.md").read_text(encoding="utf-8", errors="replace")
        if (at := sdlc.opened_at(text)) is not None:
            return (sdlc.frontmatter_list(text, "opened") or [""])[0], at.timestamp()
        try:
            day = date.fromisoformat(str(rec.get("created") or ""))
        except ValueError:
            return None, None

### Call 16

Command:
    grep -n "def card_reading\|def empty_card_reading\|def reading\b\|def reading(" scripts/run_records.py; grep -n '"patch"' scripts/run_records.py | head; sed -n 1460,1490p scripts/run_records.py; sed -n 1685,1800p scripts/run_records.py
Exit: 0
Output:
            ("live", None, "train"),  # added, then refused before its commit (604)
            ("live", "landed", "land --close"),
            ("live", "proposed", "land --close"),  # its pull request opened (555)
            ("proposed", "landed", "land --close"),  # GitHub merged it, and close finished it
            # A named check red on its open pull request (708 R8): back in line, `reproposes` kept.
            ("proposed", "live", "land --close"),
            ("live", "ejected", "train --eject"),
            ("live", None, "train --stop"),
            ("proposed", None, "train --stop"),  # left proposed, for /sdlc:close
            ("landed", None, "train --stop"),
            ("ejected", None, "train --stop"),
            ("landed", None, "train"),  # the train ended
            ("ejected", None, "train"),
        ),
        "builds": (None, "landed", "ejected"),
    }


    def train_state(train: dict | None, held: bool) -> str | None:
        """The landing train's state, one of `TRAIN_LIFECYCLE`'s, from its state file as

### Call 17

Command:
    sed -n 2040,2075p scripts/run_records.py; sed -n 1286,1300p scripts/run_records.py; sed -n 1200,1240p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
        """Each line of `text` outside a fenced code block."""
        fence = None
        for line in text.splitlines():
            m = FENCE_MARK_RE.match(line)
            if fence:
        commit = "REBASE_HEAD" if factory._rebasing(root) else "HEAD"
        code, held = factory._git_call(
            root, ("cat-file", "blob", f"{commit}:{record.relative_to(root).as_posix()}"), "text"
        )
        return code == 0 and held == record.read_text(encoding="utf-8")


    def patch_amended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
        are in its landing commit, oldest first: the rounds `land_message()` names (480)."""
        return sorted(
            k
            for k in factory.done_patches(root, folder)
            if factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
        )

### Call 18

Command:
    wc -l tests/test_patch_lifecycle.py && sed -n 1,200p tests/test_patch_lifecycle.py
Exit: 0
Output:
        return sdlc.needs_of(_reading(root, folder))


    def _column(root: Path, folder: Path, run) -> str:
        rec = {**_reading(root, folder), "unbuilt": []}
        return sdlc.column({**rec, "needs": sdlc.needs_of(rec)})


    def _step(root: Path, folder: Path, run) -> str | None:
        return sdlc.patching_step({**_reading(root, folder), "stage": "shipped", "put_back": True})


    def _live(root: Path, folder: Path, run) -> str | None:
        rows = sdlc.run_records.patch_round_rows(folder, _ledger(root))
        got = board._patching({"stage": "shipped", "put_back": True, "patch_rounds": rows})
        return got and got["step"]


    def _trained(root: Path, folder: Path, more: str = "") -> None:
        """Round 1's ask made a landing train's (581 R5), with `more` lines, vouched again."""

### Call 19

Command:
    sed -n 200,406p tests/test_patch_lifecycle.py; sed -n 1,80p tests/lifecycles.py
Exit: 0
Output:
            for spec in command.specs:
                for each in spec[2] if spec[0] == "group" else (spec,):
                    taken |= set(each[1])
            found[name] = taken
        return found


    def malformed(table: dict, scripts: list[dict[str, set[str]]]) -> list[str]:
        """Each transition, guard or `stays` pair that names a state the table doesn't declare, and
        each command no one of `scripts` (`registered()`) has with the flags it names."""
        known, problems = states(table), []
        if None in table["states"]:
            problems.append("None is no record, never a state")

        def real(command: str) -> bool:
            name, *flags = command.split()
            return command == BY_HAND or any(set(flags) <= s[name] for s in scripts if name in s)

        for source, to, command in table["transitions"]:
            said = f"{source} to {to} by {command}"

### Call 20

Command:
    grep -n "def missing_cells\|def wrong_cells\|def found_in_scripts\|def unlisted\|def keys_read" -A22 tests/lifecycles.py | head -120
Exit: 0
Stages: 0 0
Output:
    217-    return [f"{name} reads the state: list it" for name in sorted(found - listed)] + [
    218-        f"{name} is listed and reads it no more" for name in sorted(listed - found)
    219-    ]
    220-
    221-
    222-# ---------------------------------------------------------------- the diagram
    223-
    224-
    225-def _node(state: str | None) -> str:
    226-    return "[*]" if state is None else re.sub(r"\W+", "_", state)
    227-
    228-
    229-def diagram(table: dict) -> str:
    230-    """The table as Mermaid's `stateDiagram-v2`, no record its start and end: an arrow for each
    231-    move, two commands between the same two states on one, and one command's moves to one state
    232-    from three or more states one arrow, from a node naming them."""
    233-    sources: dict[tuple, list] = {}
    234-    for source, to, command in table["transitions"]:
    235-        sources.setdefault((to, command), []).append(source)
    236-    groups: dict[tuple, str] = {}

### Call 21

Command:
    sed -n 860,990p scripts/board.py; sed -n 1470,1660p scripts/board.py
Exit: 0
Output:
            asked = [n.removeprefix("confirm ") for n in entry["needs"] if n.startswith("confirm ")]
            what = " and ".join(filter(None, [", ".join(ids), *asked]))
            return f"{step} for {what}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
        if stage == "test" and (restart := [n for n in entry.get("needs") or []
                                            if n.startswith("restart it: ")]):  # fmt: skip
            # The approach to reconsider, answered with a restart (465 R9): its build offers it.
            return f"{restart[0].removeprefix('restart it: ')} restarts it from its spec"
        if stage == "test" and entry.get("unbuilt"):
            # Answers the build doesn't follow (456 R6): a patch round builds them first.
            return f"/sdlc-factory:build {entry['id']} builds them, then /sdlc-factory:land"
        if "gate it green" in (entry.get("needs") or []):
            # A `gate` reason alone is left: the hand gate, green on the change as it stands, clears it.
            return f"sdlc.py gate {entry['id']}, once its gate's fault is fixed"
        if ids:
            return f"{decide}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
        if entry.get("decision") and stage == "test":
            return "/sdlc:ship, or /sdlc-factory:land with the others ready"
        if entry["mode"] == "factory" and stage in ("design", "build") and entry.get("built"):
            return "the factory is building it: wait for its decision"
        # A spec the factory is drafting (319): never a second one by hand.

### Call 22

Command:
    sed -n 1134,1230p scripts/run_records.py; sed -n 2283,2365p scripts/run_records.py
Exit: 0
Output:
            "looks": read["looks"],
            "accept": accept_verdict(folder), "specifying": read["specifying"],
            "findings": read["findings"], "land_rounds": land_rounds,
            "unbuilt": read["unbuilt"], "patch": read["patch"],
            "patch_rounds": patch_round_rows(folder, ledger, unrun),
        }  # fmt: skip


    def empty_card_reading() -> dict:
        """`card_reading()`'s shape with nothing read, for a card whose reading raised (`board.py`'s
        `_entry()`), so the rest of the card still shows."""
        return {
            "rounds": [], "built": [], "decision": None, "pending": [], "assumed": [], "cost": None,
            "reconsider": False, "restart": False, "shown": [], "ledger_lines": 0, "reasons": [],
            "refs": [], "looks": [], "accept": None, "specifying": False, "findings": [],
            "land_rounds": [], "unbuilt": [], "patch": None, "patch_rounds": [],
        }  # fmt: skip


    def _card_text(

### Call 23

Command:
    sed -n 13530,13800p scripts/sdlc.py
Exit: 0
Output:
            if states[e["title"]] == "building"
        ]
        return {"items": items, "done_milestones": done, "warnings": warnings, "themes": themes,
                "waiting": len(waiting), "building": being_built,
                "all": grouped, "seeds": _standings(ideas, states, holder, taker),
                "startable": startable, "not_started": not_started,
                "in_progress": len(entries) - not_started}  # fmt: skip


    def _standings(
        ideas: list[dict], states: dict[str, str], holder: dict, taker: dict
    ) -> dict[str, dict]:
        """Each idea and bug, by id (294 R1): its `state`, the open change taking it
        (`change`), each title its `After:` names as `{id, title, open, change}` (`open` while it is
        still in the register, `change` the open change, not dropped, taking it), and `depends_on`,
        those changes' numbers, as text, ascending by value: the one reading of a seed's standing
        that `status --json`, the factory's seed path and `/sdlc:intent` share."""
        by_title = {e["title"]: e for e in ideas}
        out: dict[str, dict] = {}
        for e in ideas:

### Call 24

Command:
    grep -n "seed_context\|seed_drafts\|seed_command(" scripts/*.py plugins/factory/scripts/*.py tests/*.py | grep -v "^scripts/sdlc.py:135[4-9][0-9]:.*def " ; sed -n 14860,14890p scripts/sdlc.py
Exit: 0
Output:
            retiring = [i for i, _ in held_entries(text)["retire"] if i in ids]
            for i in [*nits_taken_in(p, ids), *retiring]:
                claims.setdefault(i, p.name)
        return claims


    def _claimed_by(entry: dict, claims: list[tuple[str, str]]) -> str | None:
        """The first open change `claims` (`_open_claims()`) says builds or fixes this entry, by its
        folder name; None when none does."""
        return next((name for ref, name in claims if ref_matches(ref, entry)), None)


    def _as_written(entry: dict | None) -> dict | None:
        """An entry as its own lines hold it: without `after`, which `parse_entries()` resolves to the
        title of an entry still in the file, so a neighbour's removal would read as an edit. The
        `After:` line as written stays in `fields`."""
        return entry and {k: v for k, v in entry.items() if k != "after"}


    def _groom_refusals(home: Path, updated: list[str], before: dict, after: dict) -> list[str]:

### Call 25

Command:
    sed -n 14295,14400p scripts/sdlc.py
Exit: 0
Output:
        if asked:
            context = seed_context(home)
            report["groups"] = [
                {"ids": ids, "command": seed_command(
                    [{"id": i, "title": by_id[i]["title"], "issues": entry_issues(by_id[i])}
                     for i in ids], *context)}
                for ids in asked
            ]  # fmt: skip
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0


    @command(
        "groom",
        "each open seed's facts for a groom: what it cites, what moved since; writes nothing",
        arg("--group", action="append", default=[], metavar="IDS",
            help='"<id> <id>": the command that builds these seeds together, as status names it'),
    )  # fmt: skip
    def cli_groom(root: Path, home: Path, args) -> int:
        return cmd_groom(root, args.group)

### Call 26

Command:
    sed -n 14940,15000p plugins/factory/scripts/factory.py; sed -n 15140,15290p plugins/factory/scripts/factory.py
Exit: 0
Output:
            out["refusals"] += _other_folders(main, ident, ids)
        # 584 R14: a spike open on one of them would append to notes this folder has already taken.
        out["refusals"] += [
            f"{i} has a spike open: finish it with /sdlc-factory:spike {i} first"
            for i in ids if (spike_folder(main, i) / SPIKE_STATE).is_file()
        ]  # fmt: skip
        if out["refusals"]:
            return emit(out, 1)
        # Each seed's spike marks, read before the first write, so an offer writes nothing (608).
        filed = notes_by_seed(main, ids)
        spikes = [{"seed": i, **m} for i, said in filed for m in spike_marks(said)["marks"]]
        open_marks = [s for s in spikes if not s["answered"]]
        on_issues = bool(open_marks) and register_on_issues(main)
        if open_marks and not on_issues and not without_spike and not folder.is_dir():
            offer = [{"seed": s["seed"], "question": s["question"], "settles": s["settles"],
                      "command": f"/sdlc-factory:spike {s['seed']}"} for s in open_marks]  # fmt: skip
            return emit({**out, "spikes": spikes, "spike_offer": offer})
        unspiked = [
            f"{s['seed']}'s design notes ask for a spike first ({s['question'] or s['settles']}), "
            "but a spike can't run with the register on GitHub issues: the build goes on without it"

### Call 27

Command:
    grep -n "_seed_items\|def seed_ids" plugins/factory/scripts/*.py tests/*.py | head; sed -n 1480,1620p tests/test_factory_seed.py
Exit: 0
Output:
    def _as_run() -> str:
        """The build skill as a seed's run reads it (508): `seed.md` holds the seed path and `hold.md`
        the hold, each one's part before `## Step 3` read before the WAIT (in place of Steps 0 and 1,
        or within Step 0), and its Step 3 read at the head of `SKILL.md`'s Step 3, after it; spliced
        back where the text stood, the hold's Step 3 before the seed's."""
        text = SKILL.read_text(encoding="utf-8")
        wait, run = "## Step 2 — WAIT", "## Step 3 — Run it\n"
        assert text.count(wait) == 1 and text.count(run) == 1
        for name in ("seed.md", "hold.md"):
            before, after = (SKILL.parent / name).read_text(encoding="utf-8").split("\n## Step 3", 1)
            text = text.replace(wait, before + "\n" + wait)
            text = text.replace(run, run + "\n## Step 3" + after + "\n")
        return text


    def _bash_commands(text: str) -> list[tuple[int, str]]:
        """Each line of each ```bash block, with its offset in `text`."""
        found, at, inside = [], 0, False
        for line in text.splitlines(keepends=True):
            if line.strip().startswith("```"):

### Call 28

Command:
    grep -n "_record_land" tests/*.py | head -20; grep -n "^def test_\|^from\|^import" tests/test_land.py | head -40; wc -l tests/test_land.py
Exit: 0
Output:
    239:def test_every_module_cache_is_reset_or_named() -> None:
    275:def test_an_in_process_step_answers_in_the_loops_shapes(tmp_path, monkeypatch) -> None:
    326:def test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state(tmp_path, monkeypatch):
    359:def test_a_script_process_outside_the_boundary_set_fails() -> None:
    381:def test_git_calls_leaves_out_an_in_process_call(tmp_path) -> None:
    404:def test_the_boundary_set_is_named() -> None:
    427:def test_the_seed_and_spike_boundary_tests_fail_unmarked(tmp_path) -> None:
    456:def test_a_landed_commit_says_who_passed_its_gate_and_carries_no_review_count(tmp_path) -> None:
    519:def test_a_landed_commit_records_the_kinds_that_made_it_ask(
    553:def test_each_landing_in_a_train_records_its_kinds_through_close(
    620:def test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing(tmp_path, capsys) -> None:
    653:def test_a_confirmed_default_alone_is_never_clear(tmp_path, capsys) -> None:
    667:def test_a_batch_lands_in_order_and_a_conflict_is_resolved_reviewed_and_closed(
    751:def test_a_rebased_change_is_gated_by_the_script_before_its_review(tmp_path, capsys) -> None:
    788:def test_land_verdict_stops_on_a_hand_written_record(tmp_path, capsys, record) -> None:
    815:def test_a_busy_landing_gate_is_a_problem_never_an_eject(tmp_path, capsys) -> None:
    842:def test_a_refused_step_lands_nothing_of_that_change(tmp_path, capsys) -> None:
    876:def test_land_refuses_a_folder_with_an_ignored_record(tmp_path, capsys) -> None:
    897:def test_a_landing_commits_the_agents_findings_and_no_trailer(tmp_path, capsys) -> None:
        2256 tests/test_land.py

### Call 29

Command:
    sed -n 3400,3460p tests/test_land_base.py; sed -n 24,80p tests/test_land.py
Exit: 0
Output:
        _with_cases,
        factory,
        sdlc,
    )
    from train_driver import drive_train
    from train_helpers import _closes, _three

    # A train begun by the person or a batch is refused in an agent's session (688), and a builder
    # may run this suite in one: each test here runs as the person unless it sets the marker.
    pytestmark = pytest.mark.usefixtures("as_the_person")


    @pytest.fixture(autouse=True)
    def _in_process(request, monkeypatch) -> None:
        """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
        if not request.node.get_closest_marker("real_processes"):
            in_process.in_process(monkeypatch, factory, sdlc)


    # ---------------------------------------------------------------- finding its own sdlc

### Call 30

Command:
    tail -30 tests/test_land.py; grep -n "def _repo" -A15 tests/land_helpers.py | head -20
Exit: 0
Stages: 0 0
Output:
        body = _git(tree, "log", "-1", "--format=%B")
        assert body.count("Patched (patch-1): ") == 1, body
        assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
        assert factory.patch_round.patch_unamended(tree, folder) == []
    34:def _repo(tmp_path: Path) -> Path:
    35-    root = tmp_path / "host"
    36-    root.mkdir()
    37-    (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    38-    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    39-    _git(root, "init", "-q", "-b", "main")
    40-    _git(root, "add", "-A")
    41-    _git(root, "commit", "-q", "-m", "init")
    42-    return root
    43-
    44-
    45-def _ready(
    46-    root: Path, slug: str, first_line: str, impact: str = "minor", reviewed: bool = True
    47-) -> Path:
    48-    """A change made by `sdlc.py new`, built (its README's first line), at `stage: test` with the
    49-    approver's READY and its proposed impact, as a factory run leaves one: with `reviewed`, one

### Call 31

Command:
    cat >> tests/test_land.py <<'EOF'


    # ---------------------------------------------------------------- 846: a stop counts its rounds


    def _stopped_folder(tmp_path: Path, rounds: list[int]) -> tuple[Path, Path]:
        """Change 001 at `stage: test` with an ask record for each of `rounds`, none vouched."""
        root = _repo(tmp_path)
        folder = root / ".sdlc" / "work" / "001-stopped"
        (folder / "build").mkdir(parents=True)
        (folder / "intent.md").write_text("---\nid: 001\nstage: test\n---\n", encoding="utf-8")
        for k in rounds:
            factory.patch_path(folder, k, "ask").write_text("BASE-TREE: x\n", encoding="utf-8")
        return root, folder


    @pytest.mark.parametrize("step", ["stop", "eject"])
    def test_a_stop_records_how_many_patch_rounds_came_before_it(tmp_path, step) -> None:
        """846 R1: a `stop` or an `eject` records `PATCH-ROUNDS: <k>`, the highest round any ask record
        names, vouched or not, and 0 with none; no other step records the line."""
        root, folder = _stopped_folder(tmp_path, [1, 2])
        factory._record_land(root, folder, step, ["red"])
        text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        assert "PATCH-ROUNDS: 2\n" in text, text
        assert factory.run_records.read_land_step(text)["patched"] == 2
        assert factory.run_records.read_land_stop(folder)["patched"] == 2

        root, folder = _stopped_folder(tmp_path / "none", [])
        factory._record_land(root, folder, step, ["red"])
        text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        assert "PATCH-ROUNDS: 0\n" in text, text

        root, folder = _stopped_folder(tmp_path / "checks", [1])
        factory._record_land(root, folder, "checks")
        text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        assert "PATCH-ROUNDS" not in text, text
        assert factory.run_records.read_land_step(text)["patched"] is None


    def test_a_stop_from_before_the_count_still_reads(tmp_path) -> None:
        """846 R2: a record in the shape written before `PATCH-ROUNDS:` reads `patched: None`, with the
        `after` and `problems` it read before."""
        folder = tmp_path / "001-old"
        (folder / "runs").mkdir(parents=True)
        old = "STEP: stop\nROUND: 1\nMOVES: 0\nLIMIT: 3\nSINCE: 2026-12-01T00:00:00Z\nAFTER: gate\n"
        (folder / factory.run_records.LAND_STEP).write_text(old + "- PROBLEM: red\n", encoding="utf-8")
        assert factory.run_records.read_land_stop(folder) == {
            "after": "gate", "problems": ["red"], "patched": None,
        }  # fmt: skip
        step = factory.run_records.read_land_step(old)
        assert step["patched"] is None and step["after"] == "gate" and step["problems"] == []
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "patch_rounds_came_before or before_the_count" -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
                "after": "gate", "problems": ["red"], "patched": None,
            }  # fmt: skip
    E       AssertionError: assert {'after': 'ga...ems': ['red']} == {'after': 'ga...atched': None}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Right contains 1 more item:
    E         {'patched': None}
    E         Use -v to get more diff

    tests/test_land.py:2303: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_stop_records_how_many_patch_rounds_came_before_it[stop]
    FAILED tests/test_land.py::test_a_stop_records_how_many_patch_rounds_came_before_it[eject]
    FAILED tests/test_land.py::test_a_stop_from_before_the_count_still_reads - As...
    3 failed, 96 deselected in 0.79s

### Call 32

Command:
    sed -n 360,370p scripts/run_records.py; grep -n "LEFT_OUT_RE =" scripts/run_records.py
Exit: 0
Output:
    # (`costs.jsonl`'s `role`, `runs/<role>.sessions`), a build step or a landing step. `factory.py`'s.
    RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
    MOVES_RE = re.compile(r"^MOVES: ?(\d*)\s*$")
    # The change's place in a landing train, `TRAIN: <k> of <n>`, on a record of a change a train names.
    TRAIN_RE = re.compile(r"^TRAIN: (\d+) of (\d+)\s*$")
    # What a change in a train waits on, `WAITS: stack on <change>` or `WAITS: close after <change>`,
    # on its `wait` record: the live change before it.
    WAITS_RE = re.compile(r"^WAITS: (.+?)\s*$")
    # Each landing step's time, a row as the next step replaces it (`_record_land()`), amended into the
    # change's commit with the rest of its records: what the board's typical landing times read.
    LAND_TIMES = Path("runs") / "land-times.jsonl"
    246:LEFT_OUT_RE = re.compile(r"^LEFT-OUT: ([a-z]+): (.+?)\s*$")

### Call 33

Command:
    python3 - <<'EOF'
    import re
    p='scripts/run_records.py'
    s=open(p).read()
    old='''WAITS_RE = re.compile(r"^WAITS: (.+?)\\s*$")
    '''
    new='''WAITS_RE = re.compile(r"^WAITS: (.+?)\\s*$")
    # How many patch rounds came before a stop (846 R1), on a `stop` or `eject` record alone: a round
    # numbered above it was opened after the stop. A record without it can't tell the order.
    PATCHED_RE = re.compile(r"^PATCH-ROUNDS: (\\d+)\\s*$")
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    after = [m.group(1) for m in map(AFTER_RE.match, lines) if m]
        return {
            "after": after[0] if after else None,
            "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
        }
    '''
    new='''    after = [m.group(1) for m in map(AFTER_RE.match, lines) if m]
        patched = [int(m.group(1)) for m in map(PATCHED_RE.match, lines) if m]
        return {
            "after": after[0] if after else None,
            "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
            "patched": patched[0] if patched else None,
        }
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    rnd, moves, limit = field(ROUND_RE), field(MOVES_RE), field(LIMIT_RE)
    '''
    new='''    rnd, moves, limit = field(ROUND_RE), field(MOVES_RE), field(LIMIT_RE)
        patched = field(PATCHED_RE)
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''        "left_out": [{"role": m.group(1), "why": m.group(2)}
                         for m in map(LEFT_OUT_RE.match, lines) if m],
        }  # fmt: skip


    def read_land_times'''
    new='''        "left_out": [{"role": m.group(1), "why": m.group(2)}
                         for m in map(LEFT_OUT_RE.match, lines) if m],
            "patched": int(patched) if patched else None,
        }  # fmt: skip


    def read_land_times'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "its problems as the factory worded them, the plain line first" scripts/run_records.py
Exit: 0
Output:
    755:    the record names none) and its problems as the factory worded them, the plain line first. None

### Call 34

Command:
    python3 - <<'EOF'
    p='scripts/run_records.py'
    s=open(p).read()
    old='''    the record names none) and its problems as the factory worded them, the plain line first. None'''
    new='''    the record names none), its problems as the factory worded them, the plain line first, and
        `patched`, how many patch rounds came before it (`PATCH-ROUNDS:`, 846), None on a record
        written before that line, whose order with a round can't be told. None'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)

    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    if after:
            lines.append(f"AFTER: {after}")
        lines += [
            f"LEFT-OUT:'''
    new='''    if after:
            lines.append(f"AFTER: {after}")
        if out.get("patched") is not None:
            lines.append(f"PATCH-ROUNDS: {out['patched']}")
        lines += [
            f"LEFT-OUT:'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    each reviewer the round left out (`LEFT-OUT: <role>: <why>`, 651 R3), and on a stop the step
        it stopped after and why, each problem one line."""'''
    new='''    each reviewer the round left out (`LEFT-OUT: <role>: <why>`, 651 R3), and on a stop the step
        it stopped after, how many patch rounds came before it (`PATCH-ROUNDS:`, when `out` has
        `patched`, 846) and why, each problem one line."""'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    if step not in ("stop", "eject"):
            after = None
        elif after is None and old:
            after = old["after"] if old["step"] in ("stop", "eject") else old["step"]
    '''
    new='''    if step not in ("stop", "eject"):
            after = None
        else:
            out["patched"] = max(patch_rounds(folder), default=0)
            if after is None and old:
                after = old["after"] if old["step"] in ("stop", "eject") else old["step"]
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    records the step it stopped after, `after` when given (`train --begin`'s, 583), else the one
        the record named, and `problems`;'''
    new='''    records the step it stopped after, `after` when given (`train --begin`'s, 583), else the one
        the record named, the highest patch round an ask record names (`patch_rounds()`, 0 with none:
        846 R1, so a round numbered above it came after the stop), and `problems`;'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "patch_rounds_came_before or before_the_count" -p no:randomly 2>&1 | tail -3; uv run --group dev pytest -q tests/test_board.py -k "lands_as_the_factory_writes" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_land.py::test_a_stop_records_how_many_patch_rounds_came_before_it[stop]
    FAILED tests/test_land.py::test_a_stop_records_how_many_patch_rounds_came_before_it[eject]
    2 failed, 1 passed, 96 deselected in 0.41s
    .                                                                        [100%]
    1 passed, 786 deselected in 0.46s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_land.py -k "patch_rounds_came_before" -p no:randomly 2>&1 | grep -E "^E" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-9391/test_a_stop_records_how_many_p0/none/host'
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-9391/test_a_stop_records_how_many_p1/none/host'

### Call 36

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''    """Change 001 at `stage: test` with an ask record for each of `rounds`, none vouched."""
        root = _repo(tmp_path)'''
    new='''    """Change 001 at `stage: test` with an ask record for each of `rounds`, none vouched."""
        tmp_path.mkdir(parents=True, exist_ok=True)
        root = _repo(tmp_path)'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "patch_rounds_came_before or before_the_count" -p no:randomly 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed, 96 deselected in 0.42s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_land.py -k "patch_rounds_came_before" -p no:randomly 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: STEP: stop
    E         ROUND:
    E         MOVES: 0
    E         LIMIT: 3

### Call 38

Command:
    uv run --group dev pytest -q tests/test_land.py -k "patch_rounds_came_before or before_the_count" -p no:randomly 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert None == 2
    E       assert None == 2
    2 failed, 1 passed, 96 deselected in 0.35s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_land.py -k "patch_rounds_came_before or before_the_count" -p no:randomly 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    3 passed, 96 deselected in 0.38s

### Call 40

Command:
    python3 - <<'EOF'
    p='tests/test_patch_lifecycle.py'
    s=open(p).read()
    old='''def _step(root: Path, folder: Path, run) -> str | None:'''
    new='''# A landing that stopped before any patch round (846 R3): round 1 was opened after it.
    STOP = {"after": "gate", "problems": ["red"], "patched": 0}


    def _fix(root: Path, folder: Path, run, in_flight: bool = False) -> dict | None:
        return sdlc.land_fix({**_reading(root, folder), "land_stop": STOP, "in_flight": in_flight})


    def _fix_in_flight(root: Path, folder: Path, run) -> dict | None:
        return _fix(root, folder, run, in_flight=True)


    def _step(root: Path, folder: Path, run) -> str | None:'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    "sdlc.patching_step": (_step, {'''
    new='''    # The round that answers a stopped landing (846 R3), and none while a landing is in flight.
        "sdlc.land_fix": (_fix, {
            None: None, "running": {"state": "running", "round": 1, "why": None},
            "done": {"state": "done", "round": 1, "why": None},
            "stopped": {"state": "stopped", "round": 1, "why": "red"}, "aside": None,
            IN_FLIGHT: None,
        }),
        "sdlc.patching_step": (_step, {'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''OPEN_ROUND = f"{NAME}'s patch round 1 is open: no order changes under it"
    '''
    new='''OPEN_ROUND = f"{NAME}'s patch round 1 is open: no order changes under it"
    # A reader's cell for a landing in flight, whatever its round's state (846 R3).
    IN_FLIGHT = "in flight"
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''def _reads(module: str, fn: ast.AST) -> bool:'''
    new='''@pytest.mark.parametrize("state", STATES)
    def test_no_round_answers_a_stop_while_a_landing_is_in_flight(tmp_path, capsys, state) -> None:
        """846 R3: `land_fix()` has a cell for a landing in flight, and answers it in every state."""
        ask, cells = READERS["sdlc.land_fix"]
        assert IN_FLIGHT in cells, "give sdlc.land_fix a cell for a landing in flight"
        root, folder = _at(tmp_path, state)
        assert _fix_in_flight(root, folder, None) == cells[IN_FLIGHT]


    def _reads(module: str, fn: ast.AST) -> bool:'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_lifecycle.py -k "cell or in_flight or left_out" 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_patch_lifecycle.py::test_every_reader_says_what_its_cell_does[aside]
    FAILED tests/test_patch_lifecycle.py::test_no_round_answers_a_stop_while_a_landing_is_in_flight[None]
    FAILED tests/test_patch_lifecycle.py::test_no_round_answers_a_stop_while_a_landing_is_in_flight[running]
    FAILED tests/test_patch_lifecycle.py::test_no_round_answers_a_stop_while_a_landing_is_in_flight[done]
    FAILED tests/test_patch_lifecycle.py::test_no_round_answers_a_stop_while_a_landing_is_in_flight[stopped]
    FAILED tests/test_patch_lifecycle.py::test_no_round_answers_a_stop_while_a_landing_is_in_flight[aside]
    FAILED tests/test_patch_lifecycle.py::test_no_reader_of_the_state_is_left_out_of_the_table
    11 failed, 1 passed, 7 deselected in 2.28s

### Call 41

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''def needs_of(rec: dict) -> list[str]:
    '''
    new='''def land_fix(rec: dict) -> dict | None:
        """The patch round that answers a stopped landing (846 R3), `{state, round, why}`, from fields
        already read: `stage`, `in_flight` (`run_records.landing()`), `land_stop` (with `patched`,
        `run_records.read_land_stop()`), `patch` (`run_records.patch_reading()`), `put_back` and
        `patch_amended`. None while a landing is in flight, whatever its rounds say: it is the
        landing's. With a stop at `test` or `shipped`, the newest vouched round while it is numbered
        above the rounds the stop counted and is running, done or stopped; never when the stop counted
        none (`patched` None, the order unknown). With no stop, on a change a train put back at
        `shipped`, its newest round while running or stopped, or done and not yet amended in
        (`patch_amended` false). Else None. It reads nothing itself."""
        patch, stage, stop = rec.get("patch"), rec.get("stage"), rec.get("land_stop")
        if rec.get("in_flight") or not patch or patch.get("state") not in ("running", "done", "stopped"):
            return None
        fix = {"state": patch["state"], "round": patch["round"], "why": patch.get("why")}
        if stop and stage in ("test", "shipped"):
            patched = stop.get("patched")
            return fix if patched is not None and patch["round"] > patched else None
        if stage == "shipped" and rec.get("put_back"):
            return None if patch["state"] == "done" and rec.get("patch_amended") else fix
        return None


    def needs_of(rec: dict) -> list[str]:
    '''
    assert s.count(old)==1; s=s.replace(old,new)

    old='''    if stage in ("test", "shipped") and (stop := rec.get("land_stop")):
            said = f"landing stopped at {stop.get('after') or 'a step'}"
            # Begin's stop names no landing step to fix and rerun: its problem says why, and the way on,
            # without a comma, which `status` joins needs with (583).
            if stop.get("after") == run_records.BEGIN_AFTER and stop.get("problems"):
                said += ": " + stop["problems"][0].replace(", ", "; ").replace(",", ";")
            needs.append(said)
        elif stage in ("test", "shipped") and rec.get("loop_idle"):
            needs.append(f"landing loop not running: rerun /sdlc-factory:land {rec.get('id')}")
        if stage in ("shipped", "dropped"):
            return needs
    '''
    new='''    fix = land_fix(rec)
        if stage in ("test", "shipped") and (stop := rec.get("land_stop")):
            said = f"landing stopped at {stop.get('after') or 'a step'}"
            # Begin's stop names no landing step to fix and rerun: its problem says why, and the way on,
            # without a comma, which `status` joins needs with (583).
            if stop.get("after") == run_records.BEGIN_AFTER and stop.get("problems"):
                said += ": " + stop["problems"][0].replace(", ", "; ").replace(",", ";")
            # A patch round opened since answers it (846 R4); a stopped one's need is the round's own.
            if fix is None:
                needs.append(said)
        elif stage in ("test", "shipped") and rec.get("loop_idle"):
            needs.append(f"landing loop not running: rerun /sdlc-factory:land {rec.get('id')}")
        if stage in ("shipped", "dropped"):
            if stage == "shipped" and fix and fix["state"] == "stopped":
                needs.append(f"patch round {fix['round']} stopped: {fix['why']}")
            return needs
    '''
    assert s.count(old)==1; s=s.replace(old,new)

    old='''    if entry.get("stalled"):
            return "stalled"
        if stage in ("shipped", "dropped") or entry.get("in_flight") or entry.get("shipping"):
            return "landing"
    '''
    new='''    if entry.get("stalled"):
            return "stalled"
        if entry.get("shipping"):
            return "landing"
        # A patch round answering a stopped or put-back landing (846 R5), ahead of the Landing rule,
        # which every `shipped` change meets: `land_fix()` is None while a landing is in flight.
        fix = (land_fix(entry) or {}).get("state")
        if fix in ("running", "done"):
            return "building" if fix == "running" else "ready"
        if stage in ("shipped", "dropped") or entry.get("in_flight"):
            return "landing"
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_lifecycle.py -k "cell or in_flight or left_out" 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    ............                                                             [100%]
    12 passed, 7 deselected in 3.32s

### Call 42

Command:
    grep -n "put_back\|land_stop\|landing stopped\|patch_reading\|Landing stopped" tests/test_status.py | head -40; grep -n "put_back\|Landing stopped\|landing-stopped\|PATCHING_WHY\|PRECEDENCE" tests/test_board.py | head -40
Exit: 0
Stages: 0 0
Output:
    8245:    ("landing-stopped", {"stage": "test", "decision": "READY", "progress": LAND_STOP,
    8247:     "stop", "Landing stopped at gate · fix it, then land again"),
    8248:    ("landing-stopped", {"stage": "shipped", "decision": "READY",
    8251:     "stop", "Landing stopped at a step · fix it, then land again"),
    8348:    assert stop["yours"]["words"] == "Landing stopped at gate · fix it, then land again · 1 more"
    8700:def _patching_of(row: dict, stage: str = "test", put_back: bool = False) -> dict | None:
    8701:    return board._patching({"stage": stage, "put_back": put_back, "patch_rounds": [
    8721:    for stage, put_back in (("test", False), ("shipped", True)):
    8722:        got = _patching_of(row, stage, put_back)
    8743:    assert board._patching({"stage": "test", "put_back": False, "patch_rounds": []}) is None
    8748:@pytest.mark.parametrize(("stage", "put_back"), [("test", False), ("shipped", True)])
    8749:def test_a_stopped_landing_being_patched_says_wait(stage, put_back) -> None:
    8755:    fields = {"stage": stage, "put_back": put_back, "decision": "READY", "progress": LAND_STOP,
    8758:                    patching=_patching_of(row, stage, put_back))  # fmt: skip
    8761:        "landing-stopped", "stop", "Landing stopped at gate · patch round 2 is fixing it, wait",
    8767:    assert over["yours"]["words"] == "Landing stopped at gate · fix it, then land again"
    8768:    assert over["yours"]["why"] == board.YOURS_WHY["landing-stopped"]
    8781:    assert card["yours"]["words"] == "Landing stopped at gate · patch round 1 is fixing it, wait"
    8784:    assert words == "Landing stopped at gate · fix it, then land again", words
    8788:def test_a_put_back_changes_landing_line_follows_its_patch_round(repo, monkeypatch, capsys) -> None:

### Call 43

Command:
    sed -n 8690,8860p tests/test_board.py
Exit: 0
Output:
        assert [_cells(r) for r in rows] == [
            ("P1", ["✓ build", "✓ gate", "✓ reviews 2", "✓ done"]),
            ("P2", ["✓ build", "✓ gate", "✓ no review", "✓ done"]),
            ("P3", ["✓ build", "gate FAIL", "reviews 0", "stopped"]),
            ("P4", ["✓ build", "now: fixing", "reviews 0", ""]),
        ], [_cells(r) for r in rows]
        [end] = [n for n in _nodes(rows[2], "span") if _text(n) == "stopped"]
        assert end["attrs"]["title"] == "the gate was red three times", end
        unmarked = _run_cards("patchRow(input, 'P4', null)", running)
        assert _cells(unmarked)[1] == ["✓ build", "gate FAIL", "reviews 0", ""]


    PATCH_CARD = {**CARD, "stage": "test", "column": "building",
                  "rounds": [{"round": 1, "built": True, "reviews": {}, "verified": None,
                              "gate": "PASS"}],
                  "land_rounds": [{"round": 1, "built": False, "reviews": {}, "verified": None,
                                   "gate": "FAIL"}],
                  "progress": {"kind": "land", "stopped": True, "round": 1, "step": "gate",
                               "steps": [{"name": "gate", "state": "stopped", "label": "gate"}],
                               "elapsed": 30, "after": "gate", "problems": ["red"]}}  # fmt: skip

### Call 44

Command:
    grep -n "^def _landing_at\|^def _patch_at\|^def _cards\|^def _status\b\|^def _status(\|^def _sections\|^def _worktree\|^def _decided\|^LAND_STOP\|^def _hand_at_state\|^def repo\|^GREEN" tests/test_board.py
Exit: 0
Output:
    95:def repo(tmp_path: Path) -> Path:
    137:def _cards(root: Path) -> dict[str, dict]:
    220:def _worktree(
    2550:def _status(root: Path, monkeypatch, capsys) -> tuple[str, dict]:
    3325:def _landing_at(
    4143:def _hand_at_state(root: Path, state: str, name: str | None = None) -> str:
    4377:def _sections(out: str) -> dict[str, list[str]]:
    8214:def _decided(**fields) -> dict:
    8231:LAND_STOP = {"kind": "land", "stopped": True, "after": "gate", "steps": [],
    8637:GREEN = "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\n"
    8641:def _patch_at(repo: Path, folder: Path, k: int, report=False, gate=None, vouch_gate=True,

### Call 45

Command:
    sed -n 95,160p tests/test_board.py; sed -n 220,300p tests/test_board.py; sed -n 2550,2570p tests/test_board.py; sed -n 3325,3370p tests/test_board.py; sed -n 4377,4395p tests/test_board.py; sed -n 8214,8240p tests/test_board.py; sed -n 8637,8680p tests/test_board.py
Exit: 0
Output:
    def _patch_row(k: int, built: bool, gate, state: str, reviews=(), why=None) -> dict:
        replies = {role: {"verdict": "PASS", "changes": 0} for role in reviews}
        return {"round": k, "built": built, "reviews": replies, "verified": None, "gate": gate,
                "state": state, "why": why, "builds": PATCH_BUILDS}  # fmt: skip


    @pytest.mark.portable
    def test_patch_round_rows_read_each_state(repo) -> None:
        """516 R11: a card's `patch_rounds` is one row per patch round whose ask record the ledger
        vouches for, in round order, each its build report, vouched gate and replies read as a build
        round's, its state and why by `patch_reading()`'s rule, and the ids its ask record builds: done
        (reviewed and not), stopped, running at each step (a gate the ledger doesn't vouch for is no
        gate); an unvouched ask record gives no row. The newest running round is the card's
        `patching`."""
        folder = _worktree(repo, "060-patch-rows", 2, "test", factory=True)
        _patch_at(repo, folder, 1, report=True, gate=GREEN, reviews=["code", "docs"], end="done")
        _patch_at(repo, folder, 2, report=True, gate=GREEN, end="done")
        _patch_at(repo, folder, 3, report=True, gate=RED, end="stop")
        _patch_at(repo, folder, 4, report=True, vouch_ask=False)
        _patch_at(repo, folder, 5, report=True, gate=RED)

### Call 46

Command:
    wc -l tests/test_status.py; grep -n "LAND_STEP\|land_step\|import\|^def _\|shipped" tests/test_status.py | head -60
Exit: 0
Stages: 0 0
Output:
    20:def _load(name: str, path: Path):
    21:    spec = importlib.util.spec_from_file_location(name, path)
    22:    mod = importlib.util.module_from_spec(spec)
    47:def _git(root: Path, *args: str) -> str:
    54:def _line(ident: str, words: str, names: list[str], until: str = "said", points=()) -> dict:
    59:def _repo(tmp_path: Path) -> Path:
    86:def _common(root: Path) -> dict[str, bytes]:
    91:def _status(root: Path, capsys, monkeypatch, *flags: str) -> str:
    135:def _ranked(root: Path) -> None:
    249:def _deploys(root: Path) -> None:
    263:def _hold(root: Path, change: str) -> int:
    270:def _section(out: str, name: str) -> list[str]:
    396:def _enabled(root: Path, monkeypatch, on: bool | None) -> None:
    454:def _train(root: Path, rows=TRAIN) -> Path:
    477:def _runs_a_loop(root: Path) -> int:
    583:SHIPPED = INTENT.replace("stage: build", "stage: shipped")
    586:def _landed_unfinished(tmp_path: Path, way: str, train: bool) -> Path:
    587:    """A repo whose change 001-thing is shipped in its worktree and landed on `main` with its
    635:    """Bug 2026-12-31-53 (792 R8): a shipped change whose `Close` is on the base's line, its
    650:    assert said["ready"] == [{"change": "001-thing", "kind": "shipped", "unfinished": True}], said

### Call 47

Command:
    grep -n "^def _change\|^def _vouch\|^def _write\|^def _git\|^PATCH_ASK\|^from\|^import\|^sdlc\|^board\|^factory\|^FIXTURE\|^ROOT" tests/test_board.py | head -30
Exit: 0
Stages: 0 0
Output:
    18:import threading
    19:import time
    20:import urllib.error
    21:import urllib.parse
    22:import urllib.request
    23:from datetime import UTC, date, datetime
    24:from html.parser import HTMLParser
    25:from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    26:from pathlib import Path
    28:import pytest
    30:ROOT = Path(__file__).resolve().parent.parent
    40:sdlc = _load("sdlc_board_under_test", ROOT / "scripts" / "sdlc.py")
    41:factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    42:board = sdlc._load_board()
    72:def _git(root: Path, *args: str) -> str:
    79:def _write(path: Path, text: str) -> None:
    84:def _change(root: Path, name: str, tier: int, stage: str, title: str, depends: str = "") -> Path:
    2258:FIXTURE = ROOT / "tests" / "fixtures" / "board"
    8129:def _vouch(repo: Path, folder: Path, rel: str, text: str) -> None:
    8635:PATCH_ASK = "ANSWER: D6\nDIRECTION: R1\nKEPT: land-1: code: say it louder\n" + PATCH_BASE

### Call 48

Command:
    sed -n 30,94p tests/test_board.py; sed -n 8125,8140p tests/test_board.py; sed -n 8625,8636p tests/test_board.py; sed -n 4515,4560p tests/test_board.py; sed -n 20,135p tests/test_status.py
Exit: 0
Output:
        assert _common(root) == before, "status writes nothing to the git common dir"


    def test_status_json_gives_the_same_list(tmp_path, capsys, monkeypatch) -> None:
        """R8: `status --json`'s `instructions` is the open lines; empty with no ledger."""
        root = _repo(tmp_path)
        data = json.loads(_status(root, capsys, monkeypatch, "--json"))
        got = {i["id"]: i for i in data["instructions"]}
        assert list(got) == ["S1", "S4", "S5"], got
        assert got["S1"]["names"] == ["008"] and got["S1"]["points"] == ["after:2026-12-18-3"]
        assert got["S4"]["stale"] is True and got["S1"]["stale"] is False
        assert got["S5"]["stale"] is False, "008 is open"
        (root / ".git" / "sdlc-factory-supervisor.jsonl").unlink()
        data = json.loads(_status(root, capsys, monkeypatch, "--json"))
        assert data["instructions"] == []
        out = _status(root, capsys, monkeypatch)
        assert "Your instructions" not in out


    def _ranked(root: Path) -> None:

### Call 49

Command:
    grep -n "def print_status" scripts/sdlc.py; grep -n 'a\["ready"\]\|\["column"\]' scripts/sdlc.py | sed -n 1,40p; sed -n 18433,18470p scripts/sdlc.py
Exit: 0
Output:
        (`run_records.read_reading()`'s, its name cleaned), the factory's share left out when it
        wasn't read; else None. The board's strip says the same words (`machineLine()`)."""
        outside = reading.get("mem_outside")
        if reading.get("pressure") is not True or not outside:
            return None
        line = f"memory held by {outside['name']}, {_gb(outside['bytes'])} GB"
        if reading.get("mem_own") is not None:
            line += f"; the factory's own steps hold {_gb(reading['mem_own'])} GB"
        return line


    def unfinished_said(trunk: str | None, number: str) -> str:
        """What `status` says of a change landed on `trunk` whose close stopped part way (792 R8)."""
        return f"landed on {trunk}, its close unfinished: /sdlc:close {number} finishes it"


    def _close_line(rec: dict, a: dict) -> str:
        """A shipped or dropped change's line, naming `/sdlc:close`, or `/sdlc-factory:land` for one a
        stopped train put back (`put_back()`, 487): marked dropped, or behind the base branch while its
        landing hasn't stopped (a stopped one says so on its `needs you:` line). While a patch round

### Call 50

Command:
    sed -n 18470,18515p scripts/sdlc.py; grep -n "ready\b\|\"ready\"\]\|a\[.ready.\]" scripts/sdlc.py | sed -n 1,200p | awk -F: '$1>18514 && $1<18930'
Exit: 0
Stages: 0 0 0
Output:
            lines.append(f"    {counted} more need nobody yet: {', '.join(parts)}")
        return lines


    def print_status(a: dict) -> None:
        print(f"{a['work']} — {len(a['open'])} open, {len(a['changes'])} total   today: {a['today']}")
    18701:            # A nits line names its theme in its title already.
    18716:            # What's ready to build first, then what needs the person's decision, sharing one cap.
    18717:            ready = [i for i in nxt["items"] if i.get("group") == "ready"]
    18718:            decide = [i for i in nxt["items"] if i.get("group") != "ready"]
    18719:            shown = (ready + decide)[:NEXT_SHOWN]
    18721:            print(f"    Ready to build: {len(ready)}")
    18722:            for item in shown[: len(ready)]:
    18725:            for item in shown[len(ready) :]:
    18845:def _alive(a: dict, ready: list[dict]) -> list[str]:
    18846:    """Every change still open by name: `analyze()`'s open ones and those in `ready` but dropped."""
    18848:        r["branch"] for r in ready if r["kind"] != "dropped"
    18912:        ready = [{"change": r["branch"], "kind": r["kind"],
    18924:                          "ready": ready, "train": train_of(home),
    18927:    a["ready"] = ready_to_close(root, listed) + held_by_rebase(home, listed)

### Call 51

Command:
    grep -n '"ready"' scripts/sdlc.py | awk -F: '$1>18514 && $1<18850'; grep -n "_close_line(" scripts/sdlc.py
Exit: 0
Output:
    18717:            ready = [i for i in nxt["items"] if i.get("group") == "ready"]
    18718:            decide = [i for i in nxt["items"] if i.get("group") != "ready"]
    18467:def _close_line(rec: dict, a: dict) -> str:
    18535:            print(_close_line(rec, a))
    18835:        lines = _change_lines(rec, a) if rec in recs else [_close_line(rec, a)]

### Call 52

Command:
    sed -n 18520,18560p scripts/sdlc.py; sed -n 18790,18845p scripts/sdlc.py
Exit: 0
Output:
            print(f"  ⧗ {d['said']}")
            tail = d.get("tail") if isinstance(d.get("tail"), dict) else {}
            for stream in ("stdout", "stderr"):
                if lines := tail.get(stream) or []:
                    print(f"      {stream}:")
                    for line in lines:
                        print(f"        {line}")
        indent = " " * 30
        for rec in recs + closing:
            lines = _change_lines(rec, a) if rec in recs else [_close_line(rec, a)]
            for line in lines:
                print(line)
            needs = ", ".join(rec.get("needs") or []) or f"stage {rec.get('stage') or '?'}"
            step = decide_step(rec)
            print(f"{indent}needs you: {needs}" + (f"  {step}" if step else ""))
        if tildes and tildes[-1] == "needs-you":
            print(STATUS_TILDE)


    def _alive(a: dict, ready: list[dict]) -> list[str]:

### Call 53

Command:
    sed -n 8715,8760p scripts/sdlc.py
Exit: 0
Output:
            return False
        tip = f"refs/heads/{branch}"
        out = _git(
            home, "show", "-s", "--format=%B%x00", tip, f"{tip}:{work_rel(home)}/{branch}/intent.md"
        )
        if out is None:
            return False
        body, _, intent = out.partition("\0")
        return run_records.landed_tip(body, intent)


    def behind_trunk(main: Path, branch: str, trunk: str | None) -> int | None:
        """How many of the base branch's commits `branch` lacks; None when either isn't a local
        branch. 0 is close's precondition, the base an ancestor of the branch, so a fast-forward is
        possible. Status shows anything else, and ship stops on it, before the gate and the review run
        on a base that close would refuse."""
        if not trunk:
            return None
        out = _git(main, "rev-list", "--count", f"refs/heads/{branch}..refs/heads/{trunk}")
        return int(out) if out and out.isdigit() else None

### Call 54

Command:
    grep -n "^STATUS_STATES" -A10 scripts/sdlc.py; grep -n "def _by_state" -A25 scripts/sdlc.py
Exit: 0
Output:
    18375-    }
    18376-    for rec in a["open"]:
    18377-        key = rec.get("column") or column(
    18378-            {"stage": rec["stage"], "problems": rec.get("errors") or [], "mode": "manual"} | rec
    18379-        )
    18380-        shown[key][0].append(rec)
    18381-    for rec in a.get("ready") or []:
    18382-        shown[rec.get("column") or "landing"][1].append(rec)
    18383-    return shown
    18384-
    18385-
    18386-def _change_lines(rec: dict, a: dict) -> list[str]:
    18387-    """An open change's line, its title, and a stopped run's `⚠` and `→` lines."""
    18388-    tier = rec["tier"] if rec["tier"] is not None else "?"
    18389-    stage = rec["stage"] or "?"
    18390-    age = f"{rec['age_days']}d" if rec["age_days"] is not None else "?"
    18391-    have = (
    18392-        " ".join(
    18393-            n.removesuffix(".md") + ("~" if n in rec["unfilled"] else "") for n in rec["artifacts"]
    18394-        )

### Call 55

Command:
    grep -n "^def landed_tip" -A16 scripts/run_records.py; grep -n "^def ledger_line" -A8 scripts/run_records.py; grep -n "def _ledger_dir" -A8 scripts/sdlc.py
Exit: 0
Output:
    844-        return False
    845-    try:
    3761:def ledger_line(change: str, record: str, text: str) -> str:
    3762-    """The ledger's line for one version of `record` (its path from the change's folder, POSIX)
    3763-    in change folder `change`."""
    3764-    row = {"change": change, "record": record, "sha256": record_digest(text)}
    3765-    return json.dumps(row) + "\n"
    3766-
    3767-
    3768-def vouched_in(ledger: Path, change: str, record: str, text: str) -> bool:
    3769-    """Whether `ledger` holds the line for this version of the record, as `factory.py`'s
    6086:def _ledger_dir(root: Path) -> Path | None:
    6087-    """The git common dir, where the factory's records ledger lives; None outside a repo."""
    6088-    return git_common_dir(root)
    6089-
    6090-
    6091-# A landed change's deploy until it is done (448, 488): `{<change>: {state, command, at,
    6092-# started?, exit?, line?, tail?, why?, person_command?}}` in the git common dir, state like the
    6093-# caches, never in a tree. `state` is `deploying`, `stopped` or `waiting`, facts alone: close
    6094-# writes `deploying` under `_main_lock()` with its `Close` commit, `started` just before it starts

### Call 56

Command:
    cat >> tests/test_board.py <<'EOF'


    # ---------------------------------------------------------------- 846: a fix after a stop


    @pytest.fixture(scope="module")
    def cells(tmp_path_factory) -> tuple[Path, dict]:
        """Every cell of 846 R6's table as a change in one repo on `main`."""
        import land_fix_cells

        root = tmp_path_factory.mktemp("cells") / "repo"
        root.mkdir()
        _write(root / "README.md", "a repo\n")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root, land_fix_cells.build(root, sdlc, factory)


    @pytest.mark.portable
    def test_a_fix_after_a_stop_moves_the_card_as_its_round_does(cells) -> None:
        """846 R4, R5, R6: each card of the table lands in its column with its needs: a patch round
        opened since a stopped or put-back landing is Building while it runs and Ready once done, a
        stopped one names the round, and a stop it can't be told came before, a round set aside or
        none since leave it as today. A second stop after a done round is Needs you again."""
        import land_fix_cells

        root, made = cells
        found = _cards(root)
        wrong = {
            change: (found[change]["column"], found[change]["needs"])
            for change, cell in made.items()
            if (found[change]["column"], found[change]["needs"]) != land_fix_cells.CELLS[cell]
        }
        assert not wrong, wrong


    @pytest.mark.portable
    def test_a_landing_in_flight_stays_under_landing_whatever_its_round(cells) -> None:
        """846 R3, R6: a change a live train is landing, at `shipped` with its branch tip the landing's
        commit, is under Landing while the train's own round runs (the record at `patch`) and once it
        is done and not yet amended (the record at the step after), and its next step never says to
        land it."""
        root, made = cells
        found = _cards(root)
        flying = [c for c, (kind, _) in made.items() if kind == "in_flight"]
        assert len(flying) == 2
        for change in flying:
            card = found[change]
            assert card["put_back"] and card["in_flight"], card
            assert (card["column"], card["needs"]) == ("landing", []), card
            assert not card["next"].startswith(f"/sdlc-factory:land {card['id']}"), card["next"]
            assert "Fixed" not in (card["yours"] or {}).get("words", ""), card["yours"]
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "fix_after_a_stop or landing_in_flight_stays" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'101-stop-running': ('needs-you', ['landing stopped at gate']), '102-stop-done': ('needs-you', ['landing stopped at g...stopped at gate', 'patch round 1 stopped: red']), '107-eject-running': ('needs-you', ['landing
    E       assert not {'101-stop-running': ('needs-you', ['landing stopped at gate']), '102-stop-done': ('needs-you', ['landing stopped at g...stopped at gate', 'patch round 1 stopped: red']), '107-eject-running': ('needs-you', ['landing stopp
    1 failed, 1 passed, 787 deselected in 2.49s

### Call 57

Command:
    python3 - <<'EOF'
    p='scripts/board.py'
    s=open(p).read()
    old='''        "moves": rec["moves"], "step": step, "after": rec["after"] if stopped else None,'''
    new='''        "moves": rec["moves"], "step": step, "after": rec["after"] if stopped else None,
            "patched": rec["patched"] if stopped else None,'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    entry["land_stop"] = (
            {"after": landing["after"], "problems": landing["problems"]}
            if landing.get("kind") == "land" and landing.get("stopped")
            else None
        )
    '''
    new='''    entry["land_stop"] = (
            {"after": landing["after"], "problems": landing["problems"],
             "patched": landing.get("patched")}
            if landing.get("kind") == "land" and landing.get("stopped")
            else None
        )  # fmt: skip
        # Whether a put-back change's newest done round is in its landing commit (846 R3).
        entry["patch_amended"] = _patch_amended(entry, folder, ledger)
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''def _opened(folder: Path, rec: dict) -> tuple[str | None, float | None]:'''
    new='''def _patch_amended(entry: dict, folder: Path, ledger: Path | None) -> bool:
        """Whether a change a train put back has its newest patch round done and amended into its
        landing commit (`run_records.patch_amended()`), as `status` reads it; false for any other."""
        patch = entry.get("patch") or {}
        if not entry.get("put_back") or patch.get("state") != "done":
            return False
        return sdlc.run_records.patch_amended(folder, patch["round"], ledger)


    def _opened(folder: Path, rec: dict) -> tuple[str | None, float | None]:'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)

    p='scripts/run_records.py'
    s=open(p).read()
    old='''def _patch_asked(folder: Path) -> list[int]:'''
    new='''def patch_amended(folder: Path, k: int, ledger: Path | None = None) -> bool:
        """Whether patch round `k`'s `build/patch-<k>.amended` is vouched in `ledger`: the round is in
        the change's landing commit, as `patch_round.py`'s `patch_amended()` reads it, less its check
        of the commit (846 R3). False with no ledger. A file read alone: no git."""
        return _vouched_record(folder, PATCH_RECORDS["amended"].format(k=k), ledger) is not None


    def _patch_asked(folder: Path) -> list[int]:'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "fix_after_a_stop or landing_in_flight_stays" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 787 deselected in 2.15s

### Call 58

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''        # A shipped change whose landing stopped waits on the person, as on the board. At
            # `shipped`, `needs_of()` reads only `problems`, `land_stop` and `loop_idle` (with `id`): a
            # field it comes to read there must be added to this `reading` too.
            folder = work_dir(Path(rec["worktree"])) / rec["branch"]
            reading = {
                "stage": rec["kind"],
                "id": rec["id"],
                "problems": [],
                "land_stop": run_records.read_land_stop(folder),
                "loop_idle": loop_idle(folder, rec["kind"]),
            }
            rec["needs"] = needs_of(reading)
            rec["column"] = column(reading | {"needs": rec["needs"], "mode": None})
            # A shipped change a stopped train put back lands again through the factory (487).
            rec["put_back"] = rec["kind"] == "shipped" and put_back(home, rec["branch"], a["trunk"])
            # And whether a patch round runs on it (519), read as the board reads it: with no records
            # ledger, none.
            where = _ledger_dir(home) if rec["put_back"] else None
            rec["patch"] = where and run_records.patch_reading(
                folder, where / run_records.RECORDS_LEDGER
            )
    '''
    new='''        folder = work_dir(Path(rec["worktree"])) / rec["branch"]
            # A shipped change a stopped train put back lands again through the factory (487).
            rec["put_back"] = rec["kind"] == "shipped" and put_back(home, rec["branch"], a["trunk"])
            # And whether a patch round runs on it (519), read as the board reads it: with no records
            # ledger, none; and whether a done one is in its landing commit (846 R7).
            where = _ledger_dir(home) if rec["put_back"] else None
            ledger = where / run_records.RECORDS_LEDGER if where else None
            rec["patch"] = where and run_records.patch_reading(folder, ledger)
            patch = rec["patch"] or {}
            amended = patch.get("state") == "done" and run_records.patch_amended(
                folder, patch["round"], ledger
            )
            # A shipped change whose landing stopped waits on the person, as on the board. At
            # `shipped`, `needs_of()` reads only `problems`, `land_stop`, `loop_idle` (with `id`) and
            # what `land_fix()` reads: a field it comes to read there must be added to this `reading`.
            reading = {
                "stage": rec["kind"],
                "id": rec["id"],
                "problems": [],
                "land_stop": run_records.read_land_stop(folder),
                "loop_idle": loop_idle(folder, rec["kind"]),
                "in_flight": run_records.landing(folder, rec["kind"])[0],
                "put_back": rec["put_back"],
                "patch": rec["patch"],
                "patch_amended": amended,
            }
            rec["needs"] = needs_of(reading)
            rec["column"] = column(reading | {"needs": rec["needs"], "mode": None})
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 59

Command:
    sed -n 1,19p tests/test_status.py; tail -20 tests/test_status.py
Exit: 0
Output:
    @pytest.mark.parametrize("way", ["local", "direct", "pr"])
    def test_status_names_a_landed_change_whose_close_is_unfinished(
        tmp_path, capsys, monkeypatch, way, train
    ) -> None:
        """Bug 2026-12-31-53 (792 R8): a shipped change whose `Close` is on the base's line, its
        worktree still standing, is listed under Landing as landed with its close unfinished and
        `/sdlc:close` the way on, in place of the pull request's words, however it landed and with or
        without a train; `--json`'s `ready` says `unfinished`; a train names it so too."""
        root = _landed_unfinished(tmp_path, way, train)
        out = _status(root, capsys, monkeypatch)
        line = next(ln for ln in out.splitlines() if ln.strip().startswith("001  thing"))
        assert line.split("→ ", 1)[1] == (
            "landed on main, its close unfinished: /sdlc:close 001 finishes it"
        ), line
        if train:
            section = _section(out, "Train")
            assert section[1].split(maxsplit=2)[2] == "landed, its close unfinished", section
            assert section[2].strip() == "no loop runs it: /sdlc-factory:land 001", section
        said = json.loads(_status(root, capsys, monkeypatch, "--json"))
        assert said["ready"] == [{"change": "001-thing", "kind": "shipped", "unfinished": True}], said

### Call 60

Command:
    grep -n "^factory\|_load(\"factory\|factory = " tests/test_status.py; cat >> tests/test_status.py <<'EOF'


    # ---------------------------------------------------------------- 846: a fix after a stop

    LABELS = {"building": "Building", "ready": "Ready", "landing": "Landing", "needs-you": "Needs you"}


    @pytest.fixture(scope="module")
    def cells(tmp_path_factory) -> tuple[Path, dict, str]:
        """Every cell of 846 R6's table as a change in one repo on `main`, and `status`'s text."""
        import land_fix_cells

        factory = _load("factory_status_cells", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
        root = tmp_path_factory.mktemp("cells") / "repo"
        (root / "README.md").parent.mkdir(parents=True)
        (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root, land_fix_cells.build(root, sdlc, factory)


    def _placed(out: str) -> dict[str, tuple[str, str]]:
        """Each change number `status` lists, to its section's heading and its line's way on, with the
        `needs you:` line under it where it has one."""
        found: dict[str, tuple[str, str]] = {}
        head, last = None, None
        for line in out.splitlines():
            if line.startswith("■ "):
                head = line[2:].split(":", 1)[0]
            elif line.strip().startswith("needs you: ") and last:
                found[last] = (found[last][0], line.strip().removeprefix("needs you: "))
            elif head and (m := re.match(r"^    (\d{3})  ", line)):
                last = m.group(1)
                found[last] = (head, line.split("→ ", 1)[1] if "→ " in line else "")
        return found


    def test_status_places_a_fix_after_a_stop_as_the_board_does(cells, capsys, monkeypatch) -> None:
        """846 R6, R7: `status` puts each change of the table under the section its board column
        names, with the needs the board gives it."""
        import land_fix_cells

        root, made = cells
        placed = _placed(_status(root, capsys, monkeypatch))
        wrong = {}
        for change, cell in made.items():
            column, needs = land_fix_cells.CELLS[cell]
            want = (LABELS[column], ", ".join(needs)) if needs else (LABELS[column],)
            got = placed.get(change[:3], ("missing", ""))
            if (got if needs else got[:1]) != want:
                wrong[change] = got
        assert not wrong, wrong


    def test_a_put_back_change_fixed_since_is_ready_to_land(cells, capsys, monkeypatch) -> None:
        """846 R7: a put-back change with a done round since and no landing in flight prints under
        Ready, naming the factory's landing; with its round running, under Building with the wait."""
        import land_fix_cells

        root, made = cells
        placed = _placed(_status(root, capsys, monkeypatch))
        by_cell = {cell: change[:3] for change, cell in made.items()}
        done = by_cell[("put_back", "done")]
        assert placed[done] == ("Ready", f"/sdlc-factory:land {done}"), placed[done]
        running = by_cell[("put_back", "running")]
        head, way = placed[running]
        assert head == "Building" and way.startswith("the factory is patching it, in patch round 1"), (
            placed[running]
        )
        assert land_fix_cells.CELLS[("put_back", "done")][0] == "ready"


    def test_status_keeps_a_landing_in_flight_under_landing(cells, capsys, monkeypatch) -> None:
        """846 R6: a change a live train is landing, its own round running or done and not yet amended,
        prints under Landing in `status` too."""
        root, made = cells
        placed = _placed(_status(root, capsys, monkeypatch))
        flying = [c[:3] for c, (kind, _) in made.items() if kind == "in_flight"]
        assert len(flying) == 2
        for ident in flying:
            assert placed[ident][0] == "Landing", placed[ident]
    EOF
    grep -n "^import re" tests/test_status.py || sed -i '' 's/^import os$/import os\nimport re/' tests/test_status.py; uv run --group dev pytest -q tests/test_status.py -k "fix_after_a_stop or fixed_since or in_flight_under" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    3 passed, 23 deselected in 2.60s
    [This command modified 1 file you've previously read: tests/test_status.py. Call Read before editing.]

### Call 61

Command:
    ls tests/test_status.py* && git status --short
Exit: 0
Output:
    tests/test_status.py
     M plugins/factory/scripts/factory.py
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_land.py
     M tests/test_patch_lifecycle.py
     M tests/test_status.py
    ?? .sdlc/work/
    ?? tests/land_fix_cells.py

### Call 62

Command:
    uv run --group dev pytest -q tests/test_status.py -k "fix_after_a_stop or fixed_since or in_flight_under" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'113-put-back-running': ('Landing', 'the factory is patching it, in patch round 1: wait for it, or /sdlc-factory:buil...4-put-back-done': ('Landing', '/sdlc-factory:land 114'), '116-put-back-stopped': ('Landing', '/
    E       assert not {'113-put-back-running': ('Landing', 'the factory is patching it, in patch round 1: wait for it, or /sdlc-factory:buil...4-put-back-done': ('Landing', '/sdlc-factory:land 114'), '116-put-back-stopped': ('Landing', '/sdlc-
    E       AssertionError: ('Landing', '/sdlc-factory:land 114')
    E       assert ('Landing', '...ory:land 114') == ('Ready', '/s...ory:land 114')
    E
    E         At index 0 diff: 'Landing' != 'Ready'

### Call 63

Command:
    uv run --group dev pytest -q tests/test_status.py -k "fix_after_a_stop or fixed_since or in_flight_under" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'122-in-flight-running': ('Building', 'the factory is patching it, in patch round 1: wait for it, or /sdlc-factory:build 122 if its session ended'), '123-in-flight-done': ('Ready', '/sdlc-factory:land 123')}
    E       assert not {'122-in-flight-running': ('Building', 'the factory is patching it, in patch round 1: wait for it, or /sdlc-factory:build 122 if its session ended'), '123-in-flight-done': ('Ready', '/sdlc-factory:land 123')}
    E           AssertionError: ('Building', 'the factory is patching it, in patch round 1: wait for it, or /sdlc-factory:build 122 if its session ended')
    E           assert 'Building' == 'Landing'
    E
    E             - Landing

### Call 64

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_board.py -k "in_flight or landing_in_flight_stays or fix_after_a_stop" 2>&1 | grep -E "^FAILED|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_patch_lifecycle.py::test_no_round_answers_a_stop_while_a_landing_is_in_flight[running]
    FAILED tests/test_patch_lifecycle.py::test_no_round_answers_a_stop_while_a_landing_is_in_flight[done]
    FAILED tests/test_patch_lifecycle.py::test_no_round_answers_a_stop_while_a_landing_is_in_flight[stopped]
    FAILED tests/test_board.py::test_a_fix_after_a_stop_moves_the_card_as_its_round_does
    FAILED tests/test_board.py::test_a_landing_in_flight_stays_under_landing_whatever_its_round
    5 failed, 5 passed, 798 deselected in 3.49s

### Call 65

Command:
    uv run --group dev pytest -q tests/test_board.py -k "fix_after_a_stop" 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'106-stop-below': ('ready', []), '112-eject-below': ('ready', []), '121-restop-done': ('ready', [])}
    E       assert not {'106-stop-below': ('ready', []), '112-eject-below': ('ready', []), '121-restop-done': ('ready', [])}
    1 failed, 788 deselected in 1.89s

### Call 66

Command:
    uv run --group dev pytest -q tests/test_board.py -k "fix_after_a_stop" 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'115-put-back-amended': ('ready', [])}
    E       assert not {'115-put-back-amended': ('ready', [])}
    1 failed, 788 deselected in 1.93s

### Call 67

Command:
    uv run --group dev pytest -q tests/test_board.py -k "fix_after_a_stop" 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'101-stop-running': ('needs-you', ['landing stopped at gate']), '102-stop-done': ('needs-you', ['landing stopped at g...stopped at gate', 'patch round 1 stopped: red']), '107-eject-running': ('needs-you', ['landing
    E       assert not {'101-stop-running': ('needs-you', ['landing stopped at gate']), '102-stop-done': ('needs-you', ['landing stopped at g...stopped at gate', 'patch round 1 stopped: red']), '107-eject-running': ('needs-you', ['landing stopp
    1 failed, 788 deselected in 1.94s

### Call 68

Command:
    uv run --group dev pytest -q tests/test_board.py -k "fix_after_a_stop" 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'102-stop-done': ('landing', []), '108-eject-done': ('landing', []), '114-put-back-done': ('landing', [])}
    E       assert not {'102-stop-done': ('landing', []), '108-eject-done': ('landing', []), '114-put-back-done': ('landing', [])}
    1 failed, 788 deselected in 1.93s

### Call 69

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_status.py tests/test_patch_lifecycle.py tests/test_land.py -n 4 -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    E
    E         Omitting 10 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'patched': None}
    E         Use -v to get more diff

    tests/test_land.py:1365: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_train_member_shows_its_place_and_an_ejection
    FAILED tests/test_board.py::test_a_stopped_landing_is_in_needs_you - Assertio...
    FAILED tests/test_board.py::test_the_landing_stop_is_read_as_status_reads_it
    FAILED tests/test_board.py::test_a_put_back_changes_landing_line_follows_its_patch_round
    FAILED tests/test_patch_lifecycle.py::test_no_reader_of_the_state_is_left_out_of_the_table
    FAILED tests/test_land.py::test_the_landing_step_record_reads_back_what_it_writes
    6 failed, 840 passed, 87 skipped in 38.91s

### Call 70

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_patch_lifecycle.py tests/test_land.py -p no:randomly -k "shows_its_place_and_an_ejection or stopped_landing_is_in_needs_you or landing_stop_is_read_as_status or landing_line_follows_its_patch_round or left_out_of_the_table or reads_back_what_it_writes" 2>&1 | grep -E "^E  |^tests.*Error|^___" | head -50
Exit: 0
Stages: 1 0 0
Output:
    E
    E         Omitting 2 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'patched': None}
    E         Use -v to get more diff
    tests/test_board.py:3936: AssertionError
    _________ test_a_put_back_changes_landing_line_follows_its_patch_round _________
    E       ValueError: not enough values to unpack (expected 1, got 0)
    _____________ test_no_reader_of_the_state_is_left_out_of_the_table _____________
    E       AssertionError: ['board._patch_amended reads the state: list it']
    E       assert not ['board._patch_amended reads the state: list it']
    tests/test_patch_lifecycle.py:408: AssertionError
    ____________ test_the_landing_step_record_reads_back_what_it_writes ____________
    E       AssertionError: assert {'step': 'rev...imit': 3, ...} == {'step': 'rev...imit': 3, ...}
    E
    E         Omitting 10 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'patched': None}
    E         Use -v to get more diff
    tests/test_land.py:1365: AssertionError

### Call 71

Command:
    sed -n 3538,3550p tests/test_board.py; sed -n 3885,3900p tests/test_board.py; sed -n 3925,3940p tests/test_board.py; sed -n 1340,1368p tests/test_land.py
Exit: 0
Output:
        before = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (
            out["next"] == "stop"
            and (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8") == before
        ), "a reading alone writes nothing"
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001", True)
        stop = _land_step(folder)
        assert (stop["step"], stop["after"], stop["round"]) == ("stop", "gate", 1), stop
        assert stop["problems"] == out["problems"] and "ship it by hand" in stop["problems"][0]


    @pytest.mark.portable
    def test_the_landing_step_record_reads_back_what_it_writes() -> None:
        out = {"step": "review", "round": 2, "moves": 1, "limit": 3}
        text = factory.land_step_text(out, "2026-11-18T10:00:00Z")
        assert factory.run_records.read_land_step(text) == {
            "step": "review", "round": 2, "moves": 1, "limit": 3,
            "since": "2026-11-18T10:00:00Z", "after": None, "problems": [], "train": None,
            "waits": None, "left_out": [],

### Call 72

Command:
    sed -n 1368,1372p tests/test_land.py; python3 - <<'EOF'
    import re
    p='tests/test_board.py'
    s=open(p).read()
    reps=[
    ('''    assert stop == card["land_stop"] == {"after": "gate", "problems": [why]}, "as status reads it"''',
     '''    assert stop == card["land_stop"] == {"after": "gate", "problems": [why], "patched": None}, (
            "as status reads it"
        )'''),
    ('''    assert card["land_stop"] == {"after": "close", "problems": [why]}
    ''','''    assert card["land_stop"] == {"after": "close", "problems": [why], "patched": None}
    '''),
    ('''    assert sdlc.run_records.read_land_stop(folder) == {"after": "gate",
                                                               "problems": ["the gate failed",
                                                                            "exit 1"]}  # fmt: skip''',
    '''    assert sdlc.run_records.read_land_stop(folder) == {"after": "gate",
                                                               "problems": ["the gate failed",
                                                                            "exit 1"],
                                                               "patched": None}  # fmt: skip'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
            "waits": None, "left_out": [],
        }  # fmt: skip
        stop = {"step": "stop", "round": None, "moves": 0, "limit": 3}
        text = factory.land_step_text(stop, "2026-11-18T10:00:00Z", "ship", ["it broke\nbadly"])
        read = factory.run_records.read_land_step(text)

### Call 73

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    a='''        "waits": None, "left_out": [],
        }  # fmt: skip
        stop = {"step": "stop", "round": None, "moves": 0, "limit": 3}'''
    b='''        "waits": None, "left_out": [], "patched": None,
        }  # fmt: skip
        stop = {"step": "stop", "round": None, "moves": 0, "limit": 3}'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    p='tests/test_patch_lifecycle.py'
    s=open(p).read()
    a='''    "sdlc.cli_status": "puts the reading on a put-back change's record, for `patching_step()`",
    '''
    b='''    "sdlc.cli_status": "puts the reading on a put-back change's record, for `patching_step()`",
        "board._patch_amended": "reads a done round's amended record, for `land_fix()` to decide by",
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 74

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    a='''def test_a_put_back_changes_landing_line_follows_its_patch_round(repo, monkeypatch, capsys) -> None:
        """519 R7, R8: `status`'s Landing line for a change a train put back, behind the base branch,
        waits for its patch round while one runs, in the words the board's `next` says, with no mark to
        rebase and ship again; with none, or a done or a stopped one, it names the factory's landing. A
        change shipped by hand keeps its own line."""'''
    b='''def test_a_put_back_changes_landing_line_follows_its_patch_round(repo, monkeypatch, capsys) -> None:
        """519 R7, R8, 846 R7: `status`'s line for a change a train put back, behind the base branch,
        waits for its patch round while one runs, under Building, in the words the board's `next`
        says, with no mark to rebase and ship again; with none it names the factory's landing under
        Landing, with a done one under Ready, and with a stopped one under Needs you. A change shipped
        by hand keeps its own line."""'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    def line(ident: str = "033") -> str:
            landing = _sections(_status(repo, monkeypatch, capsys)[0])["Landing"]
            [found] = [ln for ln in landing if ln.startswith(f"    {ident}  ")]
            return found.split(" → ", 1)[1]

        lands = "/sdlc-factory:land 033  (behind main by 1: rebase and ship again)"
        assert line() == lands, "no round"
        for k, end in ((1, "done"), (2, "stop"), (3, None)):
            _patch_at(repo, folder, k)
            waits = (f"the factory is patching it, in patch round {k}: wait for it, or "
                     "/sdlc-factory:build 033 if its session ended")  # fmt: skip
            assert line() == waits == _cards(repo)["033-draft-back"]["next"], "running"
            if end:
                _patch_at(repo, folder, k, report=True, gate=GREEN, end=end)
                assert line() == lands, end
                assert _cards(repo)["033-draft-back"]["next"] == "/sdlc-factory:land 033", end
        assert line("067").startswith("/sdlc:close 067"), "never put back"'''
    b='''    def line(ident: str = "033") -> tuple[str, str]:
            for head, lines in _sections(_status(repo, monkeypatch, capsys)[0]).items():
                for ln in lines:
                    if ln.startswith(f"    {ident}  "):
                        return head, ln.split(" → ", 1)[1]
            raise AssertionError(f"{ident} isn't listed")

        lands = "/sdlc-factory:land 033  (behind main by 1: rebase and ship again)"
        assert line() == ("Landing", lands), "no round"
        for k, end, head in ((1, "done", "Ready"), (2, "stop", "Needs you"), (3, None, None)):
            _patch_at(repo, folder, k)
            waits = (f"the factory is patching it, in patch round {k}: wait for it, or "
                     "/sdlc-factory:build 033 if its session ended")  # fmt: skip
            assert line() == ("Building", waits), "running"
            assert _cards(repo)["033-draft-back"]["next"] == waits
            if end:
                _patch_at(repo, folder, k, report=True, gate=GREEN, end=end)
                assert line()[0] == head and line()[1].startswith("/sdlc-factory:land 033"), end
                assert _cards(repo)["033-draft-back"]["next"] == "/sdlc-factory:land 033", end
        assert line("067")[1].startswith("/sdlc:close 067"), "never put back"'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py tests/test_patch_lifecycle.py tests/test_land.py -p no:randomly -k "shows_its_place_and_an_ejection or stopped_landing_is_in_needs_you or landing_stop_is_read_as_status or landing_line_follows_its_patch_round or left_out_of_the_table or reads_back_what_it_writes" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    6 passed, 901 deselected in 7.09s

### Call 75

Command:
    sed -n 1860,2040p tests/test_board.py
Exit: 0
Output:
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
        folder = _escalated(repo, "033-esc-open", "test", commit=["src/h.py"])
        _write(folder / "decisions.md", "# Decisions\n\n"
               "- [x] D1 (code round 1, default): page at 50 → decided: 50\n"

### Call 76

Command:
    grep -n "yours\|ICONS\|flag-check\|landing-stopped\|\"wrench\"" scripts/board.html | head -30; sed -n 8240,8260p tests/test_board.py
Exit: 0
Output:
            "next": "fix its cause, then /sdlc-factory:build 060"}  # fmt: skip
    MEND = {"role": "builder", "round": 1, "since": "2026-12-19T09:00:00Z",
            "deadline": "2026-12-19T12:00:00Z"}  # fmt: skip

    # One card dict for each state of the row (R2), in R2's order, as `_decided()`'s fields, with the
    # state, icon and words it reads.
    ROW_STATES = [
        ("landing-stopped", {"stage": "test", "decision": "READY", "progress": LAND_STOP,
                             "land_stop": {"after": "gate", "problems": LAND_STOP["problems"]}},
         "stop", "Landing stopped at gate · fix it, then land again"),
        ("landing-stopped", {"stage": "shipped", "decision": "READY",
                             "progress": {**LAND_STOP, "after": None},
                             "land_stop": {"after": None, "problems": []}},
         "stop", "Landing stopped at a step · fix it, then land again"),
        ("escalated", {"stage": "test", "decision": "ESCALATE", "ledger_lines": 3,
                       "pending": [{"id": "D2", "text": "keep drafts?"},
                                   {"id": "D3", "text": "which store?"}],
                       "assumed": [{"id": "D4"}, {"id": "D5"}]},
         "flag", "Escalated · answer D2, D3 · confirm 2 defaults"),
        ("escalated", {"stage": "test", "decision": "ESCALATE"},

### Call 77

Command:
    sed -n 8260,8320p tests/test_board.py; sed -n 771,800p scripts/board.html
Exit: 0
Output:
      bulb: [["path", { d: "M6 12h4M6.5 14h3M8 2a4 4 0 0 0-2.5 7.1c.6.5 1 1.2 1 1.9h3c0-.7.4-1.4 1-1.9A4 4 0 0 0 8 2Z" }]],
      sparkle: [["path", { d: "M8 2v3M8 11v3M2 8h3M11 8h3M4 4l1.5 1.5M10.5 10.5 12 12M12 4l-1.5 1.5M5.5 10.5 4 12" }]],
      copy: [["rect", { x: 5, y: 5, width: 8.5, height: 8.5, rx: 1.5 }],
        ["path", { d: "M3 10.5V3.5A1.5 1.5 0 0 1 4.5 2h6" }]],
      "cause-slots": [["path", { d: "M2 3h5v4H2zM9 3h5v4H9zM2 9h5v4H2zM9 9h5v4H9z" }]],
      "cause-memory": [["path", { d: "M2.5 5h11v6h-11zM5 5V3M8 5V3M11 5V3M5 11v2M8 11v2M11 11v2" }]],
      "cause-cpu": [["rect", { x: 4, y: 4, width: 8, height: 8, rx: 1 }],
        ["path", { d: "M6 1.5V4M10 1.5V4M6 12v2.5M10 12v2.5M1.5 6H4M1.5 10H4M12 6h2.5M12 10h2.5M6.5 6.5h3v3h-3z" }]],
      "cause-unknown": [["path", { d: "M6 6a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6.9V10M8 12.5v.5" }]],
      // A card's row (457 R8): its state, then its approval path.
      flag: [["path", { d: "M3.5 14.5V2M3.5 2.5h8.5l-2 3 2 3H3.5" }]],
      "flag-check": [["path", { d: "M3.5 14.5V2M3.5 2.5h8.5l-2 3 2 3H3.5M8.5 12.5l1.5 1.5 3-3.5" }]],
      wrench: [["path", { d: "M10.5 1.5a3.5 3.5 0 0 0-3.2 4.8L2 11.6A1.4 1.4 0 0 0 4 13.6l5.3-5.3a3.5 3.5 0 0 0 4.7-4.2l-2 2-1.9-.4-.4-1.9 2-2a3.5 3.5 0 0 0-1.2-.3Z" }]],
      stop: [["path", { d: "M5.5 1.5h5l4 4v5l-4 4h-5l-4-4v-5l4-4ZM8 4.5V9M8 11.2v.3" }]],
      check: [["circle", { cx: 8, cy: 8, r: 6.5 }], ["path", { d: "M5 8.3l2 2 4-4.3" }]],
      "arrow-straight": [["path", { d: "M1.5 8h12M10 4.5 13.5 8 10 11.5" }]],
      "arrow-detour": [["path", { d: "M1.5 12h3V4.5h7V12h3M12 9.5l2.5 2.5-2.5 2.5" }]],
      // The GitHub mark (Octicons' mark-github, MIT): one filled shape, its path a fixed string.
      github: [["path", { fill: "currentColor", stroke: "none", d: "M8 0c4.42 0 8 3.58 8 8a8.013 8.013 0 0 1-5.45 7.59c-.4.08-.55-.17-.55-.38 0-.27.01-1.13.01-2.2 0-.75-.25-1.23-.54-1.48 1.78-.2 3.65-.88 3.65-3.95 0-.88-.31-1.59-.82-2.15.08-.2.
    };

### Call 78

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    a='''    ("landing stopped", {"progress": {"kind": "land", "stopped": True, "after": "gate"}},
         "the landing stopped at gate: fix what it names, then /sdlc-factory:land 016, or "
         "/sdlc:ship 016 by hand"),'''
    b='''    # 846 R8: a patch round done since the landing stopped: the landing is all that is left.
        ("fixed",
         {"stage": "test", "land_stop": {"after": "gate", "problems": [], "patched": 0},
          "patch": {"round": 1, "state": "done", "why": None}},
         "/sdlc-factory:land 016"),
        ("landing stopped", {"progress": {"kind": "land", "stopped": True, "after": "gate"}},
         "the landing stopped at gate: fix what it names, then /sdlc-factory:land 016, or "
         "/sdlc:ship 016 by hand"),'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    one = [k for k in ("progress", "shipping") if k in high[1] and k in low[1]]'''
    b='''    one = [k for k in ("progress", "shipping", "patch") if k in high[1] and k in low[1]]'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    ("escalated", {"stage": "test", "decision": "ESCALATE", "ledger_lines": 3,'''
    b='''    # 846 R8: a patch round done since the stop, at `test` and on a put-back change alike.
        ("fixed", {"stage": "test", "decision": "READY", "progress": LAND_STOP,
                   "land_stop": {"after": "gate", "problems": LAND_STOP["problems"], "patched": 0},
                   "patch": {"round": 1, "state": "done", "why": None}},
         None, "Fixed in patch round 1 · land it"),
        ("fixed", {"stage": "shipped", "put_back": True, "decision": "READY",
                   "patch": {"round": 2, "state": "done", "why": None}},
         None, "Fixed in patch round 2 · land it"),
        ("escalated", {"stage": "test", "decision": "ESCALATE", "ledger_lines": 3,'''
    assert s.count(a)==1; s=s.replace(a,b)
    s += '''

    @pytest.mark.portable
    def test_a_fixed_card_never_says_to_fix_it(cells) -> None:
        """846 R8: a card Ready by a patch round done since its stop, or since a train put it back,
        reads `Fixed in patch round <k> · land it`, with its one hover sentence, and its next step is
        the factory's landing; a stopped round's row gives the round's need; read from the files."""
        root, made = cells
        found = _cards(root)
        by_cell = {cell: change for change, cell in made.items()}
        for cell in (("stop", "done"), ("eject", "done"), ("put_back", "done")):
            card = found[by_cell[cell]]
            yours = card["yours"]
            assert (yours["state"], yours["words"]) == ("fixed", "Fixed in patch round 1 · land it")
            assert yours["why"] == board.YOURS_WHY["fixed"]
            assert card["next"] == f"/sdlc-factory:land {card['id']}", card["next"]
            assert "fix it" not in yours["words"] + card["next"], card
        stopped = found[by_cell[("stop", "stopped")]]["yours"]
        assert (stopped["state"], stopped["words"]) == ("other", "patch round 1 stopped: red"), stopped
    '''
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -p no:randomly -k "fixed_card or two_states or has_its_row or row_shows_only" 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-fixed]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-landing stopped]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-landing loop idle]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-landing]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-stopped]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-escalation pending]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-defaults to confirm]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-look pending]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-gate owed]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-approver decided]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-red gate]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-held]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-its stage's step]
    FAILED tests/test_board.py::test_each_state_has_its_row[fixed-fields2-None-Fixed in patch round 1 \xb7 land it]
    FAILED tests/test_board.py::test_each_state_has_its_row[fixed-fields3-None-Fixed in patch round 2 \xb7 land it]
    FAILED tests/test_board.py::test_a_fixed_card_never_says_to_fix_it - Assertio...
    16 failed, 283 passed, 96 skipped, 424 deselected in 3.93s

### Call 79

Command:
    python3 - <<'EOF'
    p='scripts/board.py'
    s=open(p).read()
    a='''    "landing-stopped": "The landing stopped at a step, and waits for you to fix what it names.",
    '''
    b='''    "landing-stopped": "The landing stopped at a step, and waits for you to fix what it names.",
        "fixed": "A patch round opened since its landing stopped is done: only the landing is left.",
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    stop = entry.get("land_stop")
        escalation = ['''
    b='''    fix = sdlc.land_fix(entry)
        # A stop a patch round opened since answers is no longer the row's (846 R8).
        stop = entry.get("land_stop") if fix is None else None
        escalation = ['''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''        covered = [n for n in own if n.startswith("landing stopped at ")]
        elif escalation:'''
    b='''        covered = [n for n in own if n.startswith("landing stopped at ")]
        elif column == "ready" and fix and fix["state"] == "done":
            state, words = "fixed", f"Fixed in patch round {fix['round']} · land it"
        elif escalation:'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    first that holds of a stopped landing, an open escalation, answers not built, an answered'''
    b='''    first that holds of a stopped landing (while no patch round opened since answers it,
        `sdlc.land_fix()`, 846), a patch round done since it or since a train put it back (`fixed`),
        an open escalation, answers not built, an answered'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    if step := sdlc.patching_step(entry):
            return step
    '''
    b='''    if step := sdlc.patching_step(entry):
            return step
        # A patch round done since the landing stopped, or since a train put it back (846 R8): the
        # landing is all that is left, never while one is in flight (`land_fix()` is None then).
        if (sdlc.land_fix(entry) or {}).get("state") == "done":
            return f"/sdlc-factory:land {entry['id']}"
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    question), a patch round under way (at `test`, or put back at `shipped`, 516), a stopped
        landing,'''
    b='''    question), a patch round under way (at `test`, or put back at `shipped`, 516), a patch round
        done since a stopped or put-back landing (`sdlc.land_fix()`, 846), a stopped landing,'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -p no:randomly -k "fixed_card or two_states or has_its_row or row_shows_only" 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    299 passed, 96 skipped, 424 deselected in 2.61s

### Call 80

Command:
    uv run --group dev pytest -q tests/test_board.py -p no:randomly -k "fixed_card or two_states or has_its_row" 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert '/sdlc:ship' == '/sdlc-factory:land 016'
    E
    E         - /sdlc-factory:land 016
    E         + /sdlc:ship
    E       AssertionError: assert 'the landing ...p 016 by hand' == '/sdlc-factory:land 016'
    E
    E         - /sdlc-factory:land 016
    E         + the landing stopped at gate: fix what it names, then /sdlc-factory:land 016, or /sdlc:ship 016 by hand

### Call 81

Command:
    uv run --group dev pytest -q tests/test_board.py -p no:randomly -k "fixed_card or two_states or has_its_row" 2>&1 | grep -E "^FAILED|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-fixed]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-landing stopped]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-landing loop idle]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-landing]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-stopped]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-escalation pending]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-defaults to confirm]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[fixed-look pending]

### Call 82

Command:
    uv run --group dev pytest -q tests/test_board.py -p no:randomly -k "fixed_card or has_its_row" 2>&1 | grep -E "^FAILED|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_board.py::test_each_state_has_its_row[fixed-fields2-None-Fixed in patch round 1 \xb7 land it]
    FAILED tests/test_board.py::test_each_state_has_its_row[fixed-fields3-None-Fixed in patch round 2 \xb7 land it]
    FAILED tests/test_board.py::test_a_fixed_card_never_says_to_fix_it - Assertio...
    3 failed, 13 passed, 803 deselected in 2.22s

### Call 83

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_status.py tests/test_patch_lifecycle.py -n 4 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 66%]
    ........................................................................ [ 75%]
    ........................................................................ [ 83%]
    ........................................................................ [ 91%]
    ........................................................................ [100%]
    768 passed, 96 skipped in 27.75s

### Call 84

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    a='''    stages, a stopped
        landing (`land_stop`, `run_records.read_land_stop()`), naming the step it stopped after (for
        the stop `train --begin` records for a change it leaves out, `begin` and its first problem,
        commas made `;`, 583), or else a train landing whose loop isn't running (`loop_idle`), naming
        the landing to rerun; a closed change nothing more; at `build` a stop'''
    b='''    stages, a stopped
        landing (`land_stop`, `run_records.read_land_stop()`), naming the step it stopped after (for
        the stop `train --begin` records for a change it leaves out, `begin` and its first problem,
        commas made `;`, 583), unless a patch round opened since answers it (`land_fix()`, 846 R4),
        or else a train landing whose loop isn't running (`loop_idle`), naming the landing to rerun;
        a closed change nothing more but, with a patch round stopped since a stopped or put-back
        landing, `patch round <k> stopped: <why>`; at `build` a stop'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    for a factory change idle at a step its supervisor owes (`stalled`, `stalled_of()`, 435);
        Landing for a change committed and on its way (shipped or dropped and waiting on close,
        whatever the factory's files still say, or a factory landing in flight at `test`, `in_flight`
        from `run_records.landing()`), or being shipped by hand (`shipping`, `shipping_of()`); Ready'''
    b='''    for a factory change idle at a step its supervisor owes (`stalled`, `stalled_of()`, 435);
        Landing for a change being shipped by hand (`shipping`, `shipping_of()`); Building while a
        patch round opened since a stopped or put-back landing runs, and Ready once it is done
        (`land_fix()`, 846 R5, never while a landing is in flight); Landing for a change committed
        and on its way (shipped or dropped and waiting on close, whatever the factory's files still
        say, or a factory landing in flight at `test`, `in_flight` from `run_records.landing()`); Ready'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check scripts/ plugins/factory/scripts/ tests/ 2>&1 | tail -5; uv run --group dev ruff format --check scripts/ plugins/ tests/ 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    9717 |         return None
    9718 |     fix = {"state": patch["state"], "round": patch["round"], "why": patch.get("why")}
         |

    Found 3 errors.
    9720 +     ):
    9721 |         return None
         |

    1 file would be reformatted, 338 files already formatted
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 85

Command:
    uv run --group dev ruff check scripts/ plugins/factory/scripts/ tests/ 2>&1 | grep -E "^[a-zA-Z].*:[0-9]+:[0-9]+" | head
Exit: 0
Stages: 1 1 0
Output:
    (Bash completed with no output)

### Call 86

Command:
    uv run --group dev ruff check scripts/ plugins/factory/scripts/ tests/ --output-format concise 2>&1 | head
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/factory.py:5408:101: E501 Line too long (137 > 100)
    scripts/board.py:1532:101: E501 Line too long (148 > 100)
    scripts/sdlc.py:9716:101: E501 Line too long (101 > 100)
    Found 3 errors.

### Call 87

Command:
    sed -n 5408p plugins/factory/scripts/factory.py | cut -c1-160; sed -n 1532p scripts/board.py | cut -c1-160
Exit: 0
Stages: 0 0
Output:
        846 R1, so a round numbered above it came after the stop), and `problems`; a change a train names carries its place, `TRAIN: k of n`,
        done since a stopped or put-back landing (`sdlc.land_fix()`, 846), a stopped landing, a train landing no loop runs (`loop_idle`, 401), a landing

### Call 88

Command:
    sed -n 5400,5416p plugins/factory/scripts/factory.py; sed -n 1528,1540p scripts/board.py
Exit: 0
Output:
        the one replaced (never a stop) is added to `runs/land-times.jsonl` with its seconds since its
        `SINCE:` and that `since`, for the board's typical times and `sdlc`'s close, which times the
        landing from the earliest. Each problem is written through `_placeholders()`, as the other
        records the change commits, so a refusal naming this machine's paths never fails the repo's
        scan."""
        path = folder / run_records.LAND_STEP
        try:
        card holds names it, highest first: a factory landing's agent resolving a conflict, a
        stopped rebase, a missing stage, any other problem (with
        a decision that still waits named before it), a ship by hand under way (at its question, the
        question), a patch round under way (at `test`, or put back at `shipped`, 516), a patch round
        done since a stopped or put-back landing (`sdlc.land_fix()`, 846), a stopped landing, a train landing no loop runs (`loop_idle`, 401), a landing
        under way, a pull request it waits on (527), shipped or dropped, a factory stop, a decision
        still to make (a look's among them), a restart the person chose (465 R9), a gate reason the
        hand gate clears, the approver's
        decision, a factory build, a red gate, a hold, an upgraded run's spec, drafted in its
        factory run (`upgraded`, 401), then the stage's own step
        (`PRECEDENCE` and `BOTH` in `tests/test_board.py` pin every pair)."""
        stage, tier = entry.get("seen") or entry["stage"], entry["tier"]
        landing = entry.get("progress") or {}

### Call 89

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''    846 R1, so a round numbered above it came after the stop), and `problems`; a change a train names carries its place, `TRAIN: k of n`,
        and the train's moves;'''
    b='''    846 R1, so a round numbered above it came after the stop), and `problems`; a change a train
        names carries its place, `TRAIN: k of n`, and the train's moves;'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    p='scripts/board.py'
    s=open(p).read()
    a='''    done since a stopped or put-back landing (`sdlc.land_fix()`, 846), a stopped landing, a train landing no loop runs (`loop_idle`, 401), a landing
        under way,'''
    b='''    done since a stopped or put-back landing (`sdlc.land_fix()`, 846), a stopped landing, a
        train landing no loop runs (`loop_idle`, 401), a landing under way,'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    p='scripts/sdlc.py'
    s=open(p).read()
    a='''    if rec.get("in_flight") or not patch or patch.get("state") not in ("running", "done", "stopped"):
            return None'''
    b='''    if rec.get("in_flight") or (patch or {}).get("state") not in ("running", "done", "stopped"):
            return None'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    uv run --group dev ruff check scripts/ plugins/factory/scripts/ tests/ --output-format concise 2>&1 | head -3; uv run --group dev ruff format --check scripts/ plugins/ tests/ 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:5409:101: E501 Line too long (138 > 100)
    scripts/board.py:1533:101: E501 Line too long (152 > 100)
    Found 2 errors.
    339 files already formatted
    [This command modified 3 files you've previously read: scripts/board.py, plugins/factory/scripts/factory.py, scripts/sdlc.py. Call Read before editing.]

### Call 90

Command:
    sed -n 5406,5411p plugins/factory/scripts/factory.py; sed -n 1530,1535p scripts/board.py
Exit: 0
Output:
        records the step it stopped after, `after` when given (`train --begin`'s, 583), else the one
        the record named, the highest patch round an ask record names (`patch_rounds()`, 0 with none:
        846 R1, so a round numbered above it came after the stop), and `problems`; a change a train
        names carries its place, `TRAIN: k of n`, and the train's moves; a `wait` what it waits on (`WAITS:`). When the step or round changes,
        the one replaced (never a stop) is added to `runs/land-times.jsonl` with its seconds since its
        `SINCE:` and that `since`, for the board's typical times and `sdlc`'s close, which times the
        a decision that still waits named before it), a ship by hand under way (at its question, the
        question), a patch round under way (at `test`, or put back at `shipped`, 516), a patch round
        done since a stopped or put-back landing (`sdlc.land_fix()`, 846), a stopped landing, a
        train landing no loop runs (`loop_idle`, 401), a landing under way, a pull request it waits on (527), shipped or dropped, a factory stop, a decision
        still to make (a look's among them), a restart the person chose (465 R9), a gate reason the
        hand gate clears, the approver's

### Call 91

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''    names carries its place, `TRAIN: k of n`, and the train's moves; a `wait` what it waits on (`WAITS:`). When the step or round changes,
        the one replaced (never a stop) is added to `runs/land-times.jsonl` with its seconds since its
        `SINCE:` and that `since`,'''
    b='''    names carries its place, `TRAIN: k of n`, and the train's moves; a `wait` what it waits on
        (`WAITS:`). When the step or round changes, the one replaced (never a stop) is added to
        `runs/land-times.jsonl` with its seconds since its `SINCE:` and that `since`,'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    p='scripts/board.py'
    s=open(p).read()
    a='''    train landing no loop runs (`loop_idle`, 401), a landing under way, a pull request it waits on (527), shipped or dropped, a factory stop, a decision
        still to make'''
    b='''    train landing no loop runs (`loop_idle`, 401), a landing under way, a pull request it waits
        on (527), shipped or dropped, a factory stop, a decision still to make'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    uv run --group dev ruff check scripts/ plugins/factory/scripts/ tests/ --output-format concise 2>&1 | head -3; uv run --group dev ruff format --check scripts/ plugins/ tests/ 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:5411:101: E501 Line too long (147 > 100)
    scripts/board.py:1534:101: E501 Line too long (152 > 100)
    Found 2 errors.
    339 files already formatted
    [This command modified 2 files you've previously read: scripts/board.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 92

Command:
    sed -n 5403,5416p plugins/factory/scripts/factory.py; echo ----; sed -n 1524,1542p scripts/board.py
Exit: 0
Output:
    ----
    def next_action(entry: dict) -> str:
        """What a person runs next on the change, from its stage and tier, and for a factory run its
        decision and the decisions its `needs` still holds (`sdlc.needs_of()`, so the step follows what
        the card's row says it needs): the step `status` and each skill's report name. The first state a
        card holds names it, highest first: a factory landing's agent resolving a conflict, a
        stopped rebase, a missing stage, any other problem (with
        a decision that still waits named before it), a ship by hand under way (at its question, the
        question), a patch round under way (at `test`, or put back at `shipped`, 516), a patch round
        done since a stopped or put-back landing (`sdlc.land_fix()`, 846), a stopped landing, a
        train landing no loop runs (`loop_idle`, 401), a landing under way, a pull request it waits
        on (527), shipped or dropped, a factory stop, a decision still to make (a look's among them), a restart the person chose (465 R9), a gate reason the
        hand gate clears, the approver's
        decision, a factory build, a red gate, a hold, an upgraded run's spec, drafted in its
        factory run (`upgraded`, 401), then the stage's own step
        (`PRECEDENCE` and `BOTH` in `tests/test_board.py` pin every pair)."""
        stage, tier = entry.get("seen") or entry["stage"], entry["tier"]
        landing = entry.get("progress") or {}
        # A stopped rebase comes first: until it ends, no step of the stage's applies, and its
        # conflicted files may be what won't read. A factory landing's agent resolves its own

### Call 93

Command:
    uv run --group dev ruff check scripts/ plugins/factory/scripts/ tests/ --output-format concise 2>&1 | head -3; uv run --group dev ruff format --check scripts/ plugins/ tests/ 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    339 files already formatted

### Call 94

Command:
    F=plugins/factory/scripts/factory.py; for n in $(grep -n "_seed_items(main)" $F | cut -d: -f1); do sed -n "$((n-2)),$((n+1))p" $F; echo ---; done; grep -n "_other_folders" $F plugins/factory/scripts/*.py tests/*.py | grep -v "def _other"
Exit: 0
Output:
        for problem in (why, why_items):
    ---
        config, why = _seed_config(main) if not refusals else ({}, None)
        _, open_ids, why_items, seeds = (
            _seed_items(main) if not refusals and not why else ([], None, None, {})
        )
    ---
        as `seed` says it (`not_open()`), or a nit an open change took (`_seed_nits()`, read only
        when the group holds a nit, from `read` when given)."""
        items, _, why, seeds = _seed_items(main)
        if why:
    ---
        """Why `seed` isn't an open seed a spike can take, its way on named; None when it is: an idea
        or bug in the register that no open change takes, and no seed folder holds."""
        _, _, why, seeds = _seed_items(main)
        if why:
    ---
    plugins/factory/scripts/factory.py:15277:        out["refusals"] += _other_folders(main, ident, ids)
    plugins/factory/scripts/factory.py:15277:        out["refusals"] += _other_folders(main, ident, ids)
    tests/test_factory_seed.py:1576:    """306: status's copy of `_other_folders()` is pinned to it. A seed another lead's draft holds

### Call 95

Command:
    sed -n 1,140p tests/test_factory_seed.py
Exit: 0
Output:
        }


    def _git_state(root: Path) -> dict:
        return {
            "status": _git(root, "status", "--porcelain", "--untracked-files=all"),
            "branches": _git(root, "branch", "--list"),
            "worktrees": _git(root, "worktree", "list", "--porcelain"),
            "head": _git(root, "rev-parse", "HEAD"),
        }


    SEEDS = ".sdlc/reports/seeds"
    # The one file outside a seed folder the seed path may write: `_reports()`'s `.gitignore`, which
    # keeps everything under `.sdlc/reports/` out of git.
    REPORTS_IGNORE = ".sdlc/reports/.gitignore"


    def _outside(before: dict, after: dict, seed: str) -> dict:
        """The files written, changed or removed outside the seed's folder."""

### Call 96

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    # ---------------------------------------------------------------- 846: a draft whose seeds have gone


    def _draft_folder(home: Path, lead: str, ids: list[str]) -> Path:
        """Seed folder `lead` whose `entry.md` holds `ids`, in order."""
        folder = home / SEEDS / lead
        folder.mkdir(parents=True)
        text = "".join(f"## [{i}] [idea] Entry {i}\n\nText.\n\n" for i in ids)
        (folder / "entry.md").write_text(text, encoding="utf-8", newline="\n")
        return folder


    @pytest.mark.portable
    def test_a_drafts_gone_seeds_follow_the_registers_standing(tmp_path) -> None:
        """846 R10: given the register's standing, a draft says which of its ids have gone (left the
        register, or taken by an open change), holds the rest, holds nothing once its lead has gone,
        and is left out once all have; with no standing every draft is kept as it was."""
        records = sdlc.run_records
        _draft_folder(tmp_path, "2026-01-01-1", ["2026-01-01-1", "2026-01-01-2"])  # all retired
        _draft_folder(tmp_path, "2026-01-02-1", ["2026-01-02-1", "2026-01-02-2"])  # lead retired
        _draft_folder(tmp_path, "2026-01-03-1", ["2026-01-03-1", "2026-01-03-2"])  # member retired
        _draft_folder(tmp_path, "2026-01-04-1", ["2026-01-04-1", "2026-01-04-2"])  # member taken
        standing = {"2026-01-02-2": None, "2026-01-03-1": None, "2026-01-04-1": None,
                    "2026-01-04-2": "009-keep-drafts"}  # fmt: skip
        cards = {c["seed"]: c for c in records.seed_drafts(tmp_path, 0.0, standing)}
        assert set(cards) == {"2026-01-02-1", "2026-01-03-1", "2026-01-04-1"}, "all retired: no card"
        assert (cards["2026-01-02-1"]["holds"], cards["2026-01-02-1"]["gone"]) == (
            [], [{"id": "2026-01-02-1", "by": None}],
        ), "a retired lead holds nothing"  # fmt: skip
        assert (cards["2026-01-03-1"]["holds"], cards["2026-01-03-1"]["gone"]) == (
            ["2026-01-03-1"], [{"id": "2026-01-03-2", "by": None}],
        )  # fmt: skip
        assert (cards["2026-01-04-1"]["holds"], cards["2026-01-04-1"]["gone"]) == (
            ["2026-01-04-1"], [{"id": "2026-01-04-2", "by": "009-keep-drafts"}],
        )  # fmt: skip
        unread = records.seed_drafts(tmp_path, 0.0)
        assert len(unread) == 4, "no standing: every draft kept"
        assert all(c["gone"] == [] and c["holds"] == c["ids"] for c in unread), unread


    def _retire(root: Path, ident: str) -> None:
        """Entry `ident` removed from the register, as close's retirement leaves it."""
        path = root / ".sdlc" / "work" / "inbox.md"
        text = path.read_text(encoding="utf-8")
        text = re.sub(rf"## \[{re.escape(ident)}\].*?(?=^## \[|\Z)", "", text, flags=re.S | re.M)
        path.write_text(text, encoding="utf-8", newline="\n")
        _git(root, "commit", "-qam", f"Retire {ident}")


    @needs_uv
    def test_a_retired_lead_holds_no_seed_of_its_draft(tmp_path, capsys, monkeypatch) -> None:
        """846 R11, R12: once a draft's lead leaves the register, a seed still open in it is no longer
        `held by` the draft in status, and `seed` takes it, its folder in nobody's way; `status
        --json`'s `drafts` says the lead holds nothing and has gone."""
        root = _host(tmp_path)
        code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
        assert code == 0, out
        assert _status_commands(root, monkeypatch)[FILED] == f"held by seed {IDEA}'s draft"
        _retire(root, IDEA)
        commands = _status_commands(root, monkeypatch)
        assert commands[FILED] == f"/sdlc-factory:build {FILED}", commands
        with monkeypatch.context() as scoped:
            scoped.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
            found = sdlc.next_up(root, sdlc.load_config(root)[0], [], date.today())
        assert found["drafts"] == {IDEA: {"holds": [], "gone": [{"id": IDEA, "by": None}]}}, found
        code, out = _run(capsys, factory.cmd_seed, root, [FILED])
        assert code == 0 and out["refusals"] == [], out


    @needs_uv
    def test_a_lone_lead_names_only_its_drafts_open_seeds(tmp_path, capsys, monkeypatch) -> None:
        """846 R11, R12, R13: a lead whose draft's other seed retired names build for itself alone,
        which `seed` takes, rewriting its `entry.md` to the ids given; and once every seed of a draft
        has left the register its folder is still there, until `--discard` removes it."""
        root = _host(tmp_path)
        code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
        assert code == 0, out
        _retire(root, FILED)
        commands = _status_commands(root, monkeypatch)
        assert commands[IDEA] == f"/sdlc-factory:build {IDEA}", commands
        code, out = _run(capsys, factory.cmd_seed, root, [IDEA])
        assert code == 0 and out["refusals"] == [], out
        folder = root / SEEDS / IDEA
        assert factory.seed_ids(folder) == [IDEA]
        _retire(root, IDEA)
        assert folder.is_dir(), "no reading or retirement removes a seed folder"
        assert IDEA not in {d["seed"] for d in sdlc.run_records.seed_drafts(root, 0.0, {})}
        code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
        assert code == 0 and out["discarded"] is True and not folder.exists(), out
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -p no:randomly -k "gone_seeds_follow or retired_lead_holds or lone_lead_names" 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       TypeError: seed_drafts() takes 2 positional arguments but 3 were given
    E       AssertionError: {'2026-12-04-35': '/sdlc-factory:build 2026-12-04-35', '2026-12-04-36': "held by seed 2026-12-04-34's draft", '2026-12-04-37': "fix 2026-12-04-37's Issue: line (#N) first"}
    E       assert "held by seed...04-34's draft" == '/sdlc-factor...2026-12-04-36'
    E
    E         - /sdlc-factory:build 2026-12-04-36
    E         + held by seed 2026-12-04-34's draft
    E       AssertionError: {'2026-12-04-35': '/sdlc-factory:build 2026-12-04-35', '2026-12-04-34': '/sdlc-factory:build 2026-12-04-34 2026-12-04-36', '2026-12-04-37': "fix 2026-12-04-37's Issue: line (#N) first"}
    E       assert '/sdlc-factor...2026-12-04-36' == '/sdlc-factor...2026-12-04-34'
    E
    E         - /sdlc-factory:build 2026-12-04-34
    E         + /sdlc-factory:build 2026-12-04-34 2026-12-04-36
    E         ?                                  ++++++++++++++

### Call 97

Command:
    python3 - <<'EOF'
    p='scripts/run_records.py'
    s=open(p).read()
    a='''def seed_drafts(home: Path, now: float) -> list[dict]:
        """Every seed folder under the main checkout's SEEDS that is still a draft (`seed_draft()`), in
        name order; none when the folder isn't there or won't list."""
        try:
            folders = sorted(p for p in (home / SEEDS).iterdir() if p.is_dir())
        except OSError:
            return []
        return [card for f in folders if (card := seed_draft(f, now)) is not None]'''
    b='''def seed_drafts(home: Path, now: float, standing: dict[str, str | None] | None = None) -> list[dict]:
        """Every seed folder under the main checkout's SEEDS that is still a draft (`seed_draft()`), in
        name order; none when the folder isn't there or won't list. `standing` is the register's, the
        caller's to read (846 R10): each open entry's id to the open change taking it, or None. With
        it, each card's `gone` is one `{id, by}` for each of its ids the standing lacks (`by` None) or
        an open change takes (`by` that change), its `holds` the rest, or none once its lead has gone,
        and a card whose ids have all gone is left out. With no standing, a register that wasn't read,
        every card is kept, `gone` empty and `holds` its ids. Nothing is deleted."""
        try:
            folders = sorted(p for p in (home / SEEDS).iterdir() if p.is_dir())
        except OSError:
            return []
        cards = []
        for card in (seed_draft(f, now) for f in folders):
            if card is None:
                continue
            gone = [] if standing is None else [
                {"id": i, "by": standing.get(i)} for i in card["ids"]
                if i not in standing or standing[i] is not None
            ]  # fmt: skip
            if gone and len(gone) == len(card["ids"]):
                continue
            left = {g["id"] for g in gone}
            lead_gone = bool(card["ids"]) and card["ids"][0] in left
            holds = [] if lead_gone else [i for i in card["ids"] if i not in left]
            cards.append({**card, "gone": gone, "holds": holds})
        return cards'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -p no:randomly -k "gone_seeds_follow" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 138 deselected in 0.14s

### Call 98

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    a='''def seed_command(
        rows: list[dict],
        factory: bool,
        ignored: bool | None,
        drafts: dict[str, list[str]] | None = None,
    ) -> str:'''
    b='''def seed_command(
        rows: list[dict],
        factory: bool,
        ignored: bool | None,
        drafts: dict[str, dict] | None = None,
    ) -> str:'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    while its `Issue:` line isn't `#N`. `drafts` is each seed draft folder's lead to the ids it
        holds (`run_records.seed_drafts()`): a seed another lead's draft holds names that draft,
        never a command, and a lone lead whose draft holds a group names build for the whole group,
        the one call `seed` takes again (306).'''
    b='''    while its `Issue:` line isn't `#N`. `drafts` is each seed draft folder's lead to its `holds`
        and `gone` (`run_records.seed_drafts()`, 846 R10): a seed another lead's draft holds names
        that draft, never a command, and a lone lead whose draft holds a group names build for the
        ids it holds, the one call `seed` takes again (306); an id that has gone is held by none.'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    for r in rows:
            holder = next((d for d, ids in drafts.items() if d != lead and r["id"] in ids), None)'''
    b='''    for r in rows:
            holder = next(
                (d for d, held in drafts.items() if d != lead and r["id"] in held["holds"]), None
            )'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''        if len(rows) == 1 and lead in drafts:
                refs = " ".join(drafts[lead])'''
    b='''        if len(rows) == 1 and (drafts.get(lead) or {}).get("holds"):
                refs = " ".join(drafts[lead]["holds"])'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''def seed_context(home: Path, reading=_UNREAD) -> tuple[bool, bool, dict[str, list[str]]]:
        """What `seed_command()` reads besides the rows, read once a call: whether build may be named
        (284), whether nothing can open at all, an ignored part of a change's folder included, since
        `new` refuses on either (335), and each seed draft's lead to the ids it holds (306). Writes
        nothing; `next_up()` and `groom --group` word a group's command by it alike. `reading` is
        `ignore_reading()`'s for `home`, when the caller has it (`analyzed_ignores()`)."""
        factory = factory_enabled(home)[0]
        whole, hits = ignore_reading(home) if reading is _UNREAD else reading
        ignored = whole or bool(hits)
        drafts = {d["seed"]: d["ids"] for d in run_records.seed_drafts(home, time.time())}
        return factory, ignored, drafts'''
    b='''def seed_context(
        home: Path, reading=_UNREAD, standing: dict[str, str | None] | None = None
    ) -> tuple[bool, bool, dict[str, dict]]:
        """What `seed_command()` reads besides the rows, read once a call: whether build may be named
        (284), whether nothing can open at all, an ignored part of a change's folder included, since
        `new` refuses on either (335), and each live seed draft's lead to the ids it `holds` and those
        `gone` (306, 846 R11), by the register's `standing` its caller read (`run_records.seed_drafts()`:
        each open entry's id to the open change taking it, or None; with none, every draft holds its
        ids). Writes nothing; `next_up()` and `groom --group` word a group's command by it alike.
        `reading` is `ignore_reading()`'s for `home`, when the caller has it (`analyzed_ignores()`)."""
        factory = factory_enabled(home)[0]
        whole, hits = ignore_reading(home) if reading is _UNREAD else reading
        ignored = whole or bool(hits)
        drafts = {
            d["seed"]: {"holds": d["holds"], "gone": d["gone"]}
            for d in run_records.seed_drafts(home, time.time(), standing)
        }
        return factory, ignored, drafts'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    factory, ignored, drafts = seed_context(home, reading)
        # The ids no theme's group may take: a draft's and a nit an open change takes in (306).
        # Each to what holds it (661): the change that takes a nit in, else the draft that holds it.
        by_change = _nit_claims(home, [n["id"] for n in nits]) if nits else {}
        for n in nits:
            c = next((c for ref, c in named if c in live and ref_matches(ref, n)), None)
            if c:
                by_change.setdefault(n["id"], c)
        holds = {i: f"seed {lead}'s draft" for lead, ids in drafts.items() for i in ids} | by_change'''
    b='''    # The ids no theme's group may take: a draft's and a nit an open change takes in (306).
        # Each to what holds it (661): the change that takes a nit in, else the draft that holds it.
        by_change = _nit_claims(home, [n["id"] for n in nits]) if nits else {}
        for n in nits:
            c = next((c for ref, c in named if c in live and ref_matches(ref, n)), None)
            if c:
                by_change.setdefault(n["id"], c)
        # The register's standing (846 R10): each open entry to the open change taking it, or None.
        standing = {e["id"]: taker[e["title"]] for e in ideas}
        standing |= {n["id"]: by_change.get(n["id"]) for n in nits}
        factory, ignored, drafts = seed_context(home, reading, standing)
        holds = {
            i: f"seed {lead}'s draft" for lead, held in drafts.items() for i in held["holds"]
        } | by_change'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''            "startable": startable, "not_started": not_started,
                "in_progress": len(entries) - not_started}  # fmt: skip'''
    b='''            "startable": startable, "not_started": not_started,
                "in_progress": len(entries) - not_started, "drafts": drafts,
                "standing": standing}  # fmt: skip'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''                                      "not_started": found["not_started"],
                                          "in_progress": found["in_progress"]},'''
    b='''                                      "not_started": found["not_started"],
                                          "in_progress": found["in_progress"],
                                          "drafts": found["drafts"]},'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    if asked:
            context = seed_context(home)'''
    b='''    if asked:
            context = seed_context(home, standing={r["id"]: r["taken_by"] for r in seeds})'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -n "ideas_of\b\|def next_up" scripts/sdlc.py | head -3; uv run --group dev pytest -q tests/test_factory_seed.py -p no:randomly -k "gone_seeds_follow or retired_lead_holds or lone_lead_names or status_names" 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    2831:def ideas_of(rec: dict) -> list[str]:
    3214:    linked = [i for rec in changes if rec["stage"] != "dropped" for i in ideas_of(rec)]
    13425:    """Every seed a closed change shipped: its `idea:` (`ideas_of()`), the bugs its intent's
    E       AssertionError: {'seed': '2026-12-04-36', 'folder': '.sdlc/reports/seeds/2026-12-04-36', 'refusals': ["2026-12-04-36 already in seed 2026-12-04-34's folder: build it there, or run seed 2026-12-04-34 --discard first"]}
    E       assert (1 == 0)
    E       AssertionError: {'seed': '2026-12-04-34', 'folder': '.sdlc/reports/seeds/2026-12-04-34', 'refusals': ["2026-12-04-34's folder holds another group (2026-12-04-34, 2026-12-04-36): run seed 2026-12-04-34 --discard first"]}
    E       assert (1 == 0)
    FAILED tests/test_factory_seed.py::test_a_retired_lead_holds_no_seed_of_its_draft
    FAILED tests/test_factory_seed.py::test_a_lone_lead_names_only_its_drafts_open_seeds
    2 failed, 3 passed, 134 deselected in 3.59s

### Call 99

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''def _seed_items(main: Path) -> tuple[list[dict], list[str] | None, str | None, dict]:
        """`sdlc.py status --json`'s `next_up` items, the product doc's open outcome ids (None with no
        product doc), or why they can't be read, and each seed's standing by id (`next_up.seeds`,
        294): its `state`, `change`, `after` and `depends_on`."""
        code, data, said = _sdlc(["status", "--json"], main)
        if code or data is None:
            return [], None, f"sdlc.py status couldn't be read: {said.strip()[-300:]}", {}
        found = data.get("next_up") or {}
        items = list(found.get("items") or [])
        seeds = found.get("seeds") if isinstance(found.get("seeds"), dict) else {}
        outcomes = data.get("outcomes")
        return items, list(outcomes) if isinstance(outcomes, list) else None, None, seeds'''
    b='''def _seed_items(
        main: Path,
    ) -> tuple[list[dict], list[str] | None, str | None, dict, dict | None]:
        """`sdlc.py status --json`'s `next_up` items, the product doc's open outcome ids (None with no
        product doc), or why they can't be read, each seed's standing by id (`next_up.seeds`, 294):
        its `state`, `change`, `after` and `depends_on`, and each live seed draft's lead to the ids it
        `holds` and those `gone` (`next_up.drafts`, 846 R12), None from an `sdlc` that gives none."""
        code, data, said = _sdlc(["status", "--json"], main)
        if code or data is None:
            return [], None, f"sdlc.py status couldn't be read: {said.strip()[-300:]}", {}, None
        found = data.get("next_up") or {}
        items = list(found.get("items") or [])
        seeds = found.get("seeds") if isinstance(found.get("seeds"), dict) else {}
        drafts = found.get("drafts") if isinstance(found.get("drafts"), dict) else None
        outcomes = data.get("outcomes")
        return items, list(outcomes) if isinstance(outcomes, list) else None, None, seeds, drafts'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''def _other_folders(main: Path, lead: str, ids: list[str]) -> list[str]:
        """Why another seed folder stands in the group's way: one whose `entry.md` names one of
        `ids`, or the lead's own holding a different group."""
        found = []
        seeds = main / run_records.SEEDS
        for folder in sorted(seeds.iterdir()) if seeds.is_dir() else []:
            held = seed_ids(folder) if folder.is_dir() else None
            if held is None:
                continue'''
    b='''def _other_folders(
        main: Path, lead: str, ids: list[str], drafts: dict | None = None
    ) -> list[str]:
        """Why another seed folder stands in the group's way: one whose `entry.md` names one of
        `ids`, or the lead's own holding a different group. With `drafts` (`_seed_items()`'s, 846
        R12), what a folder holds is its `holds` there, so an id that has left the register or that an
        open change takes counts for none, and a folder whose lead has gone stands in nobody's way;
        with none, an older `sdlc`'s, every id its `entry.md` names."""
        found = []
        seeds = main / run_records.SEEDS
        for folder in sorted(seeds.iterdir()) if seeds.is_dir() else []:
            held = seed_ids(folder) if folder.is_dir() else None
            if held is None:
                continue
            if drafts is not None:
                held = list((drafts.get(folder.name) or {}).get("holds") or [])
                if not held:
                    continue'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    items, open_ids, why_items, seeds = _seed_items(main) if not why else ([], None, None, {})'''
    b='''    items, open_ids, why_items, seeds, drafts = (
            _seed_items(main) if not why else ([], None, None, {}, None)
        )'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''        out["refusals"] += _other_folders(main, ident, ids)'''
    b='''        out["refusals"] += _other_folders(main, ident, ids, drafts)'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    _, open_ids, why_items, seeds = (
            _seed_items(main) if not refusals and not why else ([], None, None, {})
        )'''
    b='''    _, open_ids, why_items, seeds, _ = (
            _seed_items(main) if not refusals and not why else ([], None, None, {}, None)
        )'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    items, _, why, seeds = _seed_items(main)
        if why:'''
    b='''    items, _, why, seeds, _ = _seed_items(main)
        if why:'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    _, _, why, seeds = _seed_items(main)
        if why:'''
    b='''    _, _, why, seeds, _ = _seed_items(main)
        if why:'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -rn "_seed_items" plugins/factory/scripts/ tests/ | grep -v "def _seed_items"; uv run --group dev pytest -q tests/test_factory_seed.py -p no:randomly -k "gone_seeds_follow or retired_lead_holds or lone_lead_names or status_names" 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -12
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/factory.py:15158:    `ids`, or the lead's own holding a different group. With `drafts` (`_seed_items()`'s, 846
    plugins/factory/scripts/factory.py:15252:        _seed_items(main) if not why else ([], None, None, {}, None)
    plugins/factory/scripts/factory.py:15810:        _seed_items(main) if not refusals and not why else ([], None, None, {}, None)
    plugins/factory/scripts/factory.py:15995:    items, _, why, seeds, _ = _seed_items(main)
    plugins/factory/scripts/factory.py:16313:    _, _, why, seeds, _ = _seed_items(main)
    5 passed, 134 deselected in 1.52s

### Call 100

Command:
    sed -n "$(grep -n '^def seed_ids' plugins/factory/scripts/factory.py | cut -d: -f1),+14p" plugins/factory/scripts/factory.py
Exit: 0
Output:
    def seed_ids(folder: Path) -> list[str] | None:
        """The ids `folder`'s `entry.md` holds, in order; None with no `entry.md`."""
        path = folder / run_records.SEED_ENTRY
        if not path.is_file():
            return None
        return [i for i, _ in run_records.seed_entries(path.read_text(encoding="utf-8"))]


    def _base_setup(main: Path) -> str | None:
        """`[commands] worktree_setup` as the base branch holds it (`_base_command()`): what `start`
        names in the question and `open-seed` runs, the same for both."""
        base = _base(main)
        return _base_command(main, base, "worktree_setup") if base else None

### Call 101

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''    open change takes counts for none, and a folder whose lead has gone stands in nobody's way;
        with none, an older `sdlc`'s, every id its `entry.md` names."""'''
    b='''    open change takes counts for none, and a folder whose lead has gone stands in nobody's way;
        with none, an older `sdlc`'s, and for a folder `open-seed` opened, which is no draft, every id
        its `entry.md` names."""'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py tests/test_groom.py -n 4 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 90%]
    ...............                                                          [100%]
    159 passed in 12.60s

### Call 102

Command:
    sed -n 2831,2840p scripts/sdlc.py; cat >> tests/test_factory_seed.py <<'EOF'


    @needs_uv
    def test_a_seed_an_open_change_takes_leaves_its_draft(tmp_path, capsys, monkeypatch) -> None:
        """846 R11, R12: a draft's member an open change takes counts as gone: the lead names build for
        itself alone, as `seed` takes it, and `status --json`'s `drafts` names the change; an `sdlc`
        that gives no `drafts` leaves `seed` its old rule, the member still the folder's."""
        root = _host(tmp_path)
        code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
        assert code == 0, out
        folder = root / ".sdlc" / "work" / "009-show-kept"
        folder.mkdir(parents=True)
        intent = (
            f"---\nid: 009\nslug: show-kept\ntier: 1\nstage: build\nidea: [{FILED}]\n---\n\n"
            "# 009 — Show kept drafts\n"
        )
        (folder / "intent.md").write_text(intent, encoding="utf-8", newline="\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "009")
        with monkeypatch.context() as scoped:
            scoped.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
            holding = sdlc.analyze(root)["holding"]
            found = sdlc.next_up(root, sdlc.load_config(root)[0], holding, date.today())
        command = {i["id"]: i["command"] for i in found["items"]}[IDEA]
        assert command == f"/sdlc-factory:build {IDEA}", command
        assert found["drafts"][IDEA] == {
            "holds": [IDEA], "gone": [{"id": FILED, "by": "009-show-kept"}],
        }, found["drafts"]  # fmt: skip
        code, out = _run(capsys, factory.cmd_seed, root, [IDEA])
        assert code == 0 and out["refusals"] == [], out
        old = factory._other_folders(root, FILED, [FILED], None)
        assert old and f"seed {IDEA}'s folder" in old[0], old
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -p no:randomly -k "open_change_takes_leaves" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    def ideas_of(rec: dict) -> list[str]:
        """Every seed a change record names: its `ideas`, or, from a record built before there were
        several, its one `idea`."""
        return list(rec.get("ideas") or ([rec["idea"]] if rec.get("idea") else []))


    def nit_entries(root: Path) -> tuple[list[dict], list[str]]:
        """Every open nit, the register's `[nit]` entries, and what about them can't be read. A retired
        nit is deleted by the ship that retires it; history keeps it. Its raised date is its id's, and
        who raised it is its `Raised by: NNN-slug (pass)` line."""
    E       AssertionError: []
    E       assert ([])
    1 failed, 139 deselected in 0.45s

### Call 103

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    a='''    code, out = _run(capsys, factory.cmd_seed, root, [IDEA])
        assert code == 0 and out["refusals"] == [], out
        old = factory._other_folders(root, FILED, [FILED], None)
        assert old and f"seed {IDEA}'s folder" in old[0], old
    '''
    b='''    old = factory._other_folders(root, FILED, [FILED], None)
        assert old and f"seed {IDEA}'s folder" in old[0], old
        assert factory._other_folders(root, FILED, [FILED], found["drafts"]) == []
        code, out = _run(capsys, factory.cmd_seed, root, [IDEA])
        assert code == 0 and out["refusals"] == [], out
    '''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -p no:randomly -k "open_change_takes_leaves" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 139 deselected in 0.42s

### Call 104

Command:
    sed -n 5770,5900p tests/test_board.py
Exit: 0
Output:
        assert all(not got[k]["problems"] for k in got if k != "2026-11-15-1")


    @pytest.mark.portable
    def test_the_seeds_view_and_seed_cards_are_built_from_the_state() -> None:
        """287 R9: the header's count is a button, and a seed card has its look. The view and a seed
        card are run under node in `test_the_seeds_view_and_a_seed_card_are_built_from_their_fields`,
        and where the page puts them in `test_the_count_opens_the_seeds_view_and_drafts_lead_designing`.
        """
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        css, _ = _page_parts()
        header = page[page.index("<header>") : page.index("</header>")]
        assert re.search(r'<button[^>]*id="seeds"[^>]*type="button"', header), "the count's button"
        assert ".card.seed" in css


    @needs_node
    def test_the_count_opens_the_seeds_view_and_drafts_lead_designing() -> None:
        """287 R9: seed cards come from `seed_drafts` into Designing, before its changes and in its
        count, each timed from its `since`; the header's count opens the register's view in the drawer,

### Call 105

Command:
    sed -n 36,60p scripts/board.py
Exit: 0
Output:
    `register` is the register as `status` ranks it, one `sdlc.next_up()` call reshaped and never
    ranked again (`register()`), and `seed_drafts` each seed group `/sdlc-factory:build <register id>`
    is drafting before any change exists, read from its folder under `.sdlc/reports/seeds/` by
    `run_records.seed_drafts()`: a card the page puts in Designing, never a change (so never given
    to `column()` or `needs_of()`), and never a file `/file` serves. `instructions` is the person's
    open instructions about the queue, as `status` lists them (`sdlc.instructions()`, 434), ranked
    first, each with its `rank` and `check` (485) and `name` (494) and `clarified_from` (497), the
    first of which the page shows in a panel above the Machine strip and the second it doesn't: the
    supervisor ledger read, never locked or written.
    A proposed change's card says what GitHub says of its pull request now (`pull_readings()`, 536):
    the newer of `status`'s cache, read and never written, and this process's own memory, which one
    background thread refreshes at most once in `pr_reading.PR_EVERY`, through the tracker, so no poll
    waits for the network. It is the one call the board makes, and a reload of this file starts that
    memory again. `remote_changes` is each teammate's change open there with no folder here, from the
    same reading's listing (`sdlc.remote_proposals()`), and `remote_note` why some may be missing: a
    card in a section of its own under the flow, never a change. `unowned` is the open pull requests
    no change owns, from the same listing, `{listed, quiet}` as `status` lists them
    (`sdlc.unowned_proposals()`, 784): each listed one a card in a section of its own after that one,
    never a change, so never given to `column()` or `needs_of()`.
    `deploys` is each landed change's open deploy, as `status` lists them (`sdlc.deploys_of()`, 448,

### Call 106

Command:
    python3 - <<'EOF'
    p='scripts/board.py'
    s=open(p).read()
    a='''    listing = pulls.get(sdlc.pr_reading.LISTING)
        remote_changes, remote_note = sdlc.remote_proposals(root, cfg, listing)
        return {'''
    b='''    listing = pulls.get(sdlc.pr_reading.LISTING)
        remote_changes, remote_note = sdlc.remote_proposals(root, cfg, listing)
        # The register's standing this reading already took (846 R12); none when it failed, so a
        # failed read hides no draft.
        reg = register(root, home, cfg, listed)
        standing = reg.pop("standing", None)
        return {'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''        "register": register(root, home, cfg, listed),
            "seed_drafts": sdlc.run_records.seed_drafts(home, now),'''
    b='''        "register": reg,
            "seed_drafts": sdlc.run_records.seed_drafts(home, now, standing),'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    return {
            "count": found["not_started"],
            "groups": groups,
            "next": next((r for r in found["items"] if not r["command"].startswith("held by ")), None),
        }'''
    b='''    return {
            "count": found["not_started"],
            "groups": groups,
            "next": next((r for r in found["items"] if not r["command"].startswith("held by ")), None),
            "standing": found["standing"],
        }'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    when the reading holds it.
        A register that won't read is a `problem`, never a 500."""'''
    b='''    when the reading holds it. `standing` is the register's as `next_up()` read it (846 R12),
        which `state()` takes off for the seed drafts.
        A register that won't read is a `problem`, never a 500."""'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''`run_records.seed_drafts()`: a card the page puts in Designing, never a change (so never given
    to `column()` or `needs_of()`), and never a file `/file` serves.'''
    b='''`run_records.seed_drafts()`, by the register's standing that same `next_up()` call read (846),
    so a draft whose seeds have all left the register shows no card and one whose read failed keeps
    every card: a card the page puts in Designing, never a change (so never given to `column()` or
    `needs_of()`), and never a file `/file` serves.'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -n 4 2>&1 | tail -12
Exit: 0
Stages: 1 0
Output:
    tests/test_board.py:5818: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_board_fixture_shows_every_card_state - A...
    FAILED tests/test_board.py::test_file_never_leaves_an_open_change_s_folder - ...
    FAILED tests/test_board.py::test_the_board_writes_nothing - assert (5 == 5 an...
    FAILED tests/test_board.py::test_filed_notes_are_no_seed_card - AssertionErro...
    FAILED tests/test_board.py::test_a_seed_card_says_whether_its_spec_writer_runs_or_its_draft_waits
    FAILED tests/test_board.py::test_next_up_skips_a_seed_another_draft_holds[True]
    FAILED tests/test_board.py::test_next_up_skips_a_seed_another_draft_holds[False]
    FAILED tests/test_board.py::test_next_up_is_none_when_every_ready_row_is_held
    FAILED tests/test_board.py::test_a_seed_folder_shows_a_card_until_it_opens - ...
    9 failed, 714 passed, 96 skipped in 23.08s

### Call 107

Command:
    uv run --group dev pytest -q tests/test_board.py -n 4 -k "fixture_shows_every_card_state or never_leaves_an_open or writes_nothing or skips_a_seed_another or is_none_when_every" 2>&1 | grep -E "^E  " | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       assert 0 == 1
    E        +  where 0 = len([])
    E       AssertionError: {'rule': 'priority', 'label': 'priority high · bug high', 'title': 'Drafts lose their title', 'id': '2026-11-02-1', ...}
    E       assert '/sdlc-factor... 2026-11-02-1' == "held by seed...-09-1's draft"
    E
    E         - held by seed 2026-11-09-1's draft
    E         + /sdlc-factory:build 2026-11-02-1
    E       assert (5 == 5 and 0 == 2)
    E        +  where 0 = len([])
    E       AssertionError: {'rule': 'priority', 'label': 'priority high · bug high', 'title': 'Drafts lose their title', 'id': '2026-11-02-1', ...}
    E       assert '/sdlc:intent 2026-11-02-1' == "held by seed...-09-1's draft"
    E
    E         - held by seed 2026-11-09-1's draft
    E         + /sdlc:intent 2026-11-02-1
    E       AssertionError: {'rule': 'idea', 'label': 'idea', 'title': 'Reopen drafts', 'id': '2026-11-01-1', ...}
    E       assert {'rule': 'idea', 'label': 'idea', 'title': 'Reopen drafts', 'id': '2026-11-01-1', ...} is None
    E       AssertionError: assert [] == [('2026-11-20...'specifying')]
    E
    E         Right contains one more item: ('2026-11-20-1', 'specifying')
    E         Use -v to get more diff

### Call 108

Command:
    grep -n "def test_next_up_skips_a_seed_another_draft_holds" -A30 tests/test_board.py | head -45; grep -n "seeds\|reports" tests/fixtures/board/build.sh | head -20
Exit: 0
Stages: 0 0
Output:
    5644-@pytest.mark.portable
    5645-def test_next_up_is_none_when_every_ready_row_is_held(repo, monkeypatch) -> None:
    5646-    """667: a register whose only ready row another lead's draft holds names nothing next."""
    5647-    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, None))
    5648-    _write(
    5649-        repo / ".sdlc" / "work" / "inbox.md",
    5650-        "# Ideas\n\n## [2026-11-01-1] [idea] Reopen drafts\n\nWhy it's worth doing.\n",
    5651-    )
    5652-    _holding_draft(repo, "2026-11-09-1", "2026-11-01-1")
    5653-    reg = board.state(repo)["register"]
    5654-    assert [i["id"] for i in _status_next(repo)["items"]] == ["2026-11-01-1"]
    5655-    assert reg["next"] is None, reg["next"]
    5656-
    5657-
    5658-@pytest.mark.portable
    5659-def test_next_up_keeps_a_drafts_own_lead(repo, monkeypatch) -> None:
    5660-    """667: a draft's lead stays eligible: its command builds every id the draft holds."""
    40:# .sdlc/reports/ that ignores itself, its spec-writer session started now, so it reads as running.
    42:  seed=.sdlc/reports/seeds/2026-11-20-1
    44:  printf '*\n' > .sdlc/reports/.gitignore

### Call 109

Command:
    grep -n "^def _holding_draft\|^def _register\b\|^def _register(" -A22 tests/test_board.py | head -60; sed -n 30,60p tests/fixtures/board/build.sh; grep -n "inbox" tests/fixtures/board/build.sh
Exit: 0
Output:
      mkdir -p "$seed/runs"
      printf '*\n' > .sdlc/reports/.gitignore
      cp "$changes/seed-entry.md" "$seed/entry.md"
      cp "$changes/seed-intent.md" "$seed/intent.md"
      printf 'fixture-spec-session\n' > "$seed/runs/spec-writer.sessions"
    fi

    # A gate record a change carries (`build/round-<n>.gate.md`, `build/land-<n>.gate.md`) is vouched
    # in the factory's records ledger, as the factory vouches each one it writes: a line of its change,
    # its path in the folder and its text's sha256.
    ledger="$(g rev-parse --path-format=absolute --git-common-dir)/sdlc-factory-records.jsonl"
    digest() {
      if command -v sha256sum > /dev/null 2>&1; then sha256sum "$1"; else shasum -a 256 "$1"; fi |
        cut -d ' ' -f 1
    }

    for src in "$changes"/[0-9]*-*/; do
      name=$(basename "$src")
    33:if [ -f "$changes/inbox.md" ]; then
    35:  cp "$changes/inbox.md" .sdlc/work/inbox.md

### Call 110

Command:
    cat tests/fixtures/board/changes/seed-entry.md; grep -n "^## \[" tests/fixtures/board/changes/inbox.md | head; grep -n "^REGISTER = " -A40 tests/test_board.py | grep "## \["
Exit: 0
Stages: 0 0
Output:
    ## [2026-11-20-1] [idea] Folders for drafts

    Why it's worth doing: a long list of drafts has no shape.
    5:## [2026-11-01-1] [idea] Reopen saved drafts
    10:## [2026-11-02-1] [bug] Drafts lose their title on save
    18:## [2026-11-03-1] [idea] Document reopening a draft
    24:## [2026-11-04-1] [nit] Name the draft helper for what it does
    5542-## [2026-11-01-1] [idea] Reopen drafts
    5547-## [2026-11-02-1] [bug] Drafts lose their title
    5555-## [2026-11-03-1] [idea] Document reopening
    5561-## [2026-11-04-1] [nit] A small thing in drafts
    5569-## [2026-11-05-1] [nit] A small thing in docs

### Call 111

Command:
    cat tests/fixtures/board/changes/inbox.md; grep -rn "fixtures/board\|inbox.md" tests/test_board_browser.py | head -5
Exit: 0
Stages: 0 0
Output:
    What happens: the title is blank after a save.
    Severity: high
    Priority: high
    Theme: drafts
    Issue: #12

    ## [2026-11-03-1] [idea] Document reopening a draft

    Why it's worth doing: nobody finds the button.
    Theme: docs
    After: "Reopen saved drafts"

    ## [2026-11-04-1] [nit] Name the draft helper for what it does

    Theme: drafts
    Paths: `scripts/drafts.py`
    Cost: S
    Value: low
    Raised by: 003-draft-export (correctness)
    tests/test_board_browser.py:107:    """The fixture board (`tests/fixtures/board/`) served on 127.0.0.1, on a port the OS picks,

### Call 112

Command:
    printf '\n## [2026-11-20-1] [idea] Folders for drafts\n\nWhy it'"'"'s worth doing: a long list of drafts has no shape.\nTheme: drafts\n' >> tests/fixtures/board/changes/inbox.md && tail -5 tests/fixtures/board/changes/inbox.md && python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    a='''def _holding_draft(root: Path, *ids: str) -> None:
        """A seed draft folder led by `ids[0]`, holding `ids`, as `factory.py seed` writes one."""
        _write(root / ".sdlc" / "reports" / "seeds" / ids[0] / "entry.md",
               "".join(f"## [{i}] [idea] Seed {i}\\n\\nIts text.\\n\\n" for i in ids))  # fmt: skip'''
    b='''def _holding_draft(root: Path, *ids: str) -> None:
        """A seed draft folder led by `ids[0]`, holding `ids`, as `factory.py seed` writes one, its
        ids the register lacks added to it, as a draft's seeds are open entries until they go (846)."""
        _write(root / ".sdlc" / "reports" / "seeds" / ids[0] / "entry.md",
               "".join(f"## [{i}] [idea] Seed {i}\\n\\nIts text.\\n\\n" for i in ids))  # fmt: skip
        _in_register(root, ids)


    def _in_register(root: Path, ids) -> None:
        """Each of `ids` the main checkout's register lacks, added to it as an idea entry."""
        path = root / ".sdlc" / "work" / "inbox.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else "# Ideas\\n"
        missing = [i for i in ids if f"## [{i}]" not in text]
        text += "".join(f"\\n## [{i}] [idea] Seed {i}\\n\\nIts text.\\n" for i in missing)
        _write(path, text)'''
    assert s.count(a)==1, s.count(a); s=s.replace(a,b)
    a='''    if tier is not None:
            _write(folder / "intent.md", SEED_DRAFT.format(tier=tier, heading=heading))
        return folder'''
    b='''    if tier is not None:
            _write(folder / "intent.md", SEED_DRAFT.format(tier=tier, heading=heading))
        _in_register(root, (lead, *more))
        return folder'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -n 4 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    ## [2026-11-20-1] [idea] Folders for drafts

    Why it's worth doing: a long list of drafts has no shape.
    Theme: drafts
    E         {'gone': [], 'holds': ['2026-11-06-1', '2026-11-07-1']}
    E         Use -v to get more diff

    tests/test_board.py:5831: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_next_up_is_none_when_every_ready_row_is_held
    FAILED tests/test_board.py::test_a_seed_folder_shows_a_card_until_it_opens - ...
    2 failed, 721 passed, 96 skipped in 22.91s

### Call 113

Command:
    uv run --group dev pytest -q tests/test_board.py -k "is_none_when_every_ready_row_is_held" 2>&1 | grep -E "^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['2026-11-01-...2026-11-09-1'] == ['2026-11-01-1']
    E
    E         Left contains one more item: '2026-11-09-1'
    E         Use -v to get more diff

### Call 114

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    a='''    """667: a register whose only ready row another lead's draft holds names nothing next."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, None))
        _write(
            repo / ".sdlc" / "work" / "inbox.md",
            "# Ideas\\n\\n## [2026-11-01-1] [idea] Reopen drafts\\n\\nWhy it's worth doing.\\n",
        )'''
    b='''    """667: a register whose only ready row another lead's draft holds names nothing next; the
        lead, an open entry (846), waits on its `After:` line."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, None))
        _write(
            repo / ".sdlc" / "work" / "inbox.md",
            "# Ideas\\n\\n## [2026-11-01-1] [idea] Reopen drafts\\n\\nWhy it's worth doing.\\n"
            '\\n## [2026-11-09-1] [idea] Seed 2026-11-09-1\\n\\nAfter: "Reopen drafts"\\n',
        )'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "is_none_when_every_ready_row_is_held or shows_a_card_until_it_opens" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'seed': '202...er': '1', ...} == {'seed': '202...er': '1', ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Left contains 2 more items:
    E         {'gone': [], 'holds': ['2026-11-06-1', '2026-11-07-1']}
    E         Use -v to get more diff
    1 failed, 1 passed, 817 deselected in 1.26s

### Call 115

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    a='''        "title": "Folders for drafts", "tier": "1", "state": "waits", "since": None,
            "problems": [],
        }  # fmt: skip'''
    b='''        "title": "Folders for drafts", "tier": "1", "state": "waits", "since": None,
            "problems": [], "gone": [], "holds": ["2026-11-06-1", "2026-11-07-1"],
        }  # fmt: skip'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -n 4 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...........................                                              [100%]
    723 passed, 96 skipped in 25.05s

### Call 116

Command:
    cat >> tests/test_board.py <<'EOF'


    @pytest.mark.portable
    def test_a_seed_card_follows_the_registers_standing(repo, monkeypatch) -> None:
        """846 R12: the board builds its seed cards from the standing its own register reading took: a
        draft whose ids the register no longer lists shows no card, one with a member gone names it,
        and a register that fails to read keeps every card."""
        _seed_folder(repo, "2026-11-06-1", "1", more=("2026-11-07-1",))
        _seed_folder(repo, "2026-11-08-1", "1")
        inbox = repo / ".sdlc" / "work" / "inbox.md"
        text = inbox.read_text(encoding="utf-8")
        kept = re.sub(r"\n## \[2026-11-0[78]-1\][^\n]*\n\nWhy it's worth doing\.\n", "\n", text)
        kept = re.sub(r"\n## \[2026-11-0[78]-1\][^\n]*\n\nIts text\.\n", "\n", kept)
        inbox.write_text(kept, encoding="utf-8", newline="\n")
        got = _drafts(repo)
        assert list(got) == ["2026-11-06-1"], "a draft whose ids have all gone shows no card"
        assert got["2026-11-06-1"]["gone"] == [{"id": "2026-11-07-1", "by": None}], got
        assert got["2026-11-06-1"]["holds"] == ["2026-11-06-1"]

        def fails(*args, **kwargs):
            raise OSError("the register can't be read")

        monkeypatch.setattr(sdlc, "next_up", fails)
        st = board.state(repo)
        assert st["register"]["problem"].startswith("the register couldn't be read"), st["register"]
        assert sorted(d["seed"] for d in st["seed_drafts"]) == ["2026-11-06-1", "2026-11-08-1"], (
            "a failed read hides no card"
        )
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "follows_the_registers_standing" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 819 deselected in 0.62s

### Call 117

Command:
    uv run --group dev pytest -q tests/test_board.py -k "follows_the_registers_standing" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: a draft whose ids have all gone shows no card
    E       assert ['2026-11-06-...2026-11-08-1'] == ['2026-11-06-1']
    E

### Call 118

Command:
    uv run --group dev pytest -q tests/test_board.py -k "follows_the_registers_standing" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
                "a failed read hides no card"
    E       AssertionError: a failed read hides no card
    E       assert [] == ['2026-11-06-...2026-11-08-1']

### Call 119

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -p no:randomly -k "gone_seeds_follow or retired_lead_holds or lone_lead_names or open_change_takes_leaves" 2>&1 | grep -E "^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_factory_seed.py::test_a_drafts_gone_seeds_follow_the_registers_standing
    FAILED tests/test_factory_seed.py::test_a_retired_lead_holds_no_seed_of_its_draft
    FAILED tests/test_factory_seed.py::test_a_lone_lead_names_only_its_drafts_open_seeds
    FAILED tests/test_factory_seed.py::test_a_seed_an_open_change_takes_leaves_its_draft
    4 failed, 136 deselected in 0.55s

### Call 120

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -p no:randomly -k "gone_seeds_follow or retired_lead_holds or lone_lead_names or open_change_takes_leaves" 2>&1 | grep -E "^FAILED|^E  .*refusals|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'seed': '2026-12-04-36', 'folder': '.sdlc/reports/seeds/2026-12-04-36', 'refusals': ["2026-12-04-36 already in seed 2026-12-04-34's folder: build it there, or run seed 2026-12-04-34 --discard first"]}
    E       AssertionError: {'seed': '2026-12-04-34', 'folder': '.sdlc/reports/seeds/2026-12-04-34', 'refusals': ["2026-12-04-34's folder holds another group (2026-12-04-34, 2026-12-04-36): run seed 2026-12-04-34 --discard first"]}
    FAILED tests/test_factory_seed.py::test_a_retired_lead_holds_no_seed_of_its_draft
    FAILED tests/test_factory_seed.py::test_a_lone_lead_names_only_its_drafts_open_seeds
    FAILED tests/test_factory_seed.py::test_a_seed_an_open_change_takes_leaves_its_draft
    3 failed, 1 passed, 136 deselected in 0.75s

### Call 121

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -p no:randomly -k "lone_lead_names" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'folder': '.sdlc/reports/seeds/2026-12-04-34', 'refusals': [], 'discarded': False}
    E       assert (0 == 0 and False is True)
    1 failed, 139 deselected in 0.43s

### Call 122

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    a='''    assert IDEA not in {d["seed"] for d in sdlc.run_records.seed_drafts(root, 0.0, {})}
    '''
    b='''    assert IDEA not in {d["seed"] for d in sdlc.run_records.seed_drafts(root, 0.0, {})}
        assert folder.is_dir(), "a reading of a draft whose seeds have all gone removes nothing"
    '''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    grep -n "seedCard\|function seed\|card seed\|\.ids" scripts/board.html | head -20
Exit: 0
Stages: 0 0
Output:
    1206:function seedCard(d) {
    1208:  return h("div", { class: "card seed", "data-seed": d.seed },
    1210:      h("span", { class: "num" }, d.ids.join(", ") || d.seed),
    1309:function seedRow(r, next) {
    1341:function seedsView(reg) {
    1792:      n ? h("div", { class: "cards" }, [...seeds.map(seedCard), ...going.map(deployCard), ...cards.map(card)])

### Call 123

Command:
    sed -n 1190,1230p scripts/board.html; grep -n "^function h(" -A20 scripts/board.html | head -25
Exit: 0
Stages: 0 0
Output:
    563-  const el = document.createElement(tag);
    564-  for (const [k, v] of Object.entries(attrs || {})) {
    565-    if (v === null || v === undefined || v === false) continue;
    566-    if (k === "class") el.className = v;
    567-    else el.setAttribute(k, v === true ? "" : String(v));
    568-  }
    569-  for (const c of children.flat()) {
    570-    if (c === null || c === undefined || c === false) continue;
    571-    el.append(c instanceof Node ? c : document.createTextNode(String(c)));
    572-  }
    573-  return el;
    574-}
    575-
    576-// The one maker of SVG nodes (455 R14): each by name in the SVG namespace, each attribute set
    577-// alone. It parses no markup; its children are nodes it made.
    578-const SVG_NS = "http://www.w3.org/2000/svg";
    579-function svgEl(tag, attrs, ...children) {
    580-  const el = document.createElementNS(SVG_NS, tag);
    581-  for (const [k, v] of Object.entries(attrs || {})) {
    582-    if (v === null || v === undefined || v === false) continue;

### Call 124

Command:
    grep -n "def test_the_seeds_view_and_a_seed_card_are_built_from_their_fields" -A40 tests/test_board.py | head -50
Exit: 0
Stages: 0 0
Output:
    5968-                      ("seed-row", None, "bug · ")], marked  # fmt: skip
    5969-    facts = [_text(s) for s in _nodes(rows[1], "span") if not s["attrs"]]
    5970-    assert facts == ["priority 2", "5d old", "Issue: #12", 'After: "Name the draft helper"']
    5971-    said = _text(view)
    5972-    assert "as one change: /sdlc:intent pay down the [drafts] nits" in said, said
    5973-    assert "Document it" in said, "the group's waiting seeds, in the group (675 R8)"
    5974-    assert "Next up, as status ranks it: 2026-11-02-1 Drafts lose their title" in said
    5975-    assert [(n["attrs"]["class"], _text(n)) for n in problem] == [
    5976-        ("reg-problem", "the register won't read")
    5977-    ]  # fmt: skip
    5978-    assert seed["attrs"] == {"class": "card seed", "data-seed": "2026-11-02-1"}
    5979-    assert _text(seed) == (
    5980-        "2026-11-02-1, 2026-11-05-1seedT2Drafts lose their titlethe spec-writer is running · "
    5981-        "1m so far"
    5982-    ), _text(seed)
    5983-
    5984-
    5985-# ---------------------------------------------------------------- 291 R13: a held card
    5986-
    5987-

### Call 125

Command:
    grep -n "textContent" tests/test_board.py | head; grep -n "textContent" scripts/board.html | head
Exit: 0
Stages: 0 0
Output:
    905:    assert "textContent" in page
    2807:        said.push([line.textContent, line.className, $("dot").className, words() !== was]);
    2811:      const polled = $("polled").textContent;
    2815:      const silent = $("d-live").textContent;
    2820:        return $("d-live").textContent;
    2900:  get textContent() { return this.text; }
    2973:  get textContent() { return this.kids.map((k) => k.textContent).join(""); }
    2974:  set textContent(v) { this.replaceChildren(new Text(v)); }
    5495:                band.textContent.slice(0, 17)];
    5926:        files: $("d-files").hidden, raw: $("d-raw").hidden, title: $("d-title").textContent,
    9:  It polls /state.json and builds every node with textContent, never by parsing a string as HTML,
    561:// Every node is made here, its text set with textContent: nothing from the state is parsed as HTML.
    1161:    : badges.length ? h("span", { class: "pill" }, badges[0].textContent) : null;
    1692:  $("repo").textContent = st.repo;
    1703:  const said = band ? band.textContent : "";
    1721:  const toldSaid = told ? told.textContent : "";
    1756:  if ($("totals").textContent !== totals) $("totals").textContent = totals;
    1839:  return node.textContent + [...node.querySelectorAll("[title]")].map((n) => n.title).join("|");
    1869:    chevron.textContent = closed ? "▸" : "▾";
    1880:  $("theme").textContent = dark ? "☀" : "☾";

### Call 126

Command:
    cat >> tests/test_board.py <<'EOF'


    @needs_node
    def test_a_seed_card_names_each_seed_that_has_gone() -> None:
        """846 R12: a seed card names each id that has gone, `<id> left the register` or `<id> taken by
        <change>`, one line each, and its number lists only the ids the draft still holds, or its lead
        once that has gone."""
        draft = {"seed": "2026-11-02-1", "ids": ["2026-11-02-1", "2026-11-05-1", "2026-11-06-1"],
                 "holds": ["2026-11-02-1"], "tier": 1, "title": "Drafts lose their title",
                 "state": "waits", "problems": [],
                 "gone": [{"id": "2026-11-05-1", "by": None},
                          {"id": "2026-11-06-1", "by": "009-keep-drafts"}]}  # fmt: skip
        lead = {**draft, "holds": [], "gone": [{"id": "2026-11-02-1", "by": None}]}
        seed, led = _run_cards("[seedCard(input.draft), seedCard(input.lead)]",
                               {"draft": draft, "lead": lead})  # fmt: skip
        lines = [_text(n) for n in _nodes(seed, "div") if n["attrs"].get("class") == "gone"]
        assert lines == ["2026-11-05-1 left the register", "2026-11-06-1 taken by 009-keep-drafts"]
        assert _text(seed).startswith("2026-11-02-1seed"), _text(seed)
        assert _text(led).startswith("2026-11-02-1seed"), _text(led)
        assert [_text(n) for n in _nodes(led, "div") if n["attrs"].get("class") == "gone"] == [
            "2026-11-02-1 left the register"
        ]
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "names_each_seed_that_has_gone" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [] == ['2026-11-05-...-keep-drafts']
    E
    E         Right contains 2 more items, first extra item: '2026-11-05-1 left the register'
    E         Use -v to get more diff

### Call 127

Command:
    python3 - <<'EOF'
    p='scripts/board.html'
    s=open(p).read()
    a='''function seedCard(d) {
      const running = d.state === "specifying" && d.elapsed !== null && d.elapsed !== undefined;
      return h("div", { class: "card seed", "data-seed": d.seed },
        h("div", { class: "card-top" },
          h("span", { class: "num" }, d.ids.join(", ") || d.seed),'''
    b='''// A seed that has left the register, or that an open change takes, no longer counts as the
    // group's (846 R12): one line each, its text set with textContent.
    function goneLine(g) {
      const line = h("div", { class: "gone" });
      line.textContent = g.by ? `${g.id} taken by ${g.by}` : `${g.id} left the register`;
      return line;
    }
    function seedCard(d) {
      const running = d.state === "specifying" && d.elapsed !== null && d.elapsed !== undefined;
      const held = d.holds || d.ids;
      return h("div", { class: "card seed", "data-seed": d.seed },
        h("div", { class: "card-top" },
          h("span", { class: "num" }, held.join(", ") || d.seed),'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    h("div", { class: "state" }, SEED_STATE[d.state] || d.state, running ? ` · ${dur(d.elapsed)} so far` : null),
        d.problems.length ?'''
    b='''    h("div", { class: "state" }, SEED_STATE[d.state] || d.state, running ? ` · ${dur(d.elapsed)} so far` : null),
        (d.gone || []).map(goneLine),
        d.problems.length ?'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -n "^\.card\.seed\|\.card\.seed " scripts/board.html | head -5; uv run --group dev pytest -q tests/test_board.py -k "names_each_seed_that_has_gone or seed_card_are_built" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    489:.card.seed { cursor: default; border-style: dashed; }
    490:.card.seed:hover { border-color: var(--line); }
    2 passed, 819 deselected in 0.15s

### Call 128

Command:
    python3 - <<'EOF'
    p='scripts/board.html'
    s=open(p).read()
    a='''.card.seed:hover { border-color: var(--line); }
    '''
    b='''.card.seed:hover { border-color: var(--line); }
    .card.seed .gone { color: var(--muted); font-size: 12px; }
    '''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py tests/test_board_browser.py tests/test_factory_seed.py tests/test_groom.py tests/test_git_reads.py -n 4 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_board_browser.py::test_the_seeds_drawer_filters_from_the_left
    1 failed, 953 passed, 96 skipped in 180.88s (0:03:00)

### Call 129

Command:
    uv run --group dev pytest -q tests/test_board_browser.py -k "seeds_drawer_filters_from_the_left" 2>&1 | grep -E "^E  |passed|failed|skipped" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E           playwright._impl._errors.TimeoutError: Locator.inner_text: Timeout 120000ms exceeded.
    E           Call log:
    E             - waiting for locator("#d-doc .empty")
    1 failed, 23 deselected in 123.33s (0:02:03)

### Call 130

Command:
    grep -n "def test_the_seeds_drawer_filters_from_the_left" -A45 tests/test_board_browser.py
Exit: 0
Output:
    678-    folder = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}"))
    679-    (folder / "notes.md").write_text("# Notes\n", encoding="utf-8", newline="\n")
    680-    page.wait_for_function("(el) => !el.isConnected", arg=old)
    681-    assert page.locator('[data-filter="in-progress"]').get_attribute("aria-pressed") == "true"
    682-    assert page.evaluate("() => document.activeElement.dataset.filter") == "in-progress"
    683-
    684-    box = page.locator("#d-doc .next-box")
    685-    assert st["register"]["next"]["command"] in box.inner_text()
    686-    assert box.locator("button.copy").get_attribute("aria-label") == "Copy command"
    687-
    688-
    689-# A rejecting `writeText`, set before the board's own script reads `navigator.clipboard`.
    690-REJECT_COPY = (
    691-    "navigator.clipboard.writeText = () => Promise.reject(new DOMException('denied', "
    692-    "'NotAllowedError'));"
    693-)
    694-
    695-
    696-def _copy_says(
    697-    chromium, url: str, permissions: list[str], init: str | None

### Call 131

Command:
    grep -rn "nothing in progress" tests/ scripts/board.html | head
Exit: 0
Stages: 0 0
Output:
    tests/test_board_browser.py:674:    assert page.locator("#d-doc .empty").inner_text() == "nothing in progress"
    tests/test_board.py:8090:                    ["nothing in progress"], ["no open seeds"], ["no open seeds"],
    scripts/board.html:1370:      : seedFilter === "in-progress" ? "nothing in progress"

### Call 132

Command:
    python3 - <<'EOF'
    p='tests/test_board_browser.py'
    s=open(p).read()
    a='''    assert page.locator("#d-doc .empty").count() == 0
        page.locator('[data-filter="in-progress"]').click()
        assert page.locator("#d-doc .empty").inner_text() == "nothing in progress"
    '''
    b='''    assert page.locator("#d-doc .empty").count() == 0
        # The fixture's one seed in progress is its seed draft's own lead (846: a draft's seeds are open
        # entries, held by it); the empty filter's words are `test_board.py`'s to check.
        page.locator('[data-filter="in-progress"]').click()
        got = page.locator("#d-doc .seed-group .seed-row .seed-id").all_inner_texts()
        assert got == ["2026-11-20-1"], got
    '''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    grep -n "2026-11-20-1\|seed_drafts\|register.*count" tests/test_board_browser.py | head; uv run --group dev pytest -q tests/test_board_browser.py -k "seeds_drawer_filters_from_the_left" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    343:def test_the_register_count_opens_the_seeds_view(board_url, chromium) -> None:
    359:    seed = page.locator('section.designing .card.seed[data-seed="2026-11-20-1"]')
    443:    """`url` opened in `page` once its first poll has drawn the board and the register's count;
    455:    counts["designing"] += len(st["seed_drafts"])
    677:    assert got == ["2026-11-20-1"], got
    1 passed, 23 deselected in 4.55s

### Call 133

Command:
    grep -n "_accept_attempt\|def evidence_redact" scripts/*.py plugins/factory/scripts/*.py tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    scripts/run_records.py:3347:# A check's line in `LAND_ACCEPT` (`factory.py`'s `_accept_attempt()`): its name, how it ended,
    plugins/factory/scripts/factory.py:1358:def evidence_redact(root: Path) -> tuple[re.Pattern, ...]:
    plugins/factory/scripts/factory.py:14067:            out, why = _accept_attempt(root, folder, build, _accept_by(), cpus)
    plugins/factory/scripts/factory.py:14106:    """What `_accept_attempt()` passes `sdlc.py accept` as `--base`, for the checks' `SDLC_BASE`
    plugins/factory/scripts/factory.py:14127:def _accept_attempt(
    plugins/factory/scripts/landing.py:3020:    accept` does (`factory._accept_attempt()`), and record the `PASS` or `FAIL` attempt on
    plugins/factory/scripts/landing.py:3075:            found, why = factory._accept_attempt(
    tests/test_land_checks.py:388:    assert "stopped here" in factory._accept_attempt(tmp_path, folder, "f0f0")[1]
    tests/test_record_redaction.py:181:    ("plugins/factory/scripts/factory.py", "_accept_attempt"),

### Call 134

Command:
    sed -n 1350,1372p plugins/factory/scripts/factory.py; sed -n 14035,14200p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def accept_ran(found: dict) -> bool:
        """Whether `sdlc.py accept`'s JSON `found` says the checks ran to their end (574): some ran,
        no problem stopped them, and each gave an exit, passed or failed, none timed out or never
        started. What `cmd_accept()` and `cmd_precheck()` mark their held block by, so a short one
        still teaches `MACHINE_HISTORY`."""
        checks = found.get("checks") or []
        return bool(checks) and not found.get("problems") and all(
            c.get("exit") is not None and not c.get("timed_out") for c in checks
        )  # fmt: skip


    def _write_accept(
        root: Path,
        folder: Path,
        head: str,
        mark: str,
        build: str,
        lines: list[str],
        by: str | None = None,
        timed_out: str | None = None,

### Call 135

Command:
    grep -n "redact_shapes(cfg\|cfg = load_config\|cfg\[\"evidence\"\]" plugins/factory/scripts/factory.py | head; sed -n 3060,3085p plugins/factory/scripts/landing.py; grep -n "machine = factory.load_config\|load_config(root)\[0\]\[\"machine\"\]" plugins/factory/scripts/landing.py | head; sed -n 375,392p tests/test_land_checks.py
Exit: 0
Output:
        (folder / factory.run_records.READY_WAITS).parent.mkdir(parents=True, exist_ok=True)
    3066:    machine = factory.load_config(root)[0]["machine"]
        folder = tmp_path / ".sdlc" / "work" / "001-x"
        folder.mkdir(parents=True)
        given = {}

        def fake(args, cwd, *, pinned=False, cpus=None, timeout=None):
            if args[0] == "checks":
                found = None if listed is None else {"checks": [{"timeout": n} for n in listed]}
                return (0 if found else 1), found, ""
            given[args[0]] = timeout
            return 1, None, "stopped here"

        monkeypatch.setattr(factory, "_sdlc", fake)
        monkeypatch.setattr(factory, "accept_base", lambda root, folder: None)
        assert "stopped here" in factory._accept_attempt(tmp_path, folder, "f0f0")[1]
        assert given == {"accept": limit}


    def test_sdlc_is_run_under_the_time_it_is_given(tmp_path, monkeypatch) -> None:

### Call 136

Command:
    sed -n 160,230p tests/test_record_redaction.py; grep -n "def test\|_accept_attempt\|evidence" tests/test_land_checks.py | head -40
Exit: 0
Stages: 0 0
Output:
    524:def test_only_a_persons_accept_is_a_stop(tmp_path, capsys, monkeypatch) -> None:
    559:def test_the_land_skill_runs_accept_only_for_checks_not_passed() -> None:
    572:def test_land_question_says_checks_passed(tmp_path, capsys) -> None:
    601:def test_checks_passed_on_the_build_as_it_stands_are_no_signal(tmp_path, capsys, how) -> None:
    621:def test_an_auto_landing_with_passed_checks_commits_on_rerun(tmp_path, capsys) -> None:
    642:def test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed(tmp_path, capsys) -> None:
    662:def test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed(tmp_path, capsys) -> None:
    685:def test_a_persons_rerun_after_a_refused_commit_asks_for_accept(tmp_path, capsys) -> None:
    709:def test_an_unvouched_pass_is_not_passed(tmp_path, capsys) -> None:
    725:def test_gate_land_refuses_a_landing_record_it_didnt_write(tmp_path, capsys) -> None:
    751:def test_a_failed_held_or_stale_precheck_lands_as_today(tmp_path, capsys, how) -> None:
    782:def test_accept_vouches_for_its_record_and_refuses_one_it_didnt_write(tmp_path, capsys) -> None:
    807:def test_a_record_forged_while_accept_ran_is_never_appended_to(tmp_path, capsys) -> None:
    833:def test_land_refuses_a_hand_written_record(tmp_path, capsys, record) -> None:
    857:def test_factory_cases_writes_the_note_ship_reads_or_stops(tmp_path, capsys, monkeypatch) -> None:
    910:def test_factory_cases_skip_writes_why_and_runs_nothing(tmp_path, capsys, monkeypatch) -> None:
    946:def test_a_failed_case_is_a_signal_not_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    1001:def test_accept_and_cases_record_their_landing_step(tmp_path, capsys, monkeypatch) -> None:
    1032:def test_land_refuses_a_change_whose_checks_or_cases_havent_run(
    1074:def test_a_landing_carries_drops_and_confirms_once(tmp_path, capsys) -> None:

### Call 137

Command:
    sed -n 1,62p tests/test_land_checks.py | grep -n "import\|^from\|HOST_PATTERN\|^[A-Z]" ; sed -n 141,170p tests/test_land_checks.py
Exit: 0
Output:
        (root / ".sdlc" / "factory.toml").write_text(
            f"[evidence]\nredact = ['{HOST_PATTERN}']\n", encoding="utf-8"
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "redact")
        tree = _ready(root, "noisy", "noisy's one")
        folder = _folder(tree)
        checks = CHECKS.replace("true", f'{PRINTS_NOISE}\ntest -z "$FAKE_FAIL"')
        (folder / "checks.md").write_text(checks, encoding="utf-8")
        monkeypatch.setenv("FAKE_OUT", NOISY)
        monkeypatch.setenv("FAKE_FAIL", "1")
        assert _run(capsys, factory.cmd_accept, tree, "001")[1]["verdict"] == "FAIL"
        monkeypatch.delenv("FAKE_FAIL")
        assert _run(capsys, factory.cmd_accept, tree, "001")[1]["verdict"] == "PASS"
        record = folder / "build" / "land-accept.md"
        text = record.read_text(encoding="utf-8")
        assert_clean(text)
        assert factory.vouched(tree, folder, record)
        assert [a["verdict"] for a in factory.read_gate_file(record)["attempts"]] == ["FAIL", "PASS"]
        assert "- It runs: exit 1, failed" in text and "- It runs: exit 0, passed" in text

### Call 138

Command:
    sed -n 18,40p tests/test_land_checks.py; cat >> tests/test_land_checks.py <<'EOF'


    def test_an_accept_attempt_redacts_by_the_config_its_caller_holds(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """846 R14 (2027-01-02-6): `_accept_attempt()` reads the redaction shapes from the config its
        caller passes, never the base branch again: with that read made to fail, the attempt is still
        recorded, the shape the config names redacted."""
        root = _repo(tmp_path)
        tree = _ready(root, "quiet", "quiet's one")
        folder = _folder(tree)
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        found = {"passed": True, "checks": [
            {"name": "It runs", "exit": 0, "passed": True, "output": "saw widget-42 here\n"}]}

        def fake(args, cwd, *, pinned=False, cpus=None, timeout=None):
            return (0, {"checks": []}, "") if args[0] == "checks" else (0, found, "")

        def unread(*args, **kwargs):
            raise AssertionError("the base branch's factory.toml was read again")

        monkeypatch.setattr(factory, "_sdlc", fake)
        monkeypatch.setattr(factory, "accept_base", lambda root, folder: None)
        cfg = {"evidence": factory.run_records.evidence_table({"redact": ["widget-[0-9]+"]})[0]}
        monkeypatch.setattr(factory, "_base_factory", unread)
        out, why = factory._accept_attempt(tree, folder, "f0f0", cfg)
        assert why is None and out["verdict"] == "PASS", (out, why)
        text = (folder / "build" / "land-accept.md").read_text(encoding="utf-8")
        assert "widget-42" not in text and factory.run_records.REDACTED in text, text
    EOF
    uv run --group dev pytest -q tests/test_land_checks.py -k "redacts_by_the_config" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    from land_helpers import (
        BUG,
        CHECKS,
        LAND_SKILL,
        NIT_LINE,
        NIT_NOTE,
        PRE,
        _config,
        _entry,
        _forge,
        _git,
        _held,
        _hook,
        _land_step,
        _named,
        _ready,
            found = {"passed": True, "checks": [
                {"name": "It runs", "exit": 0, "passed": True, "output": "saw widget-42 here\n"}]}
    E       AssertionError: the base branch's factory.toml was read again
    1 failed, 146 deselected in 3.92s

### Call 139

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''def _accept_attempt(
        root: Path, folder: Path, build: str, by: str | None = None, cpus: int | None = None
    ) -> tuple[dict, str | None]:
        """Run change `folder`'s acceptance checks through `sdlc.py accept`, told `cpus` as their
        `SDLC_CPUS` and the train's base for them as `--base` (`accept_base()`), and add the attempt
        on `build` to `build/land-accept.md`, vouched: what `cmd_accept()` and `cmd_precheck()` both
        run, each holding its weight in the machine's pool, each check's line ending with its seconds
        (619).'''
    b='''def _accept_attempt(
        root: Path,
        folder: Path,
        build: str,
        cfg: dict,
        by: str | None = None,
        cpus: int | None = None,
    ) -> tuple[dict, str | None]:
        """Run change `folder`'s acceptance checks through `sdlc.py accept`, told `cpus` as their
        `SDLC_CPUS` and the train's base for them as `--base` (`accept_base()`), and add the attempt
        on `build` to `build/land-accept.md`, vouched: what `cmd_accept()` and `cmd_precheck()` both
        run, each holding its weight in the machine's pool, each check's line ending with its seconds
        (619), its output redacted by `cfg`'s `[evidence]` (`load_config()`'s, which the caller read
        before its wait for the machine, as `cmd_gate()` reads it: 846 R14).'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    lines, late, shapes = [], [], evidence_redact(root)'''
    b='''    lines, late, shapes = [], [], run_records.redact_shapes(cfg["evidence"])'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    build = accept_build(root, folder)
        machine = load_config(root)[0]["machine"]
        done: dict = {}
        try:
            with machine_pool.machine_slots(
                root, machine, folder.name, "accept", "land", step="accept", record=folder, done=done
            ):
                _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
                cpus = accept_share(machine)
                out, why = _accept_attempt(root, folder, build, _accept_by(), cpus)'''
    b='''    build = accept_build(root, folder)
        cfg = load_config(root)[0]
        machine = cfg["machine"]
        done: dict = {}
        try:
            with machine_pool.machine_slots(
                root, machine, folder.name, "accept", "land", step="accept", record=folder, done=done
            ):
                _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
                cpus = accept_share(machine)
                out, why = _accept_attempt(root, folder, build, cfg, _accept_by(), cpus)'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    a='''    machine = factory.load_config(root)[0]["machine"]
        done: dict = {}
        try:
            with factory.machine_pool.machine_slots(
                root, machine, folder.name, "accept", "normal", step="precheck", record=folder,
                done=done,
            ):  # fmt: skip
                since = factory._utc_now()
                cpus = factory.accept_share(machine)
                found, why = factory._accept_attempt(
                    root, folder, build, factory.run_records.PRECHECK_BY, cpus
                )'''
    b='''    cfg = factory.load_config(root)[0]
        machine = cfg["machine"]
        done: dict = {}
        try:
            with factory.machine_pool.machine_slots(
                root, machine, folder.name, "accept", "normal", step="precheck", record=folder,
                done=done,
            ):  # fmt: skip
                since = factory._utc_now()
                cpus = factory.accept_share(machine)
                found, why = factory._accept_attempt(
                    root, folder, build, cfg, factory.run_records.PRECHECK_BY, cpus
                )'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    p='tests/test_land_checks.py'
    s=open(p).read()
    a='''    assert "stopped here" in factory._accept_attempt(tmp_path, folder, "f0f0")[1]'''
    b='''    cfg = {"evidence": factory.run_records.evidence_table({})[0]}
        assert "stopped here" in factory._accept_attempt(tmp_path, folder, "f0f0", cfg)[1]'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -rn "evidence_redact" plugins/ scripts/ tests/ | head; uv run --group dev pytest -q tests/test_land_checks.py tests/test_record_redaction.py -n 4 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:361:    # as `run_records.REDACTED` (`evidence_redact()`). Unset, only the credential shapes are.
    plugins/factory/scripts/factory.py:1358:def evidence_redact(root: Path) -> tuple[re.Pattern, ...]:
    plugins/factory/scripts/factory.py:7442:    """`text` with each match of the base branch's `[evidence] redact` (`evidence_redact()`)
    plugins/factory/scripts/factory.py:7448:    for shape in evidence_redact(root):
    plugins/factory/scripts/factory.py:7463:    hosted = evidence_redact(root) if root is not None else ()
    plugins/factory/scripts/factory.py:7529:    changed, problems, shapes = [], [], evidence_redact(root)
    plugins/factory/scripts/landing.py:4738:    block = factory.run_records.cleaned_block(said, factory.evidence_redact(tree))
    plugins/factory/scripts/evidence.py:28:carry into that check. The writer is given the list by `factory.evidence_redact()`, its one
    plugins/factory/scripts/evidence.py:74:`evidence_redact()` and its binding of `run_records` alone, so each stays one implementation
    plugins/factory/scripts/evidence.py:134:    `run_records.redacted()` with the host's `shapes` (`factory.evidence_redact()`, 354), the one
    .................                                                        [100%]
    161 passed in 39.43s

### Call 140

Command:
    uv run --group dev pytest -q tests/test_land_checks.py -k "redacts_by_the_config" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
            found = {"passed": True, "checks": [
                {"name": "It runs", "exit": 0, "passed": True, "output": "saw widget-42 here\n"}]}
    E       AssertionError: the base branch's factory.toml was read again

### Call 141

Command:
    grep -n "nothing committed\|patch round\|stopped landing\|landing stopped\|seed draft\|seed group\|Landing stopped" docs/REFERENCE.md | head -30
Exit: 0
Stages: 0 0
Output:
    2025:so too, and `landing stopped at begin: <why>: <the way on>` for one a train's begin left out;
    2039:being written, by hand or in the factory's rounds), **Ready** (built and checked, nothing committed:
    2056:landing's, which a patch round leaves in place and which then says to wait. The row is a state
    2059:a stopped landing (`Landing stopped at gate · fix it, then land again`, or, while a patch round runs
    2060:on it, `Landing stopped at gate · patch round 1 is fixing it, wait`), an open escalation
    2068:built, and none on a stopped landing or a change built by hand. `board.py` decides the row once a
    2072:won't read, a stop's, a stopped landing's), each in the record's words, a long command cut to its
    2145:Each patch round adds a `P<k>` row between them, its cells build, gate, `reviews <n>` (`no
    2168:resolving, stacking or waiting, gate, slow gate or patching (a patch round the train opened on
    2181:(`landing stopped at <step>`), its reasons in the drawer's Yours section, and names the way
    2188:place, and the train opens a patch round on it (`build/patch-<k>.ask.md`, `OPENED-BY: train`): its
    2203:landing, as a running patch round is), goes back to `/sdlc-factory:build NNN`, whose patch round
    2220:no seed draft and no change holds, whether open or shipped and not yet closed, a seed waiting on
    2226:left to start and points to `In progress`); `In progress`, each seed a seed draft or a change
    2234:with `waits on` the seeds it waits on, and a seed a change or a seed draft holds says `held by`
    2236:takes a theme as one change follows its seeds, but under `In progress`. A seed group `/sdlc-factory:build <register id>` is drafting before
    3416:a patch round's gate attempts (`build/patch-<k>.gate.md`), and `build` over the slow gate's, the
    3509:and a `patch` one the train's patch rounds stopping for the person), `stops`,
    3512:(`build/land-<n>.ask.md`, which a landing from before the patch round wrote; the landing no longer
    4152:factory agent or a landing from before the patch round fixed counts none there; `Sdlc-Spec` measures that from git. Exploration

### Call 142

Command:
    sed -n 1900,1915p docs/REFERENCE.md; echo ----; sed -n 2030,2075p docs/REFERENCE.md; echo ----; sed -n 2215,2250p docs/REFERENCE.md
Exit: 0
Output:
    its own tint), then its id, an `unranked` tag on a seed no one has ranked (one `status` puts under
    *Needs a decision* with no `Priority:` line), its cost, priority, age, `Issue:` and `After:` lines
    and the command that starts it with a copy button; a seed waiting on another sits in its theme
    with `waits on` the seeds it waits on, and a seed a change or a seed draft holds says `held by`
    what holds it, both with nothing to copy. The one recommended is marked, and the command that
    takes a theme as one change follows its seeds, but under `In progress`. A seed group `/sdlc-factory:build <register id>` is drafting before
    any change exists (its folder under `.sdlc/reports/seeds/`) is a card of its own in Designing, by
    its ids and title, saying whether it is drafting its intent, its spec-writer is running (and for
    how long, until the agent's 3-hour timeout), its draft waits for your yes, or a Tier 2 has no
    spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card
    takes its place, or `seed --discard` removes the folder. A change whose `depends_on:` names an
    open change (one in `/sdlc:status`'s open or Landing lists, not dropped) carries `waits on 288,
    290` on its `/sdlc:status` line and its card. A change `/sdlc-factory:build` held until those land
    (its `runs/held.md`, at `plan` or `design`) stays in Planned or Designing, never Needs you. Its
    next step, on hover over its Waiting on others row and as `/sdlc:status`'s `→` line, is `waits on 288, 290 to land, then
    /sdlc-factory:build NNN` while any is open, and `/sdlc-factory:build NNN` once none is. A hold
    whose yes approved the run (its record's `APPROVES:` line, not yet released) reads `waits on 288,
    290 to land, then builds on its approved run`, and then `/sdlc-factory:build NNN starts its
    approved run, with no question`. A
    click on a card opens its drawer, headed by the change's number with two plain pills, `factory`

### Call 143

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    reps = [
    ('''(*Landing through a pull request*). While a patch round runs on a
    put-back change, its line is the wait instead, `→ the factory is patching it, in patch round <k>:
    wait for it, or /sdlc-factory:build NNN if its session ended`, with no mark to rebase, and names
    the landing again once the round is done or stopped. The board's next step says the same, and
    waits for a patch round at `test` too.''',
    '''(*Landing through a pull request*). While a patch round runs on a
    put-back change, its line is the wait instead, `→ the factory is patching it, in patch round <k>:
    wait for it, or /sdlc-factory:build NNN if its session ended`, with no mark to rebase, under
    Building, unless its landing is under way, when it stays under Landing; once the round is done it
    is under Ready, naming the landing again, and once it stopped under Needs you, naming the round
    and why. The board's next step says the same, and waits for a patch round at `test` too.'''),
    ('''being written, by hand or in the factory's rounds), **Ready** (built and checked, nothing committed:
    a factory change the approver called READY or whose escalation is answered, or a change built by
    hand whose review is written or whose gate is green), **Landing**''',
    '''being written, by hand or in the factory's rounds, or a patch round opened since a stopped landing
    or since a train put the change back), **Ready** (built and checked, waiting for its landing: a
    factory change the approver called READY or whose escalation is answered, one whose patch round
    opened since a stopped or put-back landing is done, or a change built by hand whose review is
    written or whose gate is green), **Landing**'''),
    ('''a landing that stopped, before its commit or after, and a written spec waiting on its approval.''',
    '''a landing that stopped, before its commit or after, until a patch round opened since it answers it
    (a stop counts the rounds before it, on its record's `PATCH-ROUNDS:` line, so a round numbered
    above that came after it; one from before that line stays under Needs you), a patch round that
    stopped since, named with why, and a written spec waiting on its approval. A landing in flight is
    under Landing whatever its patch rounds say, a train's own round on it included.'''),
    ('''under its title, and no card shows one while the factory or a session works on it, but a stopped
    landing's, which a patch round leaves in place and which then says to wait. The row is a state''',
    '''under its title, and no card shows one while the factory or a session works on it. A stopped
    landing's row lasts only until a patch round opened after it: while that round runs the card is
    under Building, with no row. The row is a state'''),
    ('''a stopped landing (`Landing stopped at gate · fix it, then land again`, or, while a patch round runs
    on it, `Landing stopped at gate · patch round 1 is fixing it, wait`), an open escalation''',
    '''a stopped landing (`Landing stopped at gate · fix it, then land again`, or, while a patch round it
    can't be told came after runs on it, `Landing stopped at gate · patch round 1 is fixing it,
    wait`), a patch round done since a stopped or put-back landing (`Fixed in patch round 1 · land
    it`, its next step `/sdlc-factory:land NNN`), an open escalation'''),
    ('''spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card
    takes its place, or `seed --discard` removes the folder.''',
    '''spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card
    takes its place, or `seed --discard` removes the folder. A seed of the group that has left the
    register, retired or dropped, or that an open change takes, is gone from it: the card names each
    (`<id> left the register`, `<id> taken by <change>`), the group no longer holds it, and once its
    lead has gone the draft holds no seed at all, so the rest are each free to build. A draft whose
    seeds have all gone shows no card, though its folder stays until `seed --discard`; and when the
    register can't be read, every draft's card stays.'''),
    ]
    for a,b in reps:
        assert s.count(a)==1, a[:60]; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -n "put-back\|put back\|Landing" skills/status/SKILL.md | head -20
Exit: 0
Stages: 0 0
Output:
    62:`■ Building`, `■ Ready` and `■ Landing`, each with its count, an empty one alone. They are the
    63:board's columns by the same rule, so a change is under the heading its card is in. `Landing` holds
    65:/sdlc-factory:land NNN` for one a stopped train put back, and what it waits on, its step and its URL
    66:for one with a pull request), and a factory landing in flight. While a patch round runs on a put-back
    71:its changes in order (landed, put back, or at its landing step), then whether its loop is running
    245:2. Landing. A stopped or waiting deploy (a `⧗` line under `■ Needs you`) first, by what its line says
    247:   `Landing`: `/sdlc:close NNN` lands it; a `→ /sdlc-factory:land NNN` line, a change a stopped train
    248:   put back, lands through the factory. Never a line that says to wait for a patch round. One that

### Call 144

Command:
    sed -n 60,72p skills/status/SKILL.md; sed -n 243,252p skills/status/SKILL.md
Exit: 0
Output:
    board's columns by the same rule, so a change is under the heading its card is in. `Landing` holds
    the shipped or dropped changes waiting on close, each a `→ /sdlc:close NNN` line (`→
    /sdlc-factory:land NNN` for one a stopped train put back, and what it waits on, its step and its URL
    for one with a pull request), and a factory landing in flight. While a patch round runs on a put-back
    change, its line is a wait instead, `→ the factory is patching it, in patch round <k>: wait for it
    …`: say it as the wait it is, never as a landing to run.

    **`■ Train`, when it shows, comes after the board's states**: the landing train under way, each of
    its changes in order (landed, put back, or at its landing step), then whether its loop is running
    or, with none, the command that takes it on.

    1. Anything `vet --strict` flags as broken — fix the pipeline before extending it.
    2. Landing. A stopped or waiting deploy (a `⧗` line under `■ Needs you`) first, by what its line says
       to do: close refuses every other change while one is open. Then a `→ /sdlc:close NNN` line under
       `Landing`: `/sdlc:close NNN` lands it; a `→ /sdlc-factory:land NNN` line, a change a stopped train
       put back, lands through the factory. Never a line that says to wait for a patch round. One that
       waits on a pull request says what GitHub says of it and names its step in its line: give that step,
       the person's. One whose step is `/sdlc:close NNN once it has merged` is a wait on GitHub, and goes
       after every other pick's step. `(GitHub couldn't be read: …)` or `(not read yet)` after a line
       means it is what close last saw: say so.

### Call 145

Command:
    python3 - <<'EOF'
    p='skills/status/SKILL.md'
    s=open(p).read()
    a='''for one with a pull request), and a factory landing in flight. While a patch round runs on a put-back
    change, its line is a wait instead, `→ the factory is patching it, in patch round <k>: wait for it
    …`: say it as the wait it is, never as a landing to run.'''
    b='''for one with a pull request), and a factory landing in flight. A put-back change with a patch round
    running is under Building unless its landing is under way, its line a wait, `→ the factory is
    patching it, in patch round <k>: wait for it …`: say it as the wait it is, never as a landing to
    run. Once that round is done the change is under Ready, its `→ /sdlc-factory:land NNN` the landing
    left to run.'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''   put back, lands through the factory. Never a line that says to wait for a patch round. One that'''
    b='''   put back, lands through the factory, under `Landing` or, with its patch round done, under
       `Ready`. Never a line that says to wait for a patch round. One that'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -n "land-step.md" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    1634:  runs/land-step.md             the step a landing is at, written by each landing command as it
    2347:`patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    2536:  one's step read from its `runs/land-step.md` (`train_of()`, 524), and each change the train

### Call 146

Command:
    sed -n 1628,1648p plugins/factory/README.md; sed -n 2344,2352p plugins/factory/README.md
Exit: 0
Output:
                                    what the board's typical landing times read
      runs/unrecorded               <reply>: <why> for each reply whose session's evidence record
                                    couldn't be written, its stop; read only while the records
                                    ledger vouches for it, and one it doesn't is a stop for every
                                    reply
      runs/never-ran.jsonl          one JSON line for each citation a mend's stop refused as never
                                    ran, in a change built before 642, when citations were judged:
                                    no longer written, never vouched, and read only by the
                                    retrospective, so it decides nothing
      runs/mended                   the mends and reasks agent filed, <role> <round> for a build's
                                    and <role> land-<n> for a landing's: one of each a role a round
    `agent --task marshal`, the loop's step `marshal`), each change's landing (`land`,
    `land --patched`, `resolve --onto`, `land-verdicts`), a patch round (`patch`, `gate --patch`,
    `patch-verdicts`, and `agent`'s `patch`, `patch-fix`, `patch-review`, `patch-arbitrate` and
    `patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    landing track (`land-verdicts --record` adds a stop and why, a plain line over the tool's words),
    its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,
    each recording its step before the commit; the loop runs `accept` itself only as stacked and
    cleared, and the approver's judgement of changed checks, `agent --task land-checks`), and the same
    checks cleared before a change leaves its build (`precheck`, run only when every command is on the

### Call 147

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    a='''  runs/land-step.md             the step a landing is at, written by each landing command as it
                                    starts; a stop or an eject names the step it stopped after and
                                    why, for the board's landing track and status'''
    b='''  runs/land-step.md             the step a landing is at, written by each landing command as it
                                    starts; a stop or an eject names the step it stopped after, the
                                    patch rounds before it (PATCH-ROUNDS: <k>) and why, for the
                                    board's landing track and status: a round numbered above <k>
                                    answers the stop'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    echo done
Exit: 0
Output:
    done

### Call 148

Command:
    cd <path-to-clone> && git log --all -p -S"tr -s" --format="%h %s" -- '.sdlc/work/*/checks.md' 2>/dev/null | grep -E "^\+.*tr -s|^[0-9a-f]{9} " | head -10
Exit: 0
Stages: 0 0 0
Output:
    56fc54900 Close 650-holds-wait-only-on-code-they-use
    24c61be0a A factory build waits only on code it uses
    +  flat=$(tr -s '[:space:]' ' ' < "$f")
    +! tr -s '[:space:]' ' ' < plugins/factory/README.md \
    +  && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'KINDS:' \
    +  && ! tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md \
    67d8b7cad Close 642-evidence-informs-never-stops
    5104ffdfb The evidence check informs the reviewers and never stops a build
    +  t=$(tr -s '[:space:]' ' ' < "$f")
    +  tr -s '[:space:]' ' ' < "$f" | grep -qF 'End it with `## Evidence`:** what you ran and what it showed, in prose' || { echo "$f"; exit 1; }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/846-cards-follow-the-work

### Call 149

Command:
    uv run --quiet --script scripts/sdlc.py checks 846 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('warnings')); print([(c['name'], c.get('refused') or c.get('read_only') or '') for c in d.get('checks',[])]); print({k:v for k,v in d.items() if k not in ('checks',)})" 2>&1 | head; for sec in 1 2; do :; done; sh -ec "$(awk '/^## The docs name/{f=1} f&&/^```sh/{g=1;next} g&&/^```/{exit} g' .sdlc/work/846-cards-follow-the-work/checks.md)" && echo docs-check-ok; sh -ec "$(awk '/^## The seed card/{f=1} f&&/^```sh/{g=1;next} g&&/^```/{exit} g' .sdlc/work/846-cards-follow-the-work/checks.md)" && echo page-check-ok
Exit: 0
Output:
    []
    [('The docs name the fixed landing and gone seeds', ''), ('The seed card names its gone seeds', '')]
    {'change': '846-cards-follow-the-work', 'path': 'checks.md', 'exists': True, 'problems': [], 'warnings': []}
    docs-check-ok
    page-check-ok

### Call 150

Command:
    git show HEAD:docs/REFERENCE.md | tr -s '[:space:]' ' ' | grep -qF 'built and checked, waiting for its landing'; echo "docs line on base: exit $?"; git show HEAD:scripts/board.html | grep -qF '(d.gone || []).map(goneLine)'; echo "page line on base: exit $?"
Exit: 0
Output:
    docs line on base: exit 1
    page line on base: exit 1

### Call 151

Command:
    git grep -n "in_progress\|not_started" -- docs README.md plugins/factory/README.md skills plugins/factory/skills | head; git grep -n "landing-stopped\|Approved · land it\|ready-by-hand" -- docs README.md plugins skills | head; git grep -n "LEFT-OUT\|AFTER: <\|TRAIN: k of n" -- docs README.md plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1811:those changes' numbers; beside it, `next_up.not_started` counts the open entries no seed draft
    docs/REFERENCE.md:1812:and no change holds, a waiting one included, and `next_up.in_progress` the rest, the numbers the
    docs/REFERENCE.md:2231:another included: `status --json`'s `next_up.not_started`, the number `/sdlc:status` prints on
    plugins/factory/README.md:1588:  build/round-<N>.left-out.md   LEFT-OUT: <reviewer>: <why> lines, the ui or ux review a build

### Call 152

Command:
    sed -n 1800,1816p docs/REFERENCE.md
Exit: 0
Output:
    count, a bare date, is not an entry. An `idea:`, `After:` or `Groups:` line names an
    entry by its id, written bare, or by its title, quoted, and titles are read for good, since the
    intents in history name seeds by them; `vet` reports an id used twice. Two optional forms in
    `.sdlc/work/inbox.md` feed it: `[bug]` in place of `[idea]` marks something already broken, and an
    `After: <id>, <id>` line in a seed's body makes it wait while any seed it names is still in the
    register and not being built (a change at `stage: dropped` builds nothing). Once every seed it
    names is taken by an open change, it can be opened, by `/sdlc-factory:build <id>` or
    `/sdlc:intent <id>`, with those changes' numbers on its `depends_on:`, and the factory offers to
    hold it until they land. `status --json` gives each idea's and bug's standing as `next_up.seeds`,
    by id: its `state` (`ready`, `waiting` or `building`), the `change` taking it, each `After:` seed
    with its `id`, `title`, whether it is still `open` and the `change` taking it, and `depends_on`,
    those changes' numbers; beside it, `next_up.not_started` counts the open entries no seed draft
    and no change holds, a waiting one included, and `next_up.in_progress` the rest, the numbers the
    board's Seeds button and `status`'s `Not started` line show. An idea or a bug may also carry a
    `Theme:` line, as every nit does, a `Priority: high|med|low` line (`vet` reports any other word,
    and a `Priority:` on a nit, whose `Cost:` and `Value:` rank it), and an `Origin: host` line when it was found using the
    plugin in another repo, never naming which; `/sdlc:intent` proposes it as the change's `origin:`.

### Call 153

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    a='''and no change holds, a waiting one included, and `next_up.in_progress` the rest, the numbers the
    board's Seeds button and `status`'s `Not started` line show. An idea'''
    b='''and no change holds, a waiting one included, and `next_up.in_progress` the rest, the numbers the
    board's Seeds button and `status`'s `Not started` line show; and `next_up.drafts` gives each live
    seed draft by its lead, the ids it still `holds` and each `gone` one with the change that took it,
    or null for one that left the register, which the factory's seed path reads. An idea'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    git grep -n "seed_drafts\|\"gone\"\|holds" -- docs/FEATURES.md docs/PROCESS.md docs/CONTRIBUTING.md | head -5; uv run --group dev pytest -q tests/test_feature_map.py tests/test_defaults.py tests/test_skills.py tests/test_modules.py tests/test_nothing_local.py -n 4 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    docs/CONTRIBUTING.md:43:the clone holds it: `/sdlc:close` fast-forwards it for a direct landing, or pulls it once the pull
    docs/CONTRIBUTING.md:142:whichever file holds the test; `uv run --group dev pytest -q -m real_processes` runs that set
    docs/CONTRIBUTING.md:201:names (`SDLC_RED_GATE`, `SDLC_RED_ATTEMPT`), and when its tail holds pytest's `N failed` with no
    docs/CONTRIBUTING.md:321:While the remote runs, the factory's gate holds one agent slot of the machine's pool, not a
    docs/CONTRIBUTING.md:352:machine; a Linux `/tmp` on tmpfs holds the suite's files in RAM; on Windows Defender scans each
    tests/test_modules.py:2865: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_no_record_reader_is_defined_twice - Assert...
    1 failed, 1182 passed in 7.89s

### Call 154

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "no_record_reader_is_defined_twice" 2>&1 | grep -E "^E  " | head; grep -n "def test_no_record_reader_is_defined_twice" -B5 -A30 tests/test_modules.py | head -60
Exit: 0
Stages: 0 0
Output:
    2866-    gone = sorted(set(KEPT_APART) - twice)
    2867-    assert not gone, f"KEPT_APART lists a pair one side no longer defines: {gone}"
    2868-    ours = _definitions(records)
    2869-    same = sorted(
    2870-        (script, name)
    2871-        for script, name in KEPT_APART
    2872-        if _bare(ours[name]) == _bare(_definitions(scripts[script])[name])
    2873-    )
    2874-    assert not same, f"these kept pairs are one definition now: move them: {same}"
    2875-
    2876-
    2877-def _reads_through(source: str | ast.Module) -> dict[str, set[str]]:
    2878-    """The names `source`, a planted text or a file's tree, reads through a binding:
    2879-    `run_records`' (as `run_records.<name>`, `sdlc.run_records.<name>` or
    2880-    `factory.run_records.<name>`) and `factory`'s (`factory.<name>`)."""
    2881-    found: dict[str, set[str]] = {"run_records": set(), "factory": set()}
    2882-    tree = ast.parse(source) if isinstance(source, str) else source
    2883-    for node in ast.walk(tree):
    2884-        if not isinstance(node, ast.Attribute) or node.attr.startswith("__"):
    2885-            continue

### Call 155

Command:
    grep -n "run_records.patch_amended\|^def patch_amended" scripts/*.py && python3 - <<'EOF'
    import re
    for p in ['scripts/run_records.py','scripts/board.py','scripts/sdlc.py']:
        s=open(p).read()
        n=s.count('run_records.patch_amended(') + s.count('def patch_amended(folder: Path, k: int')
        s=s.replace('sdlc.run_records.patch_amended(','sdlc.run_records.round_amended(')
        s=s.replace('run_records.patch_amended(','run_records.round_amended(')
        s=s.replace('def patch_amended(folder: Path, k: int','def round_amended(folder: Path, k: int')
        s=s.replace('(`run_records.patch_amended()`)','(`run_records.round_amended()`)')
        open(p,'w').write(s); print(p,n)
    EOF
    grep -n "round_amended\|patch_amended" scripts/*.py | grep -v '"patch_amended"\|patch_amended"\]\|rec.get("patch_amended")\|entry\["patch_amended"\]'
Exit: 0
Stages: 0 0
Output:
    scripts/board.py:833:    landing commit (`run_records.patch_amended()`), as `status` reads it; false for any other."""
    scripts/board.py:837:    return sdlc.run_records.patch_amended(folder, patch["round"], ledger)
    scripts/run_records.py:2058:def patch_amended(folder: Path, k: int, ledger: Path | None = None) -> bool:
    scripts/sdlc.py:19064:        amended = patch.get("state") == "done" and run_records.patch_amended(
    scripts/run_records.py 1
    scripts/board.py 2
    scripts/sdlc.py 1
    scripts/board.py:831:def _patch_amended(entry: dict, folder: Path, ledger: Path | None) -> bool:
    scripts/board.py:833:    landing commit (`run_records.round_amended()`), as `status` reads it; false for any other."""
    scripts/board.py:837:    return sdlc.run_records.round_amended(folder, patch["round"], ledger)
    scripts/run_records.py:2058:def round_amended(folder: Path, k: int, ledger: Path | None = None) -> bool:
    scripts/run_records.py:2060:    the change's landing commit, as `patch_round.py`'s `patch_amended()` reads it, less its check
    scripts/sdlc.py:9709:    `patch_amended`. None while a landing is in flight, whatever its rounds say: it is the
    scripts/sdlc.py:9714:    (`patch_amended` false). Else None. It reads nothing itself."""
    scripts/sdlc.py:19064:        amended = patch.get("state") == "done" and run_records.round_amended(

### Call 156

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_feature_map.py tests/test_board.py tests/test_status.py tests/test_patch_lifecycle.py -n 4 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 94%]
    ..........................................................               [100%]
    1042 passed, 96 skipped in 33.51s

### Call 157

Command:
    uv run --group dev ruff check . --output-format concise 2>&1 | tail -3; uv run --group dev ruff format --check . 2>&1 | tail -2; uv run --quiet --script scripts/sdlc.py vet --strict 2>&1 | head -3
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:13628:101: E501 Line too long (101 > 100)
    tests/test_factory_seed.py:2995:101: E501 Line too long (101 > 100)
    Found 5 errors.

    3 files would be reformatted, 562 files already formatted
    ■ Problems: 0
        none ✅

### Call 158

Command:
    uv run --group dev ruff check . --output-format concise 2>&1 | head -6; uv run --group dev ruff format --check . 2>&1 | head -4
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/factory.py:14141:101: E501 Line too long (156 > 100)
    scripts/run_records.py:5203:101: E501 Line too long (101 > 100)
    scripts/sdlc.py:13598:101: E501 Line too long (148 > 100)
    scripts/sdlc.py:13628:101: E501 Line too long (101 > 100)
    tests/test_factory_seed.py:2995:101: E501 Line too long (101 > 100)
    Found 5 errors.
    unformatted: File would be reformatted
         --> plugins/factory/scripts/factory.py:15161:20
          |
    15160 |

### Call 159

Command:
    sed -n 14136,14145p plugins/factory/scripts/factory.py; sed -n 5203p scripts/run_records.py; sed -n 13590,13600p scripts/sdlc.py; sed -n 13626,13630p scripts/sdlc.py; sed -n 2993,2996p tests/test_factory_seed.py
Exit: 0
Output:
    def seed_drafts(home: Path, now: float, standing: dict[str, str | None] | None = None) -> list[dict]:
    ) -> str:
        """The command that starts a change from `rows` (Next up's seed rows, each with its `id`,
        `title` and `issues`), as one change: `/sdlc-factory:build <id…>` when the factory is enabled
        and build's seed path takes them, else `/sdlc:intent <id…>`. A group neither path can open
        names its fix instead: `/sdlc:setup` while `.sdlc/work/` is ignored, and the entry to fix
        while its `Issue:` line isn't `#N`. `drafts` is each seed draft folder's lead to its `holds`
        and `gone` (`run_records.seed_drafts()`, 846 R10): a seed another lead's draft holds names
        that draft, never a command, and a lone lead whose draft holds a group names build for the
        ids it holds, the one call `seed` takes again (306); an id that has gone is held by none. This is a copy of `factory.py`'s `cmd_seed()` refusals
        that hang on a seed alone and `_other_folders()`, pinned by `tests/test_factory_seed.py`;
        where it runs from, the main checkout on the base branch, is the person's to choose (284)."""
        (284), whether nothing can open at all, an ignored part of a change's folder included, since
        `new` refuses on either (335), and each live seed draft's lead to the ids it `holds` and those
        `gone` (306, 846 R11), by the register's `standing` its caller read (`run_records.seed_drafts()`:
        each open entry's id to the open change taking it, or None; with none, every draft holds its
        ids). Writes nothing; `next_up()` and `groom --group` word a group's command by it alike.


    # ---------------------------------------------------------------- 846: a draft whose seeds have gone

### Call 160

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py scripts/ tests/ 2>&1 | tail -1; uv run --group dev ruff check . --output-format concise 2>&1 | tail -2; uv run --group dev ruff format --check . 2>&1 | tail -1; git diff --stat
Exit: 0
Output:
    565 files already formatted
     docs/REFERENCE.md                     |  43 +++++---
     plugins/factory/README.md             |   6 +-
     plugins/factory/scripts/factory.py    |  88 +++++++++------
     plugins/factory/scripts/landing.py    |   5 +-
     scripts/board.html                    |  12 ++-
     scripts/board.py                      |  60 ++++++++---
     scripts/run_records.py                |  45 +++++++-
     scripts/sdlc.py                       | 138 +++++++++++++++++-------
     skills/status/SKILL.md                |  11 +-
     tests/fixtures/board/changes/inbox.md |   5 +
     tests/test_board.py                   | 198 ++++++++++++++++++++++++++++++----
     tests/test_board_browser.py           |   5 +-
     tests/test_factory_seed.py            | 125 +++++++++++++++++++++
     tests/test_land.py                    |  54 +++++++++-
     tests/test_land_checks.py             |  36 ++++++-
     tests/test_patch_lifecycle.py         |  31 ++++++
     tests/test_status.py                  |  83 ++++++++++++++
     17 files changed, 813 insertions(+), 132 deletions(-)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 161

Command:
    sed -n 13624,13634p scripts/sdlc.py; uv run --group dev ruff check . --output-format concise 2>&1 | tail -1; uv run --group dev ruff format --check . 2>&1 | tail -1; git diff plugins/factory/scripts/factory.py | grep -A12 "_other_folders(" | head -20
Exit: 0
Stages: 0 0 0
Output:
    -def _other_folders(main: Path, lead: str, ids: list[str]) -> list[str]:
    +def _other_folders(main: Path, lead: str, ids: list[str], drafts: dict | None = None) -> list[str]:
         """Why another seed folder stands in the group's way: one whose `entry.md` names one of
    -    `ids`, or the lead's own holding a different group."""
    +    `ids`, or the lead's own holding a different group. With `drafts` (`_seed_items()`'s, 846
    +    R12), what a folder holds is its `holds` there, so an id that has left the register or that an
    +    open change takes counts for none, and a folder whose lead has gone stands in nobody's way;
    +    with none, an older `sdlc`'s, and for a folder `open-seed` opened, which is no draft, every id
    +    its `entry.md` names."""
         found = []
         seeds = main / run_records.SEEDS
         for folder in sorted(seeds.iterdir()) if seeds.is_dir() else []:
             held = seed_ids(folder) if folder.is_dir() else None
             if held is None:
    --
    -        out["refusals"] += _other_folders(main, ident, ids)
    +        out["refusals"] += _other_folders(main, ident, ids, drafts)
         # 584 R14: a spike open on one of them would append to notes this folder has already taken.
         out["refusals"] += [
             f"{i} has a spike open: finish it with /sdlc-factory:spike {i} first"

### Call 162

Command:
    uv run --group dev ruff check . --output-format concise 2>&1 | tail -1; uv run --group dev ruff format --check . 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    565 files already formatted

### Call 163

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 846 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 35.434 tests/test_land.py
    remote-gate-time 95.072 tests/test_land_base.py
    remote-gate-time 5.829 tests/test_preflight.py
    remote-gate-time 8.188 tests/test_prompt_paths.py
    remote-gate-time 20.499 tests/test_proposal_lifecycle.py
    remote-gate-time 4.305 tests/test_push.py
    remote-gate-time 71.677 tests/test_record_pull_request.py
    remote-gate-time 6.212 tests/test_registry.py
    remote-gate-time 11.668 tests/test_release.py
    remote-gate-time 7.935 tests/test_release_lifecycle.py
    remote-gate-time 6.086 tests/test_static_gate.py
    remote-gate-time 5.088 tests/test_suite_shape.py
    remote-gate-time 1.878 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_next_up.py::test_next_up_is_empty_without_registers - AssertionError: assert {'items': [],...mes': [], ...} == {'items': [],...mes': [], ...}
    FAILED tests/test_next_up.py::test_status_json_carries_each_seeds_standing - AssertionError: assert {'drafts', 'i...artable', ...} == {'in_progress...', 'warnings'}
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: sdlc.land_fix reads the state: list it
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    Remote gate red (red at gate (4): pytest, gate (3): pytest, gate (1): pytest): run 53224585006

### Call 164

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py -k "fixture_it_never_uses" 2>&1 | grep -E "^E  " | head -5; grep -n "def test_next_up_is_empty_without_registers" -A25 tests/test_next_up.py | grep -n "in_progress\|startable" ; grep -n "def test_status_json_carries_each_seeds_standing" -A30 tests/test_next_up.py | grep "in_progress"; grep -n "sdlc.needs_of\|sdlc.column\|sdlc.patching_step" tests/test_stage_lifecycle.py | head
Exit: 0
Stages: 0 0
Output:
    E       AssertionError: drop the argument:
    E         test_land_checks.py: test_an_accept_attempt_redacts_by_the_config_its_caller_holds: capsys
    E         test_patch_lifecycle.py: test_no_round_answers_a_stop_while_a_landing_is_in_flight: capsys
    E       assert ['test_land_c...ight: capsys'] == []
    E
    5:139-        "building": [], "all": [], "seeds": {}, "startable": 0, "not_started": 0,
    6:140-        "in_progress": 0,
    1176-    assert set(data) == {"items", "warnings", "seeds", "startable", "not_started", "in_progress"}
    687:    "sdlc.column": (_of(lambda rec: tuple(
    688:        sdlc.column(rec | {"mode": mode, "decision": said})
    695:    "sdlc.needs_of": (_of(sdlc.needs_of), _cells(
    713:    "sdlc.patching_step": (_patched(sdlc.patching_step), PATCHED),

### Call 165

Command:
    sed -n 600,800p tests/test_stage_lifecycle.py
Exit: 0
Output:
    @pytest.mark.parametrize("state", STATES)
    def test_every_reader_says_what_its_cell_does(tmp_path, capsys, made, state) -> None:
        """R17: each reader, asked of a change in `state`, says its cell."""

        def answer(ask: Callable):
            root = lifecycles.copy_repo(made[1], tmp_path / str(len(list(tmp_path.iterdir()))))
            _put(root, state)
            return ask(root, state, capsys)

        wrong = lifecycles.wrong_cells(READERS, state, answer)
        assert not wrong, "\n".join(wrong)


    # The guarded functions the cells above don't hold: every stage of each is run, with what its step
    # does in it, by the test named.
    RUN_IN_EVERY_STAGE = {
        "factory._start_out": "R18, as `start`", "patch_round.patch_offer": "R18, as `patch`",
        "sdlc.analyze": "R18, beside `artifact_gaps()`", "factory.cmd_stage": "R14, R15",
        "sdlc.cmd_ship": "R14, R16", "sdlc.cmd_drop": "R14",

### Call 166

Command:
    grep -n "^def _rec" -A20 tests/test_stage_lifecycle.py
Exit: 0
Output:
    523-    """A change's fields as `status` and the board read them, each signal that counts at some
    524-    stage standing, so an answer turns on `stage` alone."""
    525-    rec = {
    526-        "id": "008", "slug": "reopen-drafts", "change": NAME, "tier": 2, "stage": stage,
    527-        "mode": "factory", "problems": [], "decision": "ESCALATE", "spec_filled": True,
    528-        "pending": [{"id": "D1", "text": "Keep it?"}], "land_stop": {"after": "gate"},
    529-        "now": "2026-12-22T10:00:00Z", "patch": PATCH, "patch_rounds": [PATCH],
    530-    }  # fmt: skip
    531-    return rec | more
    532-
    533-
    534-def _run(root: Path) -> Path:
    535-    """008's folder with a factory run's records: a review round's reading, a landing's under way,
    536-    the approver's call, a drafted spec and what the run cost."""
    537-    folder = _tree(root) / WORK
    538-    records = {
    539-        "decision.md": "DECISION: READY\n", "runs/step.md": "STEP: review\nROUND: 1\n",
    540-        "runs/owed.md": f"NEXT: review\nOWED: wait\nBY: verdicts\nAT: {AT}\n",
    541-        "runs/land-step.md": "STEP: gate\n", "runs/spec-draft.md": "Drafted.\n",
    542-        "runs/costs.jsonl": json.dumps({"role": "approver", "started": AT, "ended": AT}) + "\n",

### Call 167

Command:
    grep -n "^PATCH = " tests/test_stage_lifecycle.py; python3 - <<'EOF'
    p='tests/test_stage_lifecycle.py'
    s=open(p).read()
    a='''    "sdlc.patching_step": (_patched(sdlc.patching_step), PATCHED),
        "sdlc.answered":'''
    b='''    "sdlc.patching_step": (_patched(sdlc.patching_step), PATCHED),
        # A patch round opened since a stopped landing answers it only at the landing's stages (846).
        "sdlc.land_fix": (_of(lambda rec: (sdlc.land_fix(rec) or {}).get("state"),
                              land_stop={"after": "gate", "patched": 0},
                              patch={"round": 1, "state": "done", "why": None}), _cells(
            ("done", "test shipped"), (None, "- plan spike design build ship dropped"),
        )),
        "sdlc.answered":'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)

    p='tests/test_next_up.py'
    s=open(p).read()
    a='''        "in_progress": 0,'''
    assert s.count(a)==1, s.count(a)
    s=s.replace(a,'''        "in_progress": 0, "drafts": {}, "standing": {},''')
    a='''    assert set(data) == {"items", "warnings", "seeds", "startable", "not_started", "in_progress"}'''
    b='''    assert set(data) == {
            "items", "warnings", "seeds", "startable", "not_started", "in_progress", "drafts",
        }  # fmt: skip'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)

    p='tests/test_patch_lifecycle.py'
    s=open(p).read()
    a='''def test_no_round_answers_a_stop_while_a_landing_is_in_flight(tmp_path, capsys, state) -> None:'''
    b='''def test_no_round_answers_a_stop_while_a_landing_is_in_flight(tmp_path, state) -> None:'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    p='tests/test_land_checks.py'
    s=open(p).read()
    a='''def test_an_accept_attempt_redacts_by_the_config_its_caller_holds(
        tmp_path, capsys, monkeypatch
    ) -> None:'''
    b='''def test_an_accept_attempt_redacts_by_the_config_its_caller_holds(tmp_path, monkeypatch) -> None:'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    sed -n 130,145p tests/test_next_up.py
Exit: 0
Output:
    519:PATCH = {"state": "running", "round": 1, "built": [], "gate": None, "reviews": [], "builds": []}
            "Share drafts": ["Reopen drafts"],
            "Sync drafts": ["Reopen drafts", "Share drafts"],
        }


    def test_next_up_is_empty_without_registers(tmp_path: Path, capsys, monkeypatch) -> None:
        root = _repo(tmp_path)
        assert _next(root) == {
            "items": [], "done_milestones": [], "warnings": [], "themes": [], "waiting": 0,
            "building": [], "all": [], "seeds": {}, "startable": 0, "not_started": 0,
            "in_progress": 0, "drafts": {}, "standing": {},
        }  # fmt: skip
        assert "Next up" not in _status(root, capsys, monkeypatch)


    def test_each_register_alone_is_enough(tmp_path: Path) -> None:

### Call 168

Command:
    uv run --group dev ruff format tests/ 2>&1 | tail -1; uv run --group dev ruff check . --output-format concise | tail -1; uv run --group dev pytest -q tests/test_next_up.py tests/test_stage_lifecycle.py tests/test_suite_shape.py tests/test_patch_lifecycle.py tests/test_land_checks.py -n 4 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    248 files left unchanged
    All checks passed!
    ........................................................................ [ 77%]
    ................................................................         [100%]
    280 passed in 29.15s

### Call 169

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 846 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 170

Command:
    ls .sdlc/work/846-cards-follow-the-work/build/; git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/board.html
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/fixtures/board/changes/inbox.md
     M tests/test_board.py
     M tests/test_board_browser.py
     M tests/test_factory_seed.py
     M tests/test_land.py
     M tests/test_land_checks.py
     M tests/test_next_up.py
     M tests/test_patch_lifecycle.py
     M tests/test_stage_lifecycle.py
     M tests/test_status.py
    ?? .sdlc/work/
    ?? tests/land_fix_cells.py

### Call 171

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 846 2>&1 | tail -4; echo "exit: $?"
Exit: 0
Output:
    846-cards-follow-the-work: this code already passed an earlier check (2027-01-02T01:00:00Z), which the round's snapshot takes as its gate; nothing ran
    exit: 0

## Run 2

Session: 00931b20-2951-48a0-9e76-1fb5d48c59f8
Task: fix

### Call 1

Command:
    python3 - <<'EOF'
    p='.sdlc/work/846-cards-follow-the-work/checks.md'
    s=open(p).read()
    start=s.index("```sh\ntr -s")
    end=s.index("```\n", start+5)+4
    def ph(words): return "[[:space:]]+".join(words.split())
    lines=[
     f"grep -qzE '{ph('built and checked, waiting for its landing')}' docs/REFERENCE.md",
     f"grep -czE '{ph('nothing committed')}' docs/REFERENCE.md | grep -qx 0",
     f"grep -qzE '{ph('lasts only until a patch round opened after it')}' docs/REFERENCE.md",
     f"grep -qzE '{ph('A landing in flight is under Landing whatever its patch rounds say')}' docs/REFERENCE.md",
     f"grep -qzE '{ph('`Fixed in patch round 1 · land it`')}' docs/REFERENCE.md",
     f"grep -qzE '{ph('`<id> left the register`, `<id> taken by <change>`')}' docs/REFERENCE.md",
     f"grep -qzE '{ph('A put-back change with a patch round running is under Building unless its landing is under way')}' skills/status/SKILL.md",
     "grep -qF 'PATCH-ROUNDS: <k>' plugins/factory/README.md",
    ]
    s=s[:start]+"```sh\n"+"\n".join(lines)+"\n```\n"+s[end:]
    s=s.replace("""R9's words are prose, which only an edit that takes them out could change; each file is read with
    its lines joined, so a rewrap never fails it.""","""R9's words are prose, which only an edit that takes them out could change; each phrase is matched
    across any whitespace, a line break included, so a rewrap never fails it.""")
    open(p,'w').write(s)
    EOF
    sed -n '/^## The docs name/,/^## The seed card/p' .sdlc/work/846-cards-follow-the-work/checks.md; uv run --quiet --script scripts/sdlc.py checks 846 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['warnings'], d['problems'], [c['name'] for c in d['checks']])"; sh -ec "$(awk '/^## The docs name/{f=1} f&&/^```sh/{g=1;next} g&&/^```/{exit} g' .sdlc/work/846-cards-follow-the-work/checks.md)" && echo docs-check-ok; git status --short docs skills plugins/factory/README.md
Exit: 0
Output:
    R9's words are prose, which only an edit that takes them out could change; each phrase is matched
    across any whitespace, a line break included, so a rewrap never fails it.

    ```sh
    grep -qzE 'built[[:space:]]+and[[:space:]]+checked,[[:space:]]+waiting[[:space:]]+for[[:space:]]+its[[:space:]]+landing' docs/REFERENCE.md
    grep -czE 'nothing[[:space:]]+committed' docs/REFERENCE.md | grep -qx 0
    grep -qzE 'lasts[[:space:]]+only[[:space:]]+until[[:space:]]+a[[:space:]]+patch[[:space:]]+round[[:space:]]+opened[[:space:]]+after[[:space:]]+it' docs/REFERENCE.md
    grep -qzE 'A[[:space:]]+landing[[:space:]]+in[[:space:]]+flight[[:space:]]+is[[:space:]]+under[[:space:]]+Landing[[:space:]]+whatever[[:space:]]+its[[:space:]]+patch[[:space:]]+rounds[[:space:]]+say' docs/REFERENCE.md
    grep -qzE '`Fixed[[:space:]]+in[[:space:]]+patch[[:space:]]+round[[:space:]]+1[[:space:]]+·[[:space:]]+land[[:space:]]+it`' docs/REFERENCE.md
    grep -qzE '`<id>[[:space:]]+left[[:space:]]+the[[:space:]]+register`,[[:space:]]+`<id>[[:space:]]+taken[[:space:]]+by[[:space:]]+<change>`' docs/REFERENCE.md
    grep -qzE 'A[[:space:]]+put-back[[:space:]]+change[[:space:]]+with[[:space:]]+a[[:space:]]+patch[[:space:]]+round[[:space:]]+running[[:space:]]+is[[:space:]]+under[[:space:]]+Building[[:space:]]+unless[[:space:]]+its[[:space:]]+landing[[:sp
    grep -qF 'PATCH-ROUNDS: <k>' plugins/factory/README.md
    ```

    ## The seed card names its gone seeds
    ["checks.md: ## The docs name the fixed landing and gone seeds: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"]
    docs-check-ok
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M skills/status/SKILL.md

### Call 2

Command:
    grep -n "line by line" scripts/*.py | head; 
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:2279:# A check grepping a phrase in a doc line by line fails on a rewrap, or, negated, can't fail
    scripts/sdlc.py:2282:    "greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't "
    scripts/sdlc.py:2294:    `.md` file line by line: the grep names the file or reads it by `<`, or reads a pipe some
    scripts/sdlc.py:2385:    doc line by line (`_greps_a_phrase()`), both said in one line, which never refuse.
    scripts/sdlc.py:13526:# under the first rule it meets. A fixed order a person can argue with line by line, never a

### Call 3

Command:
    sed -n 2275,2340p scripts/sdlc.py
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

### Call 4

Command:
    sed -n 2340,2380p scripts/sdlc.py
Exit: 0
Output:
                ended = True
            elif not ended and word.startswith("--regexp="):
                patterns.append(word.split("=", 1)[1])
            elif not ended and word in GREP_VALUE_OPTIONS:
                if word in {"-e", "--regexp"} and i + 1 < len(args):
                    patterns.append(args[i + 1])
                i += 1
            elif not ended and re.match(r"^-[A-Za-z]*e$", word) and len(word) > 2:
                patterns.append(args[i + 1] if i + 1 < len(args) else "")
                i += 1
            elif not ended and word.startswith("-") and word != "-":
                pass
            else:
                rest.append(word)
            i += 1
        if not patterns and rest:
            patterns, rest = [rest[0]], rest[1:]
        if not any(re.search(r"\S\s+\S", p) for p in patterns):
            return None
        return rest

### Call 5

Command:
    F=.sdlc/work/846-cards-follow-the-work/checks.md; uv run --quiet --script scripts/sdlc.py checks 846 | python3 -c "import json,sys; d=json.load(sys.stdin); print('warnings', d['warnings'], 'problems', d['problems'])"; for s in 'The docs name' 'The seed card'; do sh -ec "$(awk -v s="## $s" 'index($0,s)==1{f=1} f&&/^```sh/{g=1;next} g&&/^```/{exit} g' $F)" && echo "ok: $s"; done; git show HEAD:docs/REFERENCE.md | grep -qzE 'lasts[[:space:]]+only[[:space:]]+until[[:space:]]+a[[:space:]]+patch[[:space:]]+round' ; echo "base REFERENCE exit $?"; git show HEAD:plugins/factory/README.md | grep -qzE 'PATCH-ROUNDS:[[:space:]]+<k>'; echo "base README exit $?"; git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/board.html
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/fixtures/board/changes/inbox.md
     M tests/test_board.py
     M tests/test_board_browser.py
     M tests/test_factory_seed.py
     M tests/test_land.py
     M tests/test_land_checks.py
     M tests/test_next_up.py
     M tests/test_patch_lifecycle.py
     M tests/test_stage_lifecycle.py
     M tests/test_status.py
    ?? .sdlc/work/
    ?? tests/land_fix_cells.py

