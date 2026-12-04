# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ef215da4-f413-4505-b054-9a8249140ce4
Task: review

### Call 1

Command:
    cd .sdlc/work/263-multiline-evidence && ls . build reviews 2>&1; cat intent.md; cat build/round-1.gate.md | head -20; cat checks.md 2>&1 | head -50; git log --oneline -3; git diff --stat HEAD~1 2>&1 | tail -10
Exit: 0
Output:
          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    [31m[bat error][0m: 'checks.md': No such file or directory (os error 2)
    69797a0 Close 260-card-stop-one-line
    3e13c7b A board card says in one line what a stop needs, and keeps the raw problems folded
    5e48a3d Close 259-evidence-citable-commands
     .../runs/reviewer-ux.sessions                      |    1 -
     .sdlc/work/260-card-stop-one-line/runs/step.md     |    6 -
     .sdlc/work/inbox.md                                |   35 +-
     plugins/factory/README.md                          |    6 +-
     plugins/factory/agents/builder.md                  |    4 +-
     plugins/factory/agents/resolver.md                 |    4 +-
     plugins/factory/agents/reviewer-behaviour.md       |    3 +-
     plugins/factory/scripts/factory.py                 |  132 +-
     tests/test_evidence_record.py                      |   91 +-
     39 files changed, 222 insertions(+), 2157 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/263-multiline-evidence && uv run --group dev pytest tests/test_evidence_record.py -q 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............................                                          [100%]
    31 passed in 65.64s (0:01:05)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/263-multiline-evidence && git diff HEAD -- plugins/factory/scripts/factory.py | head -250
Exit: 0
Output:
         negated (`_expected_run()`, 255). With no record it can trust, `read_evidence()`'s rules apply
         as before (R9). Each problem starts with the reply's path."""
    @@ -2426,12 +2510,16 @@ def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[
             citing += 1
             shown = " ".join(command.split())
             if part is not None:
    -            call, known = part
    +            call, known, piped = part
                 whole = " ".join(call["command"].split())
                 if call["exit"] is None:
                     problems.append(f"{where}: `{shown}`: its last run has no exit ({call['why']})")
                 elif role in RUNS_THE_CHANGE:
                     continue
    +            elif known is None and piped:
    +                problems.append(f"{where}: `{shown}`: it ran only as part of `{whole}`, whose "
    +                                "exit is its pipe's last stage's: run it unpiped, or after "
    +                                "`set -o pipefail`")  # fmt: skip
                 elif known is None:
                     problems.append(f"{where}: `{shown}`: it ran only as part of `{whole}`, whose "
                                     "exit doesn't tell for it: run it on its own, or join it with "

### Call 4

Command:
    printf '%s\n' '## Evidence' '' '$ python3 -I -c "' 'print(1)' 'print(2)' '"' '$ echo hi' '$ cat <<EOF' 'x' 'EOF' '' '## Notes' > /tmp/r263.md && python3 -I -c "
    import importlib.util as u
    s=u.spec_from_file_location('f','plugins/factory/scripts/factory.py');m=u.module_from_spec(s);s.loader.exec_module(m)
    print(m.cited_commands(open('/tmp/r263.md').read()))"
Exit: 0
Output:
    ['python3 -I -c "\nprint(1)\nprint(2)\n"', 'echo hi', 'cat <<EOF\nx\nEOF']

## Run 2

Session: 4ad1cc2d-bb7a-451a-8ed2-457beea014e7
Task: mend

### Call 1

Command:
    cat .sdlc/work/263-multiline-evidence/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/263-multiline-evidence/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cat .sdlc/work/263-multiline-evidence/intent.md; ls .sdlc/work/263-multiline-evidence
Exit: 0
Output:
    - One sentence in `reviewer-behaviour.md`'s, `builder.md`'s and `resolver.md`'s `## Evidence`
      instructions.
    - Build on 259's wording in the refusal (`depends_on: [259]`).

    ## Constraints

    - Evidence is judged only against the session's own record (244); this changes how a citation is
      read, never what passes.
    - A fence still ends the section only outside a fence, as today.

    ## Open questions

    - Is `set -o pipefail` worth reading at all, or is "run it unpiped" the one way to cite a check?
    build
    decisions.md
    intent.md
    notes.md
    plan.md
    reviews
    runs

### Call 3

Command:
    git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || git merge-base HEAD main) HEAD; cat .sdlc/work/263-multiline-evidence/decisions.md | head -30
Exit: 0
Output:
    # Decisions

    - [ ] D1 (builder round 1, default): Read `set -o pipefail` as making every stage's exit tell (the intent's open question). Going ahead with reading it unless told otherwise.
      - OPTION: read pipefail — a builder that piped can still cite the command and pass; one more rule for the check to read
      - OPTION: "run it unpiped" as the only way — one rule; a correct piped run still costs a mend
      - WHY: the intent's Outcome lists pipefail as one of the two ways to cite, and the refusal names it

### Call 4

Command:
    git status --short | head -20; git log --oneline -3; grep -n "^def test" tests/test_evidence_record.py | tail -20
Exit: 0
Output:
    348:def test_a_failed_record_files_the_reply_and_falls_back(tmp_path, capsys, monkeypatch) -> None:
    379:def test_a_reply_that_owes_no_evidence_has_no_record() -> None:
    389:def test_evidence_records_are_no_round_report_or_review(tmp_path) -> None:
    462:def test_read_evidence_has_one_caller() -> None:
    482:def test_a_typed_exit_never_passes(tmp_path, capsys, monkeypatch) -> None:
    495:def test_a_command_never_run_is_named(tmp_path) -> None:
    527:def test_a_behaviour_check_s_red_is_not_a_stop(tmp_path) -> None:
    545:def test_a_citation_matches_whole_commands_and_the_last_run_wins(tmp_path) -> None:
    578:def test_without_a_record_the_old_rules_apply(tmp_path) -> None:
    605:def test_the_evidence_prompts_ask_for_citations() -> None:
    631:def test_a_call_splits_into_its_parts() -> None:
    656:def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    682:def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
    718:def test_248_s_round_2_behaviour_check_has_no_evidence_problem(tmp_path) -> None:
    735:def test_a_negated_citation_expects_a_non_zero_exit(tmp_path) -> None:
    767:def test_a_negated_citation_of_a_part(tmp_path) -> None:
    786:def test_an_answer_record_is_a_vouched_record(tmp_path) -> None:
    806:def test_a_multi_line_citation_reads_as_it_ran(tmp_path) -> None:
    835:def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:
    856:def test_a_piped_part_says_how_to_cite_it(tmp_path) -> None:

### Call 5

Command:
    uv run --group dev pytest tests/test_evidence_record.py::test_a_multi_line_citation_reads_as_it_ran tests/test_evidence_record.py::test_the_latest_run_wins_whole_or_part tests/test_evidence_record.py::test_a_piped_part_says_how_to_cite_it tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s -q -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed in 13.92s

### Call 6

Command:
    git diff plugins/factory/agents
Exit: 0
Output:
    +(a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Cite a
    +command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the
    +script in a file and cite that file's run.

     ```
     ## Evidence
    diff --git a/plugins/factory/agents/reviewer-behaviour.md b/plugins/factory/agents/reviewer-behaviour.md
    index f2b3347..2939db1 100644
    --- a/plugins/factory/agents/reviewer-behaviour.md
    +++ b/plugins/factory/agents/reviewer-behaviour.md
    @@ -95,7 +95,8 @@ Then `## Notes`: each check in `checks.md` and what you expect of it, and anythi
     run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`,
     written exactly as you ran it, with no `exit:` line and no copied output: the script reads each
     one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    -its last stage's). A cited command that failed is your evidence for a CHANGE, never a stop; one
    +its last stage's). Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran,
    +every line of it, or put the script in a file and cite that file's run. A cited command that failed is your evidence for a CHANGE, never a stop; one
     you never ran, or whose last run has no exit, is. A command a hook refused never ran, so it is no
     `$ ` line: list it under `## Notes`, as one you couldn't run, with the hook's message. A result
     without its `$` line is a claim, and the skill's script stops the run on a reply without this

