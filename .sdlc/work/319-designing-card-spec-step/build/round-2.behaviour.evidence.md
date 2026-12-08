# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ae81d049-64c4-40e7-aa4b-1f922c9ad4f3
Task: review

### Call 1

Command:
    W=.sdlc/work/319-designing-card-spec-step; ls -R $W; git status --short; git log --oneline -6
Exit: 0
Output:
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-ui.sessions
    reviewer-ux.sessions
    step.md
     M scripts/board.py
     M scripts/factory_records.py
     M tests/fixtures/board/build.sh
     M tests/test_board.py
    ?? .sdlc/work/319-designing-card-spec-step/
    ?? tests/fixtures/board/changes/015-draft-filters/
    ?? tests/fixtures/board/changes/016-draft-folders/
    dd9537a6 Retire 2026-11-22-47
    d7c9a45a Retire 2026-11-20-37
    5dde159b Retire 2026-11-18-99
    c7f40854 File 2026-12-08-12
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready

### Call 2

Command:
    git diff scripts/ tests/
Exit: 0
Output:
    +     {"stage": "plan", "mode": "factory", "progress": {"kind": "spec", "paused": True}},
    +     "answer the spec draft's question in the session running /sdlc-factory:spec 016 (rerun it "
    +     "if that session ended)"),
         ("red gate", {"gate": {"current": True, "verdict": "FAIL"}},
          "the gate is red: read build/gate.md, fix it, then sdlc.py gate 016"),
         # 291 R13: a change held until what it waits on lands.
    @@ -1765,6 +1879,13 @@ def test_the_board_fixture_shows_every_card_state(tmp_path: Path, monkeypatch) -
         assert columns == {"planned", "designing", "building", "ready", "landing", "needs-you"}, columns
         factory_cards = [c for c in cards.values() if c["mode"] == "factory"]
         assert any(c.get("progress") and c["progress"]["steps"] for c in factory_cards), "a step track"
    +    # 319: a card under Designing whose spec-writer runs, and one whose draft waits on the person.
    +    specs = {
    +        c["progress"]["steps"][0]["state"]
    +        for c in factory_cards
    +        if (c.get("progress") or {}).get("kind") == "spec" and c["column"] == "designing"
    +    }
    +    assert specs == {"current", "paused"}, specs
         assert any(c.get("stopped") for c in factory_cards), "a stopped run"
         # 260: a stop the supervisor is mending, and one waiting on the person, each with long
         # problems, so the shots show the one-line state and the fold.

### Call 3

Command:
    grep -n "revise\|recheck\|SPEC_DRAFT\|spec-draft\|REVISION_RE\|def record_revision\|resumed" plugins/factory/scripts/factory.py | head -90; grep -n "revise\|recheck\|cases\|write-spec" plugins/factory/skills/spec/SKILL.md; grep -n "REVISION_RE\|^SPEC_DRAFT\|^SPEC_SESSIONS\|^LEDGER_FILE\|^AGENT_TIMEOUT\|^COSTS" scripts/factory_records.py
Exit: 0
Output:
    9338:    words = read_revision(folder, revise) if revise and not refusals else None
    14:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec *)'
    26:change's `runs/`, never in `spec.md`; this skill shows it, waits, and has `factory.py write-spec`
    81:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --recheck
    94:> `Write this as .sdlc/work/NNN-<slug>/spec.md and advance the change to stage: design? (yes / revise a requirement)`
    105:`revise a requirement` is a new draft: the person's words go to the same spec-writer, and the
    108:exist) as a ticked line, `- [x] R<n> (person, revise): <their words, as they gave them>`, `<n>`
    115:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --revise <R1>
    123:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec <NNN> && \
    127:`write-spec` copies `runs/spec-draft.md` exactly as shown, and refuses, writing nothing, when there
    49:LEDGER_FILE = "decisions.md"
    56:REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    69:SPEC_SESSIONS = Path("runs") / "spec-writer.sessions"
    70:SPEC_DRAFT = Path("runs") / "spec-draft.md"
    149:AGENT_TIMEOUT = 3 * 3600
    198:COSTS = Path("runs") / "costs.jsonl"
    492:    `(person, revise)` line (`REVISION_RE`) and is newer than `runs/spec-draft.md`, which the
    507:            if any(map(REVISION_RE.match, lines)) and asked > draft.stat().st_mtime:
    1086:    is `spec-writer`; `revisions`, the `REVISION_RE` lines in the ledger with a draft (0 for none),
    1117:    revisions = sum(1 for line in ledger if REVISION_RE.match(line)) if draft is not None else None

### Call 4

Command:
    sed -n 1,80p tests/fixtures/board/build.sh; ls tests/fixtures/board/changes/ tests/fixtures/board/changes/015-draft-filters tests/fixtures/board/changes/016-draft-folders -R
Exit: 1
Output:
    011-draft-preview
    012-draft-publish
    013-draft-rename
    014-draft-notify
    015-draft-filters
    016-draft-folders
    gates
    inbox.md
    seed-entry.md
    seed-intent.md

    tests/fixtures/board/changes/015-draft-filters:
    intent.md
    runs
    spec.md

    tests/fixtures/board/changes/016-draft-folders:
    intent.md
    runs
    spec.md

### Call 5

Command:
    sed -n 7640,7900p plugins/factory/scripts/factory.py; grep -n '"board"' -A12 scripts/sdlc.py | head -50; grep -n "def cmd_board\|def board_state\|def state(\|state.json" scripts/board.py | head -20
Exit: 0
Output:
    7917-    arg("--port", type=int, default=5170),
    7918-)
    7919-def cli_board(root: Path, home: Path, args) -> int:
    7920-    return _load_board().cmd_board(root, args.port)
    7921-
    7922-
    7923-def first_paragraph(body: str, heading: str) -> str:
    7924-    """The first paragraph under `## <heading>`, on one line; "" when there is none."""
    7925-    lines: list[str] = []
    7926-    inside = False
    7927-    for line in body.splitlines():
    7:The page (`board.html`, beside this file) polls `/state.json`, which is rebuilt from the change
    41:`/state.json` names its repo by `repo_id`, a hash of the main checkout's path, never the path, so
    49:what the running interpreter lacks) keeps the pair the board had, whole, and `/state.json`'s
    76:# What `/state.json` carries so a second `board` knows the port is already a board's.
    147:def state(root: Path) -> dict:
    1041:    if url.path == "/state.json":
    1176:    """The `state.json` whatever holds `port` answers with, or None when it answers nothing a
    1179:        with urllib.request.urlopen(f"http://{HOST}:{port}/state.json", timeout=10) as r:
    1186:def cmd_board(root: Path, port: int) -> int:

### Call 6

Command:
    grep -n "claude\b.*PATH\|def fake_claude\|FAKE_CLAUDE\|def _fake" tests/test_factory.py | head -20; grep -n '"claude"' plugins/factory/scripts/factory.py | head; grep -n "def launch\|def _session\|--output-format\|session-id\|def run_agent" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    7838:    argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{agent_name(role)}"]
    8017:    argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{role}", "--model", AUTOPILOT_MODEL]
    9365:    argv = ["claude", "-p", seed_spec_prompt(main, folder, words, recheck)]
    6848:    """A session's replies and its `result` events, in order, from `--output-format stream-json
    7817:        session, how = str(uuid.uuid4()), "--session-id"
    7840:    argv += ["--output-format", "stream-json", "--verbose", how, session]
    8018:    argv += ["--permission-mode", cfg["mode"], "--output-format", "stream-json", "--verbose"]
    8019:    argv += ["--session-id", session]
    9359:        session, how = str(uuid.uuid4()), "--session-id"
    9367:    argv += ["--output-format", "stream-json", "--verbose", how, session]

### Call 7

Command:
    sed -n 6845,6990p plugins/factory/scripts/factory.py; grep -n "def _claude" -A45 plugins/factory/scripts/factory.py; sed -n 55,135p plugins/factory/skills/spec/SKILL.md; grep -n "def record_closes" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
    4692-    if not path.is_file() or vouched(root, folder, path):
    4693-        return None
    4694-    rel = path.relative_to(folder).as_posix()
    4695-    return (f"{rel} isn't a record the script wrote: remove it, then run this again; nothing "
    4696-            "was run")  # fmt: skip
    4697-
    4698-
    4699-def landed_build(root: Path) -> str:
    4700-    """The change as a landing gates it: its commit, rebased onto the base branch."""
    4701-    return (_git(root, "rev-parse", "HEAD") or "")[:16]
    4702-
    4703-
    4704-# The gate a person runs by hand, `sdlc.py gate NNN`, and its record `build/gate.md`: on a factory
    4705-# run at `stage: test` it clears the approver's `gate` reasons, while its last attempt is a PASS on
    4706-# the build as it stands. Copies of `sdlc.py`'s `HAND_GATE`, `_hand_paths()`, `_hand_digests()`,
    4707-# `_hand_hash()` and `hand_build()`, pinned to them by `tests/test_hand_gate.py`; the record reads
    4708-# through `read_gate_file()`. Never a round's: `verdicts` and the gate history never read it.
    4709-HAND_GATE = Path("build") / "gate.md"
    4710-
    4711-

### Call 8

Command:
    S=$(mktemp -d) && echo "$S" && mkdir -p $S/bin $S/repo $S/out && cat > $S/bin/claude <<'EOF'
    #!/usr/bin/env python3
    # Stand-in agent: while "running", serve the real board and keep what /state.json says.
    import json, os, subprocess, time, urllib.request
    S = os.environ["SCRATCH"]; W = os.environ["WT"]
    p = subprocess.Popen(["uv", "run", "--quiet", "--script", W + "/scripts/sdlc.py", "board", "--port", "5391"],
                         cwd=S + "/repo", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    card = None
    for _ in range(100):
        try:
            d = json.load(urllib.request.urlopen("http://127.0.0.1:5391/state.json", timeout=5))
            card = [c for c in d.get("changes", d.get("cards", [])) if "reopen" in json.dumps(c)]
            break
        except Exception:
            time.sleep(0.2)
    p.terminate(); p.wait()
    keep = [{k: c.get(k) for k in ("column", "progress", "next")} for c in card or []]
    n = len(os.listdir(S + "/out"))
    open(S + "/out/during-%d.json" % n, "w").write(json.dumps(keep))
    text = "---\nid: 001\n---\n\n# spec\n\n## Requirements\n\n- R1. Drafts reopen.\n"
    print(json.dumps({"type": "result", "result": text, "is_error": False, "total_cost_usd": 0.01, "num_turns": 1,
                      "duration_ms": 10, "usage": {"input_tokens": 1, "output_tokens": 1}}))
    EOF
    chmod +x $S/bin/claude && cd $S/repo && git init -q -b main && git config user.name t && git config user.email t@example.invalid && mkdir .sdlc && printf '[commands]\ncheck = "true"\n' > .sdlc/config.toml && printf '.claude/\n' > .gitignore && git add -A && git commit -qm init && W=<path-to-clone>/.claude/worktrees/319-designing-card-spec-step && uv run --quiet --script $W/scripts/sdlc.py new reopen-drafts --tier 2
Exit: 0
Output:
    <tmp>/tmp.yYlnBJctHv
      created  <tmp>/tmp.yYlnBJctHv/repo/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)
      created  <tmp>/tmp.yYlnBJctHv/repo/.sdlc/work/001-reopen-drafts/spec.md  (plugin template)
      created  <tmp>/tmp.yYlnBJctHv/repo/.sdlc/work/001-reopen-drafts/plan.md  (plugin template)

    ■ 001-reopen-drafts — tier 2, stage: plan
        next: fill in <tmp>/tmp.yYlnBJctHv/repo/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome, then /sdlc:spec)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/319-designing-card-spec-step

### Call 9

Command:
    S=<tmp>/tmp.yYlnBJctHv; git -C $S/repo worktree list; git -C $S/repo status --short; git -C $S/repo branch
Exit: 0
Output:
    <tmp>/tmp.yYlnBJctHv/repo bef90fc [main]
    ?? .sdlc/last-id
    ?? .sdlc/work/
    * main

### Call 10

Command:
    S=<tmp>/tmp.yYlnBJctHv; W=<path-to-clone>/.claude/worktrees/319-designing-card-spec-step; T=$S/repo/.claude/worktrees/001-reopen-drafts; git -C $S/repo worktree add -q -b 001-reopen-drafts $T main && mkdir -p $T/.sdlc && mv $S/repo/.sdlc/work $T/.sdlc/work && mv $S/repo/.sdlc/last-id $T/.sdlc/last-id && git -C $T add -A && git -C $T commit -qm open && cd $T && SCRATCH=$S WT=$W PATH=$S/bin:$PATH uv run --quiet --script $W/plugins/factory/scripts/factory.py agent 001 --task spec; echo "exit $?"; cat $S/out/during-0.json; echo; ls $T/.sdlc/work/001-reopen-drafts $T/.sdlc/work/001-reopen-drafts/runs; cat $T/.sdlc/work/001-reopen-drafts/runs/spec-writer.sessions $T/.sdlc/work/001-reopen-drafts/runs/costs.jsonl
Exit: 0
Output:
      "exit": 0,
      "questions": null,
      "preamble": null,
      "preview": "## Requirements\n\n- R1. Drafts reopen."
    }
    exit 0
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "current", "label": "spec"}], "round": null, "limit": null, "step": "spec", "paused": false, "stopped": false, "problems": [], "moves": null, "early":
    <tmp>/tmp.yYlnBJctHv/repo/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts:
    intent.md
    plan.md
    runs
    spec.md

    <tmp>/tmp.yYlnBJctHv/repo/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/runs:
    costs.jsonl
    spec-draft.md
    spec-writer.sessions
    9520b1d6-89cb-4622-b17c-5bcddcf6d010
    {"session": "9520b1d6-89cb-4622-b17c-5bcddcf6d010", "role": "spec-writer", "model": "opus", "cost_usd": 0.01, "duration_ms": 10, "turns": 1, "in": 1, "out": 1, "cache_create": null, "cache_read": null, "started": "2026-12-08T04:11:17Z", "en
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/319-designing-card-spec-step

### Call 11

Command:
    S=<tmp>/tmp.yYlnBJctHv; W=<path-to-clone>/.claude/worktrees/319-designing-card-spec-step; T=$S/repo/.claude/worktrees/001-reopen-drafts; F=$T/.sdlc/work/001-reopen-drafts
    cat > $S/look.py <<'EOF'
    import json, os, subprocess, time, urllib.request
    S = os.environ["SCRATCH"]; W = os.environ["WT"]
    p = subprocess.Popen(["uv", "run", "--quiet", "--script", W + "/scripts/sdlc.py", "board", "--port", "5392"],
                         cwd=S + "/repo", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(100):
        try:
            d = json.load(urllib.request.urlopen("http://127.0.0.1:5392/state.json", timeout=5))
            break
        except Exception:
            time.sleep(0.2)
    p.terminate(); p.wait()
    for c in d.get("changes", d.get("cards", [])):
        g = c.get("progress") or {}
        print(c.get("column"), g.get("steps"), "elapsed", g.get("elapsed"), "| next:", c.get("next"))
    EOF
    export SCRATCH=$S WT=$W
    echo "== after first draft"; python3 $S/look.py
    printf '# Decisions\n\n- [x] R1 (person, revise): name the draft id first\n' > $F/decisions.md
    cd $T && PATH=$S/bin:$PATH uv run --quiet --script $W/plugins/factory/scripts/factory.py agent 001 --task spec --revise R1; echo "exit $?"
    echo "== during revision"; cat $S/out/during-1.json; echo
    echo "== after revision"; python3 $S/look.py; cat $F/runs/spec-writer.sessions
    echo "== recheck"; PATH=$S/bin:$PATH uv run --quiet --script $W/plugins/factory/scripts/factory.py agent 001 --task spec --recheck >/dev/null; echo "exit $?"; cat $S/out/during-2.json; echo
    echo "== after write-spec"; uv run --quiet --script $W/plugins/factory/scripts/factory.py write-spec 001 && uv run --quiet --script $W/plugins/factory/scripts/factory.py stage 001 design; python3 $S/look.py
Exit: 0
Output:
    exit 0
    == during revision
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "current", "label": "spec"}], "round": null, "limit": null, "step": "spec", "paused": false, "stopped": false, "problems": [], "moves": null, "early":
    == after revision
    designing [{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}] elapsed None | next: answer the spec draft's question in the session running /sdlc-factory:spec 001 (rerun it if that session ended)
    9520b1d6-89cb-4622-b17c-5bcddcf6d010
    == recheck
    exit 0
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "paused", "label": "spec draft"}], "round": null, "limit": null, "step": "spec", "paused": true, "stopped": false, "problems": [], "moves": null, "ear
    == after write-spec
    {
      "change": "001-reopen-drafts",
      "to": ".sdlc/work/001-reopen-drafts/spec.md"
    }
    {
      "change": "001-reopen-drafts",
      "stage": "design"
    }
    designing None elapsed None | next: plan mode, then build it
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/319-designing-card-spec-step

### Call 12

Command:
    uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track tests/test_board.py::test_a_run_without_a_record_has_no_track tests/test_board.py::test_an_upgrade_pauses_the_step_track tests/test_board.py::test_the_board_fixture_shows_every_card_state -q -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed in 11.53s

### Call 13

Command:
    S=<tmp>/tmp.yYlnBJctHv; W=<path-to-clone>/.claude/worktrees/319-designing-card-spec-step; sh $W/tests/fixtures/board/build.sh $W/tests/fixtures/board/changes $S/fx/repo && mkdir -p $S/fxl && ln -s $S/fx/repo $S/fxl/repo && SCRATCH=$S/fxl WT=$W python3 $S/look.py; git -C $W status --short
Exit: 0
Output:
    ready None elapsed None | next: /sdlc:ship
    building [{'name': 'build', 'state': 'done', 'label': 'build'}, {'name': 'gate', 'state': 'done', 'label': 'gate'}, {'name': 'review', 'state': 'current', 'label': 'reviews 1/2'}, {'name': 'arbitrate', 'state': 'todo', 'label': 'arbitrate'}
    needs-you None elapsed None | next: rerun /sdlc-factory:build 006, or /sdlc:ship 006
    needs-you None elapsed None | next: decide D1 in the session running /sdlc-factory:build 007 (rerun it if that session ended)
    needs-you [{'name': 'build', 'state': 'done', 'label': 'build'}, {'name': 'gate', 'state': 'done', 'label': 'gate'}, {'name': 'review', 'state': 'done', 'label': 'review'}, {'name': 'arbitrate', 'state': 'done', 'label': 'arbitrate'}, {'nam
    ready [{'name': 'build', 'state': 'done', 'label': 'build'}, {'name': 'gate', 'state': 'done', 'label': 'gate'}, {'name': 'review', 'state': 'done', 'label': 'review'}, {'name': 'arbitrate', 'state': 'done', 'label': 'arbitrate'}, {'name':
    landing [{'name': 'build', 'state': 'done', 'label': 'build'}, {'name': 'gate', 'state': 'done', 'label': 'gate'}, {'name': 'review', 'state': 'done', 'label': 'review'}, {'name': 'arbitrate', 'state': 'done', 'label': 'arbitrate'}, {'name'
    needs-you None elapsed None | next: fix what its problems name
    landing [{'name': 'ship', 'state': 'done', 'label': 'ship'}, {'name': 'rebase', 'state': 'done', 'label': 'rebase'}, {'name': 'gate', 'state': 'done', 'label': 'gate'}, {'name': 'acceptance', 'state': 'done', 'label': 'acceptance'}, {'name'
    building [{'name': 'build', 'state': 'current', 'label': 'mending builder'}, {'name': 'gate', 'state': 'todo', 'label': 'gate'}, {'name': 'review', 'state': 'todo', 'label': 'review'}, {'name': 'arbitrate', 'state': 'todo', 'label': 'arbitr
    building [{'name': 'build', 'state': 'done', 'label': 'build'}, {'name': 'gate', 'state': 'done', 'label': 'gate'}, {'name': 'review', 'state': 'done', 'label': 'reviews 1/1'}, {'name': 'arbitrate', 'state': 'done', 'label': 'arbitrate'}, {
    designing [{'name': 'spec', 'state': 'current', 'label': 'spec'}] elapsed 1 | next: the factory is drafting its spec: wait for it, or /sdlc-factory:spec 015 if its session ended
    designing [{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}] elapsed None | next: answer the spec draft's question in the session running /sdlc-factory:spec 016 (rerun it if that session ended)
     M scripts/board.py
     M scripts/factory_records.py
     M tests/fixtures/board/build.sh
     M tests/test_board.py
    ?? .sdlc/work/319-designing-card-spec-step/
    ?? tests/fixtures/board/changes/015-draft-filters/
    ?? tests/fixtures/board/changes/016-draft-folders/

### Call 14

Command:
    S=<tmp>/tmp.yYlnBJctHv; cat > $S/e2e.sh <<'EOF'
    # e2e.sh <worktree>: a new scratch repo; the real factory.py and board, a stand-in claude.
    set -eu
    W=$1; H=$(cd "$(dirname "$0")" && pwd); S=$(mktemp -d); mkdir -p $S/repo $S/out; cp -R $H/bin $H/look.py $S/
    export SCRATCH=$S WT=$W
    F_PY=$W/plugins/factory/scripts/factory.py; SDLC=$W/scripts/sdlc.py
    cd $S/repo; git init -q -b main; git config user.name t; git config user.email t@example.invalid
    mkdir .sdlc; printf '[commands]\ncheck = "true"\n' > .sdlc/config.toml; printf '.claude/\n' > .gitignore
    git add -A; git commit -qm init
    uv run --quiet --script $SDLC new reopen-drafts --tier 2 >/dev/null
    T=$S/repo/.claude/worktrees/001-reopen-drafts
    git worktree add -q -b 001-reopen-drafts $T main; mv .sdlc/work .sdlc/last-id $T/.sdlc/
    git -C $T add -A; git -C $T commit -qm open; F=$T/.sdlc/work/001-reopen-drafts
    agent() { (cd $T && PATH=$S/bin:$PATH uv run --quiet --script $F_PY agent 001 --task spec "$@" >/dev/null); }
    agent; echo "== during first draft"; cat $S/out/during-0.json; echo
    echo "== draft in"; python3 $S/look.py
    printf '# Decisions\n\n- [x] R1 (person, revise): name the draft id first\n' > $F/decisions.md
    agent --revise R1; echo "== during revision"; cat $S/out/during-1.json; echo
    echo "== revised draft in"; python3 $S/look.py
    echo "== sessions"; cat $F/runs/spec-writer.sessions
    agent --recheck; echo "== during recheck"; cat $S/out/during-2.json; echo
    (cd $T && uv run --quiet --script $F_PY write-spec 001 >/dev/null && uv run --quiet --script $F_PY stage 001 design >/dev/null)
    echo "== spec written, design"; python3 $S/look.py
    EOF
    sh $S/e2e.sh <path-to-clone>/.claude/worktrees/319-designing-card-spec-step
Exit: 0
Output:
    == during first draft
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "current", "label": "spec"}], "round": null, "limit": null, "step": "spec", "paused": false, "stopped": false, "problems": [], "moves": null, "early":
    == draft in
    designing [{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}] elapsed None | next: answer the spec draft's question in the session running /sdlc-factory:spec 001 (rerun it if that session ended)
    == during revision
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "current", "label": "spec"}], "round": null, "limit": null, "step": "spec", "paused": false, "stopped": false, "problems": [], "moves": null, "early":
    == revised draft in
    designing [{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}] elapsed None | next: answer the spec draft's question in the session running /sdlc-factory:spec 001 (rerun it if that session ended)
    == sessions
    943a84c9-d109-4df1-a48e-7022ce605e98
    == during recheck
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "paused", "label": "spec draft"}], "round": null, "limit": null, "step": "spec", "paused": true, "stopped": false, "problems": [], "moves": null, "ear
    == spec written, design
    designing None elapsed None | next: plan mode, then build it

### Call 15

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

## Run 2

Session: ed326690-52fd-4c34-ba80-19d5fc59e0ee
Task: mend

### Call 1

Command:
    ls -R .sdlc/work/319-designing-card-spec-step && git log --oneline -5 && git status --short && git diff --stat main...HEAD
Exit: 0
Output:
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-ui.sessions
    reviewer-ux.sessions
    step.md
    stopped.md
    dd9537a6 Retire 2026-11-22-47
    d7c9a45a Retire 2026-11-20-37
    5dde159b Retire 2026-11-18-99
    c7f40854 File 2026-12-08-12
    b7b6a5cc Close 308-ready-wait-cleared
     M scripts/board.py
     M scripts/factory_records.py
     M tests/fixtures/board/build.sh
     M tests/test_board.py
    ?? .sdlc/work/319-designing-card-spec-step/
    ?? tests/fixtures/board/changes/015-draft-filters/
    ?? tests/fixtures/board/changes/016-draft-folders/

### Call 2

Command:
    git diff
Exit: 0
Output:
    +     {"stage": "plan", "mode": "factory", "progress": {"kind": "spec", "paused": True}},
    +     "answer the spec draft's question in the session running /sdlc-factory:spec 016 (rerun it "
    +     "if that session ended)"),
         ("red gate", {"gate": {"current": True, "verdict": "FAIL"}},
          "the gate is red: read build/gate.md, fix it, then sdlc.py gate 016"),
         # 291 R13: a change held until what it waits on lands.
    @@ -1765,6 +1879,13 @@ def test_the_board_fixture_shows_every_card_state(tmp_path: Path, monkeypatch) -
         assert columns == {"planned", "designing", "building", "ready", "landing", "needs-you"}, columns
         factory_cards = [c for c in cards.values() if c["mode"] == "factory"]
         assert any(c.get("progress") and c["progress"]["steps"] for c in factory_cards), "a step track"
    +    # 319: a card under Designing whose spec-writer runs, and one whose draft waits on the person.
    +    specs = {
    +        c["progress"]["steps"][0]["state"]
    +        for c in factory_cards
    +        if (c.get("progress") or {}).get("kind") == "spec" and c["column"] == "designing"
    +    }
    +    assert specs == {"current", "paused"}, specs
         assert any(c.get("stopped") for c in factory_cards), "a stopped run"
         # 260: a stop the supervisor is mending, and one waiting on the person, each with long
         # problems, so the shots show the one-line state and the fold.

### Call 3

Command:
    ls tests/fixtures plugins/factory/scripts; grep -n "def cmd_agent\|def run_claude\|def _claude\|\"claude\"\|SDLC_CLAUDE\|def cmd_write_spec\|\"--revise\"\|\"--recheck\"\|add_argument(\"--task\|def cmd_stage" plugins/factory/scripts/factory.py | head -60; grep -n "def cmd_board" -A60 scripts/sdlc.py | head -90; grep -n "def fake_claude\|def _fake\|FAKE\|spec-draft\|def _claude" tests/test_factory*.py | head -40; ls /tmp | grep -i 319
Exit: 0
Output:
    tests/test_factory_agent.py:1052:        (folder / "runs" / "spec-draft.md").unlink()
    tests/test_factory_agent.py:1087:    draft = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
    tests/test_factory_agent.py:1158:    monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(0.5))
    tests/test_factory_agent.py:1161:    monkeypatch.setenv("FAKE_CLAUDE_REPLIES", json.dumps(["VERDICT: PASS"]))
    tests/test_factory_agent.py:1183:    monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(0.5))
    tests/test_factory_agent.py:1185:    monkeypatch.setenv("FAKE_CLAUDE_REPLIES", json.dumps(["VERDICT: PASS"]))
    tests/test_factory_agent.py:1186:    monkeypatch.delenv("FAKE_CLAUDE_FIGURES")
    tests/test_factory_agent.py:1192:    monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(0.5))
    tests/test_factory_agent.py:1235:    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "- KEPT: code: C1: code fix 1")
    tests/test_factory_agent.py:1277:    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "- KEPT: code: C1: code fix 1")
    tests/test_factory_edits.py:101:    (folder / "runs" / "spec-draft.md").write_text("# 008 — spec\n\nR1. It works.\n", "utf-8")
    tests/test_factory_decisions.py:649:    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "DECISION: READY\n\nStill fine.")
    tests/test_factory_decisions.py:1378:    assert code == 0 and out["to"].endswith("runs/spec-draft.md"), out
    tests/test_factory_gate.py:59:    _gate_config(root, 'echo base-ran; test -z "$FAKE_GATE_FAIL"')
    tests/test_factory_gate.py:66:    monkeypatch.setenv("FAKE_GATE_FAIL", "1")
    tests/test_factory_gate.py:84:    monkeypatch.delenv("FAKE_GATE_FAIL")
    0A13319B-70E7-498B-9F99-4E28A1EB6931_IN
    0A13319B-70E7-498B-9F99-4E28A1EB6931_OUT
    behaviour-319-r1
    zeb_def_ipc_13194

### Call 4

Command:
    ls -la /tmp/behaviour-319-r1 /tmp/behaviour-319-r2 "$TMPDIR" 2>&1 | head -60; find /tmp/ /private/tmp/claude-* "$TMPDIR" -maxdepth 6 -name e2e.sh 2>/dev/null
Exit: 0
Output:
    /tmp/b306.vF8L4F/e2e.sh
    /tmp/b302.j1Md27/e2e.sh
    /tmp/behaviour309land.4CpfWP/e2e.sh
    /tmp/b302land.pbUAbv/e2e.sh
    /tmp/behaviour309r2b.LqgBuO/e2e.sh
    /tmp/behaviour309land.AWjHbu/e2e.sh
    /tmp/behaviour309land.9xLD3f/e2e.sh
    /tmp/behaviour309.wvdwIF/e2e.sh
    /tmp/behaviour309land.de3VmB/e2e.sh
    /tmp/behaviour309r2.6NkxAP.old.89204/e2e.sh
    <tmp>/tmp.11JJSO5bRk/e2e.sh
    <tmp>/tmp.tAUzPbep5j/e2e.sh
    <tmp>/tmp.Z6VLf4Vn8X/e2e.sh
    <tmp>/tmp.Nx9lk3sJtW/e2e.sh
    <tmp>/tmp.qrtcrzKgqQ/e2e.sh
    <tmp>/tmp.rwqmpBhyyo/e2e.sh
    <tmp>/tmp.vWFOtWhkFQ/e2e.sh
    <tmp>/tmp.yYlnBJctHv/e2e.sh
    <tmp>/tmp.7oi0izz4Ui/e2e.sh
    <tmp>/tmp.jDf0OYPSgk/e2e.sh

### Call 5

Command:
    cat /tmp/behaviour-319-r1/spec-run.sh /tmp/behaviour-319-r1/fixture.sh; grep -l "spec-writer\|--revise" <tmp>/tmp.*/e2e.sh 2>/dev/null
Exit: 0
Output:
    echo "spec-writer sessions recorded: $(wc -l < .sdlc/work/001-reopen-drafts/runs/spec-writer.sessions)"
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
    <tmp>/tmp.yYlnBJctHv/e2e.sh

### Call 6

Command:
    cd <tmp>/tmp.yYlnBJctHv && ls -R . && cat look.py bin/*
Exit: 0
Output:
    import json, os, subprocess, time, urllib.request
    S = os.environ["SCRATCH"]; W = os.environ["WT"]
    p = subprocess.Popen(["uv", "run", "--quiet", "--script", W + "/scripts/sdlc.py", "board", "--port", "5391"],
                         cwd=S + "/repo", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    card = None
    for _ in range(100):
        try:
            d = json.load(urllib.request.urlopen("http://127.0.0.1:5391/state.json", timeout=5))
            card = [c for c in d.get("changes", d.get("cards", [])) if "reopen" in json.dumps(c)]
            break
        except Exception:
            time.sleep(0.2)
    p.terminate(); p.wait()
    keep = [{k: c.get(k) for k in ("column", "progress", "next")} for c in card or []]
    n = len(os.listdir(S + "/out"))
    open(S + "/out/during-%d.json" % n, "w").write(json.dumps(keep))
    text = "---\nid: 001\n---\n\n# spec\n\n## Requirements\n\n- R1. Drafts reopen.\n"
    print(json.dumps({"type": "result", "result": text, "is_error": False, "total_cost_usd": 0.01, "num_turns": 1,
                      "duration_ms": 10, "usage": {"input_tokens": 1, "output_tokens": 1}}))
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/319-designing-card-spec-step

### Call 7

Command:
    lsof -nP -iTCP:5391 -iTCP:5392 -sTCP:LISTEN; echo "lsof exit $?"
Exit: 0
Output:
    lsof exit 1

### Call 8

Command:
    sh <tmp>/tmp.yYlnBJctHv/e2e.sh <path-to-clone>/.claude/worktrees/319-designing-card-spec-step
Exit: 0
Output:
    == during first draft
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "current", "label": "spec"}], "round": null, "limit": null, "step": "spec", "paused": false, "stopped": false, "problems": [], "moves": null, "early":
    == draft in
    designing [{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}] elapsed None | next: answer the spec draft's question in the session running /sdlc-factory:spec 001 (rerun it if that session ended)
    == during revision
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "current", "label": "spec"}], "round": null, "limit": null, "step": "spec", "paused": false, "stopped": false, "problems": [], "moves": null, "early":
    == revised draft in
    designing [{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}] elapsed None | next: answer the spec draft's question in the session running /sdlc-factory:spec 001 (rerun it if that session ended)
    == sessions
    54624e5a-48b3-4b0a-b0e6-87088bd5d55d
    == during recheck
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "paused", "label": "spec draft"}], "round": null, "limit": null, "step": "spec", "paused": true, "stopped": false, "problems": [], "moves": null, "ear
    == spec written, design
    designing None elapsed None | next: plan mode, then build it

### Call 9

Command:
    uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track tests/test_board.py::test_a_run_without_a_record_has_no_track tests/test_board.py::test_an_upgrade_pauses_the_step_track tests/test_board.py::test_the_board_fixture_shows_every_card_state -q -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed in 11.16s

### Call 10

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

### Call 11

Command:
    ls .sdlc/work/319-designing-card-spec-step
Exit: 0
Output:
    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs

