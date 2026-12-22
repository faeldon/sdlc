# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 01865240-b3bc-4140-b010-a341bb304915
Task: build

### Call 1

Command:
    cd .sdlc/work/520-autopilot-ranking-file-safe && ls -R . && cat *.md; cd ../../..; git status --short; git log --oneline -3
Exit: 0
Output:
      all of them, few enough that the bounds always fit.

    ## Approach

    In `preview()`, when the ranking is needed or `--seeds` names any, call `factory._reports(main)`
    before returning, so the folder and its `.gitignore` exist before the skill writes the ranking.
    Narrow `test_autopilot_preview_writes_nothing` to "writes nothing but `.sdlc/reports/.gitignore`,
    and only when a ranking is needed", and add a test that a preview with no ranking needed writes
    nothing at all, and one that `git status --porcelain` is empty after a ranking file is written in a
    bare repo. Move the `RANK_HEAD` block in `shown` after the budgets and guards line and before the
    first-candidates part, cap it with a `- … <k> more in .sdlc/reports/autopilot-ranking.md` line, and
    test that with 30 ranked seeds every `Bounds:` and budget line is within the first 40 lines of
    `shown`. Update AGENTS.md's *Writes before a WAIT* line on the ranking and the README's *Autopilot*
    where they say the preview writes nothing.

    Nits taken in: 2026-12-22-2.
    ?? .sdlc/work/520-autopilot-ranking-file-safe/
    59484b03 File 2026-12-22-7
    353608c3 Close 518-ready-wait-has-a-cause
    e9b09bf6 A ready change's wait before its landing starts gets a timed cause of its own

### Call 2

Command:
    git grep -n -i "ranking_file\|autopilot-ranking\|read_ranking\|begin_ranking" -- . ':!.sdlc/work'
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:411:    """`RANKING_FILE`'s lines (513 R5), each `{"seed", "place", "priority", "by", "why"}` in its
    plugins/factory/scripts/autopilot.py:418:    path = main / RANKING_FILE
    plugins/factory/scripts/autopilot.py:475:    lines, problems, sha = read_ranking(main, found)
    plugins/factory/scripts/autopilot.py:476:    return {"path": RANKING_FILE.as_posix(), "needed": bool(unranked(found)), "hash": sha,
    plugins/factory/scripts/autopilot.py:498:def begin_ranking(
    plugins/factory/scripts/autopilot.py:508:    lines, problems, now = read_ranking(main, found)
    plugins/factory/scripts/autopilot.py:509:    path = RANKING_FILE.as_posix()
    plugins/factory/scripts/autopilot.py:2230:        ranked, unfixed = begin_ranking(main, bounds, fixed, ranking)
    plugins/factory/scripts/autopilot.py:2250:            (main / RANKING_FILE).unlink(missing_ok=True)
    plugins/factory/skills/autopilot/SKILL.md:125:Write it with `Write` to `ranking.path` in the main checkout, `.sdlc/reports/autopilot-ranking.md`,
    tests/test_autopilot.py:657:    path = root / ap.RANKING_FILE
    tests/test_autopilot.py:693:    lines, problems, sha = ap.read_ranking(tmp_path, found)
    tests/test_autopilot.py:696:    assert ap.RANKING_FILE == factory.run_records.REPORTS / "autopilot-ranking.md"
    tests/test_autopilot.py:698:    assert ap.read_ranking(tmp_path, found) == ([], [], None), "no ranking line"
    tests/test_autopilot.py:700:    assert ap.read_ranking(tmp_path, found) == ([], [], None), "written empty"
    tests/test_autopilot.py:702:    assert ap.read_ranking(tmp_path, found) == ([], [], None), "no file"
    tests/test_autopilot.py:746:    _, problems, sha = ap.read_ranking(tmp_path, [{"id": "2026-11-21-1"}, {"id": "2026-11-21-3"}])
    tests/test_autopilot.py:847:        "path": ".sdlc/reports/autopilot-ranking.md",
    tests/test_autopilot.py:882:    assert any(".sdlc/reports/autopilot-ranking.md" in w and "2026-11-21-3" in w
    tests/test_autopilot.py:3476:    assert f"`{ap.RANKING_FILE.as_posix()}`" in step1, "the path the script reads"

### Call 3

Command:
    cd plugins/factory/scripts; sed -n 1,40p autopilot.py; echo -----; sed -n 385,545p autopilot.py; echo -----; sed -n 2040,2290p autopilot.py; grep -n "_reports(" *.py; grep -n -A25 "def _reports" *.py
Exit: 0
Output:
    factory.py-11653-        ignore.write_text("*\n", encoding="utf-8", newline="\n")
    factory.py-11654-    return reports
    factory.py-11655-
    factory.py-11656-
    factory.py-11657-# ---------------------------------------------------------------- a seed built in one answer (261)
    factory.py-11658-#
    factory.py-11659-# `/sdlc-factory:build <seed id> …` opens and builds one register seed, or a group of them as one
    factory.py-11660-# change (285), behind one question. Before the yes, everything is a private draft in the folder
    factory.py-11661-# of the group's first id, its lead, under `.sdlc/reports/`, which ignores itself: `seed` writes
    factory.py-11662-# `entry.md` (every entry, in order: the group's one record), the supervisor its draft `intent.md`
    factory.py-11663-# (and `decisions.md` for a revision's words), `agent <lead> --task spec` the scaffold `spec.md`
    factory.py-11664-# and the spec-writer's run records under `runs/`, and `start <lead> --for build` the hashes of
    factory.py-11665-# what it showed, `shown`. No branch, worktree, issue, commit or number exists, and no host
    factory.py-11666-# command runs, until `open-seed`, after the yes, runs `sdlc.py new` and the setup command the
    factory.py-11667-# question named, and moves what was shown into the change it made, then removes the folder.
    factory.py-11668-
    factory.py-11669-SEED_SHOWN = "shown"
    factory.py-11670-# Written by `open-seed` just before it runs the setup command, so a rerun never runs it twice.
    factory.py-11671-SEED_SETUP = "setup"
    factory.py-11672-# What `open-seed` moves from the seed folder into the change's, as they are: the spec-writer's

### Call 4

Command:
    sed -n 560,910p tests/test_autopilot.py; grep -n "writes_nothing\|\"shown\"\|'shown'\|def bare\|preview(" tests/test_autopilot.py
Exit: 0
Output:
    271:             "shown": ["the copy — reads flat"]}  # fmt: skip
    338:    monkeypatch.setattr(L, "land_blocks", lambda batch: ["shown"])
    776:def test_autopilot_preview_writes_nothing(tmp_path, capsys, fake_sdlc, no_env) -> None:
    787:    shown = out["shown"]
    812:    assert "theme:drafts" in out["shown"].split("Bounds:")[0], "an alternative"
    832:def _ranked_preview(root: Path, capsys) -> tuple[int, dict]:
    844:    code, out = _ranked_preview(root, capsys)
    854:    shown = out["shown"].splitlines()
    869:    assert "First candidates toward the goal, in rank order:" in out["shown"]
    870:    assert RANK_HEAD not in out["shown"] and RANK_CLAUSE not in out["question"]
    880:    code, out = _ranked_preview(root, capsys)
    885:    code, out = _ranked_preview(root, capsys)
    889:    assert _ranked_preview(root, capsys)[1]["question"], "a valid ranking: the question"
    1010:    code, shown = _ranked_preview(root, capsys)
    3054:    shown = out["shown"]
    3452:    """R13: the question Step 2 quotes is `preview()`'s, its values as `<…>` marks, and Steps 1
    3667:    budgets = out["shown"].split("Budgets")[1].split("First candidates")[0]
    3671:    budgets = out["shown"].split("Budgets")[1].split("First candidates")[0]
    3877:    assert "shown" in factory.landing.SIGNAL_KINDS
    3878:    signals = [("shown", "notes to see at landing: 1")]

### Call 5

Command:
    sed -n 1470,1530p plugins/factory/README.md; echo ------; sed -n 85,185p plugins/factory/skills/autopilot/SKILL.md; echo -----; sed -n 125,155p AGENTS.md; cat templates/plan.md; git grep -n -i "preview.*writes\? nothing\|writes nothing.*preview" -- '*.md' '*.py' ':!.sdlc/work' ':!CHANGELOG.md'
Exit: 0
Output:
    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    plugins/factory/scripts/autopilot.py:4:WAIT and writes nothing; `--begin`, which fixes the run's bounds, the ranking the preview showed
    plugins/factory/scripts/autopilot.py:2107:    question and what its preview shows. Writes nothing. A `goal_arg` the doc doesn't hold open
    plugins/factory/skills/autopilot/SKILL.md:106:backtick or a `"` in it stays literal. `--preview` writes nothing. A `--goal` id the direction doc doesn't hold open is

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe; git grep -n -i "\-\-preview" -- '*.md' '*.py' ':!.sdlc/work' ':!CHANGELOG.md' ':!.sdlc/retros' | grep -i -v "preflight" | cut -c1-260; git grep -n -i "40 lines\|first candidates\|ranking" -- docs plugins/factory/README.md plugins/factory/scripts/factory.py README.md | cut -c1-240; sed -n 3445,3500p tests/test_autopilot.py; sed -n 995,1030p tests/test_autopilot.py; grep -n -A45 "^def _change\b\|^def _on_main\|^ITEMS\|^def fake_sdlc\|^def status_items" tests/test_autopilot.py; git check-ignore -v .sdlc/reports/x
Exit: 1
Output:
    581-
    582-def test_candidates_are_the_ready_group_within_bounds() -> None:
    583-    """R10: the ready group's seeds in rank order, within the seeds or themes asked for: never the
    584-    decide group, a nit line with no seed, nor a seed the run already took."""
    585-    every = ap.bounds_of(None, None, 5, 1, None)
    586-    assert [i["id"] for i in ap.candidates(ITEMS, every)] == ["2026-11-21-1", "2026-11-21-2"]
    587-    themed = ap.bounds_of(None, ["drafts"], 5, 1, None)
    588-    assert [i["id"] for i in ap.candidates(ITEMS, themed)] == ["2026-11-21-1"]
    589-    named = ap.bounds_of(["2026-11-21-2", "2026-11-21-3"], None, 5, 1, None)
    590-    assert [i["id"] for i in ap.candidates(ITEMS, named)] == ["2026-11-21-2", "2026-11-21-3"], (
    591-        "513 R1: a decide seed the bounds name"
    592-    )
    593-    state = {"seeds": {"2026-11-21-1": {"change": "009-x"}}}
    594-    assert [i["id"] for i in ap.candidates(ITEMS, every, state)] == ["2026-11-21-2"]
    595-
    596-
    597-def test_an_unnamed_unranked_seed_stays_out() -> None:
    598-    """513 R1: a `decide` seed is a candidate only when `--seeds` names it: never with no
    599-    `--seeds`, nor with one that names other seeds."""
    600-    for seeds in (None, ["2026-11-21-1", "2026-11-21-2"]):

### Call 7

Command:
    cat > .sdlc/work/520-autopilot-ranking-file-safe/plan.md <<'EOF'
    ---
    id: 520
    slug: autopilot-ranking-file-safe
    kind: plan
    created: 2026-12-22
    updated: 2026-12-22
    ---

    # 520 — Autopilot's ranking file is ignored before it is written, and its ranking never pushes the bounds out of the dialog · plan

    > Tier 1: the intent's Approach is the spec. A plan because it touches the script, its tests and
    > three docs.

    ## Files to change

    - `plugins/factory/scripts/autopilot.py`: `preview()` calls the existing `factory._reports(main)`
      when `ranking["needed"]` or `bounds["seeds"]`, after a refused goal has returned; the ranking
      block of `shown` moves below the guards and `own_line()`, and is capped by a new
      `ranking_block()` at `RANKING_SHOWN` lines. Module docstring and the comments on `RANKING_FILE`.
    - `tests/test_autopilot.py`: the two pins, and the new tests.
    - `plugins/factory/skills/autopilot/SKILL.md`, `plugins/factory/README.md` (*Autopilot*),
      `AGENTS.md` (*Writes before a WAIT*): what the preview writes, and what `shown` holds.

    The cap is 20 seeds. Without the ranking `shown` is at most 15 lines (up to three alternatives),
    so with the head, 20 seeds and the "more" line it is 37: the whole text fits the dialog's 40.

    ## Work order

    1. The ignored folder: tests red, the `_reports()` call, green, docs.
    2. The bounds first and the cap: tests red, the move and `ranking_block()`, green, docs.

    ## Tests

    - Ignored before it is written: `test_the_ranking_file_is_ignored_before_it_is_written`.
    - The preview's only write, and only for a ranking: `test_autopilot_preview_writes_nothing`
      (no ranking needed) and `test_a_preview_for_a_ranking_writes_only_the_ignore_file`.
    - Bounds before the ranking, capped: `test_the_preview_shows_the_ranking`,
      `test_a_long_ranking_never_hides_the_bounds`, which also pins that the hash, the `lines`, the
      question and what `--begin` fixes hold all 30.

    ## Rollback

    `git revert` undoes it all. A `.sdlc/reports/.gitignore` a preview left in a host is ignored by
    itself and is the one any factory step writes; it can stay.
    EOF
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('''    branch's limits, the first candidates, that every call is autopilot's) and writes nothing."""
    ''','''    branch's limits, the first candidates, that every call is autopilot's) and writes nothing
        while no ranking is needed and `--seeds` names none (520)."""
    ''')
    r('''    assert _tree_state(root) == before, "nothing written with a ranking either"
    ''','''    assert _tree_state(root) == before, "nothing written with a ranking either"


    @pytest.mark.parametrize("seeds", [["2026-11-21-1", "2026-11-21-3"], ["2026-11-21-1"]])
    def test_a_preview_for_a_ranking_writes_only_the_ignore_file(
        tmp_path, capsys, fake_sdlc, no_env, seeds
    ) -> None:
        """520: a preview that needs a ranking, or names `--seeds`, writes `.sdlc/reports/.gitignore`
        and nothing else, never the ranking; a refused goal writes nothing."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)
        before = _tree_state(root)
        code, out = _run(capsys, ap.cmd_autopilot, root, "preview", seeds, None, 20.0, 6.0, None, "M9")
        assert code == 1 and out["refusals"], out
        assert _tree_state(root) == before, "nothing written by a refusal"
        code, out = _run(capsys, ap.cmd_autopilot, root, "preview", seeds, None, 20.0, 6.0, None,
                         "Keep drafts")  # fmt: skip
        assert code == 0 and out["ranking"]["needed"] is (len(seeds) == 2), out
        ignore = root / ".sdlc" / "reports" / ".gitignore"
        assert _tree_state(root) == {**before, ignore.as_posix(): b"*\\n"}


    def test_the_ranking_file_is_ignored_before_it_is_written(
        tmp_path, capsys, fake_sdlc, no_env
    ) -> None:
        """520: where no factory step has run, the preview leaves the ignored folder, so the ranking
        the skill writes next never shows in the main checkout's `git status`."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "--allow-empty", "-m", "clean")
        assert not (root / ".sdlc" / "reports").exists()
        code, out = _ranked_preview(root, capsys)
        assert code == 0 and out["ranking"]["needed"], out
        _ranking(root, RANKING_TEXT)
        status = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=all"],
            cwd=root, capture_output=True, text=True, encoding="utf-8", check=True,
        )  # fmt: skip
        assert status.stdout == "", status.stdout
    ''')
    r('''    its block right after the goal and its alternatives, in place of the first candidates."""
    ''','''    its block right after the bounds, budgets and guards, in place of the first candidates."""
    ''')
    r('''    at = next(n for n, ln in enumerate(shown) if ln.startswith("- another goal is"))
        assert shown[at + 1 : at + 4] == [''','''    at = next(n for n, ln in enumerate(shown) if ln.startswith("- another goal is"))
        assert shown[at + 1] == "Bounds:", "520: the bounds come before the ranking"
        at = shown.index(ap.own_line(root))
        assert shown[at + 1 : at + 4] == [''')
    r('''    assert shown[at + 4] == "Bounds:", "nothing between the ranking and the bounds"
    ''','''    assert shown[at + 4].startswith("Every call autopilot makes"), "the ranking whole, no cap line"
    ''')
    r('''def test_the_preview_asks_nothing_without_a_needed_ranking(
    ''','''def test_a_long_ranking_never_hides_the_bounds(tmp_path, capsys, fake_sdlc, no_env) -> None:
        """520: with 30 ranked seeds every bounds, budget and guard line is within the dialog's first
        40 lines, the block shows 20 and names the file holding the rest; the hash, the `lines`, the
        question and what `--begin` fixes are still the whole ranking's."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)
        ids = [f"2026-11-22-{n}" for n in range(1, 31)]
        items = [{**ITEMS[2], "id": i} for i in ids]
        status = {"next_up": {"items": items}}

        def sdlc(args, cwd):
            data = DOCS if args[0] == "config" else status
            return 0, data, json.dumps(data)

        factory._sdlc = sdlc  # `fake_sdlc`'s monkeypatch puts the real one back
        lines = [f"{n}. {i} — normal — judged — why {n}" for n, i in enumerate(ids, 1)]
        path = _ranking(root, "\\n".join(lines) + "\\n")

        def previewed(seeds: list[str]) -> dict:
            code, out = _run(capsys, ap.cmd_autopilot, root, "preview", seeds, None, 20.0, 6.0, None,
                             "Keep drafts")  # fmt: skip
            assert code == 0 and out["question"], out
            return out

        out = previewed(ids)
        shown = out["shown"].splitlines()
        for said in ("Bounds:", "- seeds: ", "- dollar cap: ", "Budgets ", "- review debt limit ",
                     "- change risk limit ", "- guards: ", ap.own_line(root)):  # fmt: skip
            at = next(n for n, ln in enumerate(shown) if ln.startswith(said))
            assert at < min(40, shown.index(RANK_HEAD)), (said, at)
        at = shown.index(RANK_HEAD)
        assert shown[at + 20].startswith(f"20. {ids[19]} "), shown[at + 20]
        assert shown[at + 21] == "- … 10 more in .sdlc/reports/autopilot-ranking.md"
        assert len(shown) <= 40, "the whole text fits the dialog"
        assert out["ranking"]["hash"] == hashlib.sha256(path.read_bytes()).hexdigest()
        assert [r["seed"] for r in out["ranking"]["lines"]] == ids
        assert RANK_CLAUSE in out["question"]
        code, begun = _run(capsys, ap.cmd_autopilot, root, "begin", ids, None, 20.0, 6.0, None,
                           "Keep drafts", out["ranking"]["hash"])  # fmt: skip
        assert code == 0 and [r["seed"] for r in begun["ranking"]] == ids, begun
        _ranking(root, "\\n".join(lines[:20]) + "\\n")
        assert "- … " not in previewed(ids[:20])["shown"], "20 seeds are shown whole"


    def test_the_preview_asks_nothing_without_a_needed_ranking(
    ''')
    s=s.replace('''def test_a_long_ranking_never_hides_the_bounds(tmp_path, capsys, fake_sdlc, no_env) -> None:''','''def test_a_long_ranking_never_hides_the_bounds(
        tmp_path, capsys, fake_sdlc, no_env, monkeypatch
    ) -> None:''').replace('''    factory._sdlc = sdlc  # `fake_sdlc`'s monkeypatch puts the real one back
    ''','''    monkeypatch.setattr(factory, "_sdlc", sdlc)
    ''')
    open(p,'w').write(s)
    EOF
    grep -n "^import" tests/test_autopilot.py
    uv run --group dev pytest -q tests/test_autopilot.py -k "preview or ranking" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    (eval):1: no such file or directory: .sdlc/work/520-autopilot-ranking-file-safe/plan.md
    Traceback (most recent call last):
      File "<stdin>", line 2, in <module>
    FileNotFoundError: [Errno 2] No such file or directory: 'tests/test_autopilot.py'
    ugrep: warning: tests/test_autopilot.py: No such file or directory

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe && python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('''    branch's limits, the first candidates, that every call is autopilot's) and writes nothing."""
    ''','''    branch's limits, the first candidates, that every call is autopilot's) and writes nothing
        while no ranking is needed and `--seeds` names none (520)."""
    ''')
    r('''    assert _tree_state(root) == before, "nothing written with a ranking either"
    ''','''    assert _tree_state(root) == before, "nothing written with a ranking either"


    @pytest.mark.parametrize("seeds", [["2026-11-21-1", "2026-11-21-3"], ["2026-11-21-1"]])
    def test_a_preview_for_a_ranking_writes_only_the_ignore_file(
        tmp_path, capsys, fake_sdlc, no_env, seeds
    ) -> None:
        """520: a preview that needs a ranking, or names `--seeds`, writes `.sdlc/reports/.gitignore`
        and nothing else, never the ranking; a refused goal writes nothing."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)
        before = _tree_state(root)
        code, out = _run(capsys, ap.cmd_autopilot, root, "preview", seeds, None, 20.0, 6.0, None, "M9")
        assert code == 1 and out["refusals"], out
        assert _tree_state(root) == before, "nothing written by a refusal"
        code, out = _run(capsys, ap.cmd_autopilot, root, "preview", seeds, None, 20.0, 6.0, None,
                         "Keep drafts")  # fmt: skip
        assert code == 0 and out["ranking"]["needed"] is (len(seeds) == 2), out
        ignore = root / ".sdlc" / "reports" / ".gitignore"
        assert _tree_state(root) == {**before, ignore.as_posix(): b"*\\n"}


    def test_the_ranking_file_is_ignored_before_it_is_written(
        tmp_path, capsys, fake_sdlc, no_env
    ) -> None:
        """520: where no factory step has run, the preview leaves the ignored folder, so the ranking
        the skill writes next never shows in the main checkout's `git status`."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "--allow-empty", "-m", "clean")
        assert not (root / ".sdlc" / "reports").exists()
        code, out = _ranked_preview(root, capsys)
        assert code == 0 and out["ranking"]["needed"], out
        _ranking(root, RANKING_TEXT)
        status = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=all"],
            cwd=root, capture_output=True, text=True, encoding="utf-8", check=True,
        )  # fmt: skip
        assert status.stdout == "", status.stdout
    ''')
    r('''    its block right after the goal and its alternatives, in place of the first candidates."""
    ''','''    its block right after the bounds, budgets and guards, in place of the first candidates."""
    ''')
    r('''    assert shown[at + 1 : at + 4] == [
            RANK_HEAD,''','''    assert shown[at + 1] == "Bounds:", "520: the bounds come before the ranking"
        at = shown.index(ap.own_line(root))
        assert shown[at + 1 : at + 4] == [
            RANK_HEAD,''')
    r('''    assert shown[at + 4] == "Bounds:", "nothing between the ranking and the bounds"
    ''','''    assert shown[at + 4].startswith("Every call autopilot makes"), "the ranking whole, no cap line"
    ''')
    r('''def test_the_preview_asks_nothing_without_a_needed_ranking(
    ''','''def test_a_long_ranking_never_hides_the_bounds(
        tmp_path, capsys, fake_sdlc, no_env, monkeypatch
    ) -> None:
        """520: with 30 ranked seeds every bounds, budget and guard line is within the dialog's first
        40 lines, the block shows 20 and names the file holding the rest; the hash, the `lines`, the
        question and what `--begin` fixes are still the whole ranking's."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)
        ids = [f"2026-11-22-{n}" for n in range(1, 31)]
        status = {"next_up": {"items": [{**ITEMS[2], "id": i} for i in ids]}}

        def sdlc(args, cwd):
            data = DOCS if args[0] == "config" else status
            return 0, data, json.dumps(data)

        monkeypatch.setattr(factory, "_sdlc", sdlc)
        lines = [f"{n}. {i} — normal — judged — why {n}" for n, i in enumerate(ids, 1)]
        path = _ranking(root, "\\n".join(lines) + "\\n")

        def previewed(seeds: list[str]) -> dict:
            code, out = _run(capsys, ap.cmd_autopilot, root, "preview", seeds, None, 20.0, 6.0, None,
                             "Keep drafts")  # fmt: skip
            assert code == 0 and out["question"], out
            return out

        out = previewed(ids)
        shown = out["shown"].splitlines()
        head = shown.index(RANK_HEAD)
        for said in ("Bounds:", "- seeds: ", "- dollar cap: ", "Budgets ", "- review debt limit ",
                     "- change risk limit ", "- guards: ", ap.own_line(root)):  # fmt: skip
            at = next(n for n, ln in enumerate(shown) if ln.startswith(said))
            assert at < min(40, head), (said, at, head)
        assert shown[head + 20].startswith(f"20. {ids[19]} "), shown[head + 20]
        assert shown[head + 21] == "- … 10 more in .sdlc/reports/autopilot-ranking.md"
        assert len(shown) <= 40, "the whole text fits the dialog"
        assert out["ranking"]["hash"] == hashlib.sha256(path.read_bytes()).hexdigest()
        assert [r["seed"] for r in out["ranking"]["lines"]] == ids
        assert RANK_CLAUSE in out["question"]
        code, begun = _run(capsys, ap.cmd_autopilot, root, "begin", ids, None, 20.0, 6.0, None,
                           "Keep drafts", out["ranking"]["hash"])  # fmt: skip
        assert code == 0 and [r["seed"] for r in begun["ranking"]] == ids, begun
        _ranking(root, "\\n".join(lines[:20]) + "\\n")
        assert "- … " not in previewed(ids[:20])["shown"], "20 seeds are shown whole"


    def test_the_preview_asks_nothing_without_a_needed_ranking(
    ''')
    open(p,'w').write(s)
    EOF
    grep -n "^import" tests/test_autopilot.py
    uv run --group dev pytest -q tests/test_autopilot.py -k "preview or ranking" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E         Use -v to get more diff
    E       AssertionError: ?? .sdlc/reports/autopilot-ranking.md
    E
    E       assert '?? .sdlc/rep...-ranking.md\n' == ''
    E
    E         + ?? .sdlc/reports/autopilot-ranking.md
    E       AssertionError: 520: the bounds come before the ranking
    E       assert 'Ranking (pro...he register):' == 'Bounds:'
    E
    E         - Bounds:
    E         + Ranking (proposed by the supervisor, yours to change before the yes; the run's own, never written to the register):
    E           AssertionError: ('Bounds:', 35, 4)
    E           assert 35 < 4
    E            +  where 4 = min(40, 4)
    FAILED tests/test_autopilot.py::test_a_preview_for_a_ranking_writes_only_the_ignore_file[seeds0]
    FAILED tests/test_autopilot.py::test_a_preview_for_a_ranking_writes_only_the_ignore_file[seeds1]
    FAILED tests/test_autopilot.py::test_the_ranking_file_is_ignored_before_it_is_written
    FAILED tests/test_autopilot.py::test_the_preview_shows_the_ranking - Assertio...
    FAILED tests/test_autopilot.py::test_a_long_ranking_never_hides_the_bounds - ...
    5 failed, 36 passed, 141 deselected in 4.00s

### Call 10

Command:
    python3 - <<'EOF'
    def edit(p, pairs):
        s=open(p).read()
        for a,b in pairs:
            assert s.count(a)==1,(p,a)
            s=s.replace(a,b)
        open(p,'w').write(s)
    edit('plugins/factory/scripts/autopilot.py',[
    ('''WAIT and writes nothing; `--begin`, which''','''WAIT and writes nothing but the ignored `.sdlc/reports/` a ranking goes in (520); `--begin`, which'''),
    ('''# The supervisor's draft of the run's order, in the main checkout's `.sdlc/reports/`, which
    # ignores itself: written''','''# The supervisor's draft of the run's order, in the main checkout's `.sdlc/reports/`, which
    # ignores itself (`preview()` makes it so before the file is written, 520): written'''),
    ('''RANK_CLAUSE = ", in''','''# The seeds the block shows, the rest a line naming the file: `shown` then fits the dialog's 40
    # lines, whatever the ranking's length (520).
    RANKING_SHOWN = 20
    RANK_CLAUSE = ", in'''),
    ('''            f"{r['why']}" for r in lines]  # fmt: skip
    ''','''            f"{r['why']}" for r in lines]  # fmt: skip


    def ranking_block(ranking: dict) -> list[str]:
        """`shown`'s block of the ranking, its first `RANKING_SHOWN` seeds and how many more its file
        holds (520); empty with no ranking. A view alone: the hash and `lines` stay the whole's."""
        lines = ranking_lines(ranking["lines"])
        if not lines:
            return []
        more = len(lines) - RANKING_SHOWN
        return [RANK_HEAD, *lines[:RANKING_SHOWN],
                *([f"- … {more} more in {ranking['path']}"] if more > 0 else [])]  # fmt: skip
    '''),
    ('''question and what its preview shows. Writes nothing. A `goal_arg` the doc doesn't hold open
        is under `refusals`;''','''question and what its preview shows, the bounds before any ranking. Writes nothing but, when a
        ranking is needed or `--seeds` names any, `.sdlc/reports/` and its `.gitignore`, so the ranking
        the skill writes next is ignored (520). A `goal_arg` the doc doesn't hold open is under
        `refusals`;'''),
    ('''    ranking = preview_ranking(main, found)
    ''','''    ranking = preview_ranking(main, found)
        if ranking["needed"] or bounds["seeds"]:
            factory._reports(main)
    '''),
    ('''        *([RANK_HEAD, *ranking_lines(ranking["lines"])] if ranking["lines"] else []),
    ''',''),
    ('''        own_line(main),
            *([] if ranking["lines"] else [''','''        own_line(main),
            *(ranking_block(ranking) or ['''),
    ])
    edit('plugins/factory/skills/autopilot/SKILL.md',[
    ('`--preview` writes nothing. A `--goal` id','''`--preview` writes nothing but,
    when a ranking is needed or `--seeds` names any, `.sdlc/reports/` with the `.gitignore` that keeps
    the ranking out of git. A `--goal` id'''),
    ('''`shown`, what its yes approves, which opens
    with the goal and the alternatives.''','''`shown`, what its yes approves, which opens
    with the goal and the alternatives, then the bounds, the budgets and the guards, then the ranking:
    its first 20 seeds, and how many more the file holds.'''),
    ('ignored by the `.gitignore` any factory step leaves there,','ignored by the `.gitignore` that `--preview` left there,'),
    ])
    edit('plugins/factory/README.md',[
    ('''(ignored by the
    `.gitignore` any factory step leaves there, and the run's own:''','''(ignored by the
    `.gitignore` `--preview` leaves there when a ranking is needed or `--seeds` names any, the one
    thing it writes, and the run's own:'''),
    ('''and `shown`, asks nothing while''','''and `shown`, which gives the bounds, budgets and guards first, then the ranking's first 20 seeds
    and how many more the file holds; it asks nothing while'''),
    ])
    edit('AGENTS.md',[
    ('''question: ignored by the `.gitignore` any factory step leaves in `.sdlc/reports/`, it decides
    ''','''question: ignored by the `.gitignore` in `.sdlc/reports/`, which `--preview` makes sure of when a
    ranking is needed or `--seeds` names any, the one thing it writes (`preview()`, 520), it decides
    '''),
    ])
    EOF
    sed -n 395,415p plugins/factory/scripts/autopilot.py
    git diff plugins/factory/skills plugins/factory/README.md AGENTS.md
    uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py; uv run --group dev ruff format --check .
    uv run --group dev pytest -q tests/test_autopilot.py -k "preview or ranking" 2>&1 | tail -5
    grep -n "20 seeds\|40 lines" -r plugins/factory/README.md | head
Exit: 0
Output:
      |                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    5 | …nd removed, 513) and the base branch's
    6 | …ever in a tree; `--run`, the loop,
      |

    E501 Line too long (156 > 100)
       --> plugins/factory/scripts/autopilot.py:393:101
        |
    392 | …out's `.sdlc/reports/`, which
    393 | …ritten, 520): written by the skill's session before the WAIT, shown in `shown`, fixed into the
        |                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    394 | …moved. A literal, since `factory`
    395 | …_several_shapes` pins it to
        |

    Found 2 errors.
    438 files already formatted
    .........................................                                [100%]
    41 passed, 141 deselected in 3.72s
    plugins/factory/README.md:1504:and `shown`, which gives the bounds, budgets and guards first, then the ranking's first 20 seeds

### Call 11

Command:
    python3 - <<'EOF'
    def edit(p, pairs):
        s=open(p).read()
        for a,b in pairs:
            assert s.count(a)==1,(p,a)
            s=s.replace(a,b)
        open(p,'w').write(s)
    edit('plugins/factory/scripts/autopilot.py',[
    ('''WAIT and writes nothing but the ignored `.sdlc/reports/` a ranking goes in (520); `--begin`, which fixes the run's bounds, the ranking the preview showed
    (`RANKING_FILE`,''','''WAIT and writes nothing but the ignored `.sdlc/reports/` a ranking goes in (520); `--begin`, which
    fixes the run's bounds, the ranking the preview showed (`RANKING_FILE`,'''),
    ('''# ignores itself (`preview()` makes it so before the file is written, 520): written by the skill's session before the WAIT, shown in `shown`, fixed into the
    # state by''','''# ignores itself (`preview()` makes it so before the file is written, 520): written by the skill's
    # session before the WAIT, shown in `shown`, fixed into the state by'''),
    ])
    edit('plugins/factory/skills/autopilot/SKILL.md',[
    ('''`--preview` writes nothing but,
    when a ranking is needed or `--seeds` names any, `.sdlc/reports/` with the `.gitignore` that keeps
    the ranking out of git. A `--goal` id the direction doc doesn't hold open is
    refused:''','''`--preview` writes nothing but, when
    a ranking is needed or `--seeds` names any, `.sdlc/reports/` with the `.gitignore` that keeps the
    ranking out of git. A `--goal` id the direction doc doesn't hold open is refused:'''),
    ('''A `goal` of null (no goal to propose; `question` is null too)
    means''','''A `goal` of null (no goal
    to propose; `question` is null too) means'''),
    ('''ignored by the `.gitignore` that `--preview` left there, one line per candidate in the shape `<n>.''','''ignored by the `.gitignore` that `--preview` left there, one line per candidate in the shape
    `<n>.'''),
    ])
    edit('plugins/factory/README.md',[
    ('''thing it writes, and the run's own: never written to the register, so
    a seed the run leaves unbuilt stays as unranked as it was). `--preview` reads it into `ranking`
    and `shown`, which gives the bounds, budgets and guards first, then the ranking's first 20 seeds
    and how many more the file holds; it asks nothing while a needed ranking is missing or has a problem, and offers
    `change''','''thing it writes, and the run's own: never written to the register, so a seed the run leaves
    unbuilt stays as unranked as it was). `--preview` reads it into `ranking` and `shown`, which gives
    the bounds, budgets and guards first, then the ranking's first 20 seeds and how many more the file
    holds; it asks nothing while a needed ranking is missing or has a problem, and offers `change'''),
    ])
    EOF
    sed -n 1,12p plugins/factory/scripts/autopilot.py; sed -n 388,398p plugins/factory/scripts/autopilot.py
    sed -n 1500,1512p plugins/factory/README.md
    grep -n 'ranking"\]"\?\|needed"\] or bounds\|ranking_block(ranking) or\|more = len' plugins/factory/scripts/autopilot.py
    git grep -n -i "any factory step leaves\|the skill's session drafts and writes\|preview. writes nothing" -- '*.md' '*.py' ':!.sdlc/work'
Exit: 0
Output:
    <why>`, and writes it to `.sdlc/reports/autopilot-ranking.md` in the main checkout (ignored by the
    `.gitignore` `--preview` leaves there when a ranking is needed or `--seeds` names any, the one
    thing it writes, and the run's own: never written to the register, so a seed the run leaves
    unbuilt stays as unranked as it was). `--preview` reads it into `ranking` and `shown`, which gives
    the bounds, budgets and guards first, then the ranking's first 20 seeds and how many more the file
    holds; it asks nothing while a needed ranking is missing or has a problem, and offers `change the ranking`, which approves nothing; `--begin --ranking <hash>` fixes the ranking the
    preview showed into the run's state, refusing one that changed since, and removes the file. The
    run builds in that order, and its summary lists the ranking it ran under. A priority only informs
    the order and the planner: nothing branches on `low`. A seed whose `Issue:` line names a public
    issue only when `--seeds` names it, since its text is an outsider's and nobody reads it before it
    is built. Such a seed is opened with the
    `closes:` line `/sdlc:intent` writes, so its landing carries the `issue` signal and the issue is
    closed; one whose `Issue:` line can't be read is held before any agent runs.
    550:    more = len(lines) - RANKING_SHOWN
    2009:    lines += ranking_lines(data["ranking"]) or ["- none: the candidates kept the register's order"]
    2139:    if ranking["needed"] or bounds["seeds"]:
    2178:        *(ranking_block(ranking) or [
    2264:            state["ranking"] = ranked
    AGENTS.md:144:in the main checkout (`RANKING_FILE`), which the skill's session drafts and writes before the
    plugins/factory/skills/autopilot/SKILL.md:106:backtick or a `"` in it stays literal. `--preview` writes nothing but, when

### Call 12

Command:
    python3 - <<'EOF'
    def edit(p, pairs):
        s=open(p).read()
        for a,b in pairs:
            assert s.count(a)==1,(p,a)
            s=s.replace(a,b)
        open(p,'w').write(s)
    edit('plugins/factory/scripts/autopilot.py',[
    ('''fixes the run's bounds, the ranking the preview showed (`RANKING_FILE`, the supervisor's draft, taken by its hash and removed, 513) and the base branch's
    `[autopilot]` in''','''fixes the run's bounds, the ranking the preview showed (`RANKING_FILE`, the supervisor's draft,
    taken by its hash and removed, 513) and the base branch's `[autopilot]` in'''),
    ('''fixed into the state by `--begin` by the hash the person was shown, then removed. A literal, since `factory`
    # is''','''fixed into the state by `--begin` by the
    # hash the person was shown, then removed. A literal, since `factory` is'''),
    ])
    edit('plugins/factory/README.md',[
    ('''and offers `change the ranking`, which approves nothing; `--begin --ranking <hash>` fixes the ranking the
    preview showed into the run's state, refusing one that changed since, and removes the file. The
    run builds''','''and offers `change
    the ranking`, which approves nothing; `--begin --ranking <hash>` fixes the ranking the preview
    showed into the run's state, refusing one that changed since, and removes the file. The run builds'''),
    ])
    EOF
    sed -n 1504,1512p plugins/factory/README.md; sed -n 3,8p plugins/factory/scripts/autopilot.py; sed -n 390,398p plugins/factory/scripts/autopilot.py
    uv run --group dev ruff check . ; uv run --group dev ruff format --check .
Exit: 0
Output:
    6 | …[autopilot]` in `AUTOPILOT_STATE`, in the git common dir, never in a tree; `--run`, the loop,
      |                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    7 | …rites `AUTOPILOT_CANCEL`, read between
    8 | … in `[review] sensitive` beside
      |

    E501 Line too long (157 > 100)
       --> plugins/factory/scripts/autopilot.py:395:101
        |
    393 | …itten, 520): written by the skill's
    394 | …te by `--begin` by the
    395 | …ctory` is unbound while this file loads; `test_the_ranking_reads_in_several_shapes` pins it to
        |                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    396 | …
    397 | …d"
        |

    Found 2 errors.
    438 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/autopilot.py. Call Read before editing.]

### Call 13

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "ignore or writes_nothing" 2>&1 | grep -E "^E  +Assert|^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: assert {'/private/va...rafts\n', ...} == {'/private/va...rafts\n', ...}
    E       AssertionError: assert {'/private/va...rafts\n', ...} == {'/private/va...rafts\n', ...}
    E       AssertionError: ?? .sdlc/reports/autopilot-ranking.md
    FAILED tests/test_autopilot.py::test_a_preview_for_a_ranking_writes_only_the_ignore_file[seeds0]
    FAILED tests/test_autopilot.py::test_a_preview_for_a_ranking_writes_only_the_ignore_file[seeds1]
    FAILED tests/test_autopilot.py::test_the_ranking_file_is_ignored_before_it_is_written
    3 failed, 1 passed, 178 deselected in 0.94s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "ignore or writes_nothing" 2>&1 | grep -E "^E  +Assert|^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: nothing written anywhere
    FAILED tests/test_autopilot.py::test_autopilot_preview_writes_nothing - Asser...
    1 failed, 3 passed, 178 deselected in 0.71s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "long_ranking or shows_the_ranking" 2>&1 | grep -E "^E  +Assert|^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: assert '21. 2026-11-...visor: why 21' == '- … 10 more ...ot-ranking.md'
    FAILED tests/test_autopilot.py::test_a_long_ranking_never_hides_the_bounds - ...
    1 failed, 1 passed, 180 deselected in 0.41s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "long_ranking or shows_the_ranking" 2>&1 | grep -E "^E  +Assert|^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: 520: the bounds come before the ranking
    E           AssertionError: ('Bounds:', 26, 4)
    FAILED tests/test_autopilot.py::test_the_preview_shows_the_ranking - Assertio...
    FAILED tests/test_autopilot.py::test_a_long_ranking_never_hides_the_bounds - ...
    2 failed, 180 deselected in 0.43s

### Call 17

Command:
    python3 - <<'EOF'
    import textwrap
    def refill(p, start, end, prefix=''):
        s=open(p).read()
        assert s.count(start)==1,start
        i=s.index(start); j=s.index(end,i)+len(end)
        t=' '.join(l.removeprefix(prefix) for l in s[i:j].split('\n'))
        t=textwrap.fill(t,100,initial_indent='',subsequent_indent=prefix,break_long_words=False,break_on_hyphens=False)
        open(p,'w').write(s[:i]+t+s[j:])
    a='plugins/factory/scripts/autopilot.py'
    refill(a,"What lives here is `factory.py autopilot`","beside\n`landing.py`.")
    refill(a,"# The supervisor's draft of the run's order","`run_records.REPORTS`.",'# ')
    refill('plugins/factory/README.md',"**What it takes.** The register's","before any agent runs.")
    EOF
    git diff plugins/factory/scripts plugins/factory/README.md
    uv run --group dev ruff check .; uv run --group dev ruff format --check .
Exit: 2
Output:
    invalid-syntax: missing closing quote in string literal
       --> plugins/factory/scripts/autopilot.py:392:64
        |
    392 | The supervisor's draft of the run's order, in the main checkout's `.sdlc/reports/`, which ignores
        |                                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    393 | # itself (`preview()` makes it so before the file is written, 520): written by the skill's session
    394 | # before the WAIT, shown in `shown`, fixed into the state by `--begin` by the hash the person was
        |

    Found 8 errors.
    invalid-syntax: Simple statements must be separated by newlines or semicolons
       --> plugins/factory/scripts/autopilot.py:392:5
        |
    392 | The supervisor's draft of the run's order, in the main checkout's `.sdlc/reports/`, which ignores
        |     ^^^^^^^^^^
    393 | # itself (`preview()` makes it so before the file is written, 520): written by the skill's session
    394 | # before the WAIT, shown in `shown`, fixed into the state by `--begin` by the hash the person was
        |

    437 files already formatted

### Call 18

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r("\nThe supervisor's draft of the run's order, in the main checkout's `.sdlc/reports/`, which ignores\n# itself","\n# The supervisor's draft of the run's order, in the main checkout's `.sdlc/reports/`, which\n# ignores itself")
    c='''# The seeds the block shows, the rest a line naming the file: `shown` then fits the dialog's 40
    # lines, whatever the ranking's length (520).
    RANKING_SHOWN = 20
    '''
    r(c,'')
    k='''RANK_CLAUSE = ", in the order of the ranking shown (the run's own, never written to the register)"
    '''
    r(k,k+c)
    open(p,'w').write(s)
    EOF
    git diff plugins/factory/scripts; git status --short
Exit: 0
Output:
             "- another goal is a new --preview with --goal <it>, and this question asked again",
    -        *([RANK_HEAD, *ranking_lines(ranking["lines"])] if ranking["lines"] else []),
             "Bounds:",
             f"- seeds: {', '.join(bounds['seeds']) or 'any'}; themes: "
             f"{', '.join(bounds['themes']) or 'any'}",
    @@ -2158,7 +2175,7 @@ def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:
             f"- guards: {', '.join(cfg['guards']) or 'none'}; a batch waits {cfg['wait']} minutes "
             f"for a nearly ready change; land.batch {land['batch']}",
             own_line(main),
    -        *([] if ranking["lines"] else [
    +        *(ranking_block(ranking) or [
                 "First candidates toward the goal, in rank order:",
                 *[f"- {i['id']} {i.get('title')} ({i.get('label')})" for i in found[:10]],
                 *(["- none within the bounds"] if not found else []),
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/skills/autopilot/SKILL.md
     M tests/test_autopilot.py
    ?? .sdlc/work/520-autopilot-ranking-file-safe/

### Call 19

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (106 > 100)
       --> plugins/factory/scripts/autopilot.py:393:101
        |
    392 | # The supervisor's draft of the run's order, in the main checkout's `.sdlc/reports/`, which
    393 | # ignores itself (`preview()` makes it so before the file is written, 520): written by the skill's session
        |                                                                                                     ^^^^^^
    394 | # before the WAIT, shown in `shown`, fixed into the state by `--begin` by the hash the person was
    395 | # shown, then removed. A literal, since `factory` is unbound while this file loads;
        |

    Found 1 error.

### Call 20

Command:
    uv run --group dev pytest -q tests/test_autopilot.py
Exit: 0
Output:
    ........................................................................ [ 39%]
    ........................................................................ [ 79%]
    ......................................                                   [100%]
    182 passed in 56.59s

### Call 21

Command:
    ! git grep -n -i "any factory step leaves" -- README.md AGENTS.md docs plugins skills scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 22

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 520
Exit: 1
Output:
    E501 Line too long (106 > 100)
       --> plugins/factory/scripts/autopilot.py:393:101
        |
    392 | # The supervisor's draft of the run's order, in the main checkout's `.sdlc/reports/`, which
    393 | # ignores itself (`preview()` makes it so before the file is written, 520): written by the skill's session
        |                                                                                                     ^^^^^^
    394 | # before the WAIT, shown in `shown`, fixed into the state by `--begin` by the hash the person was
    395 | # shown, then removed. A literal, since `factory` is unbound while this file loads;
        |

    Found 1 error.

### Call 23

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 520
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (6)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

