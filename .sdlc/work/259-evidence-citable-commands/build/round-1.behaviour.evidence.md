# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ddc7b210-b870-4e86-8350-9b4fc6bd57d1
Task: review

### Call 1

Command:
    cd .sdlc/work/259-evidence-citable-commands && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    - Tests: one reading both briefs (beside the factory's existing agent-brief tests), and one in
      `tests/test_evidence_record.py` asserting the refusal's words.

    ## Constraints

    - Evidence is judged only against the session's own record (244); this change edits no rule of
      what passes.
    - 255's edits to the same briefs and function land first (`depends_on: [255]`).

    ## Open questions

    - Should the behaviour reviewer's brief get the same line? It cited a `cat` of the gate record it
      never ran on 253, 254, 255 and 256 (read with Read instead). That's not filed yet; it could be
      taken in here as a third brief, or filed as its own bug.
    # Decisions

    - [ ] D1 (builder round 1, default): Leave the behaviour reviewer's brief out of 259 and file its cited-but-never-run `cat` as its own bug. Going ahead with that unless told otherwise.
      - OPTION: file separately — 259 stays the narrow `;` fix it was opened for; the behaviour reviewer's problem is a different one (citing a file it read with Read, not a chained command), and nothing about chains fails it, since a part coun
      - OPTION: take it in here as a third brief — one change instead of two; but its sentence and test would be about something else (only cite a command run in a shell), which is beyond this intent's Outcome.
      - WHY: the intent's Outcome names only the builder and resolver briefs, and the behaviour reviewer's failure is a different one.

### Call 2

Command:
    git log --oneline -3; git diff --stat $(git merge-base HEAD HEAD~1) HEAD | tail -15
Exit: 0
Output:
    ef41fe4 Close 255-expected-exit-evidence
    511f882 The evidence check accepts an absence check's expected exit
    b34d2ff File 2026-12-04-34
     .../reviews/round-1/code.md                        |   14 -
     .../reviews/round-1/docs.md                        |    8 -
     .../runs/approver.sessions                         |    1 -
     .../runs/builder.sessions                          |    1 -
     .../255-expected-exit-evidence/runs/costs.jsonl    |   11 -
     .../255-expected-exit-evidence/runs/land-step.md   |    6 -
     .../runs/land-times.jsonl                          |   16 -
     .../255-expected-exit-evidence/runs/land-train.md  |    6 -
     .sdlc/work/255-expected-exit-evidence/runs/mended  |    3 -
     .../runs/reviewer-behaviour.sessions               |    7 -
     .../runs/reviewer-code.sessions                    |    1 -
     .../runs/reviewer-docs.sessions                    |    1 -
     .sdlc/work/255-expected-exit-evidence/runs/step.md |    6 -
     .sdlc/work/inbox.md                                |   40 -
     35 files changed, 2764 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/259-evidence-citable-commands && cat .sdlc/work/259-evidence-citable-commands/build/round-1.gate.md | head -20; git status --short; git diff ef41fe4 -- plugins tests | head -150
Exit: 0
Output:
    +                assert said in text, (name, said)


     # ---------------------------------------------------------------- 249: a cited part of a call
    @@ -679,13 +682,13 @@ def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
         """249: for the builder and the resolver, a cited part passes only where the call's exit is
         that part's: the last stage of the last command after a `;` (any exit), or the last stage of
         any command in an `&&` run after the last `;` or `||` when the call exited 0. A failing
    -    pytest behind `| tail` is refused, never passed."""
    +    pytest behind `| tail` is refused, never passed, and the refusal names the `&&` way (259)."""
         hidden = "uv run pytest -q t.py"
         piped = _call(f"{hidden} 2>&1 | tail -4", 0, "1 failed")
         found = _parted(tmp_path, hidden, [piped])
         assert found == [
             f"build/round-1.md: `{hidden}`: it ran only as part of `{hidden} 2>&1 | tail -4`, whose "
    -        "exit doesn't tell for it: run it on its own"
    +        "exit doesn't tell for it: run it on its own, or join it with `&&`"
         ], found
         for role in ("builder", "resolver"):
             assert _parted(tmp_path, "tail -4", [piped], role) == [], role

### Call 4

Command:
    uv run --group dev pytest tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s -q -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 0.87s

