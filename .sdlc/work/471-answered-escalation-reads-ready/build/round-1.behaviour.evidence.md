# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 86ae6201-bca9-4f4b-879c-29e81eb50b51
Task: review

### Call 1

Command:
    cd .sdlc/work/471-answered-escalation-reads-ready && ls; cat intent.md; ls build; git log --oneline -3; git diff --stat main...HEAD 2>/dev/null | tail -10
Exit: 75
Output:
    471-answered-escalation-reads-ready: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/471-answered-escalation-reads-ready && ls; cat intent.md; ls build
Exit: 0
Output:
    465 left it, gets one sentence where it lists what escalates: a ticked line is answered, and no
    reason. Tests in `tests/test_board.py`,
    `tests/test_sdlc.py` and the factory's decision tests.

    ## Constraints

    - `verdicts` decides from the rounds alone; nothing here makes it read a new file.
    - `factory_records.py`'s copies of `factory.py`'s parsing stay pinned (`tests/test_modules.py`).
    - A ledger written before this change still reads: an old `finding` line `none.` already ticked
      stays as it is.
    - The approver's prompt is the only agent text that changes.

    ## Open questions

    - Should an approver reason naming a ticked `D<n>` be refused as unread by `verdicts`, so the run
      mends it, rather than only read as ready afterwards? This change takes the reading only.
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/471-answered-escalation-reads-ready && cat .sdlc/work/471-*/checks.md; cat .sdlc/work/471-*/build/round-1.gate.md | head -20; git status --short; git diff HEAD --stat | tail; git log --oneline -3
Exit: 0
Output:
          ❯ skills: sdlc:intent
     M plugins/factory/agents/approver.md
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_sdlc.py
    ?? .sdlc/work/471-answered-escalation-reads-ready/
     plugins/factory/agents/approver.md |  3 ++-
     plugins/factory/scripts/factory.py | 13 +++++++++++--
     scripts/factory_records.py         | 26 ++++++++++++++++++++++----
     scripts/sdlc.py                    | 18 ++++++++++++------
     tests/test_board.py                | 30 ++++++++++++++++++++++++++++++
     tests/test_factory_decisions.py    | 18 ++++++++++++++++++
     tests/test_sdlc.py                 | 15 +++++++++++++--
     7 files changed, 108 insertions(+), 15 deletions(-)
    998d9f9e Close 467-fewer-files-per-test
    8e8f1855 Each test writes fewer files: an empty git template for every repo the suite makes, and a shared template repo only where it pays
    c3b92ea4 Close 466-gate-scratch-folder

### Call 4

Command:
    git diff HEAD -- plugins scripts | head -200; tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A ledger line already ticked, a finding'"'"'s included, is answered: it is no reason to escalate'; echo $?
Exit: 0
Output:
             unfiled = any(r["kind"] in ("look", "reconsider") and not r.get("filed") for r in reasons)
    -        if (not reasons and not rec.get("ledger_lines")) or unfiled:
    +        # Reasons naming ledger lines the person has all answered leave nothing to read (471).
    +        refs = rec.get("refs") or []
    +        answered_refs = bool(refs) and all(r.get("ticked") for r in refs)
    +        if (not reasons and not rec.get("ledger_lines") and not answered_refs) or unfiled:
                 needs.append("read the escalation")
         elif stage == "plan" and rec.get("tier") == 2 and rec.get("spec_filled"):
             needs.append("approve its spec")
    @@ -7805,7 +7810,8 @@ def decide_step(rec: dict) -> str | None:

     def answered(rec: dict) -> bool:
         """An escalation the person has answered: an ESCALATE at `test` that needs nothing more, which
    -    `needs_of()` allows only with a ledger line or a reason, every line ticked, every gate reason
    +    `needs_of()` allows only with a ledger line, a reason or a `D<n>` reason's ticked line (471),
    +    every line ticked, every gate reason
         cleared by a current green hand gate, and any `Reconsider` section's line answered."""
         # A ship under way holds back the escalation's needs, which answers none of them.
         unshipped = {**rec, "shipping": None}
    0

### Call 5

Command:
    git diff HEAD -- tests | grep '^+def test' ; uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_factory_decisions.py tests/test_sdlc.py tests/test_modules.py -k "ticked or none or finding or escalat" 2>&1 | tail -8
Exit: 0
Output:
    +def test_an_escalation_on_answered_lines_is_ready(repo, monkeypatch, capsys) -> None:
    +def test_a_none_finding_files_nothing(tmp_path, capsys) -> None:
    bringing up nodes...
    bringing up nodes...

    ...sss..s....s......s.s................................................. [ 59%]
    .................................................                        [100%]
    114 passed, 7 skipped in 56.37s

### Call 6

Command:
    uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_factory_decisions.py -k "answered_lines_is_ready or none_finding"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..                                                                       [100%]
    2 passed in 2.68s

