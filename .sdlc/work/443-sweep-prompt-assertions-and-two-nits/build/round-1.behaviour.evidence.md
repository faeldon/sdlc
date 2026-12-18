# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 80d44dfa-0b8b-4d47-a96e-71a819212e89
Task: review

### Call 1

Command:
    cd .sdlc/work/443-sweep-prompt-assertions-and-two-nits && ls && cat intent.md && ls build; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs

### Call 2

Command:
    git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
    70a5cf23 Close 442-split-the-factorys-questions-by-role-and-reason
    42295451 Split the factory's questions by role and reason
    83c769bd Close 439-fetch-hosts-before-the-retro-scan

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/443-sweep-prompt-assertions-and-two-nits && git status --short | head -20; git diff HEAD --stat | tail -10; ls .sdlc/work/443-sweep-prompt-assertions-and-two-nits/; cat .sdlc/work/443-sweep-prompt-assertions-and-two-nits/build/round-1.md | head -60
Exit: 0
Output:
    ## notes.md
    Two open items: the scan reads only prompts named `prompt`, `prompts` or `told`; and `test_land.py`'s own copy of `factory.py` is out of `slug_holding()`'s reach.

    - FINDING: The sweep's premise is narrower than the intent says. A slug can't hold a space, a capital letter, `:`, `/` or `.`, so almost all of the 18 assertions, `two things` and `name it` included, were already safe. Only four register-id
    - FINDING: Nit 2026-12-18-10's premise doesn't hold. The non-JSON path already set `mode` with the same `runs/` rule (its literal wins the dict merge), and so does the board, so the three never disagreed. `run_mode()` removes three copies o
    - DECISION: [default: spec] Test `run_mode()` with a change whose `runs/` folder is removed, rather than "a `runs/` folder that isn't read as a factory change"? Going ahead with the removed folder unless told otherwise.
      - OPTION: a change without `runs/` — under the one rule, this is the only other mode that exists, and the test checks all three readers agree in both states
      - OPTION: add a second signal to the rule (e.g. stage or records) so a `runs/` folder can be non-factory — this would invent behaviour the spec doesn't ask for and would change what `status` shows
      - WHY: the intent's own constraint that `status`'s output stays as it is today

    - UNTESTABLE: none

    ## Evidence

    ```
    $ uv run --group dev pytest -q tests/test_prompt_paths.py tests/test_factory_decisions.py::test_the_spec_prompt_offers_the_nits_on_the_intents_paths tests/test_factory_decisions.py::test_an_autopilot_spec_prompt_offers_no_nits tests/test_fa
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    $ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 443
    ```

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_prompt_paths.py tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_stalled.py tests/test_factory_seed.py tests/test_factory_decisions.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 27%]
    ........................................................................ [ 54%]
    ........................................................................ [ 81%]
    .................................................                        [100%]
    265 passed in 68.90s (0:01:08)

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py status --stalled --json 2>&1 | tail -5; git diff HEAD -- scripts/sdlc.py scripts/board.py
Exit: 0
Output:
             folder = Path(root, rec["dir"])
    -        mode = "factory" if (folder / "runs").is_dir() else "manual"
    -        reading = rec | {"mode": mode, "change": f"{rec['id']}-{rec['slug']}", "now": now}
    +        reading = rec | {
    +            "mode": run_mode(folder),
    +            "change": f"{rec['id']}-{rec['slug']}",
    +            "now": now,
    +        }
             reading |= stall(folder, reading)
             out.append({"change": reading["change"], "stage": rec["stage"],
                         "stalled": stalled_of(reading)})  # fmt: skip
    @@ -13962,7 +13972,7 @@ def cli_status(root: Path, home: Path, args) -> int:
                 "spec_filled": "spec.md" in rec["artifacts"] and "spec.md" not in rec["unfilled"],
                 # A landing stopped before its commit; one stopped after is in the ready list.
                 "land_stop": factory_records.read_land_stop(folder) if rec["stage"] == "test" else None,
    -            "mode": "factory" if (folder / "runs").is_dir() else "manual",
    +            "mode": run_mode(folder),
                 "change": f"{rec['id']}-{rec['slug']}",
                 "now": datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
             }  # fmt: skip

