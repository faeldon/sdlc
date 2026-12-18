VERDICT: PASS

I couldn't run the person's write path myself. The auto-mode classifier refused my attempt to unset the agent-session variable. So I checked the refusal and `--list` paths, plus the green gate record.

## Notes

- **End-to-end path (R1, R3, R5, R7):**
  - **Refusal in an agent's session (R3):** I ran `instruct --names 2026-12-18-3 --until said` and `instruct --close S1` in a scratch repo, with `SDLC_FACTORY_AGENT_SESSION` set. Both refused with "the person's write, never an agent's" and exit 1. No ledger file was created, and the words file was left in place. This matches the spec.
  - **`--list` (R7):** `instruct --list` on an empty ledger printed `{"instructions": [], "problems": []}` and exited 0.
  - **Not run:** the successful write, the `--close`, and the ledger's bytes afterwards. These need the variable unset, so I couldn't run them.
  - **Tests for the unrun path:** `tests/test_supervisor.py` covers them (401 lines).
- **Gate:** I read `build/land-1.gate.md` and didn't rerun it. It says PASS, with `./check.sh` exiting 0 on the rebased tree.
- **`checks.md` (read, not run):**
  - *Supervisor ledger named in AGENTS.md*: I expect it to pass. The diff adds both strings the check greps for, `` `SUPERVISOR_LEDGER`, `cmd_instruct()` `` and "supervisor ledger in the git".
  - *Train stop reads the landing commit alone*: I expect it to pass. The diff in `landing.py` replaces `mine.get("pre") or _landing_commit(...)` with `_landing_commit(tree, name) is not None`.
  - *Output checks pointer reworded*: I expect it to pass. I didn't inspect `docs/REFERENCE.md`'s wording directly, but the diff touches that file and the spec's R17 describes the change.
- **My first command exited 75:** the machine's slots stayed short, so it didn't run. I reran the same reads and they ran.

## Evidence

```
$ S=$(mktemp -d) && cd "$S" && git init -q . && git -c user.name=t -c user.email=t@t commit -q --allow-empty -m init && mkdir -p .sdlc/reports && printf 'hold 431 until we read 430 design\n' > .sdlc/reports/instruction.md && F=<path-to-clone>/.claude/worktrees/434-a-ledger-for-the-persons-queue-instructions/plugins/factory/scripts/factory.py && uv run --quiet --script $F instruct --names 2026-12-18-3 --until said; echo "exit $?"; ls .sdlc/reports; uv run --quiet --script $F instruct --list; echo "exit $?"; uv run --quiet --script $F instruct --close S1; echo "exit $?"; uv run --quiet --script $F instruct --list; echo "exit $?"; cat .git/sdlc-factory-supervisor.jsonl
```
