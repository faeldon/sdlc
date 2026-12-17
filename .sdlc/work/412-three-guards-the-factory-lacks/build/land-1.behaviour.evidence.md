# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d1e4d033-3d13-4caa-81ab-0d44c345f87f
Task: land-review

### Call 1

Command:
    cd .sdlc/work/412-three-guards-the-factory-lacks && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -50
Exit: 0
Output:
    - A direction the person removes themselves (by `tell` or by hand) is no agent's stop.

    ## Open questions

    - Should the register check live in `gate` (before the gate runs) or in `verdicts` (as a problem
      that stops the round)? The builder picks the one that keeps `STEPS` and `WAYS` unchanged, and says
      why in `plan.md`.

    ## Approach

    In `cmd_open_seed()`, rerun the beyond-group nit check `start` makes (`nits_beyond()` against
    `_seed_nits()`) before `new`, refusing with `start`'s words. Where `agent` starts a builder or
    resolver session, note the newest person's-write ledger row for the change; in `session_edits()`,
    when a row was added during the session but `decisions.md` ends with that direction's line gone,
    record a stop naming it. In `verdicts` (or `gate`), when the round's tree changes the register
    relative to the change's base, add a problem naming `.sdlc/work/inbox.md` and `entries.md`. Add the
    rule to `builder.md` beside "never commit".
    # Decisions

    - [x] D1 (builder round 1, finding): The `tell` tests (the 378 tests in `tests/test_factory_edits.py`) fail when run from inside a builder session, because `SDLC_FACTORY_AGENT_SESSION` is set there and `tell` refuses. I ran every test with

### Call 2

Command:
    git diff --stat 7790eeb8eb292c2216b04ce5e88a8491ebf735a5...HEAD
Exit: 0
Output:
     .../reviews/round-1/behaviour.md                   |  18 +
     .../reviews/round-1/code.md                        |  18 +
     .../reviews/round-1/docs.md                        |  14 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  51 ++
     .../runs/machine-waits.jsonl                       |  66 ++
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/step.md                                   |   6 +
     plugins/factory/README.md                          |   3 +-
     plugins/factory/agents/builder.md                  |   4 +-
     plugins/factory/scripts/factory.py                 | 138 +++-
     plugins/factory/scripts/run_state.py               |  29 +-
     tests/test_factory_edits.py                        |  85 +-
     tests/test_factory_seed.py                         |  29 +
     31 files changed, 1862 insertions(+), 39 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/412-three-guards-the-factory-lacks && head -30 .sdlc/work/412-three-guards-the-factory-lacks/build/round-1.gate.md; git diff 7790eeb8eb292c2216b04ce5e88a8491ebf735a5...HEAD -- plugins tests | head -500
Exit: 0
Output:
    +    ran = []
    +    real_sdlc = factory._sdlc
    +
    +    def sdlc_spy(args, cwd):
    +        ran.append(args[0])
    +        return real_sdlc(args, cwd)
    +
    +    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    +    code, out = _run(capsys, factory.cmd_open_seed, root, O_IDEA)
    +    assert code == 1, out
    +    [why] = [r for r in out["refusals"] if N_TAKEN in r]
    +    assert "009-keep-drafts" in why and f"start {O_IDEA}" in why, why
    +    assert "new" not in ran, ran
    +    assert _git_state(root) == git and _tree(root) == files
    +    assert not (folder / "opened").exists()
    +
    +
     @pytest.mark.portable
     def test_nits_beyond_reads_a_tier_2_intents_approach_too(tmp_path) -> None:
         """371 R13, R14: a Tier 2's ids taken in on the intent's Approach line, which the landing

### Call 4

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 2 tests/test_factory_edits.py tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................                                                       [100%]
    18 passed in 40.18s

