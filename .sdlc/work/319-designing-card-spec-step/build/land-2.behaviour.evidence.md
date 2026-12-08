# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c9bddcd1-dd8b-4605-a3b2-6b21a4be4901
Task: land-review

### Call 1

Command:
    ls -R .sdlc/work/319-designing-card-spec-step && git log --oneline 1b1ac4e2f72db1f37be734797e373413144a6c1e..HEAD && git diff --stat 1b1ac4e2f72db1f37be734797e373413144a6c1e...HEAD && git status --short
Exit: 0
Output:
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-ui.sessions                      |   2 +
     .../runs/reviewer-ux.sessions                      |   2 +
     .../work/319-designing-card-spec-step/runs/step.md |   6 +
     scripts/board.py                                   |  46 +-
     scripts/factory_records.py                         |  57 +-
     tests/fixtures/board/build.sh                      |   3 +-
     .../board/changes/015-draft-filters/intent.md      |  21 +
     .../015-draft-filters/runs/spec-writer.sessions    |   1 +
     .../board/changes/015-draft-filters/spec.md        |   4 +
     .../board/changes/016-draft-folders/intent.md      |  21 +
     .../changes/016-draft-folders/runs/costs.jsonl     |   1 +
     .../changes/016-draft-folders/runs/spec-draft.md   |   5 +
     .../016-draft-folders/runs/spec-writer.sessions    |   1 +
     .../board/changes/016-draft-folders/spec.md        |   4 +
     tests/test_board.py                                | 123 +++-
     54 files changed, 3233 insertions(+), 20 deletions(-)
     M .sdlc/work/319-designing-card-spec-step/runs/land-step.md
     M .sdlc/work/319-designing-card-spec-step/runs/land-times.jsonl
     M .sdlc/work/319-designing-card-spec-step/runs/reviewer-behaviour.sessions

### Call 2

Command:
    git diff 1b1ac4e2f72db1f37be734797e373413144a6c1e...HEAD -- scripts tests
Exit: 0
Output:
    +     {"stage": "plan", "mode": "factory", "progress": {"kind": "spec", "paused": True}},
    +     "answer the spec draft's question in the session running /sdlc-factory:spec 016 (rerun it "
    +     "if that session ended)"),
         ("red gate", {"gate": {"current": True, "verdict": "FAIL"}},
          "the gate is red: read build/gate.md, fix it, then sdlc.py gate 016"),
         # 291 R13: a change held until what it waits on lands.
    @@ -1765,6 +1879,13 @@ def test_the_board_fixture_shows_every_card_state(tmp_path: Path, monkeypatch) -
         assert columns == {"planned", "designing", "building", "ready", "landing", "needs-you"}, columns
         factory_cards = [c for c in cards.values() if c["mode"] == "factory"]
         assert any(c.get("progress") and c["progress"]["steps"] for c in factory_cards), "a step track"
    +    # 319: a card under Designing whose spec-writer runs, and one whose draft waits on the person.
    +    specs = {
    +        c["progress"]["steps"][0]["state"]
    +        for c in factory_cards
    +        if (c.get("progress") or {}).get("kind") == "spec" and c["column"] == "designing"
    +    }
    +    assert specs == {"current", "paused"}, specs
         assert any(c.get("stopped") for c in factory_cards), "a stopped run"
         # 260: a stop the supervisor is mending, and one waiting on the person, each with long
         # problems, so the shots show the one-line state and the fold.

### Call 3

Command:
    cat .sdlc/work/319-designing-card-spec-step/reviews/round-2/behaviour.md; cat .sdlc/work/319-designing-card-spec-step/runs/land-step.md; ls .sdlc/work/319-designing-card-spec-step/build; head -30 .sdlc/work/319-designing-card-spec-step/build/round-2.gate.md
Exit: 0
Output:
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
          ❯ agents: sdlc:insight

### Call 4

Command:
    grep -n "e2e\|mktemp\|tmp\." .sdlc/work/319-designing-card-spec-step/build/round-2.behaviour.evidence.md | head -30; ls -d ${TMPDIR}tmp.yYlnBJctHv /tmp/tmp.yYlnBJctHv 2>/dev/null; cat tests/fixtures/board/build.sh; git log --oneline -8 1b1ac4e2
Exit: 0
Output:
        mv "$step.new" "$step"
      fi
      verdict=$(sed -n "s/^$name //p" "$changes/gates")
      if [ "$verdict" = fail ]; then
        printf 'red\n' > "$tree/RED"
      fi
      g -C "$tree" add -A
      g -C "$tree" commit -q -m "$name"
      if [ -n "$verdict" ]; then
        (cd "$tree" && uv run --quiet --script "$sdlc" gate "$name" > /dev/null) || true
      fi
    done
    1b1ac4e2 A change the landing review kept goes back to the factory, not to ship by hand
    ae1d52d6 Close 313-host-skill-cases
    c97a9847 A host declares its own skills' cases, and ship and the landing run them
    9557a43a Close 310-gate-faster
    d3a7487f The train reads git once per question, and the slow and drifted tests are pruned
    23e893be File 2026-12-08-19
    93faea67 File 2026-12-08-18
    431b017c Close 312-split-sdlc-py

### Call 5

Command:
    S=<tmp>/tmp.yYlnBJctHv; ls -R $S/bin; ls $S; cat $S/e2e.sh; echo ----; cat $S/bin/claude; echo ----; cat $S/look.py
Exit: 0
Output:
    n = len(os.listdir(S + "/out"))
    open(S + "/out/during-%d.json" % n, "w").write(json.dumps(keep))
    text = "---\nid: 001\n---\n\n# spec\n\n## Requirements\n\n- R1. Drafts reopen.\n"
    print(json.dumps({"type": "result", "result": text, "is_error": False, "total_cost_usd": 0.01, "num_turns": 1,
                      "duration_ms": 10, "usage": {"input_tokens": 1, "output_tokens": 1}}))
    ----
    import json, os, subprocess, time, urllib.request
    S = os.environ["SCRATCH"]; W = os.environ["WT"]
    p = subprocess.Popen(["uv", "run", "--quiet", "--script", W + "/scripts/sdlc.py", "board", "--port", "5392"],
                         cwd=S + "/repo", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(100):
        try:
            d = json.load(urllib.request.urlopen("http://127.0.0.1:5392/state.json", timeout=5))
            break
        except Exception:
            time.sleep(0.2)
    p.terminate(); p.wait()
    for c in d.get("changes", d.get("cards", [])):
        g = c.get("progress") or {}
        print(c.get("column"), g.get("steps"), "elapsed", g.get("elapsed"), "| next:", c.get("next"))

### Call 6

Command:
    sh <tmp>/tmp.yYlnBJctHv/e2e.sh <path-to-clone>/.claude/worktrees/319-designing-card-spec-step
Exit: 0
Output:
    == during first draft
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "current", "label": "spec"}], "round": null, "limit": null, "step": "spec", "paused": false, "stopped": false, "problems": [], "moves": null, "early":
    == draft in
    designing [{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}] elapsed None | next: answer the spec draft's question in the session running /sdlc-factory:spec 001 (rerun it if that session ended)
    == during revision
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "current", "label": "spec"}], "round": null, "limit": null, "step": "spec", "paused": false, "stopped": false, "problems": [], "moves": null, "early":
    == revised draft in
    designing [{'name': 'spec', 'state': 'paused', 'label': 'spec draft'}] elapsed None | next: answer the spec draft's question in the session running /sdlc-factory:spec 001 (rerun it if that session ended)
    == sessions
    1c48bea2-bdee-4e5c-8b7a-c7c925646696
    == during recheck
    [{"column": "designing", "progress": {"kind": "spec", "steps": [{"name": "spec", "state": "paused", "label": "spec draft"}], "round": null, "limit": null, "step": "spec", "paused": true, "stopped": false, "problems": [], "moves": null, "ear
    == spec written, design
    designing None elapsed None | next: plan mode, then build it

### Call 7

Command:
    uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track tests/test_board.py::test_a_run_without_a_record_has_no_track tests/test_board.py::test_an_upgrade_pauses_the_step_track tests/test_board.py::test_the_board_fixture_shows_every_card_state tests/test_board.py::test_the_next_step_follows_precedence -q -p no:cacheprovider
Exit: 4
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ERROR: not found: <path-to-clone>/.claude/worktrees/319-designing-card-spec-step/tests/test_board.py::test_the_next_step_follows_precedence
    (no match in any of [<Module test_board.py>])


    no tests ran in 1.34s

### Call 8

Command:
    grep -n -A3 "parametrize.*PRECEDENCE" tests/test_board.py; git status --short
Exit: 0
Output:
     M .sdlc/work/319-designing-card-spec-step/runs/land-step.md
     M .sdlc/work/319-designing-card-spec-step/runs/land-times.jsonl
     M .sdlc/work/319-designing-card-spec-step/runs/reviewer-behaviour.sessions

### Call 9

Command:
    grep -n -B6 "PRECEDENCE" tests/test_board.py
Exit: 0
Output:
    1456-
    1457-
    1458-# `next_action()`'s precedence, highest first: each state's fields, and the step it names when
    1459-# it is the highest a card holds. A card in two states names the higher one's step, whatever
    1460-# else it holds, but for the pairs in `BOTH`; two states that set `stage` to different values
    1461-# can't overlap.
    1462:PRECEDENCE = [
    --
    1566-    return entry
    1567-
    1568-
    1569-@pytest.mark.portable
    1570-@pytest.mark.parametrize(
    1571-    "high, low",
    1572:    [(PRECEDENCE[i], PRECEDENCE[j]) for i in range(len(PRECEDENCE))
    1573:     for j in range(i, len(PRECEDENCE))],

### Call 10

Command:
    grep -n -A8 "for j in range(i, len(PRECEDENCE))\]," tests/test_board.py
Exit: 0
Output:
    1573:     for j in range(i, len(PRECEDENCE))],
    1574-    ids=lambda s: s[0],
    1575-)  # fmt: skip
    1576-def test_a_card_in_two_states_names_the_higher_ones_step(high, low) -> None:
    1577-    """Rounds 1 and 2 of 098 each found one more pair of states `next_action()` put in the
    1578-    wrong order: every pair that can overlap is pinned here, by the full text of its step."""
    1579-    entry = _in_states(high[1], low[1])
    1580-    if entry is None:
    1581-        pytest.skip(f"{high[0]} and {low[0]} set different stages")

### Call 11

Command:
    uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track tests/test_board.py::test_a_run_without_a_record_has_no_track tests/test_board.py::test_an_upgrade_pauses_the_step_track tests/test_board.py::test_the_board_fixture_shows_every_card_state tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step -q -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .............ss.........ss..............................s.sssssssss..... [ 27%]
    ..................s..................................s.........ss....... [ 55%]
    ......ss.....sssssssss.................sssss.ss........sss.......sss.... [ 83%]
    ..sss.....sss....sss....ss....s.............                             [100%]
    206 passed, 54 skipped in 13.51s

