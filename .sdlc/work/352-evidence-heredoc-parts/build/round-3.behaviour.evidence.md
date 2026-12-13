# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bf24ab60-253e-4227-9bcb-179b1b77c8ac
Task: review

### Call 1

Command:
    ls .sdlc/work/352-evidence-heredoc-parts .sdlc/work/352-evidence-heredoc-parts/* && cat .sdlc/work/352-evidence-heredoc-parts/intent.md .sdlc/work/352-evidence-heredoc-parts/checks.md .sdlc/work/352-evidence-heredoc-parts/decisions.md; cat .sdlc/work/352-evidence-heredoc-parts/build/round-3.gate.md; git log --oneline -6; git status --short
Exit: 0
Output:
        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    f5f949c7 Retire 2026-12-13-5
    f28a4cd1 File 2026-12-13-8
    df9d1425 File 2026-12-13-7
    9746d4fb File 2026-12-13-6
    b4d8ff63 File 2026-12-13-5
    adb8b3cd File 2026-12-13-4
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/352-evidence-heredoc-parts/

### Call 2

Command:
    git diff; grep -n "command_parts\|^def \|^import\|^from\|spec_from\|heredoc" tests/test_evidence_record.py | head -60; ls .sdlc/work/352-evidence-heredoc-parts/reviews/*; cat .sdlc/work/352-evidence-heredoc-parts/reviews/round-2/behaviour.md
Exit: 0
Output:
    - **End-to-end path:** there is no spec, so I used the Approach's 344/348 shape, a heredoc that writes a script followed by the line that runs it. It splits into the heredoc command and `python3 x.py`. The named test that judges it through
    - **Round 1's kept changes:**
      - `&&`, `;` and `|` on the opening line now split, both before and after the heredoc.
      - `<<EOF+` and `<<END+1` now stay whole.
    - **Valid bash that still stays whole:** none of these counts anything falsely, so I haven't raised them.
      - A comment on the opening line (`cat <<EOF # note`).
      - An opening line that ends in `&&` or `;`.

      In each, the commands on other lines, such as a leading `cd .`, can't be cited on their own. The intent's list of calls that stay whole doesn't name these shapes.
    - **checks.md:** the change folder has none, and no `spec.md` or `decisions.md`.
    - **Suite:** I didn't rerun it. `build/round-2.gate.md` is PASS with `Scope: round`.
    - **Scratch files:** they are in `/tmp/sdlc352-behaviour-r2/`. The worktree status shows only the build's three modified files and the change folder.

    ## Evidence

    $ bash /tmp/sdlc352-behaviour-r2/cont.sh
    $ mkdir -p /tmp/sdlc352-behaviour-r2/run && cd /tmp/sdlc352-behaviour-r2/run && python3 /tmp/sdlc352-behaviour-r2/probe.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/evidence.py
    $ python3 -c 'import importlib.util,sys; sys.dont_write_bytecode=True; s=importlib.util.spec_from_file_location("ev","plugins/factory/scripts/evidence.py"); ev=importlib.util.module_from_spec(s); s.loader.exec_module(ev); c=open("/tmp/sdlc3
    $ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/tes
    $ git status --short

### Call 3

Command:
    mkdir -p /tmp/sdlc352-behaviour-r3/run && cat > /tmp/sdlc352-behaviour-r3/fuzz.py <<'PYEOF'
    import importlib.util, random, subprocess, sys

    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("ev", sys.argv[1])
    ev = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ev)

    random.seed(352)
    OPEN = ["<<EOF", "<<-EOF", "<<'EOF'", '<<"EOF"', "<< EOF", "<<-'EOF'", "<<EOF+", "<<EOF''"]
    JOIN = [" && ", "; ", " | ", " || ", "\n", " ; ", " &&\n", ";\n", " |\n"]
    BODY = ["MARK", "MARK", "EOF", " EOF", "\tEOF", "x \\", "x \\\\", "EOF+", "# c", "'", '"', "a && b", "<<X"]


    def generate():
        n = 0

        def mark():
            nonlocal n
            n += 1
            return f"echo M{n} >&3"

        lines = []
        for _ in range(random.randint(1, 3)):
            pieces = [mark()]
            heres = random.choice([1, 1, 1, 2, 0])
            for k in range(heres):
                opener = f"cat {random.choice(OPEN)}"
                if k == 0:
                    pieces.append(random.choice(JOIN[:6]) + opener)
                else:
                    pieces[-1] += f" {random.choice(OPEN)}"
            for _ in range(random.randint(0, 2)):
                tail = random.choice([mark(), mark() + " # n", "cat"])
                pieces.append(random.choice(JOIN) + tail)
            lines.append("".join(pieces))
            for _ in range(heres):
                for _ in range(random.randint(0, 3)):
                    b = random.choice(BODY)
                    lines.append(mark() if b == "MARK" else b)
                lines.append(random.choice(["EOF", "EOF", "EOF", "\tEOF", "EOF+"]))
        lines.append(mark())
        return "\n".join(lines)


    split = whole = checked = 0
    bad = []
    for _ in range(6000):
        command = generate()
        r = subprocess.run(
            ["bash", "-c", "exec 3>&2 2>/dev/null\n" + command],
            capture_output=True, text=True, timeout=10,
        )
        ran = set(r.stderr.split())
        parts = ev.command_parts(command)
        if len(parts) < 2:
            whole += 1
            continue
        split += 1
        for i, (_, text) in enumerate(parts):
            words = text.split()
            if words[:1] != ["echo"] or "<<" in text or "\n" in text:
                continue
            if ev._part_exit(parts, i, r.returncode) == 0:
                checked += 1
                if words[1] not in ran:
                    bad.append((command, text, parts))
    print(f"split={split} whole={whole} parts-checked={checked} false-run={len(bad)}")
    for command, text, parts in sorted(bad, key=lambda b: len(b[0]))[:5]:
        print("---", repr(command), "\n   claims", repr(text), "\n  ", parts)
    PYEOF
    cat > /tmp/sdlc352-behaviour-r3/e2e.py <<'PYEOF'
    import importlib.util, sys

    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("ev", sys.argv[1])
    ev = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ev)

    w = "cat > x.py <<'EOF'\nprint('hi')\nEOF"
    cases = {
        "heredoc then run": f"{w}\npython3 x.py",
        "in && chain": f"cd wt && {w}\npython3 x.py && git status",
        "chain on opening line": "cd wt\ncat > x.py <<'EOF' && python3 x.py\nprint(1)\nEOF\ngit status",
        "<<- quoted": "cat <<-\"END\" > a\n\tone\n\tEND\nls",
        "unclosed": "cat <<EOF > x\nbody\nls",
        "backslash (kept)": "cat <<EOF\nfoo \\\nEOF\necho BODY-LINE\nEOF",
        "here-string": "cat <<< x\nls",
    }
    for name, c in cases.items():
        print(name, "->", ev.command_parts(c))
    reply = f"## Evidence\n\n$ {w}\n$ python3 x.py\n"
    cited = ev.cited_commands(reply)
    print("cited", cited)
    for key in cited:
        hit = ev._part_run([{"command": f"{w}\npython3 x.py", "exit": 0}], " ".join(key.split()))
        print(repr(key), "->", "no part" if hit is None else ("exit", hit[1]))
    PYEOF
    echo ok
Exit: 0
Output:
    ok

### Call 4

Command:
    cd /tmp/sdlc352-behaviour-r3/run && python3 /tmp/sdlc352-behaviour-r3/e2e.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/evidence.py
Exit: 0
Output:
    heredoc then run -> [('', "cat > x.py <<'EOF'\nprint('hi')\nEOF"), (';', 'python3 x.py')]
    in && chain -> [('', 'cd wt'), ('&&', "cat > x.py <<'EOF'\nprint('hi')\nEOF"), (';', 'python3 x.py'), ('&&', 'git status')]
    chain on opening line -> [('', 'cd wt'), (';', "cat > x.py <<'EOF'\nprint(1)\nEOF"), ('&&', 'python3 x.py'), (';', 'git status')]
    <<- quoted -> [('', 'cat <<-"END" > a\n\tone\n\tEND'), (';', 'ls')]
    unclosed -> [('', 'cat <<EOF > x\nbody\nls')]
    backslash (kept) -> [('', 'cat <<EOF\nfoo \\\nEOF\necho BODY-LINE\nEOF')]
    here-string -> [('', 'cat <<< x\nls')]
    cited ["cat > x.py <<'EOF'\nprint('hi')\nEOF", 'python3 x.py']
    "cat > x.py <<'EOF'\nprint('hi')\nEOF" -> ('exit', None)
    'python3 x.py' -> ('exit', 0)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts

### Call 5

Command:
    cd /tmp/sdlc352-behaviour-r3/run && python3 /tmp/sdlc352-behaviour-r3/fuzz.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/evidence.py
Exit: 0
Output:
    split=1358 whole=4642 parts-checked=1093 false-run=0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 49%]
    ........................................................................ [ 98%]
    ..                                                                       [100%]
    146 passed in 17.37s

### Call 7

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/352-evidence-heredoc-parts/

