---
id: 377
slug: user-only-writes-ask
kind: spec
created: 2026-12-14
updated: 2026-12-14
---

# 377 — Keep a user-only skill's write steps the person's, even when a model reads its SKILL.md · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

The hook script is `scripts/guard.py`, and its tests are in `tests/test_guard.py`. Each transcript a test builds uses the entry shapes `tests/test_metrics.py` already records for real sessions (`user()`, `cmd()`, tool results, `isMeta` skill bodies, `origin.kind: task-notification`, `isCompactSummary`). Those helpers are imported or copied as they are, never written fresh from this spec.

R1. `hooks/hooks.json` holds two hooks. The `SessionStart` `startup` update check stays byte for byte. A new `PreToolUse` entry has matcher `Bash|PowerShell` and one `command` hook, `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/guard.py`, with a timeout of at most 10 seconds. `test_sdlc_loads_nothing_from_plugins` pins exactly these two and fails if either is changed, dropped or joined by a third.

R2. The guarded commands are derived, never listed by hand. `guarded()` in `guard.py` maps every `sdlc.py` subcommand that a `Bash(...)` rule in a `skills/*/SKILL.md` `allowed-tools` grants, and that is not in `READ_ONLY`, to the set of skills that grant it. It reads only the `sdlc` plugin's own `skills/` beside the script. A test builds the same map from `_bash_rules()` in `tests/test_skills.py` and asserts the two are equal. It also asserts these spot values: `new` → {intent}, `ship` → {ship}, `close` → {close, drop}, `drop` → {drop}, `sync` → {intent, spec, ship, triage}. It asserts that no `READ_ONLY` command is a key.

R3. `guard.py` keeps its own copy of `READ_ONLY`, since it can't import `sdlc.py`, whose dependencies aren't in its environment. `test_guard_read_only_is_sdlcs` asserts the copy equals `sdlc.READ_ONLY`, so adding a command to one without the other fails.

R4. **A step run outside its skill is refused.** The input is a `PreToolUse` Bash call whose command runs a guarded subcommand. The transcript's newest skill started by the person is none, or is a skill that doesn't grant that subcommand. For example, `/sdlc:status` was typed and then `sdlc.py new` is called. In that case `guard.py` prints one `hookSpecificOutput` with `"hookEventName": "PreToolUse"` and `"permissionDecision": "deny"`. Its `permissionDecisionReason` names the subcommand and each skill that grants it, as `/sdlc:<skill>`, and says to ask the person to start that skill. It exits 0. Tests cover no skill at all, another skill, and a skill of the factory (`/sdlc-factory:build`).

R5. **A step run inside its skill is left alone.** The newest skill started by the person grants every guarded subcommand in the command. In that case `guard.py` prints nothing and exits 0, so the skill's own `allowed-tools` grant decides as it does today, with no second prompt. This holds for the typed form (`<command-name>/sdlc:intent</command-name>`) and for the text form (` /sdlc:intent` that the session then starts with the Skill tool, the shape of `test_a_skill_the_session_starts_counts_as_typed`). It still holds when the slash command is followed by plain typed replies (an interview), `AskUserQuestion` results, `isMeta` skill bodies and tool results. A test covers each of these and fails if any of them sets off a decision.

R6. **Only the person starts a skill.** These never count as a skill the person started:
   - a harness entry (a task notification, or a compaction summary) that quotes `<command-name>/sdlc:intent</command-name>`
   - an assistant entry's Skill tool call
   - a tool result whose text names `/sdlc:intent`

   A typed slash command that isn't one of `sdlc`'s (`/compact`, `/sdlc-factory:land`) ends the earlier skill's span. One test per shape expects a deny for `sdlc.py new`.

R7. **Every way the command is written is matched.** All of these are matched:
   - every `sdlc.py <subcommand>` in the command, whatever path or quoting comes before it (`"${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py`, `"/abs/scripts/sdlc.py"`, `scripts/sdlc.py`, `python scripts/sdlc.py`)
   - each part of a chain joined by `&&`, `;`, `|` or a newline

   The call is refused when any one guarded subcommand isn't granted by the active skill. For example, `sdlc.py status && sdlc.py ship 012` under `/sdlc:status` is denied, and `sdlc.py preflight 012 && sdlc.py ship 012` under `/sdlc:ship` passes. Each of these is a test.

R8. **A call that isn't guarded costs no transcript read.** These calls print nothing and exit 0:
   - a call of another tool
   - a Bash call with no `sdlc.py` in it
   - a call of only `READ_ONLY` or ungranted subcommands (`status`, `vet`, `upgrade`, `accept`)

   Neither the transcript nor `metrics.py` is opened for them. The test gives a `transcript_path` that doesn't exist plus a loader stand-in that raises, and fails if either is touched.

R9. **When the guard can't tell, it asks; it never stays silent.** A guarded command whose transcript can't be read prints `"permissionDecision": "ask"` with a reason saying the guard couldn't tell whether the person started the skill. This covers a missing `transcript_path`, a path that doesn't exist, and an error while reading it. Input that isn't JSON, or holds no command, prints nothing, since there's nothing to guard. Every path exits 0 and never shows a traceback. Tests cover each case, including transcript lines of odd shapes (`message: null`, `content` as a dict, lines that aren't JSON) that must neither raise nor count as typed.

R10. `guard.py` reads the transcript through `metrics.py`'s own readers, loaded by path: `_lines`, `_entry_text`, `_only_tool_results`, `_harness`, `SKILL_RE`, `COMMAND_RE`. It holds no copy of them. Its PEP 723 block declares `dependencies = []`, and it imports nothing outside the standard library and `metrics.py`. `tests/test_modules.py` (or `test_guard.py`) asserts that `guard.py` neither imports `sdlc.py` nor runs a subprocess, and that its dependencies list is empty.

R11. `guard.py` follows the Windows rules: `test_windows.py`'s `SCRIPTS` lists it, so its existing checks cover it. `test_guard.py` is marked `portable`.

R12. **The factory never hits the guard.** No factory skill, factory agent or core agent runs `sdlc.py` in a bash block or a rule. `test_no_agent_or_factory_skill_runs_sdlc_by_hand` fails on one. `factory.py` reaches `sdlc.py` only as a subprocess, which no hook sees.

R13. `guide/process.md`'s *Confirm before write* says that a user-only skill's steps are never run by hand, and that the plugin's hook refuses them outside the skill the person started. `skills/setup/drafts.md`'s `.claude/settings.json` bullet says the same in a sentence: setup writes nothing new for it, because the hook ships with the plugin. `docs/REFERENCE.md` gets a block covering what is guarded, the deny, the ask, and `!` as the person's own way to run a step. `AGENTS.md` updates its map ("the one hook" becomes two, and `guard.py` joins *Modules loaded by path* as metrics' reader). `docs/FEATURES.md` updates the update check's "one hook" and adds a `the user-only guard` entry. Check: the `checks.md` section *User-only steps are documented*, which greps each file for its sentence.

R14. `.sdlc/setup.json` is re-recorded with this checkout's `sdlc.py record`, because `guide/` changed. Check: the gate's drift test, which fails while `sdlc.py drift` reports anything here.

## Design

**Assumptions, each checked or put to the person.**

- (A1) In Claude Code, a `PreToolUse` hook's `deny` is honoured in every permission mode, `auto` and `bypassPermissions` included. A hook that prints nothing leaves the call to the rules, the skill's `allowed-tools` grant included. This is the documented hook contract. It is checked live by the person in Verification, since no test can run the harness.
- (A2) The hook input carries `tool_name`, `tool_input.command` and `transcript_path`. The person's typed slash command is already written in that transcript when a later tool call fires. This is the shape `metrics.py` already reads from real sessions (`<command-name>/…`, `isMeta`, `_harness()`). Also checked live in Verification.
- (A3) Every skill in `skills/` is user-only: `test_skills.py` requires `disable-model-invocation: true` on each, so "a user-only skill's writes" means every non-read-only subcommand some skill grants.
- (A4) No factory skill or agent runs `sdlc.py` through Bash (checked by grep). `factory.py` calls it through `sdlc_path()` as a subprocess, which no hook sees.

**The piece: `scripts/guard.py`.** It is a small stdlib script, run by the plugin's new `PreToolUse` hook (R1) on every Bash or PowerShell call in a session where `sdlc` is enabled. It does three things in order, and each step returns as soon as it can:

1. Read the hook's JSON from stdin. Pull every `sdlc.py <subcommand>` out of the command with one regex, `sdlc\.py['"]?\s+([a-z][a-z-]*)`, the same quoted-path shape as `metrics.py`'s `HAND_GATE_RE`. Keep only the subcommands in `guarded()` (R2). If none are left, exit with no output (R8). This is the path nearly every call takes, and it opens nothing.
2. Load `metrics.py` by path. Read `transcript_path` with `metrics._lines()`. Walk back to the newest entry the person typed: `type: user`, not `isMeta`, not `_harness()`, not only tool results. That entry's text must either match `COMMAND_RE`/`SKILL_RE` or start, after whitespace, with `/<plugin>:<skill>`. Plain typed replies after it are skipped, so an interview doesn't end the skill (R5). A typed command that isn't `sdlc`'s ends the span (R6). An unreadable transcript gives `ask` (R9).
3. If the active skill is `sdlc:<s>` and `s` grants every guarded subcommand found, print nothing. Otherwise print the deny (R4) with its reason, for example: "`sdlc.py new` is a step of /sdlc:intent, which only the person starts. Ask them to type /sdlc:intent; never run its steps by hand." The model reads the reason and passes it on to the person.

`guarded()` parses each `skills/*/SKILL.md` frontmatter's `allowed-tools` list as text, keeping lines `- 'Bash(... scripts/sdlc.py <sub> ...)'`. It does this only on step 2's path, so the common call never reads a skill. It needs no YAML library. The test pins it to `test_skills.py`'s parse (R2).

**What it owns.** Nothing on disk. It writes no file, no cache and no state, and runs no subprocess. It reads three things: the hook's stdin, the session's transcript, and the plugin's own `skills/`.

**Edge cases the requirements name.** A chain is refused when any one step isn't the active skill's (R7). `close` is granted by both `close` and `drop`, so either skill passes it. `sync` likewise passes under any of its four skills. A step that runs after the skill finished, while the person's last slash command is still that skill, passes. That gap is accepted (see Boundaries). A compaction the person typed (`/compact`) ends the span, so a skill resumed after it is refused until the person types it again. An automatic compaction is `_harness()` and leaves the span alone. A sub-agent's Bash call carries the parent's transcript or its own. If it's the parent's, the parent's skill decides. If it's its own, it has no typed command and is refused. No agent runs a write, so neither case breaks a run.

**Boundaries.**
- *Always:* refuse a guarded step that isn't the active skill's, in any mode. Pass the active skill's own steps untouched. Print nothing on a call it doesn't guard.
- *Asks first:* when it can't read the transcript (`ask`, R9).
- *Never:* write, cache, or reach the network. Decide a call that isn't guarded. Return `allow`, which would skip a host's own `deny` or `ask` rules. Touch a host's settings files. Guard `factory.py`'s commands or the ungranted `sdlc.py` commands (`upgrade`, `accept`, `gate`, `run-cases`, `hosts`), which no skill runs as its step and which keep asking under the session's mode as today.

It guards against a helpful model, not an adversarial one. A same-user process that rewrites the transcript, or a command built to dodge the regex (an alias, `eval` of a built string), gets past it, as `AGENTS.md` says of autopilot's marker. No secret is involved: the record is what the person typed, which a model can't type for them.

## Contracts touched

- **"The plugin's only hook" (`AGENTS.md`, *Updates*; `test_sdlc_loads_nothing_from_plugins`). THIS CHANGES.** The update check stays the one advisory `SessionStart` hook. A second, `PreToolUse` hook is added, which decides: it denies, or it asks. This is a policy edit, made in `AGENTS.md`'s map, `FEATURES.md` and the test in the same change (R1, R13), and it is the person's decision to approve with this spec. It also puts a short `uv run` (a stdlib script, no dependencies) before every Bash call in a session where `sdlc` is enabled, factory agent sessions included.
- **Narrow `allowed-tools` (grants, never restricts).** Unchanged. The skills' rules still only grant. The hook is a separate restriction, and it stays silent exactly where a skill's grant applies (R5), so no skill's run gains a prompt.
- **Confirm before write; one WAIT per skill.** Kept. The hook asks no question inside a skill. The `ask` in R9 happens only when the transcript can't be read, never when the run is a normal one.
- **Mechanism vs. judgment / logic in the script.** The decision is code (`guard.py`), never a skill's prose. Skills are unchanged.
- **Modules loaded by path; `metrics.py` is pure.** `guard.py` loads `metrics.py` by path and uses its readers. `metrics.py` stays pure and unchanged: nothing is added to it and no copy of it is made. `guard.py` never imports `sdlc.py` (R10). Its `READ_ONLY` copy is pinned, following the repo's "copy pinned by a test" rule (R3).
- **A transcript's shape assumed, not read (`.sdlc/REVIEW.md`).** Every transcript-reading test uses `test_metrics.py`'s recorded shapes and the `_harness()` cases (R5, R6, R9). The live shape is the person's check in Verification.
- **The factory runs `sdlc.py` unattended under the person's yes.** Untouched. Its calls are subprocesses, which no hook sees, and its agents run no `sdlc.py` (R12). The factory's own `PreToolUse` `command-timeout` hook keeps working beside this one, because `guard.py` prints nothing on any call it doesn't guard and never sets `updatedInput`.
- **A host's permission rules are the host's.** Setup writes nothing new and never edits `permissions` for this. A hook `deny` can't be overridden by a host's `allow`, which is the point. `rules_fall_back()` reads settings rules, not plugin hooks, so 376's per-command holds aren't changed.
- **The scripts run on Windows.** Covered by R11. The matcher includes `PowerShell`, the second shell tool `metrics.py` knows.
- **Edits to `guide/`.** Re-record `setup.json` (R14). No `defaults/` change, so setup's `drift` gives a host nothing to draft.

## Alternatives rejected

- **`ask` rules that setup writes for each write command.** Claude Code evaluates `deny`, then `ask`, then `allow`. An `ask` rule would therefore outrank the skill's own `allowed-tools` grant and prompt again inside every skill on top of its WAIT, which the intent rules out. It would also protect only hosts that rerun setup and accept the rules, and a person could delete them.
- **A marker the skill passes and the script checks** (an env var, a flag, a file). A model that reads `SKILL.md` reads the marker too, and replays it. The intent's constraint forbids that.
- **Only the guide's word.** It changes nothing in `auto` mode, where the classifier can't know the command is a skill's step. It is kept as R13, but only next to a mechanism.
- **The check inside `sdlc.py` (each write command refuses).** The script runs as a subprocess, and nothing tells it which tool call or session started it. Reading "the newest transcript" from inside `sdlc.py` would guess at the session. It would also refuse the factory's own subprocess calls, or need a marker to let them through, which is the replayable secret again.
- **The guard as an `sdlc.py guard --hook` subcommand.** `sdlc.py` is over 11,000 lines with third-party dependencies. Loading it before every Bash call of every session costs far more than a stdlib script that exits on its first check.
- **Relying on a hook-level `if` filter, or on rule matching to skip the hook.** No capture in this repo shows how such filters match. 376 found matching to be version-dependent, and a filter that silently stopped matching would turn the guard off. The script's own first check is the filter, and a test pins it (R8).
- **`deny` when the transcript can't be read.** If Claude Code changed its transcript format, every skill's writes would stop until a release. `ask` keeps the person in the loop without breaking them, and the reason says why. This is left to the person below.
- **Guarding every non-`READ_ONLY` command (`upgrade`, `accept`, `gate`, `run-cases`, `hosts`).** No skill runs these as its step, so the bug (skipping a skill's later steps and its WAIT) doesn't apply to them. Several are run by hand on purpose: `REFERENCE.md` tells a person to run `sdlc.py upgrade`, and ship leaves `accept` without a rule so the person answers its prompt.

## Verification

Run unattended:

- `uv run --group dev pytest -q tests/test_guard.py tests/test_skills.py tests/test_windows.py tests/test_modules.py`: all pass, including R1–R12's tests.
- `uv run --group dev pytest -q -m portable`: passes, and `test_guard.py` is in it.
- `uv run --quiet --script scripts/sdlc.py accept NNN`: the `checks.md` section *User-only steps are documented* passes (R13).
- `uv run --quiet --script scripts/sdlc.py drift`: reports nothing (R14).
- `./check.sh`: green, ending with `claude plugin validate --strict` passing on the two-hook `hooks.json`.
- `echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | uv run --quiet --script scripts/guard.py`: prints nothing and exits 0.

The person's checks, in a live session on a scratch host with this checkout loaded (`claude --plugin-dir <path-to-clone>`). Each one rests on harness behaviour no test can run (A1, A2):

1. In `auto` mode, ask the model to "open a change for X" without typing `/sdlc:intent`. If it runs `sdlc.py new`, the call is refused with the reason naming `/sdlc:intent`, and nothing is created.
2. Type `/sdlc:intent`, answer its interview in plain text, and approve at the WAIT. `new` and `sync` run with no permission prompt beyond the WAIT's dialog.
3. Repeat step 1 under `bypassPermissions`. It is still refused.
4. Type `/sdlc:ship` on a ready change. `base`, `findings`, `ship` and `sync` run as they do today. `accept` still prompts, as it always has.
5. Run `! uv run --quiet --script "<plugin path>"/scripts/sdlc.py status` and then a guarded step with `!`. The person's own `!` command is not refused. If it is, `REFERENCE.md`'s note on `!` is wrong; fix it before landing.
6. Time a plain `ls` Bash call with and without the plugin enabled. The added delay is that of one `uv run` of a stdlib script, a fraction of a second. Write down the figure in `notes.md`.

