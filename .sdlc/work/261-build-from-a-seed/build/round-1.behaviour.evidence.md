# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 640ded15-2ba5-4f9f-8c71-e8b154d0ff61
Task: review

### Call 1

Command:
    cd .sdlc/work/261-build-from-a-seed && ls && cat intent.md spec.md 2>/dev/null | head -150; ls build; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    - a branch, worktree or commit is made;
    - `.sdlc/last-id` is written;
    - `.sdlc/work/inbox.md` changes.

    R7. `factory.py open-seed <id>`, run only after the yes, opens the change.
    - It refuses, running no `new`, when the draft `intent.md` or `runs/spec-draft.md` no longer hashes to what `shown` holds.
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    # Decisions

    - [ ] D1 (builder round 1, default): Have the seed question say the yes starts a build, by adding `, and run the factory on it: the builder plans and builds it` before the run clauses. Going ahead with it unless told otherwise.
      - OPTION: add the clause — the question says a build starts; it is one clause more than R4 lists
      - OPTION: R4's clauses only — matches the spec word for word; nothing in the question says a build starts
      - WHY: the yes starts the builder, and `build_question()` says so in its own opening
    - [ ] D2 (builder round 1, default): Let `seed` write `.sdlc/reports/.gitignore` on a host's first use. It's the one file outside the seed folder, and the R1 test allows it by name. Going ahead with it unless told otherwise.
      - OPTION: keep `_reports()`'s `.gitignore` — the spec's own assumption names it; it's the same file autopilot and shots write
      - OPTION: a `.gitignore` inside each seed folder — R1 holds literally; a second way of ignoring the reports folder
      - WHY: the spec's assumptions say `_reports()` writes it

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/261-build-from-a-seed && sed -n 60,200p .sdlc/work/261-build-from-a-seed/spec.md; cat .sdlc/work/261-build-from-a-seed/build/round-1.gate.md | head -20; ls .sdlc/work/261-build-from-a-seed/checks.md
Exit: 1
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 1598003709d13120
    Exit: 0
    Seconds: 356.5
    Waited: 479.3
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    ls: .sdlc/work/261-build-from-a-seed/checks.md: No such file or directory

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/261-build-from-a-seed && ls tests | grep -i seed; uv run --group dev pytest tests/test_factory_seed.py -q -n 4 2>&1 | tail -15
Exit: 0
Output:
    test_factory_seed.py
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 20.71s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/261-build-from-a-seed && git status --short | head; grep -n "seed" plugins/factory/skills/build/SKILL.md | head -40
Exit: 0
Output:
    270:`stage: plan`, `depends_on:`, `serves:` (only with a product doc), `origin:` (`seed`'s), `idea: <id>`,
    271:and `closes:` and `fixes:` from `seed`'s fields when they have any; then `# NNN — <title>`,
    293:the draft's tier, `max_runs`, mode, `ui`, `base`), with `seed`, `tier`, `slug` and `spec` (true
    294:for a Tier 2), `question` and `preview` in the seed's form, and refusals (no draft, a Tier 2 with
    296:drafts it showed: `open-seed` refuses a draft that changed after it. Then show, naming the seed:
    301:spec-writer's run, and that nothing exists yet but the seed folder. Then ask Step 2's question.
    303:**The seed's answers.** `edit the intent`: take the person's words, rewrite `<folder>/intent.md`,
    309:are the only files this session writes before the yes, both in the seed folder, both deciding
    310:nothing. **A no** (a dismissed dialog, a typed no, or `no` on a Tier 1) removes the seed folder
    311:and nothing else; the seed stays in the register:
    314:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> --discard
    329:For a seed it opens the change first, its tier, what it serves and where it came from, the GitHub
    335:A Tier 1 seed's ends `(yes / edit the intent / change the tier / no)`; a Tier 2's leaves its no to
    336:a dismissed dialog or a typed no. Its answers are *The seed's answers*, above.
    346:then `start`'s `preview` with a spec draft, or `start`'s `preview` alone without one or for a seed
    372:**For a seed, first open the change** the yes approved:
    375:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
    378:It refuses, running nothing, when a draft changed after `start` showed it, or the seed is no
    383:syncs the issue and removes the seed folder. It gives `change`, its `worktree`, `head` and the
    386:below as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s `head`

### Call 5

Command:
    uv run --group dev pytest tests/test_factory_seed.py -q -k "nothing_public or open_seed or differs_from_the_shown or start_by_number" 2>&1 | tail -5; grep -c "^def test_" tests/test_factory_seed.py; grep -n "^def test_" tests/test_factory_seed.py | cut -c1-110
Exit: 0
Output:
    195:def test_discard_removes_only_the_seed_folder(tmp_path, capsys) -> None:
    263:def test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder(
    319:def test_seed_spec_scaffold_matches_render_template(tmp_path, capsys, monkeypatch) -> None:
    332:def test_agent_takes_a_seed_only_for_the_spec(tmp_path, monkeypatch) -> None:
    360:def test_seed_question_names_tier_serving_origin_issue_and_spend() -> None:
    402:def test_seed_question_offers_two_to_four_answers(tier) -> None:
    415:def test_seed_start_writes_only_shown(tmp_path, capsys) -> None:
    460:def test_start_routes_a_seed_to_its_form(tmp_path, monkeypatch) -> None:
    467:def test_start_by_number_has_no_seed_clause(tmp_path, capsys) -> None:
    498:def test_seeded_intent_sets_lines_in_place_and_keeps_the_body() -> None:
    532:def test_open_seed_writes_the_approved_intent(tmp_path, capsys, monkeypatch) -> None:
    559:def test_open_seed_refuses_a_draft_changed_since_shown(tmp_path, capsys, monkeypatch) -> None:
    578:def test_seeded_spec_differs_from_the_shown_draft_only_in_frontmatter_and_number(
    600:def test_seed_spend_is_counted_in_the_change(tmp_path, capsys, monkeypatch) -> None:
    626:def test_open_seed_reports_head_and_removes_the_seed_folder_last(
    654:def test_open_seed_rerun_never_runs_new_twice(tmp_path, capsys, monkeypatch) -> None:
    692:def test_nothing_public_before_the_yes(tmp_path, capsys, monkeypatch, gh) -> None:
    723:def test_seed_copies_are_autopilots(tmp_path) -> None:
    756:def test_build_skill_opens_a_seed_behind_its_one_wait() -> None:
    777:def test_seed_commands_are_documented() -> None:

