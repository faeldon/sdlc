# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ffe800d3-3e6e-4ceb-bfc7-058c7cfe2439
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/423-stopping-nits-carried-powershell-writes-counted-nits-read-once; D=.sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once; ls -R $D; cat $D/intent.md $D/spec.md $D/checks.md $D/decisions.md; git log --oneline -8; git status --short; echo $SDLC_CPUS
Exit: 0
Output:
      - OPTION: escalate as a look — fits the existing READY rule ("minor and written down in `notes.md`"); costs one person's look at the landing
      - OPTION: READY anyway, naming it under *For the person at ship* — no escalation; the nit can still be lost, which is the gap this change closes
      - WHY: the approver can't write `notes.md`, and its `- UNDONE:` lines cover only items already there, so escalating is the only way it can make sure the nit is carried
    e2058c41 Close 419-a-reviewer-that-could-not-run-is-asked-again
    55c53086 A reviewer that couldn't run is asked again, never a dead stop
    80d5ce87 Close 410-say-one-thing-about-each-small-reading
    889628c1 A missing serves: line, the tracker's refusal and a command written message-first each read one way
    73f081ee Close 416-train-tests-build-each-setup-once
    0d43c04c The train tests build each setup once
    e7435448 Close 415-landing-follow-ups-ignore-retry-and-behind
    f43f6039 Three landing follow-ups: the staleness signal honours the base's ignore, a retried fix keeps its note, a far-behind change is brought up to date once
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
    cd <path-to-clone>/.claude/worktrees/423-stopping-nits-carried-powershell-writes-counted-nits-read-once; D=.sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once; git diff; cat $D/build/round-1.gate.md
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
    uv run --quiet --group dev python -B -c '
    import importlib.util as u
    s = u.spec_from_file_location("m", "scripts/metrics.py"); m = u.module_from_spec(s)
    import sys; sys.modules["m"] = m; s.loader.exec_module(m)
    for c in ["Set-Content a.py x", "Get-Date | Out-File a.txt", "Add-Content a.txt x", "New-Item a.txt", "ni a.txt", "ac a.txt x", "New-Item -ItemType Directory d", "Get-Content a.py", "Get-ChildItem", "ac -p", "ac -d", "ni --version", "ni react"]:
        print(repr(c), "writes =", m._shell(c, None)[0])
    '
Exit: 0
Output:
    'Set-Content a.py x' writes = True
    'Get-Date | Out-File a.txt' writes = True
    'Add-Content a.txt x' writes = True
    'New-Item a.txt' writes = True
    'ni a.txt' writes = True
    'ac a.txt x' writes = True
    'New-Item -ItemType Directory d' writes = False
    'Get-Content a.py' writes = False
    'Get-ChildItem' writes = False
    'ac -p' writes = True
    'ac -d' writes = True
    'ni --version' writes = True
    'ni react' writes = True

### Call 4

Command:
    ls /usr/sbin/ac
Exit: 0
Output:
    /usr/sbin/ac

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_guard.py tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command
Exit: 0
Output:
    ........................................................................ [ 48%]
    ........................................................................ [ 97%]
    ....                                                                     [100%]
    148 passed in 3.46s

