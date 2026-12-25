# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 25b9a353-bbfe-460c-9946-3e0548fc3f63
Task: patch

### Call 1

Command:
    grep -n "sensitive" -B6 -A12 .sdlc/config.toml | sed -n 1,30p; grep -rn "plugins/factory/scripts/train.py\",\?$\|sensitive = \[" tests/*.py | head; grep -rln "check.sh. and the workflows\|scripts/trackers/., .check.sh" docs README.md AGENTS.md .sdlc/*.md 2>/dev/null
Exit: 0
Output:
    41-  "scripts/trackers/",
    42-  "check.sh",
    43-  ".github/workflows/",
    44-  "scripts/closing.py",
    45-  "plugins/factory/scripts/landing.py",
    46-  "plugins/factory/scripts/autopilot.py",
    47-  "plugins/factory/scripts/train.py",
    48-]
    49-# What setup copies into a host: a revert here never reaches a host that already ran setup.
    50-irreversible = ["defaults/", "templates/"]
    tests/round_gate.py:21:    "plugins/factory/scripts/train.py",
    tests/factory_helpers.py:250:LISTED = '[review]\nsensitive = ["src/secret/"]\n'
    tests/test_autopilot.py:1244:        '[review]\nsensitive = ["scripts/closing.py"]\nirreversible = ["db/*.sql"]\n',
    tests/test_autopilot.py:1247:    (root / ".sdlc" / "config.toml").write_text('[review]\nsensitive = ["mine/**"]\n', "utf-8")
    tests/test_factory_agent.py:218:SENSITIVE = '[review]\nsensitive = ["src/auth/"]\n'
    tests/test_factory_depth.py:86:    (root / ".sdlc" / "config.toml").write_text('[review]\nsensitive = ["src/"]\n')
    tests/test_factory_depth.py:107:        "plugins/factory/scripts/train.py",
    tests/test_factory_depth.py:420:    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    tests/test_factory_depth.py:478:    root, folder = _tier1_run(tmp_path, config='[review]\nsensitive = ["src/auth/"]\n')
    tests/test_factory_depth.py:522:    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'

### Call 2

Command:
    sed -n 95,125p tests/test_factory_depth.py
Exit: 0
Output:
            "plugins/factory/scripts/autopilot.py",
            "plugins/factory/scripts/train.py",
        ]
        scripts = ["scripts/sdlc.py", "plugins/factory/scripts/factory.py"]
        for path in (*modules, *scripts):
            assert (ROOT / path).exists(), path
        for n, path in enumerate(modules):
            root = _change(tmp_path / f"module-{n}", config=config)
            _touch(root, path)
            _build_report(root, 1)
            out = _verdicts(root, capsys)
            assert out["depth"] == "full" and path in out["sensitive"], (path, out)
        for n, path in enumerate(scripts):
            root = _change(tmp_path / f"script-{n}", config=config)
            _touch(root, path)
            _build_report(root, 1)
            out = _verdicts(root, capsys)
            assert out["depth"] == "light" and not out["sensitive"], (path, out)
        risky = sdlc.risk_paths([*modules, *scripts], sensitive)
        assert risky == modules, risky

### Call 3

Command:
    cat >> .sdlc/work/565-remote-round-gate/checks.md <<'EOF'

    ## The remote gate's helper gets the deep review

    D1: a path in `[review] sensitive`, which only an edit back could remove.

    ```sh
    uv run --quiet --group dev python -c 'import sys, tomllib; listed = tomllib.load(open(".sdlc/config.toml", "rb"))["review"]["sensitive"]; sys.exit(0 if "tests/remote_gate.py" in listed else 1)'
    ```
    EOF
    uv run --quiet --group dev python -c 'import sys, tomllib; listed = tomllib.load(open(".sdlc/config.toml", "rb"))["review"]["sensitive"]; sys.exit(0 if "tests/remote_gate.py" in listed else 1)'; echo "exit=$?"
Exit: 75
Output:
    565-remote-round-gate: the machine's slots stayed short for 303s, so the command didn't run

### Call 4

Command:
    cat >> .sdlc/work/565-remote-round-gate/checks.md <<'EOF'

    ## The remote gate's helper gets the deep review

    D1: a path in `[review] sensitive`, which only an edit back could remove.

    ```sh
    uv run --quiet --group dev python -c 'import sys, tomllib; listed = tomllib.load(open(".sdlc/config.toml", "rb"))["review"]["sensitive"]; sys.exit(0 if "tests/remote_gate.py" in listed else 1)'
    ```
    EOF
    uv run --quiet --group dev python -c 'import sys, tomllib; listed = tomllib.load(open(".sdlc/config.toml", "rb"))["review"]["sensitive"]; sys.exit(0 if "tests/remote_gate.py" in listed else 1)'; echo "exit=$?"
Exit: 75
Output:
    565-remote-round-gate: the machine's slots stayed short for 303s, so the command didn't run

### Call 5

Command:
    uv run --quiet --group dev python -c 'import sys, tomllib; listed = tomllib.load(open(".sdlc/config.toml", "rb"))["review"]["sensitive"]; sys.exit(0 if "tests/remote_gate.py" in listed else 1)'
Exit: 1
Output:

### Call 6

Command:
    uv run --quiet --group dev python -c 'import sys, tomllib; listed = tomllib.load(open(".sdlc/config.toml", "rb"))["review"]["sensitive"]; sys.exit(0 if "tests/remote_gate.py" in listed else 1)'
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    grep -rn "scripts/trackers/\`\|\"check.sh\"\|sensitive.*check\.sh\|check\.sh.*sensitive" README.md AGENTS.md docs .sdlc/SDLC.md .sdlc/REVIEW.md .sdlc/PRODUCT.md tests/remote_gate.py
Exit: 0
Output:
    docs/CONTRIBUTING.md:437:| `scripts/trackers/` | one module per tracker, loaded by path only when `archive.target` names it |

### Call 8

Command:
    grep -n "^def test.*" tests/test_factory_depth.py | sed -n '/sensitive\|modules/p' | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    grep -n "^def test" tests/test_factory_depth.py | awk -F: '$1 < 95' | tail -2
Exit: 0
Output:
    84:def test_the_sensitive_list_is_the_base_branch_s_not_the_change_s(tmp_path, capsys) -> None:
    92:def test_the_landing_code_is_reviewed_in_depth(tmp_path, capsys) -> None:

### Call 10

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider -n 1 tests/test_factory_depth.py::test_the_landing_code_is_reviewed_in_depth tests/test_remote_gate.py tests/test_config_resolution.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 83%]
    ..............                                                           [100%]
    86 passed in 26.11s

### Call 11

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    491 files already formatted

