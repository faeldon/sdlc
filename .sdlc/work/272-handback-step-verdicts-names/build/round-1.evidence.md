# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 018511a8-d13e-4119-943a-63fe1d8a24bf
Task: build

### Call 1

Command:
    ls .sdlc/work/272-handback-step-verdicts-names && cat .sdlc/work/272-handback-step-verdicts-names/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - In `loop_state()`, read the change's stage and name `handback` before `done` while it is
      `build` with a readable decision.
    - Build's `SKILL.md` Step 3: `handback` runs `factory.py stage <NNN> test`, then `verdicts` again.
    - Every reader of `next: done` (the board, `status`, autopilot) treats `handback` as finished but
      for the move; 265 can use it for autopilot's held changes.
    - Tests in `tests/test_factory*.py` for both readings, and `test_skills.py` for the step.

    ## Constraints

    - `verdicts` decides from the rounds and the change's own files alone.
    - `stage` is the only writer of `stage:`; `verdicts` never moves it.

    ## Open questions

    - Should `handback` go before or after 265, which hands back autopilot's held changes?
    ?? .sdlc/work/272-handback-step-verdicts-names/
    6d1ba9f File 2026-12-04-50
    342509a File 2026-12-04-49
    c6362a0 File 2026-12-04-43, 2026-12-04-44, 2026-12-04-45, 2026-12-04-46, 2026-12-04-47, 2026-12-04-48

### Call 2

Command:
    ls .sdlc/work/272-handback-step-verdicts-names/runs; grep -n "def loop_state" -A120 plugins/factory/scripts/run_state.py | head -200
Exit: 0
Output:
    237-    carried = [
    238-        uncarried_text(i, why)
    239-        for i, why in uncarried(folder, ledger, decision, run["sensitive"], closes)
    240-    ]
    241-    if carried:
    242-        problems += carried
    243-        mendable.setdefault("approver", []).extend(carried)
    244-    # An ESCALATE with nothing the script reads for the person to decide: the approver's to give
    245-    # again, each reason on its own line.
    246-    if reasonless := unreasoned(folder, ledger, decision):
    247-        problems += reasonless
    248-        mendable.setdefault("approver", []).extend(reasonless)
    249-    # Each role is mended once a round: one already mended (`runs/mended`) is a stop like any other.
    250-    done = factory.mended(folder)
    251-    rnd = last["round"] if last else 0
    252-    for role in [r for r in mendable if (r, built if r == "builder" else rnd) in done]:
    253-        del mendable[role]
    254-    every = {p for found in mendable.values() for p in found}
    255-    if moved:
    256-        problems.append(f"HEAD moved from {head} to {tip}: no agent may commit")

### Call 3

Command:
    sed -n 256,360p plugins/factory/scripts/run_state.py; grep -rn '"done"' plugins/factory/scripts/*.py scripts/*.py | head -40
Exit: 0
Output:
    scripts/closing.py:954:        "done": [],
    scripts/closing.py:1137:            report["done"].append(name)
    scripts/closing.py:1227:        if marked["done"] or marked["failed"]:
    scripts/closing.py:1273:    c.report["done"].append("push")
    scripts/closing.py:1295:        c.report["done"].append("cleanup")
    scripts/retro.py:542:FOLLOWED = ("done", "dropped", "carried", "vanished")
    scripts/retro.py:577:            rows.append({"id": e["id"], "verdict": "done", "change": by})
    scripts/retro.py:613:        elif cur["status"] == "done":
    scripts/retro.py:614:            verdict = "done"
    scripts/retro.py:619:            verdict = "done" if built else "dropped"
    scripts/retro.py:643:    kept = sum(k["done"] + k["dropped"] for k in kinds)
    scripts/retro.py:1954:        done = {kind: k["done"] + k["dropped"] for kind, k in kinds.items() if k}
    scripts/retro.py:5107:        "done": [],
    scripts/retro.py:5196:    report["done"].append("commit")
    scripts/retro.py:5201:        report["done"].append("draft removed")
    scripts/retro.py:5204:        report["done"].append("experience draft removed")
    scripts/sdlc.py:2587:            marked = mark_issues(home, found, closes) if closes else {"done": [], "failed": []}
    scripts/sdlc.py:2589:            report.setdefault("done", []).extend(marked["done"] + sent["done"])
    scripts/sdlc.py:4776:    report: dict = {"change": ident, "reached": None, "paths": [], "refusals": [], "done": []}
    scripts/sdlc.py:4837:        report["done"].append("stamp")

### Call 4

Command:
    sed -n 5395,5420p plugins/factory/scripts/factory.py; sed -n 740,800p plugins/factory/scripts/autopilot.py; sed -n 1400,1420p plugins/factory/scripts/autopilot.py; sed -n 2725,2740p plugins/factory/scripts/landing.py; sed -n 2990,3015p plugins/factory/scripts/landing.py
Exit: 0
Output:
                why = "; ".join((found or {}).get("refusals") or []) or said.strip()[-300:]
                return _run_end(main, reading, undos, {
                    "next": "train", "change": None, "cause": None,
                    "reason": why or f"train exited {code}", "way_on": f"run train, then {RERUN}",
                })  # fmt: skip
            reading = found
            nxt, name = reading.get("next"), reading.get("change")
            if nxt == "done":
                return _run_end(main, reading, undos)
            path = train_path(main)
            key = (nxt, name, path.read_bytes() if path and path.is_file() else None)
            if key == last:
                return _run_end(main, reading, undos, {
                    "next": nxt, "change": name, "cause": reading.get("cause"), "record": True,
                    "reason": f"train named {nxt} for {name} twice in a row with nothing changed: "
                              "the step didn't take",
                    "way_on": f"run train to see where it stands, then {RERUN} by hand",
                })  # fmt: skip
            last = key
            print(f"train: {nxt} {name or ''}".rstrip(), file=sys.stderr, flush=True)

### Call 5

Command:
    grep -n "def finish" -A50 plugins/factory/scripts/autopilot.py; grep -n "AUTOPILOT_STEPS\b" -A12 plugins/factory/scripts/autopilot.py | head -40
Exit: 0
Output:
    93-    "start": (("stage", "{num}", "build"),),
    94-    "build": (("agent", "{num}", "--task", "build"), ("snapshot", "{num}", "--round", "{round}")),
    95-    "fix": (("agent", "{num}", "--task", "fix"), ("snapshot", "{num}", "--round", "{round}")),
    96-    "gate": (("gate", "{num}"),),
    97-    "review": (("agent", "{num}", "--task", "review", "--role", "{role}"),),
    98-    "arbitrate": (("agent", "{num}", "--task", "arbitrate"),),
    99-    "rework": (("agent", "{num}", "--task", "rework"), ("snapshot", "{num}", "--round", "{round}")),
    --
    680:    """`AUTOPILOT_STEPS[step]` filled, one argv a template; a `{role}` template once a role."""
    681-    out = []
    682:    for template in AUTOPILOT_STEPS[step]:
    683-        roles = fill.get("roles") or [] if "{role}" in template else [None]
    684-        for role in roles:
    685-            out.append([str(part).format(**fill, role=role) for part in template])
    686-    return out
    687-
    688-
    689-def _failed(result: dict) -> str | None:
    690-    """Why a step's command failed, or None: a gate or a check that ran red is the next reading's
    691-    to read, as the train's loop reads them."""

### Call 6

Command:
    grep -n "done" plugins/factory/skills/build/SKILL.md plugins/factory/skills/*/SKILL.md | grep -iv "abandon" | head -40; grep -n "The loop's states" -A40 plugins/factory/README.md | head -60
Exit: 0
Output:
    376-
    --
    755:`done` or `stop`, each a row of *The loop's states*); a busy host's park, waited out (`park --wait`)
    756-or cleared past its deadline (`park --clear`); a Tier 1 change upgraded to Tier 2 on your answer (`upgrade`, through `sdlc`'s own
    757-`upgrade`); the gate itself, the base branch's check run on each build and recorded attempt by
    758-attempt (`gate`), its `[commands] build` once at a landing train's tip (`gate --land --build`, into
    759-`build/land-<n>.build.md`), and an agent's full run of the check that records nothing (`check`),
    760-through one function (`_run_check()`), the only places it runs a host's command, each holding one of `gate_jobs` slots,
    761-an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that the OS frees however the gate
    762-ends, and that `sdlc.py gate`, the gate run by hand, takes too, through pinned copies; the change
    763-brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and `resolve`); each agent
    764-session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    765-(`agent`, the one place it runs `claude`); an approved spec draft copied into `spec.md` byte for
    766-byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    767-`agent` runs first); the changes ready to ship and their order (`ready`); the landing's batch, its
    768-signals and its question (`land-check`), the train and its next step (`train`, with `--begin`, its
    769-`--fix`, `--eject` and `--stop`; `train --run`, the loop that takes each step, under the run lock,
    770-and `--cancel`), each change's landing (`land`, `resolve --onto`, `land-fix`, `land-verdicts`), each
    771-landing step recorded as it starts in `runs/land-step.md` for the board's landing track
    772-(`land-verdicts --record` adds a stop and why, a plain line over the tool's words), its acceptance

### Call 7

Command:
    sed -n 440,560p plugins/factory/skills/build/SKILL.md; grep -n "allowed-tools" plugins/factory/skills/build/SKILL.md; grep -n "stage" plugins/factory/skills/build/SKILL.md | head -40
Exit: 0
Output:
    120:the run starts from, `spec`, true for a Tier 2 at `stage: plan`, whose spec the spec-writer drafts
    121:before the gate, and every refusal: no worktree for the change, or a stage this can't start from
    122:(Tier 2 needs `stage: plan` or `design`; Tier 1, `stage: plan`). A run that stopped part way left
    123:the change at `stage: build`, and starts again from where its files say. `start` also gives
    128:**An escalated change can go back to the factory.** At `stage: test` with a `decision.md` that
    156:stopped part way at `stage: build`, or one upgraded to Tier 2 at any stage, which moves nothing, since its rounds were gated and reviewed on
    242:> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to <rounds> rounds (or <light reviewers> in
    247:On a spec draft, a no leaves the change a Tier 2 at `stage: plan`, which `sdlc.py vet` reads as
    284:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design && \
    285:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> build
    289:nothing, with no draft, off a Tier 2 at `stage: plan`, or once `spec.md` is no longer its scaffold;
    291:rerun after the spec was copied), run only the moves still owed: no `write-spec`, `stage design`
    292:only while the change is at `stage: plan`, then `stage build`. Then strike the open questions the spec resolved in
    294:last `stage`. With a `restart`, run `restart` in place of both: it writes
    295:`build/round-<R>.restart.md`, renames `decision.md` to `decision-<n>.md` and sets `stage: build`,
    433:     own `sdlc.py upgrade`, which sets `tier: 2` and `stage: plan` and scaffolds `spec.md` and
    445:     `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the moves still owed
    494:   - **`stop`**: report its `problems` for the change, and leave it. It stays at `stage: build`,
    529:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
    544:what the run cost: the `cost` that `stage <NNN> test` printed, its `usd` total and the split

### Call 8

Command:
    grep -n "^## Step 3" -A40 plugins/factory/skills/build/SKILL.md | head -70
Exit: 0
Output:
    299-`R` there, and pass `--words R<n>`; without words, leave `--words` out. The words never go on the
    300-command line, only their id.
    301-
    302-```bash
    303-uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart <NNN> --words <R1>
    304-```
    305-
    306-Then go to step 2: `verdicts` names `build` at round `<R>`. **On a rerun whose `start` gave a
    307-`parked` with `expired` true,** clear that park after the yes and before the first `verdicts`, so
    308-the build is gated again rather than stopped again on the old deadline:
    309-
    310-```bash
    311-uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --clear
    312-```
    313-
    314-It refuses a park still within its deadline; a refusal is reported, and the run goes on to step 2,
    315-which reads the park as it stands. Every `factory.py agent` call below runs with
    316-`run_in_background`; when it exits, read its JSON (`to`, the file it wrote, or `problem`) and take
    317-the next step for that change. A `problem` is a stop, reported for that change alone.
    318-

### Call 9

Command:
    sed -n 318,345p plugins/factory/skills/build/SKILL.md; grep -rn "handback\|hand-back\|hand it back\|Hand it back" plugins/ scripts/ tests/ docs/ README.md | head -30
Exit: 0
Output:
       **After every builder report,** snapshot what its build left, `<N>` being that report's
       round, so the next round's reviewers read what the rework changed:

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py snapshot <NNN> --round <N>
       ```
    2. **Ask the script what's next**, after every step from here on: gather the decisions raised so
       far into the ledger, then read the loop's state.

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py decisions <NNN> && \
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py verdicts <NNN> --head <head> --record
       ```

    plugins/factory/README.md:504:prompt or a reply. The hand-back to `stage: test` and `factory.py ready` give each change's total,
    plugins/factory/skills/build/SKILL.md:526:3. **Hand it back.**
    tests/test_factory_agent.py:499:    assert "cost" not in out, "only the hand-back reports it"
    tests/test_factory_decisions.py:946:    _run(capsys, factory.cmd_stage, root, "008", "test")  # the hand-back
    tests/test_skills.py:1720:    stop = " ".join(build.split("**`stop`**")[1].split("3. **Hand it back.**")[0].split())

### Call 10

Command:
    grep -rn "== \"done\"\|'done'\|\"next\": \"done\"\|next.*done" tests/*.py | grep -v "\"done\"\]" | head -40; sed -n 1710,1730p tests/test_skills.py
Exit: 0
Output:
        assert "**End it with `## Evidence`:**" in builder and "no `exit:` line" in builder
        behaviour = (FACTORY / "agents" / "reviewer-behaviour.md").read_text(encoding="utf-8")
        assert "## checks.md: read, never run" in behaviour
        assert "**Never run\nthem yourself**" in behaviour or "**Never run them yourself**" in behaviour
        assert "End with `## Evidence`" in behaviour and "[commands] check" in behaviour
        for prompt in (builder, behaviour):
            assert "exactly as you ran it" in " ".join(prompt.split()), "244 R12"
        assert "- PREEXISTING:" in behaviour and "never raise a settled point again" in behaviour
        build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
        stop = " ".join(build.split("**`stop`**")[1].split("3. **Hand it back.**")[0].split())
        assert "is the one kind this run can mend itself,** once" in stop
        assert "a missing `## Evidence`" in stop and "a reviewer's verdict lines that disagree" in stop
        assert "Never write the evidence or the verdict yourself" in stop, (
            "the agent re-runs; the session never fakes it"
        )


    def test_the_agents_that_wait_never_sleep() -> None:
        """166: the builder and the behaviour check, the agents that wait on a command, are told never
        to `sleep`, which the harness refuses in the foreground, and how to wait instead: the command's

### Call 11

Command:
    grep -n "verdicts\|\"next\"" scripts/board.py scripts/factory_records.py scripts/sdlc.py | head -30; sed -n 530,565p scripts/board.py
Exit: 0
Output:
        elif (mtime := sdlc.factory_records.builder_started(folder)) is not None and not entry.get(
            "built"
        ):
            rec = {**blank, "step": "build", "round": 1, "at": mtime}
        else:
            return None
        renamed = sdlc.factory_records.RENAMED
        step = renamed.get(rec["step"], rec["step"])
        if step == "stop":
            return None
        paused = step in sdlc.factory_records.PAUSES
        after = renamed.get(rec.get("after") or "", rec.get("after") or "")
        at = AT.get(after) if paused else AT.get(step)
        if step == "done":
            at = len(TRACK)
        if at is None:
            return None
        rnd = rec["round"] or (max(entry.get("built") or [0]) or None)
        # A run stopped early: the record's reasons, and the words the approve step says them in.
        early = (

### Call 12

Command:
    sed -n 100,130p scripts/factory_records.py; grep -n "PAUSES\|RENAMED\|AT = \|TRACK = " scripts/factory_records.py scripts/board.py scripts/sdlc.py | head; grep -n "def _record_step\|STEP\b.*write\|write_step\|def record_step" plugins/factory/scripts/*.py | head
Exit: 0
Output:
    # The depth the reading reviews at (`depth()`), from 175 on: a run never lightens, so its last
    # record's is its deepest; a record without the line has none, never `light`.
    DEPTH_RE = re.compile(r"^DEPTH: (full|light)\s*$")
    SINCE_RE = re.compile(r"^SINCE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    AFTER_RE = re.compile(r"^AFTER: ([a-z]+)\s*$")
    # The role a `mend` step answers for, which `factory.py agent --task mend` writes as it starts.
    ROLE_RE = re.compile(r"^ROLE: ([a-z-]+)\s*$")
    AGENT_TIMEOUT = 3 * 3600
    # A change parked on a host resource (222): `runs/parked.md`, which only `factory.py gate` writes,
    scripts/board.py:73:# from before the verifier became the arbiter is read as its name now, `factory_records.RENAMED`).
    scripts/board.py:74:# A pause (`factory_records.PAUSES`, `factory.py`'s) keeps the position it paused at; `done` is
    scripts/board.py:76:TRACK = ("build", "gate", "review", "arbitrate", "rework", "approve")
    scripts/board.py:77:AT = {
    scripts/board.py:84:MEND_AT = {"arbiter": "arbitrate", "approver": "approve"}
    scripts/board.py:94:LAND_TRACK = ("ship", "rebase", "gate", "acceptance", "review", "arbitrate", "close")
    scripts/board.py:95:LAND_AT = {
    scripts/board.py:552:    renamed = sdlc.factory_records.RENAMED
    scripts/board.py:556:    paused = step in sdlc.factory_records.PAUSES
    scripts/board.py:642:    renamed = sdlc.factory_records.RENAMED
    plugins/factory/scripts/factory.py:3296:def _record_step(folder: Path, out: dict) -> None:

### Call 13

Command:
    sed -n 66,92p scripts/board.py; sed -n 3280,3340p plugins/factory/scripts/factory.py; grep -n "PAUSES =\|RENAMED =" -A4 scripts/factory_records.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    scripts/factory_records.py-144-# first, which `upgraded_build()` reads.
    scripts/factory_records.py-145-UPGRADED_FILE_RE = re.compile(r"^round-(\d+)\.upgraded\.md$")
    scripts/factory_records.py-146-# The step a landing is at, written by each landing command as it starts (`factory.py`'s
    --
    scripts/factory_records.py:158:RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
    scripts/factory_records.py-159-MOVES_RE = re.compile(r"^MOVES: ?(\d*)\s*$")
    scripts/factory_records.py-160-TRAIN_RE = re.compile(r"^TRAIN: (\d+) of (\d+)\s*$")
    scripts/factory_records.py-161-WAITS_RE = re.compile(r"^WAITS: (.+?)\s*$")
    scripts/factory_records.py-162-LAND_TIMES = Path("runs") / "land-times.jsonl"
    plugins/factory/scripts/factory.py:5372:PAUSES = ("decide", "move", "upgrade", "spec")
    plugins/factory/scripts/factory.py-5373-# What moves a stopped run on, by its way: the record's `NEXT:` line, the command and a few words,
    plugins/factory/scripts/factory.py-5374-# so it reads in two lines of a card at phone width (the board's `next:`, `status`'s `→` line).
    plugins/factory/scripts/factory.py-5375-WAYS = {
    plugins/factory/scripts/factory.py-5376-    "ship": "read the commit, then /sdlc:ship {id}",
    --
    plugins/factory/scripts/factory.py:5454:RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
    plugins/factory/scripts/factory.py-5455-# Every prompt an agent is sent is text in the plugin's own `prompts/<file>.md` (`PROMPTS_DIR`),
    plugins/factory/scripts/factory.py-5456-# never a host's: a `# ` title, a `>` note, then one `## <part>` section per piece of text, its
    plugins/factory/scripts/factory.py-5457-# placeholders `string.Template`'s (`${name}`, `$$` a literal `$`), so a filled value is never read
    plugins/factory/scripts/factory.py-5458-# as one. The script picks the parts a prompt needs, as its `if`s always did, and joins them. This

### Call 14

Command:
    grep -n "read_step\|\[\"step\"\]\|\.get(\"step\")" scripts/*.py plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
    scripts/factory_records.py:610:    """`runs/step.md`'s fields, as `factory.py`'s `read_step()` reads them (a test pins the two),
    scripts/factory_records.py:667:        if not isinstance(row, dict) or not isinstance(row.get("step"), str):
    scripts/factory_records.py:674:        rows.append({"step": row["step"], "round": rnd, "seconds": float(seconds)})
    scripts/factory_records.py:964:    step = read_step(show(STEP.as_posix()) or "")
    scripts/factory_records.py:970:            1 for r in read_land_times(show(LAND_TIMES.as_posix()) or "") if r["step"] == "resolve"
    scripts/sdlc.py:5509:        named, step, since = data["change"], data["step"], data["since"]
    scripts/sdlc.py:5761:        return needs + (["answer ship's question"] if ship.get("step") == "asking" else [])
    plugins/factory/scripts/run_state.py:19:records it writes (`stop_text()`, `step_text()`, `read_step()`, which the board's copies follow),
    plugins/factory/scripts/factory.py:3252:def read_step(text: str) -> dict | None:
    plugins/factory/scripts/factory.py:3301:        old = read_step(path.read_text(encoding="utf-8", errors="replace"))
    plugins/factory/scripts/factory.py:3304:    same = old and old["step"] == out["next"] and old["round"] == out.get("round")
    plugins/factory/scripts/factory.py:3308:        after = old["after"] if old["step"] in PAUSES else old["step"]
    plugins/factory/scripts/factory.py:3325:    old = read_step(before or "") or {}
    plugins/factory/scripts/factory.py:3376:        if not isinstance(row, dict) or not isinstance(row.get("step"), str):
    plugins/factory/scripts/factory.py:3383:        rows.append({"step": row["step"], "round": rnd, "seconds": float(seconds)})
    plugins/factory/scripts/factory.py:3437:    same = old and old["step"] == step and old["round"] == out["round"]
    plugins/factory/scripts/factory.py:3442:        after = old["after"] if old["step"] in ("stop", "eject") else old["step"]
    plugins/factory/scripts/factory.py:3444:    if old and not same and old["since"] and old["step"] not in ("stop", "eject"):
    plugins/factory/scripts/factory.py:3447:        row = {"step": old["step"], "round": old["round"],
    plugins/factory/scripts/factory.py:4695:    same = bool(old) and old["step"] == step and old["round"] == rnd

### Call 15

Command:
    grep -n "\[\"next\"\] ==\|\[\"next\"\] in\|get(\"next\") ==\|get(\"next\") in\|nxt ==\|nxt in" plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py plugins/factory/scripts/autopilot.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/run_state.py:312:    if out["next"] == "rework":
    plugins/factory/scripts/run_state.py:314:    elif out["next"] == "review" and prev and prev["complete"] and rnd not in fresh:
    plugins/factory/scripts/autopilot.py:748:    if nxt == "parked":
    plugins/factory/scripts/autopilot.py:751:    if nxt == "stop" and reading.get("way") == "mend":
    plugins/factory/scripts/autopilot.py:756:    if nxt in ("stop", "upgrade", "spec", "move"):
    plugins/factory/scripts/autopilot.py:763:    if nxt == "decide":
    plugins/factory/scripts/autopilot.py:765:    if nxt == "done":
    plugins/factory/scripts/autopilot.py:767:    if nxt == "review":
    plugins/factory/scripts/autopilot.py:1227:    return reading.get("next") == "approve" or (
    plugins/factory/scripts/autopilot.py:1229:        and reading.get("next") in ("review", "arbitrate", "gate", "fix")
    plugins/factory/scripts/autopilot.py:1307:            "cancelled": (stopped or {}).get("next") == "cancel"}  # fmt: skip
    plugins/factory/scripts/autopilot.py:1418:        park = got.get("parked") if reading.get("next") == "parked" else None
    plugins/factory/scripts/factory.py:3307:    if out["next"] in PAUSES and old:
    plugins/factory/scripts/factory.py:3529:        if out["next"] == "stop":
    plugins/factory/scripts/factory.py:6064:        if upgrade and state["next"] == "spec":
    plugins/factory/scripts/factory.py:6196:        if state["next"] == "move":
    plugins/factory/scripts/factory.py:6203:        if state["next"] in ("upgrade", "spec") or (
    plugins/factory/scripts/factory.py:6204:            upgrade and state["next"] == "build" and rnd == upgrade["round"]
    plugins/factory/scripts/factory.py:6529:        state["next"] == "stop" and state.get("way") == "mend" and role in state["mend"]
    plugins/factory/scripts/factory.py:6570:    at_p = bool(upgrade) and state["next"] == "build" and state["round"] == upgrade["round"]

### Call 16

Command:
    sed -n 1,80p tests/test_factory_loop.py; sed -n 200,235p tests/test_factory_loop.py
Exit: 0
Output:
        _verified(root, 2, kept=["test: test fix 2"])
        assert _verdicts(root, capsys)["next"] == "rework"
        _round(root, 3, test="CHANGES")
        _verified(root, 3, kept=["test: test fix 3"])
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["exhausted"]) == ("approve", 3, True)
        assert out["rounds"][2]["reviews"]["test"]["changes"] == ["test fix 3"]


    def test_all_pass_goes_to_the_approver_then_done(tmp_path, capsys) -> None:
        root = _change(tmp_path)
        _round(root, 1)
        out = _verdicts(root, capsys)
        assert (out["next"], out["exhausted"]) == ("approve", False)
        (root / ".sdlc" / "work" / NAME / "decision.md").write_text("DECISION: READY\n\nAll pass.\n")
        out = _verdicts(root, capsys)
        assert (out["next"], out["decision"]) == ("done", "READY")


    def test_a_reply_without_a_verdict_stops_the_run(tmp_path, capsys) -> None:

### Call 17

Command:
    grep -n "def _change\b" -A40 tests/factory_helpers.py | head -60; grep -n "def _verdicts" -A10 tests/factory_helpers.py
Exit: 0
Output:
    89-    folder.mkdir(parents=True, exist_ok=True)
    90-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    91-    tail = EVIDENCE if role == "behaviour" else ""
    92-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    93-    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    94-
    95-
    96-# What a builder report and a behaviour check end with: each command, its output's tail, its exit.
    97-EVIDENCE = "\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"
    144:def _verdicts(root, capsys, head=None) -> dict:
    145-    return _run(capsys, factory.cmd_verdicts, root, "008", head)[1]
    146-
    147-
    148-# ---------------------------------------------------------------- the stop record (085)
    149-
    150-
    151-def _record(root, capsys, head: str) -> tuple[int, dict]:
    152-    return _run(capsys, factory.cmd_verdicts, root, "008", head, True)
    153-
    154-

### Call 18

Command:
    uv run --group dev pytest tests/test_factory_loop.py::test_a_decision_at_stage_build_is_handed_back_before_done -q 2>&1 | tail -8
Exit: 0
Output:
    E
    E         At index 0 diff: 'done' != 'handback'
    E         Use -v to get more diff

    tests/test_factory_loop.py:243: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_a_decision_at_stage_build_is_handed_back_before_done
    1 failed in 1.16s

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/run_state.py"); t=p.read_text()
    old='''    elif decision:
            out["next"] = "done"
    '''
    new='''    elif decision:
            # The move to `stage: test` is a step the loop names (272), never one to remember; only
            # `stage` writes it, so a change still at `build` reads `handback` until it has run.
            out["next"] = "handback" if stage == "build" else "done"
    '''
    assert t.count(old)==1; p.write_text(t.replace(old,new))
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    old='''    "upgrade", "spec", "parked", "done", "stop",
    )  # fmt: skip'''
    new='''    "upgrade", "spec", "parked", "handback", "done", "stop",
    )  # fmt: skip'''
    assert t.count(old)==1; p.write_text(t.replace(old,new))
    EOF
    grep -n "STEPS\|loop's states\|README" tests/test_factory_park.py | head
Exit: 0
Output:
    177:    root = _busy_change(tmp_path, f"printf more >> README.md; {BUSY}")
    181:    assert out["exit"] == "75" and out["tree"] == "changed: README.md", out
    183:    assert text.startswith("GATE: FAIL\n") and "Tree: changed: README.md" in text, text
    361:    """R17: every `next` the reading names is in `STEPS`, and the README's table has a row for
    366:    assert assigned <= set(factory.STEPS), assigned - set(factory.STEPS)
    367:    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    368:    section = readme.split("### The loop's states", 1)[1].split("\n#", 1)[0]
    374:    assert set(rows) == set(factory.STEPS), set(factory.STEPS) ^ set(rows)

### Call 20

Command:
    sed -n 355,385p tests/test_factory_park.py
Exit: 0
Output:
        assert assigned <= set(factory.STEPS), assigned - set(factory.STEPS)
        readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        section = readme.split("### The loop's states", 1)[1].split("\n#", 1)[0]
        rows = {}
        for line in section.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 4 and (m := re.fullmatch(r"`([a-z]+)`", cells[0])):
                rows[m.group(1)] = cells
        assert set(rows) == set(factory.STEPS), set(factory.STEPS) ^ set(rows)
        assert all(row[3] for row in rows.values()), rows


    # ---------------------------------------------------------------- slots and check (R12, R14)


    def test_a_gate_slot_wait_ends(tmp_path, monkeypatch) -> None:
        """R12: with every slot held, `gate_slot()` gives up at `SLOT_WAIT`, holding nothing."""
        root = _change(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        start = time.monotonic()

### Call 21

Command:
    sed -n 335,358p tests/test_factory_park.py
Exit: 0
Output:
        """Every value `run_state.py` assigns to `out["next"]`, alone or in a tuple assignment."""
        found = set()
        for node in ast.walk(tree):
            if not isinstance(node, ast.Assign):
                continue
            for target in node.targets:
                pairs = []
                if isinstance(target, ast.Tuple) and isinstance(node.value, ast.Tuple):
                    pairs = list(zip(target.elts, node.value.elts, strict=False))
                else:
                    pairs = [(target, node.value)]
                for t, v in pairs:
                    is_next = (
                        isinstance(t, ast.Subscript)
                        and isinstance(t.slice, ast.Constant)
                        and t.slice.value == "next"
                    )
                    if is_next and isinstance(v, ast.Constant):
                        found.add(v.value)
        return found

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/run_state.py"); t=p.read_text()
    old='''    elif decision:
            # The move to `stage: test` is a step the loop names (272), never one to remember; only
            # `stage` writes it, so a change still at `build` reads `handback` until it has run.
            out["next"] = "handback" if stage == "build" else "done"
    '''
    new='''    elif decision and stage == "build":
            # The move to `stage: test` is a step the loop names (272), never one to remember; only
            # `stage` writes it, so a change still at `build` reads `handback` until it has run.
            out["next"] = "handback"
        elif decision:
            out["next"] = "done"
    '''
    assert t.count(old)==1; p.write_text(t.replace(old,new))
    p=Path("plugins/factory/README.md"); t=p.read_text()
    old="| `done` | `build`, then `test` | nothing: the run hands the change back | terminal |\n"
    new=("| `handback` | `build` | `factory.py stage <NNN> test`, the supervisor's next step: the decision is in | the supervisor's next step |\n"
         "| `done` | `test` | nothing: the run has handed the change back | terminal |\n")
    assert t.count(old)==1; p.write_text(t.replace(old,new))
    EOF
    sed -n 750,758p plugins/factory/README.md
    uv run --group dev pytest tests/test_factory_loop.py::test_a_decision_at_stage_build_is_handed_back_before_done tests/test_factory_park.py::test_every_step_has_a_row_and_a_bound -q 2>&1 | tail -3
Exit: 0
Output:
    ## Mechanism

    `scripts/factory.py` does what isn't left to a model: which change a session is in and whether its
    stage allows the step, where `HEAD` was, what verdict each review holds, the arbiter's
    answers, the ledger, the depth the diff calls for, and which step the loop takes next (`build`,
    `gate`, `fix`, `review`, `arbitrate`, `rework`, `decide`, `upgrade`, `spec`, `approve`, `parked`,
    `done` or `stop`, each a row of *The loop's states*); a busy host's park, waited out (`park --wait`)
    or cleared past its deadline (`park --clear`); a Tier 1 change upgraded to Tier 2 on your answer (`upgrade`, through `sdlc`'s own
    `upgrade`); the gate itself, the base branch's check run on each build and recorded attempt by
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 15.10s

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/README.md"); t=p.read_text()
    old="| `handback` | `build` | `factory.py stage <NNN> test`, the supervisor's next step: the decision is in | the supervisor's next step |\n"
    new="| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in | the next step taken: the loop names it until it runs |\n"
    assert t.count(old)==1; t=t.replace(old,new)
    old="`gate`, `fix`, `review`, `arbitrate`, `rework`, `decide`, `upgrade`, `spec`, `approve`, `parked`,\n`done` or `stop`,"
    new="`gate`, `fix`, `review`, `arbitrate`, `rework`, `decide`, `upgrade`, `spec`, `approve`, `parked`,\n`handback`, `done` or `stop`,"
    assert t.count(old)==1; t=t.replace(old,new)
    p.write_text(t)
    EOF
    grep -n "move\`" plugins/factory/README.md | sed -n 1,3p
Exit: 0
Output:
    265:  If your answer starts `move R<n> to Verification`, `verdicts` names `move`, and `factory.py move`
    281:  the train loop ever runs one. A Tier 2's first-round `move`/`keep` question still comes first.
    353:| `move` | `build` | `factory.py move`, run on your `move R<n> to Verification` answer | you |

### Call 24

Command:
    grep -n "^def test.*build\|BY_ID\[\"sdlc-factory:build\"\]" tests/test_skills.py | head -20; grep -n "^BY_ID\|^FACTORY\|^import\|^from" tests/test_skills.py | head
Exit: 0
Output:
    1719:    build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
    1749:def test_no_agent_but_the_builder_runs_checks() -> None:
    1921:def test_the_build_session_brings_the_persons_decisions_to_them() -> None:
    1925:    build = frontmatter.load(BY_ID["sdlc-factory:build"])
    2296:    build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
    2306:def test_build_names_every_ui_key_start_gives() -> None:
    2309:    build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
    2315:def test_build_brings_the_change_up_to_date_before_its_spec_writer() -> None:
    2318:    build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
    2329:def test_the_build_skill_handles_every_step_verdicts_names() -> None:
    8:from __future__ import annotations
    10:import importlib.util
    11:import json
    12:import re
    13:import subprocess
    14:from pathlib import Path
    16:import frontmatter
    17:import pytest
    20:FACTORY = ROOT / "plugins" / "factory"
    37:BY_ID = {_id(s): s for s in SKILLS}

### Call 25

Command:
    sed -n 2329,2360p tests/test_skills.py; uv run --group dev pytest tests/test_skills.py::test_the_build_skill_handles_every_step_verdicts_names -q 2>&1 | tail -6
Exit: 0
Output:
            ROOT / "skills" / "intent" / "batch.md",
            ROOT / "skills" / "spec" / "SKILL.md",
            FACTORY / "skills" / "land" / "SKILL.md",
            FACTORY / "README.md",
            FACTORY / "agents" / "spec-writer.md",
            FACTORY / "prompts" / "spec.md",
        ]
        missing = [
            p.relative_to(ROOT).as_posix()
            for p in places
            if "Nits taken in:" not in p.read_text(encoding="utf-8")
        ]
        assert not missing, missing

    E         Use -v to get more diff

    tests/test_skills.py:2339: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_build_skill_handles_every_step_verdicts_names
    1 failed in 0.24s

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_skills.py"); t=p.read_text()
    old='''    missing = sorted(s for s in steps if f"- **`{s}`**" not in skill)
        assert missing == [], f"steps verdicts names with no bullet in the build skill: {missing}"
    '''
    new='''    missing = sorted(s for s in steps if f"- **`{s}`**" not in skill)
        assert missing == [], f"steps verdicts names with no bullet in the build skill: {missing}"
        # 272: the hand-back is a step the loop names, its one command the move to `stage: test`.
        handback = skill.split("- **`handback`**", 1)[1].split("- **`", 1)[0]
        assert "scripts/factory.py stage <NNN> test" in handback, handback
        assert "3. **Hand it back.**" not in skill, "the hand-back is the loop's step, not a line"
    '''
    assert t.count(old)==1; t=t.replace(old,new)
    old='''split("3. **Hand it back.**")[0]'''
    new='''split("## Step 4")[0]'''
    assert t.count(old)==1; t=t.replace(old,new)
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    sed -n 40,60p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    reviews or edits code: every agent runs as a session of its own in the change's worktree, started
    by `factory.py agent` with `run_in_background`, which files the agent's reply in the change's
    folder. So the supervisor never waits on an agent. It replies to the person in the turn they
    asked (`070: spec-writer started`), takes their next request, a second change included, and picks
    each change up again when its agent's command exits. Every message and every question it puts to
    the person names the change it is about.

    **It ends before anything is committed.** Each change stays uncommitted in its worktree at
    `stage: test`, with every review and the decision in its folder, and the supervisor says it is
    ready to ship. The person ships it with `/sdlc:ship`, from that worktree, in the order they
    choose; the supervisor never does. No agent commits, pushes or merges, and a change stops if its
    `HEAD` moves.

    **Decisions that are the person's go through the supervisor.** When an agent reaches a call that
    is the person's (a trade-off the spec leaves open, a policy, scope), it raises a `- DECISION:`
    line instead of guessing, and `factory.py decisions` gathers every one into the change's ledger,
    `.sdlc/work/NNN-slug/decisions.md`. A **blocking** one pauses that change alone: the supervisor
    asks the person, writes the answer into the ledger, and the builder carries on with it. A
    **default** one lets the run go on with the agent's stated default, recorded as assumed, with
    the alternatives the agent weighed under its line. The approver weighs each open default: one the

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/skills/build/SKILL.md"); t=p.read_text()
    old='''   - **`done`**: the decision is in and readable. Go to step 3.
    '''
    new='''   - **`handback`**: the decision is in and readable, and the change is still at `stage: build`.
         Hand it back, then ask the script again (step 2), which names `done` once the move is made:

         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
         ```

         A refusal is a stop for the change, reported; it stays at `stage: build`.
       - **`done`**: the change is handed back, at `stage: test`. Go to Step 4.
    '''
    assert t.count(old)==1; t=t.replace(old,new)
    old='''     cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.
    3. **Hand it back.**

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
       ```

    '''
    new='''     cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.

    '''
    assert t.count(old)==1; t=t.replace(old,new)
    p.write_text(t)
    EOF
    uv run --group dev pytest tests/test_skills.py -q -k "build or verdicts or evidence or allowed or bash or rule" 2>&1 | tail -4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 74%]
    .........................                                                [100%]
    97 passed, 408 deselected in 0.31s

### Call 29

Command:
    uv run --group dev pytest tests/test_skills.py -q 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 99%]
    .                                                                        [100%]
    505 passed in 1.06s

### Call 30

Command:
    grep -n "def test.*finish\|def test.*done\|def test.*ready\|\"finish\"" tests/test_autopilot.py | head -20; grep -n '"finish"' plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    417:def test_candidates_are_the_ready_group_within_bounds() -> None:
    1041:def test_landing_waits_for_a_nearly_ready_change() -> None:
    104:    "finish": (("stage", "{num}", "test"),),
    821:    results = out["results"] + run_all(main, commands("finish", num=num), tree)

### Call 31

Command:
    grep -n "step_change\|def _reading\|\"next\": \"done\"\|run_step" tests/test_autopilot.py | head -30; sed -n 1000,1040p tests/test_autopilot.py
Exit: 0
Output:
        _begin(root, capsys)
        _loop(root, capsys)
        assert all(_named(a) for _, a in steps.log), [a for _, a in steps.log if not _named(a)]
        roles = [a[-1] for _, a in steps.ran("agent") if "--role" in a]
        assert roles == ["code", "test", "builder"]
        snaps = [a for _, a in steps.ran("snapshot")]
        assert snaps and all(a[-1] == "1" for a in snaps), snaps
        assert (
            ap.read_state(root)["changes"][next(iter(ap.read_state(root)["changes"]))]["place"]
            == "landed"
        )


    def _landing_state(near_for: float | None, ready: int = 1, wait: int = 30) -> dict:
        changes = {f"00{i}-r": {"place": "ready"} for i in range(1, ready + 1)}
        if near_for is not None:
            since = ap._stamp(ap._now() - __import__("datetime").timedelta(seconds=near_for))
            changes["009-b"] = {"place": "building", "reading": {"next": "approve"},
                                "near_since": since}  # fmt: skip
        return {"changes": changes, "config": {**ap.CONFIG, "wait": wait}}

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_autopilot.py"); t=p.read_text()
    anchor='''def _landing_state(near_for: float | None, ready: int = 1, wait: int = 30) -> dict:'''
    new='''def test_a_handback_is_finished_as_done_is(tmp_path, capsys, monkeypatch) -> None:
        """272: `handback`, a decision in at `stage: build`, is taken as `done` is: `finish()` holds or
        answers, then sets `stage: test`, and the change lands."""
        root = _repo(tmp_path)
        readings = {"keep-drafts": ["build", "gate", {"next": "review", "missing": ["code"]},
                                    "approve", "handback"]}  # fmt: skip
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []], readings)
        _begin(root, capsys)
        _loop(root, capsys)
        assert any(a[:1] == ["stage"] and a[-1] == "test" for _, a in steps.ran("stage")), steps.log
        state = ap.read_state(root)
        assert [c["place"] for c in state["changes"].values()] == ["landed"], state["changes"]


    ''' + anchor
    assert t.count(anchor)==1; p.write_text(t.replace(anchor,new))
    EOF
    grep -n "def ran" -A6 tests/test_autopilot.py; uv run --group dev pytest tests/test_autopilot.py::test_a_handback_is_finished_as_done_is -q 2>&1 | grep -v "^warning" | tail -8
Exit: 0
Output:
    744:    def ran(self, *head: str) -> list[tuple[str, list[str]]]:
    745-        return [(c, a) for c, a in self.log if a[: len(head)] == list(head)]
    746-
    747-
    748-BRIEF_SEED_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2}-\d+) \[", re.M)
    749-
    750-
    E       AssertionError: [('main', ['agent', '--task', 'wave']), ('main', ['agent', '--task', 'intent', '--seed', '2026-11-21-1']), ('001-keep-...01-keep-drafts', ['decisions', '001']), ('001-keep-drafts', ['verdicts', '001', '--head', 'daf7
    E       assert False
    E        +  where False = any(<generator object test_a_handback_is_finished_as_done_is.<locals>.<genexpr> at 0x107cfe420>)

    tests/test_autopilot.py:1041: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_a_handback_is_finished_as_done_is - Asse...
    1 failed in 1.12s

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/autopilot.py"); t=p.read_text()
    old='''    if nxt == "done":
            return {**out, **finish(main, name, mine, tree, num)}'''
    new='''    if nxt in ("handback", "done"):
            return {**out, **finish(main, name, mine, tree, num)}'''
    assert t.count(old)==1; t=t.replace(old,new)
    old='''if reading.get("next") not in ("decide", "done", "parked") and key == mine.get("last"):'''
    new='''if reading.get("next") not in ("decide", "handback", "done", "parked") and key == mine.get(
                "last"
            ):'''
    assert t.count(old)==1; t=t.replace(old,new)
    p.write_text(t)
    EOF
    sed -n 735,742p plugins/factory/scripts/autopilot.py
    uv run --group dev ruff format plugins/factory/scripts/autopilot.py && uv run --group dev pytest tests/test_autopilot.py::test_a_handback_is_finished_as_done_is -q 2>&1 | tail -2
Exit: 0
Output:
    def build_step(main: Path, name: str, mine: dict, tree: Path, num: str) -> dict:
        """A building change's step (R14): `decisions` and `verdicts`, then the commands its `next`
        names in `AUTOPILOT_STEPS`; a `decide` answered as autopilot (R17), a `done` finished at
        `stage: test` (or held, R19), and `stop`, `upgrade`, `spec` or `move` held (R18; 241 R15)."""
        read = run_all(main, commands("read", num=num, head=mine["head"]), tree)
        reading = (read[-1]["out"] or {}) if len(read) == 2 else {}
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file left unchanged
    .                                                                        [100%]
    1 passed in 0.72s
    [This command modified 1 file you've previously read: plugins/factory/scripts/autopilot.py. Call Read before editing.]

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/autopilot.py"); t=p.read_text()
    old="names in `AUTOPILOT_STEPS`; a `decide` answered as autopilot (R17), a `done` finished at\n    `stage: test`"
    new="names in `AUTOPILOT_STEPS`; a `decide` answered as autopilot (R17), a `handback` or `done`\n    finished at `stage: test`"
    assert t.count(old)==1; p.write_text(t.replace(old,new))
    EOF
    grep -n "handback" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    739:    names in `AUTOPILOT_STEPS`; a `decide` answered as autopilot (R17), a `handback` or `done`
    765:    if nxt in ("handback", "done"):
    1411:        if reading.get("next") not in ("decide", "handback", "done", "parked") and key == mine.get(

### Call 35

Command:
    sed -n 870,900p tests/test_board.py; grep -n "def _step_record\|STEP: \|def _write_step\|runs/step.md\|\"step.md\"" tests/test_board.py | head
Exit: 0
Output:
        folder = _run_at(repo, "review")
        _write(folder / "decision.md", "DECISION: ESCALATE\n\nAsk them.\n")
        intent = folder / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("stage: build", "stage: test"),
                          encoding="utf-8", newline="\n")  # fmt: skip
        assert _states(_cards(repo)["016-draft-tags"]) == ["done"] * 6
        stopped = _run_at(repo, "stop", None, name="017-draft-stop")
        _write(stopped / factory.STOPPED, factory.stop_text("017-draft-stop", "rerun", ["it broke"]))
        assert _cards(repo)["017-draft-stop"]["progress"] is None
        assert _cards(repo)["003-draft-export"]["progress"]["steps"][-1]["state"] == "done", "READY"


    878:    head = "STEP: approve\nROUND: 1\nLIMIT: 3\nREVIEWERS: code\nSINCE: 2026-11-17T10:00:00Z\n"
    941:    assert any("runs/step.md" in p for p in card["problems"]), card["problems"]
    992:    _write(path, "STEP: mend\nROLE: code\n")
    1351:    ("stopped", {"stopped": {"next": "read runs/step.md, then rerun the build"}},
    1352:     "read runs/step.md, then rerun the build"),
    3265:    """195: a factory change at `plan` whose spec-writer runs (an upgraded run's `STEP: spec`, or
    3271:        "096-spec-step": {"runs/step.md": "STEP: spec\nROUND: 2\nAFTER: upgrade\n"},
    3360:    """187 R14, R17: a `STEP: verify` written before the rename sits at the build track's

### Call 36

Command:
    grep -n "def _run_at" -A25 tests/test_board.py; grep -n "def _states" -A4 tests/test_board.py
Exit: 0
Output:
    791-    folder = _change(root, name, tier, "build", "Draft tags")
    792-    _write(folder / "runs" / "builder.sessions", "s-1\n")
    793-    if step is not None:
    794-        out = {"next": step, "round": rnd, "limit": 3, "reviewers": FULL}
    795-        _write(folder / factory.STEP, factory.step_text(out, since, after))
    796-    return folder
    797-
    798-
    799-def _states(card: dict) -> list[str]:
    800-    return [s["state"] for s in card["progress"]["steps"]]
    801-
    802-
    803-TRACKS = {
    804-    "build": ["current", "todo", "todo", "todo", "todo", "todo"],
    805-    "gate": ["done", "current", "todo", "todo", "todo", "todo"],
    799:def _states(card: dict) -> list[str]:
    800-    return [s["state"] for s in card["progress"]["steps"]]
    801-
    802-
    803-TRACKS = {

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_board.py"); t=p.read_text()
    anchor='''@pytest.mark.portable
    def test_a_decision_or_a_stop_overrides_the_record(repo) -> None:'''
    new='''@pytest.mark.portable
    def test_a_handback_step_fills_the_track(repo) -> None:
        """272: a reading that named `handback` (the decision in, the change still at `stage: build`)
        is every step done, as `done` is: only the move to `stage: test` is owed."""
        folder = _run_at(repo, "handback", None)
        _write(folder / "decision.md", "DECISION: READY\\n\\nAll pass.\\n")
        assert _states(_cards(repo)["016-draft-tags"]) == ["done"] * 6


    ''' + anchor
    assert t.count(anchor)==1; p.write_text(t.replace(anchor,new))
    EOF
    uv run --group dev pytest tests/test_board.py::test_a_handback_step_fills_the_track -q 2>&1 | grep -v ^warning | tail -6
Exit: 0
Output:
    E       TypeError: 'NoneType' object is not subscriptable

    tests/test_board.py:800: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_handback_step_fills_the_track - TypeError:...
    1 failed in 2.20s

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/board.py"); t=p.read_text()
    old='''    if step == "done":
            at = len(TRACK)
        if at is None:'''
    new='''    if step in ("handback", "done"):
            at = len(TRACK)
        if at is None:'''
    assert t.count(old)==1; t=t.replace(old,new)
    old="# A pause (`factory_records.PAUSES`, `factory.py`'s) keeps the position it paused at; `done` is\n# past them all."
    new="# A pause (`factory_records.PAUSES`, `factory.py`'s) keeps the position it paused at; `done`, and\n# `handback`, the decision in and only the move to `stage: test` owed, are past them all."
    assert t.count(old)==1; t=t.replace(old,new)
    p.write_text(t)
    EOF
    uv run --group dev pytest tests/test_board.py::test_a_handback_step_fills_the_track -q 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.64s

### Call 39

Command:
    grep -rn "\`parked\`.*\`done\`\|\`done\` or \`stop\`\|names \`done\`\|says \`done\`\|next: done" --include=*.md . | grep -v "^./.sdlc/work/\|^./.claude" | head
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md

### Call 40

Command:
    git grep -n -E '`done` or `stop`|names `done`|says `done`|next: done|`approve`, `done`' -- ':!.sdlc/work' | head
Exit: 0
Output:
    plugins/factory/README.md:756:`handback`, `done` or `stop`, each a row of *The loop's states*); a busy host's park, waited out (`park --wait`)
    plugins/factory/skills/build/SKILL.md:494:     Hand it back, then ask the script again (step 2), which names `done` once the move is made:

### Call 41

Command:
    git grep -n -E 'stage <NNN> test|step 3|Step 3' -- plugins/factory docs README.md | grep -v "^plugins/factory/skills/build/SKILL.md:2[0-9][0-9]:" | head -20
Exit: 0
Output:
    plugins/factory/README.md:357:| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in | the next step taken: the loop names it until it runs |
    plugins/factory/skills/autopilot/SKILL.md:134:## Step 3 — Begin, and start the loop
    plugins/factory/skills/build/SKILL.md:135:(see `upgrade` in Step 3) is named by `start`'s `upgraded`, its `round` (P, the upgraded run's first),
    plugins/factory/skills/build/SKILL.md:445:     `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the moves still owed
    plugins/factory/skills/build/SKILL.md:497:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
    plugins/factory/skills/build/SKILL.md:547:what the run cost: the `cost` that `stage <NNN> test` printed, its `usd` total and the split
    plugins/factory/skills/decide/SKILL.md:121:## Step 3 — Record the answers, and say what's next
    plugins/factory/skills/eval/SKILL.md:68:## Step 3 — Run it
    plugins/factory/skills/land/SKILL.md:60:changes, skip Steps 1 and 2 (its batch was approved when it began), and resume it (Step 3,
    plugins/factory/skills/land/SKILL.md:117:asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
    plugins/factory/skills/land/SKILL.md:155:is not a second approval, and nothing is written until Step 3. Then Step 3, with `--by person`.
    plugins/factory/skills/land/SKILL.md:157:## Step 3 — The train, unattended
    plugins/factory/skills/review/SKILL.md:60:## Step 3 — Run it
    plugins/factory/skills/spec/SKILL.md:118:## Step 3 — Write it

### Call 42

Command:
    sed -n 3505,3550p plugins/factory/scripts/factory.py
Exit: 0
Output:
                text = stop_text(
                    folder.name, out["way"], out["problems"], out["stuck"], out["untestable"],
                    out["parked"],
                )  # fmt: skip
                path.write_text(text, encoding="utf-8", newline="\n")
            else:
                path.unlink(missing_ok=True)
            _record_step(folder, out)
        return emit(out)


    @command(
        "verdicts",
        "the review rounds, the decision, the next step",
        arg("id"),
        arg("--head", help="HEAD as `start` printed it; a move is a stop"),
        arg(
            "--record", action="store_true", help=f"write a stop to {STOPPED.as_posix()}, or remove it"
        ),
    )

### Call 43

Command:
    git grep -n -E '"done"' -- scripts/factory_records.py scripts/metrics.py scripts/indicators.py scripts/sdlc.py plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py | grep -iv "report\[\|\"done\": \|marked\|\.get(\"done\")" | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5406:    "upgrade", "spec", "parked", "handback", "done", "stop",
    plugins/factory/scripts/landing.py:2000:        fix["done"] = True
    plugins/factory/scripts/landing.py:2333:        write_train(main, None if step == "done" else state)
    plugins/factory/scripts/landing.py:2349:        return done("done")
    plugins/factory/scripts/landing.py:2733:    "arbitrate", "mend", "fix", "close", "stop", "done",
    plugins/factory/scripts/landing.py:3003:        if nxt == "done":

### Call 44

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_factory_park.py tests/test_skills.py tests/test_autopilot.py tests/test_board.py tests/test_factory_decisions.py tests/test_factory_agent.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 89%]
    ........................................................................ [ 94%]
    ........................................................................ [100%]
    1339 passed, 29 skipped in 199.05s (0:03:19)

### Call 45

Command:
    uv run --group dev ruff check plugins/factory/scripts/run_state.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py scripts/board.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_board.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/run_state.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py scripts/board.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_board.py tests/test_skills.py
Exit: 1
Output:
    738 |     """A building change's step (R14): `decisions` and `verdicts`, then the commands its `next`
    739 |     names in `AUTOPILOT_STEPS`; a `decide` answered as autopilot (R17), a `handback` or `done`
    740 |     finished at `stage: test` (or held, R19), and `stop`, `upgrade`, `spec` or `move` held (R18; 241 R15)."""
        |                                                                                                     ^^^^^^^^^
    741 |     read = run_all(main, commands("read", num=num, head=mine["head"]), tree)
    742 |     reading = (read[-1]["out"] or {}) if len(read) == 2 else {}
        |

    E501 Line too long (153 > 100)
      --> scripts/board.py:75:101
       |
    73 | … name now, `factory_records.RENAMED`).
    74 | …he position it paused at; `done`, and
    75 | …est` owed, are past them all. An estimate never fills its bar past `CAP` while the step runs.
       |                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    76 | …approve")
    77 | …
       |

    Found 2 errors.

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/autopilot.py"); t=p.read_text()
    old="""    names in `AUTOPILOT_STEPS`; a `decide` answered as autopilot (R17), a `handback` or `done`
        finished at `stage: test` (or held, R19), and `stop`, `upgrade`, `spec` or `move` held (R18; 241 R15).\"\"\""""
    new="""    names in `AUTOPILOT_STEPS`; a `decide` answered as autopilot (R17), a `handback` or `done`
        finished at `stage: test` (or held, R19), and `stop`, `upgrade`, `spec` or `move` held (R18;
        241 R15).\"\"\""""
    assert t.count(old)==1; p.write_text(t.replace(old,new))
    p=Path("scripts/board.py"); t=p.read_text()
    old="""# `handback`, the decision in and only the move to `stage: test` owed, are past them all. An estimate never fills its bar past `CAP` while the step runs."""
    new="""# `handback`, the decision in and only the move to `stage: test` owed, are past them all. An
    # estimate never fills its bar past `CAP` while the step runs."""
    assert t.count(old)==1; p.write_text(t.replace(old,new))
    EOF
    uv run --group dev ruff check plugins/factory/scripts/run_state.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py scripts/board.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_board.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/run_state.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py scripts/board.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_board.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    8 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/autopilot.py. Call Read before editing.]

### Call 47

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 272 2>&1 | tail -15
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: b0vptyf66). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-272-handback-step-verdicts-names

### Call 48

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-272-handback-step-verdicts-names/018511a8-d13e-4119-943a-63fe1d8a24bf/tasks/b0vptyf66.output; for i in $(seq 55); do test -s $f && break; sleep 10; done; cat $f
Exit: 0
Output:
    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/272-handback-step-verdicts-names/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

    [exited with code 0]

### Call 49

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_decision_at_stage_build_is_handed_back_before_done tests/test_factory_park.py::test_every_step_has_a_row_and_a_bound tests/test_skills.py::test_the_build_skill_handles_every_step_verdicts_names tests/test_skills.py::test_the_builder_leaves_the_whole_suite_to_the_gate tests/test_autopilot.py::test_a_handback_is_finished_as_done_is tests/test_autopilot.py::test_build_step_runs_only_the_named_commands tests/test_board.py::test_a_handback_step_fills_the_track tests/test_board.py::test_a_decision_or_a_stop_overrides_the_record
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed in 38.99s

### Call 50

Command:
    uv run --group dev ruff check plugins/factory/scripts/run_state.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py scripts/board.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_board.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 51

Command:
    git status --short && git diff --stat && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_loop.py
     M tests/test_skills.py
    ?? .sdlc/work/272-handback-step-verdicts-names/
     plugins/factory/README.md             |  5 +++--
     plugins/factory/scripts/autopilot.py  | 11 +++++++----
     plugins/factory/scripts/factory.py    |  2 +-
     plugins/factory/scripts/run_state.py  |  4 ++++
     plugins/factory/skills/build/SKILL.md | 15 +++++++++------
     scripts/board.py                      |  7 ++++---
     tests/test_autopilot.py               | 14 ++++++++++++++
     tests/test_board.py                   |  9 +++++++++
     tests/test_factory_loop.py            | 14 ++++++++++++++
     tests/test_skills.py                  |  6 +++++-
     10 files changed, 70 insertions(+), 17 deletions(-)
    6d1ba9f File 2026-12-04-50

