# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 41efea42-c73b-4293-a5a8-d62189f27924
Task: land-review

### Call 1

Command:
    git diff --stat 25042137e5655ac36cc669235120259268862d88...HEAD; ls .sdlc/work/514-tests-502-left .sdlc/work/514-tests-502-left/build .sdlc/work/514-tests-502-left/reviews .sdlc/work/514-tests-502-left/reviews/*; echo "CPUS=$SDLC_CPUS"
Exit: 0
Output:
    .sdlc/work/514-tests-502-left/build:
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/514-tests-502-left/reviews:
    land-1
    round-1

    .sdlc/work/514-tests-502-left/reviews/land-1:

    .sdlc/work/514-tests-502-left/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    test.md
    CPUS=1

### Call 2

Command:
    cd .sdlc/work/514-tests-502-left && cat intent.md spec.md checks.md decision.md findings.md build/round-1.gate.md build/round-1.md reviews/round-1/behaviour.md build/land-accept.md
Exit: 0
Output:
    502-tests-that-can-fail went through the suite asking of each test whether it could ever fail, and
    carried three things forward that it left undone. Each is a place where the suite says less than it
    seems to.

    - **A seed's preview and its question disagree (2026-12-20-43).** `seed_preview()` in
      `plugins/factory/scripts/factory.py` calls `build_preview(start, check)` without `sensitive`, so
      a seed's preview never names the docs-only round, while its question (`seed_question()`, given
      `_sensitive(main, base)`) does. A change's question and preview agree on it since 210; a seed's
      don't, so the yes on a seed approves a run whose preview leaves out a round the question names. No
      test calls `cmd_seed_start` with `[review] sensitive` on the base, which is how it went unseen.
    - **The docs reviewer's prompt is tested in pieces (2026-12-20-46).**
      `tests/test_factory_docs.py::test_the_prompt_names_the_docs_and_their_stale_lines` calls
      `docs_prompt()` alone. Nothing shows that `cmd_agent` adds that text to the docs reviewer's
      session prompt (`if role == "docs" and task in reviewing …: prompt += docs_prompt(...)`), so the
      line could be deleted, or its task list narrowed, with the suite green.
    - **About 38 of the board's tests read the page as text (2026-12-20-50).** Tests in
      `tests/test_board.py` read `scripts/board.html` with `read_text()` and assert that a fragment is
    ...
    </persisted-output>

### Call 3

Command:
    git diff 25042137e5655ac36cc669235120259268862d88...HEAD -- plugins tests
Exit: 0
Output:
    -    then `build_preview()`'s run, cut to `PREVIEW_LINES`; the skill shows all of it above, the
    -    notes whole."""
    +    then `build_preview()`'s run, given the `sensitive` list the question is worded from, so the
    +    two name the docs round alike (514 R1); cut to `PREVIEW_LINES`; the skill shows all of it
    +    above, the notes whole."""
         lines = [*holding.wait_lines(waits), *_frontmatter_lines(intent)]
         for text, heading in (
             (intent, "## Problem"),
    @@ -12285,7 +12286,7 @@ def seed_preview(
         if notes and notes["exists"]:
             lines += ["", f"Design notes: {notes['path']} ({notes['lines']} lines), read by the "
                           "spec-writer and kept, ignored, in the change's worktree"]  # fmt: skip
    -    lines += ["", build_preview(start, check)]
    +    lines += ["", build_preview(start, check, sensitive=sensitive)]
         return _preview_cut("\n".join(lines), None)


    @@ -12478,15 +12479,16 @@ def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/514-tests-502-left && git diff 25042137e5655ac36cc669235120259268862d88...HEAD -- plugins tests/test_factory_docs.py tests/test_factory_seed.py; git log --oneline -4; ls .sdlc/work/514-tests-502-left/build
Exit: 0
Output:
    +        r"(, plus one docs-only round)?; at most \d+ agent runs",
    +        line,
    +    ), line
    +    in_question = "plus one docs-only round" in out["details"]
    +    assert ("plus one docs-only round" in line) is in_question is named, (line, out["details"])
    +
    +
     @needs_uv
     def test_seed_start_takes_model_fable_as_start_does(tmp_path, capsys, monkeypatch) -> None:
         """454 R8, R9: the seed form's `--model fable` shows the builder on Fable at its effort, in
    db3e5108 The tests 502 left: a seed's preview, the docs reviewer's prompt, and the board's page-text tests
    25042137 Autopilot takes unranked seeds the person scoped in, under a ranking they approve
    e31cff2c Close 510-landing-preview-says-what-changed
    c58b6c55 The landing's question leads with what changed since the last one shown
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 5

Command:
    git log --format='%h %ad %s' --date=iso -6 25042137e5655ac36cc669235120259268862d88 -- tests/test_board.py scripts/board.html
Exit: 0
Output:
    844cd994 2026-12-21 20:12:08 +0800 The docs point at the code's lists and rules instead of restating them
    1171e604 2026-12-21 06:30:59 +0800 Remove the older-deploy-record shim
    8d152d13 2026-12-20 20:40:37 +0800 One reader of a factory run's records, loaded by both scripts, in place of pinned copies
    ff71d0eb 2026-12-20 23:42:15 +0800 Every test in the suite can fail: the tautological and drifted tests looked at again
    761c263c 2026-12-20 23:06:26 +0800 A stalled change says how long it has sat, and the deploy drawer names no cause it can't know
    7461f321 2026-12-20 22:35:14 +0800 Move `landing.py`'s train and patch-round code into modules of their own

### Call 6

Command:
    uv run --group dev pytest tests/test_factory_seed.py -q -k docs_round -rs
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 91 deselected in 4.06s

### Call 7

Command:
    uv run --group dev pytest tests/test_factory_docs.py -q -k session_prompt -rs
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 37 deselected in 31.24s

### Call 8

Command:
    git diff --stat 25042137e5655ac36cc669235120259268862d88 -- scripts/board.html; git status --porcelain
Exit: 0
Output:
     M .sdlc/work/514-tests-502-left/build/land-accept.md
     M .sdlc/work/514-tests-502-left/runs/land-step.md
     M .sdlc/work/514-tests-502-left/runs/land-times.jsonl
     M .sdlc/work/514-tests-502-left/runs/machine-use.jsonl
     M .sdlc/work/514-tests-502-left/runs/reviewer-behaviour.sessions
     M .sdlc/work/514-tests-502-left/runs/session-start.jsonl

### Call 9

Command:
    git diff 25042137e5655ac36cc669235120259268862d88...HEAD --stat -- tests/test_board.py; grep -c '^def test_' tests/test_board.py; grep -n '^needs_node\|^def _run_cards\|^def _render_markdown' tests/test_board.py
Exit: 0
Output:
     tests/test_board.py | 578 ++++++++++++++++++++++++++++++++--------------------
     1 file changed, 356 insertions(+), 222 deletions(-)
    262
    43:needs_node = pytest.mark.skipif(
    2513:def _render_markdown(text: str, base: str, files: list[str]) -> list:
    5512:def _run_cards(call: str, given: object) -> object:

### Call 10

Command:
    uv run --group dev pytest tests/test_factory_seed.py -q -k docs_round -rs
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 91 deselected in 3.56s

### Call 11

Command:
    uv run --group dev pytest tests/test_factory_docs.py -q -k session_prompt -rs
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 37 deselected in 1.07s

### Call 12

Command:
    git diff --stat 25042137e5655ac36cc669235120259268862d88 -- scripts/board.html
Exit: 0
Output:
    (Bash completed with no output)

