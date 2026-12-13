I rebuilt per-command slots on the two settled decisions. The `PreToolUse` hook is gone. Each session now gets its own `CLAUDE_CODE_SHELL_PREFIX` wrapper (D7), with the D6 fallback on top, and the whole mode is an opt-in trial (`SDLC_FACTORY_COMMAND_SLOTS=1`) until a real run confirms it. Everything is left uncommitted.

I reran every cited command in this session, each in its own call and unpiped: the named tests (230, 295 and 1034 passed), ruff format and lint on every changed Python file, the live run, and the acceptance check. I didn't run the whole suite in the foreground, so I'm not claiming a result for it; the round's gate covers it.

**What a real `claude` 2.1.346 showed (scratch sessions, fake local model, nothing paid)**
- With the prefix set, a `deny: Bash(touch:*)` rule still blocked `touch marker`, and in `dontAsk` mode an allow rule still matched it. Permission rules see the model's own command, which is what both blocking decisions were protecting. I saw this in earlier scratch runs this round, which aren't cited below.
- Claude Code runs the prefix as a single path with no arguments, and passes it one argument: its whole Bash script (snapshot, `eval '<cmd>'`, then `pwd -P >| <file>`). So each session's arguments live in a small wrapper script in the git common dir. Also seen in the earlier scratch runs.
- The prefix also wraps host hooks and MCP server launches. So `command-run` holds a slot only for a script shaped like the Bash tool's, and runs everything else unheld, as the session itself now holds nothing.
- Driving the factory's own code with the trial on (cited run):
  - The agent's call held its slot (step `command`, weight 1) and saw `CPUS=1 HELD=1`.
  - The evidence record showed the model's own command, and there was no audit note.
  - The wrapper and the log were removed afterwards.
  - A `cd` inside one call doesn't carry to the next.

**When a session falls back to holding its slot whole**
Per-command holds are off unless all of these hold:
- The trial switch is on.
- Not on Windows.
- There's a slot pool.
- The host hasn't set a `CLAUDE_CODE_SHELL_PREFIX` of its own (mine would replace it).
- The base branch's mode is `bypassPermissions` or `auto` (D6).
- No Bash permission rule appears in any settings file the session reads: the user's, the project's or managed ones. A file that won't parse counts as having one (D6).
- `claude` is 2.1.346 or later.
- The audit hasn't turned them off for this version.

**Review changes, one line each**
- behaviour (deny rule no longer blocks): fixed by D7's prefix, seen working in the scratch runs; D6's fallback added on top.
- behaviour (allow rule no longer matches): same; seen in `dontAsk` mode.
- code (`$SHELL` used whatever it is): `_agent_shell()` now uses `CLAUDE_CODE_SHELL`, else `SHELL`, only when it's bash or zsh, else bash. Tested, including fish actually running bash.
- code (timeouts capped at 600000): the per-call rewrite is gone. Instead the session's `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` (the host's own values, or the tool's defaults) are raised by the 5-minute wait. Tested. A timeout the model sets on a single call can't be raised; that's in `notes.md`.
- docs (README's wait rules don't fit a command): the paragraph now says an agent's command is the exception, and a new *Per-command slots* section describes it.
- docs (queue, wait-row and `urgent` lists): all three now name the agent's command and the screenshots.
- docs (README's `check` note): now says the slot subtracted belongs to the command, or to the session under the fallback.
- docs (README's `child_env()` note): now covers each command's `SDLC_CPUS` and `SDLC_MACHINE_HELD`, and that the session's own prefix is dropped from children.
- docs (REFERENCE's use rows): now describes the `command` and `shots` rows, and how to read the session's `agent` row.
- docs (build `SKILL.md`): now says agents' commands take slots in the trial.
- test (hook never run through the real script): a new test runs the session's real wrapper with a Bash-shaped script through the real `factory.py command-run`: output and exit come through, the slot is held while it runs, and the log gets one line.
- test (`_agent_shell()` untested): now tested for every shell case.
- Nits fixed: a test exactly at the minimum version, a test of the audit note in the autopilot and seed outputs, `AGENTS.md`'s shell launcher wording, `CONTRIBUTING.md` on the switch, and the "no pool" wording.

`plan.md` now describes the prefix design and lists how it departs from R3, R4 and R11, which D7 said would need a redesign. `checks.md` holds one acceptance check: the feature map lists `command-run`. `notes.md` holds four follow-ups, the main one being to turn the trial on by default once a real run is green.

**Decisions**
- DECISION: [default] (supersedes D3) Make per-command holds a trial, on only when the factory starts with `SDLC_FACTORY_COMMAND_SLOTS=1`, which carries out D7's "keeping the whole-session hold until a real run confirms it"? Going ahead with it unless told otherwise.
  - OPTION: an env switch the person sets for the trial — the confirming run is possible, nothing changes for anyone else, and conftest just unsets it; it isn't a config key
  - OPTION: ship it dormant in code, turned on by a later change — no switch at all, but then the confirming run can't happen without editing code
  - WHY: D7 asks for the whole-session hold until a real run confirms the prefix, and that run needs a way to turn it on
- DECISION: [default] (supersedes D1) Require Claude Code 2.1.346 or later (`COMMAND_SLOTS_FROM`)? Going ahead with 2.1.346 unless told otherwise.
  - OPTION: 2.1.346 — the one version I saw the prefix's shape and rule matching work on; an older `claude` holds its slot whole
  - OPTION: 1.0.61 — when the prefix appeared; the script shape before 2.1.346 is unseen, and only the audit would catch a mismatch
  - WHY: the floor should be a version the prefix was actually seen working on
- DECISION: [default] Let host hooks and MCP servers that the prefix wraps run without a slot? Going ahead with that unless told otherwise.
  - OPTION: unheld — like the session itself, which now holds nothing; an MCP server never holds a slot for a whole session
  - OPTION: hold them too — bounded as before, but an MCP server would hold a slot for the session's life and could fill the agents' room
  - WHY: they belong to the session, not to the agent's commands
- DECISION: [default] Fall back to the whole-session hold when the host already sets its own `CLAUDE_CODE_SHELL_PREFIX`? Going ahead with the fallback unless told otherwise.
  - OPTION: fall back — the host's audit or logging wrapper keeps working as it does today
  - OPTION: chain the host's prefix inside mine — the host keeps the feature too; untested, and its wrapper would then see our script
  - WHY: replacing a host's own wrapper would silently turn off whatever it does

**Person's steps before landing**
- PERSON: run one real factory build with `SDLC_FACTORY_COMMAND_SLOTS=1` on a `[machine] slots` pool, in `auto` or `bypassPermissions` mode, with no Bash rule in any settings file, Claude Code 2.1.346 or later. Check that the board shows `agent` slots only while commands run, that no off-marker appears, that the evidence records cite real commands and exits, and that no command is refused permission. The maintainer.
- PERSON: save one real script Claude Code hands the prefix from that run as a test fixture. The maintainer.
- PERSON: compare several builds plus a landing with the intent's run: load near the core count, and gate waits down in `runs/machine-waits.jsonl`. The maintainer.
- PERSON: time a builder's round before and after, since every Bash call now costs a `uv run` start. The maintainer.

## Evidence

$ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_machine.py
$ uv run --group dev pytest -q tests/test_machine.py tests/test_round_tests.py
$ uv run --group dev pytest -q -n 1 tests/test_gate_queue.py tests/test_modules.py tests/test_windows.py tests/test_registry.py tests/test_feature_map.py tests/test_surface.py tests/test_nothing_local.py tests/test_skills.py
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py
$ uv run --group dev python /tmp/p363/e2e.py "$PWD" /tmp/p363/e2e
$ grep -q '^- \*\*`command-run`\*\*: ' docs/FEATURES.md
