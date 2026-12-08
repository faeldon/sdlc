# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3024da44-aad5-4a5b-8241-ebfa714fa8cb
Task: review

### Call 1

Command:
    ls -R .sdlc/work/319-designing-card-spec-step && git status --short && git log --oneline -5 && git diff --stat main
Exit: 0
Output:
     scripts/closing.py                 |   8 +-
     scripts/factory_records.py         |  50 ++-
     scripts/sdlc.py                    | 898 +++++++++++++++++++++++++++++++++----
     scripts/updates.py                 | 267 -----------
     scripts/upstream.py                | 500 ---------------------
     skills/ship/factory.md             |   8 +-
     templates/checks.md                |   5 +-
     tests/fixtures/board/build.sh      |   3 +-
     tests/test_base_ci.py              |  52 +--
     tests/test_board.py                |  78 +++-
     tests/test_evidence_record.py      |  23 -
     tests/test_gate_queue.py           |  65 ---
     tests/test_hand_gate.py            |  82 ----
     tests/test_modules.py              | 162 +------
     tests/test_sdlc.py                 |  25 +-
     tests/test_update.py               |  57 ++-
     tests/test_upstream.py             | 106 ++---
     tests/test_windows.py              |  28 --
     tests/test_work_folder.py          |   3 -
     32 files changed, 1219 insertions(+), 1703 deletions(-)

### Call 2

Command:
    git diff HEAD; ls tests/fixtures/board tests/fixtures/board/changes/015-draft-filters tests/fixtures/board/changes/016-draft-folders -R
Exit: 1
Output:
    +    }
    +    assert specs == {"current", "paused"}, specs
         assert any(c.get("stopped") for c in factory_cards), "a stopped run"
         # 260: a stop the supervisor is mending, and one waiting on the person, each with long
         # problems, so the shots show the one-line state and the fold.
    ls: -R: No such file or directory
    tests/fixtures/board:
    build.sh
    changes
    serve.sh

    tests/fixtures/board/changes/015-draft-filters:
    intent.md
    runs
    spec.md

    tests/fixtures/board/changes/016-draft-folders:
    intent.md
    runs
    spec.md

### Call 3

Command:
    cat tests/fixtures/board/build.sh tests/fixtures/board/serve.sh plugins/factory/skills/spec/SKILL.md; grep -nE "SPEC_SESSIONS|SPEC_DRAFT|spec-writer\.sessions|spec-draft|\.sessions\"|_note_session|def cmd_write_spec|def cmd_fresh|\"stage\"|stage: (plan|design|intent|spec)|set_stage" plugins/factory/scripts/factory.py; grep -nE "^STAGES|SPEC_SESSIONS|SPEC_DRAFT|AGENT_TIMEOUT|def column" -A3 scripts/sdlc.py scripts/factory_records.py; grep -n "stage" templates/intent.md skills/intent/SKILL.md
Exit: 0
Output:
    scripts/factory_records.py-1821-    if not (folder / SEED_ENTRY).is_file() or (folder / SEED_OPENED).exists():
    --
    scripts/factory_records.py:1847:        sessions = read(SPEC_SESSIONS.as_posix())
    scripts/factory_records.py-1848-        ids = (sessions or "").split()
    scripts/factory_records.py-1849-        rows = _json_rows(read(COSTS.as_posix()) or "") if ids else []
    scripts/factory_records.py-1850-        try:
    scripts/factory_records.py:1851:            mtime = (folder / SPEC_SESSIONS).stat().st_mtime if ids else None
    scripts/factory_records.py-1852-        except OSError:
    scripts/factory_records.py-1853-            mtime = None
    scripts/factory_records.py-1854-        if (
    --
    scripts/factory_records.py:1858:            and now - mtime < AGENT_TIMEOUT
    scripts/factory_records.py-1859-        ):
    scripts/factory_records.py-1860-            state, since = "specifying", mtime
    scripts/factory_records.py:1861:        elif (folder / SPEC_DRAFT).is_file():
    scripts/factory_records.py-1862-            state = "waits"
    scripts/factory_records.py-1863-        else:
    scripts/factory_records.py-1864-            state = "undrafted"
    templates/intent.md:6:stage: plan
    skills/intent/SKILL.md:364:  stays at `stage: plan`, where the factory starts it: "run `/sdlc-factory:build NNN` from the main

### Call 4

Command:
    sed -n 7770,8090p plugins/factory/scripts/factory.py; sed -n 7110,7145p plugins/factory/scripts/factory.py
Exit: 0
Output:
            words = read_revision(folder, revise)
            if words is None:
                return f"{revise} isn't a `- [x] {revise} (person, revise): …` line in decisions.md"
            return prompt_part("spec", "revise", words=words), folder / SPEC_DRAFT, False
        if task == "spec" and recheck:
            return prompt_part("spec", "recheck"), folder / SPEC_DRAFT, False
        upgrade = state.get("upgraded")
        if task == "spec":
            prompt = head + prompt_part("spec", "draft")
            if upgrade and state["next"] == "spec":
                prompt += " " + prompt_part(
                    "spec", "upgraded", round=upgrade["round"], decision=upgrade["decision"],
                    question=upgrade["question"], answer=upgrade["answer"],
                    before=upgrade["round"] - 1,
                )  # fmt: skip
            return prompt, folder / SPEC_DRAFT, False
        restart = state.get("restart")
        if task == "build" and restart and rnd == restart["round"]:
            # A fresh builder, told why the approver escalated: never resumed on the old approach.
            text = (folder / restart["archive"]).read_text(encoding="utf-8")

### Call 5

Command:
    grep -h . .sdlc/work/*/runs/spec-writer.sessions 2>/dev/null | head; ls <path-to-clone>/.claude/worktrees/*/.sdlc/work/*/runs/spec-writer.sessions
Exit: 0
Output:
    (eval):1: no matches found: .sdlc/work/*/runs/spec-writer.sessions
    <path-to-clone>/.claude/worktrees/310-gate-faster/.sdlc/work/310-gate-faster/runs/spec-writer.sessions
    <path-to-clone>/.claude/worktrees/311-kept-change-back-to-factory/.sdlc/work/311-kept-change-back-to-factory/runs/spec-writer.sessions
    <path-to-clone>/.claude/worktrees/313-host-skill-cases/.sdlc/work/313-host-skill-cases/runs/spec-writer.sessions
    <path-to-clone>/.claude/worktrees/321-fast-round-gate/.sdlc/work/321-fast-round-gate/runs/spec-writer.sessions

### Call 6

Command:
    grep -nE "add_argument|\"board\"|--once|--json|def cmd_board" scripts/board.py | head -30; grep -nE "board" scripts/sdlc.py | grep -E "arg\(|--" | head; grep -nE "def _cards|def _state" -A8 tests/test_board.py; grep -nE "def _claude\b" -A45 plugins/factory/scripts/factory.py; grep -nE "progress|waiting on you|so far" scripts/board.html | head -30
Exit: 0
Output:
    6921-    replies `agent` files, never what the reply says: `verdicts` and `land-verdicts` still read
    6922-    the file."""
    6923-    lines = reply.splitlines()
    6924-    if role in REVIEWERS:
    6925-        return any(map(VERDICT_RE.match, lines))
    6926-    if role == "approver":
    6927-        return any(map(CHECKS_RE.match if task == "land-checks" else DECISION_RE.match, lines))
    6928-    if role == "arbiter":
    6929-        return any(KEPT_RE.match(line) or DROPPED_RE.match(line) for line in lines)
    6930-    if role in ("spec-writer", "intent-writer"):
    123:.progress { margin-top: 6px; display: grid; gap: 4px; }
    484:const STEP_WORDS = { done: "✓ ", current: "now: ", paused: "waiting on you: ", parked: "⏸ ", stopped: "stopped: ", todo: "" };
    495:function progressRow(p) {
    510:    parts.push(h("div", { class: "meta" }, `${dur(p.elapsed)} so far${p.running ? " · running" : ""}`));
    522:  return h("div", { class: "progress" }, parts);
    575:  const mending = c.progress && c.progress.step === "mend";
    585:    ...(c.progress && c.progress.kind === "land" ? c.progress.problems || [] : []),
    590:  const reasons = factory && c.progress ? earlyReasons(c.progress) : [];
    616:    factory && c.progress ? progressRow(c.progress) : null,
    647:    h("div", { class: "state" }, SEED_STATE[d.state] || d.state, running ? ` · ${dur(d.elapsed)} so far` : null),

### Call 7

Command:
    S=$(mktemp -d) && echo "$S" && mkdir -p "$S/bin" "$S/repo/.sdlc"
    cat > "$S/probe.py" <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    wt, repo, label = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    spec = importlib.util.spec_from_file_location("sdlc", wt / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec); sys.modules["sdlc"] = sdlc; spec.loader.exec_module(sdlc)
    spec = importlib.util.spec_from_file_location("board", wt / "scripts" / "board.py")
    board = importlib.util.module_from_spec(spec); spec.loader.exec_module(board)
    board.sdlc = sdlc
    for c in board.state(repo)["changes"]:
        p = c.get("progress")
        print(label, "|", c["change"], c["column"], None if not p else (p["steps"], "running=%s" % p["running"], "elapsed=%s" % p["elapsed"]))
    EOF
    grep -nE "sdlc\.|def bind|_load" tests/test_board.py | head -8; grep -nE "board\.py|_board\(" -B3 -A8 scripts/sdlc.py | head -50
Exit: 0
Output:
    7866-    mod.sdlc = _Names(globals())
    7867-    return mod
    7868-
    7869-
    7870-@command(
    7871-    "close",
    --
    7916-    "serve the dashboard of every open change on 127.0.0.1; writes nothing",
    7917-    arg("--port", type=int, default=5170),
    7918-)
    7919:def cli_board(root: Path, home: Path, args) -> int:
    7920:    return _load_board().cmd_board(root, args.port)
    7921-
    7922-
    7923-def first_paragraph(body: str, heading: str) -> str:
    7924-    """The first paragraph under `## <heading>`, on one line; "" when there is none."""
    7925-    lines: list[str] = []
    7926-    inside = False
    7927-    for line in body.splitlines():
    7928-        if line.startswith("## "):

### Call 8

Command:
    S=<tmp>/tmp.3PVKdUCI7w
    W="$PWD"
    cat > "$S/probe.py" <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    wt, repo, label = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    spec = importlib.util.spec_from_file_location("sdlc", wt / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec); sys.modules["sdlc"] = sdlc; spec.loader.exec_module(sdlc)
    board = sdlc._load_board()
    for c in board.state(repo)["changes"]:
        p = c.get("progress")
        print(label, "|", c["change"], c["column"], None if not p else (p["steps"], "running=%s" % p["running"], "elapsed=%s" % p["elapsed"]))
    EOF
    cat > "$S/bin/claude" <<EOF
    #!/bin/sh
    # stand-in agent: reads the board while its session "runs", then returns a draft
    [ "\$1" = "-p" ] || exit 1
    PYTHONDONTWRITEBYTECODE=1 "$W/.venv/bin/python" "$S/probe.py" "$W" "$S/repo" "DURING \$STAGE_LABEL" >> "$S/seen.log" 2>&1
    printf '%s\n' '{"type":"assistant","message":{"content":[{"type":"text","text":"---\nid: 001\n---\n\n# 001 spec\n\n## Requirements\n\n- R1. Drafts reopen.\n"}]}}'
    printf '%s\n' '{"type":"result","is_error":false,"result":"---\nid: 001\n---\n\n# 001 spec\n\n## Requirements\n\n- R1. Drafts reopen.\n","total_cost_usd":0.1,"duration_ms":10,"num_turns":1,"usage":{"input_tokens":1,"output_tokens":1}}'
    EOF
    chmod +x "$S/bin/claude"
    cd "$S/repo" && git init -q -b main && git config user.name t && git config user.email t@example.invalid && printf '.claude/\n' > .gitignore && printf '[commands]\ncheck = "true"\n' > .sdlc/config.toml && git add -A && git commit -qm init && uv run --quiet --script "$W/scripts/sdlc.py" new reopen-drafts --tier 2; ls .claude/worktrees
Exit: 1
Output:
      created  <tmp>/tmp.3PVKdUCI7w/repo/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)
      created  <tmp>/tmp.3PVKdUCI7w/repo/.sdlc/work/001-reopen-drafts/spec.md  (plugin template)
      created  <tmp>/tmp.3PVKdUCI7w/repo/.sdlc/work/001-reopen-drafts/plan.md  (plugin template)

    ■ 001-reopen-drafts — tier 2, stage: plan
        next: fill in <tmp>/tmp.3PVKdUCI7w/repo/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome, then /sdlc:spec)
    ls: .claude/worktrees: No such file or directory

### Call 9

Command:
    S=<tmp>/tmp.3PVKdUCI7w
    W="$PWD"
    cd "$S/repo" && git worktree add -q -b 001-reopen-drafts .claude/worktrees/001-reopen-drafts main && mkdir -p .claude/worktrees/001-reopen-drafts/.sdlc/work && mv .sdlc/work/001-reopen-drafts .claude/worktrees/001-reopen-drafts/.sdlc/work/ && git status --short; T="$S/repo/.claude/worktrees/001-reopen-drafts"
    cd "$T" && echo "== first draft" && STAGE_LABEL=first-draft PATH="$S/bin:$PATH" uv run --quiet --script "$W/plugins/factory/scripts/factory.py" agent 001 --task spec
    PYTHONDONTWRITEBYTECODE=1 "$W/.venv/bin/python" "$S/probe.py" "$W" "$S/repo" "AFTER first-draft" >> "$S/seen.log" 2>&1
    printf '# Decisions\n\n- [x] R1 (person, revise): keep both edits\n' > .sdlc/work/001-reopen-drafts/decisions.md
    echo "== revise" && STAGE_LABEL=revise PATH="$S/bin:$PATH" uv run --quiet --script "$W/plugins/factory/scripts/factory.py" agent 001 --task spec --revise R1
    echo "== recheck" && STAGE_LABEL=recheck PATH="$S/bin:$PATH" uv run --quiet --script "$W/plugins/factory/scripts/factory.py" agent 001 --task spec --recheck
    echo "== log"; cat "$S/seen.log"; cat .sdlc/work/001-reopen-drafts/runs/spec-writer.sessions
Exit: 0
Output:
    == recheck
    {
      "change": "001-reopen-drafts",
      "task": "spec",
      "role": "spec-writer",
      "model": "opus",
      "session": "d93eb9b3-4be4-463d-997a-ef58b7f8eeb1",
      "to": ".sdlc/work/001-reopen-drafts/runs/spec-draft.md",
      "exit": 0,
      "questions": null,
      "preamble": null,
      "preview": "## Requirements\n\n- R1. Drafts reopen."
    }
    == log
    DURING first-draft | 001-reopen-drafts designing ([{'name': 'spec', 'state': 'current', 'label': 'spec'}], 'running=True', 'elapsed=1')
    AFTER first-draft | 001-reopen-drafts designing ([{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}], 'running=False', 'elapsed=None')
    DURING revise | 001-reopen-drafts designing ([{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}], 'running=False', 'elapsed=None')
    DURING recheck | 001-reopen-drafts designing ([{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}], 'running=False', 'elapsed=None')
    d93eb9b3-4be4-463d-997a-ef58b7f8eeb1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/319-designing-card-spec-step

### Call 10

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_a_run_without_a_record_has_no_track tests/test_board.py::test_the_board_fixture_shows_every_card_state
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 59.37s

### Call 11

Command:
    S=<tmp>/tmp.3PVKdUCI7w; sh tests/fixtures/board/build.sh tests/fixtures/board/changes "$S/fixture" && PYTHONDONTWRITEBYTECODE=1 .venv/bin/python "$S/probe.py" "$PWD" "$S/fixture" FIXTURE; git status --short
Exit: 0
Output:
    FIXTURE | 001-draft-labels planned None
    FIXTURE | 002-draft-history designing None
    FIXTURE | 003-draft-export building None
    FIXTURE | 004-draft-search ready None
    Traceback (most recent call last):
      File "<tmp>/tmp.3PVKdUCI7w/probe.py", line 9, in <module>
        print(label, "|", c["change"], c["column"], None if not p else (p["steps"], "running=%s" % p["running"], "elapsed=%s" % p["elapsed"]))
                                                                                                   ~^^^^^^^^^^^
    KeyError: 'running'
     M scripts/board.py
     M scripts/factory_records.py
     M tests/fixtures/board/build.sh
     M tests/test_board.py
    ?? .sdlc/work/319-designing-card-spec-step/
    ?? tests/fixtures/board/changes/015-draft-filters/
    ?? tests/fixtures/board/changes/016-draft-folders/

### Call 12

Command:
    S=<tmp>/tmp.3PVKdUCI7w; cat > "$S/probe2.py" <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    wt, repo = Path(sys.argv[1]), Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("sdlc", wt / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec); sys.modules["sdlc"] = sdlc; spec.loader.exec_module(sdlc)
    for c in sdlc._load_board().state(repo)["changes"]:
        p = c.get("progress") or {}
        if c["change"][:3] in ("015", "016"):
            print(c["change"], c["column"], p.get("kind"), p.get("steps"), p.get("running"), p.get("elapsed"))
    EOF
    PYTHONDONTWRITEBYTECODE=1 .venv/bin/python "$S/probe2.py" "$PWD" "$S/fixture"
Exit: 0
Output:
    015-draft-filters designing spec [{'name': 'spec', 'state': 'current', 'label': 'spec'}] True 8
    016-draft-folders designing spec [{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}] False None

### Call 13

Command:
    mkdir -p /tmp/behaviour-319-r1 && cat > /tmp/behaviour-319-r1/spec-run.sh <<'XEOF'
    #!/bin/sh
    # spec-run.sh <worktree>: real `factory.py agent --task spec`, then --revise and --recheck, in a
    # scratch repo, with a stand-in `claude` that reads the board while its session runs.
    set -eu
    W=$1
    S=$(mktemp -d)
    mkdir -p "$S/bin" "$S/repo/.sdlc"
    cat > "$S/probe.py" <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    wt, repo, label = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    spec = importlib.util.spec_from_file_location("sdlc", wt / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec); sys.modules["sdlc"] = sdlc; spec.loader.exec_module(sdlc)
    for c in sdlc._load_board().state(repo)["changes"]:
        p = c.get("progress") or {}
        print(label, "|", c["column"], [(s["state"], s["label"]) for s in p.get("steps", [])],
              "running=%s elapsed=%s" % (p.get("running"), p.get("elapsed")))
    EOF
    cat > "$S/bin/claude" <<EOF
    #!/bin/sh
    PYTHONDONTWRITEBYTECODE=1 "$W/.venv/bin/python" "$S/probe.py" "$W" "$S/repo" "DURING \$LABEL" >> "$S/seen.log" 2>&1
    printf '%s\n' '{"type":"assistant","message":{"content":[{"type":"text","text":"---\nid: 001\n---\n\n## Requirements\n\n- R1. Drafts reopen.\n"}]}}'
    printf '%s\n' '{"type":"result","is_error":false,"result":"ok","total_cost_usd":0.1,"duration_ms":10,"num_turns":1,"usage":{"input_tokens":1,"output_tokens":1}}'
    EOF
    chmod +x "$S/bin/claude"
    cd "$S/repo"
    git init -q -b main
    git config user.name t
    git config user.email t@example.invalid
    printf '.claude/\n' > .gitignore
    printf '[commands]\ncheck = "true"\n' > .sdlc/config.toml
    git add -A
    git commit -qm init
    uv run --quiet --script "$W/scripts/sdlc.py" new reopen-drafts --tier 2 > /dev/null
    T="$S/repo/.claude/worktrees/001-reopen-drafts"
    git worktree add -q -b 001-reopen-drafts "$T" main
    mkdir -p "$T/.sdlc/work"
    mv .sdlc/work/001-reopen-drafts "$T/.sdlc/work/"
    cd "$T"
    run() {
      label=$1
      shift
      LABEL=$label PATH="$S/bin:$PATH" uv run --quiet --script "$W/plugins/factory/scripts/factory.py" agent 001 --task spec "$@" > /dev/null
    }
    run first-draft
    PYTHONDONTWRITEBYTECODE=1 "$W/.venv/bin/python" "$S/probe.py" "$W" "$S/repo" "AFTER first-draft" >> "$S/seen.log" 2>&1
    printf '# Decisions\n\n- [x] R1 (person, revise): keep both edits\n' > .sdlc/work/001-reopen-drafts/decisions.md
    run revise --revise R1
    run recheck --recheck
    cat "$S/seen.log"
    echo "spec-writer sessions recorded: $(wc -l < .sdlc/work/001-reopen-drafts/runs/spec-writer.sessions)"
    XEOF
    sh /tmp/behaviour-319-r1/spec-run.sh "$PWD"
Exit: 0
Output:
    DURING first-draft | designing [('current', 'spec')] running=True elapsed=1
    AFTER first-draft | designing [('paused', 'spec draft')] running=False elapsed=None
    DURING revise | designing [('paused', 'spec draft')] running=False elapsed=None
    DURING recheck | designing [('paused', 'spec draft')] running=False elapsed=None
    spec-writer sessions recorded:        1

### Call 14

Command:
    git status --short
Exit: 0
Output:
     M scripts/board.py
     M scripts/factory_records.py
     M tests/fixtures/board/build.sh
     M tests/test_board.py
    ?? .sdlc/work/319-designing-card-spec-step/
    ?? tests/fixtures/board/changes/015-draft-filters/
    ?? tests/fixtures/board/changes/016-draft-folders/

### Call 15

Command:
    sh /tmp/behaviour-319-r1/spec-run.sh "$PWD"
Exit: 0
Output:
    DURING first-draft | designing [('current', 'spec')] running=True elapsed=1
    AFTER first-draft | designing [('paused', 'spec draft')] running=False elapsed=None
    DURING revise | designing [('paused', 'spec draft')] running=False elapsed=None
    DURING recheck | designing [('paused', 'spec draft')] running=False elapsed=None
    spec-writer sessions recorded:        1

### Call 16

Command:
    cat > /tmp/behaviour-319-r1/fixture.sh <<'XEOF'
    #!/bin/sh
    # fixture.sh <worktree>: the board fixture built in a scratch dir, its two new cards read back.
    set -eu
    W=$1
    S=$(mktemp -d)
    cat > "$S/probe.py" <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    wt, repo = Path(sys.argv[1]), Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("sdlc", wt / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec); sys.modules["sdlc"] = sdlc; spec.loader.exec_module(sdlc)
    for c in sdlc._load_board().state(repo)["changes"]:
        p = c.get("progress") or {}
        if c["change"][:3] in ("015", "016"):
            print(c["change"], c["column"], p.get("kind"), p.get("steps"), p.get("running"), p.get("elapsed"))
    EOF
    sh "$W/tests/fixtures/board/build.sh" "$W/tests/fixtures/board/changes" "$S/fixture"
    PYTHONDONTWRITEBYTECODE=1 "$W/.venv/bin/python" "$S/probe.py" "$W" "$S/fixture"
    XEOF
    echo written
Exit: 0
Output:
    written

### Call 17

Command:
    sh /tmp/behaviour-319-r1/fixture.sh "$PWD"
Exit: 0
Output:
    015-draft-filters designing spec [{'name': 'spec', 'state': 'current', 'label': 'spec'}] True 1
    016-draft-folders designing spec [{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}] False None

