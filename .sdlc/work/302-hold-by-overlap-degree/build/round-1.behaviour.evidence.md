# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 62d0ec44-5206-4aa1-8f89-bf0b15f0bbde
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/302-hold-by-overlap-degree; ls -R .sdlc/work/302-hold-by-overlap-degree; git log --oneline -8; git status --short; git diff --stat main...HEAD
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
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M tests/test_factory.py
     M tests/test_factory_seed.py
    ?? .sdlc/work/302-hold-by-overlap-degree/

### Call 2

Command:
    git diff HEAD -- plugins tests/test_factory_seed.py; git diff HEAD --stat; ls .sdlc/work/302-hold-by-overlap-degree/checks.md
Exit: 1
Output:
         assert out["preview"].startswith("Waits on: 007-other-drafts (depends_on)\n")

    @@ -1512,7 +1514,9 @@ def test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec(tmp_path, cap
                                           encoding="utf-8", newline="\n")  # fmt: skip
         text = (folder / "intent.md").read_text(encoding="utf-8")
         waits, _ = factory.waits_on(root, "main", factory.depends_ids(text), None, [text])
    -    assert waits == [{"change": "009-keep-drafts", "why": "edits src/drafts.py"}], waits
    +    assert [(w["change"], w["why"]) for w in waits] == [
    +        ("009-keep-drafts", "edits src/drafts.py")
    +    ], waits
         code, out = _run(capsys, factory.cmd_seed_start, root, FILED, "build")
         assert code == 1 and "--task spec" in out["refusals"][0], out

     plugins/factory/README.md             |   9 +-
     plugins/factory/scripts/factory.py    | 313 +++++++++++++++++++++++++++++++---
     plugins/factory/skills/build/SKILL.md |  31 ++--
     tests/test_factory.py                 | 312 ++++++++++++++++++++++++++++++++-
     tests/test_factory_seed.py            |   8 +-
     5 files changed, 630 insertions(+), 43 deletions(-)
    ls: .sdlc/work/302-hold-by-overlap-degree/checks.md: No such file or directory

### Call 3

Command:
    git diff HEAD -- plugins/factory/scripts/factory.py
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

### Call 4

Command:
    git diff HEAD -- tests/test_factory.py; grep -n "^def _host\|^def _open\|^def _run\|^def _git\|^def _load\|^factory = \|spec_from_file" tests/test_factory.py
Exit: 0
Output:
    +                          problem="Keep them.")  # fmt: skip
    +    preview = factory.seed_preview(draft, None, _seed_start(1), None, waits=[wait])
    +    assert preview.startswith(f"Waits on: 288-open-one ({measure})\n"), preview
    +
    +
    +@pytest.mark.portable
    +def test_the_hold_rule_is_stated_where_it_is_read() -> None:
    +    """302 R11: `waits_on()`'s docstring, the build skill and the factory README say a hold is
    +    first only for the same code, and the skill says what `hold.first` false asks."""
    +    root = Path(__file__).resolve().parents[1] / "plugins" / "factory"
    +    skill = (root / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
    +    readme = (root / "README.md").read_text(encoding="utf-8")
    +    doc = " ".join(factory.waits_on.__doc__.split())
    +    for name in ("named_symbols()", "symbol_spans()", "layout_only", "same code"):
    +        assert name in doc, name
    +    flat = " ".join(skill.split())
    +    assert "same code" in flat and "hold.first" in flat, "the build skill"
    +    assert "same code" in " ".join(readme.split()), "the factory README"
    43:def _host(tmp_path: Path) -> Path:
    56:def _open(

### Call 5

Command:
    grep -n '@command("start"\|@command("hold"\|@command("seed' -A8 plugins/factory/scripts/factory.py; grep -n "def cmd_start" -A90 plugins/factory/scripts/factory.py | grep -n "write\|hold\|refus\|check" | head -40
Exit: 0
Output:
    9:2146-        out["refusals"].append(refusal)
    15:2152-    # A Tier 2 at `plan` has no spec yet: the spec-writer drafts it before the run's gate.
    37:2174-            out["refusals"].append(why)
    40:2177-        out["refusals"].append(
    44:2181-            out["refusals"].append("a Tier 1 change has no spec: its intent's Approach is the spec")
    46:2183-    # base branch's, so with none it refuses rather than say there is no gate.
    47:2184-    if purpose == "spec" and not out["refusals"]:
    49:2186-    if purpose == "build" and not out["refusals"] and out["base"] is None:
    50:2187-        out["refusals"].append("no base branch: set [git] base in .sdlc/config.toml")
    52:2189-    building = purpose == "build" and stage == "build" and not out["refusals"]
    55:2192-    out["waits_on"], out["hold"] = [], None
    56:2193-    if purpose == "build" and not out["refusals"]:
    58:2195-        check = _base_check(root, base)
    63:2200-        out["question"] = build_question(out, check, _sensitive(root, base))
    65:2202-            out["question"], out["hold"] = held_question(
    68:2205-        waits = out["waits_on"] if out["hold"] else None
    70:2207-        out["preview"] = build_preview(out, check, spec, _sensitive(root, base), waits=waits)
    71:2208-    if not out["refusals"]:
    76:2213-            out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}")
    77:2214-    return emit(out, 1 if out["refusals"] else 0)

### Call 6

Command:
    S=$(mktemp -d /tmp/b302.XXXXXX); echo $S
    cat > $S/e2e.sh <<'EOF'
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
      printf -- '---\nid: %s\nslug: %s\ntier: %s\nimpact:\nstage: %s\ncreated: 2026-12-07\nupdated: 2026-12-07\ndepends_on: %s\n---\n\n# %s\n\n## Problem\n\n%s\n\n## Outcome\n\n- It works.\n\n## Approach\n\nEdit it.\n' "${1%%-*}" "${1#*-}" "$2" "$3" "$4" "$1" "$5" > "$T/.sdlc/work/$1/intent.md"
      git -C "$T" add -A
      git -C "$T" commit -q -m "wip $1"
    }
    edit() { python3 - "$H/.claude/worktrees/$1/$2" "$3" <<'PY'
    import sys,re,pathlib
    p=pathlib.Path(sys.argv[1]); mode=sys.argv[2]; t=p.read_text()
    lines=t.split("\n")
    if mode=="rewrap":
        for i in range(len(lines)-1):
            a,b=lines[i],lines[i+1]
            if len(a)>60 and len(b)>60 and a[0].isalpha() and b[0].isalpha():
                w=a.split(" "); lines[i]=" ".join(w[:-1]); lines[i+1]=w[-1]+" "+b; break
    else:
        i=next(i for i,l in enumerate(lines) if l.startswith("def "+mode+"("))
        j=i
        while not lines[j].rstrip().endswith(":"): j+=1
        lines.insert(j+1,"    _probe = 1")
    p.write_text("\n".join(lines))
    PY
    }
    F=plugins/factory/scripts/factory.py
    E=plugins/factory/scripts/evidence.py
    case "$CASE" in
     list) open_change 288-open-one 1 build "" "x"; edit 288-open-one $E evidence_problems
       open_change 008-mine 1 plan "" "Heat indicator files: \`$E\`." ;;
     other) open_change 288-open-one 1 build "" "x"; edit 288-open-one $F wait_lines
       open_change 008-mine 1 plan "" "It changes \`named_paths()\` in \`$F\`." ;;
     same) open_change 288-open-one 1 build "" "x"; edit 288-open-one $F named_paths
       open_change 008-mine 1 plan "" "It changes \`named_paths()\` in \`$F\`." ;;
     rewrap) open_change 288-open-one 1 build "" "x"; edit 288-open-one plugins/factory/agents/reviewer-behaviour.md rewrap
       open_change 008-mine 1 plan "" "It rewrites *What to run* in \`plugins/factory/agents/reviewer-behaviour.md\`." ;;
     dep) open_change 288-open-one 1 build "" "x"
       open_change 008-mine 1 plan "[288]" "Nothing named." ;;
     mixed) open_change 288-open-one 1 build "" "x"; edit 288-open-one $F named_paths
       open_change 289-open-two 1 build "" "x"; edit 289-open-two $E evidence_problems
       open_change 008-mine 1 plan "" "It changes \`named_paths()\` in \`$F\`. Heat files: \`$E\`." ;;
    esac
    grep -c . /dev/null || true
    git -C "$H/.claude/worktrees/288-open-one" diff --stat
    cd "$H/.claude/worktrees/008-mine"
    uv run --quiet --script "$W/plugins/factory/scripts/factory.py" start 008 > "$S/$CASE.json" || echo "exit $?"
    python3 - "$S/$CASE.json" <<'PY'
    import json,sys
    o=json.load(open(sys.argv[1]))
    print("refusals",o["refusals"]); print("warnings",o["warnings"])
    for w in o.get("waits_on",[]): print("wait",json.dumps(w))
    print("hold",o.get("hold")); print("question:",o.get("question"))
    print("preview head:", "\n".join((o.get("preview") or "").split("\n")[:3]))
    PY
    git -C "$H/.claude/worktrees/008-mine" status --short
    EOF
    for c in list other same rewrap dep mixed; do echo "=== $c"; bash $S/e2e.sh $S "$PWD" $c; done
Exit: 1
Output:
    0
     plugins/factory/scripts/factory.py | 1 +
     1 file changed, 1 insertion(+)
    usage: factory.py start [-h] --for {build,spec} id
    factory.py start: error: the following arguments are required: --for
    exit 2
    Traceback (most recent call last):
      File "<stdin>", line 2, in <module>
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/json/__init__.py", line 293, in load
        return loads(fp.read(),
               ^^^^^^^^^^^^^^^^
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/json/__init__.py", line 346, in loads
        return _default_decoder.decode(s)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/json/decoder.py", line 338, in decode
        obj, end = self.raw_decode(s, idx=_w(s, 0).end())
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/json/decoder.py", line 356, in raw_decode
        raise JSONDecodeError("Expecting value", s, err.value) from None
    json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

### Call 7

Command:
    S2=$(mktemp -d /tmp/b302.XXXXXX); echo $S2; sed 's/factory\.py" start 008 /factory.py" start 008 --for build /' /tmp/b302.j1Md27/e2e.sh > $S2/e2e.sh && for c in list other same rewrap dep mixed; do echo "=== $c"; bash $S2/e2e.sh $S2 "$PWD" $c; done
Exit: 0
Output:
    refusals []
    warnings []
    hold None
    question: Run the factory on 008-mine: the builder plans and builds it, the base branch's gate ./check.sh runs on each build before any reviewer (up to 2 fixes a round), code, security, test and behaviour review it in up to 3 rounds (or cod
    preview head: Gate: ./check.sh, on each build before any reviewer (up to 2 fixes a round)
    Rounds: full, up to 3 (code, security, test and behaviour); light, up to 2 (code and behaviour), plus one docs-only round; at most 35 agent runs
    Models, full: spec-writer opus, builder opus, code sonnet, security opus, test sonnet, behaviour sonnet, ui sonnet, ux sonnet, docs sonnet, arbiter sonnet, approver sonnet, resolver sonnet
    === mixed
    0
     plugins/factory/scripts/factory.py | 1 +
     1 file changed, 1 insertion(+)
    refusals []
    warnings []
    wait {"change": "288-open-one", "why": "edits plugins/factory/scripts/factory.py", "overlap": [{"path": "plugins/factory/scripts/factory.py", "added": 1, "removed": 0, "lines": 9512, "layout_only": false, "named": ["named_paths"], "touched"
    wait {"change": "289-open-two", "why": "edits plugins/factory/scripts/evidence.py", "overlap": [{"path": "plugins/factory/scripts/evidence.py", "added": 1, "removed": 0, "lines": 781, "layout_only": false, "named": [], "touched": [], "sensi
    hold {'on': ['288'], 'answer': 'yes, hold until 288 land', 'typed': [], 'first': True}
    question: 008-mine waits on 288-open-one (edits plugins/factory/scripts/factory.py: plugins/factory/scripts/factory.py +1 -0 of 9512 lines, same code: named_paths), not yet closed: the hold sets 288 on its depends_on: and starts no agent. I
    preview head: Waits on: 288-open-one (edits plugins/factory/scripts/factory.py: plugins/factory/scripts/factory.py +1 -0 of 9512 lines, same code: named_paths)
    Waits on: 289-open-two (edits plugins/factory/scripts/evidence.py: plugins/factory/scripts/evidence.py +1 -0 of 781 lines, mentioned only)
    Gate: ./check.sh, on each build before any reviewer (up to 2 fixes a round)

### Call 8

Command:
    S3=$(mktemp -d /tmp/b302.XXXXXX); echo $S3; sed 's/288/988/g' /tmp/b302.Ae5JpW/e2e.sh > $S3/e2e.sh && bash $S3/e2e.sh $S3 "$PWD" dep
Exit: 0
Output:
    /tmp/b302.1s1HBS
    0
    refusals []
    warnings []
    wait {"change": "988-open-one", "why": "depends_on", "hold": true}
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': [], 'first': True}
    question: 008-mine waits on 988-open-one (depends_on), not yet closed: the hold sets 988 on its depends_on: and starts no agent. Or run the factory on 008-mine: the builder plans and builds it, the base branch's gate ./check.sh runs on each
    preview head: Waits on: 988-open-one (depends_on)
    Gate: ./check.sh, on each build before any reviewer (up to 2 fixes a round)
    Rounds: full, up to 3 (code, security, test and behaviour); light, up to 2 (code and behaviour), plus one docs-only round; at most 35 agent runs

### Call 9

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory.py tests/test_factory_seed.py tests/test_train.py -n 4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 70%]
    ........................................................................ [ 93%]
    ..................s                                                      [100%]
    306 passed, 1 skipped in 286.81s (0:04:46)

### Call 10

Command:
    S4=$(mktemp -d /tmp/b302.XXXXXX); cat > $S4/spans.py <<'EOF'
    import ast, subprocess, sys
    sys.dont_write_bytecode = True
    sys.path.insert(0, "tests")
    from factory_helpers import factory
    n = bad = 0
    for p in subprocess.run(["git", "ls-files", "*.py"], capture_output=True, text=True).stdout.split():
        t = open(p, encoding="utf-8").read()
        spans = factory.symbol_spans(p, t)
        lines = t.splitlines()
        for node in ast.walk(ast.parse(t)):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                n += 1
                first = min([node.lineno] + [d.lineno for d in node.decorator_list])
                hit = [(a, b) for name, a, b in spans if name == node.name and a <= node.lineno <= b]
                if not any(a <= first and b >= node.end_lineno and all(not x.strip() or x.strip().startswith("#") for x in lines[node.end_lineno:b]) for a, b in hit):
                    bad += 1
                    if bad <= 15:
                        print(p, node.name, "ast", (first, node.end_lineno), "spans", hit)
    print("defs", n, "mismatched", bad)
    EOF
    uv run --group dev python $S4/spans.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    plugins/factory/scripts/factory.py cli_config ast (1434, 1439) spans [(1438, 1441)]
    plugins/factory/scripts/factory.py cli_start ast (2217, 2227) spans [(2223, 2229)]
    plugins/factory/scripts/factory.py cli_decisions ast (3302, 3308) spans [(3307, 3310)]
    plugins/factory/scripts/factory.py cli_ask ast (3465, 3472) spans [(3471, 3474)]
    plugins/factory/scripts/factory.py cli_answer ast (3541, 3549) spans [(3548, 3551)]
    plugins/factory/scripts/factory.py cli_verdicts ast (3884, 3894) spans [(3893, 3896)]
    plugins/factory/scripts/factory.py cli_carry ast (3940, 3946) spans [(3945, 3948)]
    plugins/factory/scripts/factory.py cli_snapshot ast (4176, 4183) spans [(4182, 4185)]
    plugins/factory/scripts/factory.py cli_defuse ast (4718, 4724) spans [(4723, 4726)]
    plugins/factory/scripts/factory.py cli_check ast (5160, 5166) spans [(5165, 5168)]
    plugins/factory/scripts/factory.py cli_gate ast (5283, 5291) spans [(5290, 5294)]
    plugins/factory/scripts/factory.py cli_park ast (5298, 5309) spans [(5308, 5311)]
    plugins/factory/scripts/factory.py cli_stage ast (5349, 5356) spans [(5355, 5358)]
    plugins/factory/scripts/factory.py cli_hold ast (5446, 5453) spans [(5452, 5457)]
    plugins/factory/scripts/factory.py cli_write_spec ast (5499, 5506) spans [(5505, 5508)]
    defs 6085 mismatched 223

### Call 11

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M tests/test_factory.py
     M tests/test_factory_seed.py
    ?? .sdlc/work/302-hold-by-overlap-degree/

### Call 12

Command:
    S5=$(mktemp -d /tmp/b302.XXXXXX); sed 's/first = min(\[node.lineno\] + \[d.lineno for d in node.decorator_list\])/first = node.lineno/' /tmp/b302.*/spans.py > $S5/spans.py && uv run --group dev python $S5/spans.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    defs 6085 mismatched 0

