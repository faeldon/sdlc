# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 31880fa5-c992-45f9-a2b6-8eb56e3ccd82
Task: build

### Call 1

Command:
    ls .sdlc/work/652-checks-written-to-run-unattended/ && cat .sdlc/work/652-checks-written-to-run-unattended/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `uv run --quiet --script scripts/sdlc.py accept <NNN>` on this change should pass every section of its own `checks.md`. Those sections are written in R1's shapes, so this change's own precheck passes them unattended.
    - **The person's check.** On the next factory build of a change with acceptance checks, `precheck` should record `PASS` rather than `HELD`. `/sdlc-factory:land` should name no `accept` for that change before the commit, and the train's stac

    **Boundaries.**
    - **Always:**
      - Tell the builder each off-list check once.
      - Judge with `read_only_command()` exactly as the precheck does.
      - Fall back to today's behaviour (held, run by the person) when a record is missing, unvouched or unreadable.
      - Write this change's own checks in on-list shapes.
    - **Ask first:** any widening of `READ_ONLY_PROGRAMS`, `READ_ONLY_GIT` or `READ_ONLY_REFUSED`; any change to `autopilot.hold_causes()`; any change to what a gate attempt's digest covers.
    - **Never:**
      - Run a check outside `accept` or `precheck`.
      - Refuse or warn on a host's hand-written checks in core.
      - Stop a run for a check the builder was told about.
      - Touch `/sdlc:ship`'s prompt before it runs checks.

    ?? .sdlc/work/652-checks-written-to-run-unattended/
    c4b5465d File 2026-12-28-15, 2026-12-28-16, 2026-12-28-17, 2026-12-28-18
    417eb328 Close 646-check-runs-static-tests-first
    2a9a2b75 check.sh runs its static budget and shape tests first

### Call 2

Command:
    cat templates/checks.md && grep -n "tr -s\|Checks\|checks.md\|read-only list\|SDLC_BASE" plugins/factory/agents/builder.md | head -40 && wc -l plugins/factory/scripts/*.py && ls plugins/factory/prompts/ && cat plugins/factory/prompts/fix.md
Exit: 0
Output:
    mend.md
    orienting.md
    patch-review.md
    patch.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md
    # fix

    > The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    > `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
    > parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
    > note are never sent.

    ## main

    The gate failed on round ${round}: read ${rel}/build/round-${round}.gate.md, fix what it shows, then report.

### Call 3

Command:
    grep -n "def cmd_snapshot\|def check_warnings\|def _task_prompt\|PROMPT_PARTS\|def _vouch\b\|def _vouch(\|def vouched\|def _sdlc(\|def cmd_agent\|\"fix\"\|'fix'\|gate-fix\|def _restart_round\|restart" plugins/factory/scripts/factory.py | head -80
Exit: 0
Stages: 0 0
Output:
    3501:    """The person's words for restart `ident` (`R2`) in `decisions.md`, or None."""
    3510:def read_restarts(folder: Path) -> tuple[list[dict], list[str]]:
    3511:    """Every restart record, `build/round-<R>.restart.md`, oldest first, as its round, the archived
    3514:    archive that doesn't exist, or a `WORDS:` id no `(person, restart)` line holds."""
    3516:    suffix = ".restart.md"
    3532:        if words and read_restart_words(folder, words) is None:
    3534:                f"{where} names {words}, which no `- [x] {words} (person, restart): …` line in "
    3815:def restart_state(folder: Path) -> tuple[dict | None, str | None]:
    3817:    reading `start` reports and `restart` acts on. An ESCALATE in `decision.md` goes back as
    3819:    reviewed. With no `decision.md`, a restart record for a round not yet built, whose archive
    3820:    exists, is a restart cut short, to finish. A READY, a decision that won't read, or neither,
    3835:        restarts, _ = read_restarts(folder)
    3836:        last = restarts[-1] if restarts else None
    3844:    record = restart_path(folder, rnd).relative_to(folder).as_posix()
    3925:def restart_answered(ledger: list[dict]) -> bool:
    3927:    the person chose a restart, which no patch round stands in for."""
    4098:    history (a restart's, or an older decision's)."""
    4273:    Reconsider section as a blocking line, `restart` or `keep as built` (R9), never in `pending`:
    4375:    # Each look reason of the current decision, once for its round: a restart's new decision files
    4388:        # A reconsider section is a restart's choice (465 R9): a blocking line with two options.

### Call 4

Command:
    grep -n "^def cmd_snapshot\|^def check_warnings\|^def _task_prompt\|^PROMPT_PARTS\|^def _vouch\|^def vouched\|^def _sdlc\|^def cmd_agent\|^def loop_state\|^def task_prompt\|^def prompt_part\|^TASKS\b\|^TASK_STEP" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5556:def cmd_snapshot(root: Path, ident: str, n: int) -> int:
    plugins/factory/scripts/factory.py:5721:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    plugins/factory/scripts/factory.py:5786:def vouched(root: Path, folder: Path, path: Path) -> bool:
    plugins/factory/scripts/factory.py:5797:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    plugins/factory/scripts/factory.py:9398:TASKS = (
    plugins/factory/scripts/factory.py:9432:TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
    plugins/factory/scripts/factory.py:9450:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    plugins/factory/scripts/factory.py:9597:def prompt_part(name: str, key: str, /, **values: object) -> str:
    plugins/factory/scripts/factory.py:11306:def _task_prompt(
    plugins/factory/scripts/factory.py:11949:def cmd_agent(
    plugins/factory/scripts/factory.py:12748:def _sdlc(
    plugins/factory/scripts/factory.py:13118:def check_warnings(root: Path, folder: Path) -> list[str]:
    plugins/factory/scripts/run_state.py:215:def loop_state(

### Call 5

Command:
    sed -n 5540,5830p plugins/factory/scripts/factory.py
Exit: 0
Output:
                    return True
            except ValueError:
                continue
        return False


    def ever_vouched(root: Path, folder: Path, record: str) -> bool:
        """Whether the records ledger ever vouched for a version of `record` (its POSIX path from
        change `folder`): a script's line naming both, never a person's-write row (`from`), so a
        record the script never removes that is now gone was removed by someone else (421). False
        without a ledger; a line that won't parse is skipped."""
        where = _slot_dir(root)
        try:
            lines = (
                (where / run_records.RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
                if where
                else []
            )
        except (OSError, UnicodeDecodeError):
            return False

### Call 6

Command:
    sed -n 1,120p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        named = {i for i, _ in settles}
        found = []
        for d in ledger:
            if d["kind"] != "default" or not d["open"]:
                continue
            if d["id"] in escalated:
                found.append((d["id"], "it is ESCALATED, which READY can't carry"))
            elif d["id"] not in confirms and d["id"] in named:
                # `decisions` was skipped or refused the settle, so the ledger never ticked it.
                why = (
                    "it is `- SETTLED:` but still open, so READY carries it only on a `- CONFIRM:` line"
                )
                found.append((d["id"], why))
            elif d["id"] not in confirms:
                found.append((d["id"], "no `- CONFIRM:` line"))
            elif d["id"] in named:
                found.append((d["id"], "it is named twice in decision.md"))
            elif barred:
                found.append((d["id"], f"no CONFIRM here: {barred}"))
        return found

### Call 7

Command:
    sed -n 13100,13200p plugins/factory/scripts/factory.py && sed -n 12748,12800p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # What `fresh` says of a real conflict it aborted: the person's, since no agent runs before a
    # run's yes (`cmd_fresh()`).
    FRESH_FOR_THE_PERSON = (
        ": left as it was, for the person to resolve with /sdlc:ship from its worktree, or sdlc.py "
        "resolve"
    )


    def fresh_branch(root: Path, name: str, base: str | None) -> tuple[str, str | None, str | None]:
        """`fresh`'s move of change `name`'s branch onto `base` in its worktree `root`, whatever its
        stage: `sdlc.py base`, and `sdlc.py resolve` when `base` refuses on a conflict it can take on,
        a real conflict aborted (`resolve --abort`), no agent run. Its state (`current`,
        `fast-forwarded`, `rebased` or `resolved`), the undo, and why it didn't move, or None. A real
        conflict aborted cleanly is `conflict`, its words naming the files and nothing of who settles
        it: `cmd_fresh()` before a run leaves it for the person, and the landing train's begin keeps a
        far-behind change for its first stack, where the landing agent resolves it (415, 580). Every
        other refusal, an abort that failed included (the worktree left mid-rebase), is `refused`."""
        _, based, said = _sdlc(["base", name], root)

### Call 8

Command:
    grep -n "def read_only_command\|def cmd_precheck\|READ_ONLY_PROGRAMS\|READ_ONLY_REFUSED\|def checks_clearance" plugins/factory/scripts/landing.py | head && sed -n "$(grep -n 'def read_only_command' plugins/factory/scripts/landing.py | cut -d: -f1),+60p" plugins/factory/scripts/landing.py
Exit: 0
Output:
                if program in GREPS and (
                    (prefix and any(long.startswith(name) for long in GREP_FOLLOWS_LONG))
                    or (short and follows & set(word[1:]))
                    or (word.startswith("-") and GREP_FOLLOWS_ACTION in word)
                    or word == GREP_FOLLOWS_ACTION
                ):
                    return f"`{word}` makes grep follow symlinks, which can lead out of the checkout"
                if program in GREPS and (name in GREP_REFUSED_LONG or word.startswith("---")):
                    return (
                        f"`{word}` makes grep (ugrep) run a program, write a file, or read options "
                        f"or file names from one"
                    )
                values = [word]
                if word.startswith("-"):
                    values = [word.partition("=")[2]] if "=" in word else []
                    if not values and not word.startswith("--") and len(word) > 2:
                        values = [word[2:]]
                for value in values:
                    if value and (why := _path_refusal(value, checkout)):
                        return why

### Call 9

Command:
    sed -n 2240,2290p plugins/factory/scripts/landing.py && sed -n 2536,2640p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def _unreviewed_at_test(root: Path, folder: Path, cfg: dict) -> list[str] | None:
        """`land_unreviewed()` for a change at `stage: test`, before any landing rebase can move a
        file, or one `sdlc.py ship` stamped `shipped` before its commit failed (277): with no commit
        made, no rebase has moved anything either, so a rerun reads what the first attempt read.
        For one already landed, its commit made, only what its patch rounds since changed unreviewed
        (`patch_unreviewed()`, 519), never the snapshot, which a rebase may have left behind."""
        stage = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get(
            "stage"
        )
        if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
            return land_unreviewed(root, folder, cfg)
        return patch_unreviewed(root, folder)


    def land_message(
        root: Path,
        folder: Path,
        by: str,
        refs: bool,

### Call 10

Command:
    grep -n "def _checks_now" -A25 plugins/factory/scripts/landing.py && grep -n "def cmd_checks" -A40 scripts/sdlc.py
Exit: 0
Output:
    4534-    """A change's acceptance checks, each with its limit, for `checks` and `preflight`."""
    4535-    return {"change": path.name, **_limited(root, path)}
    4536-
    4537-
    4538-def _findings_report(path: Path) -> dict:
    4539-    """A change's review findings, for `findings` and `preflight`: the entries, the ones still
    4540-    `open`, the count by rank of ship's own (`ship_findings()`), how many the factory's agents
    4541-    left (`agents`), and the `Sdlc-Findings` line ship's commit carries."""
    4542-    found = findings_entries(path)
    4543-    entries = found["entries"]
    4544-    own = ship_findings(entries)
    4545-    counts = {r: sum(e["rank"] == r for e in own) for r in FINDING_RANKS.values()}
    4546-    return {"change": path.name, **found, "counts": counts, "agents": len(entries) - len(own),
    4547-            "trailer": findings_trailer(entries)}  # fmt: skip
    4548-
    4549-
    4550-# A ship run by hand, step by step (245): `/sdlc:ship` passes `--shipping` to each script step it
    4551-# runs, which writes the change's marker in the git common dir (`SHIP_MARKER`), state like the CI
    4552-# cache, never in a tree, one file per change, so two ships never race on one. Its `step` is one
    4553-# of `SHIP_STEPS`, in ship's order; `ship` removes it once it stamps the folder, and one an

### Call 11

Command:
    sed -n 215,520p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        fresh = {(restart or {}).get("round"), (upgrade or {}).get("round")}
        out["docs_round"] = out["next"] == "rework" and due
        if docs:
            fresh.add(docs["round"])
        if out["next"] == "rework" and not out["docs_round"]:
            out["handed"] = [{"role": a, "text": b} for a, b in cheap_nits(last)]
        elif out["next"] == "review" and prev and prev["complete"] and rnd not in fresh:
            kept_before = (prev["verified"] or {}).get("kept")
            out["handed"] = [{"role": a, "text": b} for a, b in cheap_nits(prev)] if kept_before else []
        return out, None


    def _docs_at(docs: dict | None, n: int | None) -> dict | None:
        """The docs round's reading (`factory.docs_round()`) when round `n` is it, else None."""
        return docs if docs and docs["built"] and docs["round"] == n else None


    def _reanswered(root: Path, folder: Path, ledger: list[dict], built: int) -> list[dict]:
        """Each decided line the builder raised again in round `built`'s report (273 R6), as
        `{"id", "answer"}`, once each: none a vouched directed record of the round already names, so

### Call 12

Command:
    grep -n "def directed_ids" -A40 plugins/factory/scripts/factory.py && sed -n 9440,9480p plugins/factory/scripts/factory.py && sed -n 9590,9625p plugins/factory/scripts/factory.py
Exit: 0
Output:
            raise ValueError(parts)
        if values.keys() != PROMPT_PARTS[name][key]:
            raise ValueError(f"prompts/{name}.md, part {key}: filled with {sorted(values)}")
        return Template(parts[key]).substitute({k: str(v) for k, v in values.items()})


    def read_revision(folder: Path, ident: str) -> str | None:
        """The person's words for revision `ident` (`R1`) in `decisions.md`, or None."""
        path = folder / "decisions.md"
        for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
            m = run_records.REVISION_RE.match(line)
            if m and m.group(1) == ident:
                return m.group(2)
        return None


    # The person's direction for a running build (273 R1), written to `decisions.md` by the build
    # skill from their own words, in the `R` id space `revise`, `restart` and `fix` share: never a
    # ledger entry (`LEDGER_RE` reads `D` lines alone), and never on a command line.
    DIRECTION_RE = re.compile(r"^- \[x\] (R\d+) \(person, direction\): (.+?)\s*$")

### Call 13

Command:
    sed -n 11306,11330p plugins/factory/scripts/factory.py && grep -n '"fix"' plugins/factory/scripts/factory.py | head -40
Exit: 0
Stages: 0 0
Output:
        if task in PATCH_TASKS:
            return patch_round._patch_task(root, folder, task, role)
        if task == REASK:
            return _reask_prompt(root, folder, state, role, head, rel)
        # The design notes in the change's checkout (486 R4): a draft and a revision end with them,
        # never a recheck.
    8205:        and reading.get("next") in ("review", "arbitrate", "gate", "fix")
    9208:PATCH_STEPS = ("build", "gate", "check", "fix", "review", "arbitrate", "mend", "done", "stop")
    9211:PATCH_TASK_STEP = {"patch": "build", "patch-fix": "fix", "patch-review": "review",
    9381:    "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
    9399:    "spec", "build", "fix", "review", "arbitrate", "rework", "decided", "direct", "mend", "approve",
    9406:    "spec": "spec-writer", "build": "builder", "fix": "builder", "arbitrate": "arbiter",
    9415:    "spec": "spec", "approve": "build", "rework": "rework", "fix": "gate-fix", "mend": "mend",
    9432:TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
    9436:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "patch", "patch-fix")
    9463:        "fix": {"main": "round rel"},
    9495:                  "direction": "id words", "fix": "round rel", "train": "round rel",
    9514:    **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
    11388:    if task == "fix":
    11391:            prompt_part("fix", "main", round=rnd, rel=rel),

### Call 14

Command:
    sed -n 11370,11420p plugins/factory/scripts/factory.py && sed -n 8195,8215p plugins/factory/scripts/factory.py
Exit: 0
Output:
        return "".join(lines), [k for k in wanted if k not in seen]


    def nearly_ready(reading: dict) -> bool:
        """A building change nearly ready (614 R16), from a `verdicts` reading or `runs/step.md` as
        `{next, round, limit}`: at `approve`, or reviewed in its last round. Autopilot's
        `landing_due()` and the handback's `landing_facts()` both judge by it."""
        return reading.get("next") == "approve" or (
            reading.get("round") is not None and reading.get("round") == reading.get("limit")
            and reading.get("next") in ("review", "arbitrate", "gate", "fix")
        )  # fmt: skip


    def landing_facts(root: Path, folder: Path) -> dict:
        """What *Landing now, or waiting* weighs, at change `folder`'s handback (614 R13), read-only
        and deciding nothing: `others`, each other change in an open worktree that is ready
        (`parking.ready()`) or nearly ready (at `stage: build`, its `runs/step.md` meeting
        `nearly_ready()`), with its `step`, `round`, `limit` and the paths it `shares` with this one;
        `gate_seconds`, the landing gate's measured time (`measured_seconds()`), None with too few
        runs; and `machine`, its `load` and `stalled` (`cpu_reading()`, None with no reading) and the

### Call 15

Command:
    sed -n 11949,12010p plugins/factory/scripts/factory.py && grep -n "record_directed(\|record_panel(\|def _file_report\|append_report\|appended" plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
            named = "verdicts" if task == REASK else "land-verdicts"
    2013:def record_directed(root: Path, folder: Path, n: int, ids: list[str]) -> bool:
    4604:    `agent --task decided` is appended there."""
    4643:    directed record names it (`record_directed()`), or a vouched answered record
    5768:def record_panel(root: Path, folder: Path, report: Path) -> None:
    6148:    already holds that value. Raises OSError when the ledger can't be appended to."""
    6158:    OSError when the ledger can't be appended to."""
    6180:    ledger can't be appended to."""
    6514:    Fable (454 R11): `FABLE: <round>` appended to `runs/fable.md`, vouched, the round `start`'s
    6552:    appended to `runs/stopped-by-person.md`, vouched, run after the build question's yes on a
    12325:        record_panel(root, folder, target)
    12336:    if m and record_directed(root, folder, int(m.group(1)), sent):
    15385:        where = f"Notes: {rel}, appended to"
    15389:        question = f"End the spike on {seed} with nothing appended, and remove its checkout?"
    15395:        (section or "(no findings: nothing is appended)\n").rstrip("\n"), "", where,
    15429:    none; only appended to, so the bytes there before are a prefix of the file after. Whether it
    15430:    was appended: a rerun finds the section already held (`run_records.joined_notes()`)."""
    15514:    (`_spike_answer()`), the section appended (`_spike_append()`), the row (`_spike_row()`), the
    15517:    out: dict = {"seed": seed, "answer": None, "appended": False, "row": None, "why": None,
    15544:        out["appended"] = True

### Call 16

Command:
    sed -n 12260,12360p plugins/factory/scripts/factory.py
Exit: 0
Output:
            out["evidence"] = evidence._record_evidence(root, folder, target, session, task, calls)
        # Whether a reviewer's session could run its commands, from its own stream: its line in
        # `runs/unrun` dropped, and added only when this run's session couldn't (419 R7).
        if role in run_records.REVIEWERS and task in (*reviewing, "mend", "land-mend"):
            why = unrun_reply(calls, reply)
            _note_unrun(root, folder, target, why)
            if why:
                out["unrun"] = why
        # A patch round's fix, counted so its next red gate goes back to the builder at most twice.
        if task == "patch-fix":
            with patch_path(folder, patching, "fixes").open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"fix-{patch_round.patch_fixes(folder, patching) + 1}\n")
        if mending:
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            rnd = f"patch-{patching}" if patching is not None else rnd
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / run_records.MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")
            with (folder / run_records.MENDED).open("a", encoding="utf-8", newline="\n") as f:

### Call 17

Command:
    grep -n '"common", "direction"\|def _builds\|def build_round\|def snapshot_path' plugins/factory/scripts/factory.py && sed -n "$(grep -n '"common", "direction"' plugins/factory/scripts/factory.py | head -1 | cut -d: -f1),+3p" plugins/factory/scripts/factory.py && grep -n "_task_prompt(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    1877:def snapshot_path(folder: Path, n: int) -> Path:
    3397:def build_round(folder: Path) -> int:
    11226:        told.append(prompt_part("common", "direction", ids=ids, words=words))
    11242:def _builds(task: str, role: str | None) -> bool:
            told.append(prompt_part("common", "direction", ids=ids, words=words))
        for again in state.get("again") or []:
            told.append(prompt_part("decided", "again", decided=again["id"], answer=again["answer"]))
        return " ".join(told)
    11294:    planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
    11306:def _task_prompt(
    11636:        own = _task_prompt(
    11639:        mend = _task_prompt(root, folder, state, "mend", role, None)

### Call 18

Command:
    sed -n 11205,11305p plugins/factory/scripts/factory.py
Exit: 0
Output:
        what the script fills refuses the task before anything else is read (`prompt_refusal()`);
        every builder report goes to `build/round-<R+1>.md`, `<R>` the highest review round so far,
        unless it answers a decision before its round's review.
        Every prompt the builder is sent ends with the person's directions it hasn't been sent and
        the answers to what it raised again (`direction_text()`), then `check_line()`; the landing's
        add their own. A builder task outside the landing also names the versions the person approved
        (`approved_versions()`), before that line."""
        refusal = prompt_refusal(task) or (state.get("again") and prompt_refusal("decided"))
        if refusal:
            return refusal
        planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
        if isinstance(planned, str) or not _builds(task, role):
            return planned
        prompt, target, append = planned
        # Every builder task of the run is told the versions the person approved (274 R5).
        if TASK_ROLE.get(task) == "builder" and (versions := approved_versions(folder)):
            prompt += "\n\n" + prompt_part("common", "versions", versions=versions)
        if told := direction_text(state):
            prompt = f"{prompt}\n\n{told}" if prompt else told
        return f"{prompt}\n\n{check_line(folder)}", target, append

### Call 19

Command:
    wc -l tests/test_factory_loop.py && grep -n "^def \|^from\|^import\|^[A-Z_]* = " tests/test_factory_loop.py | head -80
Exit: 0
Stages: 0 0
Output:
    948:def test_an_answer_in_its_own_words_resolves_by_its_lead(tmp_path, capsys) -> None:
    977:def test_an_answer_that_names_no_one_change_is_a_stop(tmp_path, capsys, answers, problem) -> None:
    993:def test_carry_takes_the_kept_changes_and_the_pre_existing_problems(tmp_path, capsys) -> None:
    1015:def test_a_finding_takes_its_tagged_pass_else_its_roles(role, text, found) -> None:
    1024:def test_nits_are_read_and_never_verified(tmp_path) -> None:
    1055:def test_a_nit_is_read_with_its_weights(tmp_path) -> None:
    1081:def test_the_nit_words_are_sdlcs() -> None:
    1087:def _two_rounds(root: Path) -> Path:
    1113:def test_carry_writes_each_agent_finding_once_by_its_role(tmp_path, capsys) -> None:
    1151:def _nits(root: Path, n: int, role: str, *nits: str) -> None:
    1157:def _reworked(root: Path, *nits: str) -> Path:
    1167:def _rows(folder: Path) -> list[tuple]:
    1173:def test_carry_disposes_each_nit_by_its_weights(tmp_path, capsys) -> None:
    1210:def _carried_rounds(root: Path) -> list[dict]:
    1215:def test_carry_never_leaves_a_fix_for_ship_to_refuse(tmp_path, capsys) -> None:
    1236:def _nit_rows(rounds: list[dict]) -> list[tuple]:
    1241:def test_a_nit_a_later_round_raises_reworded_is_filed_once(tmp_path) -> None:
    1255:def test_a_nit_no_later_round_raises_is_fixed_whatever_its_weights(tmp_path, capsys) -> None:
    1291:def test_a_nit_not_filed_says_why(tmp_path, capsys) -> None:
    1311:def test_the_factory_files_no_low_value_nit(tmp_path, capsys) -> None:

### Call 20

Command:
    sed -n 19,56p tests/test_factory_loop.py && grep -rn "def test.*gate.*fix\|def test.*red_gate\|def test_snapshot\|cmd_snapshot\|\"--task\", \"fix\"\|task=\"fix\"\|'fix'" tests/test_factory*.py tests/test_gate*.py 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
        factory,
        said_calls,
        sdlc,
    )
    from test_evidence_record import HOST_PATTERN, base_redacts
    tests/test_factory_depth.py:740:    code, out = _run(capsys, factory.cmd_snapshot, root, "008", n)
    tests/test_factory_decisions.py:1637:def test_a_restart_round_gets_its_own_gate_fixes(tmp_path, capsys) -> None:
    tests/test_factory_park.py:79:def test_a_busy_code_without_park_exit_is_a_red_gate(tmp_path, capsys) -> None:
    tests/test_factory_gate.py:236:def test_no_other_command_sees_the_red_gate(tmp_path, monkeypatch) -> None:
    tests/test_factory_gate.py:1357:def test_a_third_red_gate_in_a_round_is_a_stop(tmp_path, capsys) -> None:
    tests/test_factory_gate.py:1410:def test_a_red_gate_is_gated_again_after_a_fix_that_edits_no_code(tmp_path, capsys) -> None:
    tests/test_factory_gate.py:1423:def test_a_gate_that_edits_the_tree_is_a_fix_not_a_rerun(tmp_path, capsys) -> None:
    tests/test_factory_gate.py:1497:def test_close_counts_the_red_gates_only_for_a_run_that_had_one(tmp_path, capsys) -> None:
    tests/test_factory_gate.py:2136:    code, out = _run(capfd, factory.cmd_snapshot, root, "008", n)
    tests/test_factory_gate.py:2374:def test_a_check_after_a_red_gate_is_the_next_attempt(tmp_path, capfd) -> None:
    tests/test_factory_loop.py:755:def test_a_third_red_gate_names_rerun(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1693:    code, out = _run(capsys, factory.cmd_snapshot, root, "008", 1)
    tests/test_factory_loop.py:1703:    _run(capsys, factory.cmd_snapshot, root, "008", 2)
    tests/test_factory_loop.py:2483:    _run(capsys, factory.cmd_snapshot, root, "008", 3)
    tests/test_factory_loop.py:2493:    _run(capsys, factory.cmd_snapshot, root, "008", 4)

### Call 21

Command:
    sed -n 1680,1720p tests/test_factory_loop.py && sed -n 1357,1425p tests/test_factory_gate.py && grep -n "^def _change\b\|^def _change(\|^def _gate(\|^def _build_report\|^def _verdicts\|^def _run(\|^def _restart\|^def _fixed\|^def _round(\|^def _report(\|^def _on_main\|^def _gate_config\|^def _git\b\|^def _git(\|^def _head" tests/factory_helpers.py
Exit: 0
Output:
        out = _verdicts(root, capsys)
        assert out["next"] == "gate" and out["gate"]["current"] is None, out


    def test_a_gate_that_edits_the_tree_is_a_fix_not_a_rerun(tmp_path, capsys) -> None:
        """644: a red attempt's build is the tree as the gate left it, so a gate that wrote into a
        landable path sends the builder to fix it, never straight back to the gate on that edit."""
    61:def _git(root: Path, *args: str) -> str:
    123:def _change(
    151:def _run(capsys, fn, *args) -> tuple[int, dict]:
    174:def _build_report(root: Path, n: int, *lines: str) -> None:
    225:def _round(root: Path, n: int, **verdicts: str) -> None:
    251:def _verdicts(root, capsys, head=None) -> dict:
    262:def _head(root: Path) -> str:
    277:def _report(root: Path, n: int, text: str) -> None:
    302:def _on_main(root: Path, factory_toml: str) -> None:
    325:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    337:def _gate(root, capsys) -> tuple[int, dict]:
    341:def _fixed(root: Path, n: int = 1) -> None:
    379:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:

### Call 22

Command:
    sed -n 1,420p tests/factory_helpers.py
Exit: 0
Output:
    FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"


    # ---------------------------------------------------------------- a run upgraded to Tier 2 (112)


    UPGRADE_Q = (
        "Upgrade to Tier 2? Drafts need a retention policy. Options: upgrade to Tier 2; stay Tier 1"
    )
    UPGRADE_LINE = (
        f"- [x] D1 (builder round 1, blocking): {UPGRADE_Q} → decided: "
        "Upgrade to Tier 2: keep 30 days\n"
    )


    def _tier1_run(
        tmp_path: Path, ledger: str | None = UPGRADE_LINE, config: str | None = None
    ) -> tuple[Path, Path]:

### Call 23

Command:
    grep -rn "check_warnings" tests/ | head && sed -n 1,60p tests/in_process.py && grep -n "in_process\|_sdlc" tests/conftest.py | head
Exit: 0
Stages: 0 0
Output:
            "test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff",
            "test_land.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory",
            "test_land.py::test_resolve_needs_onto_or_continue",
            "test_land.py::test_in_process_sdlc_answers_as_the_script_does",
        }
    )

    # The module-level caches a fresh process starts empty, emptied before each call: `(module,
    # name)`, where the module is `sdlc`, `factory`, or one `sdlc` binds by that attribute (`retro`).
    RESET = (
        ("sdlc", "_TRUNKS"),
        ("sdlc", "_BASE_NAMES"),
        ("sdlc", "_COMMON_DIRS"),
        ("sdlc", "_TRACKERS"),
        ("sdlc", "_BASE_CONFIGS"),
        ("factory", "_COMMON_DIRS"),
        ("factory", "_MAIN_CHECKOUTS"),
        ("factory", "_BASE_FILES"),
        ("retro", "_READERS"),
    22:# every reference taken earlier (`in_process._Guarded`). `SDLC_TESTS_FORK_GIT=1` turns it off.

### Call 24

Command:
    grep -rn "check_warn\|merge-base\b.*warn\|\"checks_warn\|checks.md\").write" tests/test_factory*.py | head -20; grep -n "check_warnings(" plugins/factory/scripts/*.py
Exit: 0
Output:
    tests/test_factory_loop.py:461:    (folder / "checks.md").write_text("# Checks\n\n## It runs\n\n```sh\ntrue\n```\n", "utf-8")
    tests/test_factory_loop.py:518:    (folder / "checks.md").write_text("# Checks\n\n## It runs\n\n```sh\ntrue\n```\n", "utf-8")
    plugins/factory/scripts/factory.py:11520:        if warned := check_warnings(root, folder):
    plugins/factory/scripts/factory.py:13118:def check_warnings(root: Path, folder: Path) -> list[str]:

### Call 25

Command:
    grep -n "def test_precheck_runs_read_only_checks_and_marks_no_landing" -A45 tests/test_land.py; grep -n "def test.*read_only_command\|READ_ONLY_CASES\|REFUSED_CHECKS\|refused.*parametrize" tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
    3120-def _unclocked(text: str) -> str:
    3121-    """An accept record with each check line's seconds (619) taken out, for a test of the rest of
    3122-    its text, which no clock moves."""
    3123-    return re.sub(r"(?m)^(- .+: (?:exit \S+, (?:passed|failed)|timed out after \d+s)), [\d.]+s",
    3124-                  r"\1", text)  # fmt: skip
    3125-
    3126-
    3127-def _named(name: str, command: str, why: str = "") -> str:
    3128-    """A `checks.md` section, `why` its prose."""
    3129-    return f"## {name}\n\n{why}\n\n```sh\n{command}\n```\n"
    3130-
    3131-
    3132-@needs_uv
    3133-@pytest.mark.parametrize("cmd", ["accept", "precheck"])
    3134-def test_a_check_out_of_time_is_recorded_as_timed_out(tmp_path, capsys, cmd) -> None:
    3135-    """529 R8: a run only a timeout kept from passing is a `FAIL` whose header names each check
    3136-    that ran out and its limit, and whose check line says so; `accept` and `precheck` both say it
    3137-    in their JSON, and `precheck` still exits 0. One real failure and the header line is gone,
    4238:def test_read_only_command_passes(tmp_path, command) -> None:
    4247:def test_read_only_command(tmp_path, command, named) -> None:

### Call 26

Command:
    sed -n 4140,4260p tests/test_train.py; grep -n "^def _at_build\|^CHECKS\b\|^CHECKS =" -A20 tests/test_land.py | head -60
Exit: 0
Stages: 0 0
Output:
    3061-    """A change whose decision is in, still at `stage: build`, with `checks` as its `checks.md`."""
    3062-    tree = _ready(root, slug, f"{slug}'s one")
    3063-    folder = _folder(tree)
    3064-    _staged(folder, "build")
    3065-    if checks is not None:
    3066-        (folder / "checks.md").write_text(checks, encoding="utf-8")
    3067-    return tree, folder
    3068-
    3069-
    3070-@needs_uv
    3071-def test_a_pass_recorded_at_build_is_current_at_test(tmp_path, capsys) -> None:
    3072-    """308 R6: the build's digest is the same at `stage: build` and `stage: test`, so an attempt
    3073-    recorded during the build reads `PASS` once the change is handed back, and once ship stamped
    3074-    it with its commit not made (round 6); after the commit it is the commit, as before."""
    3075-    root = _repo(tmp_path)
    3076-    tree, folder = _at_build(root, "early")
    3077-    at_build = factory.accept_build(tree, folder)
    3078-    assert at_build != factory.landed_build(tree), "the uncommitted build, never HEAD"
    3079-    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    3080-    assert (code, out["verdict"]) == (0, "PASS"), out

### Call 27

Command:
    sed -n 3080,3092p tests/test_land.py; grep -n "^def _repo" -A15 tests/test_land.py; grep -n "def _accept_state" -A30 plugins/factory/scripts/landing.py | head -45; grep -n "_accept_state(" tests/test_land.py | head -5
Exit: 0
Stages: 0 0
Output:
    2547-    for a refusal, nothing written."""
    2548-    folder, refusal = factory.find_change(root, ident)
    2549-    if refusal:
    2550-        return factory.emit({"refusals": [refusal]}, 1)
    2551-    out: dict = {"change": folder.name}
    2552-    meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    2553-    path = factory.accept_path(folder)
    2554-    prechecks = factory.run_records.STAGE_LIFECYCLE["prechecks"]
    2555-    if meta.get("stage") not in prechecks:
    2556-        why = (f"{folder.name} is at stage: {meta.get('stage')}: precheck runs only at stage: "
    2557-               f"{' or '.join(prechecks)}")  # fmt: skip
    2558-    elif factory.read_decision(folder)[0] is None:
    2559-        why = f"{folder.name} has no decision the script reads yet"
    2560-    elif not (folder / "checks.md").is_file():
    2561-        why = f"{folder.name} has no checks.md: nothing to run"
    3044:    assert factory.landing._accept_state(tree, folder) == "FAIL"
    3046:    assert factory.landing._accept_state(tree, folder) is None, "a new build needs a new run"
    3083:    assert factory.landing._accept_state(tree, folder) == "PASS"
    3258:    assert factory.landing._accept_state(tree, folder) is None
    3686:        assert factory.landing._accept_state(tree, folder) == "PASS", "it reads as green"

### Call 28

Command:
    grep -n "PHRASE_GREP_WARNING" -B2 -A12 scripts/sdlc.py | head -40; grep -n "def test_a_phrase_grepped_line_by_line_in_a_doc_is_warned" -B40 -A25 tests/test_acceptance.py
Exit: 0
Output:
    463-    Like the `merge-base` warning it is never a problem: `accept` judges the check by its exit."""
    464-    _git(repo, "checkout", "-q", "-b", NAME)
    465-    _write(repo, _checks(_check("Phrase", command)))
    466-    found = _read(repo)
    467-    assert found["problems"] == [] and len(found["checks"]) == 1, found
    468-    if not warned:
    469-        assert found["warnings"] == [], found
    470-        return
    471-    [warning] = found["warnings"]
    472-    assert warning.startswith("checks.md: ## Phrase: "), warning
    473-    assert "tr -s '[:space:]' ' '" in warning and "rewrap" in warning, warning
    474-    code, out = _cmd(capsys, sdlc.cmd_checks, repo)
    475-    assert code == 0 and out["warnings"] == [warning], out
    476-
    477-
    478-def test_a_check_with_both_shapes_gets_one_warning_naming_both(repo: Path) -> None:
    479-    """605: a check naming `merge-base` that also greps a phrase in a doc gets one warning carrying
    480-    both, since the landing shows one warning a check (`landing.warnings_by_check()`)."""
    481-    _git(repo, "checkout", "-q", "-b", NAME)
    482-    both = f"{MERGE_BASE_CHECK} && grep -qF 'reopen a draft' README.md"

### Call 29

Command:
    sed -n 1,40p tests/test_acceptance.py | grep -n "import\|_load\|factory"; grep -n "def test_the_factory_builder_starts_checks_from_the_same_text_as_the_template" -A30 tests/test_defaults.py; grep -n "^import\|^from\|factory" tests/test_defaults.py | head -20
Exit: 0
Stages: 0 0
Output:
    13:from __future__ import annotations
    15:import importlib.util
    16:import json
    17:import re
    18:import shutil
    19:import subprocess
    20:from pathlib import Path
    22:import pytest
    275:        *ROOT.glob("plugins/factory/skills/*/*.md"),
    284:def test_the_factory_starts_notes_from_the_same_text_as_the_template() -> None:
    285:    path = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    286:    spec = importlib.util.spec_from_file_location("factory_notes", path)
    287:    factory = importlib.util.module_from_spec(spec)
    288:    spec.loader.exec_module(factory)
    289:    assert _text("templates/notes.md") == factory.NOTES_HEAD
    290:    assert "unticked `- [ ]` line" in factory.NOTES_HEAD
    293:def test_the_factory_builder_starts_checks_from_the_same_text_as_the_template() -> None:
    294:    """The factory's cached copy has no `templates/`, so the builder carries the text itself."""
    295:    builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
    442:    """227 R12.1: the docs reviewer covers it in a factory run, and `sdlc:docs` at ship; the code

### Call 30

Command:
    grep -rn "RECORD_GLOBS" plugins/ scripts/ tests/ | head; grep -n "directed.md\|panel.md" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:169:    """The records in change `folder` (`factory.RECORD_GLOBS`) the script didn't write
    plugins/factory/scripts/landing.py:171:    found = {p for pattern in factory.RECORD_GLOBS for p in folder.glob(pattern) if p.is_file()}
    plugins/factory/scripts/factory.py:5690:RECORD_GLOBS = (
    tests/test_evidence_record.py:468:    assert "build/*.evidence.md" in factory.RECORD_GLOBS
    tests/test_evidence_record.py:536:    assert "runs/unrecorded" in factory.RECORD_GLOBS
    tests/test_evidence_record.py:1025:    assert "build/round-*.answered.md" in factory.RECORD_GLOBS
    tests/test_factory_agent.py:2166:    assert "build/round-*.directed.md" in factory.RECORD_GLOBS
    tests/test_unrun.py:313:    assert factory.run_records.UNRUN.as_posix() in factory.RECORD_GLOBS
    tests/test_records_ledger.py:3:read as a verdict. These tests take the gate's record, the first; `RECORD_GLOBS` in `factory.py`
    tests/test_factory_edits.py:136:    assert factory.EDITED.as_posix() in factory.RECORD_GLOBS
    977:  `build/round-<N>.panel.md` and reads that record alone, once a run, at the light depth alone:
    1167:`build/round-<N>.directed.md`, and the reviewers, the arbiter and the approver are told each
    1394:  build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines, SKIP: none or UNREAD: <why>: the
    1398:  build/round-<N>.directed.md   DIRECTED: lines, each direction (R<k>) or answer asked again

### Call 31

Command:
    sed -n 160,200p plugins/factory/scripts/landing.py
Exit: 0
Output:
        In a train, the tip's PASS covers every change stacked under it (`train_names()`). A bisect's
        attempt is never read as either (`train.covers()`, 564 R9): it only settles the bisect."""
        base = factory._base(root)
        command = factory._base_check(root, base) if base else None
        if command is None:
            return None
        # In a train the tip's gate stands in for each change's own: a PASS on a commit that has the
        # change's stacked commit as an ancestor gated this change as it stands in the stack.
        named = factory.train.train_names(root, folder)
        if named is not None:
            state, mine = named
            stacked = mine.get("stacked")
            for g in reversed(state["gates"]):
                if factory.train.covers(g) and _is_ancestor(root, stacked, g["commit"]):
                    return {"command": command, "current": "PASS", "exit": g["exit"]}
        record = factory.read_gate_file(factory.land_gate_path(folder, n)) or {
            "attempts": [],
            "fails": 0,
        }
        own = [a for a in record["attempts"] if a["scope"] != "bisect"]

### Call 32

Command:
    grep -n "panel\|GLOBS\|def test" tests/test_records_ledger.py | head -40; sed -n 1380,1420p plugins/factory/README.md
Exit: 0
Output:
      build/round-<N>.gate.md       opens GATE: PASS or GATE: FAIL, then each attempt of the gate;
                                    read only while the records ledger vouches for it, as every
                                    landing gate, build and accept record is
      build/gate.md                 the gate run by hand (sdlc.py gate), in a round gate's shape, its
                                    line in the records ledger; read only while it vouches for it
      runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
                                    deadline and the attempts: a busy host's park, vouched as a gate
                                    record is, removed by the next attempt that isn't busy; or
                                    PARKED: agent, an agent step's under memory held outside the
                                    factory, removed as its session starts
      runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; for a hold
                                    whose yes approved the run, APPROVES: build or spec, RUN: its
                                    digest and SEEN: every overlap the yes was told the train
                                    absorbs, the same code included (a new overlap stops nothing:
                                    a release reads only a new depends_on: wait), vouched, and
                                    RELEASED: once hold --release spent it,
                                    or start did before a stop's question (never for a hold
                                    that only still waits);
                                    written by hold, read by start, the landing, status and the board
                                    at plan or design

### Call 33

Command:
    grep -n "run_state" tests/test_modules.py | head -20; grep -n "fix" plugins/factory/skills/build/SKILL.md | head -20
Exit: 0
Stages: 0 0
Output:
    34:RUN_STATE_PY = ROOT / "plugins" / "factory" / "scripts" / "run_state.py"
    442:    "run_state": RUN_STATE_PY,
    454:    "run_state": RUN_STATE_NAMES,
    614:        pytest.param(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES, id="run_state"),
    1079:def test_the_run_state_lives_in_run_state() -> None:
    1080:    """171 R1, R7, by its own name: the run's reading lives in `run_state.py`, while `verdicts`
    1086:    assert not taken, f"run_state.py took {sorted(taken)}"
    1347:def test_run_state_defines_no_constant() -> None:
    1438:    assert factory.run_state.factory.__dict__ is vars(factory)
    1476:        pytest.param(RUN_STATE_PY, "factory", id="run_state"),
    1536:    """R9, 171 R8: `factory.py`, `landing.py` and `run_state.py` never import `sdlc.py` nor load
    101:branch's `[ui]` (`ui`: `serve`, `shoot`, `paths` and `fixture`). The diff sets the depth after the
    207:> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to
    365:   - **`fix`**: the gate is red on the round's build; the builder is sent its record.
    368:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task fix

### Call 34

Command:
    sed -n 355,380p plugins/factory/skills/build/SKILL.md; sed -n 1340,1360p tests/test_modules.py; sed -n 600,640p tests/test_modules.py
Exit: 0
Output:
            pytest.param(FACTORY_PY, PATCH_PY, PATCH_NAMES, id="patch_round"),
            pytest.param(FACTORY_PY, TUNING_PY, TUNING_NAMES, id="tuning"),
        ],
    )
    def test_the_named_code_lives_in_its_module(script: Path, module: Path, names: set[str]) -> None:
        """R1, R2: each named entry is defined in the module and not in the script, so the module's
        path in `[review] sensitive` names the code."""
        assert module.exists(), f"{module.name} is missing"
        in_script = names & _defined(_tree(script))
        missing = names - _defined(_tree(module))
        assert not in_script, f"{script.name} still defines {sorted(in_script)}"
        assert not missing, f"{module.name} lacks {sorted(missing)}"


    def test_nearly_ready_is_one_rule_in_factory() -> None:
        """614 R16: the rule for a building change nearly ready lives in `factory.py` alone, as
        `nearly_ready()`, which autopilot's `landing_due()` and the handback both call: autopilot keeps
        no `near()` of its own."""
        assert "nearly_ready" in _defined(_tree(FACTORY_PY))
        assert not {"near", "nearly_ready"} & _defined(_tree(AUTOPILOT_PY))

### Call 35

Command:
    grep -n "^RUN_STATE_NAMES" -A20 tests/test_modules.py; sed -n "$(grep -n 'def test_the_line_between_script_and_module_holds' tests/test_modules.py | cut -d: -f1),+40p" tests/test_modules.py
Exit: 0
Output:
    @pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
    def test_the_modules_are_loaded_by_path(
        script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    ) -> None:
        """R4: the script loads the module by its path, never by an import or a `sys.path` edit,
        which `uv run --script` and the tests would each resolve differently."""
        source = script.read_text(encoding="utf-8")
        tree = ast.parse(source)
        imported = {
            alias.name.split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.Import | ast.ImportFrom)
            for alias in node.names
        } | {
            (node.module or "").split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom)
        }
        assert modvar not in imported, f"{script.name} imports {modvar}"

### Call 36

Command:
    grep -n "directing\|gate_why\|\`handed\`" plugins/factory/README.md plugins/factory/skills/build/*.md | head; grep -n "snapshot" plugins/factory/README.md | head -20
Exit: 0
Stages: 0 0
Output:
    475:  code is not gated again, and any edit to a landable path is, snapshotted or not. A red
    493:  since: `factory.py snapshot`, run after every builder report, takes it as the attempt, vouched as
    499:  the base branch, and the gate then runs as it would have. What `snapshot` prints says which
    859:- **Later rounds read the rework.** After every builder report, `factory.py snapshot` hashes what
    878:  the answer changed since round `N-1`'s snapshot call it in, and the UI reviewers when they touch
    881:  longer matches the report (a gate fix or a mend added to it), a snapshot is missing, round
    1076:| `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot (a train's round, its arbiter's kept lines and `DONE-TREE:` too, and a pair's upper round `GATE: tip`, never gated but at the tip) | terminal |
    1545:  build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
    2003:which `snapshot` may take as the round's attempt (`check`, `take_check()`),

### Call 37

Command:
    sed -n 22,60p tests/test_defaults.py; grep -n "^def _text" -A5 tests/test_defaults.py
Exit: 0
Output:
        if p.relative_to(ROOT).as_posix() not in EXCEPTIONS
    )
    # The guides are read in place from the plugin and never copied into a host, so their notes say
    # what the plugin does; every other shipped doc's note stays in a host's copy.
    GUIDES = {"defaults/SDLC.md": "guide/process.md", "defaults/REVIEW.md": "guide/review.md"}
    DOC_TITLE_RE = re.compile(r"^# [A-Z][a-z]+( [a-z]+)?$")
    CHANGE_TITLE_RE = re.compile(r"^# NNN — TITLE( · (spec|plan))?$")
    KEY_LINE_RE = re.compile(r"^(# )?([A-Za-z_][\w-]*):")
    HOST_COPY_RE = re.compile(r"\bdefaults?\b|the plugin's|when the host", re.IGNORECASE)
    PROJECT_FRONTMATTER = ["# milestone: tracker", "# project: [Roadmap]", "# assignees: tracker"]


    def _text(name: str) -> str:
        return (ROOT / name).read_text(encoding="utf-8")
    59:def _text(name: str) -> str:
    60-    return (ROOT / name).read_text(encoding="utf-8")
    61-
    62-
    63-def _frontmatter(text: str) -> list[str] | None:
    64-    if not text.startswith("---\n") or (end := text.find("\n---", 4)) == -1:

### Call 38

Command:
    uv run --group dev pytest -q tests/test_defaults.py -k "shapes" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
        @pytest.mark.portable
        def test_the_prescribed_check_shapes_behave(tmp_path: Path) -> None:
            """652 R2: on the grep this platform has (BSD here, GNU on CI's Linux), the phrase shape finds a
            phrase a rewrap split and fails without it, and the absence shape fails on a file holding the
            token and on a missing one, where a negated grep passes."""
            shapes = _check_shapes()
    >       [phrase] = [s for s in shapes if "-qzE" in s]
            ^^^^^^^^
    E       ValueError: not enough values to unpack (expected 1, got 0)

    tests/test_defaults.py:326: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_defaults.py::test_the_checks_templates_shapes_pass_the_read_only_list
    FAILED tests/test_defaults.py::test_the_prescribed_check_shapes_behave - Valu...
    2 failed, 129 deselected in 0.64s

### Call 39

Command:
    sed -n 114,160p plugins/factory/agents/builder.md
Exit: 0
Output:
    A check that compares the change with where it began (a section unchanged, only docstrings
    changed) names `"$SDLC_BASE"`, quoted, and never `git merge-base`. `sdlc.py accept` sets it for
    every check to the commit the change's own work sits on: its merge base in its worktree, and the
    commit below it once a landing train stacks the change, where `git merge-base` lies below the
    change underneath and takes in its diff too, so the check fails as stacked. For example:
    `git diff --quiet "$SDLC_BASE" -- <file>`. To try a check by hand, set the value first:
    `SDLC_BASE=$(git merge-base HEAD <base>) sh -c '…'`. Keep the quotes: unset and unquoted,
    `$SDLC_BASE` vanishes, and `git diff` compares against the index instead and passes silently.

    ## Decisions that aren't yours

    Some calls belong to the person, not to you: a trade-off the spec leaves open, a policy, a change
    of scope, anything the intent's constraints or the policy doc don't settle, and anything the spec
    turns out to have wrong. Don't guess at one, and don't bury it in a comment. Raise it, one line
    each, in your report:

    ```
    - DECISION: [blocking] Keep reopened drafts forever, or 30 days? Recommend 30 days.
      - OPTION: 30 days — within the spec's storage limit; an old draft is gone

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    old = "<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>"
    new = "<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, `grep -qF 'token' <file>`; a phrase a rewrap can split, `grep -qzE 'a[[:space:]]+b' <file>`; or an absence, `grep -cF 'x' <file> | grep -qx 0`, which fails on a renamed file where a negated grep passes>"
    for p in ["templates/checks.md", "plugins/factory/agents/builder.md"]:
        f = Path(p); t = f.read_text(encoding="utf-8")
        assert t.count(old) == 1, p
        f.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/agents/builder.md |  2 +-
     templates/checks.md               |  2 +-
     tests/test_defaults.py            | 43 +++++++++++++++++++++++++++++++++++++++
     3 files changed, 45 insertions(+), 2 deletions(-)

### Call 41

Command:
    uv run --group dev pytest -q tests/test_defaults.py -k "shapes or checks or template" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ...............................................................          [100%]
    63 passed, 68 deselected in 0.21s

### Call 42

Command:
    grep -n "def _write\b\|def _write(\|def _checks(\|def _check(\|def _read(\|^def repo\|^NAME" tests/test_acceptance.py | head
Exit: 0
Stages: 0 0
Output:
    60:NAME = "001-reopen-drafts"
    63:def _check(name: str, command: str, why: str = "Only a revert could fail it.") -> str:
    67:def _checks(*sections: str) -> str:
    79:def repo(tmp_path: Path) -> Path:
    91:def _write(repo: Path, text: str) -> None:
    105:def _read(repo: Path) -> dict:

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_acceptance.py"); t = f.read_text(encoding="utf-8")
    old1 = """        ("grep -qF 'reopen a draft", False),
        ],
    )"""
    new1 = """        ("grep -qF 'reopen a draft", False),
            ("grep -qzE 'reopen[[:space:]]+a[[:space:]]+draft' README.md", False),
        ],
    )"""
    old2 = """    assert "tr -s '[:space:]' ' '" in warning and "rewrap" in warning, warning
        code, out = _cmd(capsys, sdlc.cmd_checks, repo)
        assert code == 0 and out["warnings"] == [warning], out
    """
    new2 = """    assert "grep -qzE 'a[[:space:]]+b' <file>" in warning and "rewrap" in warning, warning
        assert "tr -s" not in warning, warning
        code, out = _cmd(capsys, sdlc.cmd_checks, repo)
        assert code == 0 and out["warnings"] == [warning], out


    def test_the_phrase_warnings_shape_passes_the_read_only_list() -> None:
        \"\"\"652 R9: the fix the phrase warning names is a shape the factory's precheck runs unattended,
        so a builder taking the warning's advice writes a check no person has to run.\"\"\"
        path = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
        spec = importlib.util.spec_from_file_location("factory_phrase", path)
        factory = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(factory)
        shape = sdlc.PHRASE_GREP_WARNING.rsplit(", ", 1)[1].replace("<file>", "README.md")
        assert shape.startswith("grep "), shape
        assert factory.landing.read_only_command(shape, ROOT) is None, shape
    """
    assert t.count(old1) == 1 and t.count(old2) == 1
    f.write_text(t.replace(old1, new1).replace(old2, new2), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_acceptance.py -k phrase 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[! grep -q 'reopen a draft' README.md-True]
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[grep -c -e 'reopen a draft' -- README.md-True]
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[grep -q 'reopen a draft' < README.md-True]
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[sed -n '/Drafts/,/^## /p' README.md | grep -qF 'reopen a draft'-True]
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[git grep -q 'reopen a draft' -- README.md-True]
    FAILED tests/test_acceptance.py::test_a_phrase_grepped_line_by_line_in_a_doc_is_warned[test -f README.md && grep -qF 'reopen a draft' README.md-True]
    FAILED tests/test_acceptance.py::test_the_phrase_warnings_shape_passes_the_read_only_list
    9 failed, 8 passed, 51 deselected in 1.62s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_acceptance.py -k "phrase_warnings_shape" 2>&1 | grep -E "^E " | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: tr -s '[:space:]' ' ' < README.md | grep -qF '…'
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x10be2d6b0>('grep ')
    E        +    where <built-in method startswith of str object at 0x10be2d6b0> = "tr -s '[:space:]' ' ' < README.md | grep -qF '…'".startswith

### Call 45

Command:
    sed -n 2103,2112p scripts/sdlc.py; sed -n 2120,2140p scripts/sdlc.py; uv run --group dev pytest -q tests/test_acceptance.py -k phrase 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
        earlier stage fed the file, with no `tr` of whitespace or newlines between. A heuristic for a
        warning (605): a line shell can't split is passed over, never guessed at."""
        text = re.sub(r"\\\n", " ", command)
        for line in text.splitlines():
            lexer = shlex.shlex(line, posix=True, punctuation_chars=True)
            lexer.whitespace_split = True
            try:
                tokens = list(lexer)
            except ValueError:
                continue
            pipelines: list[list[list[str]]] = [[[]]]
            for token in tokens:
                if token in SHELL_SEPARATORS:
                    pipelines.append([[]])
                elif token =<redacted> "|":
                    pipelines[-1].append([])
                else:
                    pipelines[-1][-1].append(token)
    .................                                                        [100%]
    17 passed, 51 deselected in 1.03s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_train.py -k "read_only_command" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 62%]
    ...........................................                              [100%]
    115 passed, 385 deselected in 1.02s

### Call 47

Command:
    grep -n "def _fake_claude\|def _stand_in\|monkeypatch.setattr(factory, \"_claude\"" tests/test_factory_agent.py | head; grep -n "\"fix\"" tests/test_factory_agent.py | head
Exit: 0
Stages: 0 0
Output:
    1118:    monkeypatch.setattr(factory, "_claude", session)
    1146:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    1705:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered it."], None, None))
    1970:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    1985:    monkeypatch.setattr(factory, "_claude", session)
    2014:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: calls.append(argv) or (0, ["x"]))
    2106:    monkeypatch.setattr(factory, "_claude", session)
    2348:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    2353:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [again], None, None, []))
    2391:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [cites], None, None, []))
    315:    assert _gate(root, capsys)[0] == 1 and _verdicts(root, capsys)["next"] == "fix"
    318:    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    328:    assert _gate(root, capsys)[0] == 1 and _verdicts(root, capsys)["next"] == "fix"
    329:    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    1524:        ("rework", "builder", 1, 1, "rework"), ("fix", "builder", 1, 1, "gate-fix"),
    1545:    fix = {"task": "fix", "role": "builder", "round": 2}
    1546:    assert factory.purpose_of("fix", "builder", 2, 1, None, [fix]) == "gate-fix"

### Call 48

Command:
    sed -n 280,345p tests/test_factory_agent.py; sed -n 1,80p tests/test_factory_agent.py | grep -n "import\|^def \|_fake\|_cli" 
Exit: 0
Stages: 0 0
Output:
        assert code == 1 and "session-start.jsonl isn't a record the script wrote" in out["refusals"][0]


    def test_each_cost_row_names_its_effort_and_whose_model(
        tmp_path, capsys, claude, monkeypatch
    ) -> None:
        """454 R6: every `costs.jsonl` row names the effort passed (null with no flag) and whose
    8:from __future__ import annotations
    10:import json
    11:import os
    12:import re
    13:import subprocess
    14:import sys
    15:from datetime import datetime
    16:from pathlib import Path
    18:import pytest
    19:from factory_helpers import (
    51:def test_a_change_is_found_in_its_worktree_from_the_main_checkout(tmp_path, capsys) -> None:
    60:def test_the_worktree_lister_is_sdlc_s_own(tmp_path) -> None:
    65:def test_a_tier_two_at_plan_starts_with_a_spec_draft_and_shows_its_models(tmp_path, capsys):

### Call 49

Command:
    grep -rn "def claude\b\|def claude(" tests/*.py | head; grep -n "def claude" -A40 tests/conftest.py | head -60
Exit: 0
Stages: 0 0
Output:
    tests/test_autopilot.py:2577:    def claude(argv, cwd):
    tests/test_factory_park.py:676:    def claude(argv, cwd):
    tests/test_factory_park.py:781:    def claude(argv, cwd):
    tests/test_harness.py:85:def claude(tmp_path: Path, monkeypatch) -> dict:
    tests/test_machine.py:1679:    def claude(argv, cwd):
    tests/test_update.py:128:def claude(tmp_path: Path, host: Path, monkeypatch) -> dict:
    895:def claude(tmp_path: Path, monkeypatch):
    896-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    897-    bin_dir = tmp_path / "claude-bin"
    898-    bin_dir.mkdir()
    899-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    900-    (bin_dir / "claude").chmod(0o755)
    901-    log = tmp_path / "claude.jsonl"
    902-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    903-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    904-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    905-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    906-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    907-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    908-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 50

Command:
    grep -n "def _prompt\b\|def _prompt(\|def _prompt_of" -A6 tests/*.py | head -20; grep -n "def _restart\|cmd_restart" tests/test_factory_decisions.py | head -3
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 51

Command:
    grep -n "claude()\[-1\]\[\"argv\"\]\[" tests/*.py | head -5; grep -n "argv.index(\"-p\")\|\"-p\") + 1" tests/*.py | head -5
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_agent.py:842:    assert code == 0 and claude()[-1]["argv"][-2:] == ["--resume", session[0]]
    tests/test_factory_agent.py:1203:    assert code == 0 and out["session"] == failed and claude()[-1]["argv"][-2] == "--resume"
    tests/test_factory_agent.py:1345:    assert claude()[-1]["argv"][3] == "sdlc-factory:spec-writer"
    tests/test_factory_agent.py:1490:    assert code == 0 and claude()[-1]["argv"][1] == factory.prompt_part("spec", "recheck")
    tests/test_factory_decisions.py:934:    told = claude()[-1]["argv"][1]
    tests/test_autopilot.py:2578:        sent.append(argv[argv.index("-p") + 1])
    tests/test_factory_agent.py:947:    assert f"holds no {line} line" in argv[argv.index("-p") + 1]
    tests/test_factory_agent.py:989:    assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "no-change")
    tests/test_factory_agent.py:999:    assert argv[argv.index("-p") + 1].endswith(factory.prompt_part("mend", "no-change"))
    tests/test_factory_agent.py:1184:    assert "ended before its report was filed" in argv[argv.index("-p") + 1]

### Call 52

Command:
    grep -n "needs_uv\|^from factory_helpers" tests/test_factory_loop.py | head -3; tail -30 tests/test_factory_loop.py
Exit: 0
Output:
    def test_a_decided_before_build_step_leaves_the_persons_steps(tmp_path, capsys, answer, listed):
        """448 R18: a before-build step the person decided `done` or `not needed` leaves
        `person_steps()`, so the landing never names it again; open, or answered otherwise, it
        stays."""
        root = _change(tmp_path)
        _build_report(root, 1, "- PERSON: [before build] R4: create the tables, the admin\n")
        _run(capsys, factory.cmd_decisions, root, "008")
        folder = root / ".sdlc" / "work" / NAME
        path = folder / "decisions.md"
        if answer is not None:
            text = path.read_text(encoding="utf-8")
            line = (
                "- [ ] D1 (builder round 1, blocking): Before the slow gate: R4: create the tables, "
                "the admin"
            )
            assert line in text, text
            ticked = line.replace("- [ ]", "- [x]") + f"{factory.run_records.DECIDED}{answer}"
            path.write_text(text.replace(line, ticked), encoding="utf-8")
        want = ["R4: create the tables, the admin"] if listed else []
        assert factory.person_steps(folder) == want

### Call 53

Command:
    cat >> tests/test_factory_loop.py <<'EOF'


    # ---------------------------------------------------------------- checks off the read-only list (652)


    JOINED = "tr -s '[:space:]' ' ' < README.md | grep -qF 'a b'"
    ON_LIST = "grep -qF 'repo' README.md"
    ON_BASE = 'git diff --quiet "$SDLC_BASE" -- README.md'


    def _checks_md(root: Path, *checks: tuple[str, str]) -> None:
        """Change 008's `checks.md`, one section a `(name, command)`."""
        sections = "".join(f"## {n}\n\nOnly a revert.\n\n```sh\n{c}\n```\n\n" for n, c in checks)
        (root / ".sdlc" / "work" / NAME / "checks.md").write_text(f"# Checks\n\n{sections}", "utf-8")


    def _off_list_lines(root: Path, n: int) -> list[dict]:
        path = factory.off_list_path(root / ".sdlc" / "work" / NAME, n)
        return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]


    def test_snapshot_records_the_checks_the_read_only_list_refuses(tmp_path, capsys) -> None:
        """652 R4: `snapshot` writes `build/round-<N>.off-list.md`, vouched, naming each check the
        read-only list refuses with its command and why, leaving out an on-list check and one naming
        `"$SDLC_BASE"`; a rewrite onto the list removes it, and so does a `checks.md` that won't read."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _checks_md(root, ("Joined", JOINED), ("Token", ON_LIST), ("Unchanged", ON_BASE))
        _build_report(root, 1)
        code, out = _run(capsys, factory.cmd_snapshot, root, "008", 1)
        assert code == 0 and out["off_list"] == ["Joined"], out
        [line] = _off_list_lines(root, 1)
        assert (line["name"], line["command"]) == ("Joined", JOINED)
        assert "`tr`" in line["why"], line
        record = factory.off_list_path(folder, 1)
        assert factory.vouched(root, folder, record)
        _checks_md(root, ("Joined", "grep -qzE 'a[[:space:]]+b' README.md"), ("Unchanged", ON_BASE))
        code, out = _run(capsys, factory.cmd_snapshot, root, "008", 1)
        assert code == 0 and out["off_list"] == [] and not record.exists(), out
        _checks_md(root, ("Joined", JOINED))
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        assert record.is_file()
        (folder / "checks.md").write_text("# Checks\n\n## No block\n\nNothing to run.\n", "utf-8")
        code, out = _run(capsys, factory.cmd_snapshot, root, "008", 1)
        assert code == 0 and not record.exists(), "a checks.md that won't read is never a refusal"


    def test_an_off_list_check_reads_fix_before_the_gate_and_after_it(tmp_path, capsys) -> None:
        """652 R5: an unreviewed round whose vouched off-list record names a check reads `fix`, the
        check in `off_list`, before its gate has run and with a green gate on record."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _checks_md(root, ("Joined", JOINED))
        _build_report(root, 1)
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"]) == ("fix", 1), out
        [named] = out["off_list"]
        assert (named["name"], named["command"]) == ("Joined", JOINED) and named["why"], named
        root = _change(tmp_path / "green")
        _gate_config(root, "true")
        _build_report(root, 1)
        assert _gate(root, capsys)[1]["verdict"] == "PASS"
        _checks_md(root, ("Joined", JOINED))
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        out = _verdicts(root, capsys)
        assert out["next"] == "fix" and out["gate"]["current"] == "PASS", out


    @pytest.mark.parametrize("hand", [False, True])
    def test_checks_on_the_list_or_naming_the_base_read_gate(tmp_path, capsys, hand) -> None:
        """652 R5, R7: on-list checks and one naming `"$SDLC_BASE"` leave the loop at `gate`, and so
        does an off-list record the script didn't write: it reads as none."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _checks_md(root, ("Token", ON_LIST), ("Unchanged", ON_BASE))
        _build_report(root, 1)
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        if hand:
            line = json.dumps({"name": "Joined", "command": JOINED, "why": "by hand"})
            path = factory.off_list_path(root / ".sdlc" / "work" / NAME, 1)
            path.write_text(line + "\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert out["next"] == "gate" and out["off_list"] == [], out


    def test_an_off_list_check_is_told_once_and_the_run_goes_on(tmp_path, capsys, claude) -> None:
        """652 R6: `agent --task fix` sends the `checks` part naming the check and the list's why, with
        no gate part while the gate isn't red; once the report is filed the check is told, vouched,
        and `verdicts` reads on, though the check is still off the list. An edited command still off
        the list is told again."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _gate_config(root, "true")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        _checks_md(root, ("Joined", JOINED))
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        [named] = _verdicts(root, capsys)["off_list"]
        code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
        assert code == 0 and out["told"] == ["Joined"], out
        argv = claude()[-1]["argv"]
        prompt = argv[argv.index("-p") + 1]
        assert "Joined" in prompt and named["why"] in prompt, prompt
        assert "The gate failed" not in prompt, prompt
        told = folder / factory.CHECKS_TOLD
        assert factory.vouched(root, folder, told)
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        assert factory.off_list_path(folder, 1).is_file(), "still off the list"
        out = _verdicts(root, capsys)
        assert out["next"] == "gate" and out["off_list"] == [], out
        _checks_md(root, ("Joined", JOINED.replace("'a b'", "'a c'")))
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        assert _verdicts(root, capsys)["next"] == "fix", "a new command is told again"


    def test_a_red_gate_and_an_off_list_check_are_one_fix(tmp_path, capsys, claude) -> None:
        """652 R5, R6: a red gate with an untold off-list check is one `fix`, its prompt both parts."""
        root = _change(tmp_path)
        _gate_config(root, "exit 3")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        _checks_md(root, ("Joined", JOINED))
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        assert _verdicts(root, capsys)["next"] == "fix"
        _gate(root, capsys)
        out = _verdicts(root, capsys)
        assert out["next"] == "fix" and out["gate"]["current"] == "FAIL" and out["off_list"], out
        code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
        assert code == 0 and out["told"] == ["Joined"], out
        argv = claude()[-1]["argv"]
        prompt = argv[argv.index("-p") + 1]
        assert "The gate failed on round 1" in prompt and "Joined" in prompt, prompt


    def test_a_failed_fix_tells_nothing(tmp_path, capsys, claude, monkeypatch) -> None:
        """652 R6: a fix whose session fails records no told line, so the loop names `fix` again."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        _checks_md(root, ("Joined", JOINED))
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        monkeypatch.setenv("FAKE_CLAUDE_EXIT", "1")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
        assert code == 1, out
        assert not (root / ".sdlc" / "work" / NAME / factory.CHECKS_TOLD).exists()
        assert _verdicts(root, capsys)["next"] == "fix"


    def test_a_restarted_run_is_told_its_off_list_checks_again(tmp_path, capsys) -> None:
        """652 R6: a restart starts a fresh builder session, so a check told before the restart's round
        is told again."""
        root = _change(tmp_path)
        folder = _escalated(root)
        _checks_md(root, ("Joined", JOINED))
        assert factory.record_told(root, folder, 3, [("Joined", JOINED)])
        code, out = _restart(root, capsys)
        assert code == 0, out
        _build_report(root, 4)
        _run(capsys, factory.cmd_snapshot, root, "008", 4)
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"]) == ("fix", 4), out
        assert factory.record_told(root, folder, 4, [("Joined", JOINED)])
        assert _verdicts(root, capsys)["next"] != "fix"
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "off_list or told or naming_the_base or one_fix or tells_nothing" 2>&1 | tail -12
Exit: 0
Stages: 1 0
Output:
    E       AttributeError: module 'factory_under_test' has no attribute 'record_told'

    tests/test_factory_loop.py:3542: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_an_off_list_check_reads_fix_before_the_gate_and_after_it
    FAILED tests/test_factory_loop.py::test_checks_on_the_list_or_naming_the_base_read_gate[False]
    FAILED tests/test_factory_loop.py::test_checks_on_the_list_or_naming_the_base_read_gate[True]
    FAILED tests/test_factory_loop.py::test_an_off_list_check_is_told_once_and_the_run_goes_on
    FAILED tests/test_factory_loop.py::test_a_red_gate_and_an_off_list_check_are_one_fix
    FAILED tests/test_factory_loop.py::test_a_failed_fix_tells_nothing - Attribut...
    FAILED tests/test_factory_loop.py::test_a_restarted_run_is_told_its_off_list_checks_again
    7 failed, 1 passed, 246 deselected in 2.77s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "read_only_list_refuses or off_list or told or naming_the_base or one_fix or tells_nothing" 2>&1 | grep -E "passed|failed|^FAILED|^PASSED" ; uv run --group dev pytest -q tests/test_factory_loop.py -k "read_only_list_refuses" 2>&1 | grep -E "^E " | head -3
Exit: 0
Stages: 1 0 0
Output:
    _______________________ test_a_failed_fix_tells_nothing ________________________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2982/test_a_failed_fix_tells_nothin0')
        def test_a_failed_fix_tells_nothing(tmp_path, capsys, claude, monkeypatch) -> None:
    FAILED tests/test_factory_loop.py::test_snapshot_records_the_checks_the_read_only_list_refuses
    FAILED tests/test_factory_loop.py::test_an_off_list_check_reads_fix_before_the_gate_and_after_it
    FAILED tests/test_factory_loop.py::test_checks_on_the_list_or_naming_the_base_read_gate[False]
    FAILED tests/test_factory_loop.py::test_checks_on_the_list_or_naming_the_base_read_gate[True]
    FAILED tests/test_factory_loop.py::test_an_off_list_check_is_told_once_and_the_run_goes_on
    FAILED tests/test_factory_loop.py::test_a_red_gate_and_an_off_list_check_are_one_fix
    FAILED tests/test_factory_loop.py::test_a_failed_fix_tells_nothing - Attribut...
    FAILED tests/test_factory_loop.py::test_a_restarted_run_is_told_its_off_list_checks_again
    8 failed, 1 passed, 245 deselected in 2.27s
    E       KeyError: 'off_list'

### Call 55

Command:
    sed -n 520,560p plugins/factory/scripts/run_state.py
Exit: 0
Output:
    def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
        """The first move the person answered whose requirement still stands unmoved in `spec.md`, as
        `{"decision", "requirement"}` (241 R9), and a problem for each move the spec can't place: a
        requirement its `## Requirements` doesn't hold, or holds twice (R10)."""
        spec = folder / "spec.md"
        items = factory.requirement_items(spec.read_text(encoding="utf-8") if spec.is_file() else "")
        moving, problems = None, []
        for d in factory.move_answers(ledger):
            req = factory.MOVE_ANSWER_RE.match(d["answer"]).group(1).upper()
            found = [x for x in items if x["id"] == req]
            if len(found) != 1:
                held = f"holds {req} {len(found)} times" if found else f"holds no {req}"
                problems.append(
                    f"{d['id']} moves {req} to Verification, but spec.md's ## Requirements {held}: "
                    "edit spec.md by hand, then rerun"
                )
            elif not found[0]["moved"] and moving is None:
                moving = {"decision": d["id"], "requirement": req}
        return moving, problems

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/run_state.py"); t = f.read_text(encoding="utf-8")
    reps = [
    ("import re\nfrom datetime", "import json\nimport re\nfrom datetime"),
    ("""    out["directing"] = [d["id"] for d in out["directions"]] + [a["id"] for a in out["again"]]
    """, """    out["directing"] = [d["id"] for d in out["directions"]] + [a["id"] for a in out["again"]]
        # The checks the precheck would hold, untold to this session (652 R5).
        out["off_list"] = _off_list(root, folder, built, session) if unreviewed else []
    """),
    ("""        out["next"], out["round"] = "direct", built
        elif waiting and park""", """        out["next"], out["round"] = "direct", built
        elif unreviewed and out["off_list"]:
            # Rewritten before the gate and the review read them (652 R5); a red gate's fix with them.
            out["next"], out["round"] = "fix", built
        elif waiting and park"""),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    f.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "read_only_list_refuses or reads_fix_before or naming_the_base" 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    tests/test_factory_loop.py:3420: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_snapshot_records_the_checks_the_read_only_list_refuses
    1 failed, 3 passed, 250 deselected in 2.11s

### Call 57

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "read_only_list_refuses" 2>&1 | grep -E "^E |^>" | head
Exit: 0
Stages: 1 0 0
Output:
    >       assert "`tr`" in line["why"], line
    E       AssertionError: {'name': 'Joined', 'command': "tr -s '[:space:]' ' ' < README.md | grep -qF 'a b'", 'why': '`<` outside single quotes'}
    E       assert '`tr`' in '`<` outside single quotes'

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_factory_loop.py"); t = f.read_text(encoding="utf-8")
    a = '    assert "`tr`" in line["why"], line\n'
    b = '    assert line["why"] == "`<` outside single quotes", line\n'
    assert t.count(a) == 1
    f.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "read_only_list_refuses or reads_fix_before or naming_the_base" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed, 250 deselected in 2.28s

### Call 59

Command:
    cat >> plugins/factory/prompts/fix.md <<'EOF'

    ## checks

    These acceptance checks in ${rel}/checks.md hold a command the read-only list refuses, so the factory can't run them before the landing and the person must: ${checks}. Rewrite each in a shape the list passes (your guidance's shapes for checks.md), or say in your report why no such shape can prove it; then report.
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text(encoding="utf-8")
    reps = [
    ('        "fix": {"main": "round rel"},\n', '        "fix": {"main": "round rel", "checks": "rel checks"},\n'),
    ("""    if task == "fix":
            # Added to the round's report, as an answer before review is: the round isn't reviewed.
            return (
                prompt_part("fix", "main", round=rnd, rel=rel),
                folder / "build" / f"round-{rnd}.md",
                True,
            )
    """, """    if task == "fix":
            # Added to the round's report, as an answer before review is: the round isn't reviewed.
            # Sent the red gate's record, the checks off the read-only list (652 R6), or both.
            off = state.get("off_list") or []
            parts = []
            if not off or (state.get("gate") or {}).get("current") == "FAIL":
                parts.append(prompt_part("fix", "main", round=rnd, rel=rel))
            if off:
                checks = "; ".join(
                    f"{c['name']}: `{' '.join(c['command'].split())}`, {c['why']}" for c in off
                )
                parts.append(prompt_part("fix", "checks", rel=rel, checks=checks))
            return "\\n\\n".join(parts), folder / "build" / f"round-{rnd}.md", True
    """),
    ("""    if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent
    """, """    if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent
        # The off-list checks the fix was sent, told once to this session (652 R6).
        told = state.get("off_list") or [] if task == "fix" else []
        if told and record_told(root, folder, state["round"], [(c["name"], c["command"]) for c in told]):
            out["told"] = [c["name"] for c in told]
    """),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    f.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "read_only_list_refuses or off_list or told or naming_the_base or one_fix or tells_nothing" 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    >       assert code == 0, out
    E       AssertionError: {'refusals': ['restart takes a tier 1 or 2 change at stage: test; 008-reopen-drafts is tier 2 at stage: design']}
    E       assert 1 == 0

    tests/test_factory_loop.py:3544: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_a_restarted_run_is_told_its_off_list_checks_again
    1 failed, 8 passed, 245 deselected in 5.42s

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text(encoding="utf-8")
    a = '    told = state.get("off_list") or [] if task == "fix" else []\n'
    b = '    told = (state.get("off_list") or []) if task == "fix" else []\n'
    assert t.count(a) == 1
    f.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    f = Path("tests/test_factory_loop.py"); t = f.read_text(encoding="utf-8")
    a = '''    is told again."""
        root = _change(tmp_path)
        folder = _escalated(root)'''
    b = '''    is told again."""
        root = _change(tmp_path, stage="test")
        folder = _escalated(root)'''
    assert t.count(a) == 1
    f.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "read_only_list_refuses or off_list or told or naming_the_base or one_fix or tells_nothing" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    .........                                                                [100%]
    9 passed, 245 deselected in 5.62s

### Call 61

Command:
    uv run --group dev pytest -q tests/test_land.py -k "precheck" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .............                                                            [100%]
    13 passed, 337 deselected in 12.61s

### Call 62

Command:
    echo $SDLC_CPUS; uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_modules.py tests/test_prompts.py tests/test_windows.py 2>&1 | tail -8; ls tests | grep -i prompt
Exit: 0
Stages: 0 0
Output:
    1
    E         Extra items in the left set:
    E         ('fix', 'checks')
    E         Use -v to get more diff

    tests/test_prompts.py:859: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    1 failed, 710 passed in 49.24s
    prompts
    test_prompt_paths.py
    test_prompts.py

### Call 63

Command:
    sed -n 800,870p tests/test_prompts.py; ls tests/prompts | head; ls tests/prompts | grep fix
Exit: 0
Stages: 0 0
Output:
        assert not set(factory.SESSION_PROMPTS) & set(factory.PROMPT_PARTS)
        for name in factory.PROMPT_PARTS:
            assert not isinstance(factory._prompt_file(name), str), name


    def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
        """A copy of the prompts folder with `old` in `name`'s file replaced by `new`, read in place
        of the plugin's own."""
    approve-autopilot.txt
    approve-checks-base.txt
    approve-defaults-bare.txt
    approve-defaults-closes.txt
    approve-defaults-sensitive.txt
    approve-defaults.txt
    approve-directed.txt
    approve-exhausted.txt
    approve-irreversible.txt
    approve-person.txt
    fix.txt
    patch-fix.txt

### Call 64

Command:
    grep -n "^CASES\|\"fix\"\|def _render\|def _setup_\|SETUPS\|def _case" tests/test_prompts.py | head -20; cat tests/prompts/fix.txt
Exit: 0
Output:
    612:CASES: dict[str, Callable[[Case], str]] = {
    630:    "fix": lambda c: c.task(_state(next="fix", round=2), "fix", "builder"),
    750:def _render(name: str, tmp_path: Path, monkeypatch) -> str:
    1039:        "fix": c.task(_state(next="fix", round=2), "fix", "builder"),
    1070:    for task, name in {"build": "build", "upgraded": "build-upgraded", "fix": "fix",
    The gate failed on round 2: read .sdlc/work/008-reopen-drafts/build/round-2.gate.md, fix what it shows, then report.

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.

### Call 65

Command:
    sed -n 600,640p tests/test_prompts.py; sed -n 740,790p tests/test_prompts.py; grep -n "def _state" -A20 tests/test_prompts.py | head -30; sed -n 1030,1080p tests/test_prompts.py
Exit: 0
Output:
    @needs_files
    def test_a_ledger_with_no_version_sends_todays_prompt(tmp_path, monkeypatch) -> None:
        """274 R5: a ledger whose decided lines carry no version sends the build, upgraded, fix and
        rework prompts as their recorded copies have them, and the restart and decided ones naming no
        version."""
        c = Case(tmp_path, monkeypatch)
        c.ledger = [{**VERSIONED[0], "answer": "approved", "version": None}]
        told = _builder_prompts(c)
        for task, name in {"build": "build", "upgraded": "build-upgraded", "fix": "fix",
                           "rework": "rework"}.items():  # fmt: skip
            recorded = (RECORDED / f"{name}.txt").read_text(encoding="utf-8")
            assert _marked(told[task], c.root) == recorded, task
        assert "VERSION" not in told["restart"] + told["decided"]


    @needs_files
    def test_a_version_mismatch_reaches_one_reviewer_as_a_change(tmp_path, monkeypatch) -> None:
        """274 R7: with a mismatch, `code` is told when it reviews the round, else the first expected
        reviewer in `REVIEWERS` order; no other reviewer is, and a round with none is unchanged."""

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_prompts.py"); t = f.read_text(encoding="utf-8")
    a = '''    "fix": lambda c: c.task(_state(next="fix", round=2), "fix", "builder"),
        "review": lambda c'''
    b = '''    "fix": lambda c: c.task(_state(next="fix", round=2), "fix", "builder"),
        "fix-checks": lambda c: c.task(
            _state(next="fix", round=2, gate={"current": "FAIL"}, off_list=OFF_LIST), "fix", "builder"
        ),
        "review": lambda c'''
    assert t.count(a) == 1
    t = t.replace(a, b)
    a = "def _autopilot(c: Case, task: str, state: dict, role: str) -> str:"
    b = '''# A check the read-only list refuses (652 R6), as `verdicts` gives it in `off_list`.
    OFF_LIST = [{"name": "Joined", "command": "tr -s '[:space:]' ' ' < README.md |\\n  grep -qF 'a b'",
                 "why": "`<` outside single quotes"}]  # fmt: skip


    ''' + a
    assert t.count(a) == 1
    t = t.replace(a, b)
    f.write_text(t, encoding="utf-8", newline="\n")
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "matches_its_recorded_copy and fix-checks" 2>&1 | tail -2; cat tests/prompts/fix-checks.txt; uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[fix-checks]
    1 failed, 114 deselected in 0.10s
    The gate failed on round 2: read .sdlc/work/008-reopen-drafts/build/round-2.gate.md, fix what it shows, then report.

    These acceptance checks in .sdlc/work/008-reopen-drafts/checks.md hold a command the read-only list refuses, so the factory can't run them before the landing and the person must: Joined: `tr -s '[:space:]' ' ' < README.md | grep -qF 'a b'`,

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot............................................                              [100%]
    115 passed in 0.88s

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text(encoding="utf-8")
    a = """f"{c['name']}: `{' '.join(c['command'].split())}`, {c['why']}" for c in off"""
    b = """f"{c['name']}, `{' '.join(c['command'].split())}`: {c['why']}" for c in off"""
    assert t.count(a) == 1
    f.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "matches_its_recorded_copy and fix-checks" 2>&1 | tail -1; sed -n 3p tests/prompts/fix-checks.txt; uv run --group dev pytest -q tests/test_prompts.py tests/test_prompt_paths.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 failed, 114 deselected in 0.35s
    These acceptance checks in .sdlc/work/008-reopen-drafts/checks.md hold a command the read-only list refuses, so the factory can't run them before the landing and the person must: Joined, `tr -s '[:space:]' ' ' < README.md | grep -qF 'a b'`:
    118 passed in 2.97s

### Call 68

Command:
    git grep -n "tr -s\|tr … <\|joins lines first\|join the file's whitespace" -- ':!*.sdlc/work/*' | grep -v "^tests/test_train.py\|^tests/test_acceptance.py\|tests/test_factory_loop.py\|tests/prompts" ; grep -n "| \`fix\`" plugins/factory/README.md
Exit: 0
Output:
    docs/REFERENCE.md:2057:`.md` file line by line, which a rewrap fails or, negated, can't fail: join the file's whitespace
    docs/REFERENCE.md:2058:first, `tr -s '[:space:]' ' ' < <file> | grep -qF '…'`. `/sdlc:ship` lists them after the gate, shows each
    tests/fixtures/evidence-561-behaviour.evidence.md:79:    flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md)
    tests/fixtures/evidence-561-behaviour.evidence.md:81:    sed -n '/^## Step 5/,/^## Step 6/p' skills/setup/SKILL.md | tr -s '[:space:]' ' ' | grep -qF 'they are committed before the config is written' && echo ok5 || echo MISS5
    tests/test_land.py:5828:    rule = next(ln for ln in template.splitlines() if "joins lines first" in ln)
    tests/test_prompts.py:608:OFF_LIST = [{"name": "Joined", "command": "tr -s '[:space:]' ' ' < README.md |\n  grep -qF 'a b'",
    1002:| `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop` | `AGENT_TIMEOUT`, twice a round |
    1072:| `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |

### Call 69

Command:
    sed -n 5815,5845p tests/test_land.py; sed -n 2045,2070p docs/REFERENCE.md
Exit: 0
Output:
    commit the change's own work sits on: its merge base with the base branch, or, while a landing
    train has it stacked, the commit below its own, which the factory passes as
    `accept --base <commit>` (refused unless it is an ancestor of `HEAD`). With no base found the
    variable is unset. A check that compares with where the change began names `"$SDLC_BASE"`; one
    whose command names `merge-base` is warned about (the `warnings` of `checks`, `accept` and the
    landing's question) and runs as before, as is one that greps a phrase of two or more words in a
    `.md` file line by line, which a rewrap fails or, negated, can't fail: join the file's whitespace
    first, `tr -s '[:space:]' ' ' < <file> | grep -qF '…'`. `/sdlc:ship` lists them after the gate, shows each
    command, then runs `accept`, which no skill and no setup allow rule ever pre-approves: an agent may
    have written them, so a person sees them and answers the prompt. A factory build differs: its
    `precheck` runs a change's acceptance checks under the build's yes, only when every command is on the
    read-only list, and holds them for the landing otherwise (`plugins/factory/README.md`). Checks
    that passed there, on the build as it stands, are no risk signal at the landing, so they alone
    never keep a batch from approving itself; the train still runs them again as stacked. A failing
    check stops ship like a failing gate. The file reaches history and the change's issue with the folder; a check that can't
    run (looking at a rendered page) is written in `notes.md` instead.

    Ship's review writes what it found to `.sdlc/work/NNN-slug/findings.md`, after every run, one
    that stops on an Important finding included: the one file, besides bringing the branch up to date,
    ship writes before it asks, since it holds no decision and the next run rewrites it. Each finding

### Call 70

Command:
    uv run --group dev pytest -q tests/test_land.py -k "test_the_checks_rule or merge_base or 605 or phrase" 2>&1 | tail -3; grep -n "joins lines first" -B25 tests/test_land.py | grep "def test"
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed, 348 deselected in 1.06s
    5823-def test_a_check_joining_lines_survives_a_rewrap(tmp_path, capsys) -> None:

### Call 71

Command:
    sed -n 5845,5860p tests/test_land.py
Exit: 0
Output:
        code = sdlc.cmd_accept(tree, "001")
        out = json.loads(capsys.readouterr().out)
        passed = {c["name"]: c["passed"] for c in out["checks"]}
        assert passed == {"Joined": True, "One line": False}, out
        assert code == 1


    def _pass_behaviour(folder: Path, n: int) -> None:
        (folder / "reviews" / f"land-{n}" / "behaviour.md").write_text(
            _verdict("behaviour"), encoding="utf-8"
        )
        _recorded(folder / "reviews" / f"land-{n}" / "behaviour.md")


    def _agents_sections(text: str) -> list[str]:
        """findings.md's sections a factory role raised, as written."""

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_land.py"); t = f.read_text(encoding="utf-8")
    a = '''    """289 R15: on a prose file whose phrase a rewrap split across two lines, the check written to
        the template's rule (its own example, joining lines first) passes through the runner `sdlc.py
        accept` uses, and the single-line grep of the same phrase fails: the rule does what it says."""
        template = (ROOT / "templates" / "checks.md").read_text(encoding="utf-8")
        rule = next(ln for ln in template.splitlines() if "joins lines first" in ln)
        example = re.search(r"\\((tr .+?)\\)", rule).group(1)
        phrase = "a phrase that wraps"
        joined = example.replace("<file>", "NOTES.md").replace("…", phrase)
    '''
    b = '''    """289 R15, 652 R1: on a prose file whose phrase a rewrap split across two lines, the check
        written to the template's rule (its own phrase example, whitespace a class) passes through the
        runner `sdlc.py accept` uses, and the single-line grep of the same phrase fails: the rule does
        what it says."""
        template = (ROOT / "templates" / "checks.md").read_text(encoding="utf-8")
        rule = next(ln for ln in template.splitlines() if "a rewrap can split" in ln)
        example = re.search(r"`(grep -qzE .+?)`", rule).group(1)
        phrase = "a phrase that wraps"
        joined = example.replace("<file>", "NOTES.md").replace(
            "a[[:space:]]+b", phrase.replace(" ", "[[:space:]]+")
        )
    '''
    assert t.count(a) == 1, "nf"
    f.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "survives_a_rewrap" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 349 deselected in 0.65s

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("docs/REFERENCE.md"); t = f.read_text(encoding="utf-8")
    a = """`.md` file line by line, which a rewrap fails or, negated, can't fail: join the file's whitespace
    first, `tr -s '[:space:]' ' ' < <file> | grep -qF '…'`. `/sdlc:ship` lists them after the gate, shows each"""
    b = """`.md` file line by line, which a rewrap fails or, negated, can't fail: grep the file whole, its
    whitespace a class, `grep -qzE 'a[[:space:]]+b' <file>`. `/sdlc:ship` lists them after the gate, shows each"""
    assert t.count(a) == 1
    t = t.replace(a, b)
    a = """read-only list, and holds them for the landing otherwise (`plugins/factory/README.md`). Checks"""
    b = """read-only list, and holds them for the landing otherwise (`plugins/factory/README.md`); a check
    off the list, but one naming `"$SDLC_BASE"`, is first sent back to its builder in the round, to
    rewrite in a shape the list passes, which the checks template prescribes. Checks"""
    assert t.count(a) == 1
    t = t.replace(a, b)
    f.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n "precheck" plugins/factory/README.md | head -30
Exit: 0
Stages: 0 0
Output:
    288:  build's `precheck`, or a far-behind change's, whose bring-up moved it), each behind its own
    583:  `precheck` or `accept` the same; an agent one slot
    604:  for the retrospective's gate figures, and an agent's cost row and a precheck's ready wait start
    608:  the machine's slots, and a `precheck` or `accept` refuses, these three leaving no record. An
    629:  step's measure down, but for an `accept` or `precheck` whose every check ran and gave an exit,
    735:  wins them. A waiting step (a gate, a `check`, a `precheck` or `accept`, an agent session or, per
    740:  gate, a `check`, a `precheck`, an agent, a hand gate). Each step ahead claims the free slots it
    776:  factory removes a dead hold. A step that waited (a gate, a `check`, a `precheck`, an `accept`,
    1015:| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read-only list, else held, an
    1506:  runs/ready-waits.jsonl        what the change waited on once ready, precheck's rows, and a
    1567:                                agent, gate, check, precheck, tell, move, amend, rewrite,
    1577:`check` and `precheck` holds a busy lock, `sdlc-factory-busy-<change>.<token>.lock`, for its whole
    1997:`precheck`, `handback`, `done` or `stop`, each a row of *The loop's states*); a busy host's park,
    2039:checks cleared before a change leaves its build (`precheck`, run only when every command is on the
    2079:vouched `RERUN:` line, so the loop names the step again. A gate, check, precheck, landing or patch
    2177:  `precheck` rows and its handback row, which close reads from the branch for `wait_handed`
    2199:  each `agent`, `gate`, `check` and `precheck` holds there for its life (`BUSY_GLOB`, tried

### Call 74

Command:
    sed -n 2030,2050p plugins/factory/README.md; sed -n 855,870p plugins/factory/README.md; sed -n 1000,1004p plugins/factory/README.md
Exit: 0
Output:
    - **Weighed before reworked.** After each round with a `CHANGES` verdict, the `arbiter` weighs
      every `- CHANGE:` against the code and keeps or drops it, with why. The builder reworks only what
      it keeps; `/sdlc:ship` shows what it dropped.
    - **Later rounds read the rework.** After every builder report, `factory.py snapshot` hashes what
      the build left, so a reviewer back for round 2 reads the paths the rework changed and the kept
      changes, never raises a settled point again, and files a problem in code the change didn't
      touch as `- PREEXISTING:`, carried to `notes.md` for ship, never reworked here. A finding may
      open with its pass (`[correctness]`, `[contract]`, `[cost]` or `[context]`; without one, the
      security reviewer's is contract and every other's correctness), and the code, security and test
      reviewers list their nits as `- NIT:` lines under `## Notes`, never verified, each weighed
      `{<theme> <cost> <value>}` by the process doc's rubric. The script disposes of each by its
      weights: an `S` with `med` value goes to the builder with a rework that runs anyway (never one
      of its own), an `L` or a `high` value is carried to `notes.md`, and an unweighed nit is only
      recorded. Each reviewer back for a later round is named the nits it raised before, to raise
      again word for word any still true, and a role's nits are filed from its last round only: one
    | `build` | `build` | the builder's report, `build/round-<N>.md` | `AGENT_TIMEOUT` |
    | `gate` | `build` | the gate's attempt, green, red, or a busy answer that parks it | `GATE_TIMEOUT` (30 minutes) plus `SLOT_WAIT` (an hour) |
    | `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop` | `AGENT_TIMEOUT`, twice a round |
    | `review` | `build` | every reviewer's reply for the round | `AGENT_TIMEOUT`, the reviewers together |
    | `arbitrate` | `build` | the arbiter's `verified.md` | `AGENT_TIMEOUT` |

### Call 75

Command:
    grep -n "fix" tests/test_factory_park.py | head; grep -rn "\"| \`fix\`\|'| \`fix\`" tests/ | head
Exit: 0
Stages: 1 0
Output:
    36:@pytest.fixture(autouse=True)

### Call 76

Command:
    sed -n 1383,1400p plugins/factory/README.md; grep -n "most\|held for the landing\|held, " plugins/factory/README.md | grep -i "check" | head
Exit: 0
Stages: 0 0 0
Output:
    ```
    .sdlc/work/NNN-slug/
      build/round-<N>.md            the builder's reports, each ending with its ## Evidence
      build/round-<N>.evidence.md   what each builder session ran, from its own stream: a ## Run
                                    section a run, each shell call's command, exit and output's tail;
                                    build/round-<N>.behaviour.evidence.md and build/land-<n>…
                                    likewise for the behaviour check's and the landing's replies,
                                    each read only while the records ledger vouches for it
      build/round-<N>.files         what each round's build left, hashed by path
      build/round-<N>.answered.md   ANSWERED: lines and the report's REPORT: hash, for a round only
                                    answers wrote; read only while the records ledger vouches for it
      build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines, SKIP: none or UNREAD: <why>: the
                                    skips a run's first report laid out, written beside it by agent
                                    --task build alone; read at the light depth, only while the
                                    records ledger vouches for it
      build/round-<N>.directed.md   DIRECTED: lines, each direction (R<k>) or answer asked again
                                    (D<k>) sent to the builder in round N; read only while the
                                    records ledger vouches for it
    1015:| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read-only list, else held, an
    1805:The core keys that most decide how a run goes (`[commands] check`, `round_check` and

### Call 77

Command:
    grep -n "  runs/parked.md\|  runs/edited.md\|  runs/mended " plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    1406:  runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
    1443:  runs/mended                   the mends and reasks agent filed, <role> <round> for a build's
    1455:  runs/edited.md                EDITED: decisions.md, spec.md, runs/unrecorded or runs/unrun,

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/README.md"); t = f.read_text(encoding="utf-8")
    reps = [
    ("""                                (D<k>) sent to the builder in round N; read only while the
                                    records ledger vouches for it
    """, """                                (D<k>) sent to the builder in round N; read only while the
                                    records ledger vouches for it
      build/round-<N>.off-list.md   one JSON line a check the read-only list refuses, its name,
                                    command and why, none naming "$SDLC_BASE": written by snapshot,
                                    removed when none is; read only while the ledger vouches for it
    """),
    ("""  runs/parked.md                PARKED: gate,""", """  runs/checks-told              TOLD: <round> <digest> lines, each off-list check a fix told
                                    the builder, by its name and command; vouched, and read from the
                                    newest restart's round on, so a fresh session is told again
      runs/parked.md                PARKED: gate,"""),
    ("""| `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop` | `AGENT_TIMEOUT`, twice a round |""",
     """| `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop`; it also answers the round's checks off the read-only list, before the gate, once a check | `AGENT_TIMEOUT`, twice a round |"""),
    ("""- **Later rounds read the rework.** After every builder report, `factory.py snapshot` hashes what
      the build left, so""", """- **Later rounds read the rework.** After every builder report, `factory.py snapshot` hashes what
      the build left, and records the acceptance checks the read-only list refuses, but one naming
      `"$SDLC_BASE"`, in `build/round-<N>.off-list.md`, which the loop's `fix` sends the builder once
      a check before the gate, to rewrite in a shape the list passes or say why none can; and so"""),
    ("""read-only list, else held, an attempt recorded either way and never a landing step, so the""",
     """read-only list, else held, though most such checks are told to the builder first, `fix`, and
    rewritten onto it; an attempt recorded either way and never a landing step, so the"""),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:60]
        t = t.replace(a, b)
    f.write_text(t, encoding="utf-8", newline="\n")
    f = Path("plugins/factory/skills/build/SKILL.md"); t = f.read_text(encoding="utf-8")
    a = "   - **`fix`**: the gate is red on the round's build; the builder is sent its record.\n"
    b = ("   - **`fix`**: the gate is red on the round's build, or its acceptance checks are off the\n"
         "     read-only list (`off_list`); the builder is sent the gate's record or the off-list checks.\n")
    assert t.count(a) == 1
    f.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    sed -n 856,864p plugins/factory/README.md
Exit: 0
Output:
    - **Weighed before reworked.** After each round with a `CHANGES` verdict, the `arbiter` weighs
      every `- CHANGE:` against the code and keeps or drops it, with why. The builder reworks only what
      it keeps; `/sdlc:ship` shows what it dropped.
    - **Later rounds read the rework.** After every builder report, `factory.py snapshot` hashes what
      the build left, and records the acceptance checks the read-only list refuses, but one naming
      `"$SDLC_BASE"`, in `build/round-<N>.off-list.md`, which the loop's `fix` sends the builder once
      a check before the gate, to rewrite in a shape the list passes or say why none can; and so a reviewer back for round 2 reads the paths the rework changed and the kept
      changes, never raises a settled point again, and files a problem in code the change didn't
      touch as `- PREEXISTING:`, carried to `notes.md` for ship, never reworked here. A finding may

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/README.md"); t = f.read_text(encoding="utf-8")
    a = """- **Later rounds read the rework.** After every builder report, `factory.py snapshot` hashes what
      the build left, and records the acceptance checks the read-only list refuses, but one naming
      `"$SDLC_BASE"`, in `build/round-<N>.off-list.md`, which the loop's `fix` sends the builder once
      a check before the gate, to rewrite in a shape the list passes or say why none can; and so a reviewer back for round 2 reads the paths the rework changed and the kept"""
    b = """- **Checks written to run unattended.** After every builder report, `factory.py snapshot` also
      records the acceptance checks the read-only list refuses, but one naming `"$SDLC_BASE"`, in
      `build/round-<N>.off-list.md`. The loop's `fix` sends them to the builder once a check, before
      the gate, to rewrite in a shape the list passes or say in its report why none can; a check still
      off the list after that is held by the precheck for the person, as before.
    - **Later rounds read the rework.** After every builder report, `factory.py snapshot` hashes what
      the build left, so a reviewer back for round 2 reads the paths the rework changed and the kept"""
    assert t.count(a) == 1
    f.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    git diff -U0 plugins/factory/README.md | grep "^+" | awk '{ if (length($0) > 101) print "LONG: " $0 }'
Exit: 0
Stages: 0 0 0
Output:
    LONG: +| `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop`; it also answers the round's checks off the read-only list, before the gate, once a check | `AGENT_TIMEOUT`, twice a round |

### Call 80

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text(encoding="utf-8")
    reps = [
    ("""    written, so a green `check` that ran on it is then taken as the round's gate attempt, `gate`
        in what it prints saying so, or why not (`take_check()`, 559).\"\"\"""",
    """    written, so a green `check` that ran on it is then taken as the round's gate attempt, `gate`
        in what it prints saying so, or why not (`take_check()`, 559); and the round's checks off the
        read-only list are recorded then, named in `off_list` (`record_off_list()`, 652 R4).\"\"\""""),
    ("""    filed, with the vouched `runs/edited.md` (`session_edits()`).\"\"\"""",
    """    filed, with the vouched `runs/edited.md` (`session_edits()`). A filed `fix` that was sent the
        round's off-list checks adds their told lines to the vouched `runs/checks-told`
        (`record_told()`, 652 R6), named in `told`.\"\"\""""),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:50]
        t = t.replace(a, b)
    f.write_text(t, encoding="utf-8", newline="\n")
    f = Path("plugins/factory/scripts/run_state.py"); t = f.read_text(encoding="utf-8")
    a = """directed records (`build/round-<N>.directed.md`, each direction of the person's and each answer a
    builder asked again, as sent), and the clock"""
    b = """directed records (`build/round-<N>.directed.md`, each direction of the person's and each answer a
    builder asked again, as sent), the vouched off-list record of the built round
    (`build/round-<N>.off-list.md`) and the vouched told lines (`runs/checks-told`) that say which of
    its checks the builder's session was already sent (`_off_list()`, 652), and the clock"""
    assert t.count(a) == 1
    f.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format --check plugins/factory/scripts scripts tests
Exit: 1
Output:
       |

    E501 Line too long (102 > 100)
        --> tests/test_factory_loop.py:3389:101
         |
    3389 | # ---------------------------------------------------------------- checks off the read-only list (652)
         |                                                                                                     ^^

    E501 Line too long (101 > 100)
        --> tests/test_factory_loop.py:3411:101
         |
    3409 |     """652 R4: `snapshot` writes `build/round-<N>.off-list.md`, vouched, naming each check the
    3410 |     read-only list refuses with its command and why, leaving out an on-list check and one naming
    3411 |     `"$SDLC_BASE"`; a rewrite onto the list removes it, and so does a `checks.md` that won't read."""
         |                                                                                                     ^
    3412 |     root = _change(tmp_path)
    3413 |     folder = root / ".sdlc" / "work" / NAME
         |

    Found 4 errors.

### Call 81

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(p, pairs):
        f = Path(p); t = f.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (p, a[:50]); t = t.replace(a, b)
        f.write_text(t, encoding="utf-8", newline="\n")
    rep("plugins/factory/scripts/factory.py", [(
    """    told = (state.get("off_list") or []) if task == "fix" else []
        if told and record_told(root, folder, state["round"], [(c["name"], c["command"]) for c in told]):
            out["told"] = [c["name"] for c in told]
    """,
    """    told = (state.get("off_list") or []) if task == "fix" else []
        pairs = [(c["name"], c["command"]) for c in told]
        if told and record_told(root, folder, state["round"], pairs):
            out["told"] = [c["name"] for c in told]
    """)])
    rep("plugins/factory/scripts/run_state.py", [(
    """its checks the builder's session was already sent (`_off_list()`, 652), and the clock only for a park, as `now`, which its caller may give
    """, """its checks the builder's session was already sent (`_off_list()`, 652), and the clock only for
    a park, as `now`, which its caller may give
    """)])
    rep("tests/test_factory_loop.py", [
    ("# ---------------------------------------------------------------- checks off the read-only list (652)",
     "# ---------------------------------------------------------------- checks off the list (652)"),
    ("""    read-only list refuses with its command and why, leaving out an on-list check and one naming
        `"$SDLC_BASE"`; a rewrite onto the list removes it, and so does a `checks.md` that won't read.\"\"\"""",
    """    read-only list refuses with its command and why, leaving out an on-list check and one naming
        `"$SDLC_BASE"`; a rewrite onto the list removes it, as does a `checks.md` that won't read.\"\"\""""),
    ])
    EOF
    sed -n 14,34p plugins/factory/scripts/run_state.py
Exit: 0
Output:
    `factory.py`'s, since it reads them too. It decides from the rounds alone, reading no state file
    but `runs/mended`, the vouched `runs/parked.md`, the vouched `runs/edited.md` (an agent's edit of
    `decisions.md` or `spec.md`, a stop), the vouched `runs/stopped-by-person.md` (a session the
    person stopped, a stop until `rerun` spends it, 629), the vouched `runs/unrun` (a reviewer reply
    whose session couldn't run its commands for the machine's room, never counted, 419), the vouched
    `build/land-accept.md` and whether `checks.md` exists (whether
    `precheck` has recorded an attempt on the build as it stands, `prechecked()`, 308), the vouched
    answered records (`build/round-<N>.answered.md`) and the vouched
    directed records (`build/round-<N>.directed.md`, each direction of the person's and each answer a
    builder asked again, as sent), the vouched off-list record of the built round
    (`build/round-<N>.off-list.md`) and the vouched told lines (`runs/checks-told`) that say which of
    its checks the builder's session was already sent (`_off_list()`, 652), and the clock only for
    a park, as `now`, which its caller may give
    (222 R7); and git alone for whether the checkout changes the register (`register_problems()`,
    412). It writes nothing, and runs no process but the `git` calls `factory._git` makes for it:
    never `claude`, never a host's command.

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is `loop_state` or only code here calls it; anything `factory.py` or `landing.py`
    also calls stays there. So `factory.py` keeps every constant, regex and path this code reads

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/run_state.py"); t = f.read_text(encoding="utf-8")
    a = """its checks the builder's session was already sent (`_off_list()`, 652), and the clock only for
    a park, as `now`, which its caller may give
    (222 R7); and git"""
    b = """its checks the builder's session was already sent (`_off_list()`, 652), and the clock only for
    a park, as `now`, which its caller may give (222 R7); and git"""
    assert t.count(a) == 1
    f.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format --check plugins/factory/scripts scripts tests
Exit: 1
Output:
    E501 Line too long (137 > 100)
      --> plugins/factory/scripts/run_state.py:27:101
       |
    25 | … lines (`runs/checks-told`) that say which of
    26 | …_off_list()`, 652), and the clock only for
    27 | …; and git alone for whether the checkout changes the register (`register_problems()`,
       |                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    28 | … `git` calls `factory._git` makes for it:
    29 | …
       |

    Found 1 error.

### Call 83

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format --check plugins/factory/scripts scripts tests
Exit: 1
Output:
    E501 Line too long (138 > 100)
      --> plugins/factory/scripts/run_state.py:28:101
       |
    26 | …off_list()`, 652), and the clock only for
    27 | … and git alone for whether the checkout
    28 | … writes nothing, and runs no process but the `git` calls `factory._git` makes for it:
       |                                                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    29 | …
       |

    Found 1 error.

### Call 84

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format --check plugins/factory/scripts scripts tests && uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_modules.py tests/test_prompts.py tests/test_factory_loop.py tests/test_defaults.py tests/test_acceptance.py tests/test_skills.py 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    242 files already formatted
    =========================== short test summary info ============================
    FAILED tests/test_acceptance.py::test_a_check_with_both_shapes_gets_one_warning_naming_both
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    2 failed, 1484 passed in 104.08s (0:01:44)

### Call 85

Command:
    uv run --group dev pytest -q tests/test_acceptance.py::test_a_check_with_both_shapes_gets_one_warning_naming_both tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets 2>&1 | grep -E "^E |^>" | head -12
Exit: 0
Stages: 1 0 0
Output:
    >       assert "git merge-base" in warning and "tr -s '[:space:]' ' '" in warning, warning
    E       AssertionError: checks.md: ## Both: names git merge-base, which takes in the changes below it once a landing train stacks the change, so it can fail as stacked: compare against "$SDLC_BASE", the commit the change's own work sits on;
    E       assert ('git merge-base' in "checks.md: ## Both: names git merge-base, which takes in the changes below it once a landing train stacks the change,...an fail it, or, negated, it can't fail: grep the file whole, its whitespace a class
    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    E           AssertionError: sdlc-factory:build's SKILL.md is 31763 bytes, past its 31700
    E           assert 31763 <= 31700

### Call 86

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/skills/build/SKILL.md"); t = f.read_text(encoding="utf-8")
    a = ("   - **`fix`**: the gate is red on the round's build, or its acceptance checks are off the\n"
         "     read-only list (`off_list`); the builder is sent the gate's record or the off-list checks.\n")
    b = "   - **`fix`**: a red gate, or checks off the read-only list; the builder is sent the gate's record or the off-list checks.\n"
    b = ("   - **`fix`**: the gate is red, or checks are off the read-only list; the builder is sent the\n"
         "     gate's record or the off-list checks.\n")
    print(len(a.encode()), len(b.encode()), len("   - **`fix`**: the gate is red on the round's build; the builder is sent its record.\n"))
    assert t.count(a) == 1
    t = t.replace(a, b)
    f.write_text(t, encoding="utf-8", newline="\n")
    print(len(t.encode()))
    f = Path("tests/test_acceptance.py"); t = f.read_text(encoding="utf-8")
    a = """    assert "git merge-base" in warning and "tr -s '[:space:]' ' '" in warning, warning"""
    b = """    assert "git merge-base" in warning and "grep -qzE 'a[[:space:]]+b'" in warning, warning"""
    assert t.count(a) == 1
    f.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_acceptance.py::test_a_check_with_both_shapes_gets_one_warning_naming_both tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    187 138 86
    31714
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 1 passed in 1.22s

### Call 87

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/skills/build/SKILL.md"); t = f.read_text(encoding="utf-8")
    a = ("   - **`fix`**: the gate is red, or checks are off the read-only list; the builder is sent the\n"
         "     gate's record or the off-list checks.\n")
    b = ("   - **`fix`**: a red gate, or checks off the read-only list; the builder is sent the gate's\n"
         "     record or the off-list checks.\n")
    print(len(b.encode()))
    assert t.count(a) == 1
    t = t.replace(a, b)
    f.write_text(t, encoding="utf-8", newline="\n")
    print(len(t.encode()))
    EOF
Exit: 0
Output:
    129
    31705

### Call 88

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/skills/build/SKILL.md"); t = f.read_text(encoding="utf-8")
    a = ("   - **`fix`**: a red gate, or checks off the read-only list; the builder is sent the gate's\n"
         "     record or the off-list checks.\n")
    b = ("   - **`fix`**: a red gate, or checks off the read-only list; the builder is sent its record\n"
         "     or the off-list checks.\n")
    assert t.count(a) == 1
    t = t.replace(a, b)
    f.write_text(t, encoding="utf-8", newline="\n")
    print(len(t.encode()))
    EOF
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    31698
    709 passed in 15.08s

### Call 89

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -20
Exit: 0
Stages: 0 0
Output:
    {
      "base": "manifest",
      "version": {
        "manifest": "2.2.0",
        "plugin": "2.2.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended/guide/review.md"
        },

### Call 90

Command:
    grep -cF 'tr -s' docs/REFERENCE.md templates/checks.md plugins/factory/agents/builder.md scripts/sdlc.py
Exit: 0
Output:
    docs/REFERENCE.md:0
    templates/checks.md:0
    plugins/factory/agents/builder.md:0
    scripts/sdlc.py:0

### Call 91

Command:
    cat > /tmp/652-onlist.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    root = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("f", root / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    print(f.off_list_checks(root, root / ".sdlc/work/652-checks-written-to-run-unattended"))
    EOF
    uv run --group dev python /tmp/652-onlist.py "$PWD"; uv run --quiet --script scripts/sdlc.py accept 652 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], [(c['name'], c['passed']) for c in d['checks']], d.get('warnings'))"
Exit: 0
Stages: 0 0
Output:
    []
    True [('The builder is told its checks must pass the read-only list', True), ('The docs name the off-list tell and no tr shape', True)] ["checks.md: ## The docs name the off-list tell and no tr shape: greps a phrase in a .md file line by li

### Call 92

Command:
    uv run --group dev python /tmp/652-onlist.py "$PWD"; uv run --quiet --script scripts/sdlc.py accept 652 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], [(c['name'], c['passed']) for c in d['checks']], d.get('warnings'))"
Exit: 0
Stages: 0 0
Output:
    []
    True [('The builder is told its checks must pass the read-only list', True), ('The docs name the off-list tell and no tr shape', True)] []

### Call 93

Command:
    uv run --group dev pytest -q tests/test_defaults.py::test_the_checks_templates_shapes_pass_the_read_only_list 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: tr -s 'token' < README.md
    E           assert 'tr ' not in "tr -s 'token' < README.md"
    E

### Call 94

Command:
    uv run --group dev pytest -q tests/test_defaults.py::test_the_prescribed_check_shapes_behave 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert (False)
    E        +  where False = <function test_the_prescribed_check_shapes_behave.<locals>.runs at 0x10b811440>("grep -qzE 'a[[:blank:]]+b' <file>", 'split.md')
    1 failed in 0.06s

### Call 95

Command:
    sed -i.bak 's/| grep -qx 0" in s/| grep -qvx 1" in s/' /dev/null 2>/dev/null; uv run --group dev pytest -q tests/test_defaults.py::test_the_prescribed_check_shapes_behave 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       ValueError: not enough values to unpack (expected 1, got 0)
    1 failed in 0.05s

### Call 96

Command:
    uv run --group dev pytest -q tests/test_defaults.py::test_the_prescribed_check_shapes_behave 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.08s

### Call 97

Command:
    uv run --group dev pytest -q tests/test_defaults.py::test_the_prescribed_check_shapes_behave 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert (not True)
    E        +  where True = <function test_the_prescribed_check_shapes_behave.<locals>.runs at 0x109321440>("grep -cF 'x' <file> | grep -qx 0; true", 'held.md')
    1 failed in 0.07s

### Call 98

Command:
    git diff templates/checks.md | grep "^[-+]<"; uv run --group dev pytest -q tests/test_defaults.py -k "shapes or checks or template" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    -<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>
    +<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, `grep -qF 'token' <file>`; a phrase a rewrap can split, `grep -qzE 'a[[:space:]]+b' <file>`; or an absence, `grep -cF 'x
    63 passed, 68 deselected in 0.19s

### Call 99

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "read_only_list_refuses or naming_the_base" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0 == 0 and ['Joined', 'Unchanged'] == ['Joined']
    E       assert ('fix' == 'gate'
    2 failed, 1 passed, 251 deselected in 1.13s

### Call 100

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "read_only_list_refuses" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0 == 0 and [] == []
    1 failed, 253 deselected in 0.61s

### Call 101

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "reads_fix_before" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('gate', 1) == ('fix', 1)
    1 failed, 253 deselected in 0.53s

### Call 102

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "restarted_run_is_told" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('review', 4) == ('fix', 4)
    1 failed, 253 deselected in 0.47s

### Call 103

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "told_once_and_the_run_goes_on" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
            assert "The gate failed" not in prompt, prompt
    E       assert ('fix' == 'gate'
    1 failed, 253 deselected in 0.97s

### Call 104

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "told_once_and_the_run_goes_on or one_fix" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('Joined' in '\n\nA full run of the suite, when you want one, is `uv run --quiet --script <path-to-clone>/....orktrees/652-checks-written-to-run-unattended/plugins/factory/scripts/factory.py check 008`
    >       assert "The gate failed on round 1" in prompt and "Joined" in prompt, prompt
    E       AssertionError: The gate failed on round 1: read .sdlc/work/008-reopen-drafts/build/round-1.gate.md, fix what it shows, then report.
    E       assert ('The gate failed on round 1' in 'The gate failed on round 1: read .sdlc/work/008-reopen-drafts/build/round-1.gate.md, fix what it shows, then report.\...orktrees/652-checks-written-to-run-unattended/plugins/factory/scripts/f

### Call 105

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "told_once_and_the_run_goes_on" 2>&1 | grep -E "^E  .*assert|^E  .*Key|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'told'
    1 failed, 253 deselected in 0.74s

### Call 106

Command:
    grep -n 'out\["told"\] == \["Joined"\]' tests/test_factory_loop.py
Exit: 0
Output:
    3487:    assert code == 0 and out["told"] == ["Joined"], out
    3516:    assert code == 0 and out["told"] == ["Joined"], out

### Call 107

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_factory_loop.py"); t = f.read_text(encoding="utf-8")
    a = '    assert code == 0 and out["told"] == ["Joined"], out\n'
    assert t.count(a) == 2
    f.write_text(t.replace(a, '    assert code == 0 and out.get("told") == ["Joined"], out\n'), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "told_once_and_the_run_goes_on" 2>&1 | grep -E "^E  .*assert|^E  .*Key|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0 == 0 and None == ['Joined'])
    1 failed, 253 deselected in 0.77s

### Call 108

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_read_only_command and (SDLC_BASE or show-toplevel or x-README or tr-)" 2>&1 | grep -E "^FAILED|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_train.py::test_read_only_command[git diff --quiet "$SDLC_BASE" -- README.md-$]
    FAILED tests/test_train.py::test_read_only_command[cat "$(git rev-parse --show-toplevel)/README.md"-$]
    2 failed, 498 deselected in 0.45s

### Call 109

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_read_only_command" 2>&1 | grep -E "^FAILED|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_train.py::test_read_only_command[cat $HOME/x-$] - Assertion...
    FAILED tests/test_train.py::test_read_only_command[grep "$(id)" README.md-$]
    FAILED tests/test_train.py::test_read_only_command[git diff --quiet "$SDLC_BASE" -- README.md-$]
    FAILED tests/test_train.py::test_read_only_command[! grep -q x README.md-`!`]
    FAILED tests/test_train.py::test_read_only_command[cat "$(git rev-parse --show-toplevel)/README.md"-$]
    5 failed, 110 passed, 385 deselected in 0.81s

### Call 110

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_read_only_command" 2>&1 | grep -E "^FAILED|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_train.py::test_read_only_command[grep x < README.md-<] - As...
    FAILED tests/test_train.py::test_read_only_command[tr -s '[:space:]' ' ' < README.md | grep -qF 'a b'-<]
    FAILED tests/test_train.py::test_read_only_command[! grep -q x README.md-`!`]
    3 failed, 112 passed, 385 deselected in 0.64s

### Call 111

Command:
    git diff --stat plugins/factory/scripts/landing.py; echo "landing diff above (empty = restored)"
Exit: 0
Output:
    landing diff above (empty = restored)

### Call 112

Command:
    uv run --group dev pytest -q tests/test_land.py -k "prescribed_shapes" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0, False, None) == (0, True, 'PASS')
    1 failed, 349 deselected in 0.47s

### Call 113

Command:
    git diff --stat plugins/factory/scripts/landing.py; uv run --quiet --script scripts/sdlc.py accept 652 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], [(c['name'], c['passed']) for c in d['checks']])"
Exit: 0
Stages: 1 0
Output:
    False [('The builder is told its checks must pass the read-only list', False), ('The docs name the off-list tell and no tr shape', False)]

### Call 114

Command:
    uv run --quiet --script scripts/sdlc.py accept 652 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], [(c['name'], c['passed']) for c in d['checks']])"; git status --short
Exit: 0
Output:
    True [('The builder is told its checks must pass the read-only list', True), ('The docs name the off-list tell and no tr shape', True)]
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/prompts/fix.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M templates/checks.md
     M tests/test_acceptance.py
     M tests/test_defaults.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_prompts.py
     M tests/test_train.py
    ?? .sdlc/work/652-checks-written-to-run-unattended/
    ?? tests/prompts/fix-checks.txt

### Call 115

Command:
    git grep -n "\`directed\`\|\"directed\"\|prompts/fix\|fix.md\b\|round-<N>.directed.md\|directed.md" -- README.md docs plugins/factory/README.md plugins/factory/skills plugins/factory/agents AGENTS.md | grep -v "^plugins/factory/README.md:1\(39\|40\)" | head -20
Exit: 0
Stages: 0 0 0
Output:
    docs/REFERENCE.md:1604:running, labelled `decided D<n>` or `directed`. A
    plugins/factory/README.md:1172:`build/round-<N>.directed.md`, and the reviewers, the arbiter and the approver are told each

### Call 116

Command:
    git grep -n "round-<N>.panel.md\|panel.md\|\.answered\.md" -- docs README.md plugins/factory/README.md AGENTS.md docs/FEATURES.md docs/PROCESS.md | head; git grep -n "snapshot" -- docs/FEATURES.md docs/PROCESS.md docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:880:  round's report itself, it records `build/round-<N>.answered.md` (each answer's id and the
    plugins/factory/README.md:982:  `build/round-<N>.panel.md` and reads that record alone, once a run, at the light depth alone:
    plugins/factory/README.md:1397:  build/round-<N>.answered.md   ANSWERED: lines and the report's REPORT: hash, for a round only
    plugins/factory/README.md:1399:  build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines, SKIP: none or UNREAD: <why>: the
    docs/FEATURES.md:16:reads each marker against this install's snapshot and proposes an evaluate seed for an
    docs/FEATURES.md:17:`unevaluated` one the snapshot shows (`docs/REFERENCE.md`, *Retrospectives*).
    docs/FEATURES.md:249:- **`harness snapshot`**: what this Claude Code install offers, recorded by `sdlc.py harness` in the main checkout's `.sdlc/reports/harness-<date>.json`, never committed: its version, commands, flags and plugins, and, w
    docs/FEATURES.md:250:- **`overlap marker`**: an entry's clause here in the grammar this map's introduction gives, naming a Claude Code built-in that overlaps it and whether it was evaluated (`unevaluated`, `keep`, `wrap`); in the plugin's o
    docs/REFERENCE.md:3146:`.gitignore`, so a snapshot is never committed. It holds `schema` (1), `taken`, `claude` (the
    docs/REFERENCE.md:3161:`{"state": "unmeasured", "why": "no snapshot: run sdlc.py harness"}`. Otherwise it gives `newest`
    docs/REFERENCE.md:3162:and `before` (dates, `before` null with one snapshot), `probed` (the same for the snapshots with a
    docs/REFERENCE.md:3164:`tools`, `commands`, `agents`): `cli` and `flags` compare the two newest snapshots, the session
    docs/REFERENCE.md:3171:`wrap`), with its `feature`, `built_in`, `state` and `present` (null when the newest snapshot has
    docs/REFERENCE.md:3335:`Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to

### Call 117

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 652 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 0.584 tests/test_nothing_local.py
    remote-gate-time 1.446 tests/test_output_checks.py
    remote-gate-time 6.561 tests/test_patch_lifecycle.py
    remote-gate-time 41.685 tests/test_pull_review.py
    remote-gate-time 1.666 tests/test_readiness.py
    remote-gate-time 2.600 tests/test_register_edits.py
    remote-gate-time 3.208 tests/test_register_lands.py
    remote-gate-time 5.068 tests/test_registry.py
    remote-gate-time 12.048 tests/test_retro_hosts.py
    remote-gate-time 0.071 tests/test_run_records.py
    remote-gate-time 1.901 tests/test_ship_marker.py
    remote-gate-time 2.654 tests/test_ship_rounds.py
    remote-gate-time 528.515 tests/test_train.py
    remote-gate-time 30.050 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[factory] - AssertionError: factory.py: adapters not beside their handler: [('snapshot', 'cmd_snapshot', 'off_list_path')]
    FAILED tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing - assert ['docs/REFERE...r acceptance'] == []
    Remote gate red (red at gate (1): pytest): run 52215721071
    652-checks-written-to-run-unattended: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $149 would carry it there

### Call 118

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing 2>&1 | grep -E "^E " | head -8; grep -n "RETIRED_PHRAS\|retired" tests/test_feature_map.py | head -5
Exit: 0
Stages: 0 0
Output:
    E       assert ['docs/REFERE...r acceptance'] == []
    E
    E         Left contains 2 more items, first extra item: "docs/REFERENCE.md:2064: 'the checks', write acceptance checks, or acceptance"
    E         Use -v to get more diff
    186:RETIRED_PHRASINGS = (
    207:    # 517: the factory's spec skill, retired; its spec-writer agent keeps its name.
    274:def _retired_phrasings(texts: dict[str, str]) -> list[str]:
    278:            for pattern, instead in RETIRED_PHRASINGS:
    284:def _retired_names(texts: dict[str, str]) -> list[str]:

### Call 119

Command:
    sed -n 186,206p tests/test_feature_map.py; sed -n 2058,2066p docs/REFERENCE.md
Exit: 0
Output:
        (r"\b(the|its|a change's|the change's|own) checks\b", "acceptance checks, or acceptance"),
    )
    # A name the code no longer answers to, matched in code and prose alike.
    RETIRED_NAMES = (
        r"sdlc\.py['\"]?\s+check\b",
        r"`check --strict`",
        r"sdlc-factory:verifier",
        r"\bland-verify\b",
        r"--task verify\b",
        r"agents/verifier\.md",
        r"prompts/(land-)?verify\.md",
    whitespace a class, `grep -qzE 'a[[:space:]]+b' <file>`. `/sdlc:ship` lists them after the gate, shows each
    command, then runs `accept`, which no skill and no setup allow rule ever pre-approves: an agent may
    have written them, so a person sees them and answers the prompt. A factory build differs: its
    `precheck` runs a change's acceptance checks under the build's yes, only when every command is on the
    read-only list, and holds them for the landing otherwise (`plugins/factory/README.md`); a check
    off the list, but one naming `"$SDLC_BASE"`, is first sent back to its builder in the round, to
    rewrite in a shape the list passes, which the checks template prescribes. Checks
    that passed there, on the build as it stands, are no risk signal at the landing, so they alone
    never keep a batch from approving itself; the train still runs them again as stacked. A failing

### Call 120

Command:
    uv run --group dev pytest -q -vv tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing 2>&1 | grep -E "^E  .*\.md:" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E         Left contains 2 more items, first extra item: "docs/REFERENCE.md:2064: 'the checks', write acceptance checks, or acceptance"
    E         +     "docs/REFERENCE.md:2064: 'the checks', write acceptance checks, or "...

### Call 121

Command:
    uv run --group dev pytest -q -vv tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing 2>&1 | grep -E "^E   +[+-] +\"" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E         +     "docs/REFERENCE.md:2064: 'the checks', write acceptance checks, or "...

### Call 122

Command:
    git diff -U0 | grep "^+" | grep -nE "\b(the|its|a change's|the change's|own) checks\b"
Exit: 0
Stages: 0 0 0
Output:
    6:+rewrite in a shape the list passes, which the checks template prescribes. Checks
    24:+The factory runs a change's checks before the landing, unattended, only when the read-only list
    49:+    """Round `n`'s record of the checks the read-only list refuses (652 R4), beside its gate's."""
    115:+        # Sent the red gate's record, the checks off the read-only list (652 R6), or both.
    137:+its checks the builder's session was already sent (`_off_list()`, 652), and the clock only for

### Call 123

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text(encoding="utf-8")
    start = t.index("\n\n# A check naming the change's base stays the person's to run")
    end = t.index("\n\n@command(\n    \"snapshot\",")
    block = t[start:end]
    t = t[:start] + t[end:]
    anchor = "def cli_snapshot(root: Path, args) -> int:\n    return cmd_snapshot(root, args.id, args.round)\n"
    assert t.count(anchor) == 1
    t = t.replace(anchor, anchor + block + "\n")
    f.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py && uv run --group dev ruff check plugins/factory/scripts && uv run --group dev pytest -q tests/test_registry.py tests/test_feature_map.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    1 file reformatted
    All checks passed!
    ................................                                         [100%]
    32 passed in 5.85s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 124

Command:
    git diff plugins/factory/scripts/factory.py | head -140
Exit: 0
Stages: 0 0
Output:
    -            folder / "build" / f"round-{rnd}.md",
    -            True,
    -        )
    +        # Sent the red gate's record, the checks off the read-only list (652 R6), or both.
    +        off = state.get("off_list") or []
    +        parts = []
    +        if not off or (state.get("gate") or {}).get("current") == "FAIL":
    +            parts.append(prompt_part("fix", "main", round=rnd, rel=rel))
    +        if off:
    +            checks = "; ".join(
    +                f"{c['name']}, `{' '.join(c['command'].split())}`: {c['why']}" for c in off
    +            )
    +            parts.append(prompt_part("fix", "checks", rel=rel, checks=checks))
    +        return "\n\n".join(parts), folder / "build" / f"round-{rnd}.md", True
         if task == "review":
             if role not in state["missing"]:
                 return f"{role} isn't among round {rnd}'s missing reviewers: {state['missing']}"
    @@ -11968,7 +12050,9 @@ def cmd_agent(
         reply either: its row is always recorded, marked `stopped`, and a build-loop step at `stage:
         build` leaves the vouched `runs/stopped-by-person.md` (`person_stop()`). A session of a role

### Call 125

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 652 2>&1 | grep -vE "^remote-gate-time" | tail -15
Exit: 0
Stages: 0 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    652-checks-written-to-run-unattended: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $149 would carry it there

### Call 126

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 652 --help 2>&1 | head -5; ls .sdlc/work/652-checks-written-to-run-unattended/build 2>/dev/null; ls .sdlc/work/652-checks-written-to-run-unattended/runs
Exit: 0
Output:
    usage: factory.py check [-h] id

    positional arguments:
      id

    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

