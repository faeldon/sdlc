# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cf9b1c07-d1f2-4f19-aa9f-a7c6d386bd00
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; W=.sdlc/work/378-mid-run-findings; ls $W $W/build $W/reviews/*; cat $W/intent.md; cat $W/build/round-3.gate.md | head -60; git log --oneline -6; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
        About these checks:

          ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plu

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
        Validating plugin manifest: <path-to-clone>/.claude/worktrees/378-mid-run-findings/plugins/factory/.claude-plugin/plugin.json

        Provides:

    c6a9a57e Retire 2026-12-12-13
    9a3dd56b Close 376-bash-rules-keep-holds
    0186b5bb Let per-command holds reach hosts whose Bash rules the wrapper can't change
    470cfa14 Close 373-round-gate-narrows
    c7210cb9 Make a round gate run what its round changed, and measure what it misses
    3cbb8aa1 Close 374-machine-holds-by-default
    SDLC_CPUS=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; W=.sdlc/work/378-mid-run-findings; cat $W/spec.md; cat $W/decisions.md; cat $W/checks.md
Exit: 0
Output:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'a finding no person has seen' && \
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'a requirement only the person adds' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- '--to direction' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- '- FINDING:' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'add a requirement:' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'factory.py amend' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'a finding no person has seen' && \
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'a requirement only the person adds' && \
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- '`amend`, the second fixed edit' && \
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- "\`tell\` is the person's write"
    ```

    ## REFERENCE drops the redundant version clause

    R18 (nit 2026-12-14-28): REFERENCE's fallback list says only "a `claude` older than 2.1.346", the
    clause about a Bash `allow` rule below that version gone; only a revert could bring it back.

    ```sh
    ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'which no finding covers' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'a `claude` older than 2.1.346, or one a session'
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; W=.sdlc/work/378-mid-run-findings; cat $W/build/round-3.md; cat $W/build/round-3.files; cat $W/reviews/round-2/behaviour.md; cat $W/reviews/round-2/verified.md; git status --short; git diff HEAD --stat
Exit: 0
Output:
     plugins/factory/scripts/factory.py           | 354 +++++++++++++++++++++++++--
     plugins/factory/scripts/landing.py           |  14 +-
     plugins/factory/scripts/run_state.py         |  32 ++-
     plugins/factory/skills/build/SKILL.md        |  63 ++++-
     plugins/factory/skills/decide/SKILL.md       |   8 +-
     scripts/factory_records.py                   |  31 ++-
     scripts/sdlc.py                              |  10 +-
     tests/prompts/direct.txt                     |   2 +-
     tests/test_autopilot.py                      |  50 ++++
     tests/test_board.py                          |  23 ++
     tests/test_factory_agent.py                  |  46 ++++
     tests/test_factory_decisions.py              | 195 +++++++++++++++
     tests/test_factory_docs.py                   |  62 ++++-
     tests/test_factory_edits.py                  |  96 ++++++++
     tests/test_factory_loop.py                   | 218 +++++++++++++++++
     tests/test_feature_map.py                    |  11 +
     tests/test_machine.py                        |  11 +
     tests/test_retro.py                          |  10 +-
     tests/test_sdlc.py                           |  32 +++
     34 files changed, 1375 insertions(+), 83 deletions(-)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; grep -n -i 'finding\|open or assumed' plugins/factory/README.md; grep -n -A45 'def land_signals' plugins/factory/scripts/landing.py
Exit: 0
Output:
    1074-    commits or more (289 R1): advice, never an exclusion. With `probe`, the base branch's
    1075-    `[land] probe` runs once for the change when set (`run_probe()`, 365 R7): a refusal, or an
    1076-    answer it couldn't read, is a signal, never an exclusion (R8)."""
    1077-    signals, excluded = [], []
    1078-    kinds = [] if kinds is None else kinds
    1079-
    1080-    def add(kind: str, *texts: str) -> None:
    1081-        signals.extend(texts)
    1082-        kinds.extend([kind] * len(texts))
    1083-
    1084-    if pre is None:
    1085-        pre, out = _preflight(folder, worktree)
    1086-        if pre is None:
    1087-            add("unread", f"preflight couldn't be read: {out.strip()[-300:]}")
    1088-            return signals, []
    1089-    risk = pre.get("risk") or {}
    1090-    if risk.get("sensitive"):
    1091-        add("sensitive", f"touches sensitive paths: {', '.join(risk['sensitive'][:5])}")
    1092-    if risk.get("irreversible"):
    1093-        add("irreversible", f"touches irreversible paths: {', '.join(risk['irreversible'][:5])}")

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; W=.sdlc/work/378-mid-run-findings/build; diff $W/round-2.files $W/round-3.files; sed -n 205,216p plugins/factory/README.md; sed -n 670,730p plugins/factory/README.md; grep -n -E 'to direction|FINDING:|add a requirement|factory.py amend|no person has seen|only the person adds|which no finding covers|older than 2\.1\.346' plugins/factory/README.md docs/REFERENCE.md; grep -n -E 'second fixed edit|person.s write' AGENTS.md; grep -n -A8 'if d\["kind"\] == "finding"\|a finding no person has read' plugins/factory/scripts/landing.py
Exit: 0
Output:
    plugins/factory/README.md:1094:read, which only you weigh; an open finding (`- FINDING:`), which no person has seen, held as `a
    plugins/factory/README.md:1095:finding no person has seen: D<n>`; a blocking line autopilot itself answered `add a requirement:`,
    plugins/factory/README.md:1096:held as `a requirement only the person adds: D<n>`, and a run that names `amend`; and a blocking
    docs/REFERENCE.md:314:`claude` older than 2.1.346, or one a session's audit found a
    docs/REFERENCE.md:2078:  `runs/tell.md` and `factory.py tell NNN --to direction` appends the line, recording a
    docs/REFERENCE.md:2087:- **Findings.** What an agent tells the person at once, asking nothing, is a `- FINDING: <text>`
    docs/REFERENCE.md:2096:  comes back as a blocking decision offering `add a requirement: <words>`. The person's answer
    docs/REFERENCE.md:2097:  starting with those words makes `verdicts` name `amend`, and `factory.py amend NNN` adds one line
    docs/REFERENCE.md:2103:seen: D<n>`) or a blocking line it answered `add a requirement:` itself (`a requirement only the
    370:the spec itself its record (`move_spec()`), and `amend`, the second fixed edit, adds one numbered
    372:D<n>)` (`amend_spec()`), so no agent edits an approved spec; `tell` is the person's write of
    1147:        add("finding", *(f"a finding no person has read: {i}" for i in unread))
    1148-    assumed = [d["id"] for d in ledger if d["open"] and d["kind"] == "default"]
    1149-    if assumed:
    1150-        add("assumed", f"assumed decisions to confirm: {', '.join(assumed)}")
    1151-    if settled := [d["id"] for d in ledger if d["settled"]]:
    1152-        add("settled", f"defaults settled by the approver: {', '.join(settled)}")
    1153-    add("resolved", *resolution_signals(worktree, folder, cfg))
    1154-    if list(folder.glob("build/land-*.ask.md")):
    1155-        add("fixed", LANDING_FIXED)

### Call 6

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_docs.py tests/test_factory_decisions.py::test_the_landing_reads_an_unread_finding_as_no_decision
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....................................                                    [100%]
    37 passed in 4.78s

### Call 7

Command:
    diff .sdlc/work/378-mid-run-findings/build/round-2.files .sdlc/work/378-mid-run-findings/build/round-3.files
Exit: 0
Output:
    5c5
    < e1d421047ba47944ab25508b55bb27ead288a8d11616212e84ac66eccdf8cfe5  plugins/factory/README.md
    ---
    > 7fc740e2c0b84b65925f18859e5b881e992ad07d13ceda3a62b6a3a86ed1cf58  plugins/factory/README.md

### Call 8

Command:
    grep -n 'a finding no person has read' plugins/factory/README.md plugins/factory/scripts/landing.py
Exit: 0
Output:
    plugins/factory/README.md:210:  decision, a finding no person has read, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
    plugins/factory/scripts/landing.py:1147:        add("finding", *(f"a finding no person has read: {i}" for i in unread))

