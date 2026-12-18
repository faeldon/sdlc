I've finished reading the diff and how the factory computes `SDLC_CHANGED`. Here is the review.

VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** There are three:
1. `SDLC_CHANGED`, which the factory sets.
2. The argument `check.sh` takes.
3. The gate's own coverage: a lighter round gate is a weaker control, so tampering with it is the main risk to check.

STRIDE, boundary by boundary:

- **Tampering with `SDLC_CHANGED` (spoofing or tampering).** `factory.py` builds it in `_round_command()` / `_changed_with_fork()`, not the agent or the change. It is `git diff --name-only --no-renames <fork>` plus untracked files, so a builder can't hide an edit to a trigger path from it. If a path holds a newline, there is no merge base, or the list is over `CHANGED_MAX`, the factory runs the full `check` instead. `child_env()` removes `ROUND_ENV` from every child except the round gate. `round_gate.left_out()` only uses the value in a `set.isdisjoint` against fixed literals, so it never reaches a shell, a path join or an eval.
- **Tampering by the change with its own gate (elevation).** `round_check` is read from the base branch's config (`_base_command(root, base, "round_check")`). So this change can't lighten its own round gate: its `round-1.gate.md` shows `Command: ./check.sh`, the full gate. A later change that edits `tests/round_gate.py` or `tests/conftest.py` to deselect more could at most weaken its own rounds. The landing gate still runs plain `./check.sh`, with no `--round`, and the conftest hook returns at once when `--round` is absent. Any test edit could already weaken the suite before this change, and `check.sh` stays under `[review] sensitive`.
- **`check.sh` argument parsing (input).** `case "$#:${1-}"` accepts no argument or exactly `--round`. Anything else exits 2 before any step runs, and `test_check_refuses_an_unknown_argument` pins this. The array expansion `${round[@]+"${round[@]}"}` is quoted and safe under `set -u` on bash 3.2. Nothing outside the script is interpolated.
- **Denial or repudiation.** Missing a fault is bounded: a fault only the left-out tests would catch is still caught by the landing's full gate. The gate record names the command it ran, so a round gate and a full gate can be told apart.
- **Secrets, dependencies, destructive operations.** The change adds no secret, no new dependency, and nothing that deletes, pushes or publishes. The two `checks.md` commands are read-only `grep`/`test` calls. The new tests run `pytest --co` in a subprocess, and `bash check.sh --rounds`, which exits before any step.

**Done well:**
- The list of changed paths is fully the factory's own, so the round's selection can't be steered from model output.
- An unknown `check.sh` flag fails closed rather than passing quietly as a gate.
- With no `SDLC_CHANGED`, nothing is left out.
- `test_round_gate.py` fails when a left-out file starts loading code that is neither a trigger nor listed in `UNTRIGGERED`, so the list can't quietly go stale.

**What I checked:**
- Read: `intent.md`, `decisions.md` (D1 is an open coverage default, not a security point), `checks.md`, `build/round-1.gate.md` (PASS, `./check.sh`, exit 0), and the diff of `.sdlc/config.toml`, `check.sh`, `tests/conftest.py`, `tests/round_gate.py`, `tests/test_round_gate.py`, `tests/test_hand_gate.py` and `docs/CONTRIBUTING.md`.
- In `factory.py`: `_changed_with_fork()`, `_round_command()` and the `ROUND_ENV` handling (lines 415–417, 1595–1626, 6852–6857).
- I ran no tests. My verdict rests on reading the code, and the gate's record is green.
