# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 86feacc5-1a90-4298-bcae-7cb19d40d4fd
Task: land-review

### Call 1

Command:
    W=.sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once; ls $W $W/build $W/reviews; git diff --stat 2d58e47aeca64e13300ff7de0f5cf916f5263eb0...HEAD
Exit: 0
Output:
     .../runs/arbiter.sessions                          |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |  10 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  83 +++
     .../runs/machine-waits.jsonl                       |  46 ++
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/step.md                                   |   6 +
     docs/REFERENCE.md                                  |   4 +-
     plugins/factory/agents/approver.md                 |   5 +-
     plugins/factory/agents/arbiter.md                  |   5 +
     plugins/factory/scripts/factory.py                 |  43 +-
     scripts/metrics.py                                 |  27 +-
     tests/test_factory_seed.py                         |   2 +
     tests/test_metrics.py                              |  49 +-
     tests/test_skills.py                               |  16 +
     43 files changed, 2142 insertions(+), 22 deletions(-)

### Call 2

Command:
    git diff 2d58e47aeca64e13300ff7de0f5cf916f5263eb0...HEAD -- docs plugins scripts tests
Exit: 0
Output:
    +STOP_NIT = (
    +    "A nit that says a later run would stop on it (a reply a mend can't fix, or a refusal a later "
    +    "step would hit) is never minor: it is carried to `notes.md`, at least as a seed."
    +)
    +
    +
    +def test_a_nit_that_predicts_a_stop_is_never_minor() -> None:
    +    """423: the approver and the arbiter say, in the same words, that a nit predicting a stopped
    +    run is carried to `notes.md`; the approver never files it as a nit or drops it."""
    +    for name in ("approver", "arbiter"):
    +        flat = " ".join((FACTORY / "agents" / f"{name}.md").read_text(encoding="utf-8").split())
    +        assert STOP_NIT in flat, name
    +    flat = " ".join((FACTORY / "agents" / "approver.md").read_text(encoding="utf-8").split())
    +    assert "never `→ nit:` or `→ dropped:`" in flat
    +
    +
     def test_the_approver_gives_every_reason_a_line_with_its_kind() -> None:
         """145 R1: every reason the approver escalates for is a line of its own with a kind: an open
         ledger line by its id or its `- ESCALATED: D<n>:` line, else `gate:` or `look:`."""

### Call 3

Command:
    ls .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/checks.md 2>&1; cat .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/decisions.md .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/build/land-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of wha

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_metrics.py -k "shell_edit_is_known or powershell_alias_writes_only or alias_counts_as_a_write or powershell_call_is_counted" tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed, 214 deselected in 0.66s

### Call 5

Command:
    uv run --group dev pytest -v -p no:cacheprovider tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor
Exit: 0
Output:
    ============================= test session starts ==============================
    platform darwin -- Python 3.12.10, pytest-9.1.1, pluggy-1.7.0 -- <path-to-clone>/.claude/worktrees/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/.venv/bin/python
    rootdir: <path-to-clone>/.claude/worktrees/423-stopping-nits-carried-powershell-writes-counted-nits-read-once
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    collecting ... collected 2 items

    tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start PASSED [ 50%]
    tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor PASSED [100%]

    ============================== 2 passed in 2.79s ===============================

### Call 6

Command:
    uv run --group dev python -B -c "
    import importlib.util as u
    s = u.spec_from_file_location('m', 'scripts/metrics.py'); m = u.module_from_spec(s); s.loader.exec_module(m)
    for tool, c in [('PowerShell', 'Set-Content a.py x'), ('PowerShell', '\"x\" | Out-File a.txt'), ('PowerShell', 'Add-Content a.txt x'), ('PowerShell', 'New-Item -ItemType File a.txt'), ('PowerShell', 'New-Item -ItemType Directory build'), ('PowerShell', 'ac a.txt x'), ('PowerShell', 'ni a.txt'), ('PowerShell', 'Get-Content a.py'), ('Bash', 'ac -p'), ('Bash', 'ni --version')]:
        print(tool, repr(c), m._shell(c, None, tool)[0])
    "
Exit: 0
Output:
    PowerShell 'Set-Content a.py x' True
    PowerShell '"x" | Out-File a.txt' True
    PowerShell 'Add-Content a.txt x' True
    PowerShell 'New-Item -ItemType File a.txt' True
    PowerShell 'New-Item -ItemType Directory build' False
    PowerShell 'ac a.txt x' True
    PowerShell 'ni a.txt' True
    PowerShell 'Get-Content a.py' False
    Bash 'ac -p' False
    Bash 'ni --version' False

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_guard.py
Exit: 0
Output:
    ........................................................................ [ 63%]
    ..........................................                               [100%]
    114 passed in 0.89s

### Call 8

Command:
    git status --porcelain
Exit: 75
Output:
    423-stopping-nits-carried-powershell-writes-counted-nits-read-once: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 9

Command:
    git status --porcelain
Exit: 0
Output:
     M .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/runs/land-step.md
     M .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/runs/land-times.jsonl
     M .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/runs/machine-use.jsonl
     M .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/runs/machine-waits.jsonl
     M .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/build/land-1.gate.md

