# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 50156185-f82c-4644-8218-3abeaf0da3ed
Task: review

### Call 1

Command:
    ls -R .sdlc/work/330-agents-shell-on-windows; git log --oneline -5; git status --short; git diff --stat main
Exit: 0
Output:
     plugins/factory/README.md                    |  9 +++--
     plugins/factory/agents/arbiter.md            | 10 +++++-
     plugins/factory/agents/builder.md            | 26 +++++++++-----
     plugins/factory/agents/resolver.md           | 20 +++++++----
     plugins/factory/agents/reviewer-behaviour.md | 12 +++++--
     plugins/factory/agents/reviewer-code.md      | 10 +++++-
     plugins/factory/agents/reviewer-docs.md      | 10 +++++-
     plugins/factory/agents/reviewer-security.md  | 10 +++++-
     plugins/factory/agents/reviewer-test.md      | 10 +++++-
     plugins/factory/scripts/evidence.py          | 21 ++++++++----
     plugins/factory/scripts/factory.py           | 28 ++++++++++++---
     scripts/metrics.py                           | 45 +++++++++++++-----------
     scripts/retro.py                             |  8 +++--
     tests/test_evidence_record.py                | 43 +++++++++++++++++++++++
     tests/test_factory_agent.py                  | 28 +++++++++++++++
     tests/test_factory_docs.py                   |  2 +-
     tests/test_metrics.py                        | 36 ++++++++++++++++++++
     tests/test_skills.py                         | 51 +++++++++++++++++++++++-----
     tests/test_surface.py                        | 10 ++++++
     20 files changed, 327 insertions(+), 70 deletions(-)

### Call 2

Command:
    git diff main -- plugins scripts docs
Exit: 0
Output:
     `/sdlc:status`, `/sdlc:release` and the rest, whose sessions no `Close` commit measures), a
     command no skill's bash runs, or a skill or command when no change in the window recorded its
     kind of line. A skill's use is the runs on its `Sdlc-Skill` lines, a command's the calls on the
    -`Sdlc-Tool` lines naming it (`Bash:sdlc.py:<command>`), never `Sdlc-Calls` on top. A key's use is
    +`Sdlc-Tool` lines naming it (`Bash:sdlc.py:<command>`, or `PowerShell:sdlc.py:<command>` where
    +Windows gave a session that shell), never `Sdlc-Calls` on top. A key's use is
     the base branch's `.sdlc/config.toml` setting it, a default alone being no setting, and its
     readers' uses: each `sdlc.py` command that reads it by name, through every function it calls
     (`load_config()` included, so `git.base` and `git.push` are read by every command that loads the
    @@ -1923,8 +1924,9 @@ counts the `after_gate` stops of a commit without the lines, closed before them,
     Beside the stops, never among them, it records the tool prompts the person answered: a tool use
     they were asked to allow and allowed or rejected, never their own questions or plan approvals
     (counted as stops already), and never one the rules, the mode or the classifier decided. Each is
    -named by the tool, and for `Bash` by the program it ran, with the subcommand for `git`, `gh` and
    -the plugin's scripts (`Bash:git:push`, `Bash:sdlc.py:accept`, `Edit`), never an argument or a
    +named by the tool, and for a shell (`Bash`, or `PowerShell` where Windows gives a session that
    +tool) by the program it ran, with the subcommand for `git`, `gh` and the plugin's scripts
    +(`Bash:git:push`, `PowerShell:git:push`, `Bash:sdlc.py:accept`, `Edit`), never an argument or a
    ...
    </persisted-output>

### Call 3

Command:
    git diff main -- plugins/factory/scripts scripts plugins/factory/README.md plugins/factory/agents/builder.md plugins/factory/agents/resolver.md plugins/factory/agents/reviewer-behaviour.md
Exit: 0
Output:
     # A plugin script's command in a skill's bash, `…/scripts/sdlc.py" ship 179`.
     SCRIPT_CALL_RE = re.compile(r"scripts/(sdlc\.py|factory\.py)['\"]?\s+([a-z][a-z0-9-]*)")
    -# A plugin script's call as `Sdlc-Tool` names it (`metrics._prompt_name()`).
    -TOOL_CALL_RE = re.compile(r"^Bash:(sdlc\.py|factory\.py):([a-z][a-z0-9-]*)$")
    +# A plugin script's call as `Sdlc-Tool` names it (`metrics._prompt_name()`), through either shell
    +# (330): `Bash:sdlc.py:vet` and `PowerShell:sdlc.py:vet` are the same command.
    +TOOL_CALL_RE = re.compile(r"^(?:Bash|PowerShell):(sdlc\.py|factory\.py):([a-z][a-z0-9-]*)$")
     FACTORY_DIR = "plugins/factory"
     # The skills' cases' commands, like ship's branch for them (`OWN_REPO_BRANCHES`): a surface lists
     # them only in a repo with a suite, `sdlc.has_cases()`.
    @@ -3020,7 +3021,8 @@ def _factory_in_play(home: Path) -> bool:

     def _inventory(home: Path) -> list[dict]:
         """Every skill, script command and config key, from the code as it is now: `{kind, name,
    -    plugin}`, a command named as `Sdlc-Tool` names its call without the `Bash:`."""
    +    plugin}`, a command named as `Sdlc-Tool` names its call without its shell's prefix (`Bash:` or
    +    `PowerShell:`)."""
         factory = _factory_in_play(home)
         cases = sdlc.has_cases(home)
         items = [

### Call 4

Command:
    git diff main -- tests; cat tests/fixtures/stream-powershell-calls.jsonl; ls .sdlc/work/330-agents-shell-on-windows/checks.md .sdlc/work/330-agents-shell-on-windows/decisions.md
Exit: 1
Output:
    t(tmp_path: Path, monkeypatch) -> None:
         """R4: a key is used when the base branch's config sets it, never by its default alone."""
         monkeypatch.setitem(sdlc.CONFIG_KEYS, "made", {"up": None})
    {"type": "system", "subtype": "init", "session_id": "7d1c2b9e-0a4f-4e8b-b6c3-5f2a9d1e8c40", "tools": ["Read", "Grep", "Glob", "Edit", "Write", "PowerShell", "Agent"]}
    {"type": "assistant", "message": {"model": "claude-opus-5-5", "id": "msg_1", "type": "message", "role": "assistant", "content": [{"type": "tool_use", "id": "toolu_ps1", "name": "PowerShell", "input": {"command": "uv run --group dev pytest -
    {"type": "user", "message": {"role": "user", "content": [{"tool_use_id": "toolu_ps1", "type": "tool_result", "content": "....\n4 passed in 0.31s", "is_error": false}]}, "parent_tool_use_id": null, "session_id": "7d1c2b9e-0a4f-4e8b-b6c3-5f2a
    {"type": "assistant", "message": {"model": "claude-opus-5-5", "id": "msg_2", "type": "message", "role": "assistant", "content": [{"type": "tool_use", "id": "toolu_ps2", "name": "PowerShell", "input": {"command": "uv run --group dev pytest -
    {"type": "user", "message": {"role": "user", "content": [{"tool_use_id": "toolu_ps2", "type": "tool_result", "content": "Exit code 1\nF.\nFAILED tests/test_reopen.py::test_reopens - assert 1 == 2\n1 failed, 1 passed in 0.22s", "is_error": t
    {"type": "assistant", "message": {"model": "claude-opus-5-5", "id": "msg_3", "type": "message", "role": "assistant", "content": [{"type": "tool_use", "id": "toolu_ps3", "name": "PowerShell", "input": {"command": "Start-Sleep 5; Write-Output
    {"type": "user", "message": {"role": "user", "content": [{"tool_use_id": "toolu_ps3", "type": "tool_result", "content": "Command running in background with ID: bp7k2q. Output is being written to: <home>/tasks/bp7k2q.output.", "is_error": fa
    {"type": "assistant", "message": {"model": "claude-opus-5-5", "id": "msg_4", "type": "message", "role": "assistant", "content": [{"type": "tool_use", "id": "toolu_ps4", "name": "Agent", "input": {"subagent_type": "Explore", "description": "
    {"type": "assistant", "message": {"model": "claude-opus-5-5", "id": "msg_5", "type": "message", "role": "assistant", "content": [{"type": "tool_use", "id": "toolu_ps5", "name": "PowerShell", "input": {"command": "Get-ChildItem -Recurse -Nam
    {"type": "user", "message": {"role": "user", "content": [{"tool_use_id": "toolu_ps5", "type": "tool_result", "content": "src\\drafts.py", "is_error": false}]}, "parent_tool_use_id": "toolu_ps4", "session_id": "7d1c2b9e-0a4f-4e8b-b6c3-5f2a9d
    {"type": "user", "message": {"role": "user", "content": [{"tool_use_id": "toolu_ps4", "type": "tool_result", "content": [{"type": "text", "text": "Drafts are stored in src/drafts.py."}], "is_error": false}]}, "parent_tool_use_id": null, "se
    {"type": "assistant", "message": {"model": "claude-opus-5-5", "id": "msg_6", "type": "message", "role": "assistant", "content": [{"type": "tool_use", "id": "toolu_ps6", "name": "Bash", "input": {"command": "git status --short", "description
    {"type": "user", "message": {"role": "user", "content": [{"tool_use_id": "toolu_ps6", "type": "tool_result", "content": " M src/drafts.py", "is_error": false}]}, "parent_tool_use_id": null, "session_id": "7d1c2b9e-0a4f-4e8b-b6c3-5f2a9d1e8c4
    {"type": "result", "subtype": "success", "is_error": false, "result": "Done.", "session_id": "7d1c2b9e-0a4f-4e8b-b6c3-5f2a9d1e8c40"}
    ls: .sdlc/work/330-agents-shell-on-windows/checks.md: No such file or directory
    ls: .sdlc/work/330-agents-shell-on-windows/decisions.md: No such file or directory

### Call 5

Command:
    uv run --group dev pytest -p no:cacheprovider -q tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run tests/test_factory_agent.py::test_start_says_it_cannot_tell_the_shell_on_windows tests/test_skills.py::test_agents_have_their_tools_and_nothing_more tests/test_skills.py::test_an_agent_with_a_shell_has_both tests/test_skills.py::test_agents_with_a_shell_say_which_it_assumes
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed in 0.57s

### Call 6

Command:
    git diff main --stat -- tests/test_metrics.py tests/test_surface.py; git diff main -U0 -- tests/test_metrics.py tests/test_surface.py tests/test_factory_docs.py; grep -rnE "[\"']Bash[\"':]|Bash:|Bash tool|the Bash$" scripts plugins/factory/scripts plugins/factory/agents
Exit: 0
Output:
    --- a/tests/test_surface.py
    +++ b/tests/test_surface.py
    @@ -211,0 +212,10 @@ def test_a_call_counts_once(tmp_path: Path) -> None:
    +def test_a_powershell_tool_name_is_its_command(tmp_path: Path) -> None:
    +    """330 R7: a call run through `PowerShell` names the same command as its `Bash` form."""
    +    root = _repo(tmp_path)
    +    _close(root, "001-reopen-drafts", "Sdlc-Tool: PowerShell:sdlc.py:vet calls=2 errors=0",
    +           "Sdlc-Tool: PowerShell:factory.py:check calls=1 errors=0")  # fmt: skip
    +    s = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))["surface"]
    +    assert _item(s, "command", "sdlc.py:vet")["uses"] == 2
    +    assert _item(s, "command", "sdlc.py:vet")["state"] != "unmeasured"
    +
    +
    scripts/metrics.py:92:`Bash:git:push`, `PowerShell:git:push`. It is written as an `Sdlc-Prompt` line and `prompts=`; a
    scripts/metrics.py:235:SHELL_TOOLS = ("Bash", "PowerShell")
    scripts/metrics.py:717:    the shell's own name. Never an argument, a path or a flag: `Bash:git:push`,
    scripts/sdlc.py:4047:CASE_TOOLS = ("Bash", "Write", "Edit")
    scripts/retro.py:2987:# (330): `Bash:sdlc.py:vet` and `PowerShell:sdlc.py:vet` are the same command.
    scripts/retro.py:3024:    plugin}`, a command named as `Sdlc-Tool` names its call without its shell's prefix (`Bash:` or
    plugins/factory/scripts/evidence.py:858:SHELL_TOOLS = ("Bash", "PowerShell")

### Call 7

Command:
    uv run --group dev pytest -p no:cacheprovider -q tests/test_metrics.py::test_a_powershell_call_is_counted_as_a_bash_one tests/test_surface.py::test_a_powershell_tool_name_is_its_command tests/test_factory_docs.py::test_docs_is_a_reviewer_on_sonnet
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 19.16s

### Call 8

Command:
    claude plugin validate --strict plugins/factory
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/330-agents-shell-on-windows/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

