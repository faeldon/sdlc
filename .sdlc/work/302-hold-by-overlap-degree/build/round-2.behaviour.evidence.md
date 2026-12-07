# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 37ff13a6-b3b1-4920-be07-f2df6f27ba84
Task: review

### Call 1

Command:
    cd .sdlc/work/302-hold-by-overlap-degree && ls -R . && git -C ../../.. log --oneline -8 && git status --short
Exit: 0
Output:
    reviewer-docs.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
    c097e4cb The evidence check reads a citation with the path placeholder as the command the session ran
    3efe09ad File 2026-12-07-28
     M ../../../plugins/factory/README.md
     M ../../../plugins/factory/scripts/factory.py
     M ../../../plugins/factory/skills/build/SKILL.md
     M ../../../tests/test_factory.py
     M ../../../tests/test_factory_seed.py
    ?? ./

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/302-hold-by-overlap-degree && git diff plugins/factory/scripts/factory.py
Exit: 0
Output:
                     found.setdefault(name, []).append("edits " + ", ".join(touched))
    +                fork = _git(t["tree"], "merge-base", base, "HEAD")
    +                overlaps[name] = [
    +                    overlap_of(t["tree"], fork, p, symbols, sensitive) for p in touched
    +                ]
         order = sorted(found, key=lambda n: int(DIR_RE.match(n).group(1)))
    -    return [{"change": n, "why": "; ".join(found[n])} for n in order], warnings
    +    waits = []
    +    for n in order:
    +        wait = {"change": n, "why": "; ".join(found[n])}
    +        if n in overlaps:
    +            wait["overlap"] = overlaps[n]
    +        wait["hold"] = "depends_on" in found[n] or any(
    +            o["unread"] or (o["touched"] and not o["layout_only"]) for o in overlaps.get(n, [])
    +        )
    +        waits.append(wait)
    +    return waits, warnings


     def cmd_start(root: Path, ident: str, purpose: str) -> int:

### Call 3

Command:
    git diff tests/test_factory.py; grep -n "def _git\b" -A22 plugins/factory/scripts/factory.py; grep -n "def _git_z" -A20 plugins/factory/scripts/factory.py; ls .sdlc/work/302-hold-by-overlap-degree/checks.md
Exit: 1
Output:
    521-    them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
    522-    is absent or the command fails."""
    523-    try:
    524-        out = subprocess.run(
    525-            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    526-        )
    527-    except (subprocess.CalledProcessError, FileNotFoundError):
    528-        return None
    529-    return [f for f in out.stdout.split("\0") if f]
    530-
    531-
    532-def _utf8_streams() -> None:
    533-    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
    534-    `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
    535-    for stream in (sys.stdout, sys.stderr):
    536-        with suppress(AttributeError, ValueError, OSError):
    537-            stream.reconfigure(encoding="utf-8")
    538-
    539-
    ls: .sdlc/work/302-hold-by-overlap-degree/checks.md: No such file or directory

### Call 4

Command:
    git diff tests/test_factory.py | sed -n 90,330p
Exit: 0
Output:
    +
    +
    +def _touched(wait: dict) -> tuple[list[str], bool]:
    +    return wait["overlap"][0]["touched"], wait["hold"]
    +
    +
    +SHIFT = "import os\nimport sys\n\n\n"
    +
    +
    +def test_the_diff_is_read_against_the_fork_in_its_old_lines(tmp_path, capsys) -> None:
    +    """302 R4: an edit committed on the open change's branch counts, as an uncommitted one does;
    +    the spans are read from the file at the fork, so lines inserted above `named_fn` move
    +    nothing; a pure insertion inside `named_fn` touches it."""
    +    [wait] = _wait(tmp_path / "committed", capsys, SAME, EDIT_NAMED, commit=True)
    +    assert _touched(wait) == (["named_fn"], True), wait
    +    body = SHIFT + RUN_STATE.replace("x + 1", "x + 2")
    +    [wait] = _wait(tmp_path / "shift-named", capsys, SAME, {"src/run_state.py": body})
    +    assert _touched(wait) == (["named_fn"], True), wait
    +    other = SHIFT + RUN_STATE.replace("y * 2", "y * 3")
    +    [wait] = _wait(tmp_path / "shift-other", capsys, SAME, {"src/run_state.py": other})

### Call 5

Command:
    git diff tests/test_factory.py | sed -n 330,392p
Exit: 0
Output:
    +    ]
    +    for measure, kind in cases:
    +        text = factory.wait_text({"change": "288-x", "why": why, "overlap": [measure]})
    +        assert text == f"{why}: src/run_state.py +1 -1 of 6 lines, {kind}", text
    +    overlap = [_measure("a.py", sensitive=True), _measure("b.py", unread=True)]
    +    two = {"change": "288-x", "why": "depends_on; edits a.py, b.py", "overlap": overlap}
    +    assert factory.wait_text(two) == (
    +        "depends_on; edits a.py, b.py: a.py +1 -1 of 6 lines, mentioned only; sensitive | "
    +        "b.py unread"
    +    )
    +    assert factory.wait_text({"change": "288-x", "why": "depends_on"}) == "depends_on"
    +    [wait] = _wait(tmp_path, capsys, SAME, EDIT_OTHER, sensitive="src/*")
    +    assert wait["overlap"][0]["sensitive"] is True and wait["hold"] is False, "never decides"
    +    assert factory.wait_lines([wait]) == [
    +        f"Waits on: 288-open-one ({why}: src/run_state.py +1 -1 of 6 lines, names named_fn, "
    +        "untouched; sensitive)"
    +    ]
    +
    +
    +def test_a_mixed_wait_holds_only_on_the_same_code(tmp_path, capsys) -> None:

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory.py tests/test_factory_seed.py tests/test_train.py -n 4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 69%]
    ........................................................................ [ 92%]
    .......................s                                                 [100%]
    311 passed, 1 skipped in 440.40s (0:07:20)

### Call 7

Command:
    ls /tmp/b302.*/ ; cat /tmp/b302.*/e2e.sh | head -80
Exit: 0
Output:
    PY
    git -C "$H/.claude/worktrees/008-mine" status --short
    set -e
    S="$1"; W="$2"; CASE="$3"
    H="$S/$CASE"
    git clone -q --no-hardlinks "$W" "$H"
    cd "$H"
    git checkout -q -B main HEAD
    git remote remove origin
    open_change() { # name tier stage depends problem
      T="$H/.claude/worktrees/$1"
      git -C "$H" worktree add -q -b "$1" "$T" main
      mkdir -p "$T/.sdlc/work/$1"
      printf -- '---\nid: %s\nslug: %s\ntier: %s\nimpact:\nstage: %s\ncreated: 2026-12-07\nupdated: 2026-12-07\ndepends_on: %s\n---\n\n# %s\n\n## Problem\n\n%s\n\n## Outcome\n\n- It works.\n\n## Approach\n\nEdit it.\n' "${1%%-*}" "${1#*-}" "$2"
      git -C "$T" add -A
      git -C "$T" commit -q -m "wip $1"
    }
    edit() { python3 - "$H/.claude/worktrees/$1/$2" "$3" <<'PY'
    import sys,re,pathlib
    p=pathlib.Path(sys.argv[1]); mode=sys.argv[2]; t=p.read_text()

### Call 8

Command:
    S=$(mktemp -d /tmp/b302r2.XXXXXX); echo $S
    cat > $S/mk.py <<'EOF'
    import sys, pathlib
    t = pathlib.Path(sys.argv[1]).read_text()
    t = t.replace("288", "988")
    extra = r''' extcfg) git config diff.external true; git config color.ui always
       open_change 988-open-one 1 build "" "x"; edit 988-open-one $F named_paths
       open_change 008-mine 1 plan "" "It changes \`named_paths()\` in \`$F\`." ;;
     wrapped) open_change 988-open-one 1 build "" "x"; section 988-open-one plugins/factory/agents/reviewer-behaviour.md "## What to run"
       open_change 008-mine 1 plan "" "$(printf 'It rewrites *What to\nrun* in `plugins/factory/agents/reviewer-behaviour.md`.')" ;;
     codeitalic) open_change 988-open-one 1 build "" "x"; section 988-open-one docs/REFERENCE.md '## `.sdlc/work/` and worktrees'
       open_change 008-mine 1 plan "" "It rewrites *\`.sdlc/work/\` and worktrees* in \`docs/REFERENCE.md\`." ;;
     deleted) open_change 988-open-one 1 build "" "x"; rm "$H/.claude/worktrees/988-open-one/$E"
       open_change 008-mine 1 plan "" "It changes \`evidence_problems()\` in \`$E\`." ;;
    esac'''
    t = t.replace("\nesac", "\n" + extra, 1)
    sec = '''section() { python3 -c 'import sys,pathlib
    p=pathlib.Path(sys.argv[1]); L=p.read_text().split("\\n"); i=L.index(sys.argv[2]); L.insert(i+1,"\\nAn added sentence."); p.write_text("\\n".join(L))' "$H/.claude/worktrees/$1/$2" "$3"; }
    F=plugins'''
    t = t.replace("F=plugins", sec, 1)
    pathlib.Path(sys.argv[2]).write_text(t)
    EOF
    python3 $S/mk.py /tmp/b302.j1Md27/e2e.sh $S/e2e.sh && sed -i '' 's/factory\.py" start 008 [^>]*>/factory.py" start 008 --for build >/' $S/e2e.sh && grep -n 'start 008' $S/e2e.sh
Exit: 0
Output:
    /tmp/b302r2.2LIG8L
    64:uv run --quiet --script "$W/plugins/factory/scripts/factory.py" start 008 --for build > "$S/$CASE.json" || echo "exit $?"

### Call 9

Command:
    for c in list other same rewrap dep mixed extcfg wrapped codeitalic deleted; do echo "=== $c"; bash /tmp/b302r2.2LIG8L/e2e.sh /tmp/b302r2.2LIG8L "$PWD" $c; done
Exit: 0
Output:
    refusals []
    warnings []
    wait {"change": "988-open-one", "why": "edits docs/REFERENCE.md", "overlap": [{"path": "docs/REFERENCE.md", "added": 2, "removed": 0, "lines": 1939, "layout_only": false, "named": ["`.sdlc/work/` and worktrees"], "touched": ["`.sdlc/work/`
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': [], 'first': True}
    question: 008-mine waits on 988-open-one (edits docs/REFERENCE.md: docs/REFERENCE.md +2 -0 of 1939 lines, same code: `.sdlc/work/` and worktrees), not yet closed: the hold sets 988 on its depends_on: and starts no agent. Or run the factory
    preview head: Waits on: 988-open-one (edits docs/REFERENCE.md: docs/REFERENCE.md +2 -0 of 1939 lines, same code: `.sdlc/work/` and worktrees)
    Gate: ./check.sh, on each build before any reviewer (up to 2 fixes a round)
    Rounds: full, up to 3 (code, security, test and behaviour); light, up to 2 (code and behaviour), plus one docs-only round; at most 35 agent runs
    === deleted
    0
     plugins/factory/scripts/evidence.py | 781 ------------------------------------
     1 file changed, 781 deletions(-)
    refusals []
    warnings []
    wait {"change": "988-open-one", "why": "edits plugins/factory/scripts/evidence.py", "overlap": [{"path": "plugins/factory/scripts/evidence.py", "added": 0, "removed": 781, "lines": 781, "layout_only": false, "named": ["evidence_problems"],
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': [], 'first': True}
    question: 008-mine waits on 988-open-one (edits plugins/factory/scripts/evidence.py: plugins/factory/scripts/evidence.py +0 -781 of 781 lines, same code: evidence_problems), not yet closed: the hold sets 988 on its depends_on: and starts no
    preview head: Waits on: 988-open-one (edits plugins/factory/scripts/evidence.py: plugins/factory/scripts/evidence.py +0 -781 of 781 lines, same code: evidence_problems)
    Gate: ./check.sh, on each build before any reviewer (up to 2 fixes a round)
    Rounds: full, up to 3 (code, security, test and behaviour); light, up to 2 (code and behaviour), plus one docs-only round; at most 35 agent runs

