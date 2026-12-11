# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 45b39af4-b188-45a2-9a15-f6c4b03267c8
Task: review

### Call 1

Command:
    ls -R .sdlc/work/337-evidence-cwd-per-call && git log --oneline -5 && git status --short
Exit: 0
Output:
    spec-questions.md
    spec-writer.sessions
    step.md
    6fb91754 Retrospective 2026-12-11
    b31696f4 Close 335-change-folder-paths-ignored
    33c9facc A host ignore rule can't silently drop part of a change's folder
    df76acfd Close 334-pin-git-call-overrides
    db487956 A git call that drops the value it sets over `git_env()` fails a test
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_land.py
     M tests/test_modules.py
    ?? .sdlc/work/337-evidence-cwd-per-call/
    ?? tests/fixtures/evidence-327-behaviour.evidence.md
    ?? tests/fixtures/evidence-327-behaviour.md

### Call 2

Command:
    git diff -- plugins/factory/scripts/evidence.py
Exit: 0
Output:
    +    task: str,
    +    calls: list[dict],
    +    replaced: str | None = None,
     ) -> Path:
         """Append run `k`'s section to the record of the reply at `target`, through `_own_folder()`
         and `_placeholders()`, each credential redacted (`redacted_calls()`), vouched for before it is
    -    written. Raises OSError when it can't: no
    +    written, with `replaced`'s line when given (337 R6). Raises OSError when it can't: no
         record for that reply, or one already there the script didn't write, which it never vouches
         for by adding to it."""
         path = evidence_record(folder, target)
    @@ -844,7 +990,7 @@ def write_evidence_record(
             name = target.relative_to(folder).as_posix()
             before = f"# Evidence: {name}\n\n{EVIDENCE_NOTE}\n\n"
         k = sum(1 for line in before.splitlines() if line.startswith("## Run ")) + 1
    -    told = evidence_run_text(k, session, task, redacted_calls(calls))
    +    told = evidence_run_text(k, session, task, redacted_calls(calls), replaced)
         run = factory._placeholders(factory._own_folder(told, folder.name), root)
         text = before + run
         factory._vouch(root, folder, path, text)

### Call 3

Command:
    git diff -- tests/test_evidence_record.py
Exit: 0
Output:
    +    reply = folder / "reviews" / "round-1" / "behaviour.md"
    +    record = folder / "build" / "round-1.behaviour.evidence.md"
    +    for path, name in ((reply, "evidence-327-behaviour.md"),
    +                       (record, "evidence-327-behaviour.evidence.md")):  # fmt: skip
    +        path.parent.mkdir(parents=True, exist_ok=True)
    +        text = (FIXTURES / name).read_text(encoding="utf-8")
    +        if path == record:
    +            factory._vouch(tree, folder, path, text)
    +        path.write_text(text, encoding="utf-8", newline="\n")
    +    own = f"cd <path-to-clone>/.claude/worktrees/{REAL} && "
    +    calls = factory.evidence.read_evidence_record(record.read_text(encoding="utf-8"))
    +    bare = {" ".join(c["command"].split()) for c in calls}
    +    cited = factory.evidence.cited_commands(reply.read_text(encoding="utf-8"))
    +    ran = [c for c in cited if " ".join(c.removeprefix(own).split()) in bare]
    +    assert len(ran) >= 2, ran
    +    found = factory.evidence.evidence_problems(tree, folder, reply, "behaviour")
    +    for command in ran:
    +        shown = " ".join(command.split())
    +        assert not [p for p in found if f"`{shown}`" in p], (command, found)
    +    assert not [p for p in found if factory.evidence.EVIDENCE_NO_RECORD in p], found

### Call 4

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_327_s_behaviour_check_reads_as_run tests/test_evidence_record.py::test_a_failed_call_s_move_inside_the_checkout_moves_nothing tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves tests/test_evidence_record.py::test_a_copied_reply_is_named_copied tests/test_evidence_record.py::test_a_reply_is_copied_only_when_its_session_ran_none_of_it tests/test_evidence_record.py::test_a_copied_reply_keeps_every_problem tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read tests/test_evidence_record.py::test_a_cd_home_after_a_trip_elsewhere tests/test_factory_agent.py::test_a_mending_session_records_what_it_replaced tests/test_factory_agent.py::test_each_mend_cause_comes_from_its_own_stop
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed in 6.94s

### Call 5

Command:
    git grep -n -e "copied reply" -e "inside the checkout" -- plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py
Exit: 0
Output:
    docs/REFERENCE.md:1643:`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,
    plugins/factory/README.md:436:  after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never
    plugins/factory/scripts/evidence.py:47:A move inside the checkout (337, D1). A call that exited non-zero, made at home, whose every move
    plugins/factory/scripts/evidence.py:48:is home or plainly inside the checkout (`_inside()`: a path under it, or a relative one with no
    plugins/factory/scripts/evidence.py:58:A copied reply (337). A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its
    plugins/factory/scripts/evidence.py:505:    exited non-zero with every move home or inside the checkout (`_inside()`, 337 D1: the
    plugins/factory/scripts/evidence.py:789:# A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.

### Call 6

Command:
    git diff --numstat HEAD -- tests/test_evidence_record.py
Exit: 0
Output:
    220	0	tests/test_evidence_record.py

