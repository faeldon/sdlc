# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cab394da-a884-41b1-84ef-88681b499b3c
Task: land-review

### Call 1

Command:
    ls .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits/build; git diff 6f0a2d245cdb0339c74062b26c23cdcee9c9300e...HEAD --stat; echo $SDLC_CPUS
Exit: 0
Output:
     .../runs/machine-waits.jsonl                       |  74 ++
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-ui.sessions                      |   2 +
     .../runs/reviewer-ux.sessions                      |   2 +
     .../runs/step.md                                   |   6 +
     AGENTS.md                                          |   6 +-
     plugins/factory/README.md                          |  14 +-
     plugins/factory/scripts/factory.py                 | 120 +++-
     plugins/factory/scripts/holding.py                 |   6 +-
     plugins/factory/skills/build/SKILL.md              |  15 +-
     scripts/board.html                                 |   6 +-
     scripts/board.py                                   |   5 +-
     scripts/factory_records.py                         |  74 +-
     tests/test_holding.py                              |  29 +
     tests/test_modules.py                              |  46 ++
     tests/test_unrun.py                                | 170 ++++-
     52 files changed, 2717 insertions(+), 47 deletions(-)
    1

### Call 2

Command:
    git diff 6f0a2d245cdb0339c74062b26c23cdcee9c9300e...HEAD -- plugins scripts tests AGENTS.md
Exit: 0
Output:
    +on an approving hold that doesn't start for a reason other than still waiting on its changes
    +(`only_waiting()`), which adds `RELEASED:` to the change's `runs/held.md`,
     vouched, before the build question: it only takes the earlier yes away, and never under autopilot
     (`cmd_start()`, `spend_hold()`). Never a stash (the stack is shared
     across worktrees), and never a merge of `main` into the branch, which close would put on `main`'s
    @@ -426,7 +427,8 @@ and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`; it runs `
     `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
     `verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
     `runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    -session changed `decisions.md`, `spec.md` or `runs/unrecorded`, a stop (`session_edits()`), the
    +session changed `decisions.md`, `spec.md`, `runs/unrecorded` or `runs/unrun`, a stop
    +(`session_edits()`), the
     vouched `runs/unrecorded`, a reply whose evidence record couldn't be written
     (`evidence_problems()`), the vouched `runs/unrun`, a reviewer reply whose session's commands were
     refused for the machine's room, never counted and mended under a whole-session hold
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 3659ee3d..edda3165 100644
    --- a/plugins/factory/README.md
    ...
    </persisted-output>

### Call 3

Command:
    ls .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits/; cat .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits/decisions.md; head -30 .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits/build/round-2.gate.md
Exit: 0
Output:
    Waited: 30.1
    Tree: unchanged

    Last 80 lines of its output:

                                         'with capture_output.')
                    kwargs['stdout'] = PIPE
                    kwargs['stderr'] = PIPE

                with Popen(*popenargs, **kwargs) as process:
                    try:
                        stdout, stderr = process.communicate(input, timeout=timeout)
                    except TimeoutExpired as exc:
                        process.kill()
                        if _mswindows:
                            # Windows accumulates the output in a single blocking
                            # read() call run on child threads, with the timeout
                            # being done in a join() on those threads.  communicate()
                            # _after_ kill() is required to collect that and add it
                            # to the exception.

### Call 4

Command:
    grep -n "def _approved" -A45 tests/test_holding.py; grep -n "^def _waits\|^def _close\|^def _held\|^def _repo\|^def _change" -A25 tests/test_holding.py | head -200; grep -n "gate\|Verdict\|GATE\|Scope" .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits/build/round-2.gate.md | head -30
Exit: 0
Output:
    437-    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
    438-            if p.is_file()}  # fmt: skip
    439-
    440-
    441-def test_hold_writes_depends_on_in_place_and_starts_nothing(tmp_path, capsys) -> None:
    442-    """R6: `hold` sets `depends_on:` to the union, ascending, editing that one line (or adding one
    443-    before the closing `---`), writes `runs/held.md`, and nothing else: no session, no commit, no
    444-    stage moved; a rerun with the same ids changes no byte."""
    445-    tree = _held_tree(tmp_path, depends="[290]")
    446-    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    447-    intent = folder / "intent.md"
    448-    before, head = intent.read_text(encoding="utf-8"), _git(tree, "rev-parse", "HEAD")
    449-    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288")
    450-    assert code == 0 and out["depends_on"] == ["288", "290"], out
    451-    after = intent.read_text(encoding="utf-8")
    452-    assert after == before.replace("depends_on: [290]\n", "depends_on: [288, 290]\n")
    453-    assert after.startswith("---\nid: 008\n") and "stage: design\n" in after
    1:GATE: PASS
    5:Verdict: FAIL
    99:Verdict: PASS

### Call 5

Command:
    sed -n 1,78p tests/test_holding.py
Exit: 0
Output:
        problem: str = "Real prose.", edits: tuple[str, ...] = (),
    ) -> Path:  # fmt: skip
        """Change `name` in a worktree of its own, its intent committed on its branch, then `edits`
        written uncommitted. Its checkout."""
        tree = root / ".claude" / "worktrees" / name
        _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
        ident, slug = name.split("-", 1)
        folder = tree / ".sdlc" / "work" / name
        _write(folder / "intent.md", INTENT.format(
            id=ident, slug=slug, tier=tier, stage=stage, depends=depends, problem=problem))  # fmt: skip
        if tier == 2:
            _write(folder / "spec.md", SPEC)
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", f"wip {name}")
        for rel in edits:
            _write(tree / rel, "edited\n")
        return tree


    def _close(root: Path, name: str) -> None:

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_unrun.py tests/test_holding.py::test_a_hold_still_waiting_keeps_its_yes tests/test_holding.py::test_a_stop_that_asks_spends_the_yes tests/test_modules.py::test_read_unrun_is_the_factorys tests/test_modules.py::test_ever_vouched_in_is_the_factorys
Exit: 0
Output:
    ..................................                                       [100%]
    34 passed in 6.81s

### Call 7

Command:
    grep -n '"hold"\|"--approves"\|"--on"\|"--run"\|def main' plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py; mktemp -d
Exit: 75
Output:
    421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 8

Command:
    grep -n '"hold"\|"--approves"\|"--on"\|"--run"\|def main' plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:228:    "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold",
    plugins/factory/scripts/factory.py:2313:    out["waits_on"], out["hold"], out["released"] = [], None, None
    plugins/factory/scripts/factory.py:2327:            out["question"], out["hold"] = holding.held_question(
    plugins/factory/scripts/factory.py:2330:        waits = out["waits_on"] if out["hold"] else None
    plugins/factory/scripts/factory.py:6997:    "hold",
    plugins/factory/scripts/factory.py:7000:    arg("--on", help="the changes it waits on, by number: 288,290"),
    plugins/factory/scripts/factory.py:7001:    arg("--approves", choices=("build", "spec"),
    plugins/factory/scripts/factory.py:7003:    arg("--run", help="the digest of the run start showed (its hold.run)"),
    plugins/factory/scripts/factory.py:10869:def main_checkout(root: Path) -> Path:
    plugins/factory/scripts/factory.py:11678:        out["question"], out["hold"] = holding.held_question(
    plugins/factory/scripts/factory.py:12503:        arg("--run", dest="mode", action="store_const", const="run"),
    plugins/factory/scripts/factory.py:12566:    arg("--run", action="store_true", help="take every step until done or a stop"),
    plugins/factory/scripts/factory.py:12619:def main() -> int:
    plugins/factory/scripts/holding.py:113:    holding = [w for w in waits if w.get("hold", True)] or (waits if spec_on_release else [])
    plugins/factory/scripts/holding.py:556:        wait["hold"] = "depends_on" in found[n] or any(
    plugins/factory/scripts/holding.py:596:    if new and start.get("hold"):
    plugins/factory/scripts/holding.py:825:        seen = [factory.DIR_RE.match(w["change"]).group(1) for w in shown if not w["hold"]

### Call 9

Command:
    S=/tmp/sdlc-421-behaviour; mkdir -p $S && cat > $S/e2e.py <<'EOF'
    import hashlib, json, subprocess, sys, tempfile
    from pathlib import Path
    script = str(Path.cwd() / "plugins/factory/scripts/factory.py")
    root = Path(tempfile.mkdtemp(dir="/tmp/sdlc-421-behaviour")) / "host"
    root.mkdir()
    def git(d, *a):
        subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", *a], cwd=d, check=True, capture_output=True)
    (root / "README.md").write_text("x\n")
    (root / ".gitignore").write_text(".claude/worktrees/\n")
    git(root, "init", "-q", "-b", "main"); git(root, "add", "-A"); git(root, "commit", "-qm", "init")
    def open_(name, stage, tier, dep):
        t = root / ".claude/worktrees" / name
        git(root, "worktree", "add", "-q", "-b", name, str(t), "main")
        f = t / ".sdlc/work" / name; f.mkdir(parents=True)
        i, s = name.split("-", 1)
        (f / "intent.md").write_text(f"---\nid: {i}\nslug: {s}\ntier: {tier}\nimpact:\nstage: {stage}\ncreated: 2026-12-07\nupdated: 2026-12-07\ndepends_on: {dep}\n---\n\n# {i} — {s}\n\n## Problem\n\nReal prose.\n")
        if tier == 2:
            (f / "spec.md").write_text("# spec\n\n## Requirements\n\nR1. It keeps drafts.\n")
        git(t, "add", "-A"); git(t, "commit", "-qm", "wip"); return t, f
    open_("288-open-one", "build", 1, "")
    tree, folder = open_("008-reopen-drafts", "design", 2, "[288]")
    def f(*a):
        p = subprocess.run(["uv", "run", "--quiet", "--script", script, *a], cwd=tree, capture_output=True, text=True)
        try: return p.returncode, json.loads(p.stdout)
        except ValueError: print(p.stdout, p.stderr); sys.exit(1)
    c, out = f("start", "008", "--for", "build")
    print("offered hold", c, out["hold"])
    c, h = f("hold", "008", "--on", "288", "--approves", out["hold"]["approves"], "--run", out["hold"]["run"])
    print("hold", c)
    rec = folder / "runs/held.md"
    before = rec.read_text(); print(before)
    c, out = f("start", "008", "--for", "build")
    print("start while waiting:", c, json.dumps(out["released"]))
    print("held.md unchanged:", rec.read_text() == before)
    git(root, "commit", "-q", "--allow-empty", "-m", "Close 288-open-one")
    c, out = f("start", "008", "--for", "build")
    print("start after 288 closed:", c, json.dumps(out["released"]))
    (root / ".sdlc").mkdir(); (root / ".sdlc/factory.toml").write_text("rounds = 2\n")
    git(root, "add", "-A"); git(root, "commit", "-qm", "fewer rounds")
    c, out = f("start", "008", "--for", "build")
    print("start after config changed:", c, json.dumps(out["released"]))
    print(rec.read_text())
    EOF
    python3 $S/e2e.py
Exit: 0
Output:
    offered hold 0 {'on': ['288'], 'answer': 'yes, build once 288 land', 'plain': 'hold until 288 land, then ask me', 'first': True, 'approves': 'build', 'run': 'fae1fc8d1bab6cbdce35b89d881789e1ab2896ca16ec8d475dfb93fac4f48c5f', 'typed': ['hold
    hold 0
    HELD: 288
    SINCE: 2026-12-17T13:40:06Z
    APPROVES: build
    RUN: fae1fc8d1bab6cbdce35b89d881789e1ab2896ca16ec8d475dfb93fac4f48c5f

    start while waiting: 0 {"approves": "build", "on": ["288"], "since": "2026-12-17T13:40:06Z", "starts": false, "why": ["still waits on 288"]}
    held.md unchanged: True
    start after 288 closed: 0 {"approves": "build", "on": ["288"], "since": "2026-12-17T13:40:06Z", "starts": true, "why": []}
    start after config changed: 0 {"approves": "build", "on": ["288"], "since": "2026-12-17T13:40:06Z", "starts": false, "why": ["the run the yes approved is not the run that would start now: the base branch's factory config or gate changed"],
    HELD: 288
    SINCE: 2026-12-17T13:40:06Z
    APPROVES: build
    RUN: fae1fc8d1bab6cbdce35b89d881789e1ab2896ca16ec8d475dfb93fac4f48c5f
    RELEASED: 2026-12-17T13:40:07Z

### Call 10

Command:
    grep -n "def _ledger_dir\|def board_state\|\"--json\"\|def state(\|def _state" scripts/sdlc.py scripts/board.py; grep -n "\"board\"" -A12 scripts/sdlc.py | head -50; grep -n "card_reading\|_entry(" scripts/board.py scripts/sdlc.py
Exit: 0
Output:
    8711-    return _load_board().cmd_board(root, args.port)
    8712-
    8713-
    8714-def first_paragraph(body: str, heading: str) -> str:
    8715-    """The first paragraph under `## <heading>`, on one line; "" when there is none."""
    8716-    lines: list[str] = []
    8717-    inside = False
    8718-    for line in body.splitlines():
    scripts/board.py:157:        _entry(root, home, f, trunk, issues, now, history, rebasing=f.name in rebasing)
    scripts/board.py:406:def _entry(
    scripts/board.py:473:        entry.update(sdlc.factory_records.card_reading(folder, problems, ledger))
    scripts/sdlc.py:646:        entry = _frontmatter_entry(text, name)
    scripts/sdlc.py:1324:def _frontmatter_entry(text: str, key: str) -> tuple[bool, list[str]] | None:
    scripts/sdlc.py:1358:    entry = _frontmatter_entry(text, key)
    scripts/sdlc.py:1740:        heading = _heading_entry(line)
    scripts/sdlc.py:1760:def _heading_entry(line: str) -> dict | None:
    scripts/sdlc.py:2355:def cli_next_entry(root: Path, home: Path, args) -> int:
    scripts/sdlc.py:5656:        if (heading := _heading_entry(line)) and ref_matches(idea, heading)
    scripts/sdlc.py:5673:        heading = _heading_entry(line.rstrip("\n"))
    scripts/sdlc.py:5731:            heading = _heading_entry(line)

### Call 11

Command:
    S=/tmp/sdlc-421-behaviour; cat > $S/board.py.run <<'EOF'
    import importlib.util, json, socket, subprocess, sys, tempfile, time, urllib.request
    from pathlib import Path
    here = Path.cwd()
    spec = importlib.util.spec_from_file_location("fx", here / "plugins/factory/scripts/factory.py")
    fx = importlib.util.module_from_spec(spec); sys.modules["fx"] = fx; spec.loader.exec_module(fx)
    root = Path(tempfile.mkdtemp(dir="/tmp/sdlc-421-behaviour")).resolve() / "host"
    root.mkdir()
    def git(d, *a):
        subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", *a], cwd=d, check=True, capture_output=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n")
    git(root, "init", "-q", "-b", "main"); git(root, "add", "-A"); git(root, "commit", "-qm", "init")
    name = "008-reopen-drafts"
    t = root / ".claude/worktrees" / name
    git(root, "worktree", "add", "-q", "-b", name, str(t), "main")
    f = t / ".sdlc/work" / name; (f / "reviews/round-1").mkdir(parents=True); (f / "build").mkdir()
    (f / "intent.md").write_text("---\nid: 008\nslug: reopen-drafts\ntier: 1\nimpact:\nstage: build\ncreated: 2026-12-07\nupdated: 2026-12-07\ndepends_on:\n---\n\n# 008 — x\n\n## Problem\n\nReal.\n")
    (f / "build/round-1.md").write_text("built\n")
    for r in ("code", "docs"):
        (f / f"reviews/round-1/{r}.md").write_text("VERDICT: PASS\n")
    git(t, "add", "-A"); git(t, "commit", "-qm", "wip")
    fx._note_unrun(t, f, f / "reviews/round-1/code.md", "1 of 1 commands refused for room")
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]
    p = subprocess.Popen(["uv", "run", "--quiet", "--script", str(here / "scripts/sdlc.py"), "board", "--port", str(port)], cwd=root, stdout=subprocess.DEVNULL)
    def show(label):
        for i in range(60):
            try:
                d = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/state.json", timeout=30)); break
            except OSError: time.sleep(1)
        else: raise SystemExit("no board")
        def walk(x):
            if isinstance(x, dict):
                if "rounds" in x and "problems" in x: print(label, json.dumps(x["rounds"]), x["problems"])
                else:
                    for v in x.values(): walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
        walk(d)
    try:
        show("vouched note:")
        (f / "runs/unrun").unlink(); time.sleep(4)
        show("deleted note:")
    finally:
        p.terminate(); p.wait()
    EOF
    uv run --group dev python $S/board.py.run
Exit: 0
Output:
    vouched note: [{"round": 1, "built": true, "reviews": {"code": {"verdict": "UNRUN", "changes": 0}, "docs": {"verdict": "PASS", "changes": 0}}, "verified": null}] []
    deleted note: [{"round": 1, "built": true, "reviews": {"code": {"verdict": "PASS", "changes": 0}, "docs": {"verdict": "PASS", "changes": 0}}, "verified": null}] ['runs/unrun was changed or removed after the script wrote it: restore the vers

### Call 12

Command:
    python3 /tmp/sdlc-421-behaviour/e2e.py
Exit: 0
Output:
    offered hold 0 {'on': ['288'], 'answer': 'yes, build once 288 land', 'plain': 'hold until 288 land, then ask me', 'first': True, 'approves': 'build', 'run': 'fae1fc8d1bab6cbdce35b89d881789e1ab2896ca16ec8d475dfb93fac4f48c5f', 'typed': ['hold
    hold 0
    HELD: 288
    SINCE: 2026-12-17T13:40:31Z
    APPROVES: build
    RUN: fae1fc8d1bab6cbdce35b89d881789e1ab2896ca16ec8d475dfb93fac4f48c5f

    start while waiting: 0 {"approves": "build", "on": ["288"], "since": "2026-12-17T13:40:31Z", "starts": false, "why": ["still waits on 288"]}
    held.md unchanged: True
    start after 288 closed: 0 {"approves": "build", "on": ["288"], "since": "2026-12-17T13:40:31Z", "starts": true, "why": []}
    start after config changed: 0 {"approves": "build", "on": ["288"], "since": "2026-12-17T13:40:31Z", "starts": false, "why": ["the run the yes approved is not the run that would start now: the base branch's factory config or gate changed"],
    HELD: 288
    SINCE: 2026-12-17T13:40:31Z
    APPROVES: build
    RUN: fae1fc8d1bab6cbdce35b89d881789e1ab2896ca16ec8d475dfb93fac4f48c5f
    RELEASED: 2026-12-17T13:40:31Z

### Call 13

Command:
    uv run --group dev python /tmp/sdlc-421-behaviour/board.py.run
Exit: 0
Output:
    vouched note: [{"round": 1, "built": true, "reviews": {"code": {"verdict": "UNRUN", "changes": 0}, "docs": {"verdict": "PASS", "changes": 0}}, "verified": null}] []
    deleted note: [{"round": 1, "built": true, "reviews": {"code": {"verdict": "PASS", "changes": 0}, "docs": {"verdict": "PASS", "changes": 0}}, "verified": null}] ['runs/unrun was changed or removed after the script wrote it: restore the vers

