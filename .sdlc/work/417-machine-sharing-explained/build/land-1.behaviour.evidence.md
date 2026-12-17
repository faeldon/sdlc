# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3ced7954-972d-4222-a312-72b8eb8d6ac3
Task: land-review

### Call 1

Command:
    cd .sdlc/work/417-machine-sharing-explained && ls; cat intent.md | head -60; git diff 08409ac1a725fb02334f0048c8bed69ead50f768...HEAD --stat
Exit: 0
Output:
     .sdlc/work/417-machine-sharing-explained/intent.md |  86 +++++++++
     .sdlc/work/417-machine-sharing-explained/plan.md   |  35 ++++
     .../reviews/round-1/behaviour.md                   |  27 +++
     .../reviews/round-1/code.md                        |  14 ++
     .../reviews/round-1/docs.md                        |  15 ++
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../417-machine-sharing-explained/runs/costs.jsonl |   5 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   2 +
     .../runs/machine-use.jsonl                         |  25 +++
     .../runs/machine-waits.jsonl                       |  34 ++++
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../417-machine-sharing-explained/runs/step.md     |   6 +
     docs/REFERENCE.md                                  |   3 +-
     plugins/factory/MACHINE.md                         | 201 +++++++++++++++++++++
     plugins/factory/README.md                          |   4 +-
     29 files changed, 1063 insertions(+), 2 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/417-machine-sharing-explained && cat .sdlc/work/417-machine-sharing-explained/checks.md; git diff 08409ac1a725fb02334f0048c8bed69ead50f768...HEAD -- docs plugins/factory/README.md; tail -30 .sdlc/work/417-machine-sharing-explained/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/417-machine-sharing-explained/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    for f in $(grep -o '`[A-Za-z_][A-Za-z0-9_]*()`' plugins/factory/MACHINE.md | tr -d '`()' | sort -u); do grep -q "def $f(" plugins/factory/scripts/*.py scripts/sdlc.py || echo "missing $f"; done; grep -o '](\([^)]*\))' plugins/factory/MACHINE.md | sort -u | head -30; grep -rn "MACHINE" tests | head
Exit: 0
Output:
    ](../../docs/REFERENCE.md)
    ](README.md)
    tests/conftest.py:120:    agent it starts `SDLC_MACHINE_HELD`, and a `check` a test runs would count it. A test that
    tests/conftest.py:122:    monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)
    tests/test_gate_queue.py:825:    assert factory.MACHINE_READING in names and "machine-waits.jsonl" in names
    tests/test_gate_queue.py:828:    assert not (folder / factory.MACHINE_WAITS).exists() and _tickets(root) == []
    tests/test_gate_queue.py:870:    [row] = [json.loads(ln) for ln in (folder / factory.MACHINE_WAITS).read_text().splitlines()]
    tests/test_archive.py:2646:MACHINE_WAITS = (
    tests/test_archive.py:2663:             **ROUND_GATES, "runs/machine-waits.jsonl": MACHINE_WAITS}  # fmt: skip
    tests/test_archive.py:3259:MACHINE = {"cores": 8, "mem_gb": 16, "arch": "arm64"}
    tests/test_archive.py:3267:    monkeypatch.setattr(sdlc.closing, "machine_facts", lambda: dict(MACHINE))
    tests/test_archive.py:3268:    want = sdlc.metrics.machine_trailer(MACHINE)

### Call 4

Command:
    grep -o '`waiting for[^`]*`\|`[a-z ]*busy`\|`slots full`\|`memory pressure`' plugins/factory/MACHINE.md | sort -u | while read -r l; do w=$(echo "$l" | tr -d '`' | cut -c1-20); grep -q -- "$w" plugins/factory/scripts/factory.py scripts/sdlc.py || echo "absent: $w"; done; ls plugins/factory/README.md; grep -n "runs/machine-use\|Sdlc-Use" plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
    absent: waiting for …
    plugins/factory/README.md

### Call 5

Command:
    grep -rln "machine-use" plugins scripts | head; grep -rn "Sdlc-Use" scripts/metrics.py | head -2
Exit: 0
Output:
    plugins/factory/MACHINE.md
    plugins/factory/scripts/factory.py
    plugins/factory/README.md
    scripts/metrics.py
    scripts/factory_records.py
    scripts/metrics.py:198:    use_trailers(by_step)                         -> [line]    `Sdlc-Use`, one per step
    scripts/metrics.py:202:from the operating system's accounting, `getrusage(RUSAGE_CHILDREN)`. `Sdlc-Use: <step> runs=<n>

