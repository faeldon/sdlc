# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f1009bdb-aa90-4991-8cc8-8f05b96f9a53
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue/.sdlc/work/585-triage-adopts-the-filed-issue && ls . build reviews/* 2>/dev/null; cat intent.md | head -80; cat checks.md; cat decisions.md 2>/dev/null | head -40
Exit: 0
Output:
    ```sh
    f=docs/REFERENCE.md; j=$(tr -s '[:space:]' ' ' < "$f"); n=$(printf '%s' "$j" | grep -o 'held on that issue itself' | wc -l); m=$(printf '%s' "$j" | grep -o 'no second issue' | wc -l); test "$n" -ge 2 && test "$m" -ge 2 && printf '%s' "$j" |
    ```

    ## contributing-names-the-tracker-calls

    R14: `docs/CONTRIBUTING.md`'s *Writing a tracker* names `issue()`, `mark()`'s `label=` and
    `keep_from`; only rewording it could fail it.

    ```sh
    j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' "$j" | grep -qF -- '- `issue(number)`:' && printf '%s' "$j" | grep -qF 'close=None, label=True)`' && printf '%s' "$j" | grep -qF '`keep_from`'
    ```
    # Decisions

    - [ ] D1 (builder round 1, default): An issue holding any comment the register marked (entry, retired, moved or notes) can't be adopted, not only one holding an entry. Going ahead with that unless told otherwise. OPTION: any register mark:
      - WHY: an issue the register already wrote on isn't plainly "someone filed it", and refusing it costs only a separate issue
      - REASON: spec
    - [ ] D2 (builder round 1, finding): R7 and R8 keep the filer's body byte for byte only off Windows. The tracker's `_gh()` writes stdin in text mode, which on Windows turns every `\n` into `\r\n`, and bodies written in GitHub's web form alr
    - [ ] D3 (code round 1, default): D1 and D2 (builder's) stand as logged. The D1 default (refuse an issue the register has already marked) is safe because the entry then goes to an issue of its own. D2 (byte-for-byte keeping only off Windows
    - [ ] D4 (builder round 2, finding): A change opened by hand with `/sdlc:intent` and then built by the factory gets no ledger record of its own issue. Only open-seed and autopilot write one. Its `filed` rests on the member's entry, so the f

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue && cat .sdlc/work/585-*/build/round-2.gate.md | head -30; cat .sdlc/work/585-*/reviews/round-1/behaviour.md | head -30; git status --short | head -20
Exit: 0
Output:
    - **Result:** 25 passed in 16.9s, with `-n` set to my `SDLC_CPUS` share.
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/register_github.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/intent/SKILL.md
     M skills/triage/SKILL.md
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_seed.py
     M tests/test_intake.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_register_github.py
    ?? .sdlc/work/585-triage-adopts-the-filed-issue/

### Call 3

Command:
    cat .sdlc/work/585-*/reviews/round-1/security.md | head -40; grep -n "def filed_by_someone" -A40 scripts/register_github.py; grep -n "def _closes_report" -A50 scripts/sdlc.py | head -90
Exit: 0
Output:
    13942-    records = recorded_issues(home, committed_only=True)
    13943-    if only is not None:
    13944-        records = {n: r for n, r in records.items() if n in only}
    13945-    if not records and (only is not None or not hasattr(found, "unmark")):
    13946-        return report
    13947-    # A full pass (close, mark-triaged) lists each issue's marks once, where the tracker can, so an
    13948-    # issue marked already costs no view of its own. A pass over a change's own few (`only`) lists
    13949-    # the numbers alone: every open issue's comments would cost more than the views they save.
    13950-    # A marks listing that fails falls back to the numbers.
    13951-    try:
    13952-        marks = None
    13953-        if only is None and hasattr(found, "open_marks"):
    13954-            marks = found.open_marks()
    13955-        still_open = marks if marks is not None else found.open_numbers()
    13956-    except Exception as e:  # a tracker that fails here still lets close land
    13957-        report["failed"].append(f"listing open issues: {type(e).__name__}: {e}")
    13958-        return report
    13959-    if still_open is None:
    13960-        report["failed"].append("couldn't list the open issues")
    13961-        return report

### Call 4

Command:
    git diff -U2 -- plugins/factory/scripts/factory.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/landing.py | head -300
Exit: 0
Output:
         except OSError as e:
             out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}; rerun")
    diff --git a/plugins/factory/scripts/landing.py b/plugins/factory/scripts/landing.py
    index 9940f938..b391baf0 100644
    --- a/plugins/factory/scripts/landing.py
    +++ b/plugins/factory/scripts/landing.py
    @@ -1675,6 +1675,12 @@ def land_signals(
                 excluded += [f"{why}: ship it by hand" for why in bad_bugs(undone, words)]
         # Preflight reads the branch's own intent; the ledger's record of it can't be edited out (219).
    -    if (pre.get("closes") or {}).get("closes") or factory.intent_closes(folder):
    +    said = pre.get("closes") or {}
    +    if said.get("closes") or factory.intent_closes(folder):
             add("issue", "came from a public issue (closes:)")
    +    # Its own issue someone filed, or a register that can't say, lands with a person (585 R11).
    +    elif said.get("filed"):
    +        add("issue", f"came from a public issue (its own, #{said['filed'][0]})")
    +    elif said.get("filed_unread"):
    +        add("issue", f"may have come from a public issue: {said['filed_unread']}")
         ci = pre.get("ci") or {}
         if ci.get("state") == "red":

### Call 5

Command:
    git diff --stat -- tests | tail -3; uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_register_github.py tests/test_factory_seed.py tests/test_autopilot.py -k "own_issue or filed or edited or planted or adopt or closes" 2>&1 | tail -8
Exit: 0
Output:
     tests/test_modules.py         |   5 +-
     tests/test_register_github.py | 323 +++++++++++++++++++++++++++++++++++++++++-
     7 files changed, 480 insertions(+), 6 deletions(-)
    bringing up nodes...
    bringing up nodes...

    .............................................                            [100%]
    45 passed in 70.83s (0:01:10)

### Call 6

Command:
    grep -n "def intent_closes" -A22 plugins/factory/scripts/factory.py; grep -n "def recorded_closes" -A15 plugins/factory/scripts/factory.py; grep -n "def filed_from_itself" -A15 scripts/register_github.py; grep -n "own_issue\|edited_out\|planted" tests/*.py | head
Exit: 0
Output:
    987-
    988-def filed_by_someone(root: Path, number: int) -> bool:
    989-    """Whether issue `number` is a change's issue someone filed (585 R11): the seed entry it holds
    990-    was filed from it (`filed_from_itself()`), or its body holds `FILED_MARK`, as the copy readers
    991-    read has it. The entry decides even once the filer has edited the mark out of their body, or
    992-    planted a seed marker in it. Raises `OSError` when it can't be read."""
    993-    seen = view(_holders(root))
    994-    holder = seen["issues"].get(number) or {}
    995-    if KIND_LABELS["nit"] not in holder.get("labels", []) and any(
    996-        filed_from_itself(sdlc.parse_entries(found["text"])[0], number)
    tests/test_archive.py:237:def test_close_fills_the_changes_own_issue_then_removes_the_folder(tmp_path, gh, capsys) -> None:
    tests/test_autopilot.py:1680:def test_opened_intent_leaves_its_own_issue_off_closes() -> None:
    tests/test_autopilot.py:1772:def test_a_seed_on_its_own_issue_records_it_in_the_ledger(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land.py:8319:def test_a_filed_own_issue_is_an_issue_signal(tmp_path, closes) -> None:
    tests/test_modules.py:792:    planted = 'def peek(root):\n    return (root / ".sdlc/work/inbox.md").read_text()\n'
    tests/test_modules.py:793:    assert _names_the_register(planted) == {"peek"}, "the control"
    tests/test_nothing_local.py:7:`/Users/<name>/...` in an artifact. This scans every doc, script and test for those, and planted
    tests/test_nothing_local.py:125:def test_a_planted_citation_is_caught(tmp_path: Path) -> None:
    tests/test_nothing_local.py:131:def test_a_planted_home_path_is_caught_but_not_claude_s_own(tmp_path: Path) -> None:
    tests/test_register_github.py:1098:def test_preflight_names_a_filed_own_issue(tmp_path, gh, capsys, monkeypatch) -> None:

### Call 7

Command:
    j=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md); for p in 'held on that issue itself' 'no second issue'; do printf '%s' "$j" | grep -o "$p" | wc -l; done; printf '%s' "$j" | grep -cF 'body is never read'; printf '%s' "$j" | grep -cF 'kept below `<!-- sdlc:filed -->`'
Exit: 0
Output:
           3
           3
    1
    1

