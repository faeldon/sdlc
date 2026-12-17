# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1837c6d5-c429-4bc0-8160-179e57e0c4f2
Task: review

### Call 1

Command:
    cd .sdlc/work/426-*; ls -R; cat intent.md spec.md checks.md decisions.md build/round-1.gate.md 2>/dev/null; git diff main...HEAD --stat; git status --short
Exit: 0
Output:
        Plugin directory checks for <path-to-clone>/.claude/worktrees/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of wh

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
     M ../../../plugins/factory/agents/reviewer-code.md
     M ../../../plugins/factory/agents/reviewer-test.md
     M ../../../tests/conftest.py
     M ../../../tests/test_factory_decisions.py
     M ../../../tests/test_factory_edits.py
     M ../../../tests/test_factory_loop.py
     M ../../../tests/test_land.py
    ?? ./

### Call 2

Command:
    W=<path-to-clone>/.claude/worktrees/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews; git -C "$W" diff; cat "$W"/.sdlc/work/426-*/notes.md; env | grep -E 'SDLC_FACTORY_AGENT_SESSION|SDLC_CPUS'; grep -n "_train_stop" -A50 "$W"/plugins/factory/scripts/landing.py | grep -n "committed"
Exit: 0
Output:
    +    assert code == 0 and out["state"] == "stopped", out
    +    assert "moved_undo" not in out["put_back"][0], out
    +    assert _git(tree, "show", "HEAD:README.md").startswith("stale's one\n"), "its work stays"
    +
    +
     def test_the_behind_bound_is_the_base_branchs(tmp_path) -> None:
         """289 R2: `[land] behind` is read from the base branch alone, a whole number above 0,
         default 20; a change's own is never read, and a bad value warns and leaves the default."""
    # Notes

    - [ ] `_train_stop()`'s `committed = mine.get("pre") or _landing_commit(tree, name) is not None`
      (`plugins/factory/scripts/landing.py`): the `pre` half is redundant. A change with `pre` set is
      put back to `pre` (`_back_to()`), which is its landing commit, so `_landing_commit()` is already
      true there; no test can fail on deleting it. Drop it to `_landing_commit(...) is not None`
      alone, in a change that may touch production code (426 touched none).
    SDLC_CPUS=1
    SDLC_FACTORY_AGENT_SESSION=1
    77:3958-        # uncommitted (422): once a landing commit holds it, a reset to before the move would
    81:3962-        committed = mine.get("pre") or _landing_commit(tree, name) is not None
    82:3963-        if moved.get("undo") and moved.get("state") != "refused" and not undone and not committed:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews; grep -rn "agent-written text\|real replies\|reviewer-test.md\|reviewer-code.md" tests/ | cut -c1-220; cat .sdlc/work/426-*/build/round-1.md; grep -n "AGENT_SESSION_ENV\|SDLC_FACTORY_AGENT_SESSION" tests/*.py
Exit: 0
Output:
    $ for f in plugins/factory/agents/reviewer-code.md plugins/factory/agents/reviewer-test.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'reader of agent-written text' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'built from real replies, sever
    $ uv run --group dev ruff check tests/conftest.py tests/test_land.py tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py && uv run --group dev ruff format --check tests/conftest.py tests/test_land.py tests
    $ uv run --group dev pytest -q -p no:randomly tests/test_skills.py tests/test_factory_docs.py tests/test_nothing_local.py
    $ git diff --quiet -- plugins/factory/scripts scripts && git status --short
    ```
    tests/conftest.py:154:    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    tests/conftest.py:157:    monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)
    tests/test_autopilot.py:3171:    """378 R4: no host command the factory starts is given `AGENT_SESSION_ENV`, even while it is
    tests/test_autopilot.py:3173:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_autopilot.py:3174:    assert factory.AGENT_SESSION_ENV not in factory.child_env()
    tests/test_autopilot.py:3175:    assert factory.AGENT_SESSION_ENV not in factory.child_env(2)
    tests/test_autopilot.py:3176:    assert factory.os.environ[factory.AGENT_SESSION_ENV] == "1", "it never edits this environment"
    tests/test_factory_agent.py:2081:    """378 R4: every `claude` session `_claude()` starts is given `AGENT_SESSION_ENV`, and an
    tests/test_factory_agent.py:2090:    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
    tests/test_factory_agent.py:2093:    assert seen[-1].get(factory.AGENT_SESSION_ENV), seen[-1].keys()
    tests/test_factory_agent.py:2094:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_factory_agent.py:2096:    assert seen[-1].get(factory.AGENT_SESSION_ENV) == "1"
    tests/test_factory_agent.py:2103:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_machine.py:1595:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_machine.py:1597:    marker = factory.AGENT_SESSION_ENV

### Call 4

Command:
    test "$SDLC_FACTORY_AGENT_SESSION" = 1 && uv run --group dev pytest -q -p no:randomly tests/test_factory_edits.py tests/test_factory_decisions.py::test_tell_appends_a_direction_and_removes_the_words_file tests/test_factory_decisions.py::test_tell_refuses_outside_build tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_loop.py::test_a_direction_told_during_a_review_reads_as_direct_not_stop tests/test_factory_agent.py::test_an_agent_session_is_marked_and_tell_refuses_inside_one
Exit: 0
Output:
    ......................                                                   [100%]
    22 passed in 3.86s

### Call 5

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 3.98s

### Call 6

Command:
    git diff -U1 -- plugins/factory/agents
Exit: 0
Output:
    +   behaviour changed where the diff doesn't say so. A change that adds or narrows a **reader of
    +   agent-written text** (evidence, a decision's lines, a draft's split) needs tests built from
    +   real replies, several shapes of each, copied from what agents wrote (a change folder's
    +   `build/` and `reviews/`, in history), not only replies the builder invented; and every refusal
    +   it adds says how to fix the reply in one mend. A reader tested on invented replies alone, or a
    +   refusal that doesn't say how to fix the reply, is a finding.
     2. **Contract.** Every invariant in the policy doc the diff comes near.
    diff --git a/plugins/factory/agents/reviewer-test.md b/plugins/factory/agents/reviewer-test.md
    index 2b661f70..3cd0fc14 100644
    --- a/plugins/factory/agents/reviewer-test.md
    +++ b/plugins/factory/agents/reviewer-test.md
    @@ -74,2 +74,8 @@ ran, in either shell.
       first. A requirement a sound check proves is covered.
    +- **A reader of agent-written text.** A change that adds or narrows a reader of agent-written
    +  text (evidence, a decision's lines, a draft's split) needs tests built from real replies,
    +  several shapes of each, copied from what agents wrote (a change folder's `build/` and
    +  `reviews/`, in history), not only replies the builder invented; and every refusal it adds says
    +  how to fix the reply in one mend, which a test asserts. A reader tested on invented replies
    +  alone, or a refusal that doesn't say how to fix the reply, is a CHANGE.
     - **The edge cases the spec names**: empty, missing, boundary, error path, a second run of

