# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3d02f3c7-0982-4735-940c-15324942d471
Task: land-review

### Call 1

Command:
    ls .sdlc/work/330-agents-shell-on-windows .sdlc/work/330-agents-shell-on-windows/build .sdlc/work/330-agents-shell-on-windows/reviews .sdlc/work/330-agents-shell-on-windows/reviews/*
Exit: 0
Output:
    land-1.gate.md
    land-1.md
    land-1.untracked
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/330-agents-shell-on-windows/reviews:
    land-1
    round-1

    .sdlc/work/330-agents-shell-on-windows/reviews/land-1:

    .sdlc/work/330-agents-shell-on-windows/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    test.md

### Call 2

Command:
    git diff ff6a2f40167e0174e20632ce7987e78234fdc334...HEAD --stat
Exit: 0
Output:
     plugins/factory/agents/arbiter.md                  |   10 +-
     plugins/factory/agents/builder.md                  |   26 +-
     plugins/factory/agents/resolver.md                 |   20 +-
     plugins/factory/agents/reviewer-behaviour.md       |   12 +-
     plugins/factory/agents/reviewer-code.md            |   10 +-
     plugins/factory/agents/reviewer-docs.md            |   10 +-
     plugins/factory/agents/reviewer-security.md        |   10 +-
     plugins/factory/agents/reviewer-test.md            |   10 +-
     plugins/factory/scripts/evidence.py                |   21 +-
     plugins/factory/scripts/factory.py                 |   28 +-
     scripts/metrics.py                                 |   45 +-
     scripts/retro.py                                   |    8 +-
     tests/fixtures/stream-powershell-calls.jsonl       |   14 +
     tests/test_evidence_record.py                      |   43 +
     tests/test_factory_agent.py                        |   28 +
     tests/test_factory_docs.py                         |    2 +-
     tests/test_metrics.py                              |   36 +
     tests/test_skills.py                               |   51 +-
     tests/test_surface.py                              |   10 +
     58 files changed, 3101 insertions(+), 74 deletions(-)

### Call 3

Command:
    git log --oneline ff6a2f40167e0174e20632ce7987e78234fdc334..HEAD; git status --short; git diff ff6a2f40167e0174e20632ce7987e78234fdc334...HEAD -- README.md docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
       command is its finding instead. The rules the check applies (a chain's parts,
       `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
       after a trip elsewhere, a record never written) are `scripts/evidence.py`'s
    -  docstring. A verdict or decision that follows prose is read where it stands (`opening()`). A reply
    +  docstring. A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session
    +  that tool instead: each agent that runs commands lists both, the check reads both alike, and
    +  close counts each by its own name (`Bash:git:push`, `PowerShell:git:push`). A verdict or
    +  decision that follows prose is read where it stands (`opening()`). A reply
       without its evidence, or holding answers the script can't read (verdict or decision lines that
       disagree, none of them first, a reply with no verdict or decision line at all, or an arbiter's
       answers in another shape), goes back to the agent that wrote it once a round, a
    @@ -598,7 +601,7 @@ round.
     .sdlc/work/NNN-slug/
       build/round-<N>.md            the builder's reports, each ending with its ## Evidence
       build/round-<N>.evidence.md   what each builder session ran, from its own stream: a ## Run
    -                                section a run, each Bash call's command, exit and output's tail;
    +                                section a run, each shell call's command, exit and output's tail;
                                     build/round-<N>.behaviour.evidence.md and build/land-<n>…
                                     likewise for the behaviour check's and the landing's replies,
                                     each read only while the records ledger vouches for it

### Call 4

Command:
    sed -n 95,121p docs/REFERENCE.md; grep -rnE "commands\.(check|worktree_setup|test|build|round_check|close_cleanup)\b" skills/*/*.md docs/REFERENCE.md | head -60
Exit: 0
Output:
    skills/intent/SKILL.md:294:`commands.worktree_setup`, run it from the **main checkout** next, in a subshell, `(<command>)`,
    skills/ship/behaviour.md:10:and what each requirement says they'd see. Leave out `commands.check`, which Step 1 already ran.
    skills/setup/SKILL.md:44:or `report`. `commands.build` and `commands.scan` left unset, listed in `unset`, and a repo
    skills/setup/drafts.md:84:- **The gate** (`commands.check`): which candidate it is, or the command if none fits. It's the
    skills/setup/drafts.md:86:- **The slow gate** (`commands.build` and `commands.build_when`): a second gate, run when a
    skills/setup/drafts.md:92:  (`commands.worktree_setup`): what a fresh worktree lacks that the repo's tools need. None is fine
    skills/triage/SKILL.md:88:Never run a command taken from an issue's text, and never run the repo's tests or `commands.check`
    skills/triage/SKILL.md:89:on your own: if the person asks to see one run, `commands.check` from `config` is the one, and
    skills/ship/SKILL.md:132:Run `commands.check` from `config`, from the repo root. That is the whole step, and it must exit 0.
    skills/ship/SKILL.md:136:If `commands.check` is null, the repo has configured no gate. Say so plainly in the report: "no
    skills/ship/SKILL.md:164:If `config` sets `commands.build`, run it when any changed path matches `commands.build_when` (a
    skills/ship/SKILL.md:171:**On a deep diff (`risk.deep`), run `commands.build` whatever `build_when` says:** a sensitive path
    docs/REFERENCE.md:103:- `commands.worktree_setup`: `{worktree}` is the new worktree's path, and `{main}` the main
    docs/REFERENCE.md:106:- `commands.close_cleanup`: `{id}` is the change's number. A leading `!`, the prompt's prefix for
    docs/REFERENCE.md:122:`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, each acceptance check, and
    docs/REFERENCE.md:185:diff touching a `sensitive` path is `deep`: `/sdlc:ship` runs `commands.build` whatever
    docs/REFERENCE.md:390:**Three commands, three questions.** `commands.check` is the gate `/sdlc:ship` runs on this diff:
    docs/REFERENCE.md:391:is it correct, pass or fail. `commands.round_check`, when you set it beside `check`, is the factory
    docs/REFERENCE.md:396:`factory.py check` still run `check`, so nothing lands less checked. `commands.build` is the slow
    docs/REFERENCE.md:1678:`commands.round_check` (their `Scope: round` line); an attempt from before `Waited:` counts in

### Call 5

Command:
    grep -nE "def _sh\b|_sh\(|shell_argv|\"sh\"" plugins/factory/scripts/factory.py scripts/sdlc.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:623:def _sh(command: str) -> list[str]:
    plugins/factory/scripts/factory.py:630:    found = shutil.which("sh")
    plugins/factory/scripts/factory.py:5702:            _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",
    plugins/factory/scripts/factory.py:5707:        _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
    plugins/factory/scripts/factory.py:9902:            _sh(filled), cwd=main, capture_output=True, encoding="utf-8", errors="replace",
    plugins/factory/scripts/factory.py:10264:                _sh(record["serve"]), cwd=root, stdin=subprocess.DEVNULL, stdout=sink,
    plugins/factory/scripts/factory.py:10317:                        _sh(command), cwd=root, capture_output=True, encoding="utf-8",
    scripts/sdlc.py:825:def _sh(command: str) -> list[str]:
    scripts/sdlc.py:832:    found = shutil.which("sh")
    scripts/sdlc.py:2752:                    _sh(field["command"].replace("{field}", name)),
    scripts/sdlc.py:3166:                _sh(check["command"]),
    scripts/sdlc.py:3907:                    _sh(command), cwd=checkout, capture_output=True, encoding="utf-8",
    scripts/sdlc.py:4548:            _sh(argv), cwd=tree, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
    scripts/sdlc.py:4801:                _sh(command), cwd=tree, capture_output=True, encoding="utf-8", errors="replace",
    scripts/sdlc.py:7785:                _sh(report["after_bump"]), cwd=home, capture_output=True, encoding="utf-8",
    scripts/sdlc.py:7816:                _sh(report["prepare"]), cwd=home, capture_output=True, encoding="utf-8",
    scripts/sdlc.py:8071:                _sh(report["command"]), cwd=home, capture_output=True, encoding="utf-8",

### Call 6

Command:
    sed -n 125,180p skills/ship/SKILL.md; sed -n 288,305p skills/intent/SKILL.md; grep -n "allowed-tools" -A3 skills/ship/SKILL.md | head; sed -n 1,25p skills/ship/behaviour.md
Exit: 0
Output:
    ## Step 3

    **Run the spec's path end to end, as a person would.** This is your own work, not an agent's. From
    the spec's requirements and its `## Verification`, name the path: the commands a person would run
    and what each requirement says they'd see. Leave out `commands.check`, which Step 1 already ran.
    Leave out every command in the change's `checks.md`: Step 1 ran those as the acceptance checks, so
    never run one here. Show the list first.

    Then take `git status --short`, run each command in turn, and take `git status --short` again.
    Show each command before it runs. No rule in this skill covers these commands, on purpose: the
    person answers each one's prompt, as they do for the acceptance checks.

    Each failure against a requirement is an **Important** `[correctness]` finding, `open` or `fix` as
    any other, with `By: ship-behaviour`. Its `Evidence:` is the command and what it printed, and its
    `Class:` is what the requirement says should happen.

    The note says `Behaviour check: ran`, and the file ends with an `## Evidence` section. Each command
    there is a `$ ` line, then the tail of what it printed, with no `exit:` line. `sdlc.py findings`
    reads that section as evidence, never as a finding, and reports one with no `$ ` line.

### Call 7

Command:
    uv run --group dev pytest -p no:cacheprovider -q tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run tests/test_factory_agent.py::test_start_says_it_cannot_tell_the_shell_on_windows tests/test_skills.py::test_agents_have_their_tools_and_nothing_more tests/test_skills.py::test_an_agent_with_a_shell_has_both tests/test_skills.py::test_agents_with_a_shell_say_which_it_assumes tests/test_metrics.py::test_a_powershell_call_is_counted_as_a_bash_one tests/test_surface.py::test_a_powershell_tool_name_is_its_command
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed in 1.44s

### Call 8

Command:
    tr -s '[:space:]' ' ' < README.md | grep -qF "Claude Code may run its own commands there in PowerShell or in Git Bash; the commands you configure still run through Git for Windows' \`sh\` either way." && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "whichever shell Claude Code runs its own commands in there, PowerShell or Git Bash: the commands a host configures still run through Git for Windows' \`sh\`."
Exit: 0
Output:
    (Bash completed with no output)

