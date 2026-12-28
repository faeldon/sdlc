# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c54d4b09-d731-4d84-a841-ca07a2708a34
Task: review

### Call 1

Command:
    cd .sdlc/work/662-checkout-v7-setup-uv-v10 && ls . build; cat intent.md; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1) HEAD | tail -20
Exit: 0
Output:
    grep -cF 'actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1' .github/workflows/check.yml | grep -qx 2
    grep -cF 'actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1' .github/workflows/gate.yml | grep -qx 1
    grep -cF 'astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951 # v10.4.2' .github/workflows/check.yml | grep -qx 2
    grep -cF 'astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951 # v10.4.2' .github/workflows/gate.yml | grep -qx 1
    grep -cE '11d5960a|d0cc045d' .github/workflows/check.yml | grep -qx 0
    grep -cE '11d5960a|d0cc045d' .github/workflows/gate.yml | grep -qx 0
    ```

    ## Each setup-uv step prunes its cache

    setup-uv v9 turned `prune-cache` off by default; only removing the line could turn it off again.

    ```sh
    grep -cF 'prune-cache: true' .github/workflows/check.yml | grep -qx 2
    grep -cF 'prune-cache: true' .github/workflows/gate.yml | grep -qx 1
    ```
     .sdlc/config.toml   |  2 ++
     .sdlc/setup.json    |  4 ++--
     .sdlc/work/inbox.md | 33 +++++++++++++++++++++++++++++++++
     3 files changed, 37 insertions(+), 2 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/662-checkout-v7-setup-uv-v10 && git status --short | head; git log --oneline -3; grep -n -A3 -E 'checkout@|setup-uv@' .github/workflows/*.yml; grep -rn -E '11d5960a|d0cc045d' .github tests | head; git diff HEAD~1 --stat | tail -8
Exit: 0
Stages: 0 0
Output:
    .github/workflows/check.yml:41:      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    .github/workflows/check.yml:42:      - uses: astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951 # v10.4.2
    .github/workflows/check.yml-43-        with:
    .github/workflows/check.yml-44-          prune-cache: true
    .github/workflows/check.yml-45-      - run: git config --global user.name ci && git config --global user.email ci@example.com
    .github/workflows/gate.yml:55:      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    .github/workflows/gate.yml-56-        with:
    .github/workflows/gate.yml-57-          ref: ${{ env.REF }}
    .github/workflows/gate.yml-58-          persist-credentials: <redacted>
    .github/workflows/gate.yml:59:      - uses: astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951 # v10.4.2
    .github/workflows/gate.yml-60-        with:
    .github/workflows/gate.yml-61-          enable-cache: true
    .github/workflows/gate.yml-62-          prune-cache: true
    tests/test_ci.py:71:    sha = "11d5960a326750d5838078e36cf38b85af677262"
     .github/workflows/check.yml | 12 ++++++++----
     .github/workflows/gate.yml  |  5 +++--
     .sdlc/work/inbox.md         | 11 +++++++++++
     tests/test_ci.py            | 40 ++++++++++++++++++++++++++++++++++++++++
     tests/test_remote_gate.py   |  6 +++---
     5 files changed, 65 insertions(+), 9 deletions(-)

### Call 3

Command:
    sed -n 55,120p tests/test_ci.py; uv run --group dev pytest tests/test_ci.py -q -p no:cacheprovider 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    def test_every_action_is_pinned_to_a_commit() -> None:
        workflows = workflow_files(WORKFLOWS)
        assert workflows
        found = {p.name: unpinned(p.read_text(encoding="utf-8")) for p in workflows}
        assert all(not lines for lines in found.values()), found


    def test_two_pins_of_one_action_are_refused() -> None:
        old, new = "1" * 40, "2" * 40
        texts = {
            "check.yml": f"  - uses: actions/checkout@{new} # v7.0.1\n"
            f"  - uses: astral-sh/setup-uv@{old} # v10.4.2\n",
            "gate.yml": f"  - uses: actions/checkout@{old} # v4.4.0\n"
            f"  - uses: astral-sh/setup-uv@{old} # v10.4.2\n"
            "  - uses: ./.github/actions/local\n",
        }
        assert split_pins(texts) == {"actions/checkout": {f"{new} (check.yml)", f"{old} (gate.yml)"}}

    .....                                                                    [100%]
    5 passed in 0.03s

