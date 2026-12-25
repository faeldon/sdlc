# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c10f5e5e-49ba-4b6b-bf41-0ae954133a5d
Task: review

### Call 1

Command:
    cd .sdlc/work/571-builder-check-runs-remote-first && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 430.2
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/571-builder-check-runs-remote-first && git diff $(git merge-base HEAD origin/main 2>/dev/null || git merge-base HEAD main) --stat | tail -15; cat .sdlc/work/571-builder-check-runs-remote-first/build/round-1.md | head -40; grep -n "SDLC_CPUS" -r /dev/null; echo $SDLC_CPUS
Exit: 0
Output:
    - **Taken as `Scope: round`:** I broke the scope condition in `take_check()`, and `…remote_first…` failed: `('full',…) != ('round',…)`.
    - **Clean 75 falls back:** I disabled the fallback return, and `…says_75_runs_the_check_here` failed: `75 == 0`.
    - **A tree-changing 75 decides:** I dropped `and not ran["changed"]`, and `…remote_decides…[edits]` failed: `0 == 75`.
    - **Stands only on `round_remote`:** I made the stale key `round_check`, and `…not_taken_on_a_changed…` failed on its `why` assertions.

    Each edit was put back, and each test passed again.

    ## Also changed

    - **Function order:** the full run's one failure was `test_each_command_sits_beside_its_handler[factory]`, which wants each command's handler directly above it. I moved `_remote_check()` above `cmd_check()`; that test and the gate tests the
    - **`plan.md`:** written first, then updated to add the `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` edits and the fallback choice.
    - **`notes.md`:** one unticked line. A taken remote check's `Changed:` digest was computed before the builder's report existed, so a landing's own path list won't match it, and the landing runs the full `check` instead of `land_rest`. That'
    - **Docs:** I updated `builder.md`'s paragraph on `check`, two places in the factory README, and two in `docs/REFERENCE.md`. In `docs/CONTRIBUTING.md`, the list of what runs `./check.sh` plainly named `factory.py check`, which in this repo

    The full run went through the main checkout's `factory.py`, so it ran the old code locally. The new behaviour starts once this change lands.

    - DECISION: [default: spec] After a remote exit 75, run the full `[commands] check` here, not `round_check`? Going ahead with `check` unless told otherwise.
      - OPTION: full `check` — keeps a builder's local run what it was, as the Outcome and Approach say ("runs here as today"); a fallback costs the whole suite here
      - OPTION: `round_check` — the same as `gate`'s fallback and lighter; a builder's local full run would no longer be the whole suite
    1

### Call 3

Command:
    uv run --group dev pytest tests/test_factory_gate.py -q -n 1 -k "check" 2>&1 | tail -8; git diff $(git merge-base HEAD main) -- plugins/factory/scripts/factory.py | head -220
Exit: 0
Output:
         machine = cfg["machine"]
         cpus = machine_pool.machine_share(machine["gate_weight"], machine["slots"])
    +    # 571: where a round gate would run `round_check` off this machine first, so does `check`.
    +    _, scope, _, extra = _round_command(root, base, command)
    +    remote = _base_command(root, base, "round_remote") if scope == "round" else None
    +    if remote is not None:
    +        decided = _remote_check(root, folder, base, remote, extra, cfg)
    +        if decided is not None:
    +            return decided
         try:
             with machine_pool.machine_slots(
                 root,
    @@ -6949,7 +7008,7 @@ def cmd_check(root: Path, ident: str) -> int:
         _record_check(root, folder, {
             "check": "PASS" if passed else "FAIL",
             "exit": "timeout" if done is None else str(done.returncode), "command": command,
    -        "tree": tree, "untracked": unseen, "seconds": seconds,
    +        "scope": "full", "tree": tree, "untracked": unseen, "seconds": seconds,
         })  # fmt: skip
         return 1 if done is None else done.returncode

