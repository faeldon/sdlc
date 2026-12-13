I built all fourteen requirements, all uncommitted. An agent session now holds no slot while it waits on the model. Instead, each Bash call it runs takes one agent slot for as long as the command runs. Where that can't be relied on, the session holds its slot for its whole life, as before.

The full gate passed: 5855 passed, 62 skipped, ruff clean, plugin validation passed. That run was in the background, though, so it isn't cited below. The cited runs are the named suites, rerun in the foreground.

**What I built (`plugins/factory/scripts/factory.py`)**
- **`command-run`** (R5–R7, R9): runs one of an agent's commands while holding one slot through `machine_slots()`. The command's output, exit code and working directory are unchanged, and nothing of the wait is printed. It is told its share in `SDLC_CPUS`, and `SDLC_MACHINE_HELD=1`, so a `factory.py check` inside it counts that slot. If no slot comes free within 5 minutes, the command never runs and exits 75 with one line on stderr. To support that, `machine_slots()` gained an optional `wait` that defaults to the old limit.
- **`command-hook`** (R4): rewrites only a Bash call to run under `command-run`, and adds the wait to the call's timeout, capped at 10 minutes. It logs the call's id and never returns a permission decision. Anything else gets no output.
- **The switch** (R1–R3): per-command holds need a slot pool, not-Windows, `claude --version` at least 2.1.326, and no off-marker naming that version. Otherwise the session holds its slot whole, exactly as before.
  - With per-command holds on, the session takes nothing and waits for nothing. `claude` gets one `--settings` hook on its argv that runs this same `factory.py` file.
- **UI reviewer** (R10): its two slots now cover only the screenshots and are let go before `claude` starts.
- **Audit** (R11): after each session, every Bash id in the stream (sub-agents' included) is looked for in the hook's log. If any is missing, a marker file `sdlc-factory-command-slots-off.json` goes in the git common dir and `agent` adds a `note`, never a `problem`. The log is removed either way.
- **Docs** (R13): `AGENTS.md`, the factory README, `docs/REFERENCE.md`, `docs/FEATURES.md` (entries for `command-hook` and `command-run`), and the three docstrings.

**Tests**
- They are in a new section at the end of `tests/test_machine.py`, plus R12's test in `tests/test_gate_queue.py`.
- Each slice failed first for the expected reason: `cmd_command_run`, `cmd_command_hook` and `hook_answer` missing, no `--settings` on the argv, no `note`, no screenshot hold.
- R12's test passed with no code change, as the spec predicted: core's readers already show a command's hold correctly.
- A conftest switch, `SDLC_NO_COMMAND_SLOTS=1`, keeps every other test on the old behaviour. I also added `cmd_command_run` to `test_modules.py`'s list of commands launched with a CPU share.

**Changes to `plan.md`**
- The audit runs inside `_claude()`, the only place that has the session's output stream.
- The hook also passes `--root`, so a `cd` in an earlier command can't misdirect it.
- The tests first went in a new `tests/test_command_slots.py`. That pushed three of `test_round_tests.py`'s measured selection caps up by one each. Moving them into `tests/test_machine.py`, which the spec's Verification names, left the caps unchanged.

`notes.md` has three items: telling agents in their prompts that `cd` no longer carries between calls, using a real hook input as the test fixture, and confirming the version floor.

**Decisions**
- DECISION: [default] Require Claude Code 2.1.326 or later for per-command holds (`COMMAND_SLOTS_FROM`)? Going ahead with 2.1.326 unless told otherwise.
  - OPTION: 2.1.326 — the changelog's last change to when a hook's rewrite applies ("now runs in more cases"); an older `claude` keeps the whole-session hold, which may cost some sessions the new behaviour
  - OPTION: 2.1.300 — input rewrites are validated from there; a version where the rewrite doesn't apply would only be caught by the audit, after one session ran unbounded
  - WHY: the changelog doesn't say exactly when a rewrite with no permission decision applies, so I took the latest change to it
- DECISION: [default] Keep one `agent` use row per session (weight 0), and add a `command` row for each command, in `runs/machine-use.jsonl`? This answers the intent's open question. Going ahead with both unless told otherwise.
  - OPTION: both — the session's own CPU is still measured and each command's use shows apart; but the session's CPU includes its commands', and a build writes one row per Bash call
  - OPTION: command rows only — no overlap; the session's own CPU isn't recorded
  - WHY: it matches how a `check` inside a session is recorded today
- DECISION: [default] Add a fifth condition, `SDLC_NO_COMMAND_SLOTS=1`, set only by the test suite? Going ahead with it unless told otherwise.
  - OPTION: an env switch set in conftest — works in child processes too, and stops any fake `claude` being asked `--version`; one extra condition beyond R1's four
  - OPTION: stub `_claude_version()` in each loaded module — no new name; child processes would still call the fake `claude`, which logs the call and breaks counting tests
  - WHY: it follows the existing `SDLC_NO_MEMORY_READING` switch
- DECISION: [default] Prove R13's FEATURES entries with an acceptance check in `checks.md`, rather than through `tests/test_feature_map.py` as the spec says? Going ahead with the check unless told otherwise.
  - OPTION: acceptance check — only a revert could remove the entries
  - OPTION: extend `test_feature_map.py` to require every factory command — about 40 more entries, out of scope
  - WHY: `test_feature_map.py` doesn't read factory commands at all, so the spec's claim about it was wrong
- DECISION: [default] Name the hook's log by a fresh random key for each run, not the session id as R3 says? Going ahead with the fresh key unless told otherwise.
  - OPTION: a fresh key — no change to `_claude()`'s signature or the test stand-ins; a resumed session can't reuse an old log
  - OPTION: the session id — what the spec says; needs reading it back out of the argv
  - WHY: the log only has to be unique to one run

**What the person runs before landing**
- PERSON: run one real factory build on a `[machine] slots` pool with Claude Code 2.1.326 or later. Check that the board shows agent slots only while commands run, that no off-marker appears, that the evidence records cite real commands and exits, and that no wrapped command is refused permission. The maintainer.
- PERSON: save one real `PreToolUse` hook input from that run as a test fixture. The maintainer.
- PERSON: compare several builds plus a landing with the intent's run: load near the core count, and gates waiting less in `runs/machine-waits.jsonl`. The maintainer.
- PERSON: time a builder's round before and after, since every Bash call now costs two extra `uv run` starts. The maintainer.

## Evidence

$ cd <path-to-clone>/.claude/worktrees/363-agent-command-slots && uv run --group dev pytest -q tests/test_machine.py tests/test_round_tests.py
$ cd <path-to-clone>/.claude/worktrees/363-agent-command-slots && uv run --group dev pytest -q -n 1 tests/test_gate_queue.py tests/test_modules.py tests/test_windows.py tests/test_registry.py tests/test_feature_map.py tests/test_surface.py
$ cd <path-to-clone>/.claude/worktrees/363-agent-command-slots && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py
$ cd <path-to-clone>/.claude/worktrees/363-agent-command-slots && grep -q '^- \*\*`command-hook`\*\*: ' docs/FEATURES.md && grep -q '^- \*\*`command-run`\*\*: ' docs/FEATURES.md
