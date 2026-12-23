# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cbd1bb37-9570-4c90-aea5-2111ac1a8a05
Task: review

### Call 1

Command:
    ls .sdlc/work/539-plain-numbered-requirements .sdlc/work/539-plain-numbered-requirements/reviews/* .sdlc/work/539-plain-numbered-requirements/build; git log --oneline | head -8; git status --short; echo $SDLC_CPUS
Exit: 0
Output:
    verified.md
    5620207e File 2026-12-23-15
    3458f14b File 2026-12-23-14
    3e73b7b4 Update 2026-12-23-9
    21eb7825 Close 537-review-a-teammates-pull-request
    a56b3822 The plugin's reviewers draft a review of a teammate's pull request, posted on the person's yes
    97a1f4c6 File 2026-12-23-13
    31cf1dac File 2026-12-23-12
    64f5e530 File 2026-12-23-11
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/answers.md
     M plugins/factory/skills/instruct/SKILL.md
     M tests/test_factory_loop.py
     M tests/test_skills.py
     M tests/test_supervisor.py
    ?? .sdlc/work/539-plain-numbered-requirements/
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/539-plain-numbered-requirements/.sdlc/work/539-plain-numbered-requirements && cat intent.md decisions.md build/round-2.gate.md build/round-2.files build/round-2.md; cat reviews/round-1/behaviour.md; ls checks.md spec.md 2>&1
Exit: 1
Output:
    ## Notes

    - **`checks.md`:** the change folder has none, and no `spec.md` (Tier 1), so there are no acceptance checks to assess.
    - **Gate:** `build/round-1.gate.md` records PASS (`./check.sh --round`, round scope, exit 0). I did not rerun it.
    - **Live ledger:** I didn't run `instruct --set --clear` against one. It is the person's write and is refused in an agent's session, and I did not work around that.
    - **First test run:** its `-k` filter also applied to `tests/test_supervisor.py`, so I ran the supervisor's clear and set tests separately.
    - **Diff against `main`:** `git diff main` also lists files this change didn't edit, so I reviewed the uncommitted changes with `git diff HEAD`.

    ## Evidence

    ```
    $ uv run --group dev pytest -q -n 1 tests/test_factory_loop.py -k "plain or keeps_a_plain or amend or rewrite or move" tests/test_supervisor.py
    $ uv run --group dev pytest -q -n 1 tests/test_supervisor.py -k "clear or set or flag"
    $ uv run --group dev pytest -q -n 1 tests/test_skills.py -k instruct
    $ uv run --group dev python <tmp>/tmp.qAipbxBs6N/hist.py
    $ uv run --group dev python $TMPDIR/edge539.py
    ```
    ls: checks.md: No such file or directory
    ls: spec.md: No such file or directory

### Call 3

Command:
    git diff plugins/factory/scripts/factory.py; git diff tests/test_factory_loop.py
Exit: 0
Output:
    +    assert [x["dropped"] for x in factory.requirement_items(out)] == [False, True, False]
    +
    +
    +@pytest.mark.portable
    +def test_verdicts_reads_past_a_change_on_a_plain_list(tmp_path, capsys) -> None:
    +    """539: `change R2 to:` on a plain-numbered spec names `rewrite`, which makes it, and the run
    +    goes on: no stop to edit spec.md by hand."""
    +    root = _amend_run(tmp_path, CHANGE_LINE, PLAIN_SPEC)
    +    out = _verdicts(root, capsys)
    +    want = {"decision": "D1", "requirement": "R2", "kind": "change", "words": CHANGE_WORDS}
    +    assert (out["next"], out["rewriting"]) == ("rewrite", want), out
    +    assert _rewrite(root, capsys)[0] == 0
    +    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    +    assert spec.read_bytes() == _plain(CHANGED_SPEC).encode("utf-8")
    +    assert _verdicts(root, capsys)["next"] == "review"
    +
    +
     @pytest.mark.portable
     def test_changing_an_added_requirement_never_adds_it_again(tmp_path, capsys) -> None:
         """517 R13: an item whose `(added by D<n>)` is followed by a change's mark still counts as

### Call 4

Command:
    mkdir -p "$TMPDIR/beh539" && cat > "$TMPDIR/beh539/edge.py" <<'EOF'
    import importlib.util, itertools, subprocess, sys, types
    from pathlib import Path

    root = Path.cwd()


    def load(name, path):
        spec = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(spec)
        sys.modules[name] = m
        spec.loader.exec_module(m)
        return m


    f = load("factory", root / "plugins/factory/scripts/factory.py")
    ids = lambda t: [x["id"] for x in f.requirement_items(t)]

    SPEC = "# S\n\n## Requirements\n\n1. Saving keeps one draft.\n2. The list reads well,\n   judged by eye.\n3. A draft can be reopened.\n\n## Verification\n\n- it works\n"

    words = ["R2 (the list) reads well on a phone.", "**R2 (list)** reads well.", "R1 (save) also keeps the date.",
             "R2) x.", "R2. x.", "**R2** x.", "**R2.** x.", "R2: **R3** x.", "R2", "R2.", "- R2. x", "1. R2. x", "~~R2.~~ x"]
    for w in words:
        c = f.rewrite_spec(SPEC, "R2", "change", w, "D1")
        a = f.amend_spec(SPEC, w, "D1")
        print(repr(w), ids(c), ids(a[0]), [l for l in c.splitlines() if l.startswith("2.")], [l for l in a[0].splitlines() if l.startswith("4.")])

    print("-- wrapped")
    for said in ["R1) does.", "R1 (saving) does.", "R1. does.", "R1: does.", "**R1** does."]:
        t = SPEC.replace("judged by eye.", "judged as\n   " + said)
        d = f.rewrite_spec(t, "R2", "drop", None, "D1")
        mv = f.move_spec(t, "R2", "D1")
        print(repr(said), ids(t), list(f.sdlc_path and []) if False else "", ids(d), ids(mv), f.requirement_items(t)[1]["text"])

    print("-- history: non-plain specs read the same as HEAD's reader")
    old_src = subprocess.run(["git", "show", "HEAD:plugins/factory/scripts/factory.py"], capture_output=True, text=True, check=True).stdout
    old_path = Path(sys.argv[1]) / "factory_head.py"
    ns = {}
    import ast
    tree = ast.parse(old_src)
    keep = []
    for n in tree.body:
        name = getattr(n, "name", None) or (n.targets[0].id if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) else None)
        if name in {"REQ_ITEM_RE", "ITEM_START_RE", "HEADING_LINE_RE", "MOVED", "requirement_items"}:
            keep.append(n)
    env = {"re": __import__("re"), "rewrite_marks": f.rewrite_marks}
    exec(compile(ast.Module(body=keep, type_ignores=[]), "head", "exec"), env)
    objs = subprocess.run(["git", "log", "--all", "--raw", "--no-abbrev", "--format=", "--", "*/spec.md"], capture_output=True, text=True, check=True).stdout.split("\n")
    blobs = {p[3] for p in (l.split() for l in objs if l.startswith(":")) if set(p[3]) != {"0"}}
    plain = same = 0
    diff = []
    for b in sorted(blobs):
        t = subprocess.run(["git", "cat-file", "blob", b], capture_output=True, text=True, encoding="utf-8").stdout
        new = f.requirement_items(t)
        old = env["requirement_items"](t)
        if new and new[0]["plain"]:
            plain += 1
            assert not old, b
        elif [{k: v for k, v in x.items() if k != "plain"} for x in new] == old:
            same += 1
        else:
            diff.append((b, [x["id"] for x in old], [x["id"] for x in new]))
    print("blobs", len(blobs), "plain", plain, "same", same, "differ", diff)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 5

Command:
    uv run --group dev python $TMPDIR/beh539/edge.py $TMPDIR/beh539
Exit: 1
Output:
    '**R2** x.' ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3', 'R4'] ['2. x. (changed by D1)'] ['4. x. (added by D1)']
    '**R2.** x.' ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3', 'R4'] ['2. x. (changed by D1)'] ['4. x. (added by D1)']
    'R2: **R3** x.' ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3', 'R4'] ['2. x. (changed by D1)'] ['4. x. (added by D1)']
    'R2' ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3', 'R4'] ['2. R2 (changed by D1)'] ['4. R2 (added by D1)']
    'R2.' ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3', 'R4'] ['2.  (changed by D1)'] ['4.  (added by D1)']
    '- R2. x' ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3', 'R4'] ['2. - R2. x (changed by D1)'] ['4. - R2. x (added by D1)']
    '1. R2. x' ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3', 'R4'] ['2. 1. R2. x (changed by D1)'] ['4. 1. R2. x (added by D1)']
    '~~R2.~~ x' ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3', 'R4'] ['2. ~~R2.~~ x (changed by D1)'] ['4. ~~R2.~~ x (added by D1)']
    -- wrapped
    'R1) does.' ['R1', 'R2', 'R3']  ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3'] The list reads well, judged as R1) does.
    'R1 (saving) does.' ['R1', 'R2', 'R3']  ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3'] The list reads well, judged as R1 (saving) does.
    'R1. does.' ['R1', 'R2', 'R3']  ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3'] The list reads well, judged as R1. does.
    'R1: does.' ['R1', 'R2', 'R3']  ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3'] The list reads well, judged as R1: does.
    '**R1** does.' ['R1', 'R2', 'R3']  ['R1', 'R2', 'R3'] ['R1', 'R2', 'R3'] The list reads well, judged as **R1** does.
    -- history: non-plain specs read the same as HEAD's reader
    Traceback (most recent call last):
      File "<tmp>//beh539/edge.py", line 57, in <module>
        assert not old, b
               ^^^^^^^
    AssertionError: 02418daf07b23cdd5f6a1bd81a92765ed8f99177

### Call 6

Command:
    git cat-file blob 02418daf07b23cdd5f6a1bd81a92765ed8f99177 | grep -nE '^## Requirements|R[0-9]+' | head -30; git cat-file blob 02418daf07b23cdd5f6a1bd81a92765ed8f99177 | sed -n '/^## Requirements/,/^## [^R]/p' | head -40
Exit: 0
Output:
       - Each record's `sha` is its `Close` commit's parent.
       - Each holds its `intent.md` at `stage: shipped`, with `metrics` parsed from its `Close` commit.
    10. **R10. Any other commit on the base branch is a move.** The train records the base branch tip it expects next: stacked commit 0 before the first close, then the last `Close` it wrote. A different tip before a close means the base moved.
    11. **R11. A stopped train leaves no branch holding another change's commit.** On any stop, every change not landed goes back to its pre-train commit. `test_a_stopped_train_puts_every_unlanded_change_back` checks this.
    12. **R12. Close refuses a branch that carries another change's commit.** `sdlc.py close` refuses, before writing anything, when any commit in `<trunk>..<branch>` adds or changes a path under another change's folder (`work_rel()`/`<other NN
    13. **R13. Close holds the lock from its merge to its `Close` commit.** `cmd_close()` holds `_main_lock()` from before its `merge --ff-only` until `_close_commit()` has committed. It lets go before `mark_issues`, the worktree's removal, the
    14. **R14. The lock is reentrant within a thread and inherited by a handoff.** `_close_commit()` takes no second OS lock inside close's hold, so it can't deadlock itself. Another thread, or another process, still waits. In this repo, close'
    15. **R15. The existing reread test still proves the reread.** `test_close_and_inbox_commit_keep_both_entries` (kept) files its idea before close takes the lock, no longer from inside `fix_trailers`, which would now run under the hold. It s
    16. **R16. The one question says what a train does.** `land_question()` says that the changes are:
        - stacked in this order on `<base>`;
        - gated once at the tip;
        - when the tip is red, bisected, with the change at fault left out (with why) and the rest landed;
        - resolved by one landing agent and reviewed again when they conflict;
        - brought up to date as often as `<base>` moves, up to `<moves>` times;
        - closed in order.

        `clear` and every signal stay as they are. `test_the_question_says_the_batch_is_stacked_and_gated_once` pins the wording.
    17. **R17. Each change records its part in its own commit.** `runs/land-train.md` holds `TRAIN: <k> of <n>`, `STACKED ON: <NNN-slug or base>`, the tip's gate (verdict, commit, and the change folder whose gate file holds it) and each bisecti
    18. **R18. Each change keeps its own landing track on the board.** `runs/land-step.md` gains a `TRAIN: <k> of <n>` line and the steps `stack` and `eject`. The board places `stack` at the rebase position, shows `eject` as a stop with its rea
    19. **R19. A train survives a rerun.** Its state (order, pre-train and stacked commits, the expected tip, gates, ejections, moves) lives in `sdlc-factory-train.json` in the git common dir, never in a tree. A rerun of `/sdlc-factory:land` re

### Call 7

Command:
    cat > "$TMPDIR/beh539/hist.py" <<'EOF'
    import ast, importlib.util, re, subprocess, sys
    from pathlib import Path

    s = importlib.util.spec_from_file_location("factory", Path.cwd() / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(s)
    sys.modules["factory"] = f
    s.loader.exec_module(f)
    run = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8", check=True).stdout
    tree = ast.parse(run("show", "HEAD:plugins/factory/scripts/factory.py"))
    names = {"REQ_ITEM_RE", "ITEM_START_RE", "HEADING_LINE_RE", "MOVED", "requirement_items"}
    keep = [n for n in tree.body if (getattr(n, "name", None) in names) or (
        isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in names)]
    env = {"re": re, "rewrite_marks": f.rewrite_marks}
    exec(compile(ast.Module(body=keep, type_ignores=[]), "head", "exec"), env)
    raw = run("log", "--all", "--raw", "--no-abbrev", "--format=", "--", "*/spec.md").split("\n")
    blobs = sorted({p[3] for p in (x.split() for x in raw if x.startswith(":")) if set(p[3]) != {"0"}})
    differ = []
    for b in blobs:
        t = run("cat-file", "blob", b)
        old = env["requirement_items"](t)
        new = [{k: v for k, v in x.items() if k != "plain"} for x in f.requirement_items(t)]
        if old and old != new:
            differ.append((b[:10], len(old), len(new)))
    print(len(blobs), "spec.md versions;", len(differ), "with R<n> items now read differently:", differ[:8])
    demo = "## Requirements\n\n1. **R1. Saving keeps one draft.** One only.\n2. **R2. The list reads well.** On a phone.\n"
    for name, text in (("HEAD", env["requirement_items"](demo)), ("build", f.requirement_items(demo))):
        print(name, [(x["id"], x["prefix"], x["text"]) for x in text])
    print("change:", f.rewrite_spec(demo, "R2", "change", "R2. Reads well at 375px.", "D1"))
    print("add:", f.amend_spec(demo, "Drafts keep their date.", "D1"))
    EOF
    uv run --group dev python $TMPDIR/beh539/hist.py
Exit: 0
Output:
    299 spec.md versions; 72 with R<n> items now read differently: [('02418daf07', 19, 19), ('0e315bcefe', 26, 26), ('103ca27d9e', 12, 14), ('144e3b7447', 15, 15), ('14870a7fdb', 13, 13), ('1682b49537', 15, 15), ('1b2c136e65', 8, 8), ('1b462d2d
    HEAD [('R1', '1. **R1.', 'Saving keeps one draft.** One only.'), ('R2', '2. **R2.', 'The list reads well.** On a phone.')]
    build [('R1', '1.', '**R1. Saving keeps one draft.** One only.'), ('R2', '2.', '**R2. The list reads well.** On a phone.')]
    change: ## Requirements

    1. **R1. Saving keeps one draft.** One only.
    2. Reads well at 375px. (changed by D1)

    add: ('## Requirements\n\n1. **R1. Saving keeps one draft.** One only.\n2. **R2. The list reads well.** On a phone.\n3. Drafts keep their date. (added by D1)\n', 'R3')

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_loop.py -k "plain or wrapped or amend or rewrite or move"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 77%]
    .....................                                                    [100%]
    93 passed in 21.08s

