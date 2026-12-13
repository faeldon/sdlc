# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 00da38be-8b8b-439a-b98f-268a52e4df6f
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/.sdlc/work/352-evidence-heredoc-parts && ls . reviews reviews/* build runs; cat intent.md spec.md decisions.md checks.md; cat build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts && git log --oneline main..HEAD; git diff main...HEAD -- . ':!.sdlc/work'; git status --short
Exit: 0
Output:
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/352-evidence-heredoc-parts/

### Call 3

Command:
    git diff; grep -n "def test.*heredoc\|def test.*part" tests/test_evidence_record.py tests/test_modules.py; grep -n -i "heredoc" plugins/factory/README.md docs/REFERENCE.md plugins/factory/agents/*.md
Exit: 0
Output:
    @@ -222,7 +222,7 @@ EVIDENCE_NAMES = {
         "_command_key", "BARE_CLONE", "BARE_CLONE_RE", "_cloned", "LEADING_CD_RE", "CD_MOVES_RE",
         "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "HEREDOC_RE", "_still_open",
         "cited_commands",
    -    "command_parts",
    +    "_heredoc_end", "command_parts",
         "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
         "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
         "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN", "CITED_RED_RUN",
    tests/test_evidence_record.py:839:def test_a_call_splits_into_its_parts() -> None:
    tests/test_evidence_record.py:860:def test_a_call_splits_around_a_heredoc() -> None:
    tests/test_evidence_record.py:881:def test_a_cited_heredoc_and_the_line_after_it_count_as_run(tmp_path) -> None:
    tests/test_evidence_record.py:916:def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    tests/test_evidence_record.py:942:def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
    tests/test_evidence_record.py:1027:def test_a_negated_citation_of_a_part(tmp_path) -> None:
    tests/test_evidence_record.py:1101:def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:
    tests/test_evidence_record.py:1122:def test_a_piped_part_says_how_to_cite_it(tmp_path) -> None:
    plugins/factory/agents/builder.md:258:lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the script in a file
    plugins/factory/agents/reviewer-behaviour.md:119:`python3 -c "…"`, a heredoc) as it ran, every line of it, or put the script in a file and cite
    plugins/factory/agents/resolver.md:71:ran. Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of

### Call 4

Command:
    mkdir -p /tmp/sdlc352-behaviour && cat > /tmp/sdlc352-behaviour/probe.py <<'PY'
    import importlib.util, sys
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("ev", sys.argv[1])
    ev = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ev)
    cases = {
        "344 shape": "cat > x.py <<'EOF'\nprint(1)\nEOF\npython3 x.py",
        "&& before": "cd wt && cat > x <<-\"E\"\n\ta\n\tE\npython3 x",
        "unclosed": "cat <<EOF\nbody\nls",
        "&& on opening line": "cat > x.py <<'EOF' && python3 x.py\nprint(1)\nEOF\ngit status",
        "pipe on opening line": "cd wt\npython3 - <<'EOF' 2>&1 | tail -5\nprint(1)\nEOF\ngit status",
        "comment on opening line": "cat > x <<'EOF' # probe\na\nEOF\npython3 x",
        "delimiter EOF+": "cat <<EOF+\nEOF\nrm -rf nothing\nEOF+\nls",
    }
    for name, c in cases.items():
        print(name, "->", [(s, t) for s, t in ev.command_parts(c)])
    PY
    true
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    printf 'cat <<EOF+\nEOF\necho BODY-LINE\nEOF+\n' > /tmp/sdlc352-behaviour/delim.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    python3 /tmp/sdlc352-behaviour/probe.py plugins/factory/scripts/evidence.py
Exit: 0
Output:
    344 shape -> [('', "cat > x.py <<'EOF'\nprint(1)\nEOF"), (';', 'python3 x.py')]
    && before -> [('', 'cd wt'), ('&&', 'cat > x <<-"E"\n\ta\n\tE'), (';', 'python3 x')]
    unclosed -> [('', 'cat <<EOF\nbody\nls')]
    && on opening line -> [('', "cat > x.py <<'EOF' && python3 x.py\nprint(1)\nEOF\ngit status")]
    pipe on opening line -> [('', "cd wt\npython3 - <<'EOF' 2>&1 | tail -5\nprint(1)\nEOF\ngit status")]
    comment on opening line -> [('', "cat > x <<'EOF' # probe\na\nEOF\npython3 x")]
    delimiter EOF+ -> [('', 'cat <<EOF+\nEOF'), (';', 'rm -rf nothing'), (';', 'EOF+'), (';', 'ls')]

### Call 7

Command:
    bash /tmp/sdlc352-behaviour/delim.sh
Exit: 0
Output:
    EOF
    echo BODY-LINE

### Call 8

Command:
    python3 -c 'import importlib.util,sys; sys.dont_write_bytecode=True; s=importlib.util.spec_from_file_location("ev","plugins/factory/scripts/evidence.py"); ev=importlib.util.module_from_spec(s); s.loader.exec_module(ev); c=open("/tmp/sdlc352-behaviour/delim.sh").read(); print(ev.command_parts(c)); print(ev._part_run([{"command":c,"exit":0,"run":1}], "echo BODY-LINE"))'
Exit: 0
Output:
    [('', 'cat <<EOF+\nEOF'), (';', 'echo BODY-LINE'), (';', 'EOF+')]
    ({'command': 'cat <<EOF+\nEOF\necho BODY-LINE\nEOF+\n', 'exit': 0, 'run': 1}, None, False)

### Call 9

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 28.33s

### Call 10

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/352-evidence-heredoc-parts/

