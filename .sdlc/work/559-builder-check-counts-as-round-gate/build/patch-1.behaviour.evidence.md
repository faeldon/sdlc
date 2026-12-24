# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: eae535d0-6917-420d-b3a2-0faff2fc15af
Task: patch-review

### Call 1

Command:
    cd .sdlc/work/559-builder-check-counts-as-round-gate && ls . build reviews 2>/dev/null; cat intent.md | head -80; echo ----; cat build/patch-1.md | head -80; echo; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    Only a revert of the words could fail it: the builder's prompt, the factory's README and the
    reference each name the attempt's `From: check` line, and neither the README nor `factory.py` still
    says a check records nothing.

    ```sh
    for f in plugins/factory/agents/builder.md plugins/factory/README.md docs/REFERENCE.md; do
      tr -s '[:space:]' ' ' < "$f" | grep -qF 'From: check' || { echo "$f: no From: check"; exit 1; }
    done
    for f in plugins/factory/README.md plugins/factory/scripts/factory.py; do
      if tr -s '[:space:]' ' ' < "$f" | grep -qE 'records nothing|recording nothing'; then
        echo "$f: still says a check records nothing"
        exit 1
      fi
    done
    ```
    # Decisions

    - [x] D1 (builder round 1, finding): An attempt taken from a check holds no test output, since `check` prints to the session that ran it, as the spec chose. `agents/reviewer-test.md` still tells the test reviewer to read the gate's record f
    - [x] R1 (person, patch): update test_land's expected gate attempt for the new `source` key, and check no other test pins the attempt's old shape

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/559-builder-check-counts-as-round-gate && cat .sdlc/work/559-*/build/patch-1.gate.md | head -30; git diff aed12270a2540443cd3407c7df7df3971c3e8e40 --stat | tail -3; git diff aed12270a2540443cd3407c7df7df3971c3e8e40 -- tests/test_land.py | head -40
Exit: 0
Output:
    -    # citation never run.
    +    # The session runs nothing: the mend answers a missing record, the reask a session that ran no
    +    # command (563).
         _replies(monkeypatch, NO_EXIT, ran="")
         code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
         assert code == 0, out
    @@ -5085,9 +5085,9 @@ def test_a_landing_mend_records_its_cause_beside_its_line(tmp_path, capsys, monk
         assert out["next"] == "reask", out
         code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
         assert code == 0, out
    -    # The mend's fresh session ran nothing and repeated the reply it replaced.
    +    # The mend's fresh session ran nothing.
         assert causes.read_text(encoding="utf-8").splitlines() == [
    -        "behaviour land-1 no-record", "behaviour land-1 reask never-run"
    +        "behaviour land-1 no-record", "behaviour land-1 reask no-evidence"
         ]  # fmt: skip
         assert mended.read_text(encoding="utf-8") == "behaviour land-1\nbehaviour land-1 reask\n"

    @@ -7888,6 +7888,51 @@ def test_a_train_landing_records_the_gate_that_covered_it(tmp_path, monkeypatch)
         assert _landed_line(root) == "Sdlc-Landed: by=person impact=minor gate=reused", "kept"

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/559-builder-check-counts-as-round-gate && for f in plugins/factory/agents/builder.md plugins/factory/README.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'From: check' && echo ok $f || echo MISSING $f; done; for f in plugins/factory/README.md plugins/factory/scripts/factory.py; do tr -s '[:space:]' ' ' < "$f" | grep -qE 'records nothing|recording nothing' && echo BAD $f || echo clean $f; done
Exit: 0
Output:
    ok plugins/factory/agents/builder.md
    ok plugins/factory/README.md
    ok docs/REFERENCE.md
    clean plugins/factory/README.md
    clean plugins/factory/scripts/factory.py

### Call 4

Command:
    SDLC_CPUS=${SDLC_CPUS:-2} uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike tests/test_round_gate.py 2>&1 | tail -8; sed -n 30,60p .sdlc/work/559-*/build/patch-1.gate.md
Exit: 0
Output:
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (18)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/559-builder-check-counts-as-round-gate. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

