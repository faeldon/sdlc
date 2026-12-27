# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fb4ccfce-597d-4134-abdf-b7f46aaa285a
Task: build

### Call 1

Command:
    ls .sdlc/work/642-evidence-informs-never-stops/ && cat .sdlc/work/642-evidence-informs-never-stops/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ```sh
    F=plugins/factory
    for f in $F/agents/builder.md $F/agents/resolver.md $F/prompts/patch.md $F/prompts/resolve.md $F/prompts/train-resolve.md $F/prompts/mend.md; do
      t=$(tr -s '[:space:]' ' ' < "$f")
      for rule in '$ <command>' 'cited negated' 'cite a green run' 'run that command again unpiped' 'Run each command named again' 'cite the search'; do
        case "$t" in *"$rule"*) echo "$f still says: $rule"; exit 1;; esac
      done
    done
    for f in $F/agents/builder.md $F/agents/resolver.md; do
      tr -s '[:space:]' ' ' < "$f" | grep -qF 'End it with `## Evidence`:** what you ran and what it showed, in prose' || { echo "$f"; exit 1; }
    done
    tr -s '[:space:]' ' ' < $F/prompts/mend.md | grep -qF 'Run what your report rests on, then reply again, the whole reply, ending with ## Evidence saying what you ran and what it showed.'
    tr -s '[:space:]' ' ' < $F/skills/build/SKILL.md | grep -qF 'a report whose session ran nothing or whose evidence record is missing'
    ! tr -s '[:space:]' ' ' < $F/skills/build/SKILL.md | grep -qF 'a cited command'
    ```

    ## The reviewers and the approver read the record

    ...
    </persisted-output>

### Call 2

Command:
    git status --short && git log --oneline -3 && ls -R .sdlc/work/642-evidence-informs-never-stops/runs | head -30 && git log --oneline -3 -- .sdlc/work/642-evidence-informs-never-stops
Exit: 0
Output:
     M tests/prompts/reask-builder.txt
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_retro.py
     M tests/test_skills.py
    ?? .sdlc/work/642-evidence-informs-never-stops/
    00aa57bd File 2026-12-28-1
    ea91d63a Close 635-autopilot-checks-after-begin
    6272e16d Autopilot runs a change's acceptance checks once, after the train begins
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    owed.md
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/642-evidence-informs-never-stops/.sdlc/work/642-evidence-informs-never-stops && cat plan.md; echo ----; sed -n 30,400p checks.md; echo ----; cat runs/owed.md runs/builder.sessions runs/session-start.jsonl; ls build 2>/dev/null
Exit: 1
Output:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`record_findings`, beside them'
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'come only from changes built before 642'
    tr -s '[:space:]' ' ' < docs/RETRO-SCORECARD.md | grep -qF 'autonomy.record_findings'
    ! tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF 'for the evidence check'
    ! tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "evidence check's citations"
    ! tr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF 'cites commands in its'
    tr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF 'The record is written for the reviewers and the person'
    grep -qF 'for the reviewers and the person ' plugins/factory/scripts/evidence.py
    ```
    ----
    NEXT: build
    ROUND: 1
    OWED: supervisor
    BY: agent build
    AT: 2026-12-27T17:07:29Z
    871d4a00-933f-4150-a887-cbcd09634064
    fb4ccfce-597d-4134-abdf-b7f46aaa285a
    {"session": "28bd24ee-c720-405a-ac89-99bb60b8cf21", "role": "spec-writer", "model": "opus", "effort": "high", "model_from": "config"}
    {"session": "871d4a00-933f-4150-a887-cbcd09634064", "role": "builder", "model": "opus", "effort": "high", "model_from": "config"}
    {"session": "fb4ccfce-597d-4134-abdf-b7f46aaa285a", "role": "builder", "model": "opus", "effort": "high", "model_from": "config"}

### Call 4

Command:
    git diff --stat && wc -l plugins/factory/scripts/evidence.py && git show HEAD:plugins/factory/scripts/evidence.py | wc -l
Exit: 0
Stages: 0 0
Output:
     plugins/factory/scripts/evidence.py               | 1133 ++------------
     plugins/factory/scripts/factory.py                |   82 +-
     plugins/factory/skills/build/SKILL.md             |    4 +-
     scripts/retro.py                                  |   20 +-
     scripts/run_records.py                            |   27 +-
     tests/fixtures/evidence-327-behaviour.evidence.md |  672 ---------
     tests/fixtures/evidence-327-behaviour.md          |   35 -
     tests/prompts/mend-builder.txt                    |    2 +-
     tests/prompts/patch-mend-builder.txt              |    2 +-
     tests/prompts/reask-builder.txt                   |    2 +-
     tests/test_evidence_record.py                     | 1633 ++-------------------
     tests/test_factory_agent.py                       |  239 +--
     tests/test_factory_depth.py                       |    8 +-
     tests/test_modules.py                             |   45 +-
     tests/test_patch_round.py                         |   44 +
     tests/test_retro.py                               |   39 +
     tests/test_skills.py                              |   19 +-
     29 files changed, 594 insertions(+), 3581 deletions(-)
         870 plugins/factory/scripts/evidence.py
        1763

### Call 5

Command:
    cd ~/.claude/projects/-Users-<term>-<term>-sdlc--claude-worktrees-642-evidence-informs-never-stops/ && ls -la && python3 -c "
    import json
    lines=open('871d4a00-933f-4150-a887-cbcd09634064.jsonl').read().splitlines()
    print(len(lines))
    out=[]
    for l in lines[-60:]:
        d=json.loads(l)
        m=d.get('message',{})
        c=m.get('content') if isinstance(m,dict) else None
        if isinstance(c,list):
            for b in c:
                if b.get('type')=='text': out.append(('TEXT',b['text'][:1500]))
                elif b.get('type')=='tool_use': out.append(('TOOL',json.dumps(b['input'])[:600]))
                elif b.get('type')=='tool_result':
                    cc=b.get('content'); out.append(('RES',str(cc)[:500]))
    for o in out[-40:]: print(o[0],o[1]); print()
    "
Exit: 0
Output:
    TEXT # Round 1 report: 642, the evidence check never stops a report for its citations

    Change 642 is built and left uncommitted. Two things are left for you:
    - **A spec conflict on R5.** I took a default you need to confirm (see Decisions).
    - **The gate.** The full suite passed on my second `check` run. The first run failed 8 tests, all fixed. I edited nothing after the green run.

    ## Slices built

    1. **The citation judge is removed, R1 to R4 and R12.** `evidence.py` drops from 1,763 lines to 870. Every name that judged a citation is gone, and so is the `shlex` import.
       - `evidence_problems` now stops a report in only two cases:
         - **No record (R4):** the session's record is missing, unwritten or not vouched for. The wording is unchanged.
         - **Ran nothing (R3):** the record shows no command that gave an exit. For the builder and the resolver this means any run in the record. For the behaviour check it means the latest run only, as before (R5).
       - The record itself is written, redacted and vouched exactly as before. The stage capture is unchanged.
    2. **No citation causes are written, R6 and R7.**
       - `MEND_MARKERS` now holds only `RAN_NOTHING → no-evidence` and `EVIDENCE_NO_RECORD → no-record`.
       - `replaced_digest()`, `never_ran_line()` and the `runs/never-ran.jsonl` write are removed from `factory.py`.
       - The `replaced` parameter is removed from `_record_evidence`, `evidence_run_text` and `write_evidence_record`, so no new `Replaced:` header is written.
       - `run_
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/642-evidence-informs-never-stops

### Call 6

Command:
    cd ~/.claude/projects/-Users-<term>-<term>-sdlc--claude-worktrees-642-evidence-informs-never-stops/ && python3 -c "
    import json
    lines=open('871d4a00-933f-4150-a887-cbcd09634064.jsonl').read().splitlines()
    for l in lines[::-1]:
        d=json.loads(l)
        m=d.get('message',{})
        c=m.get('content') if isinstance(m,dict) else None
        if isinstance(c,list) and m.get('role')=='assistant':
            t=[b['text'] for b in c if b.get('type')=='text']
            if t and 'Round 1 report' in t[0]: print(t[0]); break
    "
Exit: 0
Output:
    ## Decisions

    - DECISION: [default: spec] R5 says the four behaviour-check tests pass "with their assertions unchanged". Two of those tests also assert the builder's side of the citation judge, which R1, R10 and R12 remove. I kept every behaviour-check a
      - OPTION: keep the behaviour assertions, change the builder halves. The behaviour check stays pinned exactly as R5 asks, and R1, R10 and R12 hold; R5's wording is met for the behaviour role alone.
      - OPTION: leave both tests exactly as they were. This meets R5's words, but would keep `never_ran_findings` and the "Run each command named again" mend, contradicting R1, R10 and R12.
      - OPTION: split each into a behaviour test and a builder test. The intent is the same as the first option, but the test names change more.
      - WHY: `test_a_behaviour_check_is_judged_by_its_record_alone` called the removed `never_ran_findings` and asserted that a builder's citations stop the report. `test_a_behaviour_mend_says_what_the_script_checks` asserted the builder's mend

    No `- SKIP REVIEW:` lines: the diff changes behaviour across `factory.py`, `evidence.py`, `run_records.py` and `retro.py`, so the full panel should review it.

    ## Evidence

    ```
    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py tests/test_patch_round.py
    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py -k "rest_on_a_record or mend_cause or never_ran"
    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py -k "ran_nothing_mend_writes or no_replaced_line or never_ran_record_decides or mend_cause or records_its_cause or records_its_figures or own_session_in_the_workt
    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py tests/test_skills.py tests/test_factory_depth.py tests/test_prompts.py tests/test_suite_shape.py
    $ uv run --quiet --script scripts/sdlc.py accept 642
    ```
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/642-evidence-informs-never-stops

### Call 7

Command:
    git diff plugins/factory/scripts/factory.py scripts/run_records.py scripts/retro.py
Exit: 0
Output:
    +def _record_findings(show, listing) -> int:
    +    """`autonomy_counts()`'s `record_findings` (642 R9): every reviewer's `- CHANGE:` line
    +    (`CHANGE_RE`), in each `reviews/<round>/<role>.md` but the arbiter's `verified.md`, whose text
    +    names an evidence record (`EVIDENCE_PATH_RE`). 0 for a change with none. Never raises."""
    +    found = 0
    +    for rel in (listing("reviews") or "").splitlines():
    +        m = REVIEW_REPLY_RE.match(rel)
    +        if not m or m.group(1) == "verified":
    +            continue
    +        for line in (show(rel) or "").splitlines():
    +            change = CHANGE_RE.match(line)
    +            found += bool(change and EVIDENCE_PATH_RE.search(change.group(1)))
    +    return found
    +
    +
     def _never_ran(show, never: dict[str, str]) -> dict:
         """`autonomy_counts()`'s `never_ran` (490 R12), from `never`, each never-run mend's `MENDED`
         line and its role: the mends by role, their citations in `runs/never-ran.jsonl` by shape,

### Call 8

Command:
    grep -n 'listing(' scripts/run_records.py | head -20 && grep -n 'def autonomy_counts\|listing=' scripts/retro.py | head; grep -n '"record_findings"\|record_findings' scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    32:`show(rel) -> str | None` reads `<folder>/<rel>`, and `listing(rel) -> str` lists every path under
    2473:    listed = listing("reviews") or ""
    2512:    built = listing("build") or ""
    2546:        for path in (listing("") or "").splitlines()
    2649:    for rel in (listing("reviews") or "").splitlines():
    2785:            return str(listing(rel) or "").splitlines()
    2860:    for path in sorted((listing("build") or "").splitlines()):
    2914:    for path in (listing("runs") or "").splitlines():
    3042:    return sum(1 for path in (listing("build") or "").splitlines() if LAND_ASK_RE.match(path))
    3253:    for path in (listing("build") or "").splitlines():
    1755:        "record_findings": {
    1756:            "count": sum(c.get("record_findings") or 0 for _, c in found),
    1757:            "changes": sum(1 for _, c in found if c.get("record_findings")),
    3863:        f"{_stops_by(stops)}{_record_findings_text(a.get('record_findings'))}.",
    3926:def _record_findings_text(found: dict | None) -> str:

### Call 9

Command:
    sed -n 28,40p scripts/run_records.py && sed -n 2465,2485p scripts/run_records.py
Exit: 0
Output:
        (`gate_fail`, only when a gate file exists). None for a change built by hand (no
        `decision.md`)."""
        decision = show(DECISION_FILE)
        if decision is None:
            return None
        answer = opening(decision.splitlines(), DECISION_RE)
        m = answer[1] if answer else None
        listed = listing("reviews") or ""
        rounds: set[str] = set()
        reviews: dict[str, dict] = {}
        for path in listed.splitlines():
            parts = path.split("/")  # reviews, round-N, role.md
            if len(parts) != 3 or not parts[1].startswith("round-") or not parts[2].endswith(".md"):
                continue
            rounds.add(parts[1])
            lines = (show(path) or "").splitlines()
            if parts[2] == VERIFIED:
                # The arbiter's answers, counted on the reviewer whose request it dropped.
                for m in filter(None, map(DROPPED_RE.match, lines)):
                    r = reviews.setdefault(m.group(1), {"changes": 0, "requests": 0})

### Call 10

Command:
    sed -n 1,140p plugins/factory/scripts/evidence.py && grep -n '^def \|^[A-Z_]* = ' plugins/factory/scripts/evidence.py
Exit: 0
Output:
    626:COMPOUND_WORDS = frozenset({"if", "then", "elif", "else", "fi", "case", "esac", "for", "select",
    630:def _final_start(parts: list[tuple[str, str]]) -> int:
    639:def _compound(parts: list[tuple[str, str]]) -> bool:
    649:EVIDENCE_NO_RECORD = "evidence record"
    650:RAN_NOTHING = "its session ran no command"
    657:REFUSED_BEFORE_RUN = (
    665:NOT_EXECUTED = "Claude Code never ran it: "
    668:def _refused(call: dict) -> bool:
    680:HOOK_REFUSED_RE = re.compile(r"^PreToolUse:(?:Bash|PowerShell) hook error: ")
    683:def _hook_refused(call: dict) -> bool:
    690:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    696:def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    724:def write_evidence_record(
    754:SHELL_TOOLS = ("Bash", "PowerShell")
    757:EXIT_CODE_RE = re.compile(r"^Exit code (-?\d+)$")
    760:ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")
    763:def _result_text(content: object) -> str:
    776:def session_calls(stdout: str) -> list[dict] | None:
    830:def _not_executed(events: list[dict]) -> set[str]:
    849:def _read_result(call: dict, block: dict) -> None:

### Call 11

Command:
    sed -n 640,725p plugins/factory/scripts/evidence.py && git show HEAD:plugins/factory/scripts/evidence.py | grep -n 'def _judged' 
Exit: 0
Stages: 0 0
Output:
            return [f"{where}: its session's {EVIDENCE_NO_RECORD} wasn't written ({why}): {unchecked}"]
        named = f", {record.relative_to(folder).as_posix()}" if record else ""
        if record is None or not record.is_file():
            return [f"{where}: it has no {EVIDENCE_NO_RECORD}{named}: {unchecked}"]
        if not factory.vouched(root, folder, record):
            forged = f"{EVIDENCE_NO_RECORD}{named}, isn't one the script wrote"
            return [f"{where}: its {forged}: {unchecked}"]
        kept = record.read_text(encoding="utf-8")
        recorded = read_evidence_record(kept)
        # A call with an exit started: the harness's refusals, and a hook's, have none.
        latest = sum(1 for line in _lines(kept) if line.startswith("## Run "))
        judged = [c for c in recorded if role not in RUNS_THE_CHANGE or c["run"] == latest]
        if any(call["exit"] is not None for call in judged):
            return []
        return [f"{where}: {RAN_NOTHING}, by its {EVIDENCE_NO_RECORD}{named}"]


    def write_evidence_record(
        root: Path, folder: Path, target: Path, session: str, task: str, calls: list[dict]
    1523:def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:

### Call 12

Command:
    for t in test_a_behaviour_check_that_ran_nothing_stops test_a_behaviour_check_is_judged_by_its_record_alone test_a_behaviour_check_s_red_is_not_a_stop test_a_behaviour_mend_says_what_the_script_checks; do echo "=== $t"; diff <(git show HEAD:tests/test_evidence_record.py | awk "/^def $t\\(/,/^(def |@)/{print}" | sed '$d') <(awk "/^def $t\\(/,/^(def |@)/{print}" tests/test_evidence_record.py | sed '$d'); done
Exit: 0
Output:
    === test_a_behaviour_check_that_ran_nothing_stops
    === test_a_behaviour_check_is_judged_by_its_record_alone
    === test_a_behaviour_check_s_red_is_not_a_stop
    === test_a_behaviour_mend_says_what_the_script_checks

### Call 13

Command:
    grep -n 'def test_a_behaviour' tests/test_evidence_record.py; git show HEAD:tests/test_evidence_record.py | grep -n 'def test_a_behaviour'
Exit: 0
Stages: 0 0
Output:
    59:def test_a_behaviour_mend_says_what_the_script_checks(tmp_path, monkeypatch) -> None:
    713:def test_a_behaviour_check_s_red_is_not_a_stop(tmp_path) -> None:
    1423:def test_a_behaviour_check_is_judged_by_its_record_alone(tmp_path) -> None:
    1437:def test_a_behaviour_check_that_ran_nothing_stops(tmp_path) -> None:
    60:def test_a_behaviour_mend_says_what_the_script_checks(tmp_path, monkeypatch) -> None:
    764:def test_a_behaviour_check_s_red_is_not_a_stop(tmp_path) -> None:
    2615:def test_a_behaviour_check_is_judged_by_its_record_alone(tmp_path) -> None:
    2636:def test_a_behaviour_check_that_ran_nothing_stops(tmp_path) -> None:

### Call 14

Command:
    git show HEAD:tests/test_evidence_record.py > /tmp/642-old-ter.py; python3 - <<'EOF'
    import ast,difflib
    def funcs(src):
        t=ast.parse(src); lines=src.splitlines()
        return {n.name:"\n".join(lines[n.lineno-1:n.end_lineno]) for n in t.body if isinstance(n,ast.FunctionDef)}
    old=funcs(open('/tmp/642-old-ter.py').read()); new=funcs(open('tests/test_evidence_record.py').read())
    for n in ['test_a_behaviour_check_that_ran_nothing_stops','test_a_behaviour_check_is_judged_by_its_record_alone','test_a_behaviour_check_s_red_is_not_a_stop','test_a_behaviour_mend_says_what_the_script_checks']:
        print('===',n)
        print("\n".join(difflib.unified_diff(old[n].splitlines(),new[n].splitlines(),lineterm='',n=1)))
    EOF
Exit: 0
Output:
    -    found = _judged(tmp_path, "build/round-1.md", LISTED, ran)
    -    nothing = factory.evidence.EVIDENCE_CITES_NOTHING
    -    assert found == [f"build/round-1.md's {nothing} (`$ <command>`)"], found
    === test_a_behaviour_check_s_red_is_not_a_stop

    === test_a_behaviour_mend_says_what_the_script_checks
    ---
    +++
    @@ -3,3 +3,4 @@
         only that its session's record holds a command that started and gave an exit, and asks for no
    -    citation; a builder's still asks it to run each command named again."""
    +    citation; since 642 a builder's says the same, and no longer asks it to run each command named
    +    again."""
         checks = "it checks only that the record it writes of your session holds a command that started"
    @@ -12,3 +13,4 @@
         told = case.task(state, "mend", "builder")
    -    assert checks not in told and "Run each command named again" in told, told
    +    assert checks in told and "Run each command named again" not in told, told
    +    assert "$ <command>" not in told.split(BUILDER)[1], told
         case = Case(tmp_path / "land", monkeypatch)

### Call 15

Command:
    git diff plugins/factory/agents plugins/factory/prompts plugins/factory/skills
Exit: 0
Output:
    -The script can't accept your evidence: ${problems}. Run each command named again, then reply again, the whole reply, ending with ## Evidence.
    +The script can't accept your evidence: ${problems}. It reads none of your reply's lines for it: it checks only that the record it writes of your session holds a command that started and gave an exit. Run what your report rests on, then rep

     ## behaviour-evidence

    diff --git a/plugins/factory/skills/build/SKILL.md b/plugins/factory/skills/build/SKILL.md
    index 1eeef901..d18b8232 100644
    --- a/plugins/factory/skills/build/SKILL.md
    +++ b/plugins/factory/skills/build/SKILL.md
    @@ -452,8 +452,8 @@ the rest. Tell the person any `disagree` line and its change; take no step.
          and leave it at `stage: build`; the other changes run on. Whatever stopped it, never patch a
          verdict in, and never reset a commit. **A stop whose
          `way` is `mend` is the one kind this run can mend itself,** once for each role its `mend`
    -     names: a missing `## Evidence`, a cited command that doesn't hold, a reviewer's verdict lines
    -     that disagree, or another reply not in its shape. The agent is asked for the reply again:
    +     names: a report whose session ran nothing or whose evidence record is missing, a reviewer's
    +     verdict lines that disagree, or another reply not in its shape. The agent is asked for the reply again:

          ```bash
          uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task mend --role <a role in mend>

### Call 16

Command:
    grep -n -i 'evidence\|cite' plugins/factory/prompts/patch.md plugins/factory/prompts/resolve.md plugins/factory/prompts/train-resolve.md | head -20; git grep -n -i 'never-ran\|never_ran\|citation' -- plugins/factory scripts docs README.md .sdlc/REVIEW.md AGENTS.md | grep -v '^scripts/run_records.py\|^scripts/retro.py' | head -40
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/prompts/patch.md:30:A landing train holding this change found something in it, and the person's yes to the landing covers patch round ${round}, which the train opened on the change as it is stacked: fix what follows, editing
    plugins/factory/prompts/patch.md:38:${change}, below this change in the train, has its own patch round running beside this one, for its own fault in the same red: these lines of the red are its, so leave them alone, and fix only what this c
    plugins/factory/prompts/resolve.md:10:The base branch moved under this change, and rebasing onto it conflicts in: ${files}. Resolve each, keeping what both sides meant; edit only those files, run no git command, then report what you kept fr
    plugins/factory/prompts/train-resolve.md:10:A landing train stacks ${count} changes on ${base} in this order, and stacking ${change} onto the change before it conflicts in: ${files}. Resolve each so every change in the train keeps what it w
    docs/REFERENCE.md:2899:by the role mended; each commonest first. The causes a judged citation gave (`read-cited`,
    docs/REFERENCE.md:2902:judged a report's citations. Then `never_ran`, from those changes alone, the mends a citation
    docs/REFERENCE.md:2904:`runs/mend-causes`, so a change from before counts too), `by_shape`, their refused citations by the
    docs/REFERENCE.md:2905:shape the factory recorded for each in `runs/never-ran.jsonl` (`inside` a call the script couldn't
    docs/RETRO-SCORECARD.md:283:  `runs/mend-causes`, each citation a never-run mend's stop refused, with its shape, in
    docs/RETRO-SCORECARD.md:284:  `runs/never-ran.jsonl` (changes built before 642 alone), and the reviewers' findings that name
    docs/RETRO-SCORECARD.md:287:  (`by_cause`, `unknown` for a mend from before the causes were kept; a judged citation's causes
    docs/RETRO-SCORECARD.md:288:  from before 642 alone) and by role (`by_role`), the never-run mends by role and their citations
    docs/RETRO-SCORECARD.md:289:  by shape (`never_ran`, `unshaped` for a mend from before the shapes were kept), the reviewers'
    plugins/factory/README.md:1421:  runs/never-ran.jsonl          one JSON line for each citation a mend's stop refused as never
    plugins/factory/README.md:1422:                                ran, in a change built before 642, when citations were judged:
    plugins/factory/scripts/factory.py:6821:    """`text` with each citation of the change's own folder by its bare number, `work/NNN`,
    plugins/factory/scripts/factory.py:6824:    citation already followed by `-` are left as they are, as is `work/NNN*x`: the `*` is taken
    plugins/factory/scripts/factory.py:11588:# The causes a citation's stop gave (`read-cited`, `never-run`, `no-exit`, `red-run`, `part-run`,
    plugins/factory/scripts/factory.py:11630:    citation (642): a builder's is `evidence`, a behaviour check's, under `reviews/`, the
    scripts/sdlc.py:12466:    # A goal wrapped onto indented lines, with the text so far: its citation ends the last one.

### Call 17

Command:
    git grep -n -i "evidence check\|\`\$ <command>\`\|cited command\|its citations\|Replaced:" -- . ':!tests' ':!.sdlc/work' | head -30
Exit: 0
Stages: 0 0
Output:
    .sdlc/DIRECTION.md:101:evidence check's citation rules, `orienting.md`'s and the build skill's how-to-think prose, the
    .sdlc/DIRECTION.md:128:### ~~M31. The evidence check stops no change for a command that ran~~ Done: 337, 402, 414, 441, 473 and 477; spurious stops 0.67 per change from 1.23
    .sdlc/retros/2026-12-24.md:85:### Autonomy: Most of the stops in this window added nothing: 0.81 spurious stops per factory change, mostly behaviour checks the evidence check counted as never run. Where agents picked a default, the person k
    .sdlc/retros/2026-12-24.md:90:- Recommendation: Cut the evidence check's citation rules to what a guard needs, so a behaviour check whose command was piped or chained stops being counted as never run. Watch the escape rate, now 0.12, so tha
    plugins/factory/agents/approver.md:26:`→ superseded by D<m>` is a default a later one replaced: no assumption the build rests on, and
    plugins/factory/scripts/evidence.py:19:written before 642 may hold a `Replaced:` line there too, which every reader of calls skips.
    plugins/factory/scripts/evidence.py:328:    header lines before its first call (a `Replaced:` line, which records written before 642 may
    plugins/factory/scripts/factory.py:2192:    "that runs commands lists both, and a session given neither stops at its first evidence check"
    scripts/sdlc.py:2335:# The behaviour check's evidence, the file's last section: each `$ <command>` line, then the tail
    scripts/sdlc.py:2383:            "section holds no `$ <command>`"

### Call 18

Command:
    git branch --show-current && git log --oneline -1 main 2>/dev/null; ls -la .sdlc/work/642-evidence-informs-never-stops/
Exit: 0
Output:
    642-evidence-informs-never-stops
    00aa57bd File 2026-12-28-1
    total 80
    drwxr-xr-x@  7 <term>  staff    224 28 Dec 00:41 .
    drwxr-xr-x@  4 <term>  staff    128 28 Dec 00:21 ..
    -rw-r--r--@  1 <term>  staff   4457 28 Dec 00:41 checks.md
    -rw-r--r--@  1 <term>  staff   7779 28 Dec 00:23 intent.md
    -rw-r--r--@  1 <term>  staff   1314 28 Dec 00:21 plan.md
    drwxr-xr-x@ 10 <term>  staff    320 28 Dec 00:52 runs
    -rw-r--r--@  1 <term>  staff  19694 28 Dec 00:21 spec.md

### Call 19

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    SDLC_CPUS=1

### Call 20

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_evidence_record.py tests/test_patch_round.py tests/test_retro.py tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 27%]
    ........................................................................ [ 36%]
    ........................................................................ [ 45%]
    ........................................................................ [ 54%]
    ........................................................................ [ 63%]
    ........................................................................ [ 72%]
    ........................................................................ [ 81%]
    ........................................................................ [ 90%]
    ........................................................................ [ 99%]
    .....                                                                    [100%]
    797 passed in 75.04s (0:01:15)

### Call 21

Command:
    grep -n 'def test_a_builder_report_is_never\|def test_a_builder_report_whose_session\|def test_a_patch_report\|def test_an_edited_record_is_not_read\|def test_a_ran_nothing_mend\|def test_a_mending_session_records_no\|def test_the_never_ran_record_decides\|rest_on_a_record\|def test_autonomy_counts_read_each_mend_cause' tests/*.py
Exit: 0
Output:
    tests/test_evidence_record.py:448:def test_an_edited_record_is_not_read(tmp_path, capsys, monkeypatch) -> None:
    tests/test_evidence_record.py:803:def test_a_builder_report_is_never_stopped_for_its_citations(tmp_path, capsys, cause) -> None:
    tests/test_evidence_record.py:824:def test_a_builder_report_whose_session_ran_nothing_stops(tmp_path, capsys) -> None:
    tests/test_factory_agent.py:2345:def test_a_mending_session_records_no_replaced_line(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_agent.py:2398:def test_a_ran_nothing_mend_writes_no_citation_record(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_agent.py:2429:def test_the_never_ran_record_decides_nothing(tmp_path, capsys) -> None:
    tests/test_patch_round.py:614:def test_a_patch_report_is_never_stopped_for_its_citations(tmp_path, capsys, cause) -> None:
    tests/test_patch_round.py:625:def test_a_patch_report_whose_session_ran_nothing_is_mended(tmp_path, capsys) -> None:
    tests/test_retro.py:4279:def test_autonomy_counts_read_each_mend_cause() -> None:
    tests/test_retro.py:4378:def test_autonomy_counts_read_the_findings_that_rest_on_a_record() -> None:
    tests/test_retro.py:4396:def test_retro_autonomy_sums_the_findings_that_rest_on_a_record(tmp_path: Path) -> None:

### Call 22

Command:
    sed -n 740,850p tests/test_evidence_record.py && sed -n 600,650p tests/test_patch_round.py
Exit: 0
Output:
        background = {"command": "./check.sh", "exit": None, "why": "it ran in the background",
                      "output": ""}  # fmt: skip
        _patch_report(root, "Patched.\n\n## Evidence\n\nIt passed.\n", [background])
        out = _verdicts(root, capsys)
        assert (out["next"], out["mend"]) == ("mend", ["builder"]), out
        [problem] = out["problems"]
        assert problem == (
            f"build/patch-1.md: {factory.evidence.RAN_NOTHING}, by its evidence record, "
            "build/patch-1.evidence.md"
        ), problem
        assert factory.mend_causes("builder", out["problems"]) == ["no-evidence"]


    # ---------------------------------------------------------------- R15, R16


    def test_a_done_patch_builds_only_what_it_says_it_built(
        tmp_path, capsys, no_evidence_check
    ) -> None:
        """R15: a patch round sent D1 and D2 whose report says `BUILT` for D1 alone builds D1 once it is

### Call 23

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_builder_report_is_never_stopped_for_its_citations tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations 2>&1 | grep -E 'FAILED|AssertionError|passed|failed'
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: no-evidence
    tests/test_evidence_record.py:811: AssertionError
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'mend', 'why': None, ...}
    tests/test_patch_round.py:622: AssertionError
    FAILED tests/test_evidence_record.py::test_a_builder_report_is_never_stopped_for_its_citations[no-evidence]
    FAILED tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations[no-evidence]
    2 failed, 14 passed in 2.57s

### Call 24

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_builder_report_whose_session_ran_nothing_stops tests/test_patch_round.py::test_a_patch_report_whose_session_ran_nothing_is_mended 2>&1 | grep -E 'FAILED|AssertionError|passed|failed'
Exit: 0
Stages: 1 0
Output:
            reply = "Built it.\n\n## Evidence\n\nThe suite passed.\n"
    E           AssertionError: ([[]], [])
    tests/test_evidence_record.py:837: AssertionError
            _patch_report(root, "Patched.\n\n## Evidence\n\nIt passed.\n", [background])
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'gate', 'why': None, ...}
    tests/test_patch_round.py:635: AssertionError
    FAILED tests/test_evidence_record.py::test_a_builder_report_whose_session_ran_nothing_stops
    FAILED tests/test_patch_round.py::test_a_patch_report_whose_session_ran_nothing_is_mended
    2 failed in 2.41s

### Call 25

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_an_edited_record_is_not_read tests/test_evidence_record.py::test_a_behaviour_check_that_ran_nothing_stops 2>&1 | grep -E 'FAILED|AssertionError|passed|failed'
Exit: 0
Stages: 1 0
Output:
            _session(monkeypatch, CITES, _stream(("./check.sh", "Exit code 1\nFAILED", True)))
    E       AssertionError: []
    tests/test_evidence_record.py:463: AssertionError
    E           AssertionError: [[{'command': 'ls', 'exit': 0, 'why': None, 'output': ''}], [{'command': 'git status', 'exit': None, 'why': 'Permission for this action was denied by the Claude Code auto mode classifier. Reason: x', 'output': ''
    tests/test_evidence_record.py:1450: AssertionError
    FAILED tests/test_evidence_record.py::test_an_edited_record_is_not_read - Ass...
    FAILED tests/test_evidence_record.py::test_a_behaviour_check_that_ran_nothing_stops
    2 failed in 0.46s

### Call 26

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_builder_report_is_never_stopped_for_its_citations tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations tests/test_evidence_record.py::test_a_builder_report_whose_session_ran_nothing_stops tests/test_patch_round.py::test_a_patch_report_whose_session_ran_nothing_is_mended tests/test_evidence_record.py::test_an_edited_record_is_not_read tests/test_evidence_record.py::test_a_behaviour_check_that_ran_nothing_stops tests/test_evidence_record.py::test_a_behaviour_check_is_judged_by_its_record_alone tests/test_evidence_record.py::test_a_behaviour_check_s_red_is_not_a_stop tests/test_evidence_record.py::test_a_behaviour_mend_says_what_the_script_checks
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed in 2.94s

### Call 27

Command:
    sed -n 2340,2450p tests/test_factory_agent.py && sed -n 295,325p plugins/factory/scripts/evidence.py
Exit: 0
Output:
            lines += ["The session ran no command.", ""]
        for i, call in enumerate(calls, 1):
            if call["exit"] is None:
                exit_line = f"Exit: none ({(call['why'] or 'no exit')[:EVIDENCE_WIDTH]})"
            else:
                exit_line = f"Exit: {call['exit']}"
            output = _lines(call["output"].rstrip("\n"))[-EVIDENCE_TAIL:]
            output = [line[:EVIDENCE_WIDTH].rstrip() for line in output]
            while output and not output[0]:
                output.pop(0)
            lines += [f"### Call {i}", "", "Command:", *_indented(call["command"].rstrip("\n"))]
            lines += [exit_line]
            if call.get("stages"):
                lines += [f"{STAGES_FIELD}{' '.join(map(str, call['stages']))}"]
            lines += ["Output:", *_indented("\n".join(output)), ""]
        return "\n".join(lines) + "\n"


    def read_evidence_record(text: str) -> list[dict]:
        """Every call an evidence record holds, oldest first, as `{"run", "command", "exit", "why",

### Call 28

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py::test_a_mending_session_records_no_replaced_line tests/test_factory_agent.py::test_a_ran_nothing_mend_writes_no_citation_record 2>&1 | grep -E 'FAILED|AssertionError|passed|failed'
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert [['Task: buil...placed: abc']] == [['Task: buil...Task: reask']]
    tests/test_factory_agent.py:2362: AssertionError
            again = "Built it.\n\n## Evidence\n\nThe suite passed.\n"
            ran = [{"command": "uv run pytest -q", "exit": 0, "why": None, "output": "3 passed"}]
    E       AssertionError: assert [['Task: buil...placed: abc']] == [['Task: buil...'Task: mend']]
    tests/test_factory_agent.py:2420: AssertionError
    FAILED tests/test_factory_agent.py::test_a_mending_session_records_no_replaced_line
    FAILED tests/test_factory_agent.py::test_a_ran_nothing_mend_writes_no_citation_record
    2 failed in 0.47s

### Call 29

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py::test_a_ran_nothing_mend_writes_no_citation_record 2>&1 | grep -E 'FAILED|AssertionError|passed|failed'
Exit: 0
Stages: 1 0
Output:
            again = "Built it.\n\n## Evidence\n\nThe suite passed.\n"
            ran = [{"command": "uv run pytest -q", "exit": 0, "why": None, "output": "3 passed"}]
    E       AssertionError: builder 1 never-run
    tests/test_factory_agent.py:2417: AssertionError
    FAILED tests/test_factory_agent.py::test_a_ran_nothing_mend_writes_no_citation_record
    1 failed in 0.35s

### Call 30

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py::test_a_mending_session_records_no_replaced_line tests/test_factory_agent.py::test_a_ran_nothing_mend_writes_no_citation_record tests/test_factory_agent.py::test_the_never_ran_record_decides_nothing
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 1.33s

### Call 31

Command:
    sed -n 76,84p scripts/run_records.py && sed -n 4370,4420p tests/test_retro.py && grep -n 'def test_autonomy_counts_split_never_ran\|def test_retro_autonomy_splits_never_ran' tests/test_retro.py
Exit: 0
Output:
            "reviews/round-1/test.md": f"VERDICT: CHANGES\n{RESTS_ON_RECORD}{ELSEWHERE}",
        })  # fmt: skip
        _factory(root, "002-draft-titles", {"decision.md": READY})
        found = _autonomy(root)["record_findings"]
        assert found == {"count": 2, "changes": 1, "n": 2}, found
        text = sdlc.retro._autonomy_text(_autonomy(root), None)
        [line] = [x for x in text.splitlines() if x.startswith("- Spurious stops:")]
        assert "review findings resting on an evidence record: 2 in 1 of 2 changes" in line, line


    def test_autonomy_text_names_never_ran() -> None:
        """490 R13: the spurious-stops line adds the never-ran split by role and by shape when the
        window has a never-run mend, and reads as before with none, or in a report from before."""
        zero = {"total": 0, "changes": 0, "per_change": None, "n": 0}
        never = {"mends": 3, "by_role": {"behaviour": 2, "builder": 1},
                 "by_shape": {"cd": 2, "pipe": 1}, "unshaped": 0}  # fmt: skip
        stops = {"build": 3, "landing": 0, "changes": 2, "per_change": 1.5, "n": 2,
                 "by_cause": {"never-run": 3}, "by_role": {"behaviour": 2, "builder": 1},
    4315:def test_autonomy_counts_split_never_ran() -> None:
    4351:def test_retro_autonomy_splits_never_ran(tmp_path: Path) -> None:

### Call 32

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_autonomy_counts_read_each_mend_cause tests/test_retro.py::test_autonomy_counts_split_never_ran tests/test_retro.py::test_retro_autonomy_splits_never_ran tests/test_retro.py::test_autonomy_counts_read_the_findings_that_rest_on_a_record 2>&1 | grep -E 'FAILED|AssertionError|Error|passed|failed'
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert {'other': 2, ..., 'copied': 1} == {'never-run':...pied': 1, ...}
    tests/test_retro.py:4298: AssertionError
    E       KeyError: 'never-run'
    tests/test_retro.py:4338: KeyError
    tests/test_retro.py:4391: AssertionError
    FAILED tests/test_retro.py::test_autonomy_counts_read_each_mend_cause - Asser...
    FAILED tests/test_retro.py::test_autonomy_counts_split_never_ran - KeyError: ...
    FAILED tests/test_retro.py::test_autonomy_counts_read_the_findings_that_rest_on_a_record
    3 failed, 1 passed in 1.71s

### Call 33

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_autonomy_counts_read_each_mend_cause tests/test_retro.py::test_autonomy_counts_split_never_ran tests/test_retro.py::test_retro_autonomy_splits_never_ran tests/test_retro.py::test_autonomy_counts_read_the_findings_that_rest_on_a_record tests/test_retro.py::test_retro_autonomy_sums_the_findings_that_rest_on_a_record
Exit: 1
Output:
        def test_autonomy_counts_read_the_findings_that_rest_on_a_record() -> None:
            """642 R9: `record_findings` counts a reviewer's `- CHANGE:` lines naming an evidence record,
            across every `reviews/*/<role>.md`, never the arbiter's `verified.md`, nor a line naming
            another path; a change with none, one closed before 642 among them, counts 0."""
            fr = sdlc.run_records
            files = {
                "decision.md": READY,
                "reviews/round-1/code.md": f"VERDICT: CHANGES\n{RESTS_ON_RECORD}{ELSEWHERE}",
                "reviews/round-2/test.md": "VERDICT: CHANGES\n- CHANGE: see build/round-2.evidence.md\n",
                "reviews/land-1/code.md": f"VERDICT: CHANGES\n{ELSEWHERE}",
                "reviews/round-1/verified.md": f"- KEPT: code: C1: the record shows it\n{RESTS_ON_RECORD}",
                "build/round-1.md": RESTS_ON_RECORD,
            }
    >       assert fr.autonomy_counts(*_run(files))["record_findings"] == 2
    E       assert 3 == 2

    tests/test_retro.py:4391: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_autonomy_counts_read_the_findings_that_rest_on_a_record
    1 failed, 4 passed in 2.76s

### Call 34

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_autonomy_counts_read_each_mend_cause tests/test_retro.py::test_autonomy_counts_split_never_ran tests/test_retro.py::test_retro_autonomy_splits_never_ran tests/test_retro.py::test_autonomy_counts_read_the_findings_that_rest_on_a_record tests/test_retro.py::test_retro_autonomy_sums_the_findings_that_rest_on_a_record
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 2.51s

### Call 35

Command:
    ! grep -n -E 'False and not factory|c\["run"\] <= latest|Replaced: abc|no section"|RAN_NOTHING, "never-run"|if role not in RUNS_THE_CHANGE:' plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 36

Command:
    git grep -n 'record_findings' -- docs README.md plugins/factory/README.md scripts && echo ---- && git grep -n -E 'never_ran|spurious_stops' -- docs README.md plugins/factory/README.md
Exit: 0
Output:
    docs/REFERENCE.md:2909:before the file was kept has. `record_findings`, beside them: `count`, the reviewers' `- CHANGE:`
    docs/RETRO-SCORECARD.md:290:  findings resting on an evidence record (`autonomy.record_findings`), and `autonomy.looks`.
    scripts/retro.py:1755:        "record_findings": {
    scripts/retro.py:1756:            "count": sum(c.get("record_findings") or 0 for _, c in found),
    scripts/retro.py:1757:            "changes": sum(1 for _, c in found if c.get("record_findings")),
    scripts/retro.py:3863:        f"{_stops_by(stops)}{_record_findings_text(a.get('record_findings'))}.",
    scripts/retro.py:3926:def _record_findings_text(found: dict | None) -> str:
    scripts/run_records.py:2538:    say (442). `record_findings` (642 R9): the reviewers' `- CHANGE:` lines naming an evidence
    scripts/run_records.py:2539:    record (`_record_findings()`). None for a change built by hand (no `decision.md`). Never
    scripts/run_records.py:2640:        "record_findings": _record_findings(show, listing),
    scripts/run_records.py:2644:def _record_findings(show, listing) -> int:
    scripts/run_records.py:2645:    """`autonomy_counts()`'s `record_findings` (642 R9): every reviewer's `- CHANGE:` line
    ----
    docs/REFERENCE.md:2893:`spurious_stops`: the mends, the one stop a run clears
    docs/REFERENCE.md:2902:judged a report's citations. Then `never_ran`, from those changes alone, the mends a citation
    docs/REFERENCE.md:3056:counted here: `autonomy.spurious_stops` gives them, a build's apart from a landing's. `changes`,
    docs/RETRO-SCORECARD.md:286:- **Status:** captured: `autonomy.spurious_stops`, at build and at landing, per change, by cause
    docs/RETRO-SCORECARD.md:289:  by shape (`never_ran`, `unshaped` for a mend from before the shapes were kept), the reviewers'

### Call 37

Command:
    sed -n 2885,2915p docs/REFERENCE.md && sed -n 3050,3062p docs/REFERENCE.md && git diff docs/FEATURES.md .sdlc/REVIEW.md docs/CONTRIBUTING.md
Exit: 0
Output:
     | `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
     | `plugins/factory/scripts/autopilot.py` | autopilot, its state, its loop, its holds and its budgets, loaded and bound as `landing.py` is and listed in `[review] sensitive` too |
     | `plugins/factory/scripts/run_state.py` | the build loop's one reading, `loop_state()`, which `verdicts` prints, loaded and bound as `landing.py` is |
    -| `plugins/factory/scripts/evidence.py` | the evidence check, a reply's `## Evidence` judged against the record of its session's own calls, loaded and bound as `landing.py` is |
    +| `plugins/factory/scripts/evidence.py` | the evidence record of each session's own calls, written for the reviewers, and the one judgement of it (a session that ran nothing), loaded and bound as `landing.py` is |
     | `plugins/factory/scripts/parking.py` | a busy host's park and `ready`'s list, loaded and bound as `landing.py` is |
     | `plugins/factory/scripts/tuning.py` | `tune`'s figures: each `factory.toml` setting beside what the window's run records show, read through `run_records.py`, loaded and bound as `landing.py` is |
     | `plugins/factory/scripts/holding.py` | what a build waits on and the hold, loaded and bound as `landing.py` is |
    diff --git a/docs/FEATURES.md b/docs/FEATURES.md
    index 1395341b..7d83b8a1 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -87,7 +87,7 @@ graph LR
     - **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: its goal, the reads that start each update, the update after every turn that did work, in th
     - **`amend`**: the second fixed edit of an approved Tier 2 spec, beside moving a requirement to Verification: one numbered requirement added, marked `(added by D<n>)`, by `factory.py amend`, only on the person's blocking answer starting `a
     - **`rewrite`**: the third fixed edit of an approved Tier 2 spec, beside `amend` and moving a requirement to Verification: one requirement changed to the person's words, marked `(changed by D<n>)`, or struck through, marked `(dropped by D<
    -- **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent's slot of the mach
    +- **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent's slot of the mach
     - **`command-timeout`**: the `PreToolUse` hook a per-command session is given, which raises a Bash call's own `timeout` by its wait for a slot, changing nothing else and deciding no permission. Specified: `plugins/factory/README.md`. Depen
     - **`sweep`**: `factory.py sweep`, the read-only reading of each factory change at `stage: build`: the step its supervisor would take now, whose step that is, whether an `agent`, `gate`, `check` or `precheck` is running on it (its busy loc

### Call 38

Command:
    grep -n -i 'evidence' AGENTS.md; grep -n -i 'Shown, not said' -A6 plugins/factory/README.md | head -20
Exit: 0
Stages: 0 0
Output:
    202:person's rating, drafts never committed. It runs the host's `retro.evidence`, `retro.indicators`
    203:and `retro.test_times` (`_evidence()`, the only place they run), so `retro` is not in `READ_ONLY`.
    347:`landing.py`, `train.py`, `patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`,
    931:- **Shown, not said.** Working, high-quality code matters more than a step that adds nothing to
    932-  it: proof of a claim is welcome, and never required, since proof is neither necessary nor
    933-  sufficient for working code. So the script shows what ran rather than asking an agent to prove
    934-  it. After each run, `agent` writes every shell call the session ran, from its own stream, into
    935-  the reply's evidence record (`build/round-<N>.evidence.md` and its kin), credentials redacted and
    936-  vouched for in the records ledger: each command, its exit, its pipe's stage exits when recorded,
    937-  and its output's last lines. The record is written for the reviewers and you. A builder report,

### Call 39

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    521 files already formatted

### Call 40

Command:
    uv run --quiet --script scripts/sdlc.py accept 642
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 41

Command:
    uv run --quiet --script scripts/sdlc.py accept 642
Exit: 0
Output:
        },
        {
          "name": "The docs drop the citation judge",
          "command": "readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)\ncase \"$readme\" in *'**Shown, not said.** Working, high-quality code matters more than a step that adds nothing to it: proof of a claim is welcome, and never re
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "00aa57bd52c17cb3c242324162c3217300c3f426",
      "problems": [],
      "warnings": []
    }

### Call 42

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 642
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/642-evidence-informs-never-stops/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    642-evidence-informs-never-stops: the remote gate warns: the gate mirror's Actions budget runs out in about 0.0 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $154 would carry it there

