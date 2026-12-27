# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: afa01aae-6eb4-4f52-9bf0-a8d6027e0cad
Task: build

### Call 1

Command:
    ls .sdlc/work/622-stage-line-test-and-patched-line && cat .sdlc/work/622-stage-line-test-and-patched-line/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - The test still proves 611 R5: one stage line per captured call, for each case it covers.
    - A round with the person's words keeps naming them exactly as today.

    ## Open questions

    ## Approach

    In `tests/test_machine.py`, change the stopped call's pipeline so its first stage writes nothing
    (`set -e; true | false`), and its expected first line to match (`<key>` or `<key> 0 1`, as
    today), or keep `echo a | false` and accept `141` for the first stage too; the builder picks the
    one that keeps the test's meaning plainest. In `plugins/factory/scripts/landing.py`, give
    `_patched_line()` the ask record's `cause` (`ask["cause"]`, which `read_patch_ask()` already
    returns): with nothing in `said`, it writes the cause, `the landing gate (<its GATE: record>)` for
    `gate`, and the cause's own name for any other, never `the person's words`. Its docstring says so.
    Add a test that builds a gate round's ask record with no answers, kept lines or directions and
    checks the paragraph names the gate and holds no `person`.
    ?? .sdlc/work/622-stage-line-test-and-patched-line/
    b8a3eb4e File 2026-12-27-9, 2026-12-27-10
    f3bc440a Close 604-marshal-adds-ready-changes
    21b2abf2 The marshal adds ready changes with no signal to a train under way

### Call 2

Command:
    grep -n "_patched_line" -r plugins tests | head; grep -n "echo a | false" -n tests/test_machine.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2618:    snapshot to compare), a `Patched (patch-<k>): …` paragraph (`_patched_line()`) for each done
    plugins/factory/scripts/landing.py:2673:        _patched_line(folder, k, asks[k])
    plugins/factory/scripts/landing.py:3254:def _patched_line(folder: Path, k: int, ask: dict) -> str:
    plugins/factory/scripts/landing.py:3272:    (`_patched_line()`), and its `build/patch-<k>.amended` record's path and text. The one reading
    plugins/factory/scripts/landing.py:3289:        "k": k, "ask": ask, "paths": paths, "line": _patched_line(folder, k, ask),
    plugins/factory/scripts/landing.py:3324:    `Patched (patch-<k>): …` paragraph (`_patched_line()`) put just before the message's last
    tests/test_modules.py:320:    "_amend_patch", "_write_amended", "_patch_plan", "_patch_item", "_patched_line", "PATCH_STRAYS",
    5581:    "set -e; echo a | false",
    5589:    "echo a | false",
    5691:    stopped, exited, bare = "set -e; echo a | false", "exit 3; echo a | cat", "echo a | cat; exit 3"

### Call 3

Command:
    sed -n 3230,3300p plugins/factory/scripts/landing.py; sed -n 5570,5600p tests/test_machine.py; sed -n 5680,5740p tests/test_machine.py
Exit: 0
Output:
        assert factory.staged_script(quoted, "bash", stages) != quoted


    def test_what_command_run_decides_reads_the_script_as_handed(tmp_path, monkeypatch, capfd) -> None:
        """607 R3: a slot-free piped read stays slot-free, noted once in the log, holding nothing,
        and a piped `pytest` is still sized `suite`: each decided from the script as handed, never
        the one with the capture."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.chdir(root)
        stages, log = _stage_file(tmp_path), tmp_path / "log.txt"
        read = _tool("cat README.md | head -1")
        assert _staged_run(root, read, stages, log) == 0
        assert len(log.read_text(encoding="utf-8").splitlines()) == 1
        use = root / ".sdlc" / "work" / NAME / factory.run_records.MACHINE_USE
        assert not use.exists(), "slot-free: no hold, so no use row"
        sized = []
        real = factory.command_kind

        def kind(script: str, remote: bool = False) -> str:
            sized.append((script, real(script, remote)))

### Call 4

Command:
    grep -n "def read_patch_ask" -A60 plugins/factory/scripts/patch_round.py | grep -n -i -E "cause|gate|return|def " | head -40; grep -n "_patched_line\|Patched (patch" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:2219:PATCH_LINE = "Patched (patch-1): R1: say more"
    tests/test_land.py:2262:    `Patched (patch-1): …` paragraph just before the trailers, the worktree left clean; a second
    tests/test_land.py:2280:    assert body.count("Patched (patch-") == 1, body
    tests/test_land.py:2315:    rerun, the refusal gone, makes one commit whose message holds the `Patched (patch-1):`
    tests/test_modules.py:320:    "_amend_patch", "_write_amended", "_patch_plan", "_patch_item", "_patched_line", "PATCH_STRAYS",
    tests/test_train.py:4948:    `pre`: its paths, and a `Patched (patch-1): …` paragraph just before the trailers, once. An
    tests/test_train.py:4988:    line = "Patched (patch-1): land-1: behaviour: bb.txt:1: say more"
    tests/test_train.py:4996:    assert _git(bb, "rev-parse", "HEAD") == head and body.count("Patched (patch-1)") == 1
    tests/test_train.py:5041:    assert "\n\nPatched (patch-1): R1: say more\n\nSdlc-Landed: by=person" in message, message
    tests/test_train.py:6977:    change 2 with its `Patched (patch-1):` paragraph and without what the gate refused."""

### Call 5

Command:
    grep -rn "def read_patch_ask" plugins/factory/scripts/; grep -rn '"cause"' plugins/factory/scripts/*.py | head -20; grep -rn '"gate"' plugins/factory/scripts/patch_round.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/train.py:909:                    **{k: v for k, v in need.items() if k != "cause"})  # fmt: skip
    plugins/factory/scripts/train.py:1041:                    if any(r["cause"] == "conflict" and r["hit"] == name and r["key"] != key
    plugins/factory/scripts/train.py:1085:                "cause": "gate", "gate": {"file": red["file"], "attempt": red["attempt"]},
    plugins/factory/scripts/train.py:1108:            return patching(name, {"cause": "review", "kept": kept}, failure)
    plugins/factory/scripts/train.py:1172:            "cause": "review", "kept": [f"patch-{k}: {line}" for line in done["kept"]],
    plugins/factory/scripts/train.py:1175:    empty = ask["cause"] == "gate" and amended.read_text(encoding="utf-8").split() == ["none"]
    plugins/factory/scripts/train.py:1206:    if need["cause"] == "gate":
    plugins/factory/scripts/train.py:1217:            if ask["cause"] != "gate" or not report.is_file():
    plugins/factory/scripts/train.py:2028:    row = {"at": factory._utc_now(), "land": factory.land_round(folder), "cause": cause,
    plugins/factory/scripts/train.py:2061:    out = {"change": name, "state": "ejected", "reason": reason, "cause": cause, "undo": None,
    plugins/factory/scripts/patch_round.py:383:                 "recorded": False, "train": False, "kept": [], "gate": None}  # fmt: skip
    plugins/factory/scripts/patch_round.py:410:    gate = factory.patch_path(folder, k, "gate")
    plugins/factory/scripts/patch_round.py:420:        return {**out, "next": "gate"}
    plugins/factory/scripts/patch_round.py:423:            return {**out, "next": "gate"}
    plugins/factory/scripts/patch_round.py:428:        return {**out, "next": "gate"}
    plugins/factory/scripts/patch_round.py:496:        return {**out, "next": "check", "gate": gate_due}
    plugins/factory/scripts/patch_round.py:597:    if cause == "gate":
    plugins/factory/scripts/patch_round.py:791:    if red := need.get("gate"):
    plugins/factory/scripts/patch_round.py:914:        if ask["gate"]:
    plugins/factory/scripts/patch_round.py:915:            red = folder.parent / ask["gate"]["file"]

### Call 6

Command:
    sed -n 4425,4500p plugins/factory/scripts/factory.py; sed -n 780,800p plugins/factory/scripts/patch_round.py; sed -n 908,920p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
            f"TERMS: {kind}: {item}" for kind in factory.TERMS_SAID for item in sorted(terms[kind])
        ]
        lines.append(f"BASE-TREE: {tree}")
        lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]
        text = "\n".join(lines) + "\n"
        path = factory.patch_path(folder, k, "ask")
        try:
            if ask["kept"]:
                kept = "".join(f"\n{c['round']}: {c['role']}: {c['change']}" for c in ask["kept"])
                told.append(factory.prompt_part("patch", "kept", kept=kept + "\n"))
            for d in ask["directions"]:
                if (words := read_patch_words(folder, d)) is not None:
                    told.append(factory.prompt_part("patch", "direction", id=d, words=words))
            if ask["gate"]:
                red = folder.parent / ask["gate"]["file"]
                if not red.exists() and (state := factory.read_train(root)):
                    # A red the marshal laid on this change from the tip's record, which is held in
                    # the tip's own checkout (596 R24): named where it is.
                    red = factory.train._red_record(state, {}, ask["gate"]) or red
                shown = red.relative_to(root) if red.is_relative_to(root) else red

### Call 7

Command:
    sed -n 1,60p tests/test_land.py | grep -n "import\|landing\|factory =" ; sed -n 2210,2260p tests/test_land.py; grep -n "PATCH_DIRECTION_RE\|PATCH_RECORDS = \|\"words\"" plugins/factory/scripts/run_records.py; grep -n "def read_patch_words" -A12 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    @needs_uv
    def test_a_patch_round_done_before_the_first_landing_goes_into_its_commit(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """480 R1, R2: one `land` of a change at `stage: test` with a done patch round makes one
    ugrep: warning: plugins/factory/scripts/run_records.py: No such file or directory
    46:def read_patch_words(folder: Path, ident: str) -> str | None:
    47-    """The words of `ident` (`R3`) for a patch round: the person's `(person, patch)` line, or a
    48-    carried fix's `(person, fix)` line (`landing.read_fix_words()`); None for neither."""
    49-    path = folder / "decisions.md"
    50-    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    51-        m = factory.PATCH_WORDS_RE.match(line)
    52-        if m and m.group(1) == ident:
    53-            return m.group(2)
    54-    return factory.landing.read_fix_words(folder, ident)
    55-
    56-
    57-def _patch_diff(root: Path, base_tree: str) -> tuple[str | None, list[str] | None]:
    58-    """The worktree's tree now (`worktree_tree()`) and the paths that differ from `base_tree`

### Call 8

Command:
    grep -rn "PATCH_\(CAUSE\|GATE\|DIRECTION\|BASE\|OPENED\)_RE =" scripts plugins -A1
Exit: 0
Output:
    scripts/run_records.py:1168:PATCH_DIRECTION_RE = re.compile(r"^DIRECTION: (R\d+)\s*$")
    scripts/run_records.py:1169:PATCH_BASE_RE = re.compile(r"^BASE-TREE: ([0-9a-f]{40,64})\s*$")
    scripts/run_records.py-1170-PATCH_UNTRACKED_RE = re.compile(r"^UNTRACKED: (.+?)\s*$")
    --
    scripts/run_records.py:1174:PATCH_OPENED_RE = re.compile(r"^OPENED-BY: train (\S+)\s*$")
    scripts/run_records.py:1175:PATCH_CAUSE_RE = re.compile(r"^CAUSE: (gate|review)\s*$")
    scripts/run_records.py:1176:PATCH_GATE_RE = re.compile(r"^GATE: (\S+) attempt (\d+)\s*$")
    scripts/run_records.py-1177-PATCH_TERMS_RE = re.compile(r"^TERMS: ([a-z]+): (.+?)\s*$")

### Call 9

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    E
    E         - Patched (patch-1): the landing gate (622-reopen-drafts/build/land-1.gate.md attempt 2)
    E         + Patched (patch-1): the person's words

    tests/test_land.py:2233: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person
    1 failed in 1.23s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 0.15s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Patched (patch-1): the landing's gate
    E       assert "Patched (pat...anding's gate" == 'Patched (pat...md attempt 2)'
    E
    E         - Patched (patch-1): the landing gate (622-reopen-drafts/build/land-1.gate.md attempt 2)
    E         + Patched (patch-1): the landing's gate

### Call 12

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Patched (patch-2): R1
    E       assert 'Patched (patch-2): R1' == 'Patched (pat... R1: say more'
    E

### Call 13

Command:
    uv run --group dev pytest -q "tests/test_machine.py::test_every_captured_run_leaves_one_stage_line" tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person tests/test_modules.py 2>&1 | tail -3; uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_machine.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_machine.py
Exit: 0
Output:
    ........................................................................ [ 69%]
    ...............................................................          [100%]
    207 passed in 39.50s
    All checks passed!
    3 files already formatted

### Call 14

Command:
    grep -n "def staged_script" -A50 plugins/factory/scripts/factory.py | grep -n "trap\|EXIT\|key" | head
Exit: 0
Output:
    6:10215-    `<evidence.stage_key()> <exit> …` to the file `stages`, and gives back the command's exit,
    23:10232-    key, path = evidence.stage_key(command), shlex.quote(str(stages))
    25:10234-        f'{{ __sdlc_stages=("$?" "${{{status}[@]}}"); __sdlc_line={key}; '

### Call 15

Command:
    sed -n 10228,10260p plugins/factory/scripts/factory.py
Exit: 0
Output:
        return f"{before}eval {word}{rest} && pwd -P >| {shlex.quote(cwd_file)}"


    def _shell_parses(shell: str, command: str) -> bool:
        """Whether `shell` reads `command`, an agent's own, with no syntax error (`-n`, which runs
        nothing) (607 R2): a capture joined to a command the shell can't parse would change the error
        the agent sees, the capture's own text in it, so none follows one. Read by its error, not its
        exit: zsh's `-n` gives a negated pipe (`! a | b`) the exit of a `!` on the pipe it didn't run
        (607 F12). False when it can't tell."""
        try:
            done = subprocess.run(
                [shell, "-n", "-c", command], stdin=subprocess.DEVNULL, capture_output=True,
                encoding="utf-8", errors="replace", timeout=10, env=child_env(),
            )  # fmt: skip
        except (OSError, subprocess.TimeoutExpired):
            return False
        return done.returncode == 0 or not done.stderr.strip()


    def _note_unstaged(stages: Path, command: str, line: str | None = None) -> None:

### Call 16

Command:
    uv run --group dev pytest -q "tests/test_machine.py::test_every_captured_run_leaves_one_stage_line" 2>&1 | grep -E "^E   |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['7d0f78c14846512c
    E         ', '31b28a86e02aee13
    E         ', '965ea88b4974ae49
    E         ']
    E       assert ['7d0f78c1484...8b4974ae49\n'] == ['7d0f78c1484...74ae49 2 0\n']
    E

### Call 17

Command:
    git diff --stat && for i in 1 2 3 4 5; do uv run --group dev pytest -q -p no:randomly "tests/test_machine.py::test_every_captured_run_leaves_one_stage_line" 2>&1 | tail -1; done
Exit: 0
Output:
     plugins/factory/scripts/landing.py | 13 +++++++++++--
     tests/test_land.py                 | 21 +++++++++++++++++++++
     tests/test_machine.py              |  4 +++-
     3 files changed, 35 insertions(+), 3 deletions(-)
    2 passed in 1.56s
    2 passed in 1.50s
    2 passed in 1.53s
    2 passed in 1.53s
    2 passed in 1.59s

### Call 18

Command:
    git grep -n "the person's words\"\|Patched (patch-" -- docs README.md plugins/factory/README.md plugins/factory/skills | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:349:  amended into that commit (`Patched (patch-<k>): …`) when
    plugins/factory/skills/land/SKILL.md:282:archived, and its `Patched (patch-<k>):` lines), ejected

### Call 19

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 622 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    622-stage-line-test-and-patched-line: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $56 would carry it there

### Call 20

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 622 > /dev/null 2>&1; echo "exit $?"; git status --short
Exit: 0
Output:
    exit 0
     M plugins/factory/scripts/landing.py
     M tests/test_land.py
     M tests/test_machine.py
    ?? .sdlc/work/622-stage-line-test-and-patched-line/

## Run 2

Session: afa01aae-6eb4-4f52-9bf0-a8d6027e0cad
Task: mend
Replaced: ae261f9fb06feecd

### Call 1

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.13s

### Call 2

Command:
    uv run --group dev pytest -q "tests/test_machine.py::test_every_captured_run_leaves_one_stage_line" tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 34%]
    ........................................................................ [ 69%]
    ...............................................................          [100%]
    207 passed in 34.06s

### Call 3

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_machine.py
Exit: 0
Output:
    All checks passed!

### Call 4

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_machine.py
Exit: 0
Output:
    3 files already formatted

### Call 5

Command:
    git grep -n "the person's words\"\|Patched (patch-" -- docs README.md plugins/factory/README.md plugins/factory/skills
Exit: 0
Output:
    plugins/factory/README.md:349:  amended into that commit (`Patched (patch-<k>): …`) when
    plugins/factory/skills/land/SKILL.md:282:archived, and its `Patched (patch-<k>):` lines), ejected

### Call 6

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 622
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/622-stage-line-test-and-patched-line/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    622-stage-line-test-and-patched-line: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $183 would carry it there

