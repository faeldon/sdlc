---
id: 374
slug: machine-holds-by-default
kind: spec
created: 2026-12-14
updated: 2026-12-14
---

# 374 — Hold machine slots per command by default, and close the gaps the trial would have found · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-14-14

**Per-command holds by default (2026-12-14-7)**

1. R1. With no environment variable set, `command_slots()` returns a plan when none of its fallbacks applies. `test_command_slots_are_on_at_their_version_and_modes` passes with no trial switch set, and fails if any switch is needed to turn holds on.
2. R2. Every fallback `command_slots()` keeps still makes the session hold its weight whole. These are: no pool, Windows, a host's `CLAUDE_CODE_SHELL_PREFIX` (in the environment or in a settings file, R9), a `mode` other than `bypassPermissions`/`auto`, a Bash rule or an unreadable rule in any settings source (R7, R8, R10), a missing or old `claude` version, and a version named in `COMMAND_SLOTS_OFF`. `test_command_slots_fall_back_to_the_whole_session_hold` checks each of these, with no `"no trial"` case, and asserts a whole-session hold of `step_weight("agent", …)` for each.
3. R3. No test takes per-command holds or runs `claude --version` unless it asks to. The autouse fixture in `tests/conftest.py` stands in `_claude_version` returning None in every `factory.py` copy a test module loaded, so every session falls back. A test of per-command holds stands in its own version (`slots_on`). `test_the_suite_never_reads_claudes_version` asserts `factory._claude_version() is None` under the fixture, and fails if the stand-in is dropped.
4. R4. `COMMAND_SLOTS_TRIAL`, `SDLC_FACTORY_COMMAND_SLOTS` and the words "per-command trial" are gone from the scripts, tests, skills and docs. The check is `checks.md`, section *The trial switch is gone*.

**Every Bash call's shape is held (2026-12-14-10, 2026-12-14-8)**

5. R5. `BASH_TOOL_RE` matches the Bash tool's script with or without ` < /dev/null`. The pattern is `\beval .* (?:< /dev/null )?&& pwd -P >\| \S+\s*$`. `test_a_heredoc_command_holds_its_slot` and `test_a_redirected_command_holds_its_slot` run a heredoc and a `< file` command through `cmd_command_run` in the shape without the redirect. Each asserts that the session's log gains one line, that a `MACHINE_USE` row with step `command` is written, and that the output is the command's own. Both fail against today's regex. `test_a_script_that_is_no_bash_call_runs_unheld` still passes.
6. R6. `tests/fixtures/shell-prefix/` holds the three scripts Claude Code handed a real `CLAUDE_CODE_SHELL_PREFIX`: a plain command (`plain.txt`), a heredoc (`heredoc.txt`) and a `< file` redirect (`redirect.txt`). Beside them, `captured.json` names the `claude --version` they came from and the date. In each script the paths the harness wrote (its shell snapshot, its cwd file) are swapped for the placeholders `@SNAPSHOT@` and `@CWD_FILE@`, and nothing else is changed. `test_the_captured_prefix_scripts_are_held` is parametrized over the three files. It fills the placeholders with temp files and asserts that `BASH_TOOL_RE` matches and that `cmd_command_run` holds and logs each one, as in R5. It fails if a fixture is missing, if `captured.json` names no version, or if the regex misses a shape. `test_nothing_local` keeps any home path out of the fixtures.

**A held command's own timeout (2026-12-14-9)**

7. R7. A per-command session is started with `--settings` holding one `PreToolUse` hook, matcher `Bash`. The hook names a wrapper of the session's own (`sdlc-factory-command-timeout-<key>.sh`, in the git common dir, beside the prefix), which runs `factory.py command-timeout`. The wrapper is removed when the prefix is. A fallback session gets neither the hook nor the wrapper. `test_a_per_command_session_raises_its_calls_timeouts` checks the argv and the wrapper's presence and removal. `test_a_fallback_session_has_no_timeout_hook` checks the fallback.
8. R8. `command-timeout` reads the hook's JSON on stdin. When `tool_input.timeout` is a positive number, it prints a `PreToolUse` `hookSpecificOutput` whose `updatedInput` is the tool input with `timeout` raised by `COMMAND_WAIT * 1000`, capped at the session's raised `BASH_MAX_TIMEOUT_MS` (`bash_timeouts()`). The command and every other field are unchanged. With no timeout, with input it can't read, or for any tool but Bash, it prints nothing and exits 0. It never prints a `permissionDecision`. `test_command_timeout_*` covers each case, and a test asserts that no output it gives has `permissionDecision`.

**Settings sources (2026-12-14-11, 2026-12-14-12, 2026-12-14-13, nit 2026-12-14-14)**

9. R9. `settings_sources(root)` also lists the main checkout's `.claude/settings.json` and `.claude/settings.local.json` when `root` is a linked worktree (`main_checkout()`), with no path listed twice. `test_a_rule_in_the_main_checkouts_settings_falls_back` makes a real `git worktree`, puts a Bash rule in the main checkout's `settings.local.json` and then its `settings.json`, and asserts that `command_slots()` returns None from the worktree.
10. R10. `test_every_settings_source_is_read_for_bash_rules` is parametrized over every source `settings_sources()` lists: the user's `settings.json` and `settings.local.json`, the project's two, the main checkout's two, `managed-settings.json` and a `managed-settings.d/*.json` file. It puts a Bash rule in each in turn and asserts that `bash_rules()` names that path. One more case unsets `CLAUDE_CONFIG_DIR` and points `Path.home` at `tmp_path`, so dropping any source, or the `~/.claude` default, fails it.
11. R11. A settings file whose `env` sets `CLAUDE_CODE_SHELL_PREFIX` makes `command_slots()` fall back before the session starts, as the process environment does. A file whose `env` isn't a JSON object is named too, since what it sets can't be known. `test_a_settings_env_prefix_falls_back` covers the user's, the project's and a managed source, plus an `env` of `[]`.
12. R12. A `permissions.allow`, `deny` or `ask` that is present and not a list is named by `bash_rules()`. Today a string is iterated by character and a number raises `TypeError`. `test_a_settings_file_is_read_for_bash_rules` gains `{"permissions": {"allow": "Bash"}}` and `{"permissions": {"deny": 7}}`, both named, and fails today on each.

**A hand-built change stays hand-built (2026-12-13-22)**

13. R13. A step's wait row goes into `MACHINE_WAITS` only when the change folder already has `runs/`, the rule `_use_end()` already keeps. `test_a_check_on_a_hand_built_change_that_waits_makes_no_runs` waits a `machine_slots(..., record=folder)` past the grace on a folder with no `runs/`. It asserts that the folder still has no `runs/` and that `sdlc.py`'s hand gate still takes the change as built by hand. `test_a_held_command_prints_what_the_bare_command_prints` (with `runs/`) still finds the row.

**The hand gate on the board (2026-12-13-17)**

14. R14. While the hand gate (`_hand_slot()`) holds its slots, it keeps a hold in the factory's shape (`HOLD_NAME`/`HOLD_LOCK` from `factory_records`, lock taken before content). The hold has change, kind `gate`, step `gate`, weight, the slots taken, `since`, `admitted: "weight"`, and `cores` set to the gate weight's share. It is removed on every way out of the block, an exception included. `test_the_hand_gates_slots_count_as_used` asserts, inside the block, that `machine_use()`'s `used` and `by_kind["gate"]` equal the gate weight and that the factory's `read_hold()` reads the hold. After the block, it asserts no hold remains.
15. R15. While the hand gate waits, its ticket says why: `slots`, or `memory` when its slots were free but memory short. The ticket is rewritten atomically with every other field kept, as `factory.py`'s `_note_cause()` does. `test_the_hand_gates_wait_shows_its_cause` asserts that `gate_queue()` shows `slots`, then `memory`, and never `unknown`, for a waiting hand gate.
16. R16. Core's copies are pinned. `test_the_hold_copies_are_the_factorys` (in `tests/test_hand_gate.py`) asserts three things. A hold core writes reads the same through `factory.read_hold()` as one `machine_slots()` writes for a gate. The factory's `_clear_dead_holds()` leaves a live hand-gate hold and removes one whose lock is let go. A ticket core notes with a cause reads through `factory.read_ticket()` with that cause, one of `TICKET_CAUSES`.

**The docs**

17. R17. The factory README (*One machine budget*, *Per-command slots*), `docs/REFERENCE.md` (*The machine's share*), `docs/FEATURES.md` (`command-run`, plus a `command-timeout` item), `docs/CONTRIBUTING.md`, the factory build skill and `AGENTS.md` all say three things. Agents hold per command by default. A call's own timeout is raised by the wait. The hand gate's hold counts on the board. `AGENTS.md` says core writes three files for the factory (the ledger line, the gate ticket, the hand gate's hold). `tests/test_feature_map.py` fails if `command-timeout` has no map entry. The wording is checked by `checks.md`, section *The docs say per command by default*.

## Design

**Assumptions, each checked in the code or left open.**

- `command_slots()` is the one place that decides per-command versus whole-session (`factory.py` ~7450), and `agent_hold()`/`_claude()` act on its plan. Checked.
- `machine_use()` (sdlc.py ~3849) sums `used` only from live hold files. A gate ticket is dropped once its slots are taken (`_hand_slot()` ~4011). So a cause on a ticket can never count in `used`, and the hand gate needs a hold. Checked; this answers the intent's third question.
- The board reads both through `sdlc.machine_use()` and `sdlc.gate_queue()` (board.py ~170, ~177). `board.py` needs no edit. Checked.
- `_use_end()` already writes only into an existing `runs/` (factory.py ~5277). `_append_wait()` is the one writer that doesn't. Checked.
- Two things are not checked, because only a live session can check them. One: Claude Code reads the main checkout's project settings from a linked worktree. Two: it applies a `PreToolUse` hook's `updatedInput` with no `permissionDecision`, and merges `--settings` hooks with the host's. For the first, the design errs safe: reading an extra source can only add a fallback. For the second, a hook that is ignored leaves a call exactly as it is today. Both are in Verification.

**1. Default on (R1–R4).** The trial clause goes from `command_slots()`'s first `if`, and the `COMMAND_SLOTS_TRIAL` constant goes with it. The fallbacks stay as written, plus R9's and R11's additions. `COMMAND_SLOTS_OFF` and the audit (`command_audit()`) stay the safety net: a version whose calls slip through turns itself off. In `tests/conftest.py`, `no_command_slots` stops deleting the switch. It now does what `no_memory_reading` does: for every loaded `factory.py` copy (found as `_scripts_that_read_memory()` finds them), it stands in `_claude_version` as `lambda: None`. It still unsets `CLAUDE_CODE_SHELL_PREFIX`. `slots_on` stops setting the switch and keeps its own version stand-in. A test that runs `factory.py` as a subprocess with a fake `claude` on PATH falls back unless that fake answers `--version` with 2.1.346 or later. None does today, and the gate shows it if one starts to.

**2. The regex and the captured scripts (R5, R6).** `BASH_TOOL_RE` makes the redirect optional, as shown in R5. `_tool()` in `tests/test_machine.py` gains a `redirect=True` argument so the new tests can build the shape without it. The fixtures are captured once, before the build round that needs them, with a capture prefix: a `sh` script that copies `"$1"` to a numbered file and then `exec`s `bash -c "$1"`. A `claude -p` session is started with `CLAUDE_CODE_SHELL_PREFIX` naming that prefix, asked to run three Bash calls (`echo captured`; `cat <<'EOF'` … `EOF`; `cat < input.txt`). The paths are then swapped for placeholders by hand, and `claude --version` is recorded in `captured.json`. That capture is a paid call. The default is that the builder makes it inside its session and writes in `notes.md` what it ran. The person can capture the fixtures instead (see the questions). The test fills `@SNAPSHOT@` with an empty file and `@CWD_FILE@` with a temp path, and runs each script through `cmd_command_run` in the `_pool()` setup.

**3. The per-call timeout (R7, R8).** The harness's clock for a call starts before the prefix runs, and on timeout the harness kills the prefix's process. So `command-run` can neither subtract its wait nor hold the slot before the clock starts. The only place to act is the call's input, before it runs. `_claude()` does this when it has a plan. It writes a second wrapper (`COMMAND_TIMEOUT_HOOK = "sdlc-factory-command-timeout-{}.sh"`, same key, same `0o700`, `newline="\n"`), which `exec`s `uv run --quiet --script <FACTORY_SCRIPT> command-timeout --max <raised BASH_MAX_TIMEOUT_MS>`. It then appends `--settings '{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"<wrapper>"}]}]}}'` to the argv, and removes the wrapper in the same `finally` as the prefix. `command-timeout` is a new `@command` and pure but for stdin and stdout. It parses with `json.loads`, and on any failure prints nothing and exits 0, so a broken hook never blocks a call. The hook runs through the session's prefix like any harness script that isn't a Bash call, so `_run_unheld()` runs it holding nothing, and the audit doesn't count it (`ran_shell_calls()` counts Bash tool calls only). On Windows there is no plan, so there is no hook.

**4. Settings (R9–R12).** `settings_sources(root)` adds `main_checkout(root) / ".claude" / {settings.json, settings.local.json}` after the project's own pair, keeping order and removing duplicates by resolved path. A shared helper, `_settings_files(root)`, reads each existing source once and yields `(path, data or None)`, with None for a file that won't read as a JSON object. `bash_rules()` builds on it. It names a file when the data is None, when `permissions` is present and not an object, when any of `allow`/`deny`/`ask` is present and not a list (R12), or when any listed rule is not a string or matches `BASH_RULE_RE`. A new `prefix_settings(root)` names a file whose `env` is present and not an object, or whose `env` has `CLAUDE_CODE_SHELL_PREFIX`. `command_slots()` falls back when either function names anything. Its docstring and the README's fallback list name the settings `env`.

**5. The wait row (R13).** `_append_wait()` returns at once unless `(record / MACHINE_WAITS).parent.is_dir()`, the same test `_use_end()` makes. Its docstring says why: core reads `runs/` as the mark of a factory run. A factory run always has `runs/` before its first held step (`start` and `spec` make it, factory.py ~10336), so no factory row is lost.

**6. The hand gate's hold and cause (R14–R16).** Two copies go in `sdlc.py`, beside `_take_ticket()`, each docstring naming its original.

- `_take_hold(common, hold) -> (token, fd)` keeps the factory's order: open and lock `HOLD_LOCK`, then write `HOLD_NAME` by temp file and `os.replace()` (core's write, as in `_take_ticket()`). On an `OSError` it gives `(None, None)`, having removed what it made: no hold is never a failed gate.
- `_note_cause(common, token, cause)` reads the ticket, sets `cause` and replaces it atomically. An `OSError` or `ValueError` is dropped.

`_hand_slot()` records the cause the way `machine_slots()`'s `charge()` does: once each time the reason changes (`slots` when no slot is free for it, `memory` under pressure). Once it holds its slots, it takes the hold. It drops the hold in its own `finally`, before letting its slots go, so the hold is gone on every way out. The hold's `cores` is `machine_share(need, slots)`, from sdlc's pinned copy. Core removes only the hold it made. A dead hand-gate hold, from a killed process, is cleared by the factory's `_clear_dead_holds()`, as a dead factory hold is.

**7. Docs (R17).** The README's *Per-command slots* drops "With the trial on". It adds the settings `env` and the main checkout to the fallback list, and says a call's own timeout is raised by the wait. *One machine budget* says per command by default and that the hand gate's slots show on the board. REFERENCE.md's *The machine's share* is changed the same way. FEATURES.md gets the `command-timeout` item. CONTRIBUTING.md's conftest paragraph describes the version stand-in. The build skill's "(or, in the per-command trial, agents' commands)" becomes "(agents' commands, per command)". AGENTS.md's *The factory* drops "in the per-command trial" and says three files.

## Contracts touched

- **AGENTS.md, *The factory*: "the two files core writes for the factory to read" (the ledger line, the gate ticket). THIS CHANGES: the hand gate's hold makes it three.** The hold sits in the git common dir in the factory's own shape. It is written and removed only by the hand gate, for its own slots, and the factory reads and clears it as one of its own. The intent asks for it (2026-12-13-17) but says "unchanged in shape" only of the two existing files. This is a decision for the person to confirm, and `AGENTS.md` gets edited in this change to say so. The ticket's shape doesn't change: `cause` is a field the factory already writes and `read_ticket()` already reads.
- **"Every heavy step holds … in the per-command trial each Bash call it runs."** The intent's own decision turns the trial into the default. The wording changes to match, and no fallback is lost (R2).
- **"Permission rules still match the model's own command."** The prefix is untouched. The new hook changes only `timeout`, never `command`, and never gives a `permissionDecision`. So neither a host rule nor `auto` mode's classifier sees anything different (R8).
- **"`factory.py agent` is the one place the factory runs `claude`."** Still true. `command-timeout`, like `command-run`, is run by the harness, inside a session `agent` started. It runs no host command and calls no `claude`.
- **Core's copies of factory code are pinned** (`tests/test_modules.py`, `tests/test_hand_gate.py`). The two new copies are pinned by behaviour against the factory's readers and clearer (R16). The names they use (`HOLD_NAME`, `HOLD_LOCK`, `TICKET_CAUSES`) are already in `test_the_machine_records_names_stay_pinned`.
- **Writes before a WAIT.** Nothing new: the hold, the ticket's cause and the hook wrapper are state in the git common dir, like the slot and ticket locks. They dirty no checkout and approve nothing.
- **The retrospective's `surface`** is built from `@command` names, so `command-timeout` needs its FEATURES.md entry (R17), which `tests/test_feature_map.py` checks.
- **The scripts run on Windows.** Per-command holds stay off there (R2), so there is no hook there. The hand gate's hold locks through sdlc's existing `_try_lock()`, which imports its platform module inside the function. Every new `write_text` passes `newline="\n"`, and the new subprocess-free code adds no `subprocess.run`.
- **`.sdlc/work/` and core's mark of a factory run** (`runs/`). R13 restores it for a `check` that waits.

## Alternatives rejected

- **Keep an off switch (`SDLC_FACTORY_COMMAND_SLOTS=0`).** The intent says no switch. Every case where holds can't be relied on is a fallback `command_slots()` detects, and a version that misbehaves turns itself off through the audit's `COMMAND_SLOTS_OFF`, which a person can also write by hand.
- **Keep tests isolated with a test-only environment variable read by the script** (as `SDLC_NO_CPU_READING` is). That would be the switch again under another name. Standing in `_claude_version` from conftest isolates the suite with no new production knob.
- **Have `command-run` subtract its wait from the call's timeout, or start the harness's clock late.** It can do neither. The clock is the harness's and starts before the prefix runs, and the timeout kills the prefix's own process.
- **Raise only the session's `BASH_*_TIMEOUT_MS`** (today's partial fix). A call whose timeout the model sets ignores them.
- **Only document the timeout gap.** Cheaper, but the intent's Outcome asks that a wait never count. It stays open as the person's choice (questions).
- **A cause on the hand gate's ticket alone, for `used`.** The ticket is gone once the gate holds its slots, and `used` sums holds. Only a hold counts.
- **Put the hold writer in `factory_records.py`.** That module is core's read-only copy of the factory's parsing. Writing belongs in `sdlc.py` beside `_take_ticket()`, its sibling.
- **Capture the fixture from a trial run.** No trial will run, since the person chose to skip it.
- **Give `_append_wait()` its own folder outside `runs/`.** That would be a new record for the board to learn. Skipping it, as `_use_end()` already does, loses only a hand check's wait, which no reader shows.
- **Edit `board.py`.** The strip already reads holds and ticket causes through `sdlc.py`.

## Verification

Run with no person present:

- `./check.sh`: ruff, the formatter, `pytest -n auto` and `claude plugin validate --strict` all green, with no test collected as zero.
- `uv run --group dev pytest -q tests/test_machine.py tests/test_hand_gate.py tests/test_modules.py tests/test_board.py tests/test_feature_map.py`: green, with R1–R17's tests by name in the run.
- `uv run --group dev pytest -q -m portable`: green (the Windows set).
- `checks.md`, *The trial switch is gone*: `! git grep -nE 'COMMAND_SLOTS_TRIAL|SDLC_FACTORY_COMMAND_SLOTS|per-command trial' -- . ':!.sdlc/work' ':!.sdlc/retros'` exits 0.
- `checks.md`, *The docs say per command by default*: a `git grep` that `plugins/factory/README.md`, `docs/REFERENCE.md` and `AGENTS.md` each say holds are per command by default, and that `AGENTS.md` names the hand gate's hold among what core writes for the factory.

The person's, after the change lands:

- Run one real factory build on a supported `claude`. The `agent` steps print no audit `note`, and no `sdlc-factory-command-slots-off.json` appears in the git common dir. While the builder thinks, `/sdlc:board`'s machine strip shows its slot free, and it shows held while a command runs.
- In that build, a builder Bash call with a heredoc holds its slot: its change's `runs/machine-use.jsonl` gets a `command` row for it.
- With the pool's agent room held from another shell, a builder call with a short model-set `timeout` that waits for its slot still runs to the end. This confirms that Claude Code applies the hook's `updatedInput`. If it doesn't, the call is cut as before; record that in the change's notes for a follow-up.
- From a linked worktree, add a `Bash` rule to the main checkout's `.claude/settings.local.json`, start an `agent` step and see it take the whole-session hold. Then remove the rule.
- Run `sdlc.py gate` on a change built by hand while a factory gate is running. On the board, its card's wait says `waiting for slots`, and once it runs, its slots count in the strip's `used`.

