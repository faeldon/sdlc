# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a77e3c17-ec3b-46a2-888d-e99e8f423022
Task: review

### Call 1

Command:
    ls -R .sdlc/work/519-patch-round-lifecycle && git log --oneline -5 && git status --short | head; echo "$SDLC_CPUS"
Exit: 0
Output:
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    59484b03 File 2026-12-22-7
    353608c3 Close 518-ready-wait-has-a-cause
    e9b09bf6 A ready change's wait before its landing starts gets a timed cause of its own
    9ecec81d Close 516-cards-say-whats-happening
    fab31461 The board's cards say what is really happening: a patch round in progress, and a deploy handed to the person
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_board.py
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/519-patch-round-lifecycle/.sdlc/work/519-patch-round-lifecycle && cat intent.md spec.md checks.md
Exit: 0
Output:
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The docs name a running patch round

    The four docs say what the landing and `status` now do with a running round, that a kept line
    waits for a done one, and where the lifecycle is declared: only an edit taking the words out could
    fail it.

    ```sh
    flat() { tr -s '[:space:]' ' ' < "$1"; }
    flat plugins/factory/README.md | grep -qF 'patch round <k> is running: wait for it' &&
    flat plugins/factory/README.md | grep -qF 'never clear until a done patch round names them' &&
    flat plugins/factory/README.md | grep -qF 'signal, on a change a train put back too' &&
    flat plugins/factory/skills/land/SKILL.md | grep -qF 'or a running patch round' &&
    flat plugins/factory/skills/land/SKILL.md | grep -qF 'until a done patch round names it' &&
    flat docs/REFERENCE.md | grep -qF '→ the factory is patching it, in patch round <k>: wait for it' &&
    flat docs/CONTRIBUTING.md | grep -qF '`PATCH_LIFECYCLE` in `scripts/run_records.py` declares them once' &&
    flat docs/CONTRIBUTING.md | grep -qF 'tests/test_patch_lifecycle.py'
    ```

### Call 3

Command:
    cat .sdlc/work/519-patch-round-lifecycle/build/round-1.gate.md .sdlc/work/519-patch-round-lifecycle/build/round-1.md; git diff --stat; git status --short
Exit: 0
Output:
     scripts/run_records.py                 |  19 +++++
     scripts/sdlc.py                        |  27 ++++++-
     tests/test_board.py                    |  32 ++++++++
     tests/test_land.py                     | 140 +++++++++++++++++++++++++++++++--
     tests/test_patch_round.py              |  75 ++++++++++++++++++
     12 files changed, 392 insertions(+), 67 deletions(-)
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_land.py
     M tests/test_patch_round.py
    ?? .sdlc/work/519-patch-round-lifecycle/
    ?? tests/test_patch_lifecycle.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/519-patch-round-lifecycle && git diff plugins scripts docs
Exit: 0
Output:
    +    landing hasn't stopped (a stopped one says so on its `needs you:` line). While a patch round
    +    runs on a put-back one, the wait for it in place of both (`patching_step()`, 519)."""
    +    if wait := patching_step(rec | {"stage": rec.get("kind")}):
    +        return f"    {rec['id']}  {rec['slug']:<28} → {wait}"
         mark = "  (dropped)" if rec.get("kind") == "dropped" else ""
         if not mark and rec.get("behind") and not rec.get("needs"):
             mark = f"  (behind {a.get('trunk')} by {rec['behind']}: rebase and ship again)"
    @@ -14487,6 +14506,12 @@ def cli_status(root: Path, home: Path, args) -> int:
             rec["column"] = column(reading | {"needs": rec["needs"], "mode": None})
             # A shipped change a stopped train put back lands again through the factory (487).
             rec["put_back"] = rec["kind"] == "shipped" and put_back(home, rec["branch"], a["trunk"])
    +        # And whether a patch round runs on it (519), read as the board reads it: with no records
    +        # ledger, none.
    +        where = _ledger_dir(home) if rec["put_back"] else None
    +        rec["patch"] = where and run_records.patch_reading(
    +            folder, where / run_records.RECORDS_LEDGER
    +        )
         # What each open change waits on to land (291), by the one rule the board reads too, and
         # whether a hold recorded it.
         alive = _alive(a, a["ready"])

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/519-patch-round-lifecycle && cat tests/test_patch_lifecycle.py; git diff tests; cat .sdlc/work/519-patch-round-lifecycle/notes.md
Exit: 0
Output:
    }


    def _at(where: Path, state: str | None) -> tuple[Path, Path]:
        """Change 008 at `stage: test`, READY, with an answer its build doesn't follow and a gate that
        passes, its patch round in `state`: its root and its folder."""
        assert state in RECORDS, f"give {state!r} its records in RECORDS"
        root = _change(where, 2, "test")
        _gate_config(root, "true")
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text("DECISION: READY\n\nIt does.\n", encoding="utf-8")
        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [x] D1 (code round 1, default): Page at 50? → decided: 100\n",
            encoding="utf-8",
        )
        (folder / "runs").mkdir()
        (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
        tree = factory.worktree_tree(root)
    ...
    </persisted-output>

### Call 6

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_patch_round.py
Exit: 0
Output:
    ............................                                             [100%]
    28 passed in 16.79s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_land.py -k "kept or patch or unbuilt or unreviewed"
Exit: 0
Output:
    .............                                                            [100%]
    13 passed, 300 deselected in 37.18s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_board.py -k "put_back or patching"
Exit: 0
Output:
    ....ss.......s...s.s.....sss..s.......sssssssss..s..........             [100%]
    41 passed, 19 skipped, 644 deselected in 4.67s

### Call 9

Command:
    grep -n "def test_a_running_patch_round_is_a_wait\|def test_auto_never_lands\|def test_a_put_back_changes\|def _put_back\|def _patched\|def _round" -A45 tests/test_land.py tests/test_board.py
Exit: 0
Output:
    tests/test_board.py-7451-            assert line() == lands, end
    tests/test_board.py-7452-            assert _cards(repo)["033-draft-back"]["next"] == "/sdlc-factory:land 033", end
    tests/test_board.py-7453-    assert line("067").startswith("/sdlc:close 067"), "never put back"
    tests/test_board.py-7454-
    tests/test_board.py-7455-
    tests/test_board.py-7456-def _cells(row) -> tuple[str, list[str]]:
    tests/test_board.py-7457-    """A round row's label and each step cell's text, in order."""
    tests/test_board.py-7458-    spans = [n for n in row["kids"] if isinstance(n, dict) and n.get("tag") == "span"]
    tests/test_board.py-7459-    return _text(spans[0]), [_text(s) for s in spans[1:]]
    tests/test_board.py-7460-
    tests/test_board.py-7461-
    tests/test_board.py-7462-@needs_node
    tests/test_board.py-7463-def test_a_patch_row_says_each_step() -> None:
    tests/test_board.py-7464-    """516 R13: a patch round's row is `P<k>` and four cells, build, gate, review and its end,
    tests/test_board.py-7465-    each its state in words: `reviews <n>`, or `no review` for a done round with none; the end
    tests/test_board.py-7466-    `done`, `stopped` with its why as the title, or nothing yet while it runs; the card's
    tests/test_board.py-7467-    `patching` reading marks its live step on the running round's row alone."""
    tests/test_board.py-7468-    done = _patch_row(1, True, "PASS", "done", ["code", "docs"])
    tests/test_board.py-7469-    quiet = _patch_row(2, True, "PASS", "done")
    tests/test_board.py-7470-    stopped = _patch_row(3, True, "FAIL", "stopped", why="the gate was red three times")

### Call 10

Command:
    S=$(mktemp -d /tmp/bc519.XXXXXX); echo $S
    cat > $S/e2e.py <<'EOF'
    import sys, subprocess, contextlib, io, json, pathlib
    W = pathlib.Path("<path-to-clone>/.claude/worktrees/519-patch-round-lifecycle")
    sys.path[:0] = [str(W / "tests")]
    import test_land as t
    from factory_helpers import _git
    factory = t.factory
    S = pathlib.Path(sys.argv[1])
    (S / "repo").mkdir()
    root = t._repo(S / "repo")
    tree = t._ready(root, "patching", "patching's one")
    folder = t._folder(tree)
    F = str(W / "plugins/factory/scripts/factory.py")
    C = str(W / "scripts/sdlc.py")

    def cli(script, *args):
        p = subprocess.run(["uv", "run", "--quiet", "--script", script, *args], cwd=root,
                           capture_output=True, encoding="utf-8", errors="replace")
        print(f"--- {pathlib.Path(script).name} {' '.join(args)} -> exit {p.returncode}")
        return p.stdout + p.stderr

    def check(label):
        print("=====", label)
        out = json.loads(cli(F, "land-check"))
        print("clear", out.get("clear"), "excluded", out.get("excluded"))
        for e in out["batch"]:
            print(e["change"], e["signals"], e["signal_kinds"])
        st = cli(C, "status")
        print("\n".join(l for l in st.splitlines() if "001" in l or l.startswith("■") or "patch" in l))
        return out

    def rec(k, part, text):
        p = factory.patch_path(folder, k, part)
        p.parent.mkdir(exist_ok=True)
        factory._vouch(tree, folder, p, text)
        p.write_text(text, encoding="utf-8", newline="\n")

    def ask(k):
        rec(k, "ask", f"DIRECTION: R1\nBASE-TREE: {factory.worktree_tree(tree)}\n")

    check("at test, no round")
    ask(1)
    out = check("at test, round 1 running")
    print(out["question"])
    rec(1, "stop", "STOP\nWHY: red\n")
    check("at test, round 1 stopped")
    (folder / "build" / "patch-1.stop.md").exists()
    # land the change, then patch the landed commit (as a train that put it back leaves it)
    ask(2)
    (tree / "patched.txt").write_text("x\n", encoding="utf-8", newline="\n")
    factory.patch_round._record_patch_end(tree, folder, {"round": 2, "next": "done", "review": {"due": False}})
    with contextlib.redirect_stdout(io.StringIO()) as buf:
        class A: pass
        import argparse
        from factory_helpers import _run
        class Cap:
            def readouterr(self):
                v = buf.getvalue(); buf.truncate(0); buf.seek(0)
                return argparse.Namespace(out=v, err="")
        res = _run(Cap(), factory.landing.cmd_land, tree, "001", "person")
    print("land", res[0], res[1].get("state"), res[1].get("refusals"))
    check("landed")
    ask(3)
    check("put back, round 3 running")
    (tree / "patched.txt").write_text("y\n", encoding="utf-8", newline="\n")
    factory.patch_round._record_patch_end(tree, folder, {"round": 3, "next": "done", "review": {"due": False}})
    check("put back, round 3 done unreviewed")
    EOF
    uv run --group dev python $S/e2e.py $S
Exit: 0
Output:
    ■ Designing: 0
    ■ Building: 0
    ■ Ready: 0
    ■ Landing: 1
        001  patching                     → the factory is patching it, in patch round 3: wait for it, or /sdlc-factory:build 001 if its session ended
    ■ Problems: 0
    ■ Needs you: 0
    ===== put back, round 3 done unreviewed
    --- factory.py land-check -> exit 0
    clear False excluded []
    001-patching ['changed since its last review: patched.txt'] ['unreviewed']
    --- sdlc.py status -> exit 0
    ■ Planned: 0
    ■ Designing: 0
    ■ Building: 0
    ■ Ready: 0
    ■ Landing: 1
        001  patching                     → /sdlc-factory:land 001
    ■ Problems: 0
    ■ Needs you: 0

### Call 11

Command:
    grep -nF -e 'patch round <k> is running: wait for it' -e 'never clear until a done patch round' -e 'signal, on a change a train put back too' -e 'on a change a train put back' plugins/factory/README.md; grep -nF -e 'running patch round' -e 'done patch round names' plugins/factory/skills/land/SKILL.md; grep -n 'patch' skills/status/SKILL.md; wc -c plugins/factory/skills/land/SKILL.md; grep -n 'def patch_unamended' -A25 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    552:def patch_unamended(root: Path, folder: Path) -> list[int]:
    553-    """The done patch rounds (`done_patches()`) of change `folder` whose paths no vouched
    554-    `build/patch-<k>.amended` says are in its landing commit yet (R18), oldest first: at `stage:
    555-    test`, those its first landing commit takes in (480), and on a change a train put back, those
    556-    `_amend_patch()` amends into the commit it kept."""
    557-    return sorted(
    558-        k
    559-        for k in factory.done_patches(root, folder)
    560-        if not factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
    561-    )
    562-
    563-
    564-def patch_amended(root: Path, folder: Path) -> list[int]:
    565-    """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
    566-    are in its landing commit, oldest first: the rounds `land_message()` names (480)."""
    567-    return sorted(
    568-        k
    569-        for k in factory.done_patches(root, folder)
    570-        if factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
    571-    )

### Call 12

Command:
    mkdir /tmp/bc519.ul3XOH/again
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    uv run --group dev python /tmp/bc519.ul3XOH/e2e.py /tmp/bc519.ul3XOH/again
Exit: 0
Output:
    ■ Designing: 0
    ■ Building: 0
    ■ Ready: 0
    ■ Landing: 1
        001  patching                     → the factory is patching it, in patch round 3: wait for it, or /sdlc-factory:build 001 if its session ended
    ■ Problems: 0
    ■ Needs you: 0
    ===== put back, round 3 done unreviewed
    --- factory.py land-check -> exit 0
    clear False excluded []
    001-patching ['changed since its last review: patched.txt'] ['unreviewed']
    --- sdlc.py status -> exit 0
    ■ Planned: 0
    ■ Designing: 0
    ■ Building: 0
    ■ Ready: 0
    ■ Landing: 1
        001  patching                     → /sdlc-factory:land 001
    ■ Problems: 0
    ■ Needs you: 0

