# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bcdfbb66-a986-44c4-9ca5-f07bba8ad959
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/423-stopping-nits-carried-powershell-writes-counted-nits-read-once; F=.sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once; ls $F $F/build $F/reviews/*; cat $F/intent.md $F/decisions.md $F/checks.md; git log --oneline -8; git status --short; echo $SDLC_CPUS
Exit: 0
Output:
      - WHY: the approver can't write `notes.md`, and its `- UNDONE:` lines cover only items already there, so escalating is the only way it can make sure the nit is carried
    cat: .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/checks.md: No such file or directory
    e2058c41 Close 419-a-reviewer-that-could-not-run-is-asked-again
    55c53086 A reviewer that couldn't run is asked again, never a dead stop
    80d5ce87 Close 410-say-one-thing-about-each-small-reading
    889628c1 A missing serves: line, the tracker's refusal and a command written message-first each read one way
    73f081ee Close 416-train-tests-build-each-setup-once
    0d43c04c The train tests build each setup once
    e7435448 Close 415-landing-follow-ups-ignore-retry-and-behind
    f43f6039 Three landing follow-ups: the staleness signal honours the base's ignore, a retried fix keeps its note, a far-behind change is brought up to date once
     M docs/REFERENCE.md
     M plugins/factory/agents/approver.md
     M plugins/factory/agents/arbiter.md
     M plugins/factory/scripts/factory.py
     M scripts/metrics.py
     M tests/test_factory_seed.py
     M tests/test_metrics.py
     M tests/test_skills.py
    ?? .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/
    1

### Call 2

Command:
    F=.sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once; git diff; cat $F/build/round-2.md $F/build/round-2.gate.md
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

### Call 3

Command:
    uv run --group dev python -B -c "
    import importlib.util
    s = importlib.util.spec_from_file_location('m', 'scripts/metrics.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    cases = [('Bash','ac -p',False),('Bash','ac -d',False),('Bash','ni --version',False),('PowerShell','ac n.txt more',True),('PowerShell','ni n.txt',True),('PowerShell','ni -ItemType Directory b',False),('PowerShell','Set-Content a.py x',True),('PowerShell','\'x\' | Out-File n.txt',True),('PowerShell','Add-Content n.txt x',True),('PowerShell','New-Item -ItemType File n.txt',True),('PowerShell','New-Item -ItemType Directory b',False),('PowerShell','Get-Content a.py',False)]
    bad = 0
    for t, c, want in cases:
        got = m._shell(c, None, t)[0]; bad += got is not want; print(t, repr(c), got)
    raise SystemExit(bad)
    "
Exit: 0
Output:
    Bash 'ac -p' False
    Bash 'ac -d' False
    Bash 'ni --version' False
    PowerShell 'ac n.txt more' True
    PowerShell 'ni n.txt' True
    PowerShell 'ni -ItemType Directory b' False
    PowerShell 'Set-Content a.py x' True
    PowerShell "'x' | Out-File n.txt" True
    PowerShell 'Add-Content n.txt x' True
    PowerShell 'New-Item -ItemType File n.txt' True
    PowerShell 'New-Item -ItemType Directory b' False
    PowerShell 'Get-Content a.py' False

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command tests/test_metrics.py::test_a_powershell_alias_writes_only_in_powershell tests/test_metrics.py::test_an_alias_counts_as_a_write_only_from_the_powershell_tool tests/test_metrics.py::test_a_powershell_call_is_counted_as_a_bash_one tests/test_guard.py tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 46%]
    ........................................................................ [ 92%]
    ............                                                             [100%]
    156 passed in 3.75s

