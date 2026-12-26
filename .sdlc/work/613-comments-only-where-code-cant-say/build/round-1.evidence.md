# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b601be70-2383-45d0-be2a-fef5eeec667a
Task: build

### Call 1

Command:
    ls .sdlc/work/613-comments-only-where-code-cant-say && cat .sdlc/work/613-comments-only-where-code-cant-say/*.md && git status --short && echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    ## Constraints

    - Keep each addition short: a few lines in the builder's prompt, one check in the code reviewer's
      readability pass. The builder's prompt is already about 24,600 bytes.
    - No new reply line, verdict or mend cause: an unneeded comment is an ordinary `CHANGE`.
    - The rule never asks a later change to remove comments it didn't add.

    ## Open questions

    None.

    ## Approach

    In `agents/builder.md`, where it says how to write code (beside its rule against burying a
    decision in a comment), add the rule: the three kinds allowed, the three not, and that a shortcut's
    reason is a `DECISION` line or a note. In `agents/reviewer-code.md`'s readability pass, add the
    check: each comment the diff adds that isn't one of the three kinds is a `CHANGE` line asking for it
    to be removed. Pin both with a test beside the existing tests of these prompts' wording.
    ?? .sdlc/work/613-comments-only-where-code-cant-say/
    SDLC_CPUS=1

### Call 2

Command:
    grep -n -i "comment" plugins/factory/agents/builder.md plugins/factory/agents/reviewer-code.md; grep -n -i "readab" plugins/factory/agents/reviewer-code.md; grep -rln "reviewer-code.md\|builder.md" plugins/factory/tests tests | head
Exit: 0
Stages: 2 0
Output:
    plugins/factory/agents/builder.md:157:turns out to have wrong. Don't guess at one, and don't bury it in a comment. Raise it, one line
    plugins/factory/agents/builder.md:348:through its command wrapper, but not for one holding a comment, a heredoc, a loop or another
    3:description: Reviews one change's uncommitted diff for correctness against its spec, readability, architecture and cost, and returns a VERDICT with each required change as a CHANGE line. Run by /sdlc-factory:build's supervisor as its own
    80:3. **Readability and architecture.** Names, control flow, existing patterns followed or a new one
    ugrep: warning: plugins/factory/tests: No such file or directory
    tests/test_factory_docs.py
    tests/test_evidence_record.py
    tests/test_factory_depth.py
    tests/test_archive.py
    tests/test_factory_decisions.py
    tests/test_autopilot.py
    tests/test_skills.py
    tests/test_land.py
    tests/test_factory_seed.py
    tests/test_factory_loop.py

### Call 3

Command:
    sed -n 70,100p plugins/factory/agents/reviewer-code.md; echo ----; sed -n 95,135p plugins/factory/agents/builder.md; echo ----; grep -rln "reviewer-code" tests | xargs grep -n "def test_.*\(prompt\|builder\|reviewer\)" | head -40
Exit: 0
Stages: 0 0 0
Output:
    tests/test_factory_agent.py:952:def test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed(
    tests/test_factory_agent.py:1070:def test_the_builder_s_evidence_is_mended_once_a_round(tmp_path, capsys, monkeypatch):
    tests/test_factory_agent.py:2065:def test_a_direction_written_mid_run_is_in_the_next_builder_prompt(tmp_path, capsys, monkeypatch):
    tests/test_factory_agent.py:2086:def test_a_restarts_fresh_builder_is_told_every_direction(tmp_path, capsys, monkeypatch):
    tests/test_factory_agent.py:2137:def test_the_decided_prompt_says_every_answer_stands(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_agent.py:2147:def test_reviewers_arbiter_and_approver_are_told_the_directions(tmp_path, capsys, monkeypatch):
    tests/test_patch_round.py:709:def test_train_round_reviewers_by_kind(cause, kept, paths, due, joins, want) -> None:
    tests/test_archive.py:863:def test_what_the_verifier_dropped_is_counted_on_each_reviewer(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:1999:def test_trailer_builders_swallow_only_git_and_read_failures(tmp_path, monkeypatch) -> None:
    tests/test_factory_decisions.py:1101:def test_ask_says_rebuild_for_a_reviewer_s_default_never_built(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:1142:def test_ask_says_ship_once_a_later_builder_report_built_it(tmp_path, capsys, rnd, line, then):
    tests/test_factory_decisions.py:1543:def test_the_restart_prompt_carries_the_escalation(tmp_path, capsys, claude) -> None:
    tests/test_factory_decisions.py:1574:def test_the_restart_prompt_carries_the_persons_words(tmp_path, capsys, claude) -> None:
    tests/test_factory_decisions.py:1888:def test_the_spec_prompt_names_the_upgrade(tmp_path, capsys, claude) -> None:
    tests/test_factory_decisions.py:1902:def test_the_upgraded_build_resumes_the_builder_into_round_p(tmp_path, capsys, claude) -> None:
    tests/test_factory_decisions.py:1948:def test_reviewers_and_approver_are_told_of_the_upgrade(tmp_path, capsys, claude) -> None:
    tests/test_factory_decisions.py:2819:def test_the_spec_prompt_offers_the_nits_on_the_intents_paths(
    tests/test_factory_decisions.py:2839:def test_an_autopilot_spec_prompt_offers_no_nits(tmp_path, capsys, claude, monkeypatch) -> None:
    tests/test_skills.py:514:def test_review_pr_spawns_ship_s_reviewers_and_quotes_nothing() -> None:
    tests/test_skills.py:1269:def test_the_factory_reviewers_weigh_their_nits() -> None:

### Call 4

Command:
    sed -n 300,345p tests/test_factory_docs.py; sed -n 1,40p tests/test_factory_docs.py; sed -n 1260,1300p tests/test_skills.py; sed -n 150,162p plugins/factory/agents/builder.md
Exit: 0
Output:
        plugin's own repo is never asked."""
        flat = " ".join((ROOT / "skills" / "bug" / "SKILL.md").read_text(encoding="utf-8").split())
        run = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py upstream'
        assert run in flat
        step = flat[flat.index("## Step 1") : flat.index("**Where it came in.**")]
        assert "in the host's own work, or in the plugin" in step
        assert "`own_repo` is true" in step and "never ask" in step
    When the build departs from `plan.md`, update `plan.md`: a plan that no longer says what was built
    misleads the review that reads it.

    ## Decisions that aren't yours

    Some calls belong to the person, not to you: a trade-off the spec leaves open, a policy, a change
    of scope, anything the intent's constraints or the policy doc don't settle, and anything the spec
    turns out to have wrong. Don't guess at one, and don't bury it in a comment. Raise it, one line
    each, in your report:

    ```
    - DECISION: [blocking] Keep reopened drafts forever, or 30 days? Recommend 30 days.
      - OPTION: 30 days — within the spec's storage limit; an old draft is gone

### Call 5

Command:
    uv run --group dev pytest tests/test_skills.py::test_a_comment_is_written_only_where_the_code_cant_say_it -q 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_skills.py:1286: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_a_comment_is_written_only_where_the_code_cant_say_it
    1 failed in 0.62s

### Call 6

Command:
    uv run --group dev pytest tests/test_skills.py::test_a_comment_is_written_only_where_the_code_cant_say_it -q 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 0.06s

### Call 7

Command:
    uv run --group dev pytest tests/test_skills.py::test_a_comment_is_written_only_where_the_code_cant_say_it -q 2>&1 | grep -E "assert|passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    >       assert "comments already there are left" in readability
    E       AssertionError: assert 'comments already there are left' in '**Readability and architecture.** Names, control flow, existing patterns followed or a new one justified, module boun...he requirement that sets it, write a `CHANGE` line
    1 failed in 0.09s

### Call 8

Command:
    uv run --group dev pytest tests/test_skills.py::test_a_comment_is_written_only_where_the_code_cant_say_it -q 2>&1 | grep -E "^E|passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: an external reference
    E           assert 'an external reference' in "**Comments.** Write one only where the code can't say it: a link (a URL, an upstream bug), a constraint the code can'...suite test for such a requirement, write the `checks.md` section instead,
    1 failed in 0.09s

### Call 9

Command:
    uv run --group dev pytest tests/test_skills.py::test_a_comment_is_written_only_where_the_code_cant_say_it tests/test_skills.py::test_the_factory_reviewers_weigh_their_nits -q 2>&1 | tail -2; git diff --stat
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.23s
     plugins/factory/agents/builder.md       |  6 ++++++
     plugins/factory/agents/reviewer-code.md |  5 ++++-
     tests/test_skills.py                    | 21 +++++++++++++++++++++
     3 files changed, 31 insertions(+), 1 deletion(-)

### Call 10

Command:
    uv run --group dev pytest tests/test_skills.py::test_a_comment_is_written_only_where_the_code_cant_say_it -q 2>&1 | grep -E "^E|passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: history
    E           assert 'history' in "**Comments.** Write one only where the code can't say it: an external reference (a URL, an upstream bug), a constrain..., or justifies a shortcut: a shortcut's reason is a `- DECISION:` line or a `notes.md`
    1 failed in 0.09s

### Call 11

Command:
    git grep -n -i "builder.md.*bytes\|readability pass\|comment only where" -- README.md docs plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 613 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/613-comments-only-where-code-cant-say/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 13

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-code.md
     M tests/test_skills.py
    ?? .sdlc/work/613-comments-only-where-code-cant-say/

## Run 2

Session: b601be70-2383-45d0-be2a-fef5eeec667a
Task: mend
Replaced: 427a98d357f2203b

### Call 1

Command:
    uv run --group dev pytest tests/test_skills.py::test_a_comment_is_written_only_where_the_code_cant_say_it tests/test_skills.py::test_the_factory_reviewers_weigh_their_nits -q
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.07s

### Call 2

Command:
    ! git grep -n -i "builder.md.*bytes\|readability pass\|comment only where" -- README.md docs plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

