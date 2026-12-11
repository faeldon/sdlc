# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: eafe5cf3-c8a8-4ff9-be51-29ebf5f5ca9d
Task: review

### Call 1

Command:
    cd .sdlc/work/332-host-commands-without-plugin-env && ls -R . && git -C ../../.. log --oneline -8 && git -C ../../.. status --short
Exit: 0
Output:
    9842970c Close 330-agents-shell-on-windows
    0744e9d0 Factory agents get a shell on Windows when PowerShell is the primary shell
    ff6a2f40 File 2026-12-10-11
    6e8755e7 Close 327-round-selector-runs-script
    c8015fc5 The round gate runs a script's process tests only when a test really starts one
    50702519 Close 328-escapes-read-against-reviews
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/closing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M scripts/trackers/command.py
     M tests/test_adoption.py
     M tests/test_autopilot.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
     M tests/test_windows.py
    ?? .sdlc/work/332-host-commands-without-plugin-env/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/332-host-commands-without-plugin-env && git diff
Exit: 0
Output:
     table bound every step. A builder report and a behaviour check end with `## Evidence`, citing
     the commands their claims rest on, which `evidence_problems()` alone judges against the record
     `agent` writes from the session's own stream (`build/*.evidence.md`, vouched), never the reply's
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index caf39f26..8ab3ed42 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -277,6 +277,21 @@ says. A missing file, one that won't parse, or no file naming the factory reads
     nothing to find it. A factory loaded with `claude --plugin-dir` writes no settings, so it isn't
     found, and intent asks its question as it does without one.

    +### The environment a host's command gets
    +
    +Every host command the plugin runs (the gate's check and build, `accept`'s checks, the cases'
    +`scope` and `run`, `close_cleanup`, release's `after_bump`, `prepare` and `publish`, the lookup and
    +`archive.command`, the worktree setup and `[ui]`'s commands) and every agent session the factory
    +starts gets the environment the plugin was started in, minus the plugin's own virtual
    +environment: the `VIRTUAL_ENV` naming it and every `PATH` entry inside it. `uv run --script` puts
    ...
    </persisted-output>

### Call 3

Command:
    grep -n "portable\|^pytestmark" tests/test_windows.py | head; ls .sdlc/work/332-host-commands-without-plugin-env; sed -n 1,20p plugins/factory/scripts/factory.py; grep -n "def cmd_gate\|def _gate_step\|def _run_check" -A40 plugins/factory/scripts/factory.py | head -150; sed -n 1,80p tests/test_hand_gate.py; grep -n "def _base_check\|def repo\b" -A30 tests/test_hand_gate.py
Exit: 0
Output:
    97-    _write(root / ".sdlc" / "work" / NAME / "intent.md", INTENT)
    98-    _git(root, "add", "-A")
    99-    _git(root, "commit", "-q", "-m", "intent")
    100-    _write(root / "src" / "app.py", "x = 2\n")
    101-    return root
    102-
    103-
    104-def _folder(root: Path) -> Path:
    105-    return root / ".sdlc" / "work" / NAME
    106-
    107-
    108-# ---------------------------------------------------------------- the build (R6)
    109-
    110-
    111-@pytest.mark.portable
    112-def test_the_build_hash_is_stable_and_survives_committing_the_work(repo) -> None:
    113-    first = sdlc.hand_build(repo, "main")
    114-    assert len(first) == 16 and int(first, 16) >= 0
    115-    assert sdlc.hand_build(repo, "main") == first
    116-    _git(repo, "add", "-A")

### Call 4

Command:
    S="${TMPDIR:-/tmp}/behaviour-332" && mkdir -p "$S" && cat > "$S/e2e.sh" <<'EOF'
    #!/bin/sh
    # usage: e2e.sh <plugin-dir> <fresh-scratch-dir>
    set -u
    P="$1"; W="$2"
    mkdir -p "$W/bin" "$W/host"
    printf '#!/bin/sh\necho the-persons-python\n' > "$W/bin/python"; chmod +x "$W/bin/python"
    export PATH="$W/bin:$PATH"; unset VIRTUAL_ENV
    cd "$W/host" || exit 1
    git init -q -b main
    mkdir -p .sdlc
    cat > .sdlc/config.toml <<'CFG'
    [git]
    base = "main"
    [commands]
    check = 'python; command -v python; echo "VENV=${VIRTUAL_ENV-unset}"; echo "$PATH" > "$PATHOUT"'
    CFG
    echo '.claude/worktrees/' > .gitignore
    git add -A; git commit -q -m init
    export PATHOUT="$W/seen.path"
    echo "$PATH" > "$W/person.path"
    uv run --quiet --script "$P/scripts/sdlc.py" new check-python --tier 1 --worktree >/dev/null
    cd .claude/worktrees/001-check-python || exit 1
    F=.sdlc/work/001-check-python
    printf '# Checks\n\n> checks\n\n## python\n\nx\n\n```sh\npython; command -v python; echo "VENV=${VIRTUAL_ENV-unset}"\n```\n' > $F/checks.md
    echo "== accept"; uv run --quiet --script "$P/scripts/sdlc.py" accept 001
    echo "== hand gate"; uv run --quiet --script "$P/scripts/sdlc.py" gate 001 >/dev/null; echo "exit $?"
    grep -hE '^(Verdict|Exit|Python):|^    ' $F/build/*.gate.md
    echo "hand gate PATH vs person's:"; diff "$W/person.path" "$W/seen.path" && echo identical
    rm -rf $F/build; mkdir -p $F/build; echo 'Built.' > $F/build/round-1.md
    echo "== factory gate"; uv run --quiet --script "$P/plugins/factory/scripts/factory.py" gate 001; echo "exit $?"
    grep -hE '^(Verdict|Exit|Python):|^    ' $F/build/round-1.gate.md
    echo "factory gate PATH vs person's:"; diff "$W/person.path" "$W/seen.path" && echo identical
    echo "== factory check"; uv run --quiet --script "$P/plugins/factory/scripts/factory.py" check; echo "exit $?"
    echo "factory check PATH vs person's:"; diff "$W/person.path" "$W/seen.path" && echo identical
    EOF
    echo "$S"
Exit: 0
Output:
    <tmp>//behaviour-332

### Call 5

Command:
    S="${TMPDIR:-/tmp}/behaviour-332" && sh "$S/e2e.sh" "$PWD" "$(mktemp -d "$S/after.XXXXXX")"
Exit: 0
Output:
      "slot": 0,
      "tree": "unchanged",
      "scope": "full",
      "to": ".sdlc/work/001-check-python/build/round-1.gate.md"
    }
    exit 0
    Verdict: PASS
    Exit: 0
    Python: <tmp>//behaviour-332/after.7HeT97/bin/python
        the-persons-python
        <tmp>//behaviour-332/after.7HeT97/bin/python
        VENV=unset
    factory gate PATH vs person's:
    identical
    == factory check
    usage: factory.py check [-h] id
    factory.py check: error: the following arguments are required: id
    exit 2
    factory check PATH vs person's:
    identical

### Call 6

Command:
    S="${TMPDIR:-/tmp}/behaviour-332" && sed -i '' -e 's#\$F/build/\*\.gate\.md#$F/build/gate.md#' -e 's#factory.py" check;#factory.py" check 001;#' "$S/e2e.sh"
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    S="${TMPDIR:-/tmp}/behaviour-332" && sh "$S/e2e.sh" "$PWD" "$(mktemp -d "$S/after.XXXXXX")"
Exit: 0
Output:
      "tree": "unchanged",
      "scope": "full",
      "to": ".sdlc/work/001-check-python/build/round-1.gate.md"
    }
    exit 0
    Verdict: PASS
    Exit: 0
    Python: <tmp>//behaviour-332/after.rseMV0/bin/python
        the-persons-python
        <tmp>//behaviour-332/after.rseMV0/bin/python
        VENV=unset
    factory gate PATH vs person's:
    identical
    == factory check
    the-persons-python
    <tmp>//behaviour-332/after.rseMV0/bin/python
    VENV=unset
    exit 0
    factory check PATH vs person's:
    identical

### Call 8

Command:
    S="${TMPDIR:-/tmp}/behaviour-332" && mkdir -p "$S/before-src" && git archive -o "$S/before.tar" HEAD scripts plugins templates defaults guide .claude-plugin && tar -xf "$S/before.tar" -C "$S/before-src"
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    S="${TMPDIR:-/tmp}/behaviour-332" && sh "$S/e2e.sh" "$S/before-src" "$(mktemp -d "$S/before.XXXXXX")"
Exit: 1
Output:
    }
    exit 0
    Verdict: PASS
    Exit: 0
        <home>/.cache/uv/environments-v2/factory-dd8538198f0ef6bc/bin/python
        VENV=<home>/.cache/uv/environments-v2/factory-dd8538198f0ef6bc
    factory gate PATH vs person's:
    1c1
    < <tmp>//behaviour-332/before.czRQ1q/bin:<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin:<home>/.local/share/mise/installs/node/lts/bin:<home>/.local/sha
    ---
    > <home>/.cache/uv/environments-v2/factory-dd8538198f0ef6bc/bin:<tmp>//behaviour-332/before.czRQ1q/bin:<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin:/Users/jafae
    == factory check
    <home>/.cache/uv/environments-v2/factory-dd8538198f0ef6bc/bin/python
    VENV=<home>/.cache/uv/environments-v2/factory-dd8538198f0ef6bc
    exit 0
    factory check PATH vs person's:
    1c1
    < <tmp>//behaviour-332/before.czRQ1q/bin:<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin:<home>/.local/share/mise/installs/node/lts/bin:<home>/.local/sha
    ---
    > <home>/.cache/uv/environments-v2/factory-dd8538198f0ef6bc/bin:<tmp>//behaviour-332/before.czRQ1q/bin:<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin:/Users/jafae

### Call 10

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py -k "host_env" tests/test_modules.py::test_every_core_host_command_gets_host_env tests/test_modules.py::test_the_docs_point_to_the_parking_module
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed, 239 deselected in 0.58s

### Call 11

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_autopilot.py::test_child_env_leaves_out_the_plugins_environment tests/test_autopilot.py::test_sdlc_runs_without_the_factorys_environment tests/test_autopilot.py::test_child_env_drops_the_markers_and_sets_the_share tests/test_hand_gate.py::test_the_record_names_the_python_the_check_finds tests/test_hand_gate.py::test_a_path_with_no_python_says_so tests/test_hand_gate.py::test_the_record_is_the_factorys_shape_line_for_line tests/test_adoption.py::test_a_host_command_finds_the_persons_python
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed in 2.05s

### Call 12

Command:
    git status --short
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/closing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M scripts/trackers/command.py
     M tests/test_adoption.py
     M tests/test_autopilot.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
     M tests/test_windows.py
    ?? .sdlc/work/332-host-commands-without-plugin-env/

### Call 13

Command:
    rm -rf "${TMPDIR:-/tmp}/behaviour-332"
Exit: 0
Output:
    (Bash completed with no output)

