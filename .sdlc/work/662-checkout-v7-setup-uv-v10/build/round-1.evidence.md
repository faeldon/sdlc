# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4750c49b-d904-42cb-8abc-33823d676d06
Task: build

### Call 1

Command:
    ls .sdlc/work/662-checkout-v7-setup-uv-v10 && cat .sdlc/work/662-checkout-v7-setup-uv-v10/*.md && git status --short && ls .github/workflows && grep -rn "checkout@\|setup-uv@" .github tests | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_remote_gate.py:130:    "Run actions/checkout@11d5960a326750d5838078e36cf38b85af677262",
    tests/test_remote_gate.py:131:    "Run astral-sh/setup-uv@d0cc045d04ccac9d8b7881df0226f9e82c39688e",
    tests/test_remote_gate.py:138:    "Post Run actions/checkout@11d5960a326750d5838078e36cf38b85af677262",
    tests/test_ci.py:51:        "  - uses: actions/checkout@v4\n"
    tests/test_ci.py:52:        "  - uses: actions/checkout@main\n"
    tests/test_ci.py:53:        "  - uses: actions/checkout@11d5960\n"
    tests/test_ci.py:54:        f"  - uses: actions/checkout@{sha}\n"
    tests/test_ci.py:55:        f"  - uses: actions/checkout@{sha} # v4.4.0\n"
    tests/test_ci.py:56:        f'  - uses: "actions/checkout@{sha}" # v4.4.0\n'
    tests/test_ci.py:57:        f"  - uses: 'actions/checkout@{sha}' # v4.4.0\n"
    tests/test_ci.py:58:        '  - uses: "actions/checkout@v4"\n'
    tests/test_ci.py:59:        "  - uses: 'actions/checkout@main'\n"
    tests/test_ci.py:60:        f"  - uses: \"actions/checkout@{sha}' # v4.4.0\n"
    tests/test_ci.py:64:        "- uses: actions/checkout@v4",
    tests/test_ci.py:65:        "- uses: actions/checkout@main",
    tests/test_ci.py:66:        "- uses: actions/checkout@11d5960",
    tests/test_ci.py:67:        f"- uses: actions/checkout@{sha}",
    tests/test_ci.py:68:        '- uses: "actions/checkout@v4"',
    tests/test_ci.py:69:        "- uses: 'actions/checkout@main'",
    tests/test_ci.py:70:        f"- uses: \"actions/checkout@{sha}' # v4.4.0",

### Call 2

Command:
    cat tests/test_ci.py && cat .github/workflows/check.yml && cat .github/workflows/gate.yml && sed -n 115,150p tests/test_remote_gate.py
Exit: 0
Output:
        "Run astral-sh/setup-uv@d0cc045d04ccac9d8b7881df0226f9e82c39688e",
        "Run git config --global user.name ci && git config --global user.email ci@example.com",
        "Run uv sync --group dev",
        "playwright install",
        "ruff check",
        "ruff format --check",
        "pytest",
        "Post Run actions/checkout@11d5960a326750d5838078e36cf38b85af677262",
        "Complete job",
    ]


    def _job(shard: int, failing: str | None = None, **fields) -> dict:
        """A job as `gh run view --json jobs` gives it, every step a success but `failing`, which
        fails, and the gate steps after it, which are skipped."""
        steps, after = [], False
        for number, name in enumerate(STEP_NAMES, 1):
            conclusion = "success"
            if name == failing:
                conclusion, after = "failure", True

### Call 3

Command:
    python3 - <<'EOF'
    p='tests/test_ci.py'
    s=open(p).read()
    s+='''

    def test_two_pins_of_one_action_are_refused() -> None:
        old, new = "1" * 40, "2" * 40
        texts = {
            "check.yml": f"  - uses: actions/checkout@{new} # v7.0.1\\n"
            f"  - uses: astral-sh/setup-uv@{old} # v10.4.2\\n",
            "gate.yml": f"  - uses: actions/checkout@{old} # v4.4.0\\n"
            f"  - uses: astral-sh/setup-uv@{old} # v10.4.2\\n"
            "  - uses: ./.github/actions/local\\n",
        }
        assert split_pins(texts) == {
            "actions/checkout": {f"{new} (check.yml)", f"{old} (gate.yml)"}
        }


    def test_each_action_is_pinned_to_one_commit_across_the_workflows() -> None:
        texts = {p.name: p.read_text(encoding="utf-8") for p in workflow_files(WORKFLOWS)}
        assert split_pins(texts) == {}
    '''
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_ci.py 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_ci.py:103: NameError
    =========================== short test summary info ============================
    FAILED tests/test_ci.py::test_two_pins_of_one_action_are_refused - NameError:...
    FAILED tests/test_ci.py::test_each_action_is_pinned_to_one_commit_across_the_workflows
    2 failed, 3 passed in 0.04s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_ci.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .....                                                                    [100%]
    5 passed in 0.02s

### Call 5

Command:
    python3 - <<'EOF'
    p='.github/workflows/check.yml'
    s=open(p).read()
    s=s.replace("actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4.4.0","actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1")
    s=s.replace("      - uses: astral-sh/setup-uv@d0cc045d04ccac9d8b7881df0226f9e82c39688e # v6.8.0\n","      - uses: astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951 # v10.4.2\n        with:\n          prune-cache: true\n")
    open(p,'w',newline="\n").write(s)
    EOF
    git diff --stat; uv run --group dev pytest -q tests/test_ci.py 2>&1 | grep -E "assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
     .github/workflows/check.yml | 12 ++++++++----
     tests/test_ci.py            | 42 ++++++++++++++++++++++++++++++++++++++++++
     2 files changed, 50 insertions(+), 4 deletions(-)
    >       assert split_pins(texts) == {}
    E       AssertionError: assert {'actions/che... (gate.yml)'}} == {}
    1 failed, 4 passed in 0.03s

### Call 6

Command:
    python3 - <<'EOF'
    p='.github/workflows/gate.yml'
    s=open(p).read()
    s=s.replace("actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4.4.0","actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1")
    s=s.replace("astral-sh/setup-uv@d0cc045d04ccac9d8b7881df0226f9e82c39688e # v6.8.0\n        with:\n          enable-cache: true\n","astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951 # v10.4.2\n        with:\n          enable-cache: true\n          prune-cache: true\n")
    open(p,'w',newline="\n").write(s)
    p='tests/test_remote_gate.py'
    s=open(p).read()
    s=s.replace("11d5960a326750d5838078e36cf38b85af677262","3d3c42e5aac5ba805825da76410c181273ba90b1").replace("d0cc045d04ccac9d8b7881df0226f9e82c39688e","36300bab3f61b84e19f32b6bd26b7897f3c7e951")
    open(p,'w',newline="\n").write(s)
    EOF
    git diff .github/workflows/gate.yml tests/test_remote_gate.py; git grep -n "11d5960a\|d0cc045d\|v4.4.0\|v6.8.0" -- . ':!.sdlc/work'; uv run --group dev pytest -q tests/test_ci.py tests/test_remote_gate.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
         "Run git config --global user.name ci && git config --global user.email ci@example.com",
         "Run uv sync --group dev",
         "playwright install",
         "ruff check",
         "ruff format --check",
         "pytest",
    -    "Post Run actions/checkout@11d5960a326750d5838078e36cf38b85af677262",
    +    "Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1",
         "Complete job",
     ]

    tests/test_ci.py:71:    sha = "11d5960a326750d5838078e36cf38b85af677262"
    tests/test_ci.py:78:        f"  - uses: actions/checkout@{sha} # v4.4.0\n"
    tests/test_ci.py:79:        f'  - uses: "actions/checkout@{sha}" # v4.4.0\n'
    tests/test_ci.py:80:        f"  - uses: 'actions/checkout@{sha}' # v4.4.0\n"
    tests/test_ci.py:83:        f"  - uses: \"actions/checkout@{sha}' # v4.4.0\n"
    tests/test_ci.py:93:        f"- uses: \"actions/checkout@{sha}' # v4.4.0",
    tests/test_ci.py:115:        "gate.yml": f"  - uses: actions/checkout@{old} # v4.4.0\n"
    ........................................................................ [100%]
    144 passed in 68.80s (0:01:08)

### Call 7

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_two_pins_of_one_action_are_refused 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {} == {'actions/che...(check.yml)'}}
    E
    E         Right contains 1 more item:
    E         {'actions/checkout': {'1111111111111111111111111111111111111111 (gate.yml)',

### Call 8

Command:
    sh -ec "$(awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/662-checkout-v7-setup-uv-v10/checks.md)" && echo CHECKS-OK; uv run --group dev ruff check tests/test_ci.py tests/test_remote_gate.py && uv run --group dev ruff format --check tests/test_ci.py tests/test_remote_gate.py; uv run --group dev pytest -q tests/test_ci.py 2>&1 | tail -1; git grep -n "v4.4.0\|v6.8.0\|prune-cache" -- README.md docs
Exit: 0
Output:
    CHECKS-OK
    All checks passed!
    unformatted: File would be reformatted
       --> tests/test_ci.py:119:34
        |
    118 |     }
        -     assert split_pins(texts) == {
        -         "actions/checkout": {f"{new} (check.yml)", f"{old} (gate.yml)"}
        -     }
    119 +     assert split_pins(texts) == {"actions/checkout": {f"{new} (check.yml)", f"{old} (gate.yml)"}}
    120 |
        |

    1 file would be reformatted, 1 file already formatted
    5 passed in 0.02s

### Call 9

Command:
    uv run --group dev ruff format tests/test_ci.py && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 662 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    1 file reformatted
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    [This command modified 1 file you've previously read: tests/test_ci.py. Call Read before editing.]

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 662 2>&1 | grep -iE "passed|failed|green|red|ok|skip|already" | head -10; git status --short
Exit: 0
Output:
    662-checkout-v7-setup-uv-v10: this code already passed an earlier check (2026-12-28T10:12:33Z), which the round's snapshot takes as its gate; nothing ran
     M .github/workflows/check.yml
     M .github/workflows/gate.yml
     M tests/test_ci.py
     M tests/test_remote_gate.py
    ?? .sdlc/work/662-checkout-v7-setup-uv-v10/

