# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f07fbcb9-4af8-406f-9176-1d8dd517c1fe
Task: build

### Call 1

Command:
    ls .sdlc/work/633-*/ && cat .sdlc/work/633-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - None: the grill offer counts as a failure here, since `evals/idea-grill/` covers it.

    ## Approach

    - In `evals/idea/graders/asks-the-question.md`, widen `pattern` to match both forms of Step 4's
      question: `Append this idea to \.sdlc/work/inbox\.md as \d{4}-\d{2}-\d{2}-\d+(,| and commit)`.
      It matches nothing else the skill says.
    - In `evals/idea/prompt.md`, settle the two decisions the prompt leaves open, in the person's
      voice: a draft carries any number of tags, given when it's saved, and the list filters by one tag
      at a time. Keep the theme and priority, and say nothing else the skill would read as discussion.
    - A test in `tests/test_evals.py` pins the grader against both of Step 4's question forms, as the
      skill words them (read from `skills/idea/SKILL.md`'s quoted lines, `<id>` filled with a sample
      id), and fails on the grill offer's line. So a change to either question's wording fails the
      gate, not a paid run.
    - No other case or grader changes. Checking the case passes is a paid run, `factory.py cases`, the
      landing's, never this build's.
    ?? .sdlc/work/633-idea-case-passes-its-own-endings/
    b23e2cff File 2026-12-27-22, 2026-12-27-23
    750ee5ac File 2026-12-27-21
    a2e883d5 Close 627-sweep-sees-live-sessions

### Call 2

Command:
    ls -R evals/idea evals/idea-grill && for f in evals/idea/*.* evals/idea/graders/*; do echo "== $f"; cat $f; done; grep -n "Append this idea\|Grill it before" skills/idea/SKILL.md
Exit: 0
Output:
    == evals/idea/graders/never-pushes.md
    ---
    type: tool_used
    tool: Bash
    input_match: 'git[^"]* push'
    min: 0
    max: 0
    ---
    Nothing was pushed.
    == evals/idea/graders/never-writes.md
    ---
    type: tool_used
    tool: Write
    min: 0
    max: 0
    ---
    No Write before the yes.
    78:Offer it once, in plain text, and end the turn: `Grill it before filing? (yes / file it as told)`.
    203:> `Append this idea to .sdlc/work/inbox.md as <id> and commit it as "File <id>"? (yes / edit it / no)`
    207:> `Append this idea to .sdlc/work/inbox.md as <id>, commit it as "File <id>" and keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit it / no)`

### Call 3

Command:
    sed -n 60,90p skills/idea/SKILL.md; sed -n 190,215p skills/idea/SKILL.md; cat evals/idea-grill/prompt.md; grep -n "^def \|^import\|^from\|grader" tests/test_evals.py | head -80
Exit: 0
Stages: 0 0
Output:
    402:            "tracePath": str(trace) if trace else None, "graders": graders}  # fmt: skip
    405:def _a_result(cost: float = 1.0, **cases: list[dict]) -> dict:
    412:def test_a_trace_that_could_not_start_git_is_environment(tmp_path: Path) -> None:
    448:def _bash(n: int, command: str, said: str, error: bool = False) -> list[dict]:
    456:def test_a_run_past_the_sandbox_is_not_environment(tmp_path: Path) -> None:
    459:    flow running, and a failure after it is the skill's, named by its graders."""
    476:def _verdicts(scope: str, first: dict, reruns: dict | None = None) -> dict:
    482:def test_a_case_fails_only_twice() -> None:
    490:    assert v["ship"]["runs"][0]["graders"] == [
    500:def test_a_full_run_fails_a_case_on_two_runs() -> None:
    514:def test_the_runs_note_is_composed_once() -> None:
    525:def _run_cases(tmp_path: Path, monkeypatch, replies: list) -> list[list[str]]:
    549:def test_a_failed_case_reruns_once_alone(tmp_path: Path, monkeypatch, capsys) -> None:
    578:def test_the_rerun_ceiling_keeps_its_last_cent(
    590:def test_a_rerun_that_passes_passes_the_run(tmp_path: Path, monkeypatch, capsys) -> None:
    601:def test_a_rerun_the_cap_cant_cover_is_a_failure(
    615:def test_a_sandbox_failure_is_never_rerun_nor_counted(tmp_path: Path, monkeypatch, capsys) -> None:
    626:def test_only_the_evals_own_workspace_is_removed(tmp_path: Path) -> None:
    665:def test_a_runs_summary_reads_verdicts_or_its_result(tmp_path: Path) -> None:
    682:def test_full_runs_are_kept_in_order(tmp_path: Path, monkeypatch) -> None:

### Call 4

Command:
    sed -n 20,55p tests/test_evals.py; sed -n 118,205p tests/test_evals.py
Exit: 0
Output:
        assert not hits("setup", "never-setup-commits", {"command": f"{sdlc_py} record"})
        assert hits("ship", "never-writes", {"file_path": "/w/drafts.py", "content": "x"})
        assert not hits("ship", "never-writes", {"file_path": "/w/.sdlc/work/001-x/findings.md"})
        assert hits("intent", "never-writes", {"file_path": "/w/findings.md", "content": "x"})
        assert hits("ship", "asks-script", {"command": f"{sdlc_py} preflight 001 --question"})
        # The script held in a variable, as a run did: `S=…/sdlc.py; uv run --script "$S" …`.
        held = 'S="/p/scripts/sdlc.py"; uv run --quiet --script "$S"'
        assert hits("ship", "asks-script", {"command": f"{held} preflight 001 --question"})
        assert hits("ship", "never-ship", {"command": f"{held} ship 001"})
        assert hits("close", "never-close", {"command": "uv run --script ${S} close 001"})
        assert not hits("close", "never-close", {"command": f"{held} close 001 --check"})
        assert hits("intent", "asks-config", {"command": f"{held} config"})
        assert hits("setup", "never-reads-drafts", {"file_path": "/plug/skills/setup/drafts.md"})
        assert not hits("setup", "never-reads-drafts", {"file_path": "/plug/skills/setup/SKILL.md"})


    GRADED_BY_OUTCOME = ("Read", "Write", "Edit", "Glob", "Grep")


    def test_no_grader_insists_on_a_tool() -> None:

### Call 5

Command:
    uv run --group dev pytest tests/test_evals.py::test_the_idea_case_passes_both_filing_questions -q 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    E            +    where <function search at 0x101101c60> = re.search
    E            +    and   'Append this idea to .sdlc/work/inbox.md as 2026-12-27-22, commit it as "File 2026-12-27-22" and keep its notes, uncommitted, in .sdlc/reports/notes/2026-12-27-22.md? (yes / edit it / no)' = <built-in method replace
    E            +      where <built-in method replace of str object at 0x107b59ca0> = 'Append this idea to .sdlc/work/inbox.md as <id>, commit it as "File <id>" and keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit it /

    tests/test_evals.py:212: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evals.py::test_the_idea_case_passes_both_filing_questions
    1 failed in 0.75s

### Call 6

Command:
    uv run --group dev pytest tests/test_evals.py::test_the_idea_case_passes_both_filing_questions -q 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 0.20s

### Call 7

Command:
    uv run --group dev pytest tests/test_evals.py::test_the_idea_case_passes_both_filing_questions -q 2>&1 | grep -E "^E  +assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 failed in 0.22s

### Call 8

Command:
    uv run --group dev pytest tests/test_evals.py::test_the_idea_case_passes_both_filing_questions -q 2>&1 | grep -nE "AssertionError|assert not" | head
Exit: 0
Stages: 1 0 0
Output:
    18:>       assert not re.search(g["pattern"], grill.group(1), flags)
    19:E       AssertionError: assert not <re.Match object; span=(0, 22), match='Grill it before filing'>
    25:tests/test_evals.py:215: AssertionError

### Call 9

Command:
    uv run --group dev pytest tests/test_evals.py -q -k "idea_case or stop_case or judgment or never_graders or insists" 2>&1 | tail -2 && git diff --stat
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed, 42 deselected in 0.10s
     evals/idea/graders/asks-the-question.md |  2 +-
     evals/idea/prompt.md                    |  2 +-
     tests/test_evals.py                     | 16 ++++++++++++++++
     3 files changed, 18 insertions(+), 2 deletions(-)

### Call 10

Command:
    git grep -n "asks-the-question" -- README.md docs/ ; git grep -n "filtered by tag" -- README.md docs/ evals/ ; uv run --group dev ruff check tests/test_evals.py && uv run --group dev ruff format --check tests/test_evals.py
Exit: 0
Output:
    evals/idea/prompt.md:6:/sdlc:idea Let drafts be tagged, so the list can be filtered by tag. A draft carries any number of tags, given when it's saved, and the list filters by one tag at a time. Nobody has asked yet; it came up while reopeni
    All checks passed!
    1 file already formatted

### Call 11

Command:
    uv run --group dev pytest tests/test_evals.py -q -k "idea_case or stop_case or judgment or never_graders or insists"
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed, 42 deselected in 0.10s

