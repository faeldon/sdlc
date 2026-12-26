# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5bca2966-2365-4062-bda3-dec5d699ed7f
Task: land-review

### Call 1

Command:
    D=.sdlc/work/605-tests-moved-past-and-phrase-greps && ls $D $D/build; cat $D/intent.md; cat $D/spec.md 2>/dev/null | head -80; cat $D/checks.md; git diff 4d30a582b7638e31dd674f8789bc5836bae54b68...HEAD --stat; cat $D/build/round-*.gate.md | tail -30
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (8)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/605-tests-moved-past-and-phrase-greps/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    git diff 4d30a582b7638e31dd674f8789bc5836bae54b68...HEAD -- scripts/sdlc.py plugins/factory/scripts/factory.py tests/test_acceptance.py tests/test_factory_spike.py; head -5 .sdlc/work/605-tests-moved-past-and-phrase-greps/build/round-1.gate.md
Exit: 0
Output:
    index 6aad5914..0b71c08e 100644
    --- a/tests/test_factory_spike.py
    +++ b/tests/test_factory_spike.py
    @@ -558,8 +558,10 @@ def test_a_spike_row_holds_only_names_and_numbers(tmp_path, capsys, monkeypatch)
         [row] = _rows(root)
         assert set(row) == {"seed", "started", "ended", "kept", "base", "figures", "why"}
         assert row["figures"] is None and "sdlc-spike" in row["why"], row
    +    # `why` alone may hold a `/`, the spike's branch; it is held to naming no path on the machine,
    +    # as is the whole row.
         assert "/" not in json.dumps({k: v for k, v in row.items() if k != "why"})
    -    _no_path(row["why"], tmp_path)
    +    _no_path(json.dumps(row), tmp_path)
         figures = {"sessions": 1, "elapsed": 12, "agent": 8, "in": 3, "cache_create": 35,
                    "cache_read": 3500, "out": 35}  # fmt: skip
         real = factory._sdlc
    GATE: PASS

    ## Attempt 1

    Verdict: PASS

### Call 3

Command:
    uv run --group dev pytest tests/test_acceptance.py tests/test_factory_spike.py -q -k "phrase or both_shapes or spike_row" 2>&1 | tail -4
    T=$(mktemp -d); cd $T && git init -q && mkdir -p .sdlc/work/001-x && printf '# x\n\n## Phrase\n\n```sh\ngrep -qF "reopen a draft" README.md\n```\n\n## Joined\n\n```sh\ntr -s "[:space:]" " " < README.md | grep -qF "reopen a draft"\n```\n' > .sdlc/work/001-x/checks.md; uv run --quiet --script <path-to-clone>/.claude/worktrees/605-tests-moved-past-and-phrase-greps/scripts/sdlc.py checks --help 2>&1 | head -8
Exit: 0
Output:
    ....................                                                     [100%]
    20 passed, 86 deselected in 3.93s
    usage: sdlc.py checks [-h] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    options:
      -h, --help  show this help message and exit
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/605-tests-moved-past-and-phrase-greps

### Call 4

Command:
    python3 -I - <<'E'
    import importlib.util,sys
    s=importlib.util.spec_from_file_location("s","scripts/sdlc.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    for c in ["grep -qF 'reopen a draft' README.md","tr -s '[:space:]' ' ' < README.md | grep -qF 'reopen a draft'","grep -q 'a b' f.txt"]:
        print(m._greps_a_phrase(c),c)
    E
Exit: 1
Output:
    Traceback (most recent call last):
      File "<stdin>", line 2, in <module>
      File "<frozen importlib._bootstrap_external>", line 759, in exec_module
      File "<frozen importlib._bootstrap>", line 491, in _call_with_frames_removed
      File "<path-to-clone>/.claude/worktrees/605-tests-moved-past-and-phrase-greps/scripts/sdlc.py", line 74, in <module>
        import frontmatter
    ModuleNotFoundError: No module named 'frontmatter'

### Call 5

Command:
    uv run --group dev python - <<'E'
    import importlib.util
    s=importlib.util.spec_from_file_location("s","scripts/sdlc.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    for c in ["grep -qF 'reopen a draft' README.md","tr -s '[:space:]' ' ' < README.md | grep -qF 'reopen a draft'","grep -q 'a b' f.txt"]:
        print(m._greps_a_phrase(c),c)
    E
Exit: 0
Output:
    True grep -qF 'reopen a draft' README.md
    False tr -s '[:space:]' ' ' < README.md | grep -qF 'reopen a draft'
    False grep -q 'a b' f.txt

