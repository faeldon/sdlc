# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cfff2721-1968-4446-a908-b64616e229e8
Task: build

### Call 1

Command:
    ls -la .sdlc/work/484-landing-reuses-a-green-build-gate/ && cat .sdlc/work/484-landing-reuses-a-green-build-gate/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    depends_on:
    serves: [O5]
    origin: self
    ---

    # 484 — A landing reuses a change's green build gate when the base moved by the register alone

    ## Problem

    Every landing runs the base branch's `[commands] check` once at the train's tip (`gate <NNN>
    --land`, the `gate` step of `RUN_STEPS` in `plugins/factory/scripts/landing.py`), even when the
    change's last build gate already passed on the same tree and the base has moved since only by
    register entries. A train of one pays the same gate as a train of five, so the person holds ready
    changes back to land them together: over the 124 changes closed from 2026-12-11 to 2026-12-20,
    46 waited for their train mates, a median 36 minutes each and up to 12% of all lead time. Landing
    each alone instead would have cost about 30% more gate time (about 124 landing gates against 85),
    and a landing gate takes the machine's slots ahead of every build (`queue_order()`), so 11% of the
    builds' slot waiting fell while one ran. Yet 40 of those 124 changes would have met a base that
    ...
    </persisted-output>

### Call 2

Command:
    cd .sdlc/work/484-landing-reuses-a-green-build-gate && cat intent.md plan.md && ls -R runs && cat runs/*.md 2>/dev/null | head -100
Exit: 0
Output:
       Check: tests in `tests/test_train.py` fail if:
       - with `land_rest` set and the digests equal, the gate runs `check`;
       - with `land_rest` unset or the digest different, it runs `land_rest`;
       - a red `land_rest` attempt lets the change close.
    5. **R5. Every other gate runs `check` as today.** That covers every gate the reading names that `reusable_gate()` doesn't settle. In a train of two or more, the tip's stack holds the earlier changes' code and folders, so its tree never mat

       Check: a test in `tests/test_train.py` fails if a train of two reuses the tip's own round gate at the tip, even though that gate passed on the tip's own tree. The existing train-of-one tests, built with no `Worktree:` lines, pass unchang
    6. **R6. The run says which gate was reused.**
       - The train reading that settles the tip by a reuse (R3), or finds its passing attempt was a `land_rest` run (R4), carries `gate_reused: {change, from, attempt, tree, ran}` once. `ran` is None, or the `land_rest` command.
       - `train --run` prints `train: gate reused from <from> on <change>` to stderr, and its exit JSON lists every one in `gates_reused`.
       - `runs/land-train.md` adds a `REUSED GATE: <from> attempt <i> tree <id12>` line, plus ` then <command>` for a `land_rest` run, after its `TIP GATE:` line. Its `GATE:` lines are unchanged, so core's `TRAIN_GATE_RE` reads them as before.

       Check: a test in `tests/test_train.py` fails if any of these is missing for a reuse, or present for a train gated by `check`.
    7. **R7. `land_rest` is a known key.** `[commands] land_rest` is in `sdlc.py`'s `CONFIG_KEYS["commands"]`, default None. The factory reads it only from the base branch (`_base_command()`), as it reads `round_check`.

       Check: a test in `tests/test_config_resolution.py` fails if a config naming `land_rest` gets an `unknown key` warning, or if the factory reads it from the change's checkout.
    8. **R8. This repo's own remainder.**
       - `./check.sh --rest` runs pytest alone, told `--rest`.
       - Under `--rest`, `tests/conftest.py` selects exactly the tests `round_gate.deselect()` leaves out for the same `SDLC_CHANGED`.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate && grep -n "R8" -A 200 .sdlc/work/484-landing-reuses-a-green-build-gate/spec.md | sed -n '1,260p'
Exit: 0
Output:
    214-- **A new `Sdlc-Gate` trailer, or a field on the `Close` commit.** `Sdlc-Landed` already belongs to the landing and is already read beside the landing figures. A new line means a new parser branch, and the `Close` commit is written by c
    215-- **Write `gate=` at `land`.** `land` runs before the gate, so the value isn't known yet.
    216-- **Count reuses from the gate records alone, with no trailer.** A change whose train's tip was another change has no gate record of its own to say `train`, and the intent asks for each landing's kind.
    217-- **The hand gate's `build/gate.md` as a source.** It records no tree.
    218-
    219-## Verification
    220-
    221-- `./check.sh`: ruff, the format check, the full suite and both `claude plugin validate --strict` runs, all green.
    222-- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_train.py tests/test_land.py -k "gate"`: the reuse, remainder, no-reuse, reporting and `gate=` tests pass (R2–R6, R9, R11).
    223:- `uv run --group dev pytest -q tests/test_factory_gate.py tests/test_round_gate.py tests/test_config_resolution.py tests/test_modules.py tests/test_hand_gate.py tests/test_metrics.py tests/test_retro.py`: R1, R7, R8, R10, R11's parsing
    224-- `SDLC_CHANGED=README.md ./check.sh --rest`: runs only the `tmp_path` tests of `test_train.py`, `test_land.py` and `test_retro.py`, and exits 0.
    225-- `SDLC_CHANGED=$'tests/test_train.py\ntests/test_land.py\ntests/test_retro.py' ./check.sh --rest`: runs no test and exits 0.
    226-- `./check.sh --bogus`: prints the usage line and exits 2.
    227-- `uv run --quiet --script scripts/sdlc.py config`: lists `commands.land_rest` as `./check.sh --rest`, with no `unknown key` warning.
    228-- `uv run --quiet --script scripts/sdlc.py retro --metrics`: the report's landing figures show the `gated` line. Every change in the current window reads `unknown`, since none carries `gate=` yet.
    229-- The `checks.md` section *The docs name the reused landing gate* passes under `accept` (R13).
    230-- The person's, after the change lands:
    231-  - Land the next factory change alone, on a base moved only by a filed seed. Its `build/land-<n>.gate.md` should show a `Scope: land_rest` attempt with `Reused:`. Its `runs/land-train.md` should show `REUSED GATE:`. `git log -1 --forma
    232-  - At the next retrospective, compare `gated`'s `reused` and `rest` counts, `saved_s`, `alone`, and the `ready_wait` split against this one's.
    233-

### Call 4

Command:
    wc -l plugins/factory/scripts/*.py scripts/*.py tests/test_train.py tests/test_land.py tests/test_factory_gate.py tests/test_round_gate.py tests/round_gate.py tests/conftest.py check.sh tests/test_retro.py tests/test_metrics.py; cat check.sh; cat .sdlc/config.toml; echo; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    # Function-level hotspots for the architecture pass: each top-level function in the scripts
    # `function-heat.py`'s `FILES` lists, with the commits since the last retrospective that rewrote
    # some of it and its size, read from the base branch. Then comment health for the Quality pillar,
    # Cost its guardrail: each script's comment density and the files outside 0.10-0.40, docstring
    # coverage of long and hot functions, the share of comments that narrate their line, and
    # comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its
    # JUnit report printed alone on stdout. The report goes to a temp file, so the tree stays clean for
    # `retro-commit`; pytest's own output goes to /dev/null, and `;` lets a red suite still print its
    # times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --dist worksteal --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]

    SDLC_CPUS=1

### Call 5

Command:
    cd plugins/factory/scripts && grep -n "^def \(_gate_step\|worktree_tree\|read_gate_file\|_run_check\|_round_command\|_patch_command\|_base_command\|_changed_with_fork\|vouched\|_vouch\|build_hash\|_landing_hashes\|_git_forget\|cmd_gate\|_read_gates\|_write_attempt\|gate_attempt\|_append_attempt\|_git_z\|_git_call\|_git_run\)\|^SCOPE_RE\|^ROUND_ENV\|^ATTEMPT\|^GATE_" factory.py; grep -n "^def \(_train_gate\|_reusable_build\|_reuse_build\|_reused_attempts\|_train_build\|_run_steps\|register_only\|train_record\|_relanded_by_person\|_amend_record\|_train_took_part\|build_due\|_read_gates\|land_question\|_question\)\|^BEHIND_SAID\|^RUN_STEPS" landing.py
Exit: 0
Output:
    8060:ATTEMPTS_RE = re.compile(r"^ATTEMPTS: (\d+)\s*$")
    8165:def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = False) -> int:
    8325:def cmd_gate(
    9150:def worktree_tree(root: Path) -> str | None:
    992:BEHIND_SAID = (
    1529:def land_question(
    2786:def _amend_record(root: Path, folder: Path, also: list[str] = ()) -> str | None:
    3165:def _relanded_by_person(root: Path, folder: Path) -> str | None:
    3443:def register_only(root: Path, old: str, new: str, live: list[dict]) -> bool:
    3464:def _train_took_part(root: Path, state: dict, name: str) -> list[dict]:
    3471:def train_record(state: dict, name: str, gates: list[dict]) -> str:
    3982:def _train_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
    4030:def build_due(tree: Path, base: str) -> bool:
    4051:def _train_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
    4115:def _reusable_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
    4167:def _reused_attempts(path: Path) -> set[int]:
    4178:def _reuse_build(tree: Path, name: str, stacked: str, found: dict) -> str | None:
    4243:def _read_gates(main: Path, state: dict, trees: dict[str, Path]) -> list[str]:
    4451:RUN_STEPS = {
    4777:def _run_steps(main: Path) -> int:

### Call 6

Command:
    sed -n 440,480p factory.py && sed -n 1700,1800p factory.py && sed -n 5300,5520p factory.py
Exit: 0
Output:
    def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
        """`vouched()` for a record's `text` read from anywhere, a commit included: a ledger line
        names change `folder`, `record` (its POSIX path from the folder) and `text`'s hash."""
        where = _slot_dir(root)
        if where is None:
            return False
        try:
            want = json.loads(_ledger_line(folder.name, record, text))
            lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError, ValueError):
            return False
        for line in lines:
            try:
                if json.loads(line) == want:
                    return True
            except ValueError:
                continue
        return False

### Call 7

Command:
    sed -n 8018,8420p factory.py
Exit: 0
Output:
            return emit({"refusals": [f"a factory step sets one of {', '.join(STAGES)}"]}, 1)
        intent = folder / "intent.md"
        text, unplaced = set_stage(intent.read_text(encoding="utf-8"), stage, date.today().isoformat())
        if unplaced:
            return emit({"refusals": [f"intent.md has no {', '.join(unplaced)} line"]}, 1)
        intent.write_text(text, encoding="utf-8", newline="\n")
        out = {"change": folder.name, "stage": stage}
        if stage == "test":
            out["cost"] = run_cost(folder)
        return emit(out)


    @command(
        "stage",
        "set the intent's stage: line, in place",
        arg("id"),
        arg("stage"),
    )
    def cli_stage(root: Path, args) -> int:
        return cmd_stage(root, args.id, args.stage)

### Call 8

Command:
    sed -n 9140,9200p factory.py && grep -n "def landed_build\|def land_round\|def _record_land\|def patch_path\|def patch_state\|def _unvouched_refusal\|def _slot_dir\|def _git(\|def _git_run\|def work_rel\|^INBOX" factory.py
Exit: 0
Output:
        return now, sorted(p for p in names if not p.startswith(work))


    def patch_build_id(root: Path, base_tree: str) -> str | None:
        """A patch round's build as its gate judges it (R12): a hash of its diff from `base_tree`
        outside the change folders, so its own records never make it a new build."""
        now = worktree_tree(root)
        if now is None:
            return None
        raw = _git(
    833:def _git(root: Path, *args: str) -> str | None:
    1557:def work_rel(root: Path) -> str:
    4214:def patch_path(folder: Path, k: int, record: str) -> Path:
    4263:def patch_state(root: Path, folder: Path) -> dict | None:
    4890:def _record_land(
    5802:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    6007:def landed_build(root: Path) -> str:
    6333:def _slot_dir(root: Path) -> Path | None:
    13132:def land_round(folder: Path) -> int:
    13287:INBOX = Path(".sdlc") / "work" / "inbox.md"

### Call 9

Command:
    sed -n 3430,3560p landing.py && sed -n 3960,4460p landing.py
Exit: 0
Output:
        if not _is_ancestor(root, old, new):
            return False
        moved = _z_listing(root, "diff", "--name-only", "--no-renames", "-z", old, new)
        if moved is None or any(p != register for p in moved):
            return False
        for mine in live:
            if mine.get("on") and mine.get("stacked"):
                own = _z_listing(root, "diff", "--name-only", "-z", mine["on"], mine["stacked"],
                                 "--", register)  # fmt: skip
                if own != []:
                    return False
        return True


    def _train_took_part(root: Path, state: dict, name: str) -> list[dict]:
        """The train's gates change `name` took part in: those whose gated commit has its stacked
        commit as an ancestor, itself included."""
        stacked = state["changes"][name].get("stacked")
    ...
    </persisted-output>

### Call 10

Command:
    sed -n 4777,4900p landing.py; grep -n "reused\|builds_reused\|gates_reused" landing.py | head -40
Exit: 0
Output:
    # A train's resolution of a stack conflict (289 R4): `land-<n>`, then one line for each conflicted
    # path, `<stage-2 id> <stage-3 id> <resolved blob id> <path>` (`-` for a side or a result that
    # isn't there), the ids first so a path with a space reads. Vouched by the records ledger, kept in
    3887:    if reused := state.pop("reused", None):
    3888:        out["reused"] = reused  # said once, in the reading that reused it (427)
    4055:    change stacked under it, as a gate's PASS does, or an earlier landing's green build is reused
    4056:    for it (`_reusable_build()`, 427), noted in the state's `reused` for the reading; `build` at
    4080:        state["reused"] = {"change": tip, "from": f"land-{found['round']}",
    4090:# A reused build's attempt says where it came from on this line (427).
    4144:        reused = _reused_attempts(path)
    4148:            if attempt["verdict"] != "PASS" or i in reused or attempt["command"] != command:
    4167:def _reused_attempts(path: Path) -> set[int]:
    4168:    """The attempts of build record `path`, by number from 1, that reused another's (427)."""
    4179:    """Append a reused PASS to the tip change's build record for the landing round under way, on
    4189:        f"Exit: reused\nReused: {origin} attempt {found['attempt']}, build {found['commit'][:16]}\n"
    4191:        f"    build: reused from {origin}: since that green build, nothing changed that "
    4200:        return (f"couldn't vouch for {path.relative_to(folder).as_posix()}, so reused no build: "
    4820:        if reused := reading.get("reused"):
    4821:            print(f"train: build reused from {reused['from']} on {reused['change']}",

### Call 11

Command:
    grep -n "def _run_end" landing.py && sed -n "$(grep -n 'def _run_end' landing.py | cut -d: -f1),+60p" landing.py
Exit: 0
Output:
        out = result["out"] or {}
        words = [out.get("problem") or "", *(out.get("refusals") or [])]
        if result["code"] and result["argv"][0] not in ("gate", "accept"):
            words.append(result["said"])  # never a gate's or a check's: a host's output says anything
        return bool(GIT_LOCK_RE.search("\n".join(words)))


    def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
        """`_run_group()`, then each command that failed on git's lock run again on its own, after
        `LOCK_WAIT` seconds, until it doesn't or it has had `LOCK_TRIES` tries (268). The same
        command each time: a retry never forces, never removes the lock, never changes the step."""
        results = _run_group(main, group)
        for i, (argv, cwd) in enumerate(group):
            tries = 1
            while tries < LOCK_TRIES and _met_lock(results[i]):
                print(f"train: {' '.join(argv)} met git's lock: trying again", file=sys.stderr,
                      flush=True)  # fmt: skip
                time.sleep(LOCK_WAIT)
                factory._git_forget()
                results[i] = _run_group(main, [(argv, cwd)])[0]

### Call 12

Command:
    sed -n 2786,2830p landing.py && sed -n 3150,3230p landing.py && grep -n "_relanded_by_person\|_amend_record(" landing.py | head -30
Exit: 0
Output:
            with tempfile.TemporaryDirectory() as scratch:
                where = Path(scratch)
                for rel in rules:
    93:# The plain line for each why `_amend_record()` gives, by its opening words: what failed and what
    124:    """The plain line for a why `_amend_record()` gave (`AMEND_PLAIN`, else `AMEND_OTHER`)."""
    2786:def _amend_record(root: Path, folder: Path, also: list[str] = ()) -> str | None:
    2944:    board) over the raw `why`, then amended in with the round it stopped on, as `_amend_record()`
    2949:    _amend_record(root, folder)
    2971:    if why := _amend_record(root, folder):
    2990:    the person began, is recorded as theirs first (`_relanded_by_person()`, 311 D2). git's
    3007:    if why := _relanded_by_person(root, folder):
    3045:        if why := _amend_record(root, folder):
    3062:        if why := _amend_record(root, folder):
    3113:        _amend_record(root, folder)
    3165:def _relanded_by_person(root: Path, folder: Path) -> str | None:
    3180:    # `_amend_record()` to refuse as a stray, never landed unreviewed under `by=person`.
    3520:    _amend_record(tree, folder)  # dirty records into the stacked commit, so the reset is clean
    4370:        _amend_record(tree, folder)
    4401:            _amend_record(tree, folder)
    5065:        if why := _amend_record(root, folder):

### Call 13

Command:
    sed -n 985,1010p landing.py && grep -n "BEHIND_SAID\|gated once" landing.py factory.py ../skills/land/SKILL.md | head && sed -n 1529,1545p landing.py
Exit: 0
Output:
    factory.py:12521:# stacked on the one before it, gated once at the tip, and closed, by `sdlc.py`'s own `ship` and
    ../skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, it
    ../skills/land/SKILL.md:178:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and ru
    def land_question(
        batch: list[dict],
        base: str,
        moves: int | None = None,
        gated: bool = True,
        deploy: str | None = None,
        cleanup: str | None = None,
    ) -> str:
        """The batch's question, worded here so the skill never words its own: each change shipped
        with its approver's impact or the one the person gives; a clause for the checks
        (passed as shown, and run again as stacked, when every change with checks has them `passed`,
        308 R11; else run as shown, and again as stacked), the person's steps (run or confirmed by
        the person), the cases, the base branch's build at the tip (a change
        whose `build` is true, `build_due()`), for failed, inconclusive or skipped cases approved as
        shown, for a host probe's refusal or unread answer approved as shown (365 R9), for the
        dispositions and confirmations, for the agents' nits to file, for the looks filed and the
        approver's notes seen (465 R3, R7), for the agents' findings read (479 R6), for a far-behind

### Call 14

Command:
    sed -n 1545,1640p landing.py
Exit: 0
Output:
            parts.append(f"each change's cleanup ({cleanup}) run from the main checkout as its "
                         "close's last step")  # fmt: skip
        if any(c.get("commands") for c in batch):
            parts.append("what its changes set for a close to run taking effect as shown")
        resolved = "a conflict resolved by one landing agent and reviewed again"
        gate = (
            "gated once at the tip (a red tip bisected, the change at fault left out with why and "
            f"the rest landed; {resolved})"
            if gated
            else f"not gated, since {base} names no [commands] check ({resolved})"
        )
        return (
            f"Land {n} change{'s' if n != 1 else ''} in this order, {names}, {', '.join(parts)}, "
            f"committed, stacked in this order on {base}, {gate}, "
            f"brought up to date as often as {base} moves while "
            f"landing, up to {moves} times (a move that touches only the register rebased as each "
            "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
            "says? "
            "(yes / yes, with a change / leave one out / no)"
        )

### Call 15

Command:
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate && grep -rn "gated once at the tip\|BEHIND_SAID" tests/ plugins/factory/skills docs README.md AGENTS.md plugins/factory/README.md | cut -c1-220
Exit: 0
Output:
    tests/test_train.py:2:before; gated once at the tip; a red tip bisected and the change at fault ejected; conflicts
    tests/test_train.py:921:        "committed, stacked in this order on main, gated once at the tip (a red tip bisected, "
    tests/test_train.py:938:        "order on t, gated once at the tip"
    tests/test_land.py:1360:        "committed, stacked in this order on main, gated once at the tip (a red tip bisected, "
    tests/test_land.py:1390:        "committed, stacked in this order on trunk, gated once at the tip (a red tip bisected, "
    tests/test_land.py:1549:        assert "gated once at the tip" in batch["question"], batch["question"]
    tests/test_land.py:1552:        assert "gated once at the tip" not in batch["question"]
    tests/test_land.py:4975:    assert factory.landing.BEHIND_SAID in said, said
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance
    plugins/factory/skills/land/SKILL.md:178:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as st

### Call 16

Command:
    grep -n "SCOPE_RE\|def read_gate_attempts\|def pipeline_counts\|TRAIN_RE\|TRAIN_GATE_RE\|SECONDS_RE" scripts/factory_records.py | head -30; grep -n "def _pipeline\|landed\b\|\"landed\"\|'landed'\|ready_wait\|def lead_view\|pipeline_counts" scripts/retro.py | head -60
Exit: 0
Output:
    2021:    `ready_causes`, each of `metrics.READY_CAUSES`' share of `ready_wait` over the changes whose
    2052:    # 308 R5, 343 R9: `ready_wait` by cause, over the changes whose line is split, a cause added
    2055:             if isinstance(lead.get("ready_wait"), int)
    2058:        _cause_shares(split, "ready_wait", "wait_", sdlc.metrics.READY_CAUSES)
    2059:        if sum(lead["ready_wait"] for lead in split)
    2302:    changes: list[dict], lead: dict, landed: list[dict], bugs: dict, since: dict | None,
    2310:    totals came from transcripts) and dollars (over `landed`, `_cost()`'s, with dollars), each
    2324:        spent = [c for c in landed if _way(c["rec"]) == way]
    2732:        _coverage_line("cost per landed change", cost),
    2837:def _pipeline_speed_text(pipeline: dict | None, window: dict) -> str:
    2994:def _pipeline_quality_text(pipeline: dict | None) -> str:
    3058:    auto, stops, looks = a["auto_landed"], a["spurious_stops"], a["looks"]
    3071:        f"- Auto-landed: {auto['auto']} of {auto['n']} (share {_num(auto['share'])}); by the "
    3129:    """`## Cost`: dollars and agent-minutes per landed change by tier, then dollars by tier and
    3158:        else "No landed change reported dollars."
    3171:        else "No landed change with dollars recorded its plugin version at close."
    3647:        said = "Median dollars per landed change" + (f", tier {tier}" if tier else "")
    3682:    the process views, the metrics, the cost (`_cost()`'s one call, `_landed` popped into
    3718:    ways = by_way(changes, process["lead"], cost.pop("_landed"), bugs, since, today)
    4475:    history (`dropped` when it never landed), whatever the gap. A question is what blame finds and

### Call 17

Command:
    sed -n 1960,2100p scripts/factory_records.py && sed -n 2390,2520p scripts/factory_records.py
Exit: 0
Output:
                attempts[-1]["exit"] = line[len("Exit: ") :].strip()
            elif attempts and (m := SECONDS_RE.match(line)):
                attempts[-1]["seconds"] = float(m.group(1))
            elif attempts and (m := WAITED_RE.match(line)):
                attempts[-1]["waited"] = float(m.group(1))
        return attempts


    def _login() -> str | None:
        """The login name, as pytest names its temp folder by it; None when the platform can't say.
        A copy of `factory.py`'s `_login()`."""
        try:
            return getpass.getuser() or None
        except (OSError, KeyError, ImportError):
            return None


    def placeholders(text: str, root: Path, main: Path) -> str:
        """`text` with the main checkout's root (`main`, which the caller reads from git), then
        `root` when it lies elsewhere, written as `CLONE_MARK`, then the home directory as `HOME_MARK`

### Call 18

Command:
    sed -n 1674,1830p scripts/retro.py
Exit: 0
Output:
                    "landed": c["counts"]["landed"],
                    "moves": c["counts"]["moves"],
                    "ejections": c["counts"]["ejections"],
                    "accepts": c["counts"]["accepts"],
                    "resolves": c["counts"]["resolves"],
                    "conflicts": c["counts"]["conflicts"],
                    "depth": c["counts"]["depth"],
                    "unreviewed": (c["rec"].get("landed") or {}).get("unreviewed"),
                    "machine_wait": round(
                        sum(_wait_seconds(r) for r in c["counts"]["machine_waits"]), 1
                    ),  # fmt: skip
                    "use": {
                        step: _use_figures(sums)
                        for step, sums in sdlc.factory_records.use_by_step(
                            c["counts"]["machine_use"]
                        ).items()
                    },
                }
                for c in window
                if c["counts"] is not None

### Call 19

Command:
    sed -n 2016,2060p scripts/retro.py; grep -n "def _median\|def _share\|def _gate_seconds\|def _gate_spreads\|\"lead\"\]\|rec\[\"lead\"\]\|rec.get(\"lead\")\|c\[\"lead\"\]" scripts/retro.py | head -20; sed -n 2994,3060p scripts/retro.py
Exit: 0
Output:
                  cell(g["untestable"]), cell(g["escalated"]), cell(g["restarted"])]
                 for k, g in groups.items()],
            )  # fmt: skip

        parts = [head, where]
        if spec["n"]:
            parts += [table("Model", spec["by_model"]), table("Requirements", spec["by_band"])]
        return "\n\n".join(parts)


    def _autonomy_text(autonomy: dict | None, metrics: dict | None) -> str:
        """`## Autonomy`: how often the factory changes needed the person, each figure with its `n`
        and `—` where null; then the extra stops by kind (`metrics.extra`)."""
        if autonomy is None:
            return NOT_GIVEN
        a = autonomy
        esc, asked, kept = a["escalations"], a["asked"], a["kept_default"]
        auto, stops, looks = a["auto_landed"], a["spurious_stops"], a["looks"]
        head = (
            f"{a['factory']} factory changes, {a['by_hand']} built by hand; every figure is over the "

### Call 20

Command:
    sed -n 2837,2900p scripts/retro.py; sed -n 2285,2300p scripts/retro.py; grep -n "ready_wait" scripts/metrics.py | head -10; grep -n "Sdlc-Landed\|landed\b" scripts/metrics.py | head -30
Exit: 0
Output:
    1281:    landed (None while it hasn't): an idle gap before then is blocked, not away."""
    1496:    # Landed by `/sdlc-factory:land` (`Sdlc-Landed` on its commit): one gate stood for ship's and
    1498:    if landed:
    1524:        "auto": 1 if landed == "auto" else 0,
    1526:        **({"autopilot": 1} if landed == "autopilot" else {}),
    1702:    landed: str | None = None,
    1709:    miss. `first` counts it with `yes`. A change `landed` by the factory has ship and close marked
    1710:    `auto` when its gate passed itself, `autopilot` when autopilot landed it, neither of which a
    1742:    if landed:
    1748:        if landed in ("auto", "autopilot") and stage in ("ship", "close"):
    1749:            out[stage] = landed
    1752:        out[stage] = mark if stage in seen or (landed and stage == "close") else "unknown"
    2179:    landed = requirements(spec)
    2183:        "requirements": len(landed),
    2194:        changed = {k for k in approved.keys() | landed.keys() if approved.get(k) != landed.get(k)}
    2200:        ids = approved.keys() | landed.keys()
    2215:    """`unreviewed=` from the branch tip's `Sdlc-Landed` set on `summary`'s totals, as a count or
    2218:    landed = (tip or {}).get("landed")
    2219:    if not isinstance(landed, dict) or landed.get("by") not in ("auto", "person", "autopilot"):
    2221:    value = landed.get("unreviewed")

### Call 21

Command:
    sed -n 185,215p scripts/metrics.py; grep -n "def parse_trailers" -A 50 scripts/metrics.py | grep -n "landed\|Landed" ; grep -n "rec\[\"metrics\"\]\|\"metrics\":" scripts/retro.py | head -5
Exit: 0
Output:
    reader that branches on the value names all three. An `autopilot` landing is counted as
    `autopilot=1` in `Sdlc-Totals`, beside `auto=`, and its ship and close read `autopilot` in
    `Sdlc-Happy`, which no first-time rate counts: neither is ever the person's.

    What each kind of heavy factory step used of the machine, on lines of their own (360):

        use_trailers(by_step)                         -> [line]    `Sdlc-Use`, one per step

    `by_step` is `factory_records.use_by_step()` over the change's `runs/machine-use.jsonl`, the
    rows `factory.py` writes as each step that held slots ends: its children's CPU and peak memory
    from the operating system's accounting, `getrusage(RUSAGE_CHILDREN)`. `Sdlc-Use: <step> runs=<n>
    wall=<s> cpu=<s> share=<core-s> slots=<slot-s> peak_mb=<n>`, whole numbers, one line a step in
    `USE_STEPS` order then any other by name, read back as `use: {step: {field: int}}`: `wall` and
    `cpu` the steps' seconds summed, `share` the core-seconds they were given (`SDLC_CPUS` times
    wall), `slots` the slot-seconds they held, and `peak_mb` the largest single process's peak, left
    3730:        "metrics": metrics_summary(changes, cfg["metrics"]["stop_allowance"]),
    4292:        rec["metrics"] = sdlc.metrics.parse_trailers(body)
    4950:        "metrics": f["metrics"],
    5882:        "metrics": None,
    5960:        "metrics": {

### Call 22

Command:
    sed -n 4270,4310p scripts/retro.py; grep -n "def parse_trailers" -A 60 scripts/metrics.py | grep -in "landed\|kv\|=" | head -20
Exit: 0
Output:
    3:2256-    out: dict = {"stages": {}, "roles": {}, "blocked": {}}
    4:2257-    found = False
    6:2259-        m = re.match(r"^Sdlc-([A-Za-z]+):\s*(.*)$", line.strip())
    9:2262-        found = True
    10:2263-        key, rest = m.group(1).lower(), m.group(2).strip()
    12:2265-            out[key] = rest
    14:2267-        words = rest.split()
    15:2268-        name = words[0] if words and "=" not in words[0] else None
    16:2269-        fields = {}
    18:2271-            k, _, v = word.partition("=")
    19:2272-            fields[k] = _value(v)
    20:2273-        if key == "stage" and name:
    22:2275-                fields["reply"] = fields["reply"].split(",")
    23:2276-            out["stages"][name] = fields
    24:2277-        elif key == "role" and name:
    25:2278-            out["roles"][name] = fields
    26:2279-        elif key == "prompt" and name:
    27:2280-            out.setdefault("prompts", {})[name] = fields
    28:2281-        elif key == "tool" and name:
    29:2282-            out.setdefault("tools", {})[name] = fields

### Call 23

Command:
    grep -n "^def \|^@pytest\|^    def " tests/test_train.py | head -150
Exit: 0
Output:
    1755:@pytest.mark.portable
    1756:def test_train_run_skips_the_resolver_on_a_replay(tmp_path) -> None:
    1774:def test_a_train_conflict_goes_to_the_resolver_with_every_change(tmp_path, capsys, monkeypatch):
    1801:    def fake(argv: list[str], cwd: Path):
    1844:def test_a_train_conflict_in_a_non_ascii_path_resolves(tmp_path, capsys) -> None:
    1867:def test_train_resolve_runs_no_role_but_the_resolver(tmp_path, capsys, monkeypatch) -> None:
    1886:def test_a_stack_conflicting_on_last_id_too_resolves(tmp_path, capsys) -> None:
    1912:def test_a_resolution_outside_its_files_is_refused(tmp_path, capsys) -> None:
    1924:    def refused(label: str, stray: str) -> None:
    1947:def _failed(root: Path, name: str) -> str | None:
    1951:def _outside_folder(tree: Path) -> list[str]:
    1960:def test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on(tmp_path, capsys):
    1995:def test_a_sed_backup_refusal_quotes_each_path(tmp_path, capsys, monkeypatch) -> None:
    2012:def test_resolve_continue_reads_status_once(tmp_path, capsys, monkeypatch) -> None:
    2020:    def counted(root: Path):
    2045:def test_resolve_continue_refuses_when_status_cant_be_read(tmp_path, capsys, monkeypatch) -> None:
    2060:def _refused_resolution(tmp_path: Path, capsys) -> tuple[Path, Path, Path]:
    2077:def _train_entry(root: Path, name: str) -> dict:
    2082:def test_an_ejected_change_stays_ejected_after_resolve_continue(tmp_path, capsys) -> None:
    2098:def test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry(tmp_path, capsys) -> None:

### Call 24

Command:
    sed -n 800,1000p tests/test_train.py; sed -n 1245,1345p tests/test_train.py
Exit: 0
Output:
        for k, name in enumerate(names, 1):
            text = _git(root, "show", f"{own[name]}:.sdlc/work/{name}/runs/land-train.md")
            lines = text.splitlines()
            assert f"TRAIN: {k} of 3" in lines, text
            assert f"STACKED ON: {names[k - 2] if k > 1 else 'main'}" in lines, text
            tip = next(ln for ln in lines if ln.startswith("TIP GATE: "))
            words = tip.split()
            assert words[2] == "PASS" and words[4] == f"{names[2]}/build/land-1.gate.md", tip
            tip_commit = tip_commit or words[3]
            assert words[3] == tip_commit, "one tip gate, named by every change"
        gated = _gate_attempts(root, own[names[2]], names[2])[0]["build"]
        assert tip_commit.startswith(gated) or gated.startswith(tip_commit), (tip_commit, gated)


    @needs_uv
    def test_a_red_tip_ejects_the_change_at_fault(tmp_path, capsys) -> None:
        """R6, R7: a check that fails while change 2's file exists: the tip is red, the prefixes are
        bisected (at most 1 + ⌈log₂ 3⌉ gates before the re-stack), change 2 is ejected back to its
        pre-train commit with its reason and the gate file that shows why, 1 and 3 land, nothing of
        2 reaches the base branch, and the re-stacked tip is gated again.

### Call 25

Command:
    grep -n "reused\|def drive_train\|inbox-commit\|register_only\|cmd_inbox_commit" tests/test_train.py tests/*.py | grep -v "^tests/test_retro" | head -40
Exit: 0
Output:
    tests/test_train.py:4752:    reused = {"change": "002-bb", "from": "land-1", "attempt": 1, "build": "0" * 16}
    tests/test_train.py:4753:    readings = iter([_step("close", reused=reused), {"next": "done"}])
    tests/test_train.py:4758:    assert code == 0 and "train: build reused from land-1 on 002-bb" in err, err
    tests/test_adoption.py:317:    filed = _run(root, "inbox-commit")
    tests/test_archive.py:1180:    refused before the merge, as `inbox-commit` refuses it."""
    tests/test_archive.py:2076:    code, out = _json(capsys, lambda: sdlc.cmd_inbox_commit(root, triaged=["60=wontfix"],
    tests/test_archive.py:2239:    code, out = _json(capsys, lambda: sdlc.cmd_inbox_commit(root))
    tests/test_archive.py:2253:        lambda: sdlc.cmd_inbox_commit(
    tests/test_archive.py:2284:        capsys, lambda: sdlc.cmd_inbox_commit(root, triaged=["60=resolved", "61=wontfix"])
    tests/test_bugs.py:3:and `inbox-commit` records what /sdlc:bug or /sdlc:idea wrote, on main, from the main checkout or
    tests/test_bugs.py:280:    code = sdlc.cmd_inbox_commit(root, reasons=list(reasons))
    tests/test_bugs.py:456:    code = sdlc.cmd_inbox_commit(root, ["2026-10-01-1"], ["2026-10-01-1=declined"])
    tests/test_bugs.py:506:    code = sdlc.cmd_inbox_commit(tree, list(ids), list(reasons))
    tests/test_bugs.py:558:        "from a change's worktree, name the entries to file: inbox-commit <id>…"
    tests/test_bugs.py:586:            target=lambda: (sdlc.cmd_inbox_commit(tree, ["2026-10-05-1"]), done.set())
    tests/test_bugs.py:794:    assert sdlc.cmd_inbox_commit(root, triaged=triaged, whys=whys) == 0
    tests/test_evals.py:52:    "idea": ["inbox-commit"],
    tests/test_factory_ui.py:176:    # A round already shot is reused, never shot again.
    tests/test_host_cases.py:802:     {"skipped": "the host's run refused {out}: it was reused"}),
    tests/test_land.py:2393:    """230 R9: core's copy of the factory's `Nits taken in:` reader, which `inbox-commit` asks

### Call 26

Command:
    sed -n 2480,2640p tests/test_train.py; sed -n 4436,4480p tests/test_train.py; sed -n 4600,4770p tests/test_train.py
Exit: 0
Output:
        """427: a reading that reused a green build has the loop say so on its output, naming the
        landing round it came from and the change."""
        _answers(monkeypatch, [{}])
        reused = {"change": "002-bb", "from": "land-1", "attempt": 1, "build": "0" * 16}
        readings = iter([_step("close", reused=reused), {"next": "done"}])
        monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
        capsys.readouterr()
        code = factory.landing._run_loop(tmp_path)
        err = capsys.readouterr().err
        assert code == 0 and "train: build reused from land-1 on 002-bb" in err, err


    # ---------------------------------------------------------------- a train of one is gated (217)


    def _fresh_before_begin(root: Path, tree: Path) -> None:
        """The base moves and the change's branch is brought onto it before the train begins, as
        `factory.py fresh` leaves it: nothing of the change committed yet, so a fast-forward."""
        _move(root, 1)
        _git(tree, "merge", "-q", "--ff-only", "main")

### Call 27

Command:
    cat tests/round_gate.py; grep -n "round" tests/conftest.py | head -30; grep -n "round_check" scripts/sdlc.py | head; grep -n "\"landed\"\] = \|rec\[\"landed\"\]\|\"landed\": " scripts/sdlc.py | head -5; sed -n 1500,1540p scripts/retro.py
Exit: 0
Output:
        return {
            kind: {g: [a["seconds"] for a, _ in mine if a["seconds"] is not None]
                   for g, mine in _grouped(_kind_attempts(read, recs, kind)).items()}
            for kind in ("round", "land", "round_check")
        }  # fmt: skip


    def _move(now: list[float], last: list[float]) -> float | None:
        """How far `now`'s median moved from `last`'s, as a share of `last`'s, or None with either
        empty or nothing to divide by."""
        if not now or not last or not statistics.median(last):
            return None
        before = statistics.median(last)
        return (statistics.median(now) - before) / before


    def _mix_notes(window: dict, previous: dict | None) -> list[dict]:
        """A note per gate kind whose pooled median moved by `MIX_MOVE` or more between the last
        window and this one, when either spans two or more machine groups (372 R12), from
        `_gate_seconds()` of each: the pooled move, each class's own move where it ran in both,

### Call 28

Command:
    sed -n 80,125p tests/conftest.py; grep -n "def _kind_attempts" -A 20 scripts/retro.py; grep -n "def _gate_figure" -A 12 scripts/retro.py
Exit: 0
Output:
    1494-    return {
    1495-        "seconds": _spread([g["seconds"] for g in tried if g["seconds"] is not None]),
    1496-        "wait": _spread([g["waited"] for g in tried if g["waited"] is not None]),
    1497-    }
    1498-
    1499-
    1500-def _gate_spreads(read: list[dict], recs: list[dict] | None = None) -> dict:
    1492:def _gate_figure(attempts: list[tuple]) -> dict:
    1493-    tried = [g for g, _ in attempts]
    1494-    return {
    1495-        "seconds": _spread([g["seconds"] for g in tried if g["seconds"] is not None]),
    1496-        "wait": _spread([g["waited"] for g in tried if g["waited"] is not None]),
    1497-    }
    1498-
    1499-
    1500-def _gate_spreads(read: list[dict], recs: list[dict] | None = None) -> dict:
    1501-    """The round and landing gates' attempts over `read` (each a factory change's counts), as
    1502-    their seconds and slot waits, and `round_check`, the round attempts that ran a round check
    1503-    (321), apart; an attempt without a `Waited:` line counts in `seconds` alone. With `recs`,
    1504-    each change's record, `core_seconds` is each attempt's seconds times its change's cores,

### Call 29

Command:
    grep -n "\"scope\": \"\(full\|round\)\"" tests/*.py | head; grep -n "pipeline_counts" tests/*.py | head; sed -n 8636,8656p scripts/sdlc.py; grep -n "def landed_build" -A 12 plugins/factory/scripts/factory.py; grep -n "\"conflict\"\|\"replayed\"\|\[\"conflict\"\]\|\[\"replayed\"\]\|conflict=\|replayed=" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    6010-
    6011-
    6012-# The gate a person runs by hand, `sdlc.py gate NNN`, and its record `build/gate.md`: on a factory
    6013-# run at `stage: test` it clears the approver's `gate` reasons, while its last attempt is a PASS on
    6014-# the build as it stands. Copies of `sdlc.py`'s `HAND_GATE`, `_hand_paths()`, `_hand_digests()`,
    6015-# `_hand_hash()` and `hand_build()`, pinned to them by `tests/test_hand_gate.py`; the record reads
    6016-# through `read_gate_file()`. Never a round's: `verdicts` and the gate history never read it.
    6017-HAND_GATE = Path("build") / "gate.md"
    6018-
    6019-
    3869:                        replayed=bool(mine.get("replayed")),
    4374:                conflict=None, replayed=None)  # fmt: skip
    4641:    if nxt == "resolve" and (reading.get("replayed") or reading.get("retried")):
    4906:REPLAYED = "replayed"
    4951:    record is vouched, names exactly the paths `mine["conflict"]` holds with the same stage-2 and
    4956:    kept, pre = mine.get("conflict") or {}, mine.get("pre")
    5052:            return factory.emit({"change": folder.name, "state": "conflict", "conflicted": files,
    5091:            mine["conflict"] = _conflict_stages(root)
    5092:            mine["replayed"] = _replay(root, folder, mine)
    5095:            return factory.emit({"change": folder.name, "state": "conflict", "conflicted": files,

### Call 30

Command:
    grep -n "SCOPE_RE" tests/*.py; grep -n "round_check" tests/test_config_resolution.py | head -5; grep -n "^def test" tests/test_round_gate.py; grep -n "^def test.*round\|^def test.*scope" tests/test_factory_gate.py | head
Exit: 0
Output:
    33:def test_left_out_is_every_file_none_of_whose_triggers_changed() -> None:
    64:def test_left_out_matches_whole_paths_only() -> None:
    70:def test_deselect_drops_only_the_tmp_path_tests_of_a_left_out_file() -> None:
    109:def test_a_round_collects_a_files_tests_only_when_its_trigger_changed() -> None:
    129:def test_check_refuses_an_unknown_argument() -> None:
    174:def test_check_puts_the_suite_temp_files_under_sdlc_scratch(tmp_path: Path) -> None:
    184:def test_check_leaves_the_temp_folder_alone_without_sdlc_scratch(tmp_path: Path) -> None:
    193:def test_check_refuses_an_sdlc_scratch_that_is_no_folder(tmp_path: Path) -> None:
    205:def test_every_trigger_path_exists() -> None:
    274:def test_every_load_of_a_left_out_file_is_named() -> None:
    292:def test_the_load_scan_can_fail(tmp_path) -> None:
    113:def test_a_round_gate_runs_the_base_branchs_round_check(tmp_path, capsys) -> None:
    129:def test_without_round_check_the_round_gate_is_unchanged(tmp_path, capsys) -> None:
    144:def test_round_check_alone_gates_nothing(tmp_path, capsys) -> None:
    183:def test_the_round_check_is_told_its_paths_and_fork(tmp_path, capsys) -> None:
    243:def test_a_round_gate_falls_back_to_the_full_check(tmp_path, capsys, monkeypatch, case, why):
    262:def test_a_round_attempt_says_its_scope(tmp_path, capsys) -> None:
    540:def test_a_third_red_gate_in_a_round_is_a_stop(tmp_path, capsys) -> None:
    608:def test_a_reviewed_round_is_never_gated_after_the_fact(tmp_path, capsys) -> None:
    1248:def test_a_landing_verifiers_answer_names_its_landing_round(tmp_path) -> None:

### Call 31

Command:
    sed -n 1,112p tests/test_factory_gate.py | head -112; sed -n 183,290p tests/test_factory_gate.py; sed -n 100,175p tests/test_round_gate.py
Exit: 0
Output:
            (stubs / name).chmod(0o755)
        log = tmp_path / "steps.log"
        base = {k: v for k, v in os.environ.items() if k not in ("SDLC_SCRATCH", "TMPDIR")}
        base |= {"PATH": f"{stubs}{os.pathsep}{os.environ['PATH']}", "TMPDIR": str(system)}
        base |= {"STUB_PYTHON": sys.executable, "STUB_LOG": str(log)}
        run = subprocess.run(
            ["bash", str(gate / "check.sh")], env=base | env,
            capture_output=True, text=True, encoding="utf-8", timeout=60,
        )  # fmt: skip
        return run, log.read_text(encoding="utf-8").splitlines() if log.exists() else []


    def _pytest_temp(steps: list[str]) -> Path:
        """The temp folder the logged pytest step ran under."""
        [line] = [s for s in steps if " pytest " in s]
        return Path(line.rsplit("|", 1)[1]).resolve()


    def test_check_puts_the_suite_temp_files_under_sdlc_scratch(tmp_path: Path) -> None:
        """466: with `SDLC_SCRATCH` naming a folder, the pytest step's temp files go under it, as

### Call 32

Command:
    ls tests/ | grep -i patch; grep -n "def _patch_open\|def _opened\|cmd_gate, .*True)" tests/test_patch*.py | head
Exit: 0
Output:
    test_patch_round.py
    274:    code, out = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    282:    code, out = _run(capsys, factory.cmd_gate, root, "008", True, False, True)
    332:    assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
    349:            _run(capsys, factory.cmd_gate, red, "008", False, False, True)
    369:        _run(capsys, factory.cmd_gate, one, "008", False, False, True)
    410:    _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    449:    _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    488:                _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    522:    _run(capsys, factory.cmd_gate, root, "008", False, False, True)

### Call 33

Command:
    sed -n 1,60p tests/test_patch_round.py | grep -n "import\|^from\|def " ; sed -n 255,300p tests/test_patch_round.py; grep -n "^def _opened\|^def _patching\|^def _open" -A 25 tests/test_patch_round.py | head -50
Exit: 0
Output:
        assert text.startswith("GATE: PASS\n") and "Scope: round" in text
        code, out = _run(capsys, factory.cmd_gate, root, "008", True, False, True)
        assert code == 1 and "never with --land" in out["refusals"][0]


    # ---------------------------------------------------------------- R13: when it is reviewed


    def test_a_review_is_due_on_a_sensitive_path_or_past_the_base_branchs_size(tmp_path) -> None:
        """R13: due on a path the base branch's `[review] sensitive` names, past the base branch's
        `[patch] review_lines` (a binary file counting as past), and always at 0; the change's own
        `factory.toml` raising the limit changes nothing."""
        root = _ready(tmp_path, extra='[review]\nsensitive = ["src/secret/"]\n')
        _on_main(root, "[patch]\nreview_lines = 5\n")
        (root / ".sdlc" / "factory.toml").write_text("[patch]\nreview_lines = 999\n", "utf-8")
        cfg, warnings = factory.load_config(root)
        assert cfg["patch"]["review_lines"] == 5, "the base branch's, never the change's"
        assert any("patch is read from the base branch's" in w for w in warnings), warnings
        due = factory.patch_review_due
        assert due(root, cfg, ["src/secret/k.py"], 1)[0] is True

### Call 34

Command:
    cd tests && python3 - <<'EOF'
    from pathlib import Path
    p = Path("test_patch_round.py"); t = p.read_text()
    t = t.replace("import re\nfrom pathlib", "import hashlib\nimport re\nfrom pathlib", 1)
    t = t.replace('__import__("hashlib").sha256', "hashlib.sha256")
    p.write_text(t)
    p = Path("test_factory_gate.py"); t = p.read_text()
    t = t.replace("import json\nimport os", "import hashlib\nimport json\nimport os", 1)
    t = t.replace('    line. `read_gate_file()` gives `worktree`, `changed` and `reused` (None when absent)."""\n    import hashlib\n\n', '    line. `read_gate_file()` gives `worktree`, `changed` and `reused` (None when absent)."""\n')
    p.write_text(t)
    EOF
    grep -n "^import hashlib\|import hashlib" test_patch_round.py test_factory_gate.py
Exit: 0
Output:
    test_patch_round.py:7:import hashlib
    test_factory_gate.py:10:import hashlib

### Call 35

Command:
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths tests/test_factory_gate.py::test_a_round_attempt_without_a_tree_still_records_its_verdict tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths 2>&1 | tail -8
Exit: 0
Output:
                   ^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'worktree'

    tests/test_patch_round.py:285: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths
    FAILED tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths
    2 failed, 1 passed in 3.04s

### Call 36

Command:
    cd plugins/factory/scripts && python3 - <<'EOF'
    from pathlib import Path
    p = Path("factory.py"); t = p.read_text()
    old = '''# A round check's attempt says so on the line after `Command:`; an attempt without it is full.
    SCOPE_RE = re.compile(r"^Scope: (round)\\s*$")'''
    new = '''# A round check's attempt says so on the line after `Command:`, as does a landing's run of the
    # base branch's `land_rest` (484 R4); an attempt without it is full.
    SCOPE_RE = re.compile(r"^Scope: (round|land_rest)\\s*$")
    # What a build or patch round's attempt ran on (484 R1): `worktree_tree()` of the checkout, taken
    # in the slot before the check ran, and, for a round-scope attempt, the sha256 of the exact
    # `SDLC_CHANGED` it was told. A landing may reuse the attempt on a tree that matches
    # (`landing.reusable_gate()`). A landing's attempt that stands on one names it on `Reused:`.
    WORKTREE_RE = re.compile(r"^Worktree: ([0-9a-f]+)\\s*$")
    CHANGED_RE = re.compile(r"^Changed: ([0-9a-f]{64})\\s*$")
    REUSED_LINE_RE = re.compile(r"^Reused: (.+?)\\s*$")'''
    assert old in t; t = t.replace(old, new)

    old = '''    exit, the command it ran (None before the `Command:` line), its `scope` (`round` for a round
        check's attempt, else `full`) and its output's tail, unindented ([] for none)."""'''
    new = '''    exit, the command it ran (None before the `Command:` line), its `scope` (`round` for a round
        check's attempt, `land_rest` for a landing's remainder, else `full`), the tree it ran on
        (`worktree`), its changed paths' digest (`changed`), the attempt it stands on (`reused`), each
        None when absent (484 R1), and its output's tail, unindented ([] for none)."""'''
    assert old in t; t = t.replace(old, new)

    old = '''            attempts.append({"verdict": None, "build": None, "exit": None, "command": None,
                                 "scope": "full", "tail": []})  # fmt: skip
                in_tail = False
            elif in_tail and line.startswith("    "):
                attempts[-1]["tail"].append(line[4:])
            elif attempts and line.startswith("Command: "):
                attempts[-1]["command"] = line[len("Command: ") :].strip()
            elif attempts and (m := SCOPE_RE.match(line)):
                attempts[-1]["scope"] = m.group(1)
            elif attempts and TAIL_RE.match(line):'''
    new = '''            attempts.append({"verdict": None, "build": None, "exit": None, "command": None,
                                 "scope": "full", "worktree": None, "changed": None,
                                 "reused": None, "tail": []})  # fmt: skip
                in_tail = False
            elif in_tail and line.startswith("    "):
                attempts[-1]["tail"].append(line[4:])
            elif attempts and line.startswith("Command: "):
                attempts[-1]["command"] = line[len("Command: ") :].strip()
            elif attempts and (m := SCOPE_RE.match(line)):
                attempts[-1]["scope"] = m.group(1)
            elif attempts and (m := WORKTREE_RE.match(line)):
                attempts[-1]["worktree"] = m.group(1)
            elif attempts and (m := CHANGED_RE.match(line)):
                attempts[-1]["changed"] = m.group(1)
            elif attempts and (m := REUSED_LINE_RE.match(line)):
                attempts[-1]["reused"] = m.group(1)
            elif attempts and TAIL_RE.match(line):'''
    assert old in t; t = t.replace(old, new)

    old = '''            # Another worktree's close may have moved the base while this gate waited (326).
                _git_forget()
                before = _landing_hashes(root, base)'''
    new = '''            # Another worktree's close may have moved the base while this gate waited (326).
                _git_forget()
                # The tree a round's attempt ran on (484 R1): a PASS leaves it as it found it, so the
                # tree taken before the run is the tree that passed. A landing's records none.
                ran_on = None if land else worktree_tree(root)
                before = _landing_hashes(root, base)'''
    assert old in t; t = t.replace(old, new)

    old = '''    # Only a round check's attempt says its scope, so a full one reads as it always has (R3).
        said = "Scope: round\\n" if scope == "round" else ""
        section = (
            f"## Attempt {attempt}\\n\\nVerdict: {verdict}\\nCommand: {command}\\n{said}"
            f"Build: {built}\\nExit: {exit_text}\\nPython: {python}\\nSeconds: {seconds}\\n"
            f"Waited: {waited}\\n"
            f"Tree: {tree}\\n\\n"'''
    new = '''    # Only a round check's attempt says its scope, so a full one reads as it always has (R3).
        said = f"Scope: {scope}\\n" if scope != "full" else ""
        # 484 R1, R4: the tree a round ran on and its changed paths' digest; a landing's remainder
        # the round attempt it stands on.
        if ran_on and not land:
            said += f"Worktree: {ran_on}\\n"
        if scope == "round" and extra:
            said += f"Changed: {changed_digest(extra['SDLC_CHANGED'])}\\n"
        if rest is not None:
            said += f"Reused: {rest['from']}\\n"
        section = (
            f"## Attempt {attempt}\\n\\nVerdict: {verdict}\\nCommand: {command}\\n{said}"
            f"Build: {built}\\nExit: {exit_text}\\nPython: {python}\\nSeconds: {seconds}\\n"
            f"Waited: {waited}\\n"
            f"Tree: {tree}\\n\\n"'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "except SlotWaitExpired as e:\n        # The check never ran" factory.py; grep -n "# The check never ran, so it changed nothing." factory.py
Exit: 0
Output:
    8280:    except SlotWaitExpired as e:
    8281|        # The check never ran, so it changed nothing.
    8281:        # The check never ran, so it changed nothing.

### Call 37

Command:
    cd plugins/factory/scripts && python3 - <<'EOF'
    from pathlib import Path
    p = Path("factory.py"); t = p.read_text()
    old = '''    scope, fallback, extra = "full", None, None
        if patch:'''
    new = '''    scope, fallback, extra, rest, ran_on = "full", None, None, None, None
        if patch:'''
    assert old in t; t = t.replace(old, new)
    old = '''def _changed_paths(root: Path, base: str) -> list[str]:'''
    new = '''def changed_digest(changed: str) -> str:
        """The sha256 of a round check's exact `SDLC_CHANGED` text (484 R1): what its attempt's
        `Changed:` line holds, and what a landing's own list must match to run `land_rest` (R4)."""
        return hashlib.sha256(changed.encode("utf-8")).hexdigest()


    def _changed_paths(root: Path, base: str) -> list[str]:'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths tests/test_factory_gate.py::test_a_round_attempt_without_a_tree_still_records_its_verdict tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths 2>&1 | tail -8
Exit: 0
Output:
    (eval):cd:1: no such file or directory: plugins/factory/scripts
    E           NameError: name 'changed_digest' is not defined

    plugins/factory/scripts/factory.py:8315: NameError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths
    FAILED tests/test_factory_gate.py::test_a_round_attempt_without_a_tree_still_records_its_verdict
    FAILED tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths
    3 failed in 3.42s

### Call 38

Command:
    W=<path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate; cd $W/plugins/factory/scripts && python3 - <<'EOF'
    from pathlib import Path
    p = Path("factory.py"); t = p.read_text()
    old = '''    scope, fallback, extra = "full", None, None
        if patch:'''
    new = '''    scope, fallback, extra, rest, ran_on = "full", None, None, None, None
        if patch:'''
    assert old in t; t = t.replace(old, new)
    old = '''def _changed_paths(root: Path, base: str) -> list[str]:'''
    new = '''def changed_digest(changed: str) -> str:
        """The sha256 of a round check's exact `SDLC_CHANGED` text (484 R1): what its attempt's
        `Changed:` line holds, and what a landing's own list must match to run `land_rest` (R4)."""
        return hashlib.sha256(changed.encode("utf-8")).hexdigest()


    def _changed_paths(root: Path, base: str) -> list[str]:'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths tests/test_factory_gate.py::test_a_round_attempt_without_a_tree_still_records_its_verdict tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths 2>&1 | tail -8
Exit: 0
Output:
    ERROR: file or directory not found: tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths


    no tests ran in 0.00s

### Call 40

Command:
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths tests/test_factory_gate.py::test_a_round_attempt_without_a_tree_still_records_its_verdict tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths 2>&1 | tail -8
Exit: 0
Output:
    E
    E         - 22135bbfec03aea611a8b90c4dfe8012373cb1fa
    E         + 996f7efb048eac5df2290f04f9cedaa365b162c0

    tests/test_patch_round.py:285: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths
    1 failed, 2 passed in 1.28s

### Call 41

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths tests/test_factory_gate.py::test_a_round_attempt_says_its_scope tests/test_land.py -k "read_gate or gate_file" 2>&1 | tail -15
Exit: 0
Output:
    288 deselected in 0.65s

### Call 42

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths tests/test_factory_gate.py::test_a_round_attempt_says_its_scope 2>&1 | tail -3; sed -n 2705,2730p tests/test_land.py
Exit: 0
Output:
        stands, in the gate file's shape; the record never changes the build it records."""
        root = _repo(tmp_path)
        tree = _ready(root, "checked", "checked's one")
        folder = _folder(tree)
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        build = factory.accept_build(tree, folder)
        code, out = _run(capsys, factory.cmd_accept, tree, "001")
        assert (code, out["verdict"]) == (0, "PASS") and out["to"].endswith("build/land-accept.md")
        assert out["passed"] is True, "accept's own JSON passes through"
        record = folder / "build" / "land-accept.md"
        assert record.read_text(encoding="utf-8").startswith("ACCEPT: PASS\n")
        assert factory.read_gate_file(record)["attempts"] == [
            {"verdict": "PASS", "build": build, "exit": None, "command": None, "scope": "full",
             "tail": []}
        ]  # fmt: skip
        assert factory.accept_build(tree, folder) == build, "the record is outside what it records"

        (folder / "checks.md").write_text(CHECKS.replace("true", "pwd; false"), encoding="utf-8")
        code, said, _ = factory._sdlc(["accept", tree.name], tree)
        assert code == 1 and said["passed"] is False

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py"); t = p.read_text()
    old = '''# A round check's attempt (321): the line after `Command:`; an attempt without it is full.
    SCOPE_RE = re.compile(r"^Scope: (round)\\s*$")'''
    new = '''# A round check's attempt (321), or a landing's run of `land_rest` (484 R10): the line after
    # `Command:`; an attempt without it is full.
    SCOPE_RE = re.compile(r"^Scope: (round|land_rest)\\s*$")'''
    assert old in t; t = t.replace(old, new)
    old = '''    (`command`, None before the `Command:` line), its `scope` (`round` for a round check's
        attempt, else `full`) and its output's tail, unindented (`tail`, [] for'''
    new = '''    (`command`, None before the `Command:` line), its `scope` (`round` for a round check's
        attempt, `land_rest` for a landing's remainder, else `full`) and its output's tail,
        unindented (`tail`, [] for'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py tests/test_hand_gate.py -k "scope or copies or pinned or regex or RE" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: ./round-check.sh\nScope: round\nExit: 0\n\nLast 80 lines of its output:\n\n    Scope: full\n\n## Atte
    FAILED tests/test_hand_gate.py::test_the_record_is_the_factorys_shape_line_for_line
    5 failed, 169 passed, 91 deselected in 25.79s

### Call 44

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py tests/test_hand_gate.py -k "scope or copies or pinned or regex or RE" 2>&1 | grep -E "^E  |assert|FAILED" | head -20; grep -n "def test_both_gate_readers_read_the_command_and_tail_alike" -A 25 tests/test_modules.py | grep -n "keys\|==\|pop\|del" 
Exit: 0
Output:
    E         At index 0 diff: {'verdict': 'PASS', 'build': 'abc', 'exit': '0', 'command': None, 'scope': 'full', 'tail': []} != {'verdict': 'PASS', 'build': 'abc', 'exit': '0', 'command': None, 'scope': 'full', 'worktree': None, 'changed': Non
    E         Use -v to get more diff
    >       assert [{k: a[k] for k in keys} for a in ours] == theirs
    E       AssertionError: assert [{'verdict': ...eck.sh', ...}] == [{'verdict': ...eck.sh', ...}]
    E
    E         At index 0 diff: {'verdict': 'FAIL', 'build': 'abc', 'exit': '1', 'command': './check.sh', 'scope': 'full', 'tail': ['3 failed, 9 passed', '', 'Exit: 7']} != {'verdict': 'FAIL', 'build': 'abc', 'exit': '1', 'command': './check.sh'
    E         Use -v to get more diff
    >       assert [{k: a[k] for k in keys} for a in ours] == theirs
    E       AssertionError: assert [{'verdict': ... check', ...}] == [{'verdict': ... check', ...}]
    E
    E         At index 0 diff: {'verdict': 'FAIL', 'build': None, 'exit': 'timeout', 'command': 'make check', 'scope': 'full', 'tail': ['(no output)']} != {'verdict': 'FAIL', 'build': None, 'exit': 'timeout', 'command': 'make check', 'scope': '
    E         Use -v to get more diff
    >       assert [{k: a[k] for k in keys} for a in ours] == theirs
    E       AssertionError: assert [{'verdict': ...eck.sh', ...}] == [{'verdict': ...eck.sh', ...}]
    E
    E         At index 0 diff: {'verdict': 'PASS', 'build': None, 'exit': '0', 'command': './round-check.sh', 'scope': 'round', 'tail': ['Scope: full']} != {'verdict': 'PASS', 'build': None, 'exit': '0', 'command': './round-check.sh', 'scope':
    E         Use -v to get more diff
    11:2144-    keys = ("verdict", "build", "exit", "command", "scope", "tail")
    12:2145-    assert [{k: a[k] for k in keys} for a in ours] == theirs
    24:2157-    assert records.land_asks(lambda _: f"{rel}\nbuild/round-1.md") == 1

### Call 45

Command:
    sed -n 2134,2147p tests/test_modules.py; uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py::test_the_record_is_the_factorys_shape_line_for_line 2>&1 | grep -E "^E " | head -10
Exit: 0
Output:
    def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
        """187 R19: `read_gate_attempts()` reads each attempt's command, scope (321 R7) and output
        tail as `factory.py`'s `read_gate_file()` does, so the board's badge says what the factory
        would."""
        records = _load("factory_records_gate", RECORDS_PY)
        factory = _load("factory_records_gate_theirs", FACTORY_PY)
        path = tmp_path / "gate.md"
        path.write_text(text, encoding="utf-8", newline="\n")
        theirs = factory.read_gate_file(path)["attempts"]
        ours = records.read_gate_attempts(text)
        keys = ("verdict", "build", "exit", "command", "scope", "tail")
        assert [{k: a[k] for k in keys} for a in ours] == theirs
        assert all("Exit: 7" not in str(a["exit"]) for a in ours), "a tail line is never the record's"

    E       assert ['GATE: PASS'...E_FAIL"', ...] == ['GATE: PASS'...E_FAIL"', ...]
    E
    E         At index 6 diff: 'Build: *' != 'Worktree: e41d4be9315cce425968332c0bd025749a112759'
    E         Right contains 2 more items, first extra item: '    at <path-to-clone> under <home>'
    E         Use -v to get more diff

### Call 46

Command:
    grep -n "def test_the_record_is_the_factorys_shape_line_for_line" -A 40 tests/test_hand_gate.py
Exit: 0
Output:
    275-    """332 R9: each attempt, the factory's and the hand gate's, says after `Exit:` which `python`
    276-    the check's `PATH` finds first, written as the record's other paths are: from the environment
    277-    given to the check, so with this process as if started in a plugin environment whose `python`
    278-    is first on `PATH`, the person's, behind it, is the one named."""
    279-    exe = "python.exe" if os.name == "nt" else "python"
    280-    env = tmp_path / "env"
    281-    own = env / ("Scripts" if os.name == "nt" else "bin")
    282-    bin_dir = tmp_path / "fakebin"
    283-    for folder in (own, bin_dir):
    284-        folder.mkdir(parents=True)
    285-        (folder / exe).write_text("#!/bin/sh\n", encoding="utf-8")
    286-        (folder / exe).chmod(0o755)
    287-    fake = bin_dir / exe
    288-    monkeypatch.setattr(sys, "prefix", str(env))
    289-    monkeypatch.setattr(sys, "base_prefix", str(tmp_path / "base"))
    290-    monkeypatch.setenv("VIRTUAL_ENV", str(env))
    291-    monkeypatch.setenv("PATH", os.pathsep.join([str(own), str(bin_dir), os.environ["PATH"]]))
    292-    _base_check(repo, "echo ran")
    293-    _write(_folder(repo) / "build" / "round-1.md", "Built slice 1.\n")
    294-    assert factory.cmd_gate(repo, "008") == 0

### Call 47

Command:
    grep -n "def _masked" -A 15 tests/test_hand_gate.py
Exit: 0
Output:
    244:def _masked(text: str) -> list[str]:
    245-    return [
    246-        "Build: *" if sdlc.factory_records.BUILD_RE.match(line)
    247-        else "Seconds: *" if sdlc.factory_records.SECONDS_RE.match(line)
    248-        else "Waited: *" if sdlc.factory_records.WAITED_RE.match(line)
    249-        else line
    250-        for line in text.splitlines()
    251-    ]  # fmt: skip
    252-
    253-
    254-def test_the_record_is_the_factorys_shape_line_for_line(repo, capsys, monkeypatch) -> None:
    255-    """R3, R5: `factory.py gate` and `sdlc.py gate` on the same build and the same check write the
    256-    same record, a red attempt then a green one, the machine's paths written as placeholders."""
    257-    monkeypatch.setenv("HOME", str(repo.parent))
    258-    _base_check(repo, 'echo "at $PWD under $HOME"; echo base-ran; test -z "$FAKE_GATE_FAIL"')
    259-    _write(_folder(repo) / "build" / "round-1.md", "Built slice 1.\n")

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py"); t = p.read_text()
    old = '''def _masked(text: str) -> list[str]:
        return [
            "Build: *" if sdlc.factory_records.BUILD_RE.match(line)
            else "Seconds: *" if sdlc.factory_records.SECONDS_RE.match(line)
            else "Waited: *" if sdlc.factory_records.WAITED_RE.match(line)
            else line
            for line in text.splitlines()
        ]  # fmt: skip'''
    new = '''def _masked(text: str) -> list[str]:
        """`text`'s lines with what differs by run masked; a round attempt's `Worktree:` line, the
        tree a landing may reuse it on (484 R1), left out, since the hand gate's record is never one
        a landing reuses and records no tree."""
        return [
            "Build: *" if sdlc.factory_records.BUILD_RE.match(line)
            else "Seconds: *" if sdlc.factory_records.SECONDS_RE.match(line)
            else "Waited: *" if sdlc.factory_records.WAITED_RE.match(line)
            else line
            for line in text.splitlines()
            if not line.startswith("Worktree: ")
        ]  # fmt: skip'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    p = Path("tests/test_modules.py"); t = p.read_text()
    old = '''    keys = ("verdict", "build", "exit", "command", "scope", "tail")
        assert [{k: a[k] for k in keys} for a in ours] == theirs'''
    new = '''    keys = ("verdict", "build", "exit", "command", "scope", "tail")
        # What only the factory reads, the tree and changed paths a landing may reuse (484 R1), aside.
        assert [{k: a[k] for k in keys} for a in ours] == [{k: a[k] for k in keys} for a in theirs]'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py tests/test_hand_gate.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 81%]
    .................................................                        [100%]
    265 passed in 52.80s

### Call 49

Command:
    sed -n 255,300p tests/test_config_resolution.py; sed -n 248,262p scripts/sdlc.py
Exit: 0
Output:
    def test_the_release_section_resolves_with_its_defaults(tmp_path: Path, capsys):
        code, out = _config(tmp_path, capsys)
        assert code == 0
        assert out["release"] == {
            "version_files": [],
    # says it has nothing to run rather than guessing one.
    HOST_DIR = ".sdlc"
    CONFIG_KEYS: dict[str, dict[str, object]] = {
        "commands": {
            "check": None,  # the gate /sdlc:ship runs on this diff, pass or fail
            # The factory's build-round gate in place of `check`: told the round's changed paths and
            # its fork (`SDLC_CHANGED`, `SDLC_FORK`); the landing, ship and the hand gate keep `check`.
            "round_check": None,
            "build": None,  # the slow gate /sdlc:ship runs when a changed path matches build_when
            "build_when": None,  # a regex over the changed paths
            "scan": None,  # drift across the whole repo, run by /sdlc:health: findings, not a pass
            "worktree_setup": None,  # after `new --worktree`, in the main checkout; {worktree}, {main}
            "close_list": None,  # read-only: what a closed change left behind; {suffix}
            # The command that removes it; {id}. Handed to the human, or, with close_cleanup_runs,
            # run by close itself as its last step, behind its question. Never run by a skill.

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_config_resolution.py"); t = p.read_text()
    anchor = "def test_docs_reviewed_is_a_list_of_paths(tmp_path: Path, capsys):"
    new = '''def test_land_rest_is_a_commands_key(tmp_path: Path, capsys):
        """484 R7: `[commands] land_rest` is null unset, the string set, and never a warning; the
        factory reads it from the base branch alone (`_base_command()`), never the checkout's."""
        assert sdlc.CONFIG_KEYS["commands"]["land_rest"] is None
        _, out = _config(tmp_path, capsys)
        assert out["commands"]["land_rest"] is None
        (tmp_path / ".sdlc").mkdir(exist_ok=True)
        (tmp_path / ".sdlc" / "config.toml").write_text(
            '[commands]\\ncheck = "make check"\\nland_rest = "make rest"\\n', encoding="utf-8"
        )
        code, out = _config(tmp_path, capsys)
        assert code == 0 and out["commands"]["land_rest"] == "make rest"
        assert not [w for w in out["warnings"] if "land_rest" in w], out["warnings"]
        factory = _load_factory()
        subprocess.run(["git", "init", "-q", "-b", "main", str(tmp_path)], check=True)
        subprocess.run(["git", "-C", str(tmp_path), "add", "-A"], check=True)
        subprocess.run(["git", "-C", str(tmp_path), "commit", "-q", "-m", "base"], check=True)
        (tmp_path / ".sdlc" / "config.toml").write_text(
            '[commands]\\ncheck = "make check"\\nland_rest = "mine"\\n', encoding="utf-8"
        )
        assert factory._base_command(tmp_path, "main", "land_rest") == "make rest", "the base's"


    '''
    assert anchor in t; t = t.replace(anchor, new + anchor, 1); p.write_text(t)
    EOF
    sed -n 1,40p tests/test_config_resolution.py | grep -n "import\|def \|FACTORY\|_load"
Exit: 0
Output:
    8:from __future__ import annotations
    10:import importlib.util
    11:import json
    12:import subprocess
    13:from pathlib import Path
    15:import pytest
    20:def _load():
    21:    spec = importlib.util.spec_from_file_location(
    24:    mod = importlib.util.module_from_spec(spec)
    29:sdlc = _load()
    32:def _config(root: Path, capsys) -> tuple[int, dict]:
    37:def test_a_host_with_nothing_gets_null_commands_and_the_plugins_files(tmp_path: Path, capsys):

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_config_resolution.py"); t = p.read_text()
    t = t.replace("    factory = _load_factory()\n", "    from factory_helpers import factory\n\n", 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_config_resolution.py::test_land_rest_is_a_commands_key 2>&1 | tail -4
Exit: 0
Output:
    tests/test_config_resolution.py:283: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_config_resolution.py::test_land_rest_is_a_commands_key - Ke...
    1 failed in 0.38s

### Call 52

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_config_resolution.py 2>&1 | tail -4
Exit: 0
Output:
    ......................................                                   [100%]
    38 passed in 1.83s

### Call 53

Command:
    grep -n "_read_gates(\|state\[\"gates\"\]\|\"gates\"\]" plugins/factory/scripts/*.py | head -20; grep -n "def train_names" -A 15 plugins/factory/scripts/landing.py | head -20; grep -n "def _git(" -A 10 plugins/factory/scripts/factory.py
Exit: 0
Output:
    3348-
    3349-def persons_impact(root: Path, folder: Path) -> str | None:
    3350-    """The impact the person gave change `folder` at the landing, stored on its entry in the
    3351-    train under way (`train --begin --impact`, 275 R3); None when they gave none."""
    3352-    named = train_names(root, folder)
    3353-    return named[1].get("impact") if named else None
    3354-
    3355-
    3356-def _worktree_print(tree: Path, folder: Path) -> str | None:
    841:def _git(root: Path, *args: str) -> str | None:
    842-    """stdout of a git command run in `root`, or None if git is absent or the command fails."""
    843-    code, out = _git_call(root, args, "text")
    844-    return out.strip() if code == 0 else None
    845-
    846-
    847-def _git_z(root: Path, *args: str) -> list[str] | None:
    848-    """The `\\0`-separated fields a git listing run with `-z` prints in `root`, read as git printed
    849-    them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
    850-    is absent or the command fails."""
    851-    code, out = _git_call(root, args, "z")

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''def _train_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
        """The gate's step, or None when the tip is green or no gate is due: `gate` at the tip (no'''
    new = '''def _train_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
        """`_named_gate()`'s step, but that a `gate` it names on a change whose round gate passed on
        the tree that lands (`reusable_gate()`, 484) is settled: a full-scope one by a reused PASS
        (`_reuse_gate()`), read back as the prefix's verdict, and the step named again; a round-scope
        one, when `land_rest_for()` gives one, names it in the step's `rest`, which `gate --land` runs
        in `check`'s place. Each reuse settles a prefix, so the loop ends."""
        for _ in range(len(train_live(state)) + 1):
            step = _named_gate(main, cfg, state, trees)
            if step is None or step["next"] != "gate":
                return step
            name = step["change"]
            found = reusable_gate(state, name)
            if found is None:
                return step
            if found["scope"] != "full":
                if rest := land_rest_for(trees[name], state["base"], found):
                    step["rest"] = rest[0]
                return step
            if why := _reuse_gate(trees[name], name, state["changes"][name]["stacked"], found):
                return {"next": "stop", "reason": why}
            if forged := _read_gates(main, state, trees):
                return {"next": "stop", "reason": _forged_reason(forged)}
        return step


    def _named_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
        """The gate's step, or None when the tip is green or no gate is due: `gate` at the tip (no'''
    assert old in t; t = t.replace(old, new)

    old = '''            seen.add((name, stacked, i))
                state["gates"].append({
                    "change": name, "commit": stacked, "attempt": i, "verdict": attempt["verdict"],
                    "exit": attempt["exit"], "prefix": train_live(state).index(name) + 1,
                    "file": f"{name}/{path.relative_to(folder).as_posix()}",
                })  # fmt: skip
        return forged'''
    new = '''            seen.add((name, stacked, i))
                state["gates"].append({
                    "change": name, "commit": stacked, "attempt": i, "verdict": attempt["verdict"],
                    "exit": attempt["exit"], "prefix": train_live(state).index(name) + 1,
                    "file": f"{name}/{path.relative_to(folder).as_posix()}",
                    "scope": attempt["scope"], "command": attempt["command"],
                    "reused": attempt["reused"],
                })  # fmt: skip
                if said := _gate_reused(state["gates"][-1]):
                    state["gate_reused"] = said  # said once, in the reading that first reads it
        return forged


    def _gate_reused(gate: dict) -> dict | None:
        """What a train's gate entry says of a reuse (484 R6): for a PASS that stands on a round
        attempt (its `Reused:` line), `{change, from, attempt, tree, ran}`, `ran` the `land_rest`
        command it ran or None for a reused PASS that ran nothing; else None."""
        m = REUSED_GATE_RE.match(gate.get("reused") or "")
        if gate["verdict"] != "PASS" or not m:
            return None
        ran = gate.get("command") if gate.get("scope") == "land_rest" else None
        return {"change": gate["change"], "from": m.group(1), "attempt": int(m.group(2)),
                "tree": m.group(3), "ran": ran}  # fmt: skip'''
    assert old in t; t = t.replace(old, new)

    old = '''    if reused := state.pop("reused", None):
            out["reused"] = reused  # said once, in the reading that reused it (427)'''
    new = '''    if reused := state.pop("reused", None):
            out["reused"] = reused  # said once, in the reading that reused it (427)
        if reused := state.pop("gate_reused", None):
            out["gate_reused"] = reused  # and a gate's, once (484 R6)'''
    assert old in t; t = t.replace(old, new)

    old = '''    tip = next((g for g in reversed(gates) if g["verdict"] == "PASS"), None)
        if tip:
            lines.append(f"TIP GATE: PASS {tip['commit'][:12]} {tip['file']}")'''
    new = '''    tip = next((g for g in reversed(gates) if g["verdict"] == "PASS"), None)
        if tip:
            lines.append(f"TIP GATE: PASS {tip['commit'][:12]} {tip['file']}")
        if tip and (said := _gate_reused(tip)):
            # The round attempt the tip's gate stood on (484 R6); never a `GATE:` line.
            ran = f" then {said['ran']}" if said["ran"] else ""
            lines.append(f"REUSED GATE: {said['from']} attempt {said['attempt']} tree "
                         f"{said['tree'][:12]}{ran}")  # fmt: skip'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "said once, in the reading that first reads it" plugins/factory/scripts/landing.py
Exit: 0
Output:
    4419:                state["gate_reused"] = said  # said once, in the reading that first reads it

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''        if why := _reuse_gate(trees[name], name, state["changes"][name]["stacked"], found):
                return {"next": "stop", "reason": why}
            if forged := _read_gates(main, state, trees):
                return {"next": "stop", "reason": _forged_reason(forged)}
        return step'''
    new = '''        if why := _reuse_gate(trees[name], name, state["changes"][name]["stacked"], found):
                return {"next": "stop", "reason": why}
        return step'''
    assert old in t; t = t.replace(old, new)

    old = '''    deploys: list[dict] = []
        reading: dict = {}
        last = None

        def end(stopped: dict | None = None) -> int:
            return _run_end(main, reading, undos, stopped, list(released.values()), deploys)'''
    new = '''    deploys: list[dict] = []
        reused_gates: list[dict] = []
        reading: dict = {}
        last = None

        def end(stopped: dict | None = None) -> int:
            return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
                            reused_gates)  # fmt: skip'''
    assert old in t; t = t.replace(old, new)

    old = '''        if reused := reading.get("reused"):
                print(f"train: build reused from {reused['from']} on {reused['change']}",
                      file=sys.stderr, flush=True)  # fmt: skip'''
    new = '''        if reused := reading.get("reused"):
                print(f"train: build reused from {reused['from']} on {reused['change']}",
                      file=sys.stderr, flush=True)  # fmt: skip
            if reused := reading.get("gate_reused"):
                reused_gates.append(reused)
                print(f"train: gate reused from {reused['from']} on {reused['change']}",
                      file=sys.stderr, flush=True)  # fmt: skip'''
    assert old in t; t = t.replace(old, new)

    old = '''    released: list[dict] | None = None, deploys: list[dict] | None = None,
    ) -> int:  # fmt: skip
        """The loop's exit JSON: the train as it now stands (`landed`, `live`, `moves`,
        `register_moves`, `gates`,
        `ungated`, `ejected` with each one's `reason` and `cause`), the undo of each ejection it
        made, `released`, each hold its closes released (303 R8), as `land --close` gave them,
        `deploys`, each close's deploy as it reported it (448 R13), and `done` or `stopped`. A stop'''
    new = '''    released: list[dict] | None = None, deploys: list[dict] | None = None,
        gates_reused: list[dict] | None = None,
    ) -> int:  # fmt: skip
        """The loop's exit JSON: the train as it now stands (`landed`, `live`, `moves`,
        `register_moves`, `gates`,
        `ungated`, `ejected` with each one's `reason` and `cause`), the undo of each ejection it
        made, `released`, each hold its closes released (303 R8), as `land --close` gave them,
        `deploys`, each close's deploy as it reported it (448 R13), `gates_reused`, each round gate a
        reading said a landing gate stood on (484 R6), and `done` or `stopped`. A stop'''
    assert old in t; t = t.replace(old, new)
    old = '''    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or []}'''
    new = '''    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
               "gates_reused": gates_reused or []}  # fmt: skip'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -rn '"deploys": \[\]' tests/*.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 56

Command:
    grep -n "def drive_train" -A 60 tests/train_driver.py | head -90
Exit: 0
Output:
    105-        if until is not None and until(out):
    106-            return readings
    107-        if nxt in (None, "done"):
    108-            return readings
    109-        if nxt == "stop":
    110-            assert not strict, out
    111-            code, stopped = _run(capsys, factory.landing.cmd_train, root, stop=True)
    112-            assert code == 0, stopped
    113-            readings.append(stopped)
    114-            return readings
    115-        tree, num = Path(out["worktree"]), out["change"].split("-")[0]
    116-        folder = folder_of(tree)
    117-        if nxt == "commit":
    118-            for first in out["before"]:
    119-                assert _run(capsys, getattr(factory, f"cmd_{first}"), tree, num)[0] == 0
    120-            code, done = _run(capsys, factory.landing.cmd_land, tree, num, out["by"])
    121-            assert code == 0, done
    122-        elif nxt == "stack":
    123-            code, done = _run(
    124-                capsys, factory.landing.cmd_resolve, tree, num, False, onto=out["onto"]

### Call 57

Command:
    grep -n "^def _answers\|^def _step\|^def _loop\|^def _ran\b\|^def _ran(" -A 12 tests/test_train.py | head -60; sed -n 1,38p tests/test_train.py | grep -n "import\|from"
Exit: 0
Output:
    14:import importlib.util
    15:import inspect
    16:import io
    17:import json
    18:import os
    19:import re
    20:import shutil
    21:import signal
    22:import subprocess
    23:import sys
    24:import threading
    25:import time
    26:from datetime import UTC, datetime
    27:from pathlib import Path
    29:import in_process
    30:import intents
    31:import pytest
    32:from factory_helpers import _recorded, git_calls, said_calls
    33:from train_driver import DRIVER_STEPS, asked, drive_train, fake_claude, verdict, verified
    34:from uv_run import uv_script

### Call 58

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "reusable_gate or round_gate or gate_was_reused" 2>&1 | tail -30
Exit: 0
Output:
    self = PosixPath('<tmp>/pytest-of-<user>/pytest-2876/test_a_train_of_one_reuses_its0/host/.claude/worktrees/001-aa/.sdlc/work/001-aa/build/round-1.gate.md')
    mode = 'r', buffering = -1, encoding = 'utf-8', errors = None, newline = None

        def open(self, mode='r', buffering=-1, encoding=None,
                 errors=None, newline=None):
            """
            Open the file pointed to by this path and return a file object, as
            the built-in open() function does.
            """
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2876/test_a_train_of_one_reuses_its0/host/.claude/worktrees/001-aa/.sdlc/work/001-aa/build/

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_reusable_gate_refuses[unvouched] - Assertion...
    FAILED tests/test_train.py::test_a_train_of_one_reuses_its_round_gate - FileN...
    2 failed, 9 passed, 291 deselected in 18.68s

### Call 59

Command:
    uv run --group dev pytest -q -p no:cacheprovider "tests/test_train.py::test_reusable_gate_refuses[unvouched]" 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
    E               AssertionError: {'change': '001-aa', 'state': 'refused', 'refusals': ["build/round-1.gate.md isn't a record the script wrote: remove it and run its gate or checks again"], 'filed_nits': []}

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    old = '''    if case == "code-move":
            _move(root, 1)
        else:
            _file_an_idea(root, capsys, 1)
        if case == "unvouched":'''
    new = '''    if case == "code-move":
            _move(root, 1)
        else:
            _file_an_idea(root, capsys, 1)
        _begin(root, capsys)
        # Each record rewritten once `land` has committed it, as it would refuse an unvouched one.
        drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")
        if case == "unvouched":'''
    assert old in t; t = t.replace(old, new)
    old = '''        _rewrite_round(tree, f"Worktree: {_round_tree(tree)}\\n", "")
        _begin(root, capsys)
        readings, state = _gate_named(root, capsys)'''
    new = '''        _rewrite_round(tree, f"Worktree: {_round_tree(tree)}\\n", "")
        readings, state = _gate_named(root, capsys)'''
    assert old in t; t = t.replace(old, new)
    old = '''    root = _repo(tmp_path, check="true")
        tree = _gated(root, capsys)
        _file_an_idea(root, capsys, 1)
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys)'''
    new = '''    root = _repo(tmp_path, check="true")
        tree = _gated(root, capsys)
        ran_on = _round_tree(tree)
        _file_an_idea(root, capsys, 1)
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys)'''
    assert old in t; t = t.replace(old, new)
    i = t.index("def test_a_train_of_one_reuses_its_round_gate")
    j = t.index("def test_a_train_of_two_never_reuses")
    seg = t[i:j].replace("_round_tree(tree)", "ran_on").replace("ran_on = ran_on", "ran_on = _round_tree(tree)")
    t = t[:i] + seg + t[j:]
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "reusable_gate or round_gate or gate_was_reused" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    11 passed, 291 deselected in 18.63s

### Call 61

Command:
    cp plugins/factory/scripts/landing.py /tmp/landing484.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    t = t.replace("        found = reusable_gate(state, name)\n        if found is None:\n            return step", "        found = None\n        if found is None:\n            return step", 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_a_train_of_one_reuses_its_round_gate 2>&1 | grep -E "^E |passed|failed" | head -4; cp /tmp/landing484.bak plugins/factory/scripts/landing.py && git diff --stat plugins/factory/scripts/landing.py
Exit: 0
Output:
    E       AssertionError: ['commit', 'stack', 'gate', 'review', 'close', 'done']
    E       assert 'gate' not in ['commit', 'stack', 'gate', 'review', 'close', 'done']
    1 failed in 2.78s
     plugins/factory/scripts/landing.py | 174 ++++++++++++++++++++++++++++++++++++-
     1 file changed, 171 insertions(+), 3 deletions(-)

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text()
    old = '''        if n == 0:
                return emit({"refusals": ["no landing round is under way: run land first"]}, 1)
            path = (land_build_path if build else land_gate_path)(folder, n)'''
    new = '''        if n == 0:
                return emit({"refusals": ["no landing round is under way: run land first"]}, 1)
            named = None if build else landing.train_names(root, folder)
            found = landing.reusable_gate(named[0], folder.name) if named else None
            if ran := landing.land_rest_for(root, base, found):
                # 484 R4: what the round check left out, on the tree it passed, told the same paths.
                (command, extra), scope = ran, "land_rest"
                rest = {"from": f"{found['from']} attempt {found['attempt']}, tree {found['tree'][:16]}"}
            path = (land_build_path if build else land_gate_path)(folder, n)'''
    assert old in t; t = t.replace(old, new)
    old = '''    out.update(exit=exit_text, seconds=seconds, waited=waited, slot=slot, tree=tree, scope=scope)
        if fallback:'''
    new = '''    out.update(exit=exit_text, seconds=seconds, waited=waited, slot=slot, tree=tree, scope=scope)
        if rest is not None:
            out["reused"] = rest["from"]
        if fallback:'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "def cmd_gate" -A 12 plugins/factory/scripts/factory.py | grep -n "round_check\|Scope"
Exit: 0
Output:
    8:8374-    first line `BUILD:`; never in a build round. A build round runs `[commands] round_check` in
    10:8376-    `Scope: round`, and the output names the `scope` (and `why`, when the round fell back to

### Call 63

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "round_scope or land_rest" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    E       assert ('Reused: round-1 attempt 1, tree 5d15731f95ca8d3e\n' in 'GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: echo rest-ran "$SDLC_CHANGED"\nScope: land_rest\nReused: round-...\nSeconds: 0.0\nWaited: 0.0\nTree: unchanged\n\
    1 failed, 3 passed, 302 deselected in 10.38s

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    old = '''and "    rest-ran aa.txt" in text'''
    new = '''and "    aa.txt" in text'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    cp plugins/factory/scripts/landing.py /tmp/landing484.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    t = t.replace('    if not found or found["scope"] != "round" or not found.get("changed"):\n        return None', '    return None', 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_a_round_scope_reuse_runs_land_rest 2>&1 | grep -E "^E |passed|failed" | head -3; cp /tmp/landing484.bak plugins/factory/scripts/landing.py; uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "round_scope or land_rest" 2>&1 | tail -1
Exit: 0
Output:
    E       KeyError: 'rest'
    1 failed in 3.21s
    4 passed, 302 deselected in 9.28s

### Call 65

Command:
    grep -n "_relanded_by_person\|by=person" tests/test_land.py tests/test_train.py | head -10; grep -n "ungated\|names no \[commands\] check" tests/test_train.py | head -10
Exit: 0
Output:
    tests/test_land.py:427:        "Refs #8\nSdlc-Landed: by=person\n"
    tests/test_land.py:719:    assert "Sdlc-Findings" not in body and "Sdlc-Landed: by=person" in body
    tests/test_land.py:1038:    assert "Sdlc-Landed: by=person" in message
    tests/test_land.py:1725:        assert _git(tree, "log", "-1", "--format=%B").splitlines()[-1] == "Sdlc-Landed: by=person"
    tests/test_land.py:1737:    assert body.splitlines()[-1] == "Sdlc-Landed: by=person impact=minor proposed=major", body
    tests/test_land.py:1742:        "Sdlc-Landed: by=person impact=patch proposed=unset unreviewed=1"
    tests/test_land.py:1762:    assert body.splitlines()[-1] == "Sdlc-Landed: by=person impact=patch proposed=unset", body
    tests/test_land.py:1832:    assert "Sdlc-Landed: by=person" in _git(tree, "log", "-1", "--format=%B")
    tests/test_land.py:1934:    assert message.splitlines()[-1] == "Sdlc-Landed: by=person", message
    tests/test_land.py:1960:    assert message.splitlines()[-1] == "Sdlc-Landed: by=person impact=minor proposed=major"
    5079:    `ungated` null, and the change's own commit holds `build/land-1.gate.md` (PASS) and a
    5087:    assert (out["gates"], out["ungated"]) == (1, None), out
    5099:    no gate, and `ungated` says so and why; a reading says the same while it runs."""
    5105:    why = "main's .sdlc/config.toml names no [commands] check"
    5106:    assert reading["ungated"] == why, reading
    5109:    assert (out["gates"], out["ungated"]) == (0, why), out

### Call 66

Command:
    sed -n 1905,1965p tests/test_land.py; sed -n 5070,5115p tests/test_train.py
Exit: 0
Output:
    @needs_uv
    def test_a_landing_with_no_check_says_it_ran_no_gate(tmp_path, capsys, monkeypatch) -> None:
        """217 R6: on a base branch with no `[commands] check`, a one-change landing ends `done` with
        no gate, and `ungated` says so and why; a reading says the same while it runs."""
        root = _repo(tmp_path)
        tree = _ready(root, "aa", {"aa.txt": "aa\n"})
        fake_claude(tmp_path, monkeypatch)
        _begin(root, capsys)
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        why = "main's .sdlc/config.toml names no [commands] check"
        assert reading["ungated"] == why, reading
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done"), out["landed"]) == (0, True, [tree.name]), out
        assert (out["gates"], out["ungated"]) == (0, why), out


    @pytest.mark.portable
    def test_the_loop_reports_released_holds(tmp_path, capsys, monkeypatch) -> None:
        """303 R8: the loop's exit JSON carries `released`, every hold the closes it ran released, as
        each `land --close` gave it; none when it closed nothing."""

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    if why := _relanded_by_person(root, folder):
            return _close_stopped(root, folder, why)
        # Autopilot's'''
    new = '''    if why := _relanded_by_person(root, folder):
            return _close_stopped(root, folder, why)
        if why := _landed_gate(root, folder):
            return _close_stopped(root, folder, why)
        # Autopilot's'''
    assert old in t; t = t.replace(old, new)

    old = '''def _untracked_outside(entries: list[tuple[str, str]], folder: Path, root: Path) -> list[str]:'''
    new = '''# How a landed change was gated (484 R11), the last field of its `Sdlc-Landed` line.
    GATE_KINDS = ("full", "reused", "rest", "train", "none")
    GATE_FIELD_RE = re.compile(r" gate=\\S*")


    def _attempt_kind(exit_: str | None, scope: str | None) -> str:
        """A change's own covering attempt as a `gate=` kind: `reused` for a reused PASS, `rest` for
        a `land_rest` run, else `full` (484 R11)."""
        return "reused" if exit_ == "reused" else "rest" if scope == "land_rest" else "full"


    def gate_kind(root: Path, folder: Path) -> str | None:
        """How change `folder`'s landing was gated (484 R11), from the passing attempt that covers it:
        in a train, the newest PASS among the gates it took part in (`_train_took_part()`), `train`
        when that one is on a later change's commit; outside one, the newest PASS in its own
        `build/land-<n>.gate.md`. `none` when the base branch names no `[commands] check`; None with
        no covering attempt to read."""
        named = train_names(root, folder)
        base = named[0]["base"] if named else factory._base(root)
        if base is not None and factory._base_check(root, base) is None:
            return "none"
        if named:
            took = _train_took_part(root, named[0], folder.name)
            tip = next((g for g in reversed(took) if g["verdict"] == "PASS"), None)
            if tip is None:
                return None
            if tip["change"] != folder.name:
                return "train"
            return _attempt_kind(tip["exit"], tip.get("scope"))
        path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
        attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
        tip = next((a for a in reversed(attempts) if a["verdict"] == "PASS"), None)
        return _attempt_kind(tip["exit"], tip["scope"]) if tip else None


    def _landed_gate(root: Path, folder: Path) -> str | None:
        """The landing commit's `Sdlc-Landed:` line given `gate=<kind>` (`gate_kind()`), written last,
        any `gate=` before it replaced, by a message-only amend as `_relanded_by_person()` makes, before
        the records are amended in (484 R11). A rerun that finds the field current changes nothing,
        and with no kind to read the line is left as it is. Why not, or None."""
        kind = gate_kind(root, folder)
        message = factory._git(root, "log", "-1", "--format=%B") if kind else None
        line_re = re.compile(rf"^{re.escape(factory.LANDED)}: .*$", re.M)
        found = line_re.search(message or "")
        if found is None:
            return None
        line = GATE_FIELD_RE.sub("", found.group(0)).rstrip() + f" gate={kind}"
        if line == found.group(0):
            return None
        text = message[: found.start()] + line + message[found.end() :]
        done = _git_run(
            root, ["commit", "-q", "--amend", "--only", "--cleanup=whitespace", "-F", "-"],
            input=text.strip() + "\\n",
        )  # fmt: skip
        if done.returncode:
            return f"the landing's gate couldn't be recorded: {done.stderr.strip()[-300:]}"
        return None


    def _untracked_outside(entries: list[tuple[str, str]], folder: Path, root: Path) -> list[str]:'''
    assert old in t; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    grep -n "def _git_run" -A 8 plugins/factory/scripts/landing.py | head -10
Exit: 0
Output:
    2646:def _git_run(
    2647-    root: Path,
    2648-    args: list[str],
    2649-    *,
    2650-    input: str | None = None,
    2651-    env: dict | None = None,
    2652-    binary: bool = False,
    2653-) -> subprocess.CompletedProcess:
    2654-    """The one way `landing.py` starts git (326): `git -C <root> <args>`, its output captured,

### Call 68

Command:
    sed -n 1,80p tests/test_land.py | grep -n "^import\|^from\|^def \|^[a-z_]* = " ; grep -n "^def _git\b\|^def _git(" -A 6 tests/test_land.py
Exit: 0
Output:
    25:import pytest
    26:from factory_helpers import _recorded, git_calls, said_calls
    27:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    28:from train_driver import drive_train
    33:def _load(name: str, path: Path):
    40:factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    41:sdlc = _load("sdlc_for_landing", ROOT / "scripts" / "sdlc.py")
    48:def _in_process(request, monkeypatch) -> None:
    54:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    57:def _git(root: Path, *args: str) -> str:
    64:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    72:def _plugin(root: Path, name: str, version: str) -> None:
    79:def test_the_landing_runs_the_sdlc_of_its_own_version_from_the_clone_or_the_cache(tmp_path):
    57:def _git(root: Path, *args: str) -> str:
    58-    out = subprocess.run(
    59-        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    60-    )
    61-    return out.stdout.strip()
    62-
    63-

### Call 69

Command:
    cat >> tests/test_land.py <<'EOF'


    # ---------------------------------------------------------------- how a landing was gated (484)


    def _landing_commit(tmp_path: Path, check: str | None = "true") -> tuple[Path, Path]:
        """A scratch repo on `main` whose tip is a landing commit (`Sdlc-Landed: by=auto
        impact=minor`) holding change `001-aa`'s folder, its base naming `check` when given."""
        root = tmp_path / "host"
        folder = root / ".sdlc" / "work" / "001-aa"
        (folder / "build").mkdir(parents=True)
        (folder / "intent.md").write_text("---\nid: 001\n---\n", encoding="utf-8")
        if check is not None:
            (root / ".sdlc" / "config.toml").write_text(f'[commands]\ncheck = "{check}"\n', "utf-8")
        _git(root.parent, "init", "-q", "-b", "main", str(root))
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "A change\n\nIt lands.\n\nSdlc-Landed: by=auto impact=minor")
        return root, folder


    def _attempt(exit_: str = "0", scope: str | None = None, verdict: str = "PASS") -> str:
        said = f"Scope: {scope}\n" if scope else ""
        return f"## Attempt 1\n\nVerdict: {verdict}\nCommand: true\n{said}Build: abc\nExit: {exit_}\n"


    def _landed_line(root: Path) -> str:
        return next(x for x in _git(root, "log", "-1", "--format=%B").splitlines()
                    if x.startswith("Sdlc-Landed: "))  # fmt: skip


    @pytest.mark.parametrize(
        ("record", "kind"),
        [(_attempt(), "full"), (_attempt("reused"), "reused"), (_attempt(scope="land_rest"), "rest"),
         (_attempt(verdict="FAIL"), None), (None, None)],
        ids=["full", "reused", "rest", "only-red", "no-record"],
    )  # fmt: skip
    def test_a_landing_outside_a_train_records_its_own_gate(tmp_path, record, kind) -> None:
        """484 R11: outside a train, the newest PASS in the change's own `build/land-<n>.gate.md`
        says `full`, `reused` (`Exit: reused`) or `rest` (`Scope: land_rest`); with none, the line is
        left as it is. A rerun finds the field current and amends nothing."""
        root, folder = _landing_commit(tmp_path)
        if record is not None:
            (folder / "build" / "land-1.gate.md").write_text("GATE: x\n\n" + record, "utf-8")
        assert factory.landing.gate_kind(root, folder) == kind
        assert factory.landing._landed_gate(root, folder) is None
        want = "Sdlc-Landed: by=auto impact=minor" + (f" gate={kind}" if kind else "")
        assert _landed_line(root) == want
        head = _git(root, "rev-parse", "HEAD")
        assert factory.landing._landed_gate(root, folder) is None
        assert _git(root, "rev-parse", "HEAD") == head, "a rerun amends nothing"


    def test_a_landing_with_no_check_records_none(tmp_path) -> None:
        """484 R11: a base branch naming no `[commands] check` gates nothing: `gate=none`."""
        root, folder = _landing_commit(tmp_path, check=None)
        assert factory.landing._landed_gate(root, folder) is None
        assert _landed_line(root) == "Sdlc-Landed: by=auto impact=minor gate=none"


    def test_a_train_landing_records_the_gate_that_covered_it(tmp_path, monkeypatch) -> None:
        """484 R11: in a train, the newest PASS among the gates the change took part in decides:
        `train` when it is on a later change's commit, else its own attempt's kind; a `gate=`
        already there is replaced, and `_relanded_by_person()`'s `by=` rewrite keeps it."""
        root, folder = _landing_commit(tmp_path)
        state = {"base": "main", "by": "person", "changes": {"001-aa": {"relanded": True}}}
        gates = [{"change": "002-bb", "verdict": "PASS", "exit": "0", "scope": "full"}]
        monkeypatch.setattr(factory.landing, "train_names",
                            lambda root, folder: (state, state["changes"]["001-aa"]))  # fmt: skip
        monkeypatch.setattr(factory.landing, "_train_took_part", lambda root, state, name: gates)
        assert factory.landing._landed_gate(root, folder) is None
        assert _landed_line(root) == "Sdlc-Landed: by=auto impact=minor gate=train"
        gates.append({"change": "001-aa", "verdict": "PASS", "exit": "reused", "scope": "full"})
        gates.append({"change": "002-bb", "verdict": "FAIL", "exit": "1", "scope": "full"})
        assert factory.landing._landed_gate(root, folder) is None
        assert _landed_line(root) == "Sdlc-Landed: by=auto impact=minor gate=reused", "replaced"
        assert factory.landing._relanded_by_person(root, folder) is None
        assert _landed_line(root) == "Sdlc-Landed: by=person impact=minor gate=reused", "kept"
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "records_its_own_gate or records_none or covered_it" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    7 passed, 286 deselected in 1.33s

### Call 70

Command:
    cp plugins/factory/scripts/landing.py /tmp/landing484.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    t = t.replace('    kind = gate_kind(root, folder)\n    message =', '    kind = None\n    message =', 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "records_its_own_gate or records_none or covered_it" 2>&1 | tail -1; cp /tmp/landing484.bak plugins/factory/scripts/landing.py; git diff --quiet /tmp/landing484.bak plugins/factory/scripts/landing.py 2>/dev/null; cmp /tmp/landing484.bak plugins/factory/scripts/landing.py && echo restored
Exit: 0
Output:
    5 failed, 2 passed, 286 deselected in 0.99s
    restored

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    # helper
    rep('''def _landed_gate_text(root: Path, name: str) -> str:''', '''def _gate_field(root: Path, name: str) -> str | None:
        """The `gate=` field on landed change `name`'s `Sdlc-Landed:` line (484 R11)."""
        body = _git(root, "log", "-1", "--format=%B", _closes(root)[name])
        return sdlc.metrics.parse_trailers(body)["landed"].get("gate")


    def _landed_gate_text(root: Path, name: str) -> str:''')
    rep('''    assert all(sdlc.factory_records.TRAIN_GATE_RE.match(x) is None
                   for x in lines if x.startswith("REUSED GATE:")), "never read as a GATE: line"  # fmt: skip''',
    '''    assert all(sdlc.factory_records.TRAIN_GATE_RE.match(x) is None
                   for x in lines if x.startswith("REUSED GATE:")), "never read as a GATE: line"  # fmt: skip
        assert _gate_field(root, tree.name) == "reused", "R11: its commit says so"''')
    rep('''    assert f"REUSED GATE: round-1 attempt 1 tree {ran_on[:12]} then {rest}" in record, record''',
    '''    assert f"REUSED GATE: round-1 attempt 1 tree {ran_on[:12]} then {rest}" in record, record
        assert _gate_field(root, tree.name) == "rest", "R11"''')
    rep('''    assert "Command: echo full-ran\\n" in text and "Scope:" not in text and "Reused:" not in text''',
    '''    assert "Command: echo full-ran\\n" in text and "Scope:" not in text and "Reused:" not in text
        assert _gate_field(root, tree.name) == "full", "R11"''')
    rep('''    gated = _gate_attempts(root, own[names[2]], names[2])[0]["build"]
        assert tip_commit.startswith(gated) or gated.startswith(tip_commit), (tip_commit, gated)''',
    '''    gated = _gate_attempts(root, own[names[2]], names[2])[0]["build"]
        assert tip_commit.startswith(gated) or gated.startswith(tip_commit), (tip_commit, gated)
        # 484 R11: the two under the tip were covered by its gate; the tip ran `check` itself.
        assert [_gate_field(root, n) for n in names] == ["train", "train", "full"]''')
    rep('''    code, out, _ = _loop(root, capsys)
        assert (code, out.get("done"), out["landed"]) == (0, True, [tree.name]), out
        assert (out["gates"], out["ungated"]) == (0, why), out''',
    '''    code, out, _ = _loop(root, capsys)
        assert (code, out.get("done"), out["landed"]) == (0, True, [tree.name]), out
        assert (out["gates"], out["ungated"]) == (0, why), out
        assert _gate_field(root, tree.name) == "none", "484 R11"''')
    p.write_text(t)
    EOF
    grep -n "^sdlc = \|^factory = \|metrics" tests/test_train.py | head -5
Exit: 0
Output:
    46:sdlc = _load("sdlc_for_train", ROOT / "scripts" / "sdlc.py")
    47:factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    1088:    each `sha` its `Close`'s parent, each intent shipped with its metrics from its `Close`
    1117:        assert r["metrics"] and "coverage" in r["metrics"], r["metrics"]
    4925:    return sdlc.metrics.parse_trailers(body)["landed"].get("gate")

### Call 72

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "reuses_its_round_gate or round_scope or green_train_of_three or no_check_says or land_rest" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: 174 git calls in 7 steps
    E       assert 174 <= 156
    E        +  where 174 = sum([27, 27, 27, 16, 23, 27, ...])
    1 failed, 6 passed in 20.30s

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    tree = Path(where)
        folder = tree / factory.work_rel(tree) / name
        for other in train_live(state):
            there = state["changes"][other].get("worktree")
            if not there or build_due(Path(there), base):
                return None
        if mine.get("conflict") or mine.get("replayed") or (folder / "runs" / "land-resolved").exists():
            return None
        commands = {"full": factory._base_command(tree, base, "check"),
                    "round": factory._base_command(tree, base, "round_check")}  # fmt: skip
        register, own = factory.INBOX.as_posix(), f"{factory.work_rel(tree)}/{name}/"
        for origin, path in _round_sources(folder):
            if not factory.vouched(tree, folder, path):
                continue
            attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
            for i in range(len(attempts), 0, -1):
                attempt = attempts[i - 1]
                if not attempt["worktree"]:
                    continue
                paths = factory._git_z(tree, "diff-tree", "-r", "--name-only", "-z", "--no-renames",
                                       attempt["worktree"], stacked)  # fmt: skip
                if paths is None or any(p != register and not p.startswith(own) for p in paths):
                    continue
                # The newest attempt on the tree that lands decides: an older PASS never overrules it.
                if attempt["verdict"] != "PASS" or attempt["exit"] == "reused":
                    return None
                if attempt["command"] is None or attempt["command"] != commands.get(attempt["scope"]):
                    return None
                return {"from": origin, "attempt": i, "tree": attempt["worktree"],
                        "scope": attempt["scope"], "command": attempt["command"],
                        "changed": attempt["changed"]}  # fmt: skip
        return None'''
    new = '''    tree = Path(where)
        folder = tree / factory.work_rel(tree) / name
        if mine.get("conflict") or mine.get("replayed") or (folder / "runs" / "land-resolved").exists():
            return None
        # The cheap tests first, git asked nothing for a change with no round gate on its tree (326).
        found = _matching_attempt(tree, folder, name, stacked)
        if found is None or found["verdict"] != "PASS" or found["exit"] == "reused":
            return None
        key = "check" if found["scope"] == "full" else "round_check"
        if found["command"] is None or found["command"] != factory._base_command(tree, base, key):
            return None
        for other in train_live(state):
            there = state["changes"][other].get("worktree")
            if not there or build_due(Path(there), base):
                return None
        return {k: found[k] for k in ("from", "attempt", "tree", "scope", "command", "changed")}


    def _matching_attempt(tree: Path, folder: Path, name: str, stacked: str) -> dict | None:
        """The newest attempt of change `name`'s vouched round and patch gate records whose
        `Worktree:` tree git still holds and differs from commit `stacked` only in the register and the
        change's own folder, with its `from` and `attempt` and its tree as `tree`; None with none.
        The newest on the tree that lands decides: an older PASS never overrules it (484 R2 d)."""
        register, own = factory.INBOX.as_posix(), f"{factory.work_rel(tree)}/{name}/"
        for origin, path in _round_sources(folder):
            attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
            if not any(a["worktree"] for a in attempts) or not factory.vouched(tree, folder, path):
                continue
            for i in range(len(attempts), 0, -1):
                attempt = attempts[i - 1]
                if not attempt["worktree"]:
                    continue
                paths = factory._git_z(tree, "diff-tree", "-r", "--name-only", "-z", "--no-renames",
                                       attempt["worktree"], stacked)  # fmt: skip
                if paths is None or any(p != register and not p.startswith(own) for p in paths):
                    continue
                return {**attempt, "from": origin, "attempt": i, "tree": attempt["worktree"]}
        return None'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "green_train_of_three" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: 172 git calls in 7 steps
    E       assert 172 <= 156
    E        +  where 172 = sum([27, 27, 27, 14, 23, 27, ...])
    1 failed in 6.67s

### Call 74

Command:
    rm -rf /tmp/base484 && mkdir -p /tmp/base484 && git archive HEAD | tar -x -C /tmp/base484 && cd /tmp/base484 && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    t = t.replace('    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"', '    assert False, counted')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "green_train_of_three" 2>&1 | grep -E "^E  " | head -3
Exit: 0
Output:
    E       AssertionError: [27, 27, 27, 14, 17, 22, ...]
    E       assert False
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate

### Call 75

Command:
    cd /tmp/base484 && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "green_train_of_three" -vv 2>&1 | grep -E "AssertionError: \[" | head -2; cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    t = t.replace('    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"', '    assert sum(counted) <= STEP_GIT_BOUND, f"{counted} git calls in {len(counted)} steps"')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "green_train_of_three" -vv 2>&1 | grep -E "AssertionError: \[" | head -2
Exit: 0
Output:
    E       AssertionError: [27, 27, 27, 14, 17, 22, ...]
    E       AssertionError: [27, 27, 27, 14, 23, 27, 27] git calls in 7 steps

### Call 76

Command:
    grep -rn "STEP_GIT_BOUND\s*=" -B 8 tests/ | head -20
Exit: 0
Output:
    tests/test_train.py-5624-    assert runs["off"] == runs["on"]
    tests/test_train.py-5625-
    tests/test_train.py-5626-
    tests/test_train.py-5627-# The git calls the steps a driven train of three takes (`land`, `gate --land`, `land --close`)
    tests/test_train.py-5628-# start in this process, at most: measured at 149 with the step memos (326 R6, notes.md), and at
    tests/test_train.py-5629-# 395 with `git_memo` stood out; 146 on the base branch before 388, 142 with every command's memo
    tests/test_train.py-5630-# and the base's `factory.toml` read once a commit (388 R9, its notes.md), the bound that plus 10%.
    tests/test_train.py-5631-# Still 142 with 407's cuts to the readings, so left as it was (407's notes.md, `## Bounds`).
    tests/test_train.py:5632:STEP_GIT_BOUND = 156

### Call 77

Command:
    cp tests/test_train.py /tmp/test_train484.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    old = '''            try:
                    return real(*args, **kwargs)
                finally:
                    counted.append(len(calls) - start)'''
    new = '''            try:
                    return real(*args, **kwargs)
                finally:
                    counted.append(len(calls) - start)
                    if name == "cmd_land_close":
                        print("CLOSE", [" ".join(map(str, c))[-90:] for c in calls[start:]], file=__import__("sys").stderr)'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "green_train_of_three" 2>&1 | grep "^CLOSE" | head -1 | tr ',' '\n' | head -40; cp /tmp/test_train484.bak tests/test_train.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 78

Command:
    grep -n "def git_calls" -A 25 tests/factory_helpers.py | head -35
Exit: 0
Output:
    90-    counted too, every git process the stretch starts (385 R11)."""
    91-    calls: list[tuple[str, ...]] = []
    92-    real = subprocess.run
    93-
    94-    def run(argv, *args, **kwargs):
    95-        mine = children or not in_process.inside()
    96-        if mine and isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
    97-            calls.append(tuple(str(a) for a in argv[1:]))
    98-        return real(argv, *args, **kwargs)
    99-
    100-    monkeypatch.setattr(subprocess, "run", run)
    101-    return calls
    102-
    103-
    104-def _change(
    105-    tmp_path: Path,
    106-    tier: int = 2,
    107-    stage: str = "design",
    108-    branch: str = NAME,
    109-    config: str | None = None,

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    old = '''            try:
                    return real(*args, **kwargs)
                finally:
                    counted.append(len(calls) - start)'''
    new = '''            try:
                    return real(*args, **kwargs)
                finally:
                    counted.append(len(calls) - start)
                    if name == "cmd_land_close":
                        with open("/tmp/close484.txt", "a") as f:
                            f.write("CLOSE\\n" + "\\n".join(" ".join(c[2:])[:100] for c in calls[start:]) + "\\n")'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    rm -f /tmp/close484.txt; uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "green_train_of_three" >/dev/null 2>&1; cp /tmp/test_train484.bak tests/test_train.py; awk '/CLOSE/{n++} n==3' /tmp/close484.txt
Exit: 0
Output:
    rev-parse --verify -q main
    show main:.sdlc/config.toml
    ls-files --cached --others --exclude-standard
    merge-base main HEAD
    diff --name-only -z --no-renames 4da558927821d22e63c84db7f519538eaa4d49ed
    ls-files -z --others --exclude-standard
    worktree list --porcelain
    rev-parse refs/heads/main
    rev-parse HEAD
    merge-base --is-ancestor 725016e12bebb65e872e7dfb670e9a344bab3ca8 725016e12bebb65e872e7dfb670e9a344b
    merge-base --is-ancestor ea21662a30abd220b802246b72aa66d9a8568264 c020b44ed558585cfe04d8eab5cde3800b
    status --porcelain -z --untracked-files=all
    --literal-pathspecs add -- .sdlc/work/003-cc/
    commit -q --amend --no-edit
    rebase -q --onto refs/heads/main ffd1b84b787b76eafb3dc3091bafdb82d2700c1f
    rev-parse refs/heads/main
    log -1 --format=%s abbbd783f5f679f1c7c66556ea867a94c0d7fc06
    rev-parse --path-format=absolute --git-common-dir
    worktree list --porcelain
    rev-parse --verify -q main

### Call 80

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old)
        t = t.replace(old, new)
    rep('''    if why := _relanded_by_person(root, folder):
            return _close_stopped(root, folder, why)
        if why := _landed_gate(root, folder):
            return _close_stopped(root, folder, why)
    ''', '''    if why := _relanded_by_person(root, folder):
            return _close_stopped(root, folder, why)
    ''')
    rep('''            return _close_stopped(root, folder, why)
            if why := _amend_record(root, folder):
                return _close_stopped(root, folder, why, _amend_plain(why, num))
        else:''', '''            return _close_stopped(root, folder, why)
            if why := _landed_gate(root, folder):
                return _close_stopped(root, folder, why, _amend_plain(why, num))
        else:''')
    rep('''            _train_followed(root, state, tip)
            if why := _amend_record(root, folder):
                return _close_stopped(root, folder, why, _amend_plain(why, num))''', '''            _train_followed(root, state, tip)
            if why := _landed_gate(root, folder):
                return _close_stopped(root, folder, why, _amend_plain(why, num))''')
    # _amend_record gains message
    rep('''def _amend_record(root: Path, folder: Path, also: list[str] = ()) -> str | None:''',
    '''def _amend_record(
        root: Path, folder: Path, also: list[str] = (), message: str | None = None
    ) -> str | None:''')
    rep('''    untracked path outside the folder that the base branch ignores is not counted at all
        (`_base_ignored()`, 405): it can never land, and stays where it is. A tracked one always
        counts."""''', '''    untracked path outside the folder that the base branch ignores is not counted at all
        (`_base_ignored()`, 405): it can never land, and stays where it is. A tracked one always
        counts. With `message`, the commit's message becomes it in the same amend, or in one of its
        own with nothing to amend in (`_landed_gate()`, 484 R11)."""''')
    rep('''    if dirty:
            if f"\\n{factory.LANDED}: " not in "\\n" + (
                factory._git(root, "log", "-1", "--format=%B") or ""
            ):
                return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
            _stage(root, rel, *also)
            if factory._git(root, "commit", "-q", "--amend", "--no-edit") is None:
                return "the landing's record couldn't be added to the commit"
        return None''', '''    if dirty or message:
            if f"\\n{factory.LANDED}: " not in "\\n" + (
                factory._git(root, "log", "-1", "--format=%B") or ""
            ):
                return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
        if message:
            if dirty:
                _stage(root, rel, *also)
            how = [] if dirty else ["--only"]
            done = _git_run(root, ["commit", "-q", "--amend", *how, "--cleanup=whitespace", "-F", "-"],
                            input=message)  # fmt: skip
            if done.returncode:
                return "the landing's record couldn't be added to the commit"
        elif dirty:
            _stage(root, rel, *also)
            if factory._git(root, "commit", "-q", "--amend", "--no-edit") is None:
                return "the landing's record couldn't be added to the commit"
        return None''')
    rep('''def _landed_gate(root: Path, folder: Path) -> str | None:
        """The landing commit's `Sdlc-Landed:` line given `gate=<kind>` (`gate_kind()`), written last,
        any `gate=` before it replaced, by a message-only amend as `_relanded_by_person()` makes, before
        the records are amended in (484 R11). A rerun that finds the field current changes nothing,
        and with no kind to read the line is left as it is. Why not, or None."""
        kind = gate_kind(root, folder)
        message = factory._git(root, "log", "-1", "--format=%B") if kind else None
        line_re = re.compile(rf"^{re.escape(factory.LANDED)}: .*$", re.M)
        found = line_re.search(message or "")
        if found is None:
            return None
        line = GATE_FIELD_RE.sub("", found.group(0)).rstrip() + f" gate={kind}"
        if line == found.group(0):
            return None
        text = message[: found.start()] + line + message[found.end() :]
        done = _git_run(
            root, ["commit", "-q", "--amend", "--only", "--cleanup=whitespace", "-F", "-"],
            input=text.strip() + "\\n",
        )  # fmt: skip
        if done.returncode:
            return f"the landing's gate couldn't be recorded: {done.stderr.strip()[-300:]}"
        return None''', '''def _landed_gate(root: Path, folder: Path) -> str | None:
        """`land --close`'s amend of the landing's record into its commit (`_amend_record()`), its
        `Sdlc-Landed:` line given `gate=<kind>` (`gate_kind()`) in the same amend, written last, any
        `gate=` before it replaced, the line's other keys as they were (484 R11). Read after the
        train's record is written, so git is asked nothing it wasn't already (326). A rerun that finds
        the field current changes nothing it wouldn't have, and with no kind to read the line is left
        as it is. Why not, or None."""
        kind = gate_kind(root, folder)
        message = factory._git(root, "log", "-1", "--format=%B") if kind else None
        found = re.search(rf"^{re.escape(factory.LANDED)}: .*$", message or "", re.M)
        text = None
        if found is not None:
            line = GATE_FIELD_RE.sub("", found.group(0)).rstrip() + f" gate={kind}"
            if line != found.group(0):
                text = (message[: found.start()] + line + message[found.end() :]).strip() + "\\n"
        return _amend_record(root, folder, message=text)''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "records_its_own_gate or records_none or covered_it" 2>&1 | tail -1; uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "green_train_of_three" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    7 passed, 286 deselected in 1.06s
    E       AssertionError: [27, 27, 27, 14, 18, 22, 22] git calls in 7 steps
    E       assert 157 <= 156
    E        +  where 157 = sum([27, 27, 27, 14, 18, 22, ...])

### Call 81

Command:
    cp tests/test_train.py /tmp/test_train484.bak && python3 - <<'EOF'
    from pathlib import Path
    for root in ("", "/tmp/base484/"):
        p = Path(root + "tests/test_train.py"); t = p.read_text()
        old = '''            try:
                    return real(*args, **kwargs)
                finally:
                    counted.append(len(calls) - start)'''
        tag = "new" if not root else "base"
        new = f'''            try:
                    return real(*args, **kwargs)
                finally:
                    counted.append(len(calls) - start)
                    if name == "cmd_land_close":
                        with open("/tmp/close484.{tag}.txt", "a") as f:
                            f.write("CLOSE\\n" + "\\n".join(" ".join(c[2:])[:60] for c in calls[start:]) + "\\n")'''
        assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    rm -f /tmp/close484.*.txt; uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "green_train_of_three" >/dev/null 2>&1; cp /tmp/test_train484.bak tests/test_train.py; (cd /tmp/base484 && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "green_train_of_three" >/dev/null 2>&1); diff <(awk '/CLOSE/{n++} n==1' /tmp/close484.base.txt | sed 's/[0-9a-f]\{40\}/SHA/g') <(awk '/CLOSE/{n++} n==1' /tmp/close484.new.txt | sed 's/[0-9a-f]\{40\}/SHA/g')
Exit: 0
Output:
    (eval):19: no matches found: /tmp/close484.*.txt
    9,10c9,11
    < merge-base --is-ancestor fea6874c316fb2f4a8ce128ea585874222e
    < merge-base --is-ancestor fea6874c316fb2f4a8ce128ea585874222e
    ---
    > merge-base --is-ancestor 14891da6cae87a7084c5ddfe198134ae360
    > merge-base --is-ancestor 14891da6cae87a7084c5ddfe198134ae360
    > show main:.sdlc/config.toml
    13c14
    < commit -q --amend --no-edit
    ---
    > commit -q --amend --cleanup=whitespace -F -

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    `build/land-<n>.gate.md`. `none` when the base branch names no `[commands] check`; None with
        no covering attempt to read."""
        named = train_names(root, folder)
        base = named[0]["base"] if named else factory._base(root)
        if base is not None and factory._base_check(root, base) is None:
            return "none"
        if named:
            took = _train_took_part(root, named[0], folder.name)
            tip = next((g for g in reversed(took) if g["verdict"] == "PASS"), None)
            if tip is None:
                return None
            if tip["change"] != folder.name:
                return "train"
            return _attempt_kind(tip["exit"], tip.get("scope"))
        path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
        attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
        tip = next((a for a in reversed(attempts) if a["verdict"] == "PASS"), None)
        return _attempt_kind(tip["exit"], tip["scope"]) if tip else None'''
    new = '''    `build/land-<n>.gate.md`. With none, `none` when the base branch names no `[commands] check`
        (asked only then, 326), else None: no covering attempt to read."""
        named = train_names(root, folder)
        if named:
            took = _train_took_part(root, named[0], folder.name)
            tip = next((g for g in reversed(took) if g["verdict"] == "PASS"), None)
            if tip is not None:
                mine = tip["change"] == folder.name
                return _attempt_kind(tip["exit"], tip.get("scope")) if mine else "train"
        else:
            path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
            attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
            tip = next((a for a in reversed(attempts) if a["verdict"] == "PASS"), None)
            if tip is not None:
                return _attempt_kind(tip["exit"], tip["scope"])
        base = named[0]["base"] if named else factory._base(root)
        return "none" if base is not None and factory._base_check(root, base) is None else None'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "records_its_own_gate or records_none or covered_it" 2>&1 | tail -1; uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "green_train_of_three or reuses_its_round_gate or round_scope or no_check_says or land_rest" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    7 passed, 286 deselected in 0.90s
    7 passed in 20.72s

### Call 83

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    old = 'f"{counted} git calls in {len(counted)} steps"'
    assert old in t
    t = t.replace(old, 'f"{sum(counted)} git calls in {len(counted)} steps"'); p.write_text(t)
    EOF
    git diff tests/test_train.py | grep -n "counted" ; grep -n "close484" tests/test_train.py; echo ok
Exit: 0
Output:
    ok

### Call 84

Command:
    grep -n "impact=minor proposed\|landed\"\]\[\"by\"\]\|\[\"landed\"\]" tests/test_metrics.py | head -5
Exit: 0
Output:
    1050:    assert tip["landed"]["by"] == "autopilot"
    1072:    tip = metrics.parse_trailers("Sdlc-Landed: by=person impact=minor proposed=major unreviewed=2")
    1073:    assert tip["landed"] == {
    1080:    assert unset["landed"] == {"by": "person", "impact": "patch", "proposed": "unset"}

### Call 85

Command:
    sed -n 1066,1085p tests/test_metrics.py
Exit: 0
Output:
    def test_sdlc_landed_reads_back_impact_and_proposed() -> None:
        """275 R5: a landing whose person changed the impact says so on `Sdlc-Landed`, `impact=` and
        `proposed=` before any `unreviewed=`, read back as fields of `landed`, and the module's
        contract documents both."""
        tip = metrics.parse_trailers("Sdlc-Landed: by=person impact=minor proposed=major unreviewed=2")
        assert tip["landed"] == {
            "by": "person",
            "impact": "minor",
            "proposed": "major",
            "unreviewed": 2,
        }
        unset = metrics.parse_trailers("Sdlc-Landed: by=person impact=patch proposed=unset")
        assert unset["landed"] == {"by": "person", "impact": "patch", "proposed": "unset"}
        doc = " ".join(metrics.__doc__.split())
        assert "`impact=<part>`" in doc and "`proposed=<part|unset>`" in doc, "documented"


    @pytest.mark.parametrize("unreviewed", [2, "unknown"])

### Call 86

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_metrics.py"); t = p.read_text()
    anchor = '''@pytest.mark.parametrize("unreviewed", [2, "unknown"])'''
    new = '''@pytest.mark.parametrize("kind", ["full", "reused", "rest", "train", "none"])
    def test_sdlc_landed_reads_back_how_it_was_gated(kind) -> None:
        """484 R11: `gate=<kind>`, last on `Sdlc-Landed`, reads back as `landed["gate"]` as written,
        beside the line's other fields; a line without it has no `gate`, and the module's contract
        names all five kinds and says a line without it is unknown, never a gate."""
        tip = metrics.parse_trailers(f"Sdlc-Landed: by=auto impact=minor proposed=major gate={kind}")
        assert tip["landed"] == {"by": "auto", "impact": "minor", "proposed": "major", "gate": kind}
        assert "gate" not in metrics.parse_trailers("Sdlc-Landed: by=person")["landed"]
        doc = " ".join(metrics.__doc__.split())
        assert "`gate=<kind>`" in doc, "documented"
        for word in ("`full`", "`reused`", "`rest`", "`train`", "`none`", "unknown, never a gate"):
            assert word in doc, word


    ''' + anchor
    assert t.count(anchor) == 1; t = t.replace(anchor, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_metrics.py -k "how_it_was_gated" 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_metrics.py::test_sdlc_landed_reads_back_how_it_was_gated[none]
    5 failed, 264 deselected in 0.40s

### Call 87

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_metrics.py -k "how_it_was_gated or landed" 2>&1 | tail -1
Exit: 0
Output:
    9 passed, 260 deselected in 0.10s

### Call 88

Command:
    sed -n 5700,5790p tests/test_retro.py; grep -n "^def _factory_change\|^def _landed\|^def _pipeline_window\|^def _closed_factory\|def _with_records" tests/test_retro.py | head
Exit: 0
Output:
        """175 R8: the landings `Sdlc-Landed` says left paths no review read, by its `unreviewed=`:
        a count above 0, `unknown`, or 0; a landing from before the field is missing."""
        root = _repo(tmp_path)
        for i, landed in enumerate(("by=auto unreviewed=3", "by=person unreviewed=unknown",
                                    "by=auto unreviewed=0", "by=person"), 1):  # fmt: skip
            _factory(root, f"00{i}-landing", {"decision.md": READY}, own=(f"Sdlc-Landed: {landed}",))
        _close(root, "005-by-hand")
        out = _pipeline(root)["unreviewed"]
        assert {k: out[k] for k in ("with_paths", "paths", "unknown", "none", "n")} == {
            "with_paths": 1, "paths": 3, "unknown": 1, "none": 1, "n": 3,
        }  # fmt: skip
        assert out["missing_because"] == {"unreviewed not recorded": 1}


    def test_retro_prints_each_changes_pipeline_only_with_metrics(tmp_path: Path, capsys) -> None:
        """175 R11: `pipeline.changes` is each change's own figures, printed only with `--metrics`."""
        root = _repo(tmp_path)
        _factory(root, "001-reopen-drafts", {"decision.md": READY,
                 "build/round-1.gate.md": _gate_file(("PASS", 1, 0))})  # fmt: skip
        sdlc.retro.cmd_retro(root)

### Call 89

Command:
    grep -n "^def _factory\b\|^def _factory(\|^def _gate_file\|^def _pipeline(\|^def _land_step\|^def _close(" -A 25 tests/test_retro.py | head -120
Exit: 0
Output:
    5578-    per-change figure."""
    5579-    found = []
    5580-    if isinstance(value, dict):
    5581-        for k, v in value.items():
    5582-            if k in ("n", "rate", "share", "median", "p85", "per_change"):
    5583-                found.append((path, k, v))
    5584-            found += _nulls_and_ns(v, (*path, k))
    5585-    return found
    5586-
    5587-
    5588-def test_pipeline_is_null_with_no_factory_change(tmp_path: Path) -> None:
    5589-    """175 R1, R12: a window of changes built by hand: every `n` 0 and every rate, share, median
    5590-    or percentile null, never 0; no `mends`, which `autonomy.spurious_stops` counts."""
    5591-    root = _repo(tmp_path)
    5592-    _close(root, "001-keep-one-draft")
    5593-    _close(root, "002-draft-titles", own=("Sdlc-Landed: by=person",))
    5594-    out = _pipeline(root)
    5595-    assert (out["factory"], out["by_hand"]) == (0, 2)
    5596-    for key in ("gates", "red_gate", "landing", "depth", "unreviewed"):
    5597-        assert key in out, key

### Call 90

Command:
    grep -n "Sdlc-Lead: lead=" tests/test_retro.py | head -3; grep -n "^def _part\|^def _report" -A 6 tests/test_retro.py | head -16
Exit: 0
Output:
    4520:        "Sdlc-Lead: lead=30 source=git",
    6126:        root, "001-reopen-drafts", trailers=("Sdlc-Mode: manual", "Sdlc-Lead: lead=30 source=git")
    6143:    _close(root, "001-reopen-drafts", trailers=(*FACTORY, "Sdlc-Lead: lead=30 source=git"))
    6272:def _part(text: str, heading: str) -> str:
    6273-    return text.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]
    6274-
    6275-
    6276-def _factory_window(root: Path) -> None:
    6277-    _factory(root, "001-reopen-drafts", {"decision.md": READY})
    6278-    _close(root, "002-draft-titles", trailers=("Sdlc-Mode: manual",))
    --
    6281:def _report(root: Path) -> str:
    6282-    return sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    6283-
    6284-
    6285-def test_the_report_s_sections_come_in_order(tmp_path: Path) -> None:
    6286-    """184 R1: the template's `##` sections, in order, each with its one placeholder, and none
    6287-    left in the report."""

### Call 91

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py"); t = p.read_text()
    anchor = "def test_round_check_misses_need_a_scoped_change(tmp_path: Path) -> None:"
    new = '''def _land_gate(seconds: float | None, scope: str | None = None) -> str:
        """A landing gate record of one PASS: one that ran `seconds`, a `land_rest` run with `scope`,
        or, with `seconds` None, a reused PASS that ran nothing (484 R3)."""
        said = f"Scope: {scope}\\n" if scope else ""
        if seconds is None:
            said += "Reused: round-1 attempt 1, tree 0123456789abcdef\\n"
        ran = "Exit: reused\\n" if seconds is None else f"Exit: 0\\nSeconds: {seconds}\\nWaited: 0.0\\n"
        return (f"GATE: PASS\\n\\n## Attempt 1\\n\\nVerdict: PASS\\nCommand: true\\n{said}Build: abc123\\n"
                f"{ran}Tree: unchanged\\n\\nLast 80 lines of its output:\\n\\n    Seconds: 999\\n")


    def test_the_pipeline_counts_how_landings_were_gated(tmp_path: Path) -> None:
        """484 R12: over the changes a factory landing made, each `gate=` kind and `unknown` for a
        line without one; `alone`, the landed changes in a train of one, of those with a train line;
        the landing gate attempts that ran, `check`'s and `land_rest`'s seconds apart, a reused one
        adding none (R10); `saved_s`, the estimate; and `ready_wait` split between changes that landed
        alone and in trains of two or more. A change built by hand counts nowhere. The report prints
        one line from it under the landing figures."""
        root = _repo(tmp_path)
        window = [
            ("001-full", "by=auto gate=full", "1 of 1", _land_gate(300.0), 10),
            ("002-reused", "by=person gate=reused", "1 of 1", _land_gate(None), 4),
            ("003-rest", "by=auto gate=rest", "1 of 1", _land_gate(100.0, "land_rest"), 6),
            ("004-under", "by=auto gate=train", "1 of 2", None, 30),
            ("005-tip", "by=auto gate=full", "2 of 2", _land_gate(500.0), 50),
            ("006-ungated", "by=autopilot gate=none", "1 of 1", None, 8),
            ("007-before", "by=person", None, None, 90),
        ]
        for name, landed, train, gate, wait in window:
            files = {"decision.md": READY, "runs/land-step.md": _land_step()}
            if train:
                files["runs/land-train.md"] = f"# {name} — landing train\\n\\nTRAIN: {train}\\n"
            if gate:
                files["build/land-1.gate.md"] = gate
            lead = (f"Sdlc-Lead: lead=100 queued=1 agents=1 idle=1 ready_wait={wait} landing=1 "
                    "source=git")  # fmt: skip
            _factory(root, name, files, own=(f"Sdlc-Landed: {landed}",), trailers=(lead,))
        _close(root, "008-by-hand")
        out = _pipeline(root)
        gated = out["landing"]["gated"]
        assert gated["kinds"] == {"full": 2, "reused": 1, "rest": 1, "train": 1, "none": 1,
                                  "unknown": 1, "n": 7}  # fmt: skip
        assert gated["alone"] == {"changes": 4, "n": 6}
        assert gated["seconds"] == {"check": {"median": 400.0, "n": 2},
                                    "land_rest": {"median": 100.0, "n": 1}}  # fmt: skip
        assert gated["saved_s"] == {"estimate": 700.0, "n": 2}, "reused x 400 + rest x (400 - 100)"
        assert gated["ready_wait"] == {"alone": {"median": 7.0, "n": 4},
                                       "trains": {"median": 40.0, "n": 2}}  # fmt: skip
        assert out["gates"]["window"]["land"]["seconds"]["n"] == 3, "R10: a reused attempt adds none"
        [rest] = sdlc.factory_records.read_gate_attempts(_land_gate(100.0, "land_rest"))
        assert (rest["scope"], rest["seconds"]) == ("land_rest", 100.0), "R10: never full"
        [reused] = sdlc.factory_records.read_gate_attempts(_land_gate(None))
        assert reused["seconds"] is None
        speed = _part(_report(root), "Speed")
        assert ("- Landings gated: full 2, reused 1, rest 1, train 1, none 1, unknown 1, of 7; alone "
                "4 of 6; landing gates ran check median 400s (2), land_rest median 100s (1); saved "
                "about 700s (an estimate); ready and waiting alone median 7 (4), in trains median 40 "
                "(2).") in speed, speed  # fmt: skip


    def test_landings_gated_is_null_with_nothing_to_count(tmp_path: Path) -> None:
        """484 R12: with no factory landing, every count is 0 and every median and the estimate
        null, never 0."""
        root = _repo(tmp_path)
        _factory(root, "001-unlanded", {"decision.md": READY})
        gated = _pipeline(root)["landing"]["gated"]
        assert gated["kinds"]["n"] == 0 and gated["alone"] == {"changes": 0, "n": 0}
        assert gated["seconds"]["check"] == {"median": None, "n": 0}
        assert gated["saved_s"] == {"estimate": None, "n": 0}
        assert gated["ready_wait"]["alone"] == {"median": None, "n": 0}


    ''' + anchor
    assert t.count(anchor) == 1; t = t.replace(anchor, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py -k "how_landings_were_gated or gated_is_null" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       KeyError: 'gated'
    E       KeyError: 'gated'
    2 failed, 400 deselected in 4.47s

### Call 92

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    `GATE:` line of `LAND_TRAIN` as `(prefix, verdict, commit, file)`; `accepts`, the landing's''',
    '''    `GATE:` line of `LAND_TRAIN` as `(prefix, verdict, commit, file)`, and `train_size`, the `n` of
        its `TRAIN: k of n` line (None without one, 484 R12); `accepts`, the landing's''')
    rep('''    train = [
            (int(m.group(1)), m.group(2), m.group(3), m.group(4))
            for m in map(TRAIN_GATE_RE.match, (show(LAND_TRAIN.as_posix()) or "").splitlines())
            if m
        ]''', '''    train_text = (show(LAND_TRAIN.as_posix()) or "").splitlines()
        train = [
            (int(m.group(1)), m.group(2), m.group(3), m.group(4))
            for m in map(TRAIN_GATE_RE.match, train_text)
            if m
        ]
        size = next((int(m.group(2)) for m in map(TRAIN_RE.match, train_text) if m), None)''')
    rep('''        "moves": land["moves"] if land else None, "ejections": ejections, "train_gates": train,''',
    '''        "moves": land["moves"] if land else None, "ejections": ejections, "train_gates": train,
            "train_size": size,''')
    p.write_text(t)

    p = Path("scripts/metrics.py"); t = p.read_text()
    old = '''What each kind of heavy factory step used of the machine, on lines of their own (360):'''
    assert t.count(old) == 1
    p.write_text(t)
    EOF
    grep -n "^READY_CAUSES\|^LEAD_PARTS" scripts/metrics.py
Exit: 0
Output:
    1923:LEAD_PARTS = ("queued", "agents", "idle", "ready_wait", "landing")
    1972:READY_CAUSES = ("checks", "asked", "train", "pool", "memory", "gate", "slot", "rest")

### Call 93

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py"); t = p.read_text()
    old = '''LEAD_PARTS = ("queued", "agents", "idle", "ready_wait", "landing")'''
    new = '''LEAD_PARTS = ("queued", "agents", "idle", "ready_wait", "landing")
    # How a landing was gated, `Sdlc-Landed`'s `gate=` (484 R11): the factory's `landing.GATE_KINDS`,
    # pinned to it by `tests/test_land.py`.
    LANDED_GATES = ("full", "reused", "rest", "train", "none")'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)

    p = Path("scripts/retro.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    landings = [c for c in window if by_landing(c)]
        said = [c["rec"]["landed"]["unreviewed"] for c in landings if recorded(c)]''',
    '''    landings = [c for c in window if by_landing(c)]
        gated = _gated(window, landings)
        said = [c["rec"]["landed"]["unreviewed"] for c in landings if recorded(c)]''')
    rep('''            "conflicts": {
                    "landing": sum(c["resolves"] for c in lands),
                    "ship": sum(c["conflicts"] for c in lands),
                },
            },''', '''            "conflicts": {
                    "landing": sum(c["resolves"] for c in lands),
                    "ship": sum(c["conflicts"] for c in lands),
                },
                "gated": gated,
            },''')
    rep('''def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None) -> dict:''',
    '''def _figure(values: list) -> dict:
        """`values`' median and how many: `{"median", "n"}`, the median null with none."""
        return {"median": _median(values), "n": len(values)}


    def _gated(window: list[dict], landings: list[dict]) -> dict:
        """How the window's landings were gated (484 R12), from history alone: `kinds`, each of
        `metrics.LANDED_GATES` and `unknown` (a `Sdlc-Landed` without `gate=`, every landing from
        before) over `landings`, the changes a factory landing made; `alone`, the landed changes in a
        train of one (`TRAIN: 1 of 1`) of those with a train line, a train whose mate was ejected not
        among them; `seconds`, the median seconds of the landing gate attempts that ran, `check`'s and
        `land_rest`'s apart; `saved_s`, an estimate: `reused` times `check`'s median, plus `rest`
        times `check`'s less `land_rest`'s, null when a median it needs is unknown; and `ready_wait`'s
        median for the changes that landed alone and in trains of two or more, from `Sdlc-Lead`."""
        kinds = dict.fromkeys((*sdlc.metrics.LANDED_GATES, "unknown"), 0)
        for c in landings:
            kind = (c["rec"].get("landed") or {}).get("gate")
            kinds[kind if kind in kinds and kind != "unknown" else "unknown"] += 1
        sized = [c for c in window if c["counts"] is not None and c["counts"]["landed"]
                 and c["counts"].get("train_size") is not None]  # fmt: skip
        ran = [g for c in sized + [c for c in window if c not in sized and c["counts"]
                                   and c["counts"]["landed"]]
               for g in c["counts"]["gates"] if g["kind"] == "land" and g["seconds"] is not None]  # fmt: skip
        check = [g["seconds"] for g in ran if g["scope"] != "land_rest"]
        rest = [g["seconds"] for g in ran if g["scope"] == "land_rest"]
        full, part = _median(check), _median(rest)
        used = kinds["reused"] + kinds["rest"]
        if full is None or (kinds["rest"] and part is None):
            saved = None
        else:
            saved = kinds["reused"] * full + kinds["rest"] * (full - (part or 0))

        def waits(group: list[dict]) -> list:
            leads = [((c["rec"].get("metrics") or {}).get("lead") or {}) for c in group]
            return [lead["ready_wait"] for lead in leads
                    if isinstance(lead.get("ready_wait"), (int, float))]  # fmt: skip

        alone = [c for c in sized if c["counts"]["train_size"] == 1]
        trains = [c for c in sized if c["counts"]["train_size"] >= 2]
        return {
            "kinds": {**kinds, "n": len(landings)},
            "alone": {"changes": len(alone), "n": len(sized)},
            "seconds": {"check": _figure(check), "land_rest": _figure(rest)},
            "saved_s": {"estimate": saved, "n": used},
            "ready_wait": {"alone": _figure(waits(alone)), "trains": _figure(waits(trains))},
        }


    def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None) -> dict:''')
    rep('''        f"- Conflicts: {land['conflicts']['landing']} at landing, {land['conflicts']['ship']} at "
            "ship.",''', '''        f"- Conflicts: {land['conflicts']['landing']} at landing, {land['conflicts']['ship']} at "
            "ship.",
            *_gated_text(land.get("gated")),''')
    rep('''def _group_name(group: str) -> str:''', '''def _gated_text(gated: dict | None) -> list[str]:
        """The `Landings gated:` line (484 R12), each figure with its `n`; none for a report from
        before it was counted."""
        if not gated:
            return []
        k, s, w = gated["kinds"], gated["seconds"], gated["ready_wait"]
        kinds = ", ".join(f"{kind} {k[kind]}" for kind in (*sdlc.metrics.LANDED_GATES, "unknown"))
        saved = gated["saved_s"]["estimate"]
        return [
            f"- Landings gated: {kinds}, of {k['n']}; alone {gated['alone']['changes']} of "
            f"{gated['alone']['n']}; landing gates ran check median {_secs(s['check']['median'])} "
            f"({s['check']['n']}), land_rest median {_secs(s['land_rest']['median'])} "
            f"({s['land_rest']['n']}); saved about {_secs(saved)} (an estimate); ready and waiting "
            f"alone median {_num(w['alone']['median'])} ({w['alone']['n']}), in trains median "
            f"{_num(w['trains']['median'])} ({w['trains']['n']})."
        ]


    def _secs(value) -> str:
        """Seconds as the report prints them, `—` for null."""
        return "—" if value is None else f"{_num(value)}s"


    def _group_name(group: str) -> str:''')
    p.write_text(t)
    EOF
    grep -n "^def _num" -A 8 scripts/retro.py
Exit: 0
Output:
    2847:def _num(value) -> str:
    2848-    """A figure as the report writes it, `—` for none."""
    2849-    return "—" if value is None else indicators.number(value)
    2850-
    2851-
    2852-def _scorecard_text(
    2853-    card: dict | None, value: dict | None, process: dict, spend: dict | None,
    2854-    metrics: dict | None, cost: dict | None, harness: dict | None = None,
    2855-) -> str:  # fmt: skip
    --
    5933:def _numbers(fields: object) -> dict:
    5934-    """A trailer's fields kept to the numbers `HOST_NUMBERS` names."""
    5935-    if not isinstance(fields, dict):
    5936-        return {}
    5937-    return {
    5938-        k: v for k, v in fields.items()
    5939-        if k in HOST_NUMBERS and isinstance(v, int | float) and not isinstance(v, bool)
    5940-    }  # fmt: skip
    5941-

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py"); t = p.read_text()
    old = '''    sized = [c for c in window if c["counts"] is not None and c["counts"]["landed"]
                 and c["counts"].get("train_size") is not None]  # fmt: skip
        ran = [g for c in sized + [c for c in window if c not in sized and c["counts"]
                                   and c["counts"]["landed"]]
               for g in c["counts"]["gates"] if g["kind"] == "land" and g["seconds"] is not None]  # fmt: skip'''
    new = '''    landed = [c for c in window if c["counts"] is not None and c["counts"]["landed"]]
        sized = [c for c in landed if c["counts"].get("train_size") is not None]
        ran = [g for c in landed for g in c["counts"]["gates"]
               if g["kind"] == "land" and g["seconds"] is not None]  # fmt: skip'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py -k "how_landings_were_gated or gated_is_null" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    2 passed, 400 deselected in 5.45s

### Call 95

Command:
    sed -n 1,27p tests/test_round_gate.py; sed -n 86,100p tests/test_round_gate.py
Exit: 0
Output:
    def _item(path: str, *fixtures: str) -> SimpleNamespace:
        """A stand-in collected test: its file and the fixtures it takes."""
        return SimpleNamespace(path=ROOT / path, fixturenames=list(fixtures), name=path)


        ]
        assert dropped == [items[2]]
        kept, dropped = round_gate.deselect(items, "README.md", ROOT)
        assert dropped == [items[0], items[2], items[4]]
        assert kept == [items[1], items[3]]
        assert round_gate.deselect(items, None, ROOT) == (items, [])


    def _collected(*args: str, changed: str | None) -> set[str]:
        """The test ids a real `pytest --co` of `tests/test_retro.py` collects, given `args` and
        `SDLC_CHANGED` set to `changed` (unset for None), in a process of its own."""
        env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
        env.pop("SDLC_CHANGED", None)
        if changed is not None:
            env["SDLC_CHANGED"] = changed

### Call 96

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_round_gate.py"); t = p.read_text()
    anchor = "def test_check_refuses_an_unknown_argument() -> None:"
    new = '''@pytest.mark.parametrize(
        "changed", [None, "README.md", "scripts/retro.py", "README.md\\ntests/test_retro.py"]
    )
    def test_rest_and_round_split_the_suite(changed) -> None:
        """484 R8: for any `SDLC_CHANGED`, `pytest --rest` collects exactly what `--round` leaves out:
        the two never overlap, and together they are the whole of what a plain run collects."""
        every = _collected(changed=changed)
        kept = _collected("--round", changed=changed)
        rest = _collected("--rest", changed=changed)
        assert not kept & rest, kept & rest
        assert kept | rest == every


    def test_rest_with_nothing_left_out_exits_0() -> None:
        """484 R8: under `--rest`, when the round left nothing out, nothing runs and pytest exits 0,
        never 5; with something left out, an empty run is still pytest's own exit."""
        triggers = "\\n".join(sorted({p for ts in round_gate.TRIGGERS.values() for p in ts}))
        env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
        run = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rest",
             "tests/test_retro.py"],
            cwd=ROOT, env={**env, "SDLC_CHANGED": triggers}, capture_output=True, text=True,
            encoding="utf-8",
        )  # fmt: skip
        assert run.returncode == 0, run.stdout[-500:] + run.stderr[-500:]
        run = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rest", "-k",
             "no_test_has_this_name", "tests/test_retro.py"],
            cwd=ROOT, env={**env, "SDLC_CHANGED": "README.md"}, capture_output=True, text=True,
            encoding="utf-8",
        )  # fmt: skip
        assert run.returncode == 5, "pytest's own exit, with something left out"


    def test_check_rest_runs_pytest_alone(tmp_path: Path) -> None:
        """484 R8: `./check.sh --rest` runs one step, pytest told `--rest`: ruff, the format check and
        the validates already passed on the same tree in the round."""
        run, steps = _scratch_run(tmp_path, "--rest")
        assert run.returncode == 0, run.stderr
        assert len(steps) == 1 and " pytest " in steps[0] and "--rest" in steps[0], steps


    ''' + anchor
    assert t.count(anchor) == 1; t = t.replace(anchor, new)
    t = t.replace("import round_gate\n", "import pytest\nimport round_gate\n", 1)
    old = '''def _scratch_run(tmp_path: Path, **env: str) -> tuple[subprocess.CompletedProcess, list[str]]:'''
    new = '''def _scratch_run(
        tmp_path: Path, *args: str, **env: str
    ) -> tuple[subprocess.CompletedProcess, list[str]]:'''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''        ["bash", str(gate / "check.sh")], env=base | env,'''
    assert t.count(old) == 1; t = t.replace(old, '''        ["bash", str(gate / "check.sh"), *args], env=base | env,''')
    p.write_text(t)
    EOF
    uv run --group dev ruff check tests/test_round_gate.py && uv run --group dev pytest -q -p no:cacheprovider tests/test_round_gate.py -k "rest" 2>&1 | grep -E "passed|failed" | tail -2
Exit: 0
Output:
    All checks passed!
            the validates already passed on the same tree in the round."""
    6 failed, 12 deselected in 2.46s

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/conftest.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''def pytest_addoption(parser) -> None:
        """`--round`, which `./check.sh --round` passes, a factory build round's gate (445)."""
        parser.addoption(
            "--round",
            action="store_true",
            help="a build round's gate: leave out the slow tests round_gate.py names unless "
            "SDLC_CHANGED holds one of their triggers",
        )''', '''def pytest_addoption(parser) -> None:
        """`--round`, which `./check.sh --round` passes, a factory build round's gate (445); and
        `--rest`, which `./check.sh --rest` passes, a landing's run of what that round left out
        (484)."""
        parser.addoption(
            "--round",
            action="store_true",
            help="a build round's gate: leave out the slow tests round_gate.py names unless "
            "SDLC_CHANGED holds one of their triggers",
        )
        parser.addoption(
            "--rest",
            action="store_true",
            help="a landing's remainder: only the tests --round leaves out for the same SDLC_CHANGED",
        )''')
    rep('''def pytest_collection_modifyitems(config, items) -> None:
        """Under `--round`, the tests `round_gate.deselect()` leaves out for the round's changed paths
        in `SDLC_CHANGED` are deselected, and counted as pytest counts any; without it, every test
        runs, whatever `SDLC_CHANGED` holds."""
        if not config.getoption("round"):
            return
        import round_gate

        kept, dropped = round_gate.deselect(items, os.environ.get("SDLC_CHANGED"), config.rootpath)
        if dropped:
            config.hook.pytest_deselected(items=dropped)
            items[:] = kept''', '''def pytest_collection_modifyitems(config, items) -> None:
        """Under `--round`, the tests `round_gate.deselect()` leaves out for the round's changed paths
        in `SDLC_CHANGED` are deselected, and counted as pytest counts any; under `--rest`, every
        other test is, so the two split the suite (484 R8); with neither, every test runs, whatever
        `SDLC_CHANGED` holds."""
        rest = config.getoption("rest")
        if not config.getoption("round") and not rest:
            return
        if rest and config.getoption("round"):
            raise pytest.UsageError("--round and --rest split the suite: give one")
        import round_gate

        kept, dropped = round_gate.deselect(items, os.environ.get("SDLC_CHANGED"), config.rootpath)
        if rest:
            kept, dropped = dropped, kept
        if dropped:
            config.hook.pytest_deselected(items=dropped)
            items[:] = kept


    def pytest_sessionfinish(session, exitstatus) -> None:
        """Under `--rest`, a round that left nothing out leaves nothing to run: pytest's exit 5 (no
        tests) is then a pass, and only then (484 R8). A plain run keeps no tolerance for it."""
        if exitstatus != 5 or not session.config.getoption("rest"):
            return
        import round_gate

        if not round_gate.left_out(os.environ.get("SDLC_CHANGED")):
            session.exitstatus = 0''')
    p.write_text(t)

    p = Path("check.sh"); t = p.read_text()
    old = '''# `--round` is a factory build round's gate, this repo's `[commands] round_check` (445): the same
    # steps, with pytest told `--round`, which leaves out the slow scratch-repo tests
    # `tests/round_gate.py` names unless the round's changed paths (`SDLC_CHANGED`) hold one of their
    # triggers. Run plainly, as CI, the landing and ship run it, nothing is left out. Any other
    # argument is refused before a step runs.
    round=()
    case "$#:${1-}" in
      0:) ;;
      1:--round) round=(--round) ;;
      *) echo "usage: ./check.sh [--round]" >&2; exit 2 ;;
    esac'''
    new = '''# `--round` is a factory build round's gate, this repo's `[commands] round_check` (445): the same
    # steps, with pytest told `--round`, which leaves out the slow scratch-repo tests
    # `tests/round_gate.py` names unless the round's changed paths (`SDLC_CHANGED`) hold one of their
    # triggers. `--rest` is this repo's `[commands] land_rest` (484): pytest alone, told `--rest`,
    # which runs exactly what `--round` left out for the same `SDLC_CHANGED`, for a landing that
    # reuses the round's gate on the tree it passed. The lint, the format check and the validates
    # already ran there. Run plainly, as CI, ship and every other landing run it, nothing is left out.
    # Any other argument is refused before a step runs.
    round=()
    rest=false
    case "$#:${1-}" in
      0:) ;;
      1:--round) round=(--round) ;;
      1:--rest) rest=true ;;
      *) echo "usage: ./check.sh [--round | --rest]" >&2; exit 2 ;;
    esac'''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''uv run --quiet --group dev ruff check .
    uv run --quiet --group dev ruff format --check .'''
    new = '''if [ "$rest" = true ]; then
      # Exit 5 (nothing to run) is a pass only when the round left nothing out: `conftest.py` says so.
      exec uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal --rest
    fi

    uv run --quiet --group dev ruff check .
    uv run --quiet --group dev ruff format --check .'''
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "^import pytest\|^import os" tests/conftest.py; uv run --group dev pytest -q -p no:cacheprovider tests/test_round_gate.py 2>&1 | grep -E "^E |passed|failed" | tail -5
Exit: 0
Output:
    6:import os
    12:import pytest
    E               subprocess.CalledProcessError: Command '['<path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate/.venv/bin/python', '-m', 'pytest', '--co', '-q', '-p', 'no:cacheprovider', '--rest', '
    E               subprocess.CalledProcessError: Command '['<path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate/.venv/bin/python', '-m', 'pytest', '--co', '-q', '-p', 'no:cacheprovider', '--rest', '
    2 failed, 16 passed in 7.03s

### Call 98

Command:
    sed -n "$(grep -n 'def _collected' tests/test_round_gate.py | cut -d: -f1),+14p" tests/test_round_gate.py
Exit: 0
Output:
    def _collected(*args: str, changed: str | None) -> set[str]:
        """The test ids a real `pytest --co` of `tests/test_retro.py` collects, given `args` and
        `SDLC_CHANGED` set to `changed` (unset for None), in a process of its own."""
        env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
        env.pop("SDLC_CHANGED", None)
        if changed is not None:
            env["SDLC_CHANGED"] = changed
        run = subprocess.run(
            [sys.executable, "-m", "pytest", "--co", "-q", "-p", "no:cacheprovider", *args,
             "tests/test_retro.py"],
            cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", check=True,
        )  # fmt: skip
        return {line for line in run.stdout.splitlines() if "::" in line}

### Call 99

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_round_gate.py"); t = p.read_text()
    old = '''    `SDLC_CHANGED` set to `changed` (unset for None), in a process of its own."""
        env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
        env.pop("SDLC_CHANGED", None)
        if changed is not None:
            env["SDLC_CHANGED"] = changed
        run = subprocess.run(
            [sys.executable, "-m", "pytest", "--co", "-q", "-p", "no:cacheprovider", *args,
             "tests/test_retro.py"],
            cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", check=True,
        )  # fmt: skip
        return {line for line in run.stdout.splitlines() if "::" in line}'''
    new = '''    `SDLC_CHANGED` set to `changed` (unset for None), in a process of its own. pytest's exit 5,
        nothing collected, is an empty set: `--rest` collects nothing from this file when the round
        kept all of it."""
        env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
        env.pop("SDLC_CHANGED", None)
        if changed is not None:
            env["SDLC_CHANGED"] = changed
        run = subprocess.run(
            [sys.executable, "-m", "pytest", "--co", "-q", "-p", "no:cacheprovider", *args,
             "tests/test_retro.py"],
            cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8",
        )  # fmt: skip
        assert run.returncode in (0, 5), run.stdout[-500:] + run.stderr[-500:]
        return {line for line in run.stdout.splitlines() if "::" in line}'''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''    """`check.sh`, copied into `tmp_path`, run with stand-in `uv` and `claude` on `PATH` and
        `env` over the caller's TMPDIR, `tmp_path / "sys"`; with the steps the stand-in `uv` logged."""'''
    new = '''    """`check.sh`, copied into `tmp_path`, run with `args`, with stand-in `uv` and `claude` on
        `PATH` and `env` over the caller's TMPDIR, `tmp_path / "sys"`; with the steps the stand-in
        `uv` logged."""'''
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_round_gate.py 2>&1 | grep -E "^E |passed|failed" | tail -5
Exit: 0
Output:
    18 passed in 6.35s

### Call 100

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/config.toml"); t = p.read_text()
    old = '''# A factory build round's gate: the same steps, leaving out the slow scratch-repo tests of
    # test_train.py, test_land.py and test_retro.py unless the round touches their code
    # (tests/round_gate.py). The landing still runs `check`, so nothing lands less checked.
    round_check = "./check.sh --round"'''
    new = '''# A factory build round's gate: the same steps, leaving out the slow scratch-repo tests of
    # test_train.py, test_land.py and test_retro.py unless the round touches their code
    # (tests/round_gate.py). A landing runs `check`, or, for a change alone on the base whose round
    # gate passed on the tree that lands, `land_rest`, the tests that round left out, so nothing lands
    # without `check` in all on its tree.
    round_check = "./check.sh --round"
    land_rest = "./check.sh --rest"'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)
    p = Path("tests/round_gate.py"); t = p.read_text()
    old = '''file's triggers. They build scratch repos and run real trains and retrospectives: about 160 s of a
    404 s gate, for code most rounds never touch. The landing gate runs `./check.sh` plainly, which
    leaves nothing out, so a fault they find is found later, never missed.
    """'''
    new = '''file's triggers. They build scratch repos and run real trains and retrospectives: about 160 s of a
    404 s gate, for code most rounds never touch. The landing gate runs `./check.sh` plainly, which
    leaves nothing out, or, where it reuses the round's gate on the tree that passed it (484),
    `./check.sh --rest`, this repo's `[commands] land_rest`, which runs exactly the tests the round
    left out for the same `SDLC_CHANGED`. Either way a fault they find is found later, never missed.
    """'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --quiet --script scripts/sdlc.py config | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['commands']['land_rest'], [w for w in d.get('warnings',[]) if 'land_rest' in w])"
Exit: 0
Output:
    ./check.sh --rest []

### Call 101

Command:
    sed -n 1535,1560p tests/test_land.py
Exit: 0
Output:
        tree = _ready(root, "lone", "lone's one")
        if not check:
            # The change's own copy names a check: it never stands in for the base branch's.
            (tree / ".sdlc").mkdir(exist_ok=True)
            (tree / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', "utf-8")
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and batch["question"], batch
        if check:
            assert "gated once at the tip" in batch["question"], batch["question"]
        else:
            assert "not gated, since main names no [commands] check" in batch["question"]
            assert "gated once at the tip" not in batch["question"]


    INTENT = """---
    id: 007
    slug: page-drafts
    tier: 1
    stage: test
    ---

### Call 102

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); t = p.read_text()
    anchor = '''INTENT = """---
    id: 007
    slug: page-drafts'''
    new = '''@pytest.mark.portable
    def test_the_question_names_the_reused_gate_when_gated() -> None:
        """484 R9: a gated question says a change alone on the base whose build gate passed on the
        tree that lands has it reused, and what a round check left out runs, in `REUSE_SAID`'s words;
        an ungated one never does."""
        batch = [{"change": "001-a", "checks": [], "cases": {}, "undone": [], "assumed": [],
                  "recover": []}]  # fmt: skip
        said = factory.landing.REUSE_SAID
        assert "reus" in said and "round check left out" in said, said
        assert said in factory.landing.land_question(batch, "main")
        assert said not in factory.landing.land_question(batch, "main", gated=False)


    def test_the_landed_gate_kinds_are_the_trailers(tmp_path) -> None:
        """484 R11: the factory's kinds are the ones the metrics contract names, in order."""
        assert factory.landing.GATE_KINDS == sdlc.metrics.LANDED_GATES


    ''' + anchor
    assert t.count(anchor) == 1; t = t.replace(anchor, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "reused_gate_when_gated or kinds_are_the_trailers" 2>&1 | grep -E "^E |passed|failed" | tail -3
Exit: 0
Output:
            """484 R9: a gated question says a change alone on the base whose build gate passed on the
    E       AttributeError: module 'factory_landing' has no attribute 'REUSE_SAID'. Did you mean: 'CLOSE_SAID'?
    1 failed, 1 passed, 293 deselected in 0.81s

### Call 103

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''BEHIND_SAID = (
        "brought up to date on the base before its first stack, a conflict git can't settle left out "
        "for you to resolve by hand"
    )''', '''BEHIND_SAID = (
        "brought up to date on the base before its first stack, a conflict git can't settle left out "
        "for you to resolve by hand"
    )
    # What the gate's clause says of a reused gate (484 R9): whether one is reused is decided after
    # the yes, as the base moves, so the question names it whenever it gates.
    REUSE_SAID = (
        "a change alone on the base reusing its build gate where that passed on the tree that lands, "
        "running only what a round check left out"
    )''')
    rep('''    gate = (
            "gated once at the tip (a red tip bisected, the change at fault left out with why and "
            f"the rest landed; {resolved})"''', '''    gate = (
            f"gated once at the tip ({REUSE_SAID}; a red tip bisected, the change at fault left out "
            f"with why and the rest landed; {resolved})"''')
    rep('''    cap (313 R16); what the train does (stacked in this order, gated once at the
        tip, a red tip bisected and the change at fault left out, a conflict resolved by one landing''',
    '''    cap (313 R16); what the train does (stacked in this order, gated once at the
        tip, a change alone on the base reusing its build gate as `reusable_gate()` allows
        (`REUSE_SAID`, 484 R9), a red tip bisected and the change at fault left out, a conflict
        resolved by one landing''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_train.py -k "question" 2>&1 | grep -E "^E  |passed|failed" | tail -8
Exit: 0
Output:
    E       AssertionError: assert 'Land 2 chang...one out / no)' == 'Land 2 chang...one out / no)'
    E
    E         Skipping 172 identical leading characters in diff, use -v to show
    E         - he tip (a red tip bisected, the change at fault left out with why and the rest landed; a conflict resolved by one landing agent and reviewed again), brought up to date as often as main moves while landing, up to 4 times (a move
    E         + he tip (a change alone on the base reusing its build gate where that passed on the tree that...
    E
    E         ...Full output truncated (1 line hidden), use '-vv' to show
    2 failed, 11 passed, 588 deselected in 5.87s

### Call 104

Command:
    python3 - <<'EOF'
    from pathlib import Path
    said = "a change alone on the base reusing its build gate where that passed on the tree that lands, running only what a round check left out"
    for f in ("tests/test_train.py", "tests/test_land.py"):
        p = Path(f); t = p.read_text()
        old = '''gated once at the tip (a red tip bisected, "
            "the change at fault left out with why and the rest landed; a conflict resolved by one "
            "landing agent and reviewed again)'''
        n = t.count(old)
        print(f, n)
        t = t.replace(old, '''gated once at the tip (a change alone on the base reusing "
            "its build gate where that passed on the tree that lands, running only what a round "
            "check left out; a red tip bisected, the change at fault left out with why and the rest "
            "landed; a conflict resolved by one landing agent and reviewed again)''')
        p.write_text(t)
    p = Path("plugins/factory/skills/land/SKILL.md"); t = p.read_text()
    old = "gated once at the tip (a red tip bisected, the change at fault left out with why and the rest landed; a conflict resolved by one landing agent and reviewed again)"
    print("skill", t.count(old))
    t = t.replace(old, f"gated once at the tip ({said}; a red tip bisected, the change at fault left out with why and the rest landed; a conflict resolved by one landing agent and reviewed again)")
    p.write_text(t)
    EOF
    grep -n "gated once at the tip (a red" tests/test_land.py tests/test_train.py
Exit: 0
Output:
    tests/test_train.py 1
    tests/test_land.py 2
    skill 1

### Call 105

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_train.py tests/test_skills.py -k "question or skill or wait or preview" 2>&1 | grep -E "^E  |passed|failed" | tail -6
Exit: 0
Output:
    E
    E         'build' is contained here:
    E         ?           ^^^^^^^^^^^^^^^^
    E           using its build gate where that passed on the tree that lands, running only what a round check left out; a red tip bisected, the change at fault left out with why and the rest landed; a conflict resolved by one landing agent and
    E         ?           ^^^^^^^^^^^^^^^^^^^^^)
    1 failed, 593 passed, 580 deselected in 21.50s

### Call 106

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_train.py tests/test_skills.py -k "question or skill or wait or preview" 2>&1 | grep -E "^(FAILED|E   +assert|    def test|tests/.*Error)" | head; 
Exit: 0
Output:
        def test_the_landing_question_names_only_what_the_batch_holds() -> None:
    E       assert ('$' not in 'Land 1 chan...ne out / no)'
    tests/test_land.py:1402: AssertionError
    FAILED tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds

### Call 107

Command:
    sed -n 1394,1410p tests/test_land.py
Exit: 0
Output:
            "landed; a conflict resolved by one landing agent and reviewed again), brought up to date as often as trunk moves while "
            "landing, up to 3 times (a move that touches only the register rebased as each "
            "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
            "says? "
            "(yes / yes, with a change / leave one out / no)"
        )
        only = factory.landing.land_question([_entry("001-a", checks=[check])], "main")
        assert "its acceptance checks run as shown, and again as stacked, committed" in only
        assert "$" not in only and "build" not in only, "185 R10: no build clause unless called for"
        built = factory.landing.land_question([_entry("001-a", build=True), _entry("002-b")], "main")
        assert "give, its slow gate run once at the tip, committed" in built, built
        assert "acceptance" not in built, "no checks clause without checks"
        assert only.startswith("Land 1 change in this order, 001-a,")
        cases_only = factory.landing.land_question([_entry("001-a", cases=cases)], "main")
        assert "its skills' cases run as shown (at most $5)," in cases_only
        assert "accepted" not in cases_only
        # 156 R15: a failed or skipped case, seen in the question, is accepted by its yes.

### Call 108

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f in ("tests/test_train.py", "tests/test_land.py", "plugins/factory/skills/land/SKILL.md", "plugins/factory/scripts/landing.py"):
        p = Path(f); t = p.read_text()
        t2 = t.replace("reusing its build gate where", "reusing its round gate where").replace('reusing "\n        "its build gate where', 'reusing "\n        "its round gate where').replace('"a change alone on the base reusing its build gate where that passed on the tree that lands, "', '"a change alone on the base reusing its round gate where that passed on the tree that lands, "').replace("reusing its build gate as `reusable_gate()`", "reusing its round gate as `reusable_gate()`")
        print(f, t.count("build gate where"), t2.count("build gate where"))
        p.write_text(t2)
    EOF
    uv run --group dev ruff format tests/test_land.py tests/test_train.py tests/test_round_gate.py tests/test_retro.py tests/test_metrics.py tests/test_config_resolution.py tests/test_factory_gate.py tests/test_patch_round.py tests/test_hand_gate.py tests/test_modules.py tests/conftest.py scripts plugins/factory/scripts && uv run --group dev ruff check . && uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_train.py tests/test_skills.py -k "question or skill or wait or preview" 2>&1 | tail -1
Exit: 1
Output:
    922 |         "its round gate where that passed on the tree that lands, running only what a round "
    923 |         "check left out; a red tip bisected, the change at fault left out with why and the rest "
    924 |         "landed; a conflict resolved by one landing agent and reviewed again), brought up to date as often as main moves while "
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    925 |         "landing, up to 4 times (a move that touches only the register rebased as each "
    926 |         "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
        |

    E501 Line too long (105 > 100)
        --> tests/test_train.py:4896:101
         |
    4894 |     assert lines[at + 1] == f"REUSED GATE: round-1 attempt 1 tree {ran_on[:12]}", lines
    4895 |     assert all(sdlc.factory_records.TRAIN_GATE_RE.match(x) is None
    4896 |                for x in lines if x.startswith("REUSED GATE:")), "never read as a GATE: line"  # fmt: skip
         |                                                                                                     ^^^^^
    4897 |     assert _gate_field(root, tree.name) == "reused", "R11: its commit says so"
         |

    Found 8 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 109

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    for f in ("tests/test_train.py", "tests/test_land.py"):
        p = Path(f); t = p.read_text()
        for base in ("main", "trunk"):
            old = (f'''        "committed, stacked in this order on {base}, gated once at the tip (a change alone on the base reusing "
            "its round gate where that passed on the tree that lands, running only what a round "
            "check left out; a red tip bisected, the change at fault left out with why and the rest "
            "landed; a conflict resolved by one landing agent and reviewed again), brought up to date as often as {base} moves while "''')
            new = (f'''        "committed, stacked in this order on {base}, gated once at the tip (a change alone on the "
            "base reusing its round gate where that passed on the tree that lands, running only "
            "what a round check left out; a red tip bisected, the change at fault left out with why "
            "and the rest landed; a conflict resolved by one landing agent and reviewed again), "
            "brought up to date as often as {base} moves while "''')
            t = t.replace(old, new)
        t = t.replace('''    assert all(sdlc.factory_records.TRAIN_GATE_RE.match(x) is None
                   for x in lines if x.startswith("REUSED GATE:")), "never read as a GATE: line"  # fmt: skip''',
    '''    reused = [x for x in lines if x.startswith("REUSED GATE:")]
        assert not [x for x in reused if sdlc.factory_records.TRAIN_GATE_RE.match(x)], "no GATE: line"''')
        p.write_text(t)
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    if dirty or message:
            if f"\\n{factory.LANDED}: " not in "\\n" + (
                factory._git(root, "log", "-1", "--format=%B") or ""
            ):
                return "HEAD isn't the landing's commit, so its record has nothing to be amended into"'''
    new = '''    said = factory._git(root, "log", "-1", "--format=%B") if dirty or message else None
        if said is not None and f"\\n{factory.LANDED}: " not in "\\n" + said:
            return "HEAD isn't the landing's commit, so its record has nothing to be amended into"'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev ruff format . >/dev/null && uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1
Exit: 0
Output:
    All checks passed!
    429 files already formatted
    [This command modified 3 files you've previously read: plugins/factory/scripts/landing.py, tests/test_train.py, tests/test_land.py. Call Read before editing.]

### Call 110

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    said = factory._git(root, "log", "-1", "--format=%B") if dirty or message else None
        if said is not None and f"\\n{factory.LANDED}: " not in "\\n" + said:'''
    new = '''    said = factory._git(root, "log", "-1", "--format=%B") if dirty or message else ""
        if (dirty or message) and f"\\n{factory.LANDED}: " not in "\\n" + (said or ""):'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/landing.py && uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_train.py tests/test_skills.py -k "question or skill or wait or preview or records_its_own_gate or records_none or covered_it" 2>&1 | tail -1
Exit: 0
Output:
    All checks passed!
    601 passed, 573 deselected in 20.59s

### Call 111

Command:
    grep -n "round_check\|once at the tip\|landing still runs\|still run\|Records the script vouches" plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills/land/SKILL.md AGENTS.md docs/CONTRIBUTING.md .sdlc/SDLC.md | cut -c1-200
Exit: 0
Output:
    plugins/factory/README.md:322:  records each attempt in `build/round-<N>.gate.md`. With `[commands] round_check` set beside
    plugins/factory/README.md:331:- **Records the script vouches for.** Before it writes a gate, build or accept record
    plugins/factory/README.md:743:branch's `round_check` gates the round's own paths, the run's full-depth reviewers read its diff
    docs/REFERENCE.md:31:round_check = "make quick"                  # the factory's build-round gate, in check's place
    docs/REFERENCE.md:135:configures still run through Git for Windows' `sh`. With no `sh` on Windows the command is
    docs/REFERENCE.md:389:`round_check` in a build round, `factory.py check`, a landing's `[commands] build`), the
    docs/REFERENCE.md:500:is it correct, pass or fail. `commands.round_check`, when you set it beside `check`, is the factory
    docs/REFERENCE.md:505:`factory.py check` still run `check`, so nothing lands less checked. `commands.build` is the slow
    docs/REFERENCE.md:1344:never keep a batch from approving itself; the train still runs them again as stacked. A failing
    docs/REFERENCE.md:2109:and nearest-rank `p85`, and `round_check` the same over the round attempts that ran
    docs/REFERENCE.md:2110:`commands.round_check` (their `Scope: round` line); an attempt from before `Waited:` counts in
    docs/REFERENCE.md:2125:`round_check`, over the landed
    docs/REFERENCE.md:2409:in order, the base branch's check run once at the tip, each change closed in order by close's
    docs/REFERENCE.md:2569:build round, `round_check` when set) from the base branch's `.sdlc/config.toml` on each build
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person g
    plugins/factory/skills/land/SKILL.md:178:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as sh
    AGENTS.md:387:`[commands] check` (or its `round_check` for a build round's gate, told `SDLC_CHANGED` and
    AGENTS.md:402:rebase (`resolve --onto`), the gate run once at the tip and a red tip bisected by prefix, the change
    docs/CONTRIBUTING.md:129:A factory build round in this repo gates on `./check.sh --round`, its `[commands] round_check`
    .sdlc/SDLC.md:16:Half of this plugin is prose a model follows, and a skill that reads well can still run a command

### Call 112

Command:
    sed -n 186,200p plugins/factory/README.md; echo ----; sed -n 318,345p plugins/factory/README.md; echo ----; sed -n 25,35p docs/REFERENCE.md; echo ----; sed -n 498,510p docs/REFERENCE.md; echo ---; sed -n 2400,2415p docs/REFERENCE.md
Exit: 0
Output:
    `build_when` or `[review] sensitive` path, on the same base with the same changes; `check` always
    runs. `commands.scan` looks for drift across the
    whole repo: `/sdlc:health` runs it,
    ---
    the host's own check of each change before the question). `land-check` runs the base branch's
    `[land] probe` once for each change, with no prompt, from a fresh checkout of the base branch's
    tip, `{checkout}` the change's worktree and `{base}` its merge base, each quoted, within 60
    seconds; offline and free by the host's contract, as `[cases] scope` is, holding no machine slot.
    On exit 0 its last non-empty line is read: `SDLC-PROBE: pass` is no signal, and
    `SDLC-PROBE: refuse: <reason>` is a `probe` signal quoting the host's reason; a non-zero exit, a
    timeout, a probe naming no `{checkout}` or any other last line is a `probe` signal that it didn't
    read, never a pass. A signal only: it never ejects, drops or reorders a change, `land --by auto`
    runs it again, and autopilot holds a change it flags. The batch lands as a train: stacked
    in order, the base branch's check run once at the tip, each change closed in order by close's
    fast-forward, so the base branch's first-parent line reads as it does for changes landed one at a
    time. Its commit says who passed it, `Sdlc-Landed: by=person|auto|autopilot`; a pass
    nobody gave is `auto=1` on `Sdlc-Totals`, never a stop, and its ship and close read `auto` on
    `Sdlc-Happy`, which no first-time rate counts. A landing the factory's autopilot made
    (`/sdlc-factory:autopilot`, its `[autopilot]` table in `.sdlc/factory.toml`, read from the base
    branch and off until `enabled = true`) is `by=autopilot`, `autopilot=1` on `Sdlc-Totals` beside

### Call 113

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, pairs):
        p = Path(f); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (f, old)
            t = t.replace(old, new)
        p.write_text(t)

    edit("plugins/factory/README.md", [
    ('''  a path holding a newline, a list past 16 KB or no merge base runs `check`. The landing's tip
      gate and `factory.py check` always run `check`. A red gate, or one that changes the tree,''',
    '''  a path holding a newline, a list past 16 KB or no merge base runs `check`. Each round attempt
      records the tree it ran on (`Worktree:`) and a round check's the digest of its changed paths
      (`Changed:`). `factory.py check` always runs `check`, and so does the landing's tip gate, but
      for a change alone on the base whose round gate passed on the tree that lands, but for the
      register and its own folder (the base moved by the register alone, no conflict resolved, no
      `[commands] build` due): its gate is reused, a PASS with `Exit: reused` and a `Reused:` line
      naming the round attempt, and nothing runs, or, where that round ran `round_check`, the base
      branch's `[commands] land_rest` runs what it left out, told the same paths (`Scope:
      land_rest`). Without `land_rest`, a round check's gate is never reused. The loop says `train:
      gate reused from round-<N> on <change>`, and the change's `runs/land-train.md` a `REUSED GATE:`
      line. Its commit's `Sdlc-Landed:` line says how it was gated, `gate=full|reused|rest|train|none`,
      for the retrospective's `gated` figures. A red gate, or one that changes the tree,'''),
    ('''- **Records the script vouches for.** Before it writes a gate, build or accept record
      (`build/round-<N>.gate.md`, `build/land-<n>.gate.md`, `build/land-<n>.build.md`,
      `build/land-accept.md`, and `sdlc.py gate`'s `build/gate.md`), the script appends the record's
      hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
      no line vouches for is never read as a verdict: `land` refuses the change, a landing round stops
      on it, the train stops before copying from it, a hand gate clears nothing, and `gate` and `accept`
      refuse to add to it (remove it and run them again).''',
    '''- **Records the script vouches for.** Before it writes a gate, build or accept record
      (`build/round-<N>.gate.md`, `build/land-<n>.gate.md`, `build/land-<n>.build.md`,
      `build/land-accept.md`, and `sdlc.py gate`'s `build/gate.md`), the script appends the record's
      hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
      no line vouches for is never read as a verdict: `land` refuses the change, a landing round stops
      on it, the train stops before copying from it, reuses no round gate or build from it, a hand
      gate clears nothing, and `gate` and `accept` refuse to add to it (remove it and run them
      again). A reused gate's PASS is vouched before it is written, as a gate that ran.'''),
    ])

    edit("docs/REFERENCE.md", [
    ('''round_check = "make quick"                  # the factory's build-round gate, in check's place
    ''', '''round_check = "make quick"                  # the factory's build-round gate, in check's place
    land_rest = "make rest"                     # what round_check leaves out, for a reused landing gate
    '''),
    ('''is read from the base branch alone, and the landing's gate, ship, the hand gate and
    `factory.py check` still run `check`, so nothing lands less checked. `commands.build` is the slow''',
    '''is read from the base branch alone, and ship, the hand gate and `factory.py check` still run
    `check`. So does a factory landing's gate, but for a change alone on the base whose round gate
    passed on the tree that lands, but for the register and its own folder (the base moved by the
    register alone, no conflict resolved while stacking, no `[commands] build` due): that gate is
    reused and nothing runs, or, where the round ran `round_check`, `commands.land_rest` runs in
    `check`'s place, told the same `SDLC_CHANGED` (checked by digest) and `SDLC_FORK`. `land_rest` is
    your contract that `round_check` and `land_rest` together check what `check` does, on the same tree
    and paths; without it a round check's gate is never reused. So nothing lands unless `check`, or
    `round_check` and `land_rest`, passed on its tree as it lands. `commands.build` is the slow'''),
    ('''in order, the base branch's check run once at the tip, each change closed in order by close's''',
    '''in order, the base branch's check run once at the tip (a change alone on the base whose round
    gate passed on the tree that lands reusing it, as *Three commands, three questions* says), each
    change closed in order by close's'''),
    ])
    EOF
    grep -n "Sdlc-Landed" docs/REFERENCE.md | head; grep -n "^## Metrics\|^## Retrospectives\|^### " docs/REFERENCE.md | sed -n 1,80p | grep -in "metric\|retro"
Exit: 0
Output:
    2029:`Sdlc-Landed`, `auto` (the landing's WAIT approved itself), `person`, `autopilot` (the factory's
    2112:`runs/machine-use.jsonl`, `build/land-accept.md` and `conflicts.md`) and from its `Sdlc-Landed`. `factory` and `by_hand` are as in `autonomy`; a change built by hand is in
    2154:the landings `Sdlc-Landed` says were the factory's (`auto`, `person` or `autopilot`), those whose
    2421:time. Its commit says who passed it, `Sdlc-Landed: by=person|auto|autopilot`; a pass
    2430:`Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to
    2433:`Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, the person's and the approver's,
    2494:  its own call, `Sdlc-Landed: by=autopilot`.
    8:1736:## Retrospectives
    9:2380:## Metrics
    [This command modified 2 files you've previously read: docs/REFERENCE.md, plugins/factory/README.md. Call Read before editing.]

### Call 114

Command:
    sed -n 2140,2165p docs/REFERENCE.md; echo ----; sed -n 2428,2440p docs/REFERENCE.md
Exit: 0
Output:
    gates, the landing and the waits for the machine, and its *Quality* section the red gates, depth and unreviewed landings, with
    no factory change a sentence saying so.

    Its `simplicity.workarounds` counts what the process didn't plan for, from history alone, so
    nobody logs a workaround by hand. Every first-parent commit on the base branch in the window (from
    the last retrospective, else the commit that first added `.sdlc/config.toml`, to the tip) is a
    closed change's own (from where it started to its commit), a command's (`Close`, `Drop`, a
    ----
    change landed with paths that changed after its
    last review round (a hand edit after the approver) says how many on the same line,
    `Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to
    compare, with the paths in the commit's body, never in a trailer. A change whose impact the
    person changed at the landing (`yes, with a change`) says so on the same line,
    `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, the person's and the approver's,
    before any `unreviewed=`; a landing without them shipped the approver's impact. Close carries
    the unreviewed count to `Sdlc-Totals` as `unreviewed=`, beside `auto=`, on a landed change whose
    commit has it; no other change has the field.

    **A factory run's words mid-run.** Three kinds of words reach a run while it builds, each recorded
    in the change's `decisions.md`.

### Call 115

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); t = p.read_text()
    pairs = [
    ('''resolved conflicts (`landing`) and the files ship's `conflicts.md` names (`ship`). `depth`: the runs whose last `runs/step.md` says `DEPTH: full` or `light`, with''',
    '''resolved conflicts (`landing`) and the files ship's `conflicts.md` names (`ship`); and `gated`,
    how the landings were gated (484): `kinds`, each `Sdlc-Landed` `gate=` (`full`, `reused`, `rest`,
    `train`, `none`) over the factory's landings, and `unknown` for a line without it, every landing
    from before; `alone`, the landed changes in a train of one (`TRAIN: 1 of 1`) of those with a train
    line, a train of two whose mate was ejected reading `1 of 2` and not counted (a known undercount);
    `seconds`, the median seconds of the landing gate attempts that ran, `check`'s and `land_rest`'s
    apart (a reused gate ran nothing and adds none); `saved_s`, an `estimate`: `reused` times
    `check`'s median, plus `rest` times `check`'s less `land_rest`'s, null when a median it needs is
    unknown; and `ready_wait`, the median `Sdlc-Lead` `ready_wait` for the changes that landed alone
    and in trains of two or more, so a later retrospective can say how often the reuse fired, the gate
    time it saved, and whether changes landed alone sooner. `depth`: the runs whose last `runs/step.md` says `DEPTH: full` or `light`, with'''),
    ('''before any `unreviewed=`; a landing without them shipped the approver's impact. Close carries''',
    '''before any `unreviewed=`; a landing without them shipped the approver's impact. Its last field
    says how the landing was gated, `gate=<kind>`, written by `land --close` from the passing gate
    that covered the change: `full` (`check` ran on its own stacked commit), `reused` (its round gate
    passed on the tree that lands, and nothing ran), `rest` (`commands.land_rest` ran what its round
    check left out), `train` (an earlier gate at the train's tip, on a later change's commit) or
    `none` (the base names no `commands.check`); a line without it, every landing from before, is
    unknown, never a gate. Close carries'''),
    ]
    for old, new in pairs:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    p.write_text(t)
    EOF
    sed -n 170,186p plugins/factory/skills/land/SKILL.md | cut -c1-250; grep -n "gate <NNN> --land\|\`gate\`" plugins/factory/skills/land/SKILL.md | head
Exit: 0
Output:
    ## Step 2 — WAIT for explicit approval

    Only when the batch isn't clear. Ask `land-check`'s `question` literally, as printed; never word
    your own. Its fullest form, each clause there only when some change in the batch has what it
    names:

    > `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when eve

    `<moves>` is `config`'s `land.moves`.

    Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and `land-check`'s `shown`,
    exactly as printed, as the `preview` of each yes option, so what the yes files and confirms is in
    the dialog itself, not only above it. A preview past 40 lines keeps its approving part and ends
    "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a
    289:- **`gate`**: `gate <NNN> --land`, the base branch's `[commands] check`, once at the stack's tip,
    294:- **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the
    304:- **`eject`** with `cause` `gate`: the change at fault leaves the train, as the yes approved
    358:- `eject`, any `cause` but `gate`: the person chose to leave the change out and go on:
    417:`cause` `gate`, with its undo, or the person resumed past it; and what the person does next: for

### Call 116

Command:
    sed -n 286,300p plugins/factory/skills/land/SKILL.md; echo ---; sed -n 398,406p AGENTS.md; echo ---; sed -n 125,140p docs/CONTRIBUTING.md; echo ---; grep -n "gate and the slow gate" -A 14 .sdlc/SDLC.md
Exit: 0
Output:
    nothing out, so a fault only those tests find is found at the landing, never missed.
    `tests/test_round_gate.py` fails when a trigger path no longer exists, or when one of those files
    comes to import or load repo code that is neither its trigger nor in `UNTRIGGERED`, where each is
    named with why a change to it needn't bring the tests back.
    ---
    63:#### The gate and the slow gate
    64-
    65-Here the gate is `./check.sh`: ruff, the formatter check, pytest, and `claude plugin validate
    66---strict`. pytest includes `tests/test_adoption.py`, which runs a change from `new` to `close` in a
    67-bare scratch repo through `uv run --script`, and `tests/test_archive.py`, which drives GitHub
    68-through a fake `gh`, so it stays offline. There is no slow gate: nothing here needs a real
    69-service. A factory build round's gate is `./check.sh` too, in full, as are the landing's tip gate,
    70-ship's and CI's: a round narrowed to the tests its diff could affect cost about what the whole
    71-gate does, since most diffs touch a shared script.
    72-
    73-#### Checks only a person runs
    74-
    75-`sdlc.py run-cases`, the skills' cases, is a paid model call each time, so it is the person's to
    76-run and never a requirement's check. So are ship's behaviour check and its UI passes, which run
    77-only at the person's prompt.

### Call 117

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, pairs):
        p = Path(f); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (f, old)
            t = t.replace(old, new)
        p.write_text(t)
    edit("plugins/factory/skills/land/SKILL.md", [(
    '''  recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`.
      A red tip is bisected by prefix, at most ⌈log₂ n⌉ more gates, until the change at fault is
      found.''',
    '''  recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`.
      A red tip is bisected by prefix, at most ⌈log₂ n⌉ more gates, until the change at fault is
      found. A change alone on the base whose round gate passed on the tree that lands, but for the
      register and its own folder, is never named for `check`: the train reuses that gate itself
      (`Exit: reused`, nothing run) and its reading says `gate_reused`, or, where the round ran
      `round_check`, names `gate` with `rest`, and `gate <NNN> --land` runs the base branch's
      `[commands] land_rest`, what the round left out, in `check`'s place (`Scope: land_rest`). The
      change's commit then says how it was gated, `gate=` on its `Sdlc-Landed:` line.''')])
    edit("AGENTS.md", [(
    '''rebase (`resolve --onto`), the gate run once at the tip and a red tip bisected by prefix, the change''',
    '''rebase (`resolve --onto`), the gate run once at the tip, but reused for a change alone on the base
    whose round gate passed on the tree that lands, or run as `[commands] land_rest`, what its round
    check left out (`reusable_gate()`, the one rule, 484; `gate=` on its `Sdlc-Landed:`), and a red
    tip bisected by prefix, the change''')])
    edit("docs/CONTRIBUTING.md", [(
    '''`TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
    `./check.sh` run plainly (CI, the landing's gate, ship, the hand gate, `factory.py check`) leaves
    nothing out, so a fault only those tests find is found at the landing, never missed.''',
    '''`TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
    `./check.sh` run plainly (CI, the landing's gate, ship, the hand gate, `factory.py check`) leaves
    nothing out, so a fault only those tests find is found at the landing, never missed. A landing
    that reuses the round's gate, the change alone on a base moved by the register alone (484), runs
    `./check.sh --rest`, this repo's `[commands] land_rest`, in its place: pytest alone, told `--rest`,
    which keeps exactly what `--round` left out for the same `SDLC_CHANGED` (an empty set exits 0),
    since the lint, the format check and the validates passed on that tree in the round.''')])
    edit(".sdlc/SDLC.md", [(
    '''service. A factory build round's gate is `./check.sh` too, in full, as are the landing's tip gate,
    ship's and CI's: a round narrowed to the tests its diff could affect cost about what the whole
    gate does, since most diffs touch a shared script.''',
    '''service. Ship's gate and CI's are `./check.sh` in full. A factory build round's gate is
    `./check.sh --round`, which leaves out the slow scratch-repo tests of the landing and the
    retrospective unless the round touches their code (`tests/round_gate.py`). The landing's tip gate
    is `./check.sh` in full, but for a change alone on a base moved by the register alone, whose
    round gate passed on the tree that lands: that gate is reused, and `./check.sh --rest`, the
    landing's `land_rest`, runs what the round left out, so nothing lands without the whole of
    `./check.sh` on its tree.''')])
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_defaults.py tests/test_feature_map.py tests/test_skills.py tests/test_nothing_local.py 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_defaults.py::test_this_repos_setup_record_is_current - Asse...
    1 failed, 722 passed in 3.89s

### Call 118

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_defaults.py::test_this_repos_setup_record_is_current 2>&1 | grep -E "^E " | head -8
Exit: 0
Output:
    E       AssertionError: this repo's setup has drifted from defaults/; for each `record` line, bring .sdlc/ in step with defaults/, then run `uv run --quiet --script scripts/sdlc.py record` from this checkout
    E           commands.land_rest (new): record
    E       assert not ['commands.land_rest (new): record']

### Call 119

Command:
    uv run --quiet --script scripts/sdlc.py record | tail -3 && git diff --stat .sdlc/setup.json
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 2.0.0, 3 doc(s))
     .sdlc/setup.json | 3 ++-
     1 file changed, 2 insertions(+), 1 deletion(-)

### Call 120

Command:
    git diff .sdlc/setup.json; uv run --group dev pytest -q -p no:cacheprovider tests/test_defaults.py 2>&1 | tail -1
Exit: 0
Output:
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index 8997d01c..baef5e81 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -1,5 +1,5 @@
     {
    -  "version": "1.15.0",
    +  "version": "2.0.0",
       "config_keys": [
         "archive.command",
         "archive.target",
    @@ -12,6 +12,7 @@
         "commands.close_cleanup_runs",
         "commands.close_list",
         "commands.land_deploy",
    +    "commands.land_rest",
         "commands.round_check",
         "commands.scan",
         "commands.worktree_setup",
    129 passed in 0.53s

### Call 121

Command:
    uv run --quiet --script scripts/sdlc.py accept 484 | tail -15
Exit: 0
Output:
      "change": "484-landing-reuses-a-green-build-gate",
      "checks": [
        {
          "name": "The docs name the reused landing gate",
          "command": "grep -q \"REUSED GATE:\" plugins/factory/README.md &&\ngrep -q \"land_rest\" plugins/factory/README.md &&\ngrep -q \"reuses no round gate\" plugins/factory/README.md &&\ngrep -qF 'land_rest = \"make rest\"' docs/REFERENCE.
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

### Call 122

Command:
    uv run --quiet --script scripts/sdlc.py accept 484
Exit: 0
Output:
    {
      "change": "484-landing-reuses-a-green-build-gate",
      "checks": [
        {
          "name": "The docs name the reused landing gate",
          "command": "grep -q \"REUSED GATE:\" plugins/factory/README.md &&\ngrep -q \"land_rest\" plugins/factory/README.md &&\ntr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'reuses no round gate' &&\ngrep -qF 'land_rest = \"mak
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

### Call 123

Command:
    sed -n "$(grep -n 'def patch_path' plugins/factory/scripts/factory.py | cut -d: -f1),+8p" plugins/factory/scripts/factory.py
Exit: 0
Output:
    def patch_path(folder: Path, k: int, record: str) -> Path:
        """Patch round `k`'s record `record` (a `PATCH_RECORDS` key) in change `folder`."""
        return folder / PATCH_RECORDS[record].format(k=k)


    def patch_rounds(folder: Path) -> list[int]:
        """Every patch round an ask record names, in order, vouched or not."""
        found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
        return sorted(int(m.group(1)) for m in found if m)

### Call 124

Command:
    grep -n "PATCH_RECORDS = " -A 10 plugins/factory/scripts/factory.py | grep gate
Exit: 0
Output:
    4213-    "gate": "build/patch-{k}.gate.md", "done": "build/patch-{k}.done.md",

### Call 125

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/484-landing-reuses-a-green-build-gate/plan.md"); t = p.read_text()
    t = t.replace('''## Rollback''', '''## Departures from the plan, as built

    - **`gate=` shares the records' amend.** The plan's `_landed_gate()` made its own message-only amend.
      That amend flushed git's memo, which put the driven train of three over `STEP_GIT_BOUND`
      (174 calls against 156; the base commit already sits at exactly 156). So `_landed_gate()` now
      hands the rewritten message to `_amend_record(message=…)`. Close makes that one amend anyway,
      and `_landed_gate()` takes its place in `_land_close_step()`. The amend is message-only
      (`--only`) when nothing is dirty. `gate_kind()` asks the base for its `check` only when no
      passing gate covers the change. The test's count is back to its old total.
    - **`reusable_gate(state, name)`** reads each change's checkout from the train's state, so
      `_gate_step(--land)` and `_train_gate()` call it alike. `_matching_attempt()` holds the tree
      comparison and runs first; `build_due()` runs only once a matching PASS is found.
    - **`Tree: unchanged`** is not parsed. A PASS is written only with the tree unchanged
      (`_gate_step()`), and a hand-edited record isn't vouched.
    - **R11's five cases** are pinned end to end in `test_train.py`: `reused`, `rest`, `full`, and
      `train`/`full` in the train of three, and `none` with no check. `test_land.py` holds the unit
      tests of `gate_kind()` and `_landed_gate()`, the rerun, the `by=` rewrite and the kinds' pin to
      `metrics.LANDED_GATES`.
    - **`land_gates`** in the retrospective is unchanged. `gated.seconds` counts only attempts that
      ran. `saved_s` is `{"estimate", "n"}`, where `n` is the reused and rest landings it is over.
    - **`.sdlc/setup.json`** is recorded again: `drift` tracks `CONFIG_KEYS`, so a new `[commands]`
      key is owed a `record`, which the spec said it wasn't.
    - **Other tests touched**: `test_patch_round.py` (R1's patch attempt), `test_hand_gate.py`
      (`_masked()` leaves out `Worktree:`, which the hand gate never writes), and `test_modules.py`
      (the reader pin compares the shared keys).
    - **The question's words** say "round gate", not "build gate": `test_the_landing_question_names_only_what_the_batch_holds` pins
      "build" to the slow gate's clause.

    ## Rollback''')
    p.write_text(t)
    EOF
    echo done
Exit: 0
Output:
    done

### Call 126

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 484 > /tmp/check484.log 2>&1; echo "exit $?"; tail -25 /tmp/check484.log
Exit: 0
Output:
            assert (code, out.get("done")) == (0, True), out
            steps = {tag for tag, _ in emitted}
    >       assert steps == {"gate", "land", "gate --land", "land-verdicts", "land --close"}, emitted
    E       AssertionError: [('gate', True), ('land', True), ('land-verdicts', True), ('land --close', True)]
    E       assert {'gate', 'lan...and-verdicts'} == {'gate', 'gat...and-verdicts'}
    E
    E         Extra items in the right set:
    E         'gate --land'
    E         Use -v to get more diff

    tests/test_train.py:5495: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_surface.py::test_every_key_has_a_reader - AssertionError: a...
    FAILED tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses
    FAILED tests/test_retro.py::test_pipeline_is_null_with_no_factory_change - As...
    FAILED tests/test_train.py::test_a_train_of_one_whose_commit_fails_the_check_is_ejected
    FAILED tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call
    7 failed, 7352 passed, 69 skipped in 429.86s (0:07:09)

### Call 127

Command:
    grep -n "^E " /tmp/check484.log | grep -v "^\s*$" | head -60
Exit: 0
Output:
    163:E       AssertionError: assert ['commands.land_rest'] == []
    164:E
    165:E         Left contains one more item: 'commands.land_rest'
    166:E         Use -v to get more diff
    231:E       AssertionError: the loop's gate and the train's tip gate each ran the check
    232:E       assert 1 >= 2
    233:E        +  where 1 = len([PosixPath('<tmp>/pytest-of-<user>/pytest-2913/popen-gw0/test_autopilot_run_lands_a_see0/check-envs/check-99436.env')])
    257:E       AssertionError: [(('landing', 'gated', 'kinds'), 'n', 1)]
    258:E       assert not [(('landing', 'gated', 'kinds'), 'n', 1)]
    285:E       AssertionError: {'landed': ['001-aa'], 'live': [], 'moves': 0, 'register_moves': 0, ...}
    286:E       assert (0, True, ['001-aa']) == (0, True, [])
    287:E
    288:E         At index 2 diff: ['001-aa'] != []
    289:E         Use -v to get more diff
    323:E       AssertionError: [('gate', True), ('land', True), ('land-verdicts', True), ('land --close', True)]
    324:E       assert {'gate', 'lan...and-verdicts'} == {'gate', 'gat...and-verdicts'}
    325:E
    326:E         Extra items in the right set:
    327:E         'gate --land'
    328:E         Use -v to get more diff

### Call 128

Command:
    grep -n "def test_the_line_between_script_and_module_holds" -B 5 -A 40 tests/test_modules.py | grep -n "should stay\|callers\|def \|landing" | head -20
Exit: 0
Output:
    6:761:def test_the_line_between_script_and_module_holds(
    15:770-    assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
    29:784-def test_the_modules_are_loaded_by_path(

### Call 129

Command:
    sed -n 700,782p tests/test_modules.py
Exit: 0
Output:
    def test_the_line_between_script_and_module_holds(
        script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    ) -> None:
        """R3: a function moves when it is a named entry or only moved code calls it. One the script
        reaches in the module that isn't named should have stayed; one in the script that only the
        module calls should have moved."""
        script_tree, module_tree = _tree(script), _tree(module)
        module_functions = set(_functions(module_tree))
        stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
        assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
        called_by_module = _reached(module_tree, binding)
        called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
        should_move = []
        for name, node in _functions(script_tree).items():
            if name not in called_by_module or name in called_beside:
                continue
            rest = [n for n in script_tree.body if n is not node]
            if not any(name in _named(n) for n in rest):
                should_move.append(name)
        assert not should_move, f"only {module.name} calls these; they should move: {should_move}"

### Call 130

Command:
    grep -n "LANDING_NAMES\|LANDING_ENTRIES\|PAIRS = " -A 3 tests/test_modules.py | head -30
Exit: 0
Output:
    --
    293:PAIRS = [
    294-    pytest.param(
    295-        SDLC_PY,
    296-        CLOSING_PY,
    --
    323:        LANDING_NAMES,
    324-        [RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],
    325-        id="landing",
    326-    ),
    --
    435:        pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),
    436-        pytest.param(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES, id="run_state"),
    437-        pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
    438-        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
    --
    557:    test_the_named_code_lives_in_its_module(FACTORY_PY, LANDING_PY, LANDING_NAMES)
    558-
    559-
    560-def test_the_run_state_lives_in_run_state() -> None:

### Call 131

Command:
    sed -n 125,200p tests/test_modules.py
Exit: 0
Output:
        "checks_sha",
        # 308 R7: the landing's acceptance checks cleared before ready, beside `_accept_state()`.
        "cmd_precheck",
        # 415: what can never land, by 405's `_base_ignored()`, which a round's snapshot leaves out.
        "_unlanded",
        # 456 R9, R10, R21: what the patch round reads of a landing: the kept lines it is offered, a
        # fix a landing from before it carried and that fix's words, and whether a change a train
        # put back still holds its landing commit.
        "kept_at_landing",
        "carried_fix",
        "read_fix_words",
        "_landing_commit",
    }

    # 171 R1: the build loop's one reading, and every function only it calls.
    RUN_STATE_NAMES = {
        "loop_state",
        "early_stop",
        "settled",
        "_untouched",

### Call 132

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text()
    old = '''    "read_fix_words",
        "_landing_commit",
    }'''
    new = '''    "read_fix_words",
        "_landing_commit",
        # 484 R2, R4: the one rule a landing gate stands on a round gate by, and the remainder it runs
        # in `check`'s place, which `gate --land` asks too.
        "reusable_gate",
        "land_rest_for",
    }'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)
    p = Path("tests/test_land.py"); t = p.read_text()
    old = "def test_the_landed_gate_kinds_are_the_trailers(tmp_path) -> None:"
    assert t.count(old) == 1; t = t.replace(old, "def test_the_landed_gate_kinds_are_the_trailers() -> None:"); p.write_text(t)
    EOF
    grep -n "def test_every_key_has_a_reader" -A 30 tests/test_surface.py | head -45
Exit: 0
Output:
    423-    could be shown."""
    424-    root = _repo(tmp_path)
    425-    _close(root, "001-reopen-drafts")
    426-    s = _surface(root)
    427-    assert _item(s, "key", "git.base")["why"] == "no change recorded it"
    428-    _close(root, "002-keep-one-draft", "Sdlc-Skill: sdlc:ship runs=1", TOOLS)
    429-    s = _surface(root)
    430-    for key in ("git.base", "git.push", "commands.build"):
    431-        assert _item(s, "key", key)["state"] == "used", key
    432-    assert _item(s, "key", "git.base")["uses"] >= 1
    433-    assert _item(s, "key", "commands.close_list")["state"] == "unused", "close didn't run"
    434-    outside = _item(s, "key", "release.after_bump")
    435-    assert (outside["state"], outside["why"]) == ("unmeasured", sdlc.retro.UNSEEN_READ_WHY)
    436-
    437-
    438-def test_an_unrecorded_item_is_never_unused(tmp_path: Path, monkeypatch) -> None:
    439-    """R5: a skill run outside a change, a command no skill runs, and anything no change in the
    440-    window recorded are `unmeasured`, each with why; never `unused`."""
    441-    monkeypatch.setitem(sdlc.COMMANDS, "made-up", None)
    442-    root = _repo(tmp_path)

### Call 133

Command:
    grep -n "def _key_readers" -A 40 scripts/retro.py | grep -n "round_check\|factory\|_base_command\|KEY_READ\|re.compile\|=" | head -20; grep -n "round_check" scripts/retro.py | head
Exit: 0
Output:
    17:4171-    cache = (sdlc.PLUGIN_DIR, factory, tuple((s, tuple(k)) for s, k in sdlc.CONFIG_KEYS.items()))
    20:4174-    found: dict[str, set[tuple[str, str]]] = {}
    21:4175-    read_on: dict[str, str] = {}
    22:4176-    paths = sorted(p for g in ("scripts/*.py", "scripts/trackers/*.py")
    24:4178-    texts = tuple(p.read_text(encoding="utf-8") for p in paths)
    28:4182-            if read_on.get(key) != "every run":
    29:4183-                read_on[key] = label
    30:4184-    names = [f"{s}.{k}" for s, keys in sdlc.CONFIG_KEYS.items() for k in keys]
    31:4185-    named = re.compile(r"(?<![\w.])(" + "|".join(map(re.escape, names)) + r")(?![\w])")
    32:4186-    for skill, folder in _skill_dirs(factory):
    34:4188-            for key in named.findall(path.read_text(encoding="utf-8")):
    36:4190-    _READERS[cache] = found, read_on
    1485:        return [g["kind"]] + (["round_check"] if g["kind"] == "round" == g["scope"] else [])
    1502:    their seconds and slot waits, and `round_check`, the round attempts that ran a round check
    1508:    for kind in ("round", "land", "round_check"):
    1524:        for kind in ("round", "land", "round_check")
    1727:    the share of runs at full depth; the landings with paths no review read; and `round_check`
    1792:        "round_check": {
    2896:    named = (("round", "round"), ("land", "landing"), ("round_check", "round check"))
    3074:    fast = pipeline["round_check"]

### Call 134

Command:
    grep -rn "commands.round_check" plugins/factory/skills skills | head -3; python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md"); t = p.read_text()
    old = '''  `round_check`, names `gate` with `rest`, and `gate <NNN> --land` runs the base branch's
      `[commands] land_rest`, what the round left out, in `check`'s place (`Scope: land_rest`). The'''
    new = '''  `round_check`, names `gate` with `rest`, and `gate <NNN> --land` runs the base branch's
      `commands.land_rest`, what the round left out, in `check`'s place (`Scope: land_rest`). The'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_surface.py::test_every_key_has_a_reader tests/test_modules.py tests/test_suite_shape.py tests/test_skills.py 2>&1 | tail -1
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:158:change's worktree, or its `commands.round_check` when it names one, a check of what the round
    754 passed in 29.27s

### Call 135

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py"); t = p.read_text()
    old = '''    kinds = dict.fromkeys((*sdlc.metrics.LANDED_GATES, "unknown"), 0)
        for c in landings:'''
    new = '''    # A factory run's landings alone: a change built by hand counts nowhere here.
        landings = [c for c in landings if c["counts"] is not None]
        kinds = dict.fromkeys((*sdlc.metrics.LANDED_GATES, "unknown"), 0)
        for c in landings:'''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''    `metrics.LANDED_GATES` and `unknown` (a `Sdlc-Landed` without `gate=`, every landing from
        before) over `landings`, the changes a factory landing made; `alone`'''
    new = '''    `metrics.LANDED_GATES` and `unknown` (a `Sdlc-Landed` without `gate=`, every landing from
        before) over `landings`, the changes a factory landing made, a run's alone; `alone`'''
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py -k "null_with_no_factory or how_landings_were_gated or gated_is_null" 2>&1 | tail -1
Exit: 0
Output:
    3 passed, 399 deselected in 5.67s

### Call 136

Command:
    grep -n "def test_a_train_of_one_whose_commit_fails_the_check_is_ejected" -A 30 tests/test_train.py
Exit: 0
Output:
    5066-    base = _git(root, "rev-parse", "main")
    5067-    fake_claude(tmp_path, monkeypatch)
    5068-    _begin(root, capsys)
    5069-    code, out, err = _loop(root, capsys)
    5070-    assert (code, out.get("done"), out["landed"]) == (0, True, []), out
    5071-    [ejected] = out["ejected"]
    5072-    assert (ejected["change"], ejected["cause"]) == (tree.name, "gate"), ejected
    5073-    assert f"{tree.name}/build/land-1.gate.md" in ejected["reason"], ejected
    5074-    assert "exit 1" in ejected["reason"], ejected
    5075-    assert _git(root, "rev-parse", "main") == base, "the base branch never moved"
    5076-    assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
    5077-    assert out["undos"] == [{"change": tree.name, "undo": None}], out["undos"]
    5078-    assert _git(tree, "status", "--porcelain") == "", "its records are in its commit"
    5079-    assert _git(tree, "rev-parse", "HEAD^") == base, "still its landing commit, on its old base"
    5080-    assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
    5081-    rel = f".sdlc/work/{tree.name}"
    5082-    assert _git(tree, "show", f"HEAD:{rel}/build/land-1.gate.md").startswith("GATE: FAIL")
    5083-    rows = [
    5084-        json.loads(x) for x in _git(tree, "show", f"HEAD:{rel}/runs/ejections.jsonl").splitlines()
    5085-    ]

### Call 137

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''WORKTREE_RE = re.compile(r"^Worktree: ([0-9a-f]+)\\s*$")''', '''WORKTREE_RE = re.compile(r"^Worktree: ([0-9a-f]+)\\s*$")
    # How many paths outside the change folders were untracked when it ran (484): a check reading
    # git's index (`git ls-files`) saw none of them, and sees them once `land` commits them, so a
    # landing never stands on such an attempt (217 R2). No line is none.
    UNTRACKED_RE = re.compile(r"^Untracked: (\\d+)\\s*$")''')
    rep('''            ran_on = None if land else worktree_tree(root)
                before = _landing_hashes(root, base)''', '''            ran_on = None if land else worktree_tree(root)
                unseen = 0 if land else len(_untracked_outside(root))
                before = _landing_hashes(root, base)''')
    rep('''    if ran_on and not land:
            said += f"Worktree: {ran_on}\\n"''', '''    if ran_on and not land:
            said += f"Worktree: {ran_on}\\n"
        if ran_on and unseen:
            said += f"Untracked: {unseen}\\n"''')
    rep('''    scope, fallback, extra, rest, ran_on = "full", None, None, None, None''',
        '''    scope, fallback, extra, rest, ran_on, unseen = "full", None, None, None, None, 0''')
    rep('''                             "scope": "full", "worktree": None, "changed": None,
                                 "reused": None, "tail": []})  # fmt: skip''', '''                             "scope": "full", "worktree": None, "changed": None,
                                 "untracked": 0, "reused": None, "tail": []})  # fmt: skip''')
    rep('''        elif attempts and (m := CHANGED_RE.match(line)):
                attempts[-1]["changed"] = m.group(1)''', '''        elif attempts and (m := CHANGED_RE.match(line)):
                attempts[-1]["changed"] = m.group(1)
            elif attempts and (m := UNTRACKED_RE.match(line)):
                attempts[-1]["untracked"] = int(m.group(1))''')
    rep('''    (`worktree`), its changed paths' digest (`changed`), the attempt it stands on (`reused`), each
        None when absent (484 R1), and its output's tail, unindented ([] for none)."""''', '''    (`worktree`), its changed paths' digest (`changed`), the attempt it stands on (`reused`), each
        None when absent (484 R1), how many paths outside the change folders were untracked as it ran
        (`untracked`, 0 when absent), and its output's tail, unindented ([] for none)."""''')
    rep('''def _changed_paths(root: Path, base: str) -> list[str]:''', '''def _untracked_outside(root: Path) -> list[str]:
        """The untracked paths in checkout `root` outside the change folders (484): what a check
        reading git's index can't see until they are committed. [] when git can't say."""
        work = work_rel(root) + "/"
        found = _git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
        return [p for p in found if p and not p.startswith(work)]


    def _changed_paths(root: Path, base: str) -> list[str]:''')
    p.write_text(t)

    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    found = _matching_attempt(tree, folder, name, stacked)
        if found is None or found["verdict"] != "PASS" or found["exit"] == "reused":
            return None'''
    new = '''    found = _matching_attempt(tree, folder, name, stacked)
        if found is None or found["verdict"] != "PASS" or found["exit"] == "reused":
            return None
        if found["untracked"]:
            return None  # a path the check's `git ls-files` never saw, committed since (217 R2)'''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''    branch's current `check` (scope `full`) or `round_check` (scope `round`). An unvouched record'''
    new = '''    branch's current `check` (scope `full`) or `round_check` (scope `round`), that ran with no
        untracked path outside the change folders (`Untracked:`: a check reading git's index never
        saw it, 217 R2). An unvouched record'''
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "_untracked_outside" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    1752:def _untracked_outside(root: Path) -> list[str]:
    8293:            unseen = 0 if land else len(_untracked_outside(root))

### Call 138

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f in ("plugins/factory/scripts/factory.py",):
        p = Path(f); t = p.read_text()
        t = t.replace("def _untracked_outside(root: Path) -> list[str]:", "def _unseen_paths(root: Path) -> list[str]:")
        t = t.replace("len(_untracked_outside(root))", "len(_unseen_paths(root))")
        p.write_text(t)
    EOF
    grep -n "last-id\|COUNTER" scripts/sdlc.py | grep -i "commit\|write\|add" | head -8
Exit: 0
Output:
    (Bash completed with no output)

### Call 139

Command:
    grep -n "last-id\|LAST_ID\|def claim" scripts/sdlc.py | head -12
Exit: 0
Output:
    589:    def claims(a: dict, b: dict) -> bool:
    1405:# The last id handed out, as the bare number, in `.sdlc/last-id`. "Last", not "next": the meaning
    1411:LAST_ID = "last-id"
    1415:    return state_path(home, LAST_ID)
    2785:    """The number in the last-id file: the last id handed out. None when the file is missing or
    2887:def claim(
    3027:        _write_state(tree or here, LAST_ID, f"{nid}\n")
    6582:STATE_FILES = (LAST_ID,)
    6913:        counter = tree / ".sdlc" / LAST_ID
    6917:            and _git(tree, "ls-files", "--error-unmatch", f".sdlc/{LAST_ID}") is None
    6918:            and _git(main, "cat-file", "-e", f"{trunk}:.sdlc/{LAST_ID}") is not None
    6931:            _write_state(tree, LAST_ID, kept)

### Call 140

Command:
    sed -n 6578,6590p scripts/sdlc.py; sed -n 6905,6935p scripts/sdlc.py
Exit: 0
Output:
            if (
                counter.is_file()
                and _git(tree, "ls-files", "--error-unmatch", f".sdlc/{LAST_ID}") is None
                and _git(main, "cat-file", "-e", f"{trunk}:.sdlc/{LAST_ID}") is not None
            ):
                kept = counter.read_text(encoding="utf-8")
                counter.unlink()
            err = _git_err(tree, "merge", "--ff-only", "-q", trunk)
            if err:
                if kept is not None:
                    counter.write_text(kept, encoding="utf-8", newline="\n")
                return refuse(
                    f"{trunk} changed what this change's uncommitted work changes: {err}", True
                )
            ours = int(kept.strip()) if kept is not None and kept.strip().isdigit() else 0
            if kept is not None and (_read_number(counter) or 0) < ours:
                _write_state(tree, LAST_ID, kept)
            report["action"] = "fast-forwarded"
        report.update(to=_git(tree, "rev-parse", "HEAD"), undo=f"git -C {tree} reset --keep {before}")
        return emit(0)

### Call 141

Command:
    grep -n "^COUNTER" plugins/factory/scripts/factory.py && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text()
    old = '''    """The untracked paths in checkout `root` outside the change folders (484): what a check
        reading git's index can't see until they are committed. [] when git can't say."""
        work = work_rel(root) + "/"
        found = _git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
        return [p for p in found if p and not p.startswith(work)]'''
    new = '''    """The untracked paths in checkout `root` outside the change folders and the id counter `new`
        writes beside them (`COUNTER`, untracked until ship commits it) (484): what a check reading
        git's index can't see until they are committed. [] when git can't say."""
        work = work_rel(root) + "/"
        found = _git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
        return [p for p in found if p and not p.startswith(work) and p != COUNTER]'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)
    EOF
    grep -n "^COUNTER" -A1 plugins/factory/scripts/factory.py
Exit: 0
Output:
    13340:COUNTER = ".sdlc/last-id"
    13341:COUNTER = ".sdlc/last-id"
    13342-# The most commits `resolve` carries past a conflict in the counter alone, so it never spins.

### Call 142

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''def _gated(root: Path, capsys, slug: str = "aa") -> Path:
        """A ready change whose build round's gate passed on its worktree, as a factory run leaves
        one: its record vouched, its attempt naming the tree it ran on."""
        tree = _ready(root, slug, {f"{slug}.txt": f"{slug}\\n"})''', '''def _gated(root: Path, capsys, slug: str = "aa", tracked: bool = True) -> Path:
        """A ready change whose build round's gate passed on its worktree, as a factory run leaves
        one: its record vouched, its attempt naming the tree it ran on. Its file is on the base first,
        so the round edits a tracked file, unless `tracked` is false: then it is new, and untracked
        as the gate runs."""
        if tracked:
            _commit(root, {f"{slug}.txt": "before\\n"}, f"{slug}.txt on the base")
        tree = _ready(root, slug, {f"{slug}.txt": f"{slug}\\n"})''')
    rep('''    ["code-move", "build-due", "unvouched", "newest-fails", "other-command", "pruned",
         "no-worktree"],
    )  # fmt: skip''', '''    ["code-move", "build-due", "unvouched", "newest-fails", "other-command", "pruned",
         "no-worktree", "untracked"],
    )  # fmt: skip''')
    rep('''    """484 R2: no reuse, so the train names its `gate`, when the base moved by code, a build is
        due, the round record isn't vouched, the newest attempt on the tree that lands is a FAIL, its
        command isn't the base's `check` now, its tree object is gone, or it has no `Worktree:`."""''',
    '''    """484 R2: no reuse, so the train names its `gate`, when the base moved by code, a build is
        due, the round record isn't vouched, the newest attempt on the tree that lands is a FAIL, its
        command isn't the base's `check` now, its tree object is gone, it has no `Worktree:`, or a
        path was untracked as it ran (`Untracked:`), which a check reading git's index never saw
        (217 R2)."""''')
    rep('''    tree = _gated(root, capsys)
        if case == "code-move":
            _move(root, 1)''', '''    tree = _gated(root, capsys, tracked=case != "untracked")
        if case == "code-move":
            _move(root, 1)''')
    p.write_text(t)

    p = Path("tests/test_factory_gate.py"); t = p.read_text()
    old = '''    assert attempt["reused"] is None
        lines = _attempt_lines(folder)'''
    new = '''    assert attempt["reused"] is None
        assert attempt["untracked"] == 1, "new.txt, untracked as it ran: a landing never reuses it"
        lines = _attempt_lines(folder)'''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''    assert (land["worktree"], land["changed"], land["reused"]) == (None, None, None), land'''
    new = '''    assert (land["worktree"], land["changed"], land["reused"]) == (None, None, None), land
        assert land["untracked"] == 0 and "Untracked:" not in (folder / "build" / "land-1.gate.md").read_text("utf-8")'''
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)

    p = Path("tests/test_land.py"); t = p.read_text()
    old = '''         "worktree": None, "changed": None, "reused": None, "tail": []}'''
    new = '''         "worktree": None, "changed": None, "untracked": 0, "reused": None, "tail": []}'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev ruff format tests plugins scripts >/dev/null; uv run --group dev ruff check . && uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_train.py -k "reusable_gate or round_gate or round_scope or land_rest or gate_was_reused or commit_fails_the_check or records_its_own or accepts_verdict or tree_and_changed" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 1
Output:
    E501 Line too long (112 > 100)
        --> scripts/retro.py:1682:101
         |
    1680 |     """How the window's landings were gated (484 R12), from history alone: `kinds`, each of
    1681 |     `metrics.LANDED_GATES` and `unknown` (a `Sdlc-Landed` without `gate=`, every landing from
    1682 |     before) over `landings`, the changes a factory landing made, a run's alone; `alone`, the landed changes in a
         |                                                                                                     ^^^^^^^^^^^^
    1683 |     train of one (`TRAIN: 1 of 1`) of those with a train line, a train whose mate was ejected not
    1684 |     among them; `seconds`, the median seconds of the landing gate attempts that ran, `check`'s and
         |

    Found 1 error.

### Call 143

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py"); t = p.read_text()
    old = '''    `metrics.LANDED_GATES` and `unknown` (a `Sdlc-Landed` without `gate=`, every landing from
        before) over `landings`, the changes a factory landing made, a run's alone; `alone`, the landed changes in a
        train of one (`TRAIN: 1 of 1`) of those with a train line, a train whose mate was ejected not
        among them;'''
    new = '''    `metrics.LANDED_GATES` and `unknown` (a `Sdlc-Landed` without `gate=`, every landing from
        before) over `landings`, the changes a factory landing made, a run's alone; `alone`, the
        landed changes in a train of one (`TRAIN: 1 of 1`) of those with a train line, a train whose
        mate was ejected not among them;'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev ruff check . && uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_train.py -k "reusable_gate or round_gate or round_scope or land_rest or gate_was_reused or commit_fails_the_check or records_its_own or accepts_verdict or tree_and_changed" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 1
Output:
    E501 Line too long (119 > 100)
        --> scripts/retro.py:1684:101
         |
    1682 |     before) over `landings`, the changes a factory landing made, a run's alone; `alone`, the
    1683 |     landed changes in a train of one (`TRAIN: 1 of 1`) of those with a train line, a train whose
    1684 |     mate was ejected not among them; `seconds`, the median seconds of the landing gate attempts that ran, `check`'s and
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    1685 |     `land_rest`'s apart; `saved_s`, an estimate: `reused` times `check`'s median, plus `rest`
    1686 |     times `check`'s less `land_rest`'s, null when a median it needs is unknown; and `ready_wait`'s
         |

    Found 1 error.

### Call 144

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap, re
    p = Path("scripts/retro.py"); t = p.read_text()
    start = t.index('    """How the window\'s landings were gated (484 R12)')
    end = t.index('"""', start + 8) + 3
    doc = t[start:end]
    body = " ".join(doc.strip().strip('"').split())
    lines = textwrap.wrap(body, width=96)
    new = '    """' + lines[0] + "\n" + "".join("    " + l + "\n" for l in lines[1:-1]) + "    " + lines[-1] + '"""'
    if len(lines) == 1:
        new = '    """' + lines[0] + '"""'
    t = t[:start] + new + t[end:]
    p.write_text(t)
    print(new)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1
Exit: 0
Output:
        """How the window's landings were gated (484 R12), from history alone: `kinds`, each of
        `metrics.LANDED_GATES` and `unknown` (a `Sdlc-Landed` without `gate=`, every landing from
        before) over `landings`, the changes a factory landing made, a run's alone; `alone`, the landed
        changes in a train of one (`TRAIN: 1 of 1`) of those with a train line, a train whose mate was
        ejected not among them; `seconds`, the median seconds of the landing gate attempts that ran,
        `check`'s and `land_rest`'s apart; `saved_s`, an estimate: `reused` times `check`'s median, plus
        `rest` times `check`'s less `land_rest`'s, null when a median it needs is unknown; and
        `ready_wait`'s median for the changes that landed alone and in trains of two or more, from
        `Sdlc-Lead`."""
    All checks passed!
    431 files already formatted
    [This command modified 1 file you've previously read: scripts/retro.py. Call Read before editing.]

### Call 145

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_train.py -k "reusable_gate or round_gate or round_scope or land_rest or gate_was_reused or commit_fails_the_check or records_its_own or accepts_verdict or tree_and_changed" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    20 passed in 62.52s (0:01:02)

### Call 146

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    2 passed in 18.55s

### Call 147

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, pairs):
        p = Path(f); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (f, old)
            t = t.replace(old, new)
        p.write_text(t)
    edit("plugins/factory/README.md", [(
    '''  register and its own folder (the base moved by the register alone, no conflict resolved, no
      `[commands] build` due): its gate is reused,''',
    '''  register and its own folder (the base moved by the register alone, no conflict resolved, no
      `[commands] build` due, and no path outside the change folders untracked as the round ran,
      `Untracked:`, which a check reading `git ls-files` couldn't see): its gate is reused,''')])
    edit("docs/REFERENCE.md", [(
    '''register alone, no conflict resolved while stacking, no `[commands] build` due): that gate is''',
    '''register alone, no conflict resolved while stacking, no `[commands] build` due, and no path
    outside the change folders untracked as the round ran, since a check reading `git ls-files`
    never saw it): that gate is''')])
    edit(".sdlc/work/484-landing-reuses-a-green-build-gate/plan.md", [(
    '''## Rollback''',
    '''- **An untracked path is never reused (D: default, raised in the report).** The full suite showed
      217 R2's test, `test_a_train_of_one_whose_commit_fails_the_check_is_ejected`, landing a change
      its committed form fails. Its check reads `git ls-files`: the round's new file was untracked as
      the round ran, the tree is the same, and the check's answer isn't. A round attempt now records
      `Untracked: <n>`, the paths outside the change folders and the id counter that were untracked
      as it ran (`factory._unseen_paths()`), and `reusable_gate()` never reuses one with any. Without
      this, R5's existing train-of-one tests would not pass unchanged. A change that adds a new file
      is gated in full.

    ## Rollback''')])
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 148

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 484 > /tmp/check484.log 2>&1; echo "exit $?"; tail -6 /tmp/check484.log
Exit: 0
Output:
    exit 0

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 149

Command:
    git status --short && git diff --stat | tail -3
Exit: 0
Output:
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/conftest.py
     M tests/round_gate.py
     M tests/test_config_resolution.py
     M tests/test_factory_gate.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_retro.py
     M tests/test_round_gate.py
     M tests/test_train.py
    ?? .sdlc/work/484-landing-reuses-a-green-build-gate/
     tests/test_round_gate.py             |  61 +++++++-
     tests/test_train.py                  | 274 +++++++++++++++++++++++++++++++++-
     27 files changed, 1175 insertions(+), 70 deletions(-)

### Call 150

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "reusable_gate or round_gate or round_scope or land_rest or gate_was_reused or commit_fails_the_check or green_train_of_three or no_check_says"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...................                                                      [100%]
    19 passed in 41.68s

### Call 151

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "records_its_own_gate or records_none or covered_it or reused_gate_when_gated or kinds_are_the_trailers or question or accepts_verdict"
Exit: 0
Output:
    .....................                                                    [100%]
    21 passed, 274 deselected in 6.71s

### Call 152

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py tests/test_patch_round.py tests/test_config_resolution.py tests/test_round_gate.py tests/test_metrics.py tests/test_modules.py tests/test_hand_gate.py
Exit: 0
Output:
    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 29%]
    ........................................................................ [ 39%]
    ........................................................................ [ 49%]
    ........................................................................ [ 59%]
    ........................................................................ [ 69%]
    ........................................................................ [ 79%]
    ........................................................................ [ 89%]
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    722 passed in 131.31s (0:02:11)

### Call 153

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py -k "how_landings_were_gated or gated_is_null or null_with_no_factory or round_check_misses"
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 397 deselected in 8.48s

### Call 154

Command:
    SDLC_CHANGED=$'tests/test_train.py\ntests/test_land.py\ntests/test_retro.py' ./check.sh --rest
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...


    no tests ran in 2.17s

### Call 155

Command:
    ! ./check.sh --bogus
Exit: 0
Output:
    usage: ./check.sh [--round | --rest]

### Call 156

Command:
    uv run --quiet --script scripts/sdlc.py accept 484
Exit: 0
Output:
    {
      "change": "484-landing-reuses-a-green-build-gate",
      "checks": [
        {
          "name": "The docs name the reused landing gate",
          "command": "grep -q \"REUSED GATE:\" plugins/factory/README.md &&\ngrep -q \"land_rest\" plugins/factory/README.md &&\ntr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'reuses no round gate' &&\ngrep -qF 'land_rest = \"mak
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

### Call 157

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 484
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

