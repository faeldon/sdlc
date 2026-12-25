---
id: 560
slug: read-only-commands-hold-no-slot
kind: spec
created: 2026-12-24
updated: 2026-12-24
---

# 560 — A read-only command an agent runs takes no machine slot · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

A **slot-free read** is a Bash call that passes the rule in R2 to R5. Tests are in
`tests/test_machine.py` unless another file is named.

Nits taken in: none

R1. **A slot-free read never enters the pool.** With every slot agents may hold taken, and with the
machine reporting memory pressure, `command-run` runs it at once. It leaves no hold, no ticket and
no row in `runs/machine-waits.jsonl`, `runs/machine-use.jsonl` or the machine history. A test
stands in a `machine_slots()` that raises when entered, and fails if a slot-free read reaches it.
A second test holds the agents' slots for real and fails if the read exits 75.

R2. **The rule starts from the acceptance checks' list.** A call is slot-free only when every simple
command in it passes `landing.read_only_command()` or is one of R3's two additions. A
parametrized test holds passing calls (`grep -rn keep src`, `cat README.md | head -n 5`,
`git diff --stat`, `grep -q a README.md && tail -n 2 README.md`) and refused ones, and fails if
any refused one runs unheld:
   - a `|`, `;`, `&&` or newline chain with one command off the list, such as
     `cat README.md; pytest -q`
   - a redirect, a substitution or an unquoted glob
   - `git status`, `git -C . log` and `git push`
   - `grep -R`, `grep -S` and `grep --dereference-recursive`
   - `find`, `rg` and `awk`

R3. **Two reads are added, for slots alone.** Both are refused if a file they name reaches outside
the working directory. A parametrized test covers each pass and each refusal below.
   - `sed -n <script> [file …]`, where the script only prints lines by number: `5p`, `1,40p`,
     `'10,$p'`, or several joined by `;`. Refused: `sed` without `-n`, `sed -i`, any option after
     the script, and any other script (`w out`, `1e date`, `s/a/b/p`, `/x/p`).
   - `ls`, with any options.

R4. **Paths are judged from where the command runs.** Relative paths resolve against
`command-run`'s working directory, which must be the session's checkout or inside it. An absolute
path that resolves inside that directory passes. One outside it, a `..` component, or a symlink out
is refused, as the list refuses them. A test covers each case, and a call run from outside the
checkout, which holds its slot.

R5. **Anything the script can't read for certain holds its slot.** This covers a script whose text
after `eval` isn't exactly one quoted command followed by the Bash tool's own ending, an error while
judging, and a call with a word that starts with `#`. A comment's apostrophe can hide a later
command, as in `true # it's`, then `pytest`, then `# '` on lines of their own. A test covers all
three. The captured scripts in `tests/fixtures/shell-prefix/` still hold, by
`test_the_captured_prefix_scripts_are_held`.

R6. **Output, exit and environment come through.** A slot-free read's stdout, stderr and exit equal
the bare command's, `grep -q` finding nothing (exit 1) included. The shell's directory is still
written for the next call. It keeps the agent-session marker and the session's `SDLC_CPUS`, and has
no `SDLC_MACHINE_HELD`, since it holds nothing. A test compares each with a bare run.

R7. **The audit counts it.** `command-run` adds one line to the session's log for a slot-free read,
as for a held call, before deciding which it is. A test runs two slot-free reads and one held call
through one log, gives `command_audit()` a stream showing three calls, and fails if
`COMMAND_SLOTS_OFF` is written. The audit's note says the missed calls ran outside the command
wrapper, not that they took no slot, and `test_an_unheld_command_turns_command_slots_off` asserts
those words.

R8. **Every other call holds as today.** The existing tests of `command-run`'s hold, wait, share and
use row pass, changed only where one would now run a slot-free read in the checkout.

R9. **The acceptance checks' list doesn't change.** `landing.py` isn't edited. `sed -n 1p README.md`
stays among the refusals of `test_read_only_command` (`tests/test_train.py`), and `ls src` is added
there, so the test fails if either addition reaches the acceptance checks.

R10. **The docs say it.** A `checks.md` section runs `grep -q slot-free` on each of
`plugins/factory/README.md`, `plugins/factory/MACHINE.md`, `docs/REFERENCE.md` and
`docs/FEATURES.md`, and passes when all four match.

## Design

**Where it goes.** All code is in `plugins/factory/scripts/factory.py`, beside `command_hold()`,
where the rest of the per-command slots live. It calls `landing.read_only_command()`,
`landing._simple_commands()` and `landing._path_refusal()`, and copies none of them.

**Reading the command.** Claude Code hands the wrapper a whole script: its setup, then
`eval '<command>' < /dev/null && pwd -P >| <file>`. A small function takes the text from the first
`eval`, splits it with `shlex`, and returns the command only when the words are exactly `eval`, one
command, an optional `< /dev/null`, and `&& pwd -P >| <file>`. Anything else returns None, which
means hold.

**Judging it.** `slot_free(script, root, cwd)` returns True or False:

1. `cwd` must resolve to `root` or inside it.
2. `_simple_commands()` splits the command. If it refuses, hold.
3. Each part is split into words. A word starting with `#` means hold.
4. Each absolute argument that resolves inside `cwd` is replaced, for judging only, by its relative
   path with `./` in front, so it can't be read as an option. The program's own name is never
   replaced, so `/bin/cat` is still refused.
5. A `sed` or `ls` part is judged by R3. Any other part is quoted again with `shlex.join()` and
   given to `read_only_command()` with `cwd` as its checkout.

An `OSError`, `ValueError` or `RuntimeError` on the way means hold. The command that runs is always
the script Claude Code gave, never the rewritten one.

**Running it.** `cmd_command_run()` keeps its order: a script that isn't a Bash call runs unheld and
unlogged, and a Bash call is logged. Then comes the one new step: if `slot_free()` says yes, return
`_run_unheld(command)`. A shell that can't start still prints its one line and exits 127.
`_run_unheld()` already gives a child the session marker and the environment R6 asks for. Its
docstring gains its second use.

**What the records show.** Slot-free reads leave the `command` figures: the use rows, the wait rows,
and so `Sdlc-Use: command`. Those lines then describe only calls that held a slot, which is what
sizing `[machine] slots` needs. The session's own `agent` row still includes the reads' CPU. The
measured fit hardly moves, since blocks under 2 seconds were never in its history.

**Docs.** These sentences become false and are edited:

- The factory README: *One machine budget* and *Per-command slots* (each Bash call takes the slot),
  the use rows in *The gate queue* (each Bash call adds a row), and the `child_env()` paragraph
  under *Mechanism* (`SDLC_MACHINE_HELD` for each Bash call).
- `MACHINE.md`: "A hold lasts while the step runs".
- `docs/REFERENCE.md`: *The machine's share* and the `Sdlc-Use` paragraph.
- `docs/FEATURES.md`: the `command-run` entry.
- In `factory.py`: the comments on `COMMAND_LOG` and `BASH_TOOL_RE`, the `--log` help, and the
  docstrings of `cmd_command_run()` and `command_audit()`.

**Boundaries.**

- **Always:** hold when in doubt, and log every Bash call.
- **Ask first:** adding any program beyond `sed -n` and `ls`, or letting reads outside the checkout
  through.
- **Never:** change a permission, an `allowed-tools` rule, the acceptance checks' list, a slot
  weight or a wait.

## Contracts touched

- **`[machine] slots` bounds what the factory starts.** `AGENTS.md` says every heavy step holds its
  weight, and that stays true. The README and `REFERENCE.md` say *each Bash call* takes a slot.
  **That promise changes**, and the docs change with it (R10).
- **What `Sdlc-Use: command` counts changes.** From this release it leaves out slot-free reads, so
  its `runs` falls against older `Close` commits. No key or format changes. `REFERENCE.md` says so,
  so a retrospective doesn't read the drop as agents running fewer commands.
- **The read-only list guards acceptance checks.** Its rules and callers are untouched (R9). The
  slot rule reads it, so a program added there later becomes slot-free too.
- **The session audit turns per-command holds off when the log falls short.** It compares counts of
  calls, and every Bash call is still logged first (R7).
- **`child_env()` for every child** (`tests/test_modules.py`). No new child process is added: the
  read runs through `_run_unheld()`.
- **Runs on Windows.** Per-command slots are off there, and nothing new is imported.
- **`[review] sensitive`.** `landing.py` is on it, and this change doesn't edit it.

This isn't a security boundary. Judging a call wrongly lets one command run outside the pool. It
grants nothing, since the permission rules have already decided the call.

## Alternatives rejected

- **Raise the agents' share of the pool.** It lets heavy commands through with the reads, and the
  bound is what keeps a gate's run honest.
- **Remove per-command holds, or hold only commands known to be heavy.** This is the subtraction. A
  list of heavy commands fails open: a host's test runner nobody listed would run beside a gate.
- **Use the acceptance list exactly as it is.** It refuses `sed -n` and every absolute path, so
  part of what the intent measured would go on waiting.
- **Add `sed -n` and `ls` to the acceptance list itself.** That widens what runs unattended at a
  landing, for a reason that has nothing to do with landings.
- **Add `find` and `rg`.** `find` can run and delete through many options. `rg` uses several cores
  by default and can run a program with `--pre`.
- **A short memory check before a read.** A read needs little memory, and the check would bring back
  the wait and the exit 75.
- **Leave slot-free reads out of the log, or log them apart.** Out of it, the audit would turn
  per-command holds off. Apart, nothing would read the difference, since the log is deleted when the
  session ends.
- **Tell agents to use the Read and Grep tools instead.** That is a prompt asking a model to work
  around the plugin's own queue. A rule in the script fixes it for every session.

## Verification

Run by the build and the gate:

```bash
uv run --group dev pytest -q tests/test_machine.py tests/test_train.py tests/test_unrun.py tests/test_modules.py
./check.sh
```

Healthy output is every test passing, with R1 to R7's tests among those collected, and `./check.sh`
exiting 0. `git diff --stat` names no `plugins/factory/scripts/landing.py`.

For the person, after it lands and with a gate and two or more builds running:

- A builder's reads return without a wait while `sdlc.py status` shows the agents' slots full.
- `status` never says per-command holds are off, and no `sdlc-factory-command-slots-off.json`
  appears in the git common dir.
- Over the next few changes, the `command` waits in `runs/machine-waits.jsonl` are for builds and
  tests, not reads.

