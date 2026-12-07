# Evidence: reviews/round-4/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a689b761-4be9-42b7-be91-f91f45cef263
Task: review

### Call 1

Command:
    git log --oneline -8 && git status --short && ls .sdlc/work/303-held-build-continues .sdlc/work/303-held-build-continues/build .sdlc/work/303-held-build-continues/reviews/round-3
Exit: 0
Output:
    round-3.behaviour.evidence.md
    round-3.evidence.md
    round-3.files
    round-3.gate.md
    round-3.md
    round-3.restart.md
    round-4.evidence.md
    round-4.files
    round-4.gate.md
    round-4.md

    .sdlc/work/303-held-build-continues/reviews/round-3:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    ui.md
    ux.md
    verified.md

### Call 2

Command:
    cat .sdlc/work/303-held-build-continues/build/round-4.files; ls .sdlc/work/303-held-build-continues/checks.md; git diff AGENTS.md; cat .sdlc/work/303-held-build-continues/reviews/round-3/behaviour.md
Exit: 0
Output:
    - **Release while still waiting:** it was refused with `still waits on 001`.
    - **D5, base config changed after the yes:**
      - `hold --wait` named the reason and wrote nothing.
      - `start` added `RELEASED:` and reported it as `released.voided`.
      - After the config was reverted, `start` gave `released: null` and asked its ordinary question, so the old yes started nothing.
    - **D5 side effect, from reading the code:** running `/sdlc-factory:build NNN` while the hold is still waiting also uses up the yes, because that run asks a question. This follows the D5 answer, and the builder's report names it for ship.
    - **My setup slips:** two attempts to ship 001 in the scratch repo were refused, first for a missing `impact:` and then for an untracked file. Both came from my scratch setup, and the third attempt landed.
    - **Not run:**
      - I started no agent session, so the build skill's background wait and builder start are only read from `SKILL.md`. The spec's Verification section leaves that paid run to the person.
      - I ran no real train. The landing's report rests on its tests in `tests/test_land.py` and `tests/test_train.py`.
    - **`checks.md`:** the change has none, so there is nothing to predict.
    - **Whole suite:** `build/round-3.gate.md` reads PASS. I didn't rerun it.

    ## Evidence

    $ S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/a/host; cd $H/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" start 002 --for build > $S/start.json && python3 -I -c "
    $ S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; cd $S/a/host/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --release
    $ S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/a/host; cd $H/.claude/worktrees/001-open-one && uv run --quiet --script "$C" ship 001 --add src/one.py >/dev/null && git add -A && git com
    $ S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; bash $S/setup.sh $S/b && H=$S/b/host && cd $H/.claude/worktrees/002-reopen-drafts && RUN=$(uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import jso
    $ uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_modules.py tests/test_skills.py -k "held_question_approves or run_digest or run_field

### Call 3

Command:
    grep -n "def cmd_hold\b\|def waits_on\|def held_question\|def release_state\|def spend_hold\|SEEN\|def hold_wait\|def dep_states\|def overlaps\b" plugins/factory/scripts/factory.py; grep -n -A45 "def test_seen_names_only_what_the_train_absorbs\|def test_a_mixed_wait_releases" tests/test_factory.py
Exit: 0
Output:
    1245-
    1246-
    1247-BASE_FACTORY = """\
    1248-reviewers = ["code", "test"]
    1249-rounds = 2
    1250-mode = "acceptEdits"
    1251-
    1252-[light]
    1253-reviewers = ["code"]
    1254-rounds = 1
    1255-
    1256-[models]
    1257-builder = "sonnet"
    1258-
    1259-[ui]
    1260-serve = "npm run dev -- --port {port}"
    1261-shoot = "shoot {url} {out}"
    1262-paths = ["web/"]
    1263-"""
    1264-

### Call 4

Command:
    sed -n 2196,2320p plugins/factory/scripts/factory.py; sed -n 5576,5790p plugins/factory/scripts/factory.py; grep -n -B2 -A40 "^def _code_host\|^def _open(\|^def _close(\|^def _waits\|^EDIT_NAMED\|^EVIDENCE\|^SAME\b\|^SAME =" tests/test_factory.py | head -220
Exit: 0
Output:
    768-    same file touches nothing named."""
    769-    [wait] = _wait(tmp_path / "a", capsys, SAME, EDIT_NAMED)
    770-    assert wait["overlap"][0]["touched"] == ["named_fn"], wait
    771-    [wait] = _wait(tmp_path / "b", capsys, SAME, EDIT_OTHER)
    772-    assert wait["overlap"][0]["named"] == ["named_fn"], wait
    773-    assert wait["overlap"][0]["touched"] == [], wait
    774-
    775-
    776-def test_a_rewrap_is_layout_only(tmp_path, capsys) -> None:
    777-    """302 R5: the texts name a section the open change only rewraps: layout only, no hold."""
    778-    [wait] = _wait(tmp_path, capsys, NAMES_SECTION, REWRAP)
    779-    [measure] = wait["overlap"]
    780-    assert measure["layout_only"] is True and measure["touched"] == [], measure
    781-    assert measure["named"] == ["Writing a tracker"], measure
    782-    assert wait["hold"] is False, wait
    783-
    784-
    785-def test_a_hold_is_offered_only_for_the_same_code(tmp_path, capsys) -> None:
    786-    """302 R6: a file named only as a list entry (2026-12-07's `evidence.py`), a named file whose
    787-    named function the open change leaves alone (`run_state.py`) and a rewrap don't hold; the

### Call 5

Command:
    sed -n 1,56p tests/test_factory.py; grep -n -A20 "^INTENT = \|^SPEC = \|^def _host" tests/test_factory.py
Exit: 0
Output:
    45-    """A host on `main` holding the factory's script, two READMEs (one basename twice) and a
    46-    docs file, with worktrees ignored."""
    47-    root = tmp_path / "host"
    48-    for rel in (SCRIPT, "README.md", "docs/README.md", "docs/guide.md"):
    49-        _write(root / rel, "text\n")
    50-    _write(root / ".gitignore", ".claude/worktrees/\n")
    51-    _git(root, "init", "-q", "-b", "main")
    52-    _git(root, "add", "-A")
    53-    _git(root, "commit", "-q", "-m", "init")
    54-    return root
    55-
    56-
    57-def _open(
    58-    root: Path, name: str, stage: str = "build", tier: int = 1, depends: str = "",
    59-    problem: str = "Real prose.", edits: tuple[str, ...] = (),
    60-) -> Path:  # fmt: skip
    61-    """Change `name` in a worktree of its own, its intent committed on its branch, then `edits`
    62-    written uncommitted. Its checkout."""
    63-    tree = root / ".claude" / "worktrees" / name
    64-    _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")

### Call 6

Command:
    S=$(mktemp -d) && cat > $S/e2e.py <<'EOF'
    import json, subprocess, sys, pathlib
    S, W = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    F, C = W/"plugins/factory/scripts/factory.py", W/"scripts/sdlc.py"
    R = S/"host"
    def w(p, t): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t)
    def git(d, *a): subprocess.run(["git","-C",str(d),*a], check=True, capture_output=True)
    RS = "def named_fn(x):\n    return x + 1\n\n\ndef other_fn(y):\n    return y * 2\n"
    EV = "def heat():\n    return 1\n"
    w(R/"src/run_state.py", RS); w(R/"src/evidence.py", EV); w(R/".gitignore", ".claude/worktrees/\n")
    git(R,"init","-q","-b","main"); git(R,"add","-A"); git(R,"commit","-qm","init")
    def opened(name, stage="build", tier=1, problem="Real prose.", edit=None):
        t = R/".claude/worktrees"/name; git(R,"worktree","add","-q","-b",name,str(t),"main")
        i, slug = name.split("-",1)
        w(t/".sdlc/work"/name/"intent.md", f"---\nid: {i}\nslug: {slug}\ntier: {tier}\nimpact:\nstage: {stage}\ncreated: 2026-12-07\nupdated: 2026-12-07\ndepends_on: \n---\n\n# {i}\n\n## Problem\n\n{problem}\n")
        if tier == 2: w(t/".sdlc/work"/name/"spec.md", "# spec\n\n## Requirements\n\nR1. It keeps drafts.\n")
        git(t,"add","-A"); git(t,"commit","-qm","wip")
        if edit: w(t/edit[0], edit[1])
        return t
    same = ("src/run_state.py", RS.replace("x + 1","x + 2"))
    absorbed = ("src/evidence.py", EV.replace("return 1","return 2"))
    opened("288-open-one", edit=same); opened("289-open-two", edit=absorbed)
    T = opened("008-reopen-drafts","design",2,"It changes `src/run_state.py`'s `named_fn()`. Heat files: `src/evidence.py`.")
    def run(script, *a):
        p = subprocess.run(["uv","run","--quiet","--script",str(script),*a], cwd=T, capture_output=True, text=True)
        print("$", script.name, *a, "-> exit", p.returncode); return p.stdout + p.stderr
    def start(): return json.loads(run(F,"start","008","--for","build"))
    held = T/".sdlc/work/008-reopen-drafts/runs/held.md"
    o = start(); print(o["question"]); print(o["hold"])
    opened("291-open-four", edit=same)
    print(run(F,"hold","008","--on","288","--approves","build","--run",o["hold"]["run"])); print(held.read_text())
    print(run(C,"status"))
    git(R,"commit","-qm","Close 288-open-one","--allow-empty")
    print(run(F,"hold","008","--wait"))
    print(run(F,"hold","008","--release"))
    o = start(); print(o["released"]); print(held.read_text()); print(o["question"][:400])
    # mixed wait with no newcomer releases
    git(R,"commit","-qm","Close 291-open-four","--allow-empty")
    opened("292-open-five", edit=same)
    o = start(); print(o["hold"])
    print(run(F,"hold","008","--on",",".join(o["hold"]["on"]),"--approves","build","--run",o["hold"]["run"])); print(held.read_text())
    git(R,"commit","-qm","Close 292-open-five","--allow-empty")
    print(run(F,"hold","008","--wait"))
    o = start(); print("start released", o["released"], "hold", o["hold"] and o["hold"]["on"])
    print(run(F,"hold","008","--release")); print(held.read_text())
    print("after release", start()["released"])
    EOF
    python3 -I $S/e2e.py $S "$PWD"
Exit: 0
Output:
    $ factory.py hold 008 --release -> exit 0
    {
      "change": "008-reopen-drafts",
      "approves": "build",
      "on": [
        "288",
        "292"
      ],
      "released": "2026-12-07T22:05:45Z"
    }

    HELD: 288, 292
    SINCE: 2026-12-07T22:05:39Z
    APPROVES: build
    RUN: fae1fc8d1bab6cbdce35b89d881789e1ab2896ca16ec8d475dfb93fac4f48c5f
    SEEN: 289
    RELEASED: 2026-12-07T22:05:45Z

    $ factory.py start 008 --for build -> exit 0
    after release None

### Call 7

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_modules.py tests/test_skills.py -k "held_question_approves or run_digest or run_fields or approving_hold or hold_from_before or released_hold or release_is_spent or hold_wait or hold_refuses or mixed_wait or seen_names or past_where_it_stands or released_holds or holds_it_released or docs_name_the_approving or held_step_names or starts_a_released or waits_out_a_hold or held_record or stop_that_asks or land_skill_reports"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ....................................................................     [100%]
    68 passed in 36.39s

### Call 8

Command:
    S=$(mktemp -d) && cp <tmp>/tmp.PyfRDKS2sJ/e2e.py $S/e2e.py && python3 -I $S/e2e.py $S "$PWD"
Exit: 0
Output:
    $ factory.py hold 008 --release -> exit 0
    {
      "change": "008-reopen-drafts",
      "approves": "build",
      "on": [
        "288",
        "292"
      ],
      "released": "2026-12-07T22:06:43Z"
    }

    HELD: 288, 292
    SINCE: 2026-12-07T22:06:39Z
    APPROVES: build
    RUN: fae1fc8d1bab6cbdce35b89d881789e1ab2896ca16ec8d475dfb93fac4f48c5f
    SEEN: 289
    RELEASED: 2026-12-07T22:06:43Z

    $ factory.py start 008 --for build -> exit 0
    after release None

