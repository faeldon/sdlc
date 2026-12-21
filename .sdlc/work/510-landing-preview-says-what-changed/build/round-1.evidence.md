# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b8e3ff8d-e9c5-4492-aa0a-88dbcac94ac7
Task: build

### Call 1

Command:
    ls .sdlc/work/510-landing-preview-says-what-changed/ && cat .sdlc/work/510-landing-preview-says-what-changed/*.md && git log --oneline -3 && git status --short
Exit: 0
Output:
    - `claude plugin validate --strict` passes.

    ```bash
    uv run --group dev pytest tests/test_land.py -q -k "shown or asking or changed or preview"
    ```

    All selected pass, none skipped for a missing `uv` on a machine that has it.

    The `checks.md` section `## The docs name the landing's shown record` exits 0 (R10).

    By the person, once, on a real batch with a signal (the dialog is something only a person reads):
    1. Run `/sdlc-factory:land`. The first question's preview reads as before, and its last line names `.git/sdlc-factory-land-shown.md` when it runs past 40 lines.
    2. Choose `leave one out` for one change. The second question's preview opens with `What changed since each change's last landing question`, names that change `left the batch`, and names the rest `unchanged`.
    3. Open the named file. It holds the difference, then the full terms.
    4. Answer no.

    483aa447 Close 506-status-leaves-out-taken-nits
    3e993046 Status leaves out the nits an open change already takes
    9248798b Close 505-tests-nits-from-502
    ?? .sdlc/work/510-landing-preview-says-what-changed/

### Call 2

Command:
    ls .sdlc/work/510-landing-preview-says-what-changed/runs; wc -l plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py; grep -n "def land_shown\|def cmd_land_check\|def cli_land_check\|def shown_items\|land_shown(\|cmd_land_check(" plugins/factory/scripts/*.py tests/*.py | head -50; grep -n "def _preview_cut\|PREVIEW_LINES\|def _write_atomic\|def _slot_dir\|def autopilot_running\|AGENT_SESSION_ENV =" plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_land.py:3202:    assert "passed on the build" not in factory.landing.land_shown([{"change": "x", **parts}])
    tests/test_land.py:3704:    shown = factory.landing.land_shown([_entry("008-reopen-drafts", recover=recover)])
    tests/test_land.py:3975:    shown = factory.landing.land_shown([{**_entry("001-nitted"), "undone": [part]}])
    tests/test_land.py:6106:        ("land-check", lambda: factory.landing.cmd_land_check(root, [])),
    tests/test_land.py:6285:    shown = factory.landing.land_shown([_entry("001-a", cases=part)])
    tests/test_land.py:6308:    shown = factory.landing.land_shown([_entry("001-a", cases=cases)])
    tests/test_land.py:7089:    assert "Host's probe" not in factory.landing.land_shown(plain)
    tests/test_land.py:7091:    shown = factory.landing.land_shown(probed)
    2052:PREVIEW_LINES = 40
    2055:def _preview_cut(text: str, path: str | None) -> str:
    2056:    """A WAIT's preview cut to `PREVIEW_LINES`: past it, the first lines and a closing line saying
    2060:    more = len(lines) - PREVIEW_LINES
    2065:    return "\n".join([*lines[:PREVIEW_LINES], closing])
    2248:    list; with a hold, a `Waits on:` line first for each of `waits`. Cut to `PREVIEW_LINES`: the
    5377:AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    6099:def _slot_dir(root: Path) -> Path | None:
    6156:def _write_atomic(path: Path, text: str) -> None:
    6298:def autopilot_running(root: Path) -> bool:
    9992:    """`text`'s `## Requirements` section, heading and all, cut to `PREVIEW_LINES` against `path`;
    12232:    then `build_preview()`'s run, cut to `PREVIEW_LINES`; the skill shows all of it above, the

### Call 3

Command:
    sed -n 2045,2070p plugins/factory/scripts/factory.py; sed -n 6095,6175p plugins/factory/scripts/factory.py; sed -n 6290,6320p plugins/factory/scripts/factory.py; sed -n 13390,13410p plugins/factory/scripts/factory.py; grep -n '"land-check"' plugins/factory/scripts/factory.py
Exit: 0
Output:
    @command(
        "land-check",
        "the batch to land, its signals, and whether clear",
        arg("ids", nargs="*"),
    )
    def cli_land_check(root: Path, args) -> int:
        return landing.cmd_land_check(root, args.ids)


    @command(
        "land",
        "ship, commit and rebase a change; or close it",
        arg("id"),
        arg("--by", choices=BY_VALUES),
        arg("--close", action="store_true", help="close it, from the main checkout"),
    )
    289:    "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    13396:    "land-check",

### Call 4

Command:
    sed -n 590,620p plugins/factory/scripts/landing.py; sed -n 700,1000p plugins/factory/scripts/landing.py
Exit: 0
Output:
        by the base's committed rules (`_base_ignored()`, 405), as a gate's output an older branch's
        rules don't ignore. A tracked path always lands, so never one. Empty with no merge base or a
        git read failing: every path then counts, as before."""
        fork = factory._git(root, "merge-base", base, "HEAD") if paths else None
        if not fork:
            return set()
        tracked = factory._git_z(root, "diff", "--name-only", "-z", "--no-renames", fork)
        if tracked is None:
            return set()
        return _base_ignored(root, [p for p in paths if p not in set(tracked)])


    UNREVIEWED_UNKNOWN = "no snapshot of its last review"
    # What the yes does for a change past `[land] behind` (415): `train --begin` brings it up to date
    # on the base before its first stack (`_bring_up_behind()`), said in its signal and the question.
    BEHIND_SAID = (
        "brought up to date on the base before its first stack, a conflict git can't settle left out "
        "for you to resolve by hand"
    )
    # What the gate's clause says of a reused gate (484 R9): whether one is reused is decided after

### Call 5

Command:
    sed -n 1690,1790p plugins/factory/scripts/landing.py
Exit: 0
Output:
            "warnings": warnings,
        })  # fmt: skip


    # What a landing files and retires, held in the change's folder until `sdlc.py close` lands it
    # in the `Close` commit: copies of `sdlc.py`'s `ENTRIES` and `RETIRE_LINE_RE`, pinned by tests.
    ENTRIES = "entries.md"


    RETIRE_RE = re.compile(r"^Retire (\d{4}-\d{2}-\d{2}-\d+):\s*(.*)$")


    def held_text(folder: Path) -> str:
        """The change's `entries.md`, or the title it starts from: `# NNN-slug — entries`."""
        path = folder / ENTRIES
        return path.read_text(encoding="utf-8") if path.is_file() else f"# {folder.name} — entries\n"


    def retired_ids(folder: Path) -> list[str]:
        """The nits the change's `entries.md` retires: each `Retire <id>:` line before its first

### Call 6

Command:
    wc -l plugins/factory/skills/land/*.md && grep -n "land-check\|preview\|WAIT\|^#" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    142:run twice, each run being paid. Then run `land-check <NNN…>` again over the batch, so its signals,
    149:**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    163:refusing it or not reading (`probe`: the base branch's `[land] probe`, run by `land-check` for
    177:## Step 2 — WAIT for explicit approval
    179:Only when the batch isn't clear. Ask `land-check`'s `question` literally, as printed; never word
    189:`no` is typed, or a dismissed dialog. `land-check`'s `details` are the full terms the yes
    198:**`show the details`**, chosen or typed (in Other or in the text fallback), prints `land-check`'s
    199:`details` whole, exactly as printed, then asks the same dialog again from the same `land-check`
    200:output, never running `land-check` again. It writes nothing and approves nothing. An answer in
    204:answer in them an option in that order, labelled as written, `header` the skill's name, and `land-check`'s `shown`,
    205:exactly as printed, as the `preview` of each yes option, so what the yes files and confirms is in
    206:the dialog itself, not only above it. A preview past 40 lines keeps its approving part and ends
    210:right after what the preview holds, and stop.
    223:## Step 3 — The train, unattended
    250:Then begin the train over the batch, in `land-check`'s order, with who passed the gate (and the
    349:  land-checks`), its reply filed in `.sdlc/work/NNN-slug/build/land-<n>.checks.md` under the hash
    382:### Resuming
    442:## Step 4 — Report and stop
    444:Say whether the WAIT approved itself or the person approved it, how many times the tip was gated
    465:## Out of scope

### Call 7

Command:
    sed -n 40,225p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    the dialog itself, not only above it. A preview past 40 lines keeps its approving part and ends
    "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a
    chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or
    refused is a no. If the tool is unavailable or refused, ask the same text, answers in parentheses,
    right after what the preview holds, and stop.

    **Do nothing until the person says yes.** Approval is for this batch only. `leave one out` is
    the person naming which: run Step 0 again with the rest, and ask again. To change a proposed
    disposition, leave that change out and ship it with `/sdlc:ship`. `yes, with a change` approves
    the batch too, with another impact for one or more changes than its approver's; it never asks for
    code. A change that needs code changed goes back to `/sdlc-factory:build <NNN>`, whose patch round
    builds it on the same branch, and lands after. For an impact, take each
    change and its impact from what they typed, each impact one of `major`, `minor`, `patch` or
    `none`; when a change or its impact is unclear, or what they typed isn't one of the four, ask for
    it as plain text. That is not a second approval, and nothing is written until Step 3. Then Step 3,
    with `--by person`.

    ## Step 3 — The train, unattended

    **First, what the yes approved running**, each command named here and never in a rule this skill

### Call 8

Command:
    grep -n "PREVIEW_NAMES" -A3 tests/test_skills.py | head -60; grep -n "def test_every_wait_names_its_preview\|def test_every_wait_asks_in_a_dialog" -A40 tests/test_skills.py | grep -n "40\|more lines\|PREVIEW" | head; grep -n '"refusals"' plugins/factory/scripts/landing.py | head -5; grep -n "def emit\b\|def emit(" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    47:330-    for word in PREVIEW_NAMES[name]:
    57:340-def test_a_preview_word_matches_only_whole() -> None:
    155:    return factory.emit({**out, "state": "refused", "refusals": [why]}, 1)
    2085:        return factory.emit({"refusals": [refusal]}, 1)
    2098:        return factory.emit({**out, "refusals": [why]}, 1)
    2113:            return factory.emit({**out, "refusals": [why]}, 1)
    2132:        return factory.emit({**out, "refusals": [why]}, 1)
    2017:def emit(out: dict, code: int = 0) -> int:
    2018-    print(json.dumps(out, indent=2, ensure_ascii=False))
    2019-    return code
    2020-
    2021-
    2022-@memo_call
    2023-def cmd_config(root: Path) -> int:
    2024-    cfg, warnings = load_config(root)
    2025-    return emit({"config_file": str(CONFIG_FILE), **cfg, "warnings": warnings})
    2026-
    2027-
    2028-@command(
    2029-    "config",

### Call 9

Command:
    sed -n 265,340p tests/test_skills.py; grep -n "cmd_land_check\|\"land-check\"" tests/test_land.py | head -40
Exit: 0
Output:
    3111:    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    3152:    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    3406:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    3595:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    3658:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    3762:        _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    3794:        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    3989:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    4060:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    4083:        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    4088:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    4150:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    4189:    assert _run(capsys, factory.landing.cmd_land_check, root, [])[1]["clear"] is True
    4191:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    4327:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    4417:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    4999:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    5021:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    5035:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    5488:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])

### Call 10

Command:
    sed -n 1,140p tests/test_land.py
Exit: 0
Output:
        """269 R1: `_sdlc(..., pinned=True)` runs `sdlc.py` with the variable set to `factory`, so the
        factory's own version answers; unpinned, the variable is removed, a stray one included, as
        before, so close still hands itself off."""
        script = tmp_path / "sdlc.py"
        script.write_text(
            "import json, os\nprint(json.dumps({'own': os.environ.get('SDLC_OWN_SCRIPT'),"
            " 'venv': os.environ.get('VIRTUAL_ENV')}))\n",
            encoding="utf-8",
        )
        monkeypatch.setattr(factory, "sdlc_path", lambda: (script, None))
        monkeypatch.setattr(factory.shutil, "which", lambda name: None)
        monkeypatch.setenv("SDLC_OWN_SCRIPT", "off")
        monkeypatch.setenv("VIRTUAL_ENV", "somewhere")
        code, data, said = factory._sdlc(["ship", "001-x"], tmp_path, pinned=True)
        assert (code, data) == (0, {"own": "factory", "venv": None}), said
        code, data, said = factory._sdlc(["ship", "001-x"], tmp_path)
        assert (code, data) == (0, {"own": None, "venv": None}), said


    # ---------------------------------------------------------------- the steps in-process (349)

### Call 11

Command:
    sed -n 440,520p tests/test_land.py; sed -n 1000,1060p tests/test_land.py
Exit: 0
Output:
        assert f"Shown at landing:\n- {notes[0]}\n- {notes[1]}" in again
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


    # A ledger holding findings in every state (479): D1 and D5 open; D2 answered `seen` in decide,
    # D4 with the person's words, D6 by an earlier landing; D3 a default, never a finding.

### Call 12

Command:
    env | grep -i "SDLC" ; grep -n "AGENT_SESSION_ENV" plugins/factory/scripts/*.py tests/*.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5377:AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    plugins/factory/scripts/factory.py:5385:    """`AGENT_SESSION_ENV` as this process has it, to give back to an agent's own command, which
    plugins/factory/scripts/factory.py:5387:    value = os.environ.get(AGENT_SESSION_ENV)
    plugins/factory/scripts/factory.py:5388:    return {AGENT_SESSION_ENV: value} if value else {}
    plugins/factory/scripts/factory.py:6439:    `AGENT_SESSION_ENV`, which an agent's own commands get back (`session_marker()`, 378 R4); with
    plugins/factory/scripts/factory.py:6451:        AUTOPILOT_RUN_ENV, train.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD, AGENT_SESSION_ENV,
    plugins/factory/scripts/factory.py:7236:    Refused, writing nothing, inside an agent's session (`AGENT_SESSION_ENV`, R4), at any stage
    plugins/factory/scripts/factory.py:7241:    if os.environ.get(AGENT_SESSION_ENV):
    plugins/factory/scripts/factory.py:7242:        why = f"tell is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
    plugins/factory/scripts/factory.py:7450:    if os.environ.get(AGENT_SESSION_ENV):
    plugins/factory/scripts/factory.py:7451:        return f"{what} is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
    plugins/factory/scripts/factory.py:7522:    (`AGENT_SESSION_ENV`), with no words, a name that is no id, a rank that is none (485 R3) or a
    plugins/factory/scripts/factory.py:7607:    (`AGENT_SESSION_ENV`) nothing. Else a line telling the session to read `orienting.md` again,
    plugins/factory/scripts/factory.py:7612:    if os.environ.get(AGENT_SESSION_ENV):
    plugins/factory/scripts/factory.py:8436:    told[AGENT_SESSION_ENV] = "1"
    plugins/factory/scripts/patch_round.py:311:    if os.environ.get(factory.AGENT_SESSION_ENV):
    plugins/factory/scripts/patch_round.py:312:        why = f"a patch round is the person's, never an agent's: {factory.AGENT_SESSION_ENV} is set"
    tests/conftest.py:232:    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    tests/test_autopilot.py:3315:    """378 R4: no host command the factory starts is given `AGENT_SESSION_ENV`, even while it is
    tests/test_autopilot.py:3317:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")

### Call 13

Command:
    sed -n 220,250p tests/conftest.py; sed -n 7440,7455p plugins/factory/scripts/factory.py; grep -n "autopilot_running(root)" plugins/factory/scripts/*.py | head
Exit: 0
Output:
        return found


    def _agent_refusal(what: str) -> str | None:
        if os.environ.get(AGENT_SESSION_ENV):
            return f"{what} is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
        return None


    def _rank_refusal(rank: str | None, clear: bool = False) -> tuple[int | None, str | None]:
    plugins/factory/scripts/factory.py:2542:    if asks and not out["refusals"] and not autopilot_running(root):
    plugins/factory/scripts/factory.py:5776:    if autopilot_running(root):
    plugins/factory/scripts/factory.py:6323:    return BY_AUTOPILOT_REFUSED if by == "autopilot" and not autopilot_running(root) else None
    plugins/factory/scripts/factory.py:6646:    if patch and autopilot_running(root):
    plugins/factory/scripts/factory.py:6965:    if autopilot_running(root):
    plugins/factory/scripts/factory.py:10045:        if autopilot_running(root):
    plugins/factory/scripts/factory.py:10059:        if autopilot_running(root):
    plugins/factory/scripts/factory.py:10113:    if task in CONTRACT_TASKS and autopilot_running(root):
    plugins/factory/scripts/factory.py:10167:    if is_fable(model) and autopilot_running(root):
    plugins/factory/scripts/factory.py:10450:    if not autopilot_running(root):

### Call 14

Command:
    grep -n "^def find_change\|^def main_root\|^def _main_root\|^def _main_checkout\|^def utc_now\|^def _now\|^def now_stamp" plugins/factory/scripts/factory.py; git grep -n "land-check" -- docs README.md plugins/factory/README.md AGENTS.md | cut -c1-200; grep -n "Short questions, the full terms" -A25 plugins/factory/README.md
Exit: 0
Output:
    36-the rounds and the rest. The dialog offers `show the details`, which prints them and asks the same
    37-question again, writing nothing and approving nothing; an answer past the dialog's four is on
    38-`typed`, and still taken when typed. Your yes approves the details whether or not you opened them.
    39-
    40-Or skip `/sdlc:intent`: `/sdlc-factory:build <register id> …` opens one seed, or a group of them
    41-(ideas, bugs and a theme's nits) as one change, as `/sdlc:intent <id> <id>` does, and builds it
    42-behind the supervisor's one question. `seed` prepares a private folder for it, named by its first
    43-id, `.sdlc/reports/seeds/<id>/`,
    44-which ignores itself; the supervisor drafts the intent there, as `/sdlc:intent` would, the
    45-spec-writer drafts a Tier 2's spec there, and `start <id> --for build` asks one question showing
    46-the intent (its tier, `serves:` and `origin:`), the spec, the repo's `commands.worktree_setup`
    47-when it names one, and the run. Nothing is created, filed, run or committed before the yes: then
    48-`open-seed` makes the change through `sdlc.py new` (its worktree, branch and issue), runs that
    49-setup command once from the main checkout, as `/sdlc:intent` does (a failure reported, never a
    50-stop), writes the intent and the spec draft as they were shown, with the number filled and the
    51-group on `idea:`, `fixes:` and `closes:`, and the run starts. A no removes the folder
    52-(`seed <id> --discard`) and leaves the seeds in the register. A `;` batch goes through
    53-`/sdlc:intent`.
    54-
    55-A change that should land after others can be opened now and built later. `start` reads its

### Call 15

Command:
    sed -n 1600,1612p plugins/factory/README.md; sed -n 1,60p plugins/factory/scripts/landing.py | grep -n "read-only\|land-check"; sed -n 1436,1450p plugins/factory/scripts/factory.py; grep -n "def main_checkout\|def _main\b\|def main_root" plugins/factory/scripts/*.py; grep -n "def .*now.*:\|strftime(\"%Y-%m-%dT%H:%M:%SZ\")" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
        change's own worktree (`change_root()` finds it from the main checkout), so its agents do."""
        branch = current_branch(root)
        if not names_change(branch, ident):
            return None, (
                f"run it from change {ident}'s own worktree, or from the main checkout once "
                f"/sdlc:intent has made one: this checkout is on {branch or '?'!r}, and no worktree "
                "has that change's NNN-slug branch"
            )
        rel = work_rel(root)
        folder = root / rel / branch
        if not (folder / "intent.md").is_file():
            return None, f"{rel}/{branch}/intent.md doesn't exist on this branch"
        return folder, None
    plugins/factory/scripts/autopilot.py:296:def _main(root: Path) -> Path:
    plugins/factory/scripts/factory.py:11584:def main_checkout(root: Path) -> Path:
    4539:def _utc_now() -> str:
    4540:    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    5437:def person_chain(root: Path, folder: Path, before: bytes | None, now: bytes | None) -> bool:
    10541:def stalled(owed: str, live: bool | None, since: str | None, now: datetime) -> bool | None:
    10551:def cmd_sweep(root: Path, now: datetime | None = None) -> int:

### Call 16

Command:
    grep -n "^def change_root" -A25 plugins/factory/scripts/factory.py; sed -n 11584,11600p plugins/factory/scripts/factory.py
Exit: 0
Output:
    940-            return path.read_text(encoding="utf-8").strip().removeprefix("refs/heads/")
    941-    return ""
    942-
    943-
    def main_checkout(root: Path) -> Path:
        """The repo's main checkout, the first git lists, from any of its checkouts. Kept in
        `_MAIN_CHECKOUTS` once read; `root` itself, unkept, when git lists none."""
        key = root.resolve()
        if key in _MAIN_CHECKOUTS:
            return _MAIN_CHECKOUTS[key]
        found = _all_checkouts(root)
        if not found:
            return root
        _MAIN_CHECKOUTS[key] = found[0]
        return found[0]


    def seed_folder(main: Path, seed: str) -> Path:
        """Where seed `seed`'s private drafts live until the yes: `.sdlc/reports/seeds/<id>/`."""
        return main / run_records.SEEDS / seed

### Call 17

Command:
    tail -30 tests/test_land.py; grep -n "^def _folder" -A4 tests/test_land.py; grep -n "IMPACT: major\|impact=\"major\"" tests/test_land.py | head -3
Exit: 0
Output:
        gates = [{"change": "002-bb", "verdict": "PASS", "exit": "0", "scope": "full"}]
        monkeypatch.setattr(factory.train, "train_names",
                            lambda root, folder: (state, state["changes"]["001-aa"]))  # fmt: skip
        monkeypatch.setattr(factory.train, "_train_took_part", lambda root, state, name: gates)
        assert factory.landing._landed_gate(root, folder) is None
        assert _landed_line(root) == "Sdlc-Landed: by=auto impact=minor gate=train"
        gates.append({"change": "001-aa", "verdict": "PASS", "exit": "reused", "scope": "full"})
        gates.append({"change": "002-bb", "verdict": "FAIL", "exit": "1", "scope": "full"})
        assert factory.landing._landed_gate(root, folder) is None
        assert _landed_line(root) == "Sdlc-Landed: by=auto impact=minor gate=reused", "replaced"
        assert factory.landing._relanded_by_person(root, folder) is None
        assert _landed_line(root) == "Sdlc-Landed: by=person impact=minor gate=reused", "kept"
    729:def _folder(tree: Path) -> Path:
    730-    return tree / ".sdlc" / "work" / tree.name
    731-
    732-
    733-def _resnap(tree: Path) -> None:
    1647:        [_entry("007-a", intent=title, impact="major", checks=[check]), _entry("008-b")]
    1727:    tree = _ready(root, "stamped", "stamped's one", impact="major")
    1739:        tree = _ready(root, slug, f"{slug}'s one", impact="major")

### Call 18

Command:
    cat >> tests/test_land.py <<'EOF'


    # ---------------------------------------------------------------- what changed since it was shown (510)


    def _shown_files(root: Path) -> tuple[Path, Path]:
        """The landing's record of what it last showed, and the text file its preview names (510)."""
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        return common / factory.landing.LAND_SHOWN, common / factory.landing.LAND_SHOWN_TEXT


    def _signalled(root: Path, slug: str) -> Path:
        """A ready change whose `impact: major` is a signal, so its batch is never clear."""
        return _ready(root, slug, f"{slug}'s one", impact="major")


    def _note(tree: Path, *notes: str) -> None:
        """Add `- SHOWN:` notes to the change's `decision.md`: lines its `shown` gains."""
        decision = _folder(tree) / "decision.md"
        said = "".join(f"- SHOWN: {n}\n" for n in notes)
        decision.write_text(decision.read_text(encoding="utf-8") + said, encoding="utf-8")


    def _asked(capsys, root: Path, idents: list[str] | None = None) -> tuple[int, dict]:
        return _run(capsys, factory.landing.cmd_land_check, root, idents or [], asking=True)


    @needs_uv
    def test_land_check_without_asking_writes_nothing(tmp_path, capsys) -> None:
        """510 R1: a plain `land-check` is a reading: it creates neither file, and leaves both as they
        were when a question wrote them."""
        root = _repo(tmp_path)
        _signalled(root, "plain")
        record, text = _shown_files(root)
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert (code, out["clear"]) == (0, False), out
        assert not record.exists() and not text.exists()
        record.write_text('{"asked": "2026-12-20T10:00:00Z", "batch": [], "changes": {}}',
                          encoding="utf-8")  # fmt: skip
        text.write_text("the terms once shown\n", encoding="utf-8")
        before = (record.read_bytes(), text.read_bytes())
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0, out
        assert (record.read_bytes(), text.read_bytes()) == before


    @needs_uv
    def test_the_terms_are_the_same_with_a_record(tmp_path, capsys) -> None:
        """510 R5: the difference is a way to read the terms, never the terms: `shown`, `question`,
        `details` and `typed` are the same with a record whose entry differs as with none."""
        root = _repo(tmp_path)
        tree = _signalled(root, "terms")
        keys = ("shown", "question", "details", "typed")
        code, plain = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and plain["changed"] is None, plain
        record, _ = _shown_files(root)
        entry = {"asked": "2026-12-20T10:00:00Z", "lines": [tree.name, "  Impact: none proposed"]}
        record.write_text(json.dumps({"asked": entry["asked"], "batch": [tree.name],
                                      "changes": {tree.name: entry}}), encoding="utf-8")  # fmt: skip
        code, again = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and again["changed"], again
        assert {k: again[k] for k in keys} == {k: plain[k] for k in keys}
        assert again["shown"] == factory.landing.land_shown(again["batch"])


    @needs_uv
    def test_a_broken_shown_record_is_a_warning_never_a_refusal(tmp_path, capsys, monkeypatch) -> None:
        """510 R8: a record that won't read counts as none, and a write that fails leaves the output
        whole, its preview naming no file: each a warning, never a refusal."""
        root = _repo(tmp_path)
        tree = _signalled(root, "broken")
        _note(tree, *(f"note {i}" for i in range(45)))
        record, text = _shown_files(root)
        record.write_text("{not json", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and out["changed"] is None, out
        assert any(factory.landing.LAND_SHOWN in w for w in out["warnings"]), out["warnings"]
        for wrong in ('{"asked": 1, "batch": "x", "changes": []}', "[]"):
            record.write_text(wrong, encoding="utf-8")
            code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
            assert code == 0 and out["changed"] is None, out
            assert any(factory.landing.LAND_SHOWN in w for w in out["warnings"]), out["warnings"]
        record.unlink()

        def refused(path: Path, said: str) -> None:
            raise PermissionError(f"read-only: {path}")

        monkeypatch.setattr(factory, "_write_atomic", refused)
        monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
        code, out = _asked(capsys, root)
        assert code == 0 and out["shown"] and out["question"], out
        assert out["preview"].endswith(", shown above"), out["preview"].splitlines()[-1]
        assert any("read-only" in w for w in out["warnings"]), out["warnings"]
        assert not record.exists() and not text.exists()
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "without_asking or terms_are_the_same or broken_shown" 2>&1 | tail -15
Exit: 0
Output:
    root = PosixPath('<tmp>/pytest-of-<user>/pytest-3538/test_a_broken_shown_record_is_0/host')

        def _shown_files(root: Path) -> tuple[Path, Path]:
            """The landing's record of what it last showed, and the text file its preview names (510)."""
            common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    >       return common / factory.landing.LAND_SHOWN, common / factory.landing.LAND_SHOWN_TEXT
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_landing' has no attribute 'LAND_SHOWN'

    tests/test_land.py:7453: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_land_check_without_asking_writes_nothing - At...
    FAILED tests/test_land.py::test_the_terms_are_the_same_with_a_record - KeyErr...
    FAILED tests/test_land.py::test_a_broken_shown_record_is_a_warning_never_a_refusal
    3 failed, 295 deselected in 2.62s

### Call 19

Command:
    sed -n 1,30p plugins/factory/scripts/landing.py | grep -n "import\|^\"\"\"" ; sed -n 60,100p plugins/factory/scripts/landing.py | grep -n "^import\|^from"; grep -n "^def names_change" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    26:after (its own `_Names`: the factory never imports `sdlc.py`, and neither does this file). Every
    1:import tempfile
    2:import tomllib
    3:import unicodedata
    4:from collections.abc import Iterator
    5:from contextlib import contextmanager, suppress
    6:from pathlib import Path
    893:def names_change(name: str, ident: str) -> bool:
    894-    """Whether `ident`, as a person types it (`8`, `008`, `008-slug`), names `name`. Copied from
    895-    `sdlc.py`: never a string prefix, since ids run past three digits."""
    896-    m = DIR_RE.match(name)
    897-    if not m:
    898-        return False
    899-    if ident.isdigit():
    900-        return int(m.group(1)) == int(ident)
    901-    return name == ident or name.startswith(f"{ident}-")
    902-
    903-
    904-def worktrees(root: Path) -> list[tuple[Path, str]]:
    905-    """(path, branch) for every checkout of this repo with a branch out, the main one included.

### Call 20

Command:
    sed -n 40,70p plugins/factory/scripts/landing.py
Exit: 0
Output:
    from __future__ import annotations

    import hashlib
    import json
    import os
    import re
    import shlex
    import shutil
    import subprocess
    import tempfile
    import tomllib
    import unicodedata
    from collections.abc import Iterator
    from contextlib import contextmanager, suppress
    from pathlib import Path

    factory = None  # factory.py's own names, bound by factory.py right after it loads this file


    # What the board shows for a stop `sdlc.py ship` caused, whose own words are its stderr.

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text(encoding="utf-8")
    s = s.replace("import unicodedata\nfrom collections.abc import Iterator\n",
                  "import unicodedata\nfrom collections import Counter\nfrom collections.abc import Iterator\n", 1)
    old_sig = 'def land_shown(batch: list[dict]) -> str:\n    """What the batch\'s question calls `as shown`'
    assert old_sig in s
    s = s.replace(old_sig, 'def land_shown(batch: list[dict]) -> str:\n    """What the batch\'s question calls `as shown`, each change\'s block of `land_blocks()` one blank\n    line apart."""\n    return "\\n\\n".join(land_blocks(batch))\n\n\ndef land_blocks(batch: list[dict]) -> list[str]:\n    """Each change\'s block of what the batch\'s question calls `as shown`', 1)
    old_end = '        lines += listed("Escalated", c.get("escalations") or [])\n        blocks.append("\\n".join(lines))\n    return "\\n\\n".join(blocks)\n'
    assert old_end in s
    s = s.replace(old_end, '        lines += listed("Escalated", c.get("escalations") or [])\n        blocks.append("\\n".join(lines))\n    return blocks\n', 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    sed -n 840,860p plugins/factory/scripts/landing.py
Exit: 0
Output:
        change by its name and intent's title, its approver's impact (or none proposed) right under
        it (275 R1), then each part `land_parts()` gives it, only those it
        has: its checks (each passed one saying so), its person's steps, its cases and their cap,
        the host's probe's signal (`Host's probe:`, 365 R9), its deploy and the base's cleanup (448
        R12, 452 R8), each close key its own config sets (`What a close runs, as it sets it:`, 452
        R6), each undone note with its disposition,
        each assumed decision with what the build assumed and the approver's reason
        (`_assumed_shown()`), each default the approver settled with its reason, its `How to
        recover:` lines, the agents' nits to file, by their `shown` line, the approver's notes
        `Shown at landing:`, the agents' unread findings `Findings to read:` (479 R6) and the `Looks
        filed:` (465 R3, R7), and for an escalation how each of its reasons was cleared."""

        def listed(head: str, items: list[str]) -> list[str]:
            return [f"  {head}:", *(f"  - {i}".replace("\n", "\n  ") for i in items)] if items else []

        blocks = []
        for c in batch:
            title = (c.get("intent") or {}).get("title")
            lines = [f"{c['change']} — {title}" if title else c["change"]]
            impact = c.get("impact")

### Call 22

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text(encoding="utf-8")
    s = s.replace("import unicodedata\nfrom collections.abc import Iterator\n",
                  "import unicodedata\nfrom collections import Counter\nfrom collections.abc import Iterator\n", 1)
    old_sig = 'def land_shown(batch: list[dict]) -> str:\n    """What the batch\'s question calls `as shown`'
    assert old_sig in s
    s = s.replace(old_sig, 'def land_shown(batch: list[dict]) -> str:\n    """What the batch\'s question calls `as shown`, each change\'s block of `land_blocks()` one blank\n    line apart."""\n    return "\\n\\n".join(land_blocks(batch))\n\n\ndef land_blocks(batch: list[dict]) -> list[str]:\n    """Each change\'s block of what the batch\'s question calls `as shown`', 1)
    old_end = '        lines += listed("Escalated", c.get("escalations") or [])\n        blocks.append("\\n".join(lines))\n    return "\\n\\n".join(blocks)\n'
    assert old_end in s
    s = s.replace(old_end, '        lines += listed("Escalated", c.get("escalations") or [])\n        blocks.append("\\n".join(lines))\n    return blocks\n', 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/landing.py | 11 ++++-
     tests/test_land.py                 | 94 ++++++++++++++++++++++++++++++++++++++
     2 files changed, 103 insertions(+), 2 deletions(-)

### Call 23

Command:
    uv run --group dev pytest -q tests/test_land.py -k "without_asking or terms_are_the_same or broken_shown" 2>&1 | tail -15
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 295 deselected in 3.32s

### Call 24

Command:
    cat >> tests/test_land.py <<'EOF'


    @needs_uv
    @pytest.mark.usefixtures("as_the_person")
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
        assert json.loads(record.read_text(encoding="utf-8"))["batch"] == [asked.name]
        assert clear.name not in json.loads(record.read_text(encoding="utf-8"))["changes"]


    @needs_uv
    @pytest.mark.usefixtures("as_the_person")
    def test_the_shown_record_keeps_each_change_until_it_is_gone(tmp_path, capsys) -> None:
        """510 R3: keyed by change, the time each was asked and its block's lines as shown; a change
        left out of the next question keeps its entry, and one whose folder is gone loses it."""
        root = _repo(tmp_path)
        one, two = _signalled(root, "one"), _signalled(root, "two")
        record, _ = _shown_files(root)
        code, out = _asked(capsys, root)
        assert code == 0 and [c["change"] for c in out["batch"]] == [one.name, two.name], out
        first = json.loads(record.read_text(encoding="utf-8"))
        assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", first["asked"]), first
        assert first["batch"] == [one.name, two.name]
        assert ["\n".join(first["changes"][n]["lines"]) for n in first["batch"]] == (
            factory.landing.land_blocks(out["batch"])
        )
        code, out = _asked(capsys, root, [one.name[:3]])
        assert code == 0, out
        kept = json.loads(record.read_text(encoding="utf-8"))
        assert kept["batch"] == [one.name]
        assert kept["changes"][two.name] == first["changes"][two.name], "left out, still kept"
        assert kept["changes"][one.name]["lines"] == out["shown"].splitlines()
        _git(root, "worktree", "remove", "--force", str(two))
        code, out = _asked(capsys, root, [one.name[:3]])
        assert code == 0, out
        assert set(json.loads(record.read_text(encoding="utf-8"))["changes"]) == {one.name}


    @needs_uv
    @pytest.mark.usefixtures("as_the_person")
    def test_land_check_names_a_line_gained_between_two_questions(tmp_path, capsys) -> None:
        """510 R4: asked twice, with a note the approver shows added between, the second names that
        note under its part's head and nothing else."""
        root = _repo(tmp_path)
        tree = _signalled(root, "gained")
        record, _ = _shown_files(root)
        code, out = _asked(capsys, root)
        assert code == 0 and out["changed"] is None, out
        asked = json.loads(record.read_text(encoding="utf-8"))["changes"][tree.name]["asked"]
        _note(tree, "the copy on the drafts page reads flat")
        code, out = _asked(capsys, root)
        assert code == 0, out
        assert out["changed"] == "\n".join([
            factory.landing.SHOWN_CHANGED,
            f"- {tree.name} (shown {asked}): 1 added, 0 gone",
            "  + Shown at landing: the copy on the drafts page reads flat",
        ]), out["changed"]  # fmt: skip
        code, out = _asked(capsys, root)
        assert out["changed"].splitlines()[1].endswith("): unchanged"), out["changed"]


    @needs_uv
    @pytest.mark.usefixtures("as_the_person")
    def test_changed_names_who_joined_and_who_left(tmp_path, capsys) -> None:
        """510 R4: over a batch that changed, a change never shown is new, one shown before but not in
        the last question is new to the batch, and one in the last but not this one left it."""
        root = _repo(tmp_path)
        a, b, c = (_signalled(root, slug) for slug in ("aa", "bb", "cc"))
        record, _ = _shown_files(root)
        _asked(capsys, root, [a.name[:3], b.name[:3]])
        shown = json.loads(record.read_text(encoding="utf-8"))["changes"]
        code, out = _asked(capsys, root, [a.name[:3], c.name[:3]])
        assert code == 0, out
        assert out["changed"] == "\n".join([
            factory.landing.SHOWN_CHANGED,
            f"- {a.name} (shown {shown[a.name]['asked']}): unchanged",
            f"- {c.name}: new to the batch, shown for the first time",
            f"- {b.name}: left the batch",
        ]), out["changed"]  # fmt: skip
        code, out = _asked(capsys, root, [b.name[:3], c.name[:3]])
        lines = out["changed"].splitlines()
        assert lines[1] == f"- {b.name} (shown {shown[b.name]['asked']}): new to the batch, unchanged"
        assert lines[2].startswith(f"- {c.name} (shown ") and lines[2].endswith("): unchanged")
        assert lines[3:] == [f"- {a.name}: left the batch"], lines


    @needs_uv
    @pytest.mark.usefixtures("as_the_person")
    def test_the_preview_leads_with_what_changed_and_names_its_file(tmp_path, capsys) -> None:
        """510 R6: the preview is `shown` on a first showing, else what changed then `shown`, cut by
        `_preview_cut()` naming the file that holds it uncut; a plain reading names no file."""
        root = _repo(tmp_path)
        tree = _signalled(root, "long")
        _note(tree, *(f"note {i}" for i in range(45)))
        _, text = _shown_files(root)
        where = f".git/{factory.landing.LAND_SHOWN_TEXT}"
        code, out = _asked(capsys, root)
        assert code == 0 and out["changed"] is None, out
        assert out["preview"] == factory._preview_cut(out["shown"], where), out["preview"]
        assert text.read_text(encoding="utf-8") == out["shown"]
        _note(tree, "one more")
        code, out = _asked(capsys, root)
        assert code == 0 and out["changed"], out
        whole = f"{out['changed']}\n\n{out['shown']}"
        assert text.read_text(encoding="utf-8") == whole
        lines = out["preview"].splitlines()
        assert len(lines) == factory.PREVIEW_LINES + 1, lines
        assert lines[-1].endswith(f" more lines in {where}"), lines[-1]
        assert out["preview"] == factory._preview_cut(whole, where)
        assert lines[0] == factory.landing.SHOWN_CHANGED
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert out["preview"].endswith(", shown above"), out["preview"].splitlines()[-1]
        assert out["preview"].startswith(factory.landing.SHOWN_CHANGED)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "asking_records or keeps_each_change or line_gained or joined_and or leads_with" 2>&1 | tail -15
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 298 deselected in 8.07s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_land.py -k "without_asking" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: assert (not True)
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-3550/test_land_check_without_asking0/host/.git/sdlc-factory-land-shown.json').exists
    1 failed, 302 deselected in 0.85s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_land.py -k "asking_records" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: a clear batch asks nothing
    E       assert (not True)
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-3551/test_asking_records_only_a_que0/host/.git/sdlc-factory-land-shown.json').exists

### Call 27

Command:
    uv run --group dev pytest -q tests/test_land.py -k "keeps_each_change" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert {'001-one', '002-two'} == {'001-one'}
    E
    E         Extra items in the left set:
    E         '002-two'

### Call 28

Command:
    uv run --group dev pytest -q tests/test_land.py -k "line_gained" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: What changed since each change's last landing question (its full terms below):
    E         - 001-gained (shown 2026-12-21T12:31:34Z): 1 added, 0 gone
    E           + the copy on the drafts page reads flat
    E       assert 'What changed...ge reads flat' == 'What changed...ge reads flat'

### Call 29

Command:
    uv run --group dev pytest -q tests/test_land.py -k "joined_and" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: What changed since each change's last landing question (its full terms below):
    E         - 001-aa (shown 2026-12-21T12:31:42Z): unchanged
    E         - 003-cc: new to the batch, shown for the first time
    E       assert 'What changed...he first time' == 'What changed...eft the batch'

### Call 30

Command:
    uv run --group dev pytest -q tests/test_land.py -k "terms_are_the_same" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       assert {'shown': "Wh...yped': ['no']} == {'shown': "00...yped': ['no']}
    E
    E         Omitting 3 identical items, use -vv to show
    E         Differing items:

### Call 31

Command:
    uv run --group dev pytest -q tests/test_land.py -k "leads_with" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: 001-long — long
    E           Impact: major (its approver's)
    E           Shown at landing:
    E           - note 0

### Call 32

Command:
    uv run --group dev pytest -q tests/test_land.py -k "broken_shown" 2>&1 | grep -E "^E |^>|passed|failed" | head -5
Exit: 0
Output:
    >       assert any("read-only" in w for w in out["warnings"]), out["warnings"]
    E       AssertionError: []
    E       assert False
    E        +  where False = any(<generator object test_a_broken_shown_record_is_a_warning_never_a_refusal.<locals>.<genexpr> at 0x10b7bdcb0>)
    1 failed, 302 deselected in 1.71s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_land.py -k "broken_shown" 2>&1 | grep -E "^E |^>|passed|failed" | head -5
Exit: 0
Output:
    >       assert any(factory.landing.LAND_SHOWN in w for w in out["warnings"]), out["warnings"]
    E       AssertionError: []
    E       assert False
    E        +  where False = any(<generator object test_a_broken_shown_record_is_a_warning_never_a_refusal.<locals>.<genexpr> at 0x10a3c1a40>)
    1 failed, 302 deselected in 0.79s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_land.py -k "without_asking or terms_are_the_same or broken_shown or asking_records or keeps_each_change or line_gained or joined_and or leads_with" 2>&1 | tail -2
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 295 deselected in 11.17s

### Call 35

Command:
    cat >> tests/test_land.py <<'EOF'


    @pytest.mark.portable
    def test_an_item_carries_its_parts_head() -> None:
        """510 R4: an item is a `  - ` line with its continuation, under its part's head; a single
        line is an item of its own, never another item's continuation, and heads the items under it."""
        lines = [
            "001-a — a title",
            "  Impact: major (its approver's)",
            "  Person's steps:",
            "  - upload the build",
            "  to the store",
            "  Skills' cases (at most $5): one, two",
            "  - failed: one (grader)",
            "  Host's probe: refused",
        ]
        assert factory.landing.block_items(lines) == [
            (None, "001-a — a title"),
            (None, "Impact: major (its approver's)"),
            ("Person's steps", "upload the build to the store"),
            (None, "Skills' cases (at most $5): one, two"),
            ("Skills' cases", "failed: one (grader)"),
            (None, "Host's probe: refused"),
        ]


    @needs_uv
    def test_asking_is_refused_to_an_agent_and_to_autopilot(tmp_path, capsys, monkeypatch) -> None:
        """510 R7: only a question a person is asked is recorded: `--asking` refuses, writing nothing,
        in an agent's session and under autopilot; the plain reading is theirs still."""
        root = _repo(tmp_path)
        _signalled(root, "refused")
        record, text = _shown_files(root)
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        code, out = _asked(capsys, root)
        assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
        assert not record.exists() and not text.exists()
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and out["shown"], out
        monkeypatch.delenv(factory.AGENT_SESSION_ENV)
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        code, out = _asked(capsys, root)
        assert code == 1 and "autopilot" in out["refusals"][0], out
        assert not record.exists() and not text.exists()
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and out["shown"], out
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "carries_its_parts_head or refused_to_an_agent" 2>&1 | grep -E "^E |^>|passed|failed" | head -6
Exit: 0
Output:
    >       assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
    E       AssertionError: {'batch': [{'change': '001-refused', 'worktree': '<tmp>/pytest-of-j...ees/001-refused', 'decision': 'READY', 'impact': 'major', ...}], 'excluded': [], 'over_limit':
    E       assert (0 == 1)
    1 failed, 1 passed, 303 deselected in 1.40s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_land.py -k "refused_to_an_agent" 2>&1 | grep -E "^E |^>|passed|failed" | head -6
Exit: 0
Output:
    1 passed, 304 deselected in 1.00s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_land.py -k "refused_to_an_agent" 2>&1 | grep -E "^E |^>|passed|failed" | head -4
Exit: 0
Output:
    >       assert code == 1 and "autopilot" in out["refusals"][0], out
    E       AssertionError: {'batch': [{'change': '001-refused', 'worktree': '<tmp>/pytest-of-j...ees/001-refused', 'decision': 'READY', 'impact': 'major', ...}], 'excluded': [], 'over_limit':
    E       assert (0 == 1)
    1 failed, 304 deselected in 1.15s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_land.py -k "carries_its_parts_head" 2>&1 | grep -E "^E |^>|passed|failed" | head -4
Exit: 0
Output:
                "  - failed: one (grader)",
    >       assert factory.landing.block_items(lines) == [
                ("Skills' cases", "failed: one (grader)"),
    E       assert [(None, '001-...be: refused")] == [(None, '001-...be: refused")]

### Call 39

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py land-check --help
Exit: 0
Output:
    usage: factory.py land-check [-h] [--asking] [ids ...]

    positional arguments:
      ids

    options:
      -h, --help  show this help message and exit
      --asking    the question is being asked: record what it shows

### Call 40

Command:
    uv run --quiet python -c "
    from pathlib import Path
    p = Path('tests/test_skills.py'); s = p.read_text(encoding='utf-8')
    old = '\"sdlc-factory:land\": [\"\`land-check\`\\'s \`shown\`\"],'
    assert old in s, 'missing'
    p.write_text(s.replace(old, '\"sdlc-factory:land\": [\"\`land-check --asking\`\\'s \`preview\`\"],'), encoding='utf-8', newline='\n')
    " && grep -n '"sdlc-factory:land"' tests/test_skills.py && uv run --group dev pytest -q tests/test_skills.py -k "names_its_preview and land" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    85:    "sdlc-factory:land",
    203:    "sdlc-factory:land": ["factory.land", "factory.land.moves"],
    215:        "sdlc-factory:land", "sdlc-factory:decide", "sdlc-factory:autopilot",
    315:    "sdlc-factory:land": ["`land-check --asking`'s `preview`"],
    1994:    land = frontmatter.load(BY_ID["sdlc-factory:land"]).content
    2006:    land = frontmatter.load(BY_ID["sdlc-factory:land"]).content
    2028:    land = frontmatter.load(BY_ID["sdlc-factory:land"])
    2044:    land = frontmatter.load(BY_ID["sdlc-factory:land"])
    2046:    assert sorted(_bash_rules(BY_ID["sdlc-factory:land"])) == sorted(
    2075:    land = frontmatter.load(BY_ID["sdlc-factory:land"]).content
    2116:    land = frontmatter.load(BY_ID["sdlc-factory:land"]).content
    2788:    owner = {"--task reask": "sdlc-factory:build", "--task land-reask": "sdlc-factory:land"}
    2798:    land = _skill_text(BY_ID["sdlc-factory:land"])
    2909:        BY_ID["sdlc-factory:land"],
    E           AssertionError: sdlc-factory:land: its preview names no "`land-check --asking`'s `preview`": "`land-check`'s `shown`, exactly as printed,"
    E           assert False
    E            +  where False = _names("`land-check`'s `shown`, exactly as printed,", "`land-check --asking`'s `preview`")

### Call 41

Command:
    sed -n 1990,2060p tests/test_skills.py; grep -n "def _preview_holds" -A14 tests/test_skills.py
Exit: 0
Output:
        assert flat.index("factory.py accept <NNN>") < flat.index("train --begin")
        assert flat.index("factory.py cases <NNN>") < flat.index("train --begin")
        assert flat.index("train --begin") < flat.index("train --run")
        for word in ("train --cancel", "way_on", "`cause`", "train --eject <NNN>", "train --stop"):
            assert word in flat, word
    262:def _preview_holds(name: str) -> str:
    263-    """What `name`'s WAIT says its yes options' preview holds, or "" when it says nothing."""
    264-    found = PREVIEW_CLAUSE_RE.search(" ".join(_wait_section(name).split()))
    265-    return found.group(1).strip() if found else ""
    266-
    267-
    268-@pytest.mark.parametrize("name", sorted(GATED))
    269-def test_every_wait_asks_in_a_dialog(name: str) -> None:
    270-    """The gate is the plugin's main moment, and a line of text at the end of a draft is its least
    271-    prominent; on a phone its answers aren't even offered. Each WAIT asks in a dialog, approves
    272-    only on an explicit yes, and falls back to the text where no dialog can be shown. Its yes
    273-    options carry what the yes writes as their `preview`, so a draft that never reached the screen
    274-    is never approved unseen (210): past 40 lines, the preview keeps its approving part and names
    275-    where the rest is, and the text fallback asks right after what the preview holds."""
    276-    wait = _wait_section(name)

### Call 42

Command:
    grep -n "PREVIEW_CLAUSE_RE =" -A6 tests/test_skills.py
Exit: 0
Output:
    257:PREVIEW_CLAUSE_RE = re.compile(
    258-    r"`header` the skill's name, and (.+?) as the `preview` of each yes option"
    259-)
    260-
    261-
    262-def _preview_holds(name: str) -> str:
    263-    """What `name`'s WAIT says its yes options' preview holds, or "" when it says nothing."""

### Call 43

Command:
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    574 passed in 2.86s

### Call 44

Command:
    sed -n 555,562p AGENTS.md
Exit: 0
Output:
      `WAIT`, in `SKILL.md`, which asks its literal question in an `AskUserQuestion` dialog (2–4
      answers, publish's `no` first, only a chosen yes approves), its yes options carrying what the yes
      writes as their `preview` (cut past 40 lines to its approving part, naming where the rest is;
      the script's own text where a script renders it, as `preflight --preview`, `start`'s and
      `agent`'s `preview` and `land-check`'s `shown`), and as text, right after the preview's text,
      where none can be shown (`test_every_wait_asks_in_a_dialog`,
      `test_every_wait_names_its_preview`); where the script gives `details` beside its `question`,
      the dialog offers `show the details`, which prints them and asks again, approving nothing;

### Call 45

Command:
    sed -n 1,12p plugins/factory/scripts/landing.py; git grep -n "land-check" -- AGENTS.md docs plugins/factory/README.md | grep -i "read-only\|writes nothing" | cut -c1-220
Exit: 0
Output:
    """landing — the factory's landing, apart from `factory.py` so a review can name it.

    What lives here is the factory's one place that commits: `land` (`cmd_land()`,
    `cmd_land_close()`, which moves a change's branch onto the base past the `Close` commits before
    it), `land-check`, `land-verdicts` and `precheck`, the dispositions, the signals and the read-only
    list, every commit and amend (`_land_commit()`, `_amend_record()`, `_amend_patch()`) and the
    helpers both halves of the landing call. The train (`train`, its state `TRAIN_STATE` in the git
    common dir, `train --run`'s loop under `TRAIN_RUN_LOCK`) and `resolve` (`cmd_resolve()` and the
    rebase it stacks a change with) are `train.py`'s, and the patch round's commands and their own
    readers `patch_round.py`'s (500), each reached as `factory.train.<name>` and
    `factory.patch_round.<name>`. This repo lists the file in `[review] sensitive`, read from the base
    branch, so a change touching it is reviewed at full depth with the security reviewer, while a
    AGENTS.md:344:`land-check` runs the same way (365), the only host commands a read-only reading

### Call 46

Command:
    cat .sdlc/work/510-landing-preview-says-what-changed/runs/spec-questions.md | head -40; ls .sdlc/work/510-landing-preview-says-what-changed/
Exit: 0
Output:
    **Resolved from the code or by the design:**
    - *What a "same batch" is:* the record is keyed by change, with the last batch kept for `new to the batch` and `left the batch` (R3, R4). Keying by batch would show a put-back change as all new, and putting a change back is the case the int
    - *Who writes the record:* `land-check` with `--asking`, run once at the start of Step 2, so the run that records is the run whose output is asked. `train --begin` runs only after a yes, and a separate command would rebuild `shown` a second
    - *By line or by part:* by item, with its part head (`+ Acceptance checks: …`). Items come from `land_shown()`'s own block shape.
    - *Where the full text goes:* the git common dir, beside the record, where the landing's state lives and out of reach of an agent's Write tool (R2, R6).
    - *Whether `details` gets the same treatment:* no. Only `shown`, through the new `preview`. `details` and `question` stay exactly as they are (R5).
    - *Nits:* the prompt offered none on these paths and the intent names none, so none are taken in and the Requirements section has no `Nits taken in:` line.
    - *Design notes:* the prompt named none, so none were read.

    **Left for the person:**
    - *Listing the write.* `--asking` is a write before the landing's WAIT, of state in the git common dir. I treated it like the train state that `train`'s reading writes in Step 0, so it isn't added to AGENTS.md's list of eight writes before
    - *The extra run.* Step 2's `--asking` run is one more `land-check` per question, so each change's preflight and `[land] probe` run again. The alternative is to have Step 1's last run carry the flag, which saves that run but makes the rule
    - *Step 1.* Step 1 still prints the whole batch above the question. Only the dialog's preview opens with the difference. Shortening Step 1 on a repeat showing is a separate change if you want it.
    - *The first showing's cut line.* On a first showing, the preview's last line now names the file instead of "shown above". The question's wording is unchanged and the skill's existing 40-line rule already allows this. If "reads as it does t
    intent.md
    plan.md
    runs
    spec.md

### Call 47

Command:
    grep -q "sdlc-factory-land-shown" plugins/factory/README.md && grep -q "land-check\`'s \`preview\`" AGENTS.md && ! grep -q "land-check\`'s \`shown\`), and as text" AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 48

Command:
    git grep -n "sdlc-factory-[a-z-]*\.\(json\|md\)" -- docs README.md plugins/factory/README.md AGENTS.md | cut -c1-180 | head -30; git grep -n '"shown"' -- plugins/factory/scripts/autopilot.py scripts/board.py | head
Exit: 0
Output:
    AGENTS.md:453:no history or CPU reading (`sdlc-factory-machine-history.jsonl`, `measured_cores()`, 366), of the
    docs/FEATURES.md:82:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy ha
    docs/REFERENCE.md:388:`sdlc-factory-machine-history.jsonl` in the git common dir, and a step with 5 runs of its step and
    docs/REFERENCE.md:1304:the record is vouched for first in the factory's records ledger, `sdlc-factory-records.jsonl` in the
    docs/REFERENCE.md:2518:  supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git common dir, beside the train's
    docs/REFERENCE.md:2704:`sdlc-factory-trains.jsonl`), `wait_pool` and `wait_memory` (a factory step waiting for the
    plugins/factory/README.md:44:`sdlc-factory-land-shown.json`, each change's terms as last shown, and
    plugins/factory/README.md:45:`sdlc-factory-land-shown.md`, the preview whole, which the preview's last line names when it is
    plugins/factory/README.md:371:  hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
    plugins/factory/README.md:417:  `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level (a round's gate
    plugins/factory/README.md:456:  (`sdlc-factory-command-slots-off.json`, below) is the guard should a later version bind
    plugins/factory/README.md:459:  `sdlc-factory-claude-seen.json` in the git common dir, from the version it already read, and
    plugins/factory/README.md:499:  that ran without its slot. That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the
    plugins/factory/README.md:530:  `sdlc-factory-machine-reading.json`, both in the git common dir, with, from a step admitted by
    plugins/factory/README.md:906:deploy handling*) is kept in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git
    plugins/factory/README.md:1393:the bounds and the base branch's `[autopilot]` in `sdlc-factory-autopilot.json` in the git common
    plugins/factory/scripts/autopilot.py:1957:            "candidates": found, "question": question, "shown": "\n".join(shown),

### Call 49

Command:
    git grep -n "land-check" -- docs/FEATURES.md docs/PROCESS.md | cut -c1-250; git grep -n "\-\-asking" -- . ':!tests' | cut -c1-150 | head
Exit: 0
Output:
    docs/PROCESS.md:46:  test -->|factory batch| land["/sdlc-factory:land<br/>calls: config, train, land-check, accept, cases, sdlc-path, instruct<br/>ships and closes each change in a train, the gate at its tip"]
    plugins/factory/README.md:43:from `land-check --asking`, which records what it shows in the git common dir, never a checkout:
    plugins/factory/README.md:46:cut. A plain `land-check` writes neither; `--asking` is refused in an agent's session and under
    plugins/factory/scripts/factory.py:13399:    arg("--asking", action="store_true", help="the question is being asked: record what it shows"),
    plugins/factory/scripts/landing.py:920:# --asking` (`write_shown()`), never committed. A way to read the terms, never the terms.
    plugins/factory/scripts/landing.py:1055:    """Why `land-check --asking` may not record a question here (510 R7), or None: only a question
    plugins/factory/scripts/landing.py:1060:            "land-check --asking records the question a person is asked, never in an agent's "
    plugins/factory/scripts/landing.py:1064:        return "land-check --asking records the question a person is asked: autopilot asks no one"
    plugins/factory/skills/land/SKILL.md:106:`preview`, the dialog's text, `changed` then `shown`, cut past 40 lines (`--asking`, run only in
    plugins/factory/skills/land/SKILL.md:184:`--asking`: this run's output is the question asked, and it records what the question shows (in
    plugins/factory/skills/land/SKILL.md:188:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check <NNN…> --asking

### Call 50

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_skills.py
Exit: 1
Output:
    E501 Line too long (117 > 100)
       --> plugins/factory/scripts/landing.py:847:101
        |
    846 | def land_blocks(batch: list[dict]) -> list[str]:
    847 |     """Each change's block of what the batch's question calls `as shown`, for the dialog to show beside its yes: each
        |                                                                                                     ^^^^^^^^^^^^^^^^^
    848 |     change by its name and intent's title, its approver's impact (or none proposed) right under
    849 |     it (275 R1), then each part `land_parts()` gives it, only those it
        |

    E501 Line too long (104 > 100)
        --> tests/test_land.py:7447:101
         |
    7447 | # ---------------------------------------------------------------- what changed since it was shown (510)
         |                                                                                                     ^^^^

    Found 2 errors.

### Call 51

Command:
    sed -n 846,850p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def land_blocks(batch: list[dict]) -> list[str]:
        """Each change's block of what the batch's question calls `as shown`, for the dialog to show beside its yes: each
        change by its name and intent's title, its approver's impact (or none proposed) right under
        it (275 R1), then each part `land_parts()` gives it, only those it
        has: its checks (each passed one saying so), its person's steps, its cases and their cap,

### Call 52

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_skills.py
Exit: 0
Output:
    All checks passed!
    4 files already formatted

### Call 53

Command:
    uv run --group dev pytest -q tests/test_land.py -k "without_asking or terms_are_the_same or broken_shown or asking_records or keeps_each_change or line_gained or joined_and or leads_with or carries_its_parts_head or refused_to_an_agent"
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed, 295 deselected in 16.67s

### Call 54

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_windows.py tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 20%]
    ........................................................................ [ 27%]
    ........................................................................ [ 34%]
    ........................................................................ [ 40%]
    ........................................................................ [ 47%]
    ........................................................................ [ 54%]
    ........................................................................ [ 61%]
    ........................................................................ [ 68%]
    ........................................................................ [ 74%]
    ........................................................................ [ 81%]
    ........................................................................ [ 88%]
    ........................................................................ [ 95%]
    ..................................................                       [100%]
    1058 passed in 48.17s

### Call 55

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 510
Exit: 1
Output:
                impact = c.get("impact")
                lines.append(
                    f"  Impact: {impact} (its approver's)" if impact else "  Impact: none proposed"
                )
                lines += listed("Acceptance checks", [
                    f"{k['name']}: {k['command']}"
                    + (" (passed on the build as it stands)" if k.get("passed") else "")
                    for k in c["checks"]
                ])  # fmt: skip
                lines += listed("Person's steps", c.get("person") or [])
                if c["cases"]:
    >               scope = ", ".join(c["cases"]["scope"])
                                      ^^^^^^^^^^^^^^^^^^^
    E               KeyError: 'scope'

    plugins/factory/scripts/landing.py:878: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - KeyError: 'scope'
    2 failed, 7582 passed, 69 skipped in 446.84s (0:07:26)

### Call 56

Command:
    grep -n "land_shown\"" tests/*.py; grep -n "def test_an_unset_probe_runs_nothing_and_land_check_reads_as_before" -A40 tests/test_land.py | grep -n "land_shown\|shown"
Exit: 75
Output:
    510-landing-preview-says-what-changed: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 57

Command:
    grep -n "land_shown\"" tests/*.py
Exit: 0
Output:
    tests/test_autopilot.py:336:    monkeypatch.setattr(L, "land_shown", lambda batch: "shown")

### Call 58

Command:
    uv run --group dev pytest -q tests/test_land.py -k test_an_unset_probe_runs_nothing_and_land_check_reads_as_before 2>&1 | grep -E "^E |^>|passed|failed" | head -10; grep -n "def test_an_unset_probe_runs_nothing_and_land_check_reads_as_before" tests/test_land.py
Exit: 0
Output:
    >       assert sorted(unset) == ["auto", "batch", "clear", "details", "excluded", "limit",
    E       AssertionError: assert ['auto', 'bat...xcluded', ...] == ['auto', 'bat... 'limit', ...]
    E
    E         At index 2 diff: 'changed' != 'clear'
    E         Left contains 2 more items, first extra item: 'typed'
    E         Use -v to get more diff
    1 failed, 304 deselected in 0.96s
    6909:def test_an_unset_probe_runs_nothing_and_land_check_reads_as_before(

### Call 59

Command:
    sed -n 6909,6945p tests/test_land.py
Exit: 0
Output:
        assert sorted(unset) == ["auto", "batch", "clear", "details", "excluded", "limit",
                                 "over_limit", "question", "shown", "typed", "warnings"]  # fmt: skip
        monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
        _probe_main(root, f"[land]\nbatch = 5\nprobe = '{SPLIT_PROBE}'\n")
        _, passed = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert (tmp_path / "probe.log").is_file(), "the probe ran"
        assert passed == unset


    @needs_uv
    def test_land_check_probes_each_change_once_with_its_own_checkout(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """365 R7: `land-check` over two changes runs the probe twice, each given its own
        `{checkout}`."""
        root = _repo(tmp_path)
        one, two = _ready(root, "one", "one's"), _ready(root, "two", "two's")
        log = tmp_path / "probe.log"
        monkeypatch.setenv("PROBE_LOG", str(log))
        _probe_main(root, f"[land]\nprobe = '{SPLIT_PROBE}'\n")

### Call 60

Command:
    sed -n 330,345p tests/test_autopilot.py
Exit: 0
Output:
            "ready",
            lambda root: [{"change": NAME, "worktree": str(root), "decision": "READY", "overlaps": []}],
        )
        monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg: [])
        monkeypatch.setattr(L, "unrecovered", lambda paths, recover: [])
        monkeypatch.setattr(L, "land_question", lambda *a, **k: "the question")
        monkeypatch.setattr(L, "land_shown", lambda batch: "shown")
        code, out = _run(capsys, L.cmd_land_check, root, [])
        entry = out["batch"][0]
        assert (
            len(entry["signal_kinds"]) == len(entry["signals"]) and "sensitive" in entry["signal_kinds"]
        )


    def test_autopilot_holds_a_change_with_a_person_step(tmp_path, monkeypatch) -> None:
        """250 R11: a change whose `land-check` signals include a person's step is held for the

### Call 61

Command:
    uv run --group dev pytest -q tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before tests/test_autopilot.py::test_every_signal_has_a_kind
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 21.96s

### Call 62

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_skills.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_skills.py tests/test_autopilot.py
Exit: 0
Output:
    All checks passed!
    5 files already formatted

### Call 63

Command:
    uv run --quiet --script scripts/sdlc.py vet 2>&1 | grep -E "510|problems|\"ok\"" | head -10
Exit: 0
Output:
    (Bash completed with no output)

### Call 64

Command:
    uv run --quiet --script scripts/sdlc.py vet; echo "exit $?"
Exit: 0
Output:
    ■ Problems: 0
        none ✅
    exit 0

### Call 65

Command:
    uv run --quiet --script scripts/sdlc.py vet
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 66

Command:
    ! git grep -n "land-check\`'s \`shown\`" -- AGENTS.md README.md docs plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 67

Command:
    git status --short && git diff --stat && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_skills.py
    ?? .sdlc/work/510-landing-preview-says-what-changed/
     AGENTS.md                            |   2 +-
     plugins/factory/README.md            |  10 ++
     plugins/factory/scripts/factory.py   |   3 +-
     plugins/factory/scripts/landing.py   | 203 +++++++++++++++++++++++++-
     plugins/factory/skills/land/SKILL.md |  35 +++--
     tests/test_autopilot.py              |   3 +-
     tests/test_land.py                   | 273 ++++++++++++++++++++++++++++++++++-
     tests/test_skills.py                 |   2 +-
     8 files changed, 507 insertions(+), 24 deletions(-)
    483aa447 Close 506-status-leaves-out-taken-nits

