# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1527ff04-5ef7-4127-8ff0-f85b4f53bde3
Task: build

### Call 1

Command:
    ls .sdlc/work/300-evidence-path-placeholder && cat .sdlc/work/300-evidence-path-placeholder/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - A negated `! X` citation whose pipeline failed only in a stage after `X` is not read as `X`'s red;
      a plain citation is read as today.
    - Every other refusal reads as it does today, and each change has a test that fails without it.

    ## Approach

    - In `plugins/factory/scripts/evidence.py`, normalise the main checkout's path (and so every
      worktree under `.claude/worktrees/`) to `<path-to-clone>` on both sides before matching, in one
      helper the cited and the recorded command both pass through; keep `_placeholders()`'s record
      shape unchanged.
    - In `_part_exit()` / `_expected_run()`, read a pipefail red as telling only for the last stage when
      the citation is negated.
    - Update `plugins/factory/agents/reviewer-behaviour.md`'s evidence lines if they name a form the
      check now reads differently, and the docstring's rules (`test_the_evidence_docstring_holds_the_rules`
      keeps its words).
    - **Moves O6:** a run stops only for evidence it can't trust, not for the repo's own privacy rule.
    ?? .sdlc/work/300-evidence-path-placeholder/
    f6d204ea Close 296-factory-test-gaps
    58a7c07d Close five gaps the factory's test reviewers left in its tests
    60e1d2cc Close 295-docs-and-style-paydown

### Call 2

Command:
    wc -l plugins/factory/scripts/evidence.py && cat plugins/factory/scripts/evidence.py
Exit: 0
Output:
    The record. After each run, `agent` reads every Bash call the session ran itself from its own
    `stream-json` stream (`session_calls()`, the only reader of its `tool_use` and `tool_result`
    entries; a sub-agent's calls left out) into the reply's evidence record,
    `build/<kind>-<n>.evidence.md` or `build/<kind>-<n>.<role>.evidence.md` (`evidence_record()`): one
    `## Run <k>` section a run,
    appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
    none: run in the background, refused, no result) and its output's last `EVIDENCE_TAIL` (20) lines.
    Each credential shape it holds (a private key block, a token, an `Authorization:<redacted>
    a `NAME=value` whose name holds a secret's word) is written as `<redacted>` (`SECRET_SHAPES`), in
    the command and in all of the output before the tail is cut; a record is committed, so a secret in
    it would be in history for good. Each version of the record is vouched for in the records ledger
    before it is written (`factory._vouch()`), and a record the script didn't write is never added to.

    The judgement (`evidence_problems()`, the one judge). Each citation is checked against the
    record's latest run of that exact command, runs of whitespace aside, an echoed exit
    (`; echo "exit: $?"`) dropped and a credential redacted as the record redacts it: one never run,
    one whose last run has no exit, and, for the builder and the resolver, one that exited non-zero, is
    ...
    </persisted-output>

### Call 3

Command:
    grep -n "def _placeholders\|def _own_folder\|def main_root\|PATH_TO_CLONE\|path-to-clone" plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    393:CLONE_MARK = "<path-to-clone>"
    4298:def _placeholders(text: str, root: Path) -> str:
    4301:    that order, so a checkout under the home directory reads `<path-to-clone>/…`, never
    4423:def _own_folder(text: str, name: str) -> str:

### Call 4

Command:
    sed -n 385,400p plugins/factory/scripts/factory.py && sed -n 4280,4330p plugins/factory/scripts/factory.py && sed -n 4420,4440p plugins/factory/scripts/factory.py && grep -n "_placeholders(" plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    # Each of `gate_jobs` slots is a lock on a file of its own in the git common dir, which every
    # worktree shares and no `git status` shows; never `sdlc.py`'s `sdlc.lock`, which `new` claims
    # numbers under. A lock held on an open descriptor, never a file whose existence is the lock, so
    # the OS frees it when its gate ends, however it ends. The files stay. `sdlc.py gate`, the gate
    # run by hand, takes the same slots through copies of these, pinned by `tests/test_hand_gate.py`.
    SLOT_NAME = "sdlc-factory-gate-{}.lock"
    SLOT_POLL = 0.25

    3450:    is written through `_placeholders()`, as the other records the change commits, so a refusal
    3483:    problems = [_placeholders(p, root) for p in problems]
    4298:def _placeholders(text: str, root: Path) -> str:
    4872:    this machine's (`_placeholders()`): the record is committed with the change."""
    4946:    output = _placeholders(output, root)
    6059:    quoting it is filed through `_placeholders()`)."""
    6905:    # this machine's paths, only the marks (`_placeholders()`), cites its own change's folder by
    6907:    reply = _placeholders(_own_folder(reply, folder.name), root)
    7059:    reply = _placeholders(reply, main)
    7460:        output = _placeholders(str(check.get("output") or ""), root).rstrip().splitlines()
    7462:    lines += [f"- problem: {_placeholders(str(w), root)}\n" for w in found.get("problems") or []]
    8307:    return emit({**out, **_file_draft(main, folder, _placeholders(reply, main))})

### Call 5

Command:
    grep -n "def _all_checkouts" -A25 plugins/factory/scripts/factory.py; grep -n "2026-12-07-14\|2026-12-04-56" -A12 .sdlc/work/inbox.md | head -60
Exit: 0
Output:
    340-## [2026-12-04-61] [idea] Raise the cases sandbox's missing git with the plugin eval harness
    341-
    342-Left undone by 267-ship-cases-environment, carried forward when it landed: The cases' sandbox still has no working `/usr/bin/git` (xcrun's stub is refused the Command Line Tools): a case's scaffold can set neither the session's `PATH` n
    343-See .sdlc/work/267-ship-cases-environment/notes.md in its commit.
    344-Seen again 2026-12-07 (cases-2026-12-07-1): `/usr/bin/git` and the uv/mise Pythons were blocked in ship-behaviour's runs 2 and 3, and the `environment` flag marked run 2 but not run 3.
    345-Theme: tests
    --
    449:## [2026-12-07-14] [bug] The evidence check reads a <path-to-clone> citation as a command never run
    450-
    451-The repo's rule that no text names a home directory (write `<path-to-clone>`, tests/test_nothing_local.py)
    452-and the evidence check's rule that a cited command is one the session ran, as it ran it, contradict each
    453-other for any command run by absolute path: on 2026-12-07, 288's behaviour reviewer cited
    454-`uv run --quiet --script <path-to-clone>/.claude/worktrees/288-…/scripts/sdlc.py config` and two more,
    455-and `evidence_problems()` read each as "the session never ran it", costing a paid mend. Have the
    456-evidence check match a citation whose `<path-to-clone>` stands for the main checkout's own path (the
    457-only placeholder the rule allows), or have the briefs cite a path relative to the worktree instead.
    458-
    459-Severity: low
    460-Paths: plugins/factory/scripts/factory.py, plugins/factory/agents/reviewer-behaviour.md
    461-Theme: factory

### Call 6

Command:
    sed -n 6880,6925p plugins/factory/scripts/factory.py; git log --all --oneline | grep -i "288\|293" | head
Exit: 0
Output:
            text = f"Judged: {judged}\n\n{text}"
        before = target.read_text(encoding="utf-8") if append else None
        if before is not None:
            text = before + ("" if before.endswith("\n") else "\n") + "\n" + text
        target.write_text(text, encoding="utf-8", newline="\n")
        # A round only answers wrote is recorded, so its review reads what they changed (257).
        if task == "decided":
            out["answered"] = record_answer(root, folder, target, decided, before)
        # The directions and answers the prompt carried, recorded for the round the reply went to,
        # so the session is never sent them again (273 R3); words written mid-session wait.
        sent = state.get("directing") or []
        m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
        if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent
    aff71496 Close 293-park-module-and-child-env
    20e5ae51 Close 288-host-found-config-publish-retro
    f0762932 File 2026-11-22-38
    64508293 The retrospective's report answers its own questions: the Insights section
    9293a0da A landing's fix is applied before the gate that needs it
    526293ff Close 052-skill-tool-counts-as-stage

### Call 7

Command:
    git show --stat 20e5ae51^2 2>/dev/null | head -5; git log --oneline 20e5ae51^2 -3; git ls-tree -r --name-only 20e5ae51^ -- .sdlc/work/288-host-found-config-publish-retro | grep -i "behav\|evidence"
Exit: 0
Output:
    fatal: ambiguous argument '20e5ae51^2': unknown revision or path not in the working tree.
    Use '--' to separate paths from revisions, like this:
    'git <command> [<revision>...] -- [<file>...]'
    .sdlc/work/288-host-found-config-publish-retro/build/land-1.behaviour.evidence.md
    .sdlc/work/288-host-found-config-publish-retro/build/round-1.behaviour.evidence.md
    .sdlc/work/288-host-found-config-publish-retro/build/round-1.evidence.md
    .sdlc/work/288-host-found-config-publish-retro/reviews/land-1/behaviour.md
    .sdlc/work/288-host-found-config-publish-retro/reviews/round-1/behaviour.md
    .sdlc/work/288-host-found-config-publish-retro/runs/reviewer-behaviour.sessions

### Call 8

Command:
    R=20e5ae51^; P=.sdlc/work/288-host-found-config-publish-retro; git show $R:$P/reviews/round-1/behaviour.md | grep -n "Evidence" -A15; git show $R:$P/build/round-1.behaviour.evidence.md | grep -n "Command:" -A2 | head -60
Exit: 0
Output:
    --
    109:Command:
    110-    S=<path-to-clone>/.claude/worktrees/288-host-found-config-publish-retro/scripts/sdlc.py; D=$(mktemp -d); B=$(mktemp -d); git init -q --bare $B; cd $D && git init -q -b main . && git config user.email a@b && git config user.name n &&
    111-Exit: 0
    --
    141:Command:
    142-    uv run --quiet --script <path-to-clone>/.claude/worktrees/288-host-found-config-publish-retro/scripts/sdlc.py config
    143-Exit: 0
    --
    168:Command:
    169-    uv run --group dev pytest -q tests/test_retro_hosts.py tests/test_push.py tests/test_config_resolution.py
    170-Exit: 0
    --
    178:Command:
    179-    uv run --quiet --script <path-to-clone>/.claude/worktrees/288-host-found-config-publish-retro/scripts/sdlc.py publish --check
    180-Exit: 1
    --
    197:Command:
    198-    cat .sdlc/work/288-host-found-config-publish-retro/build/round-1.gate.md
    199-Exit: 0

### Call 9

Command:
    R=20e5ae51^; P=.sdlc/work/288-host-found-config-publish-retro; git show $R:$P/reviews/land-1/behaviour.md | grep -n "Evidence" -A15; git show $R:$P/build/land-1.behaviour.evidence.md | grep -n "Command:\|## Run" -A1 | head -60; git show $R:$P/runs/mended 2>/dev/null
Exit: 0
Output:
    14:## Evidence
    15-$ uv run --group dev pytest -q tests/test_push.py tests/test_config_resolution.py tests/test_retro_hosts.py
    5:## Run 1
    6-
    --
    12:Command:
    13-    ls .sdlc/work/288-host-found-config-publish-retro .sdlc/work/288-host-found-config-publish-retro/build; git diff --stat 02a47699ff0a13b028f4bf53203cf7d0530aa974...HEAD
    --
    39:Command:
    40-    git diff 02a47699ff0a13b028f4bf53203cf7d0530aa974...HEAD -- scripts skills tests docs; tail -20 .sdlc/work/288-host-found-config-publish-retro/build/round-1.gate.md
    --
    66:Command:
    67-    uv run --group dev pytest -q tests/test_push.py tests/test_config_resolution.py tests/test_retro_hosts.py 2>&1 | tail -5; sed -n 7420,7470p scripts/sdlc.py; head -5 .sdlc/work/288-host-found-config-publish-retro/build/round-1.gate.md
    behaviour 1

### Call 10

Command:
    R=20e5ae51^; P=.sdlc/work/288-host-found-config-publish-retro; git show $R:$P/build/round-1.behaviour.evidence.md | grep -n "## Run\|Task:"; git show $R:$P/reviews/round-1/behaviour.md | head -12; git show $R:$P/runs/reviewer-behaviour.sessions; git show $R --stat | grep -i "293\|288" | head; git ls-tree -r --name-only aff71496^ -- .sdlc/work/293-park-module-and-child-env | grep -i "behav\|mend"
Exit: 0
Output:
    - **retro `hosts`:** `tests/test_retro_hosts.py` passed. It is the only evidence for the `setup_recorded` change and for dropping `behind`. A live `retro` run would need `.sdlc/hosts.local`, so I didn't run one.
    - **Tests:** the three files gave 72 passed.
    - **Gate:** the record at `.sdlc/work/288-host-found-config-publish-retro/build/round-1.gate.md` shows `GATE: PASS`, `Exit: 0`, from `./check.sh`. I did not rerun the gate.

    0cedc266-54c9-417c-9802-8ef280a11f46
    d2780e2c-1bf0-4f9a-94c2-49ebee79d93d
    c0de25a1-d218-4d8d-b533-8bf762d7fc97
        Three bugs found using the plugin in other repos on 2026-12-07, each small, each sending a person the wrong way: - **retro reads a host's setup record as the version it runs** (2026-12-07-9). See .sdlc/work/288-host-found-config-publish
        Refs #288
     .../288-host-found-config-publish-retro/intent.md  |   73 ++
     .../288-host-found-config-publish-retro/plan.md    |   61 ++
    .sdlc/work/293-park-module-and-child-env/build/land-1.behaviour.evidence.md
    .sdlc/work/293-park-module-and-child-env/build/round-1.behaviour.evidence.md
    .sdlc/work/293-park-module-and-child-env/build/round-2.behaviour.evidence.md
    .sdlc/work/293-park-module-and-child-env/reviews/land-1/behaviour.md
    .sdlc/work/293-park-module-and-child-env/reviews/round-1/behaviour.md
    .sdlc/work/293-park-module-and-child-env/reviews/round-2/behaviour.md
    .sdlc/work/293-park-module-and-child-env/runs/mend-causes
    .sdlc/work/293-park-module-and-child-env/runs/mended
    .sdlc/work/293-park-module-and-child-env/runs/reviewer-behaviour.sessions

### Call 11

Command:
    R=aff71496^; P=.sdlc/work/293-park-module-and-child-env; git show $R:$P/runs/mend-causes; git show $R:$P/runs/mended; for f in round-1 round-2 land-1; do echo "== $f"; git show $R:$P/reviews/$f/behaviour.md | grep -n "## Evidence" -A10; git show $R:$P/build/$f.behaviour.evidence.md | grep -n "## Run\|Task:\|Command:" -A1 | grep -v "^--" ; done 2>&1 | head -120
Exit: 0
Output:
    93:Command:
    94-    grep -nE 'def (_repo|repo|host|busy|_busy|scratch|fixture)|^def |SDLC-BUSY|\[park\]' tests/test_factory_park.py | head -50
    120:Command:
    121-    grep -nE -A30 '^def (_repo|_on_main|_change|_host)\(' tests/test_factory_gate.py | head -120; ls /tmp/beh293-r1 2>/dev/null; mktemp -d /tmp/beh293-land1.XXXXXX
    134:Command:
    135-    grep -nE -A32 '^def (_change|_gate_config|_on_main|_build_report|_git)\(|^NAME|^ROOT' tests/factory_helpers.py; grep -nE 'AUTOPILOT_RUN_ENV =|TRAIN_RUN_ENV =' plugins/factory/scripts/*.py
    161:Command:
    162-    cat > /tmp/beh293-land1.x0IcrA/e2e.py <<'EOF'
    248:Command:
    249-    uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_factory_park.py tests/test_windows.py tests/test_autopilot.py -k "parking or park or child_env or env or windows or ready or markers"
    263:Command:
    264-    uv run --group dev pytest -q tests/test_factory_gate.py::test_check_sees_no_marker tests/test_factory_seed.py::test_setup_sees_no_marker_and_no_share
    273:Command:
    274-    wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/parking.py; grep -rlE 'cmd_shots|\bshots\(' tests/*.py
    284:Command:
    285-    git diff 61532b4c288517abeedc64a97f641f72483aa822...HEAD -- tests/
    311:Command:
    312-    uv run --group dev pytest -q -n auto tests/test_factory_ui.py
    324:Command:
    325-    uv run --group dev python -B /tmp/beh293-land1.x0IcrA/e2e.py "$PWD"

### Call 12

Command:
    grep -ln "evidence_problems\|_part_exit\|_command_key" tests/*.py; grep -n "def test_the_evidence_docstring_holds_the_rules" -A40 tests/*.py | head -60; grep -n "pipefail" tests/*.py | head -20
Exit: 0
Output:
    tests/test_modules.py-429-        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    tests/test_modules.py-430-    ]
    tests/test_modules.py-431-    assert assigned == ["factory = None"], assigned
    tests/test_modules.py-432-
    tests/test_modules.py-433-
    tests/test_modules.py-434-def test_park_and_ready_stay_factory_commands() -> None:
    tests/test_evidence_record.py:746:        "exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"
    tests/test_evidence_record.py:918:    `set -o pipefail` in the same call, every stage's exit is told by the pipeline's."""
    tests/test_evidence_record.py:923:        "pipe's last stage's: run it unpiped, or after `set -o pipefail`"
    tests/test_evidence_record.py:925:    for pipefail in ("set -o pipefail; ", "set -euo pipefail\n", "cd wt; set -o pipefail && "):
    tests/test_evidence_record.py:926:        run = _call(f"{pipefail}{piped}", 0)
    tests/test_evidence_record.py:927:        assert _parted(tmp_path, pytest_, [run]) == [], pipefail
    tests/test_evidence_record.py:929:        assert len(red) == 1 and "unpiped" not in red[0], (pipefail, red)
    tests/test_evidence_record.py:930:    assert _parted(tmp_path, pytest_, [_call(f"set -o pipefail; {piped}", 1)]) == [
    tests/test_evidence_record.py:932:    ], "a red pipe under pipefail is the stage's red"
    tests/test_evidence_record.py:933:    for unsure in ("a || set -o pipefail; ", "cd wt && set -o pipefail; ", "set +o pipefail; ",
    tests/test_evidence_record.py:934:                   "set -o pipefail | cat; ", "echo set -o pipefail; "):  # fmt: skip
    tests/test_evidence_record.py:936:        assert "run it unpiped, or after `set -o pipefail`" in found[0], unsure
    tests/test_modules.py:168:    "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
    tests/test_modules.py:399:    rules = ("## Evidence", "$ <command>", "<redacted>", "pipefail", "`! `", "runs/unrecorded",

### Call 13

Command:
    sed -n 1,120p tests/test_evidence_record.py; sed -n 880,960p tests/test_evidence_record.py; sed -n 150,185p tests/test_modules.py
Exit: 0
Output:
        "write_evidence_record",
        "_command_key", "HEREDOC_RE", "_still_open", "cited_commands", "command_parts",
        "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
        "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
        "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN", "CITED_RED_RUN",
        "FILE_READERS", "READ_NOT_RUN", "_reads_a_file", "evidence_problems",
        "EXIT_CODE_RE", "ECHO_EXIT_RE", "_result_text", "session_calls", "_read_result",
    }  # fmt: skip

    # 293 R1: the park (the host's busy answer, the record and its two moves) and readiness.
    PARKING_NAMES = {
        "_park", "busy_of", "busy_line", "park_fields", "park_text", "read_park", "capped_park",
        "park_now", "_gate_busy", "cmd_park",
        "cmd_ready", "ready",
    }  # fmt: skip

    # 171 R7: `verdicts` and the records it writes, which the board's copies follow, stay.
    VERDICTS_NAMES = {
        "cmd_verdicts",
        "cli_verdicts",

### Call 14

Command:
    grep -n "EVIDENCE_NAMES" -B3 -A20 tests/test_modules.py | sed -n 30,90p; grep -n "def _parted\|def _call\|def _judged" -A22 tests/test_evidence_record.py | head -80
Exit: 0
Output:
    707-
    708-
    709-def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    710-    """249: a citation that is one stage of a pipeline or one command of a chain in a call the
    711-    session ran counts as run, for a behaviour check whatever the call's exit; one in no call is
    712-    still never run, and a part of a call with no exit still has none."""
    713-    calls = [
    714-        _call('grep -n "own\\|code" autopilot.py | head -30', 0),
    715-        _call("ruff check a.py && ruff format --check a.py && git status --short", 1),
    716-        _call("cat gate.md | head -12; ls build", 0),
    717-        _call("uv run pytest -q t.py | tail -3", None, why="it ran in the background"),
    718-    ]
    719-    for cited in ('grep -n "own\\|code" autopilot.py', "head -30", "ruff format --check a.py",
    720-                  "git status --short", "cat gate.md", "ls build"):  # fmt: skip
    721-        assert _parted(tmp_path, cited, calls, "behaviour") == [], cited
    722-    assert _parted(tmp_path, "cat other.md", calls, "behaviour") == [
    723-        "reviews/round-1/behaviour.md: `cat other.md`: the session never ran it; it ran "
    724-        "`cat gate.md | head -12; ls build`; " + factory.evidence.READ_NOT_RUN
    725-    ]
    726-    assert _parted(tmp_path, "uv run pytest -q t.py", calls, "behaviour") == [

### Call 15

Command:
    grep -n -i "evidence\|path-to-clone\|as it ran\|cite" plugins/factory/agents/reviewer-behaviour.md; grep -rn "path-to-clone" plugins/factory/agents/ plugins/factory/README.md | head
Exit: 0
Output:
    13:a person reads your evidence at `/sdlc:ship`. You never commit, push, merge, switch branch, stash or
    30:record is the suite's result for this round, and the script already holds it: where your evidence
    96:run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`;
    97:cite only a command you ran in a shell, written exactly as you ran it. A file you read with the
    100:one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    101:its last stage's). Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran,
    102:every line of it, or put the script in a file and cite that file's run. A cited command that failed
    103:is your evidence for a CHANGE, never a stop; one you never ran, or whose last run has no exit, is. A
    plugins/factory/README.md:619:paths as marks (`<path-to-clone>`, `<home>`), the change's own folder by its full name, and any

### Call 16

Command:
    sed -n 90,110p plugins/factory/agents/reviewer-behaviour.md; sed -n 612,625p plugins/factory/README.md; grep -n "behaviour.md\|reviewer-behaviour" tests/*.py | head
Exit: 0
Output:
    with no `Sdlc-Findings` trailer, so `/sdlc:retro` compares the two ways of building from one
    record without counting the agents' review as yours.
    Since it is public, every record is filed in a form the repo's own scan accepts: this machine's
    paths as marks (`<path-to-clone>`, `<home>`), the change's own folder by its full name, and any
    other shape the scan refuses, such as a test fixture's change cited by its bare number in
    quoted output, as a placeholder (the number in `<` and `>`). The approver's step stops the change
    when its folder still holds such a line (one written by hand, or filed before this rule), naming the
    file and line; `factory.py defuse NNN` rewrites it the same way.
    `/sdlc:close` counts from it what the run cost in rework (rounds after the first, red gates,
    `CHANGES` verdicts, the changes the arbiter dropped, an `ESCALATE`, a default you overturned at
    tests/test_evidence_record.py:25:BEHAVIOUR = "reviews/round-1/behaviour.md's `## Evidence` shows no command run (`$ <command>`)"
    tests/test_evidence_record.py:45:        "reviews/land-1/behaviour.md: `npm test` has no `exit:` line",
    tests/test_evidence_record.py:46:        "reviews/land-1/behaviour.md: `npm run e2e` has no `exit:` line",
    tests/test_evidence_record.py:210:        ("reviews/round-3/behaviour.md", "build/round-3.behaviour.evidence.md"),
    tests/test_evidence_record.py:211:        ("reviews/land-2/behaviour.md", "build/land-2.behaviour.evidence.md"),
    tests/test_evidence_record.py:448:    (folder / "reviews" / "round-1" / "behaviour.md").write_text(review, encoding="utf-8")
    tests/test_evidence_record.py:449:    (folder / "reviews" / "land-1" / "behaviour.md").write_text(review, encoding="utf-8")
    tests/test_evidence_record.py:466:                "behaviour", (folder / "reviews" / "round-1" / "behaviour.md").read_text("utf-8")
    tests/test_evidence_record.py:485:        for rel in ("build/round-1.md", "build/land-1.md", "reviews/round-1/behaviour.md",
    tests/test_evidence_record.py:486:                    "reviews/land-1/behaviour.md")

### Call 17

Command:
    sed -n 936,960p tests/test_evidence_record.py && grep -n "^def test_\|^# ---" tests/test_evidence_record.py | tail -15 && wc -l tests/test_evidence_record.py
Exit: 0
Output:
                f"reviews/round-1/behaviour.md: `{cited}`: the session never ran it; " + READ_WITH_READ
            ], found
            assert _parted(tmp_path, cited, [_call(cited, 0)], "behaviour") == [], cited
        for other in ("uv run pytest -q t.py", "cat", "sed 's/a/b/' f.md", "cat a.md | wc -l"):
    709:def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    735:def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
    771:def test_248_s_round_2_behaviour_check_has_no_evidence_problem(tmp_path) -> None:
    783:# ---------------------------------------------------------------- 255: an expected non-zero exit
    788:def test_a_negated_citation_expects_a_non_zero_exit(tmp_path) -> None:
    820:def test_a_negated_citation_of_a_part(tmp_path) -> None:
    839:def test_an_answer_record_is_a_vouched_record(tmp_path) -> None:
    854:# ---------------------------------------------------------------- 263: what actually ran
    859:def test_a_multi_line_citation_reads_as_it_ran(tmp_path) -> None:
    894:def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:
    915:def test_a_piped_part_says_how_to_cite_it(tmp_path) -> None:
    941:# ---------------------------------------------------------------- 278: a file read, cited as run
    948:def test_a_cited_file_read_never_run_says_so(tmp_path) -> None:
    969:def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
    986:def test_the_mend_markers_are_the_evidence_wordings() -> None:
         996 tests/test_evidence_record.py

### Call 18

Command:
    sed -n 820,838p tests/test_evidence_record.py; sed -n 966,996p tests/test_evidence_record.py
Exit: 0
Output:
            "A file you read with the Read tool is no command: name it in prose, never as a `$ ` line"
            in text
        )
        gate, evidence = text.index("## What you're given"), text.index("End with `## Evidence`")
        assert text.count("Read tool is no command") == 2, "said at the gate record and at Evidence"
        assert text.index("Read tool is no command") < text.index("## What to run"), gate
        assert text.rindex("Read tool is no command") > evidence


    def test_the_mend_markers_are_the_evidence_wordings() -> None:
        """292 R6: `mend_causes()` reads each evidence refusal's words from `evidence.py` itself, so
        the wording lives in one place: each of `MEND_MARKERS`' evidence markers is the module's
        object."""
        names = ("EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
                 "READ_NOT_RUN", "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN",
                 "CITED_RED_RUN")  # fmt: skip
        markers = [marker for marker, _ in factory.MEND_MARKERS]
        for name in names:
            wording = getattr(factory.evidence, name)
            assert any(marker is wording for marker in markers), name

### Call 19

Command:
    grep -n "^ABSENT\|^AGENTS" tests/test_evidence_record.py
Exit: 0
Output:
    654:AGENTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "agents"
    785:ABSENT = 'git grep -n "old-name" -- docs'

### Call 20

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "placeholder_citation or negated_pipefail" 2>&1 | tail -30
Exit: 0
Output:
    ____________ test_a_negated_pipefail_red_tells_only_the_last_stage _____________

    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2660/test_a_negated_pipefail_red_te0')

        def test_a_negated_pipefail_red_tells_only_the_last_stage(tmp_path) -> None:
            """300: under `set -o pipefail`, a non-zero exit of a pipeline whose earlier stage a `! `
            citation names doesn't tell that stage's: a later stage may have failed. Its exit 0 still
            tells, and a plain citation's red is still the stage's red."""
            cited, piped = f"! {ABSENT}", f"set -o pipefail; {ABSENT} | head -3"
            found = _parted(tmp_path, cited, [_call(piped, 1)])
    >       assert len(found) == 1 and "doesn't tell" in found[0], found
    E       AssertionError: []
    E       assert (0 == 1)
    E        +  where 0 = len([])

    tests/test_evidence_record.py:981: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_placeholder_citation_matches_its_checkouts_run
    FAILED tests/test_evidence_record.py::test_a_negated_pipefail_red_tells_only_the_last_stage
    2 failed, 35 deselected in 1.52s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "placeholder_citation" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 36 deselected in 1.69s

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    old1 = '''def _part_exit(parts: list[tuple[str, str]], i: int, exit: int) -> int | None:
        """Part `i`'s own exit, when a call of `parts` that exited `exit` tells it (249): the last
        stage of the last command, that command after a `;` or first, has the call's exit; the last
        stage of any command in the `&&` run after the last `;` or `||` exited 0 when the call did.
        Under `set -o pipefail` (`_pipefail()`, 263), every stage of a pipeline is read as its last.
        None for any other part: a pipeline's earlier stage, or a command whose exit was masked."""
        seps = [sep for sep, _ in parts]
        first = i
        while first and seps[first] == "|":
            first -= 1
        if _piped(parts, i):
            return None
    '''
    new1 = '''def _part_exit(
        parts: list[tuple[str, str]], i: int, exit: int, negated: bool = False
    ) -> int | None:
        """Part `i`'s own exit, when a call of `parts` that exited `exit` tells it (249): the last
        stage of the last command, that command after a `;` or first, has the call's exit; the last
        stage of any command in the `&&` run after the last `;` or `||` exited 0 when the call did.
        Under `set -o pipefail` (`_pipefail()`, 263), every stage of a pipeline is read as its last,
        but for a `negated` citation's earlier stage a non-zero exit, which a later stage may have
        given (300). None for any other part: a pipeline's earlier stage, or a command whose exit was
        masked."""
        seps = [sep for sep, _ in parts]
        first = i
        while first and seps[first] == "|":
            first -= 1
        earlier = i + 1 < len(parts) and seps[i + 1] == "|"
        if _piped(parts, i) or (negated and earlier and exit):
            return None
    '''
    assert old1 in s; s = s.replace(old1, new1)
    old2 = '''def _part_run(calls: list[dict], key: str) -> tuple[dict, int | None, bool] | None:
        """The last call one of whose parts (`command_parts()`, an echoed exit dropped first) has
        `key`, with or without a `2>&1` that only merges its output, and whose exit tells that part's
        (`_part_exit()`), else the last such call at all (263): `(call, known, piped)`, `known` the'''
    new2 = '''def _part_run(
        calls: list[dict], key: str, negated: bool = False
    ) -> tuple[dict, int | None, bool] | None:
        """The last call one of whose parts (`command_parts()`, an echoed exit dropped first) has
        `key`, with or without a `2>&1` that only merges its output, and whose exit tells that part's
        (`_part_exit()`, `negated` for a `! ` citation's bare command, 300), else the last such call at
        all (263): `(call, known, piped)`, `known` the'''
    assert old2 in s; s = s.replace(old2, new2)
    old3 = 'known = None if call["exit"] is None else _part_exit(parts, i, call["exit"])'
    new3 = 'known = None if call["exit"] is None else _part_exit(parts, i, call["exit"], negated)'
    assert old3 in s; s = s.replace(old3, new3)
    old4 = 'found = [(run, keys[k]) for k in keys if (run := _part_run(calls, k)) is not None]'
    new4 = 'found = [(run, keys[k]) for k in keys if (run := _part_run(calls, k, keys[k])) is not None]'
    assert old4 in s; s = s.replace(old4, new4)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "negated_pipefail" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 36 deselected in 0.60s

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    old = '''(`; echo "exit: $?"`) dropped and a credential redacted as the record redacts it: one never run,'''
    new = '''(`; echo "exit: $?"`) dropped and a credential redacted as the record redacts it: one never run,'''
    old_a = '''command, of a `;`, `&&` or `||` chain'''
    old1 = '''A file read never run (one `cat`, `head`, `tail` or
    `sed -n`) is refused in words saying a file read with the Read tool is no command (278).
    '''
    new1 = '''A file read never run (one `cat`, `head`, `tail` or
    `sed -n`) is refused in words saying a file read with the Read tool is no command (278).

    Paths (300). A reply is read through `_placeholders()`, as the record was written, so a path
    cited raw or as `<path-to-clone>` names the same run; and on both sides a worktree's path under
    `.claude/worktrees/` is written as `<path-to-clone>` (`_cloned()`), so `<path-to-clone>` may stand
    for the main checkout or the worktree the command ran in. It stands for no other path.
    '''
    assert old1 in s; s = s.replace(old1, new1)
    old2 = '''under which every stage is read as the last. A citation is judged by its latest run, whole or as a'''
    new2 = '''under which every stage is read as the last, but for a `! ` citation's earlier stage a non-zero
    exit, which a later stage may have given (300). A citation is judged by its latest run, whole or as a'''
    assert old2 in s; s = s.replace(old2, new2)
    p.write_text(s)
    EOF
    sed -n 25,50p plugins/factory/scripts/evidence.py
Exit: 0
Output:
    cited raw or as `<path-to-clone>` names the same run; and on both sides a worktree's path under
    `.claude/worktrees/` is written as `<path-to-clone>` (`_cloned()`), so `<path-to-clone>` may stand
    for the main checkout or the worktree the command ran in. It stands for no other path.

    Parts of a call (249, 263). A citation no call ran whole counts as run when it is one stage of a
    `|` pipeline or one command of a `;`, `&&` or `||` chain in a call that ran (`command_parts()`,
    quotes respected; a substitution, subshell, heredoc or background `&` never split), but for the
    builder and the resolver only where that call's exit is the part's own: the last stage of the last
    command, or of any command in a trailing `&&` run when the call exited 0, so `pytest … | tail`
    never passes a failed pytest, and its refusal says to run it unpiped or after `set -o pipefail`,
    under which every stage is read as the last, but for a `! ` citation's earlier stage a non-zero
    exit, which a later stage may have given (300). A citation is judged by its latest run, whole or as a
    part whose exit the call tells, so a green `fix && X` clears an earlier red `X`.

    Multi-line citations (263). A citation whose quote or heredoc is still open at a line's end, or
    whose line ends in `\\`, reads on through the lines after it, as the shell would.

    Negation (255). A citation led by `! ` expects the command after it to exit non-zero, run bare or
    negated, so a check that something is gone passes when nothing matches and fails while a match
    remains; one never run still fails.

### Call 24

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_behaviour_brief_names_the_placeholder_form tests/test_modules.py::test_the_evidence_docstring_holds_the_rules 2>&1 | tail -4
Exit: 0
Output:
    tests/test_evidence_record.py:1046: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_behaviour_brief_names_the_placeholder_form
    1 failed, 1 passed in 0.57s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py tests/test_factory_agent.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 50%]
    ........................................................................ [ 76%]
    ...................................................................      [100%]
    283 passed in 109.55s (0:01:49)

### Call 26

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py; grep -ln "reviewer-behaviour" tests/*.py
Exit: 0
Output:
    E501 Line too long (109 > 100)
       --> tests/test_modules.py:167:101
        |
    165 |     "evidence_record", "_indented", "evidence_run_text", "read_evidence_record",
    166 |     "write_evidence_record",
    167 |     "_command_key", "WORKTREE_RE", "_cloned", "HEREDOC_RE", "_still_open", "cited_commands", "command_parts",
        |                                                                                                     ^^^^^^^^^
    168 |     "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
    169 |     "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
        |

    Found 4 errors.
    [*] 1 fixable with `--fix`.
    tests/test_evidence_record.py
    tests/test_factory_depth.py
    tests/test_land.py
    tests/test_train.py
    tests/test_skills.py
    tests/train_driver.py

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); s = p.read_text()
    o = '''                known = None if call["exit"] is None else _part_exit(parts, i, call["exit"], negated)
    '''
    n = '''                exit = call["exit"]
                    known = None if exit is None else _part_exit(parts, i, exit, negated)
    '''
    assert o in s; p.write_text(s.replace(o, n))
    p = Path("tests/test_evidence_record.py"); s = p.read_text()
    o = '''    assert _parted(tmp_path, f"cd <path-to-clone> && uv run --group dev pytest -q "
                       "tests/test_a.py", [chained]) == []  # fmt: skip
        assert _parted(tmp_path, "ls <path-to-clone>/build", [_call(f"ls {tree}/build && ls", 0)]) == []
    '''
    n = '''    cited = "cd <path-to-clone> && uv run --group dev pytest -q tests/test_a.py"
        assert _parted(tmp_path, cited, [chained]) == []
        listed = _call(f"ls {tree}/build && ls", 0)
        assert _parted(tmp_path, "ls <path-to-clone>/build", [listed]) == []
    '''
    assert o in s; s = s.replace(o, n)
    o = '''    for said in ("`<path-to-clone>` for the main checkout's path or your worktree's",
                     "cite a variable as you ran it (`$S`, `\\"$PWD\\"`), never the value it held"):  # fmt: skip
            assert said in evidence, said
    '''
    n = '''    placeholder = "`<path-to-clone>` for the main checkout's path or your worktree's"
        variable = 'cite a variable as you ran it (`$S`, `"$PWD"`), never the value it held'
        for said in (placeholder, variable):
            assert said in evidence, said
    '''
    assert o in s; s = s.replace(o, n)
    p.write_text(s)
    p = Path("tests/test_modules.py"); s = p.read_text()
    o = '''    "_command_key", "WORKTREE_RE", "_cloned", "HEREDOC_RE", "_still_open", "cited_commands", "command_parts",
    '''
    n = '''    "_command_key", "WORKTREE_RE", "_cloned", "HEREDOC_RE", "_still_open", "cited_commands",
        "command_parts",
    '''
    assert o in s; p.write_text(s.replace(o, n))
    EOF
    grep -n "def _part_run" -A25 plugins/factory/scripts/evidence.py | grep -n "exit" 
Exit: 0
Output:
    4:486-    """The last call one of whose parts (`command_parts()`, an echoed exit dropped first) has
    5:487-    `key`, with or without a `2>&1` that only merges its output, and whose exit tells that part's
    6:488-    (`_part_exit()`, `negated` for a `! ` citation's bare command, 300), else the last such call at
    8:490-    part's own exit as the call tells it, None when it doesn't or the call has none, `piped` when
    19:501-                exit = call["exit"]
    20:502-                known = None if exit is None else _part_exit(parts, i, exit, negated)

### Call 28

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

### Call 29

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py tests/test_factory_agent.py tests/test_nothing_local.py tests/test_factory_depth.py tests/test_skills.py tests/test_prompts.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ........................................................................ [ 14%]
    ........................................................................ [ 22%]
    ........................................................................ [ 29%]
    ........................................................................ [ 37%]
    ........................................................................ [ 44%]
    ........................................................................ [ 52%]
    ........................................................................ [ 59%]
    ........................................................................ [ 67%]
    ........................................................................ [ 74%]
    ........................................................................ [ 82%]
    ........................................................................ [ 89%]
    ........................................................................ [ 97%]
    ...........................                                              [100%]
    963 passed in 42.08s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/300-evidence-path-placeholder/plan.md"); s = p.read_text()
    o = "- `tests/test_modules.py`: `_cloned` into `EVIDENCE_NAMES`.\n"
    n = ("- `tests/test_modules.py`: `_cloned` and its pattern `WORKTREE_RE` into `EVIDENCE_NAMES`, and\n"
         "  `<path-to-clone>` into the docstring's rules (`test_the_evidence_docstring_holds_the_rules`).\n")
    assert o in s; p.write_text(s.replace(o, n))
    EOF
    git status --short
Exit: 0
Output:
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/300-evidence-path-placeholder/

