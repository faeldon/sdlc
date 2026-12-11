# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 14e78afb-d7fe-4518-b1bb-a925cefefa82
Task: build

### Call 1

Command:
    ls .sdlc/work/337-evidence-cwd-per-call && cat .sdlc/work/337-evidence-cwd-per-call/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Record each call's working directory** by wrapping commands or adding a hook. The stream carries no working directory, and a wrapper changes the very commands agents cite.
    - **Keep the replaced reply as a file beside the new one.** That adds a committed file a reply, which the landing and the docs would have to account for. A 16-character digest in the vouched record is enough to tell "the same citations".
    - **Decide "copied" from the record alone (citations another session ran).** A copied reply whose earlier reply also cited never-run commands matches no earlier run, so that rule would never fire in the case the intent describes.
    - **Make a copied reply a refusal even when its citations ran.** That would add stops, against O3. It is left to the person (see the questions).
    - **Change the reask or behaviour prompts to forbid copying.** The intent doesn't ask for it. The copied words already reach the next session through `evidence_mend()`.

    ## Verification

    - `uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py`: all pass, R1–R10's new tests included.
    - Before the fix, the builder runs the 327 test (R4) and the in-checkout test (R1) on the base branch's `evidence.py`, by writing the tests first. Both fail with `the session never ran it`. That red run is cited in round 1's `## Evidence`.
    - `./check.sh` passes: ruff, the formatter, the full pytest run, and `claude plugin validate --strict`.
    - `grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py` prints a line from each file.
    - The survey (builder; git reads only, free): `git log --all --format=%H --diff-filter=A -- '.sdlc/work/*/build/*.evidence.md'`, then reading each record for a `cd` inside the checkout followed by a bare call. The notes say how many such pa
    - The 41 stops (builder; git reads only): the counts by cause, as Design says, in `plan.md`'s notes. Healthy output is a table of the three groups that sums to 41.
    - The person's: a diff read confirming that no existing test in `tests/test_evidence_record.py` was edited (R5's "unchanged"). After landing, optionally, the next factory build's behaviour check, a paid run, confirms that a reviewer moving

    ?? .sdlc/work/337-evidence-cwd-per-call/
    6fb91754 Retrospective 2026-12-11
    b31696f4 Close 335-change-folder-paths-ignored
    33c9facc A host ignore rule can't silently drop part of a change's folder

### Call 2

Command:
    wc -l plugins/factory/scripts/evidence.py tests/test_evidence_record.py && ls .sdlc/work/337-evidence-cwd-per-call/runs && cat plugins/factory/scripts/evidence.py
Exit: 0
Output:
    The record. After each run, `agent` reads every shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`,
    330) the session ran itself from its own
    `stream-json` stream (`session_calls()`, the only reader of its `tool_use` and `tool_result`
    entries; a sub-agent's calls left out) into the reply's evidence record,
    `build/<kind>-<n>.evidence.md` or `build/<kind>-<n>.<role>.evidence.md` (`evidence_record()`): one
    `## Run <k>` section a run,
    appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
    none: run in the background, refused, no result) and its output's last `EVIDENCE_TAIL` (20) lines.
    Each credential shape it holds (a private key block, a token, an `Authorization:<redacted>
    a `NAME=value` whose name holds a secret's word) is written as `<redacted>` (`SECRET_SHAPES`), in
    the command and in all of the output before the tail is cut; a record is committed, so a secret in
    it would be in history for good. Each version of the record is vouched for in the records ledger
    before it is written (`factory._vouch()`), and a record the script didn't write is never added to.

    The judgement (`evidence_problems()`, the one judge). Each citation is checked against the
    record's latest run that started of that exact command (refused runs below), runs of whitespace
    aside, an echoed exit
    ...
    </persisted-output>

### Call 3

Command:
    cat .sdlc/work/337-evidence-cwd-per-call/runs/step.md; cat .sdlc/work/337-evidence-cwd-per-call/runs/spec-questions.md | head -50; git show c8015fc5 --stat | head -40
Exit: 0
Output:
     .../build/round-1.evidence.md                      | 696 +++++++++++++++++++++
     .../build/round-1.files                            |   2 +
     .../build/round-1.gate.md                          |  95 +++
     .../build/round-1.md                               |  42 ++
     .../327-round-selector-runs-script/decisions.md    |   6 +
     .../work/327-round-selector-runs-script/entries.md |  34 +
     .../327-round-selector-runs-script/findings.md     | 104 +++
     .../work/327-round-selector-runs-script/intent.md  |  81 +++
     .sdlc/work/327-round-selector-runs-script/notes.md |  59 ++
     .../reviews/round-1/behaviour.md                   |  35 ++
     .../reviews/round-1/code.md                        |  22 +
     .../reviews/round-1/docs.md                        |  15 +
     .../reviews/round-1/security.md                    |  26 +
     .../reviews/round-1/test.md                        |  31 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   8 +
     .../runs/mend-causes                               |   2 +
     .../327-round-selector-runs-script/runs/mended     |   2 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   1 +

### Call 4

Command:
    W=.sdlc/work/327-round-selector-runs-script; git show c8015fc5:$W/reviews/round-1/behaviour.md; echo =====; git show c8015fc5:$W/build/round-1.behaviour.evidence.md | grep -nE '^(## Run|### Call|Session:|Task:|Exit:)|^    (cd|uv|git|\$)' | head -120; git show c8015fc5:$W/runs/mend-causes
Exit: 0
Output:
    504:    cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script/.sdlc/work/327-round-selector-runs-script && cat intent.md decisions.md notes.md build/round-1.md build/round-1.gate.md build/round-1.files; ls checks.md spec.md 2>
    505:Exit: 1
    528:### Call 2
    542:Exit: 0
    548:### Call 3
    552:Exit: 0
    557:### Call 4
    561:Exit: 0
    584:### Call 5
    588:Exit: 0
    611:### Call 6
    615:Exit: 0
    638:### Call 7
    641:    git status --short; grep -nE "\.(__file__|FACTORY_SCRIPT|SCRIPT)\b" tests/test_*.py
    642:Exit: 0
    664:### Call 8
    667:    uv run --quiet --group dev pytest -q tests/test_round_tests.py
    668:Exit: 0
    behaviour 1 never-run
    behaviour 1 reask never-run

### Call 5

Command:
    grep -n "^def \|^@pytest\|fixtures" tests/test_evidence_record.py | head -150
Exit: 0
Output:
    1177:def test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied(tmp_path) -> None:
    1197:def test_a_cd_elsewhere_still_has_to_have_run(tmp_path) -> None:
    1221:def test_a_negated_pipefail_red_tells_only_the_last_stage(tmp_path) -> None:
    1246:def test_a_cited_file_read_never_run_says_so(tmp_path) -> None:
    1266:@pytest.mark.portable
    1267:def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
    1284:@pytest.mark.portable
    1285:def test_the_behaviour_brief_names_the_placeholder_form() -> None:
    1297:def test_the_mend_markers_are_the_evidence_wordings() -> None:
    1320:@pytest.mark.portable
    1321:def test_a_refusal_is_only_the_harness_s_words() -> None:
    1336:def _streamed(tmp_path, reply: str, *streams: str, role: str = "builder") -> tuple[list, Path]:
    1356:def test_a_refused_run_is_no_run_for_judging(tmp_path) -> None:
    1371:def test_a_citation_only_refused_says_to_rerun_it_alone(tmp_path) -> None:
    1402:def test_a_run_that_started_with_no_exit_still_counts(tmp_path) -> None:
    1411:def test_judging_never_rewrites_a_record(tmp_path) -> None:
    1428:def _tree_runs(tmp_path, cited: str, *runs: list[dict]) -> list[str]:
    1443:def test_a_cd_home_after_a_trip_elsewhere(tmp_path) -> None:
    1488:@pytest.mark.portable
    1489:def test_the_evidence_prompts_ask_for_a_response_of_its_own() -> None:

### Call 6

Command:
    sed -n 1,30p tests/test_evidence_record.py; sed -n 600,660p tests/test_evidence_record.py; sed -n 900,925p tests/test_evidence_record.py; sed -n 1130,1220p tests/test_evidence_record.py; sed -n 1425,1495p tests/test_evidence_record.py
Exit: 0
Output:
        # Round 1, test: refused calls are skipped, a refused trip moving nothing.
        refused = [_call(PYTEST, 0), _call(PYTEST, None, why=NO_VERDICT),
                   _call(trip, None, why=NO_VERDICT)]  # fmt: skip
        assert _tree_runs(tmp_path, home, refused) == [], "refusals left out of the walk"
        after = [_call(trip, None, why=NO_VERDICT), _call(PYTEST, 0)]
        assert _tree_runs(tmp_path, home, after) == [], "a refused trip never left home"
        # Round 1, test: R3 for a citation led by a `cd` home.
        found = _tree_runs(tmp_path, home, [_call(PYTEST, None, why=NO_VERDICT)])
        assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
        assert factory.evidence.CITED_NEVER_RAN not in found[0], found


    @pytest.mark.portable
    def test_the_evidence_prompts_ask_for_a_response_of_its_own() -> None:
        """322 R8: the builder's and the behaviour check's prompts each say to run a command they
        will cite in a response of its own, and to run a refused one again that way."""
        for name in ("builder.md", "reviewer-behaviour.md"):
            text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
            assert "in a response of its own" in text, name
            assert "refused before it started" in text, name

### Call 7

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def _placeholders\|def _own_folder\|CLONE_MARK =\|def _vouch\|def vouched\|MEND_CAUSE_NAMES\|MEND_MARKERS\|def mend_causes\|def _record_evidence\|_record_evidence(\|evidence\.\(CITED\|EVIDENCE\)" $F | head -50; grep -n "^NAME\|^def _change" tests/factory_helpers.py
Exit: 0
Output:
    5009:def _placeholders(text: str, root: Path) -> str:
    5174:def _own_folder(text: str, name: str) -> str:
    6759:# `MEND_CAUSE_NAMES` order: `builder 2 never-run,no-exit`. Written by `agent` alone, just before
    6763:MEND_CAUSE_NAMES = (
    7196:    return evidence.EVIDENCE in [line.strip() for line in lines]
    7674:MEND_MARKERS = (
    7676:    ("holds no VERDICT", "verdict-lines"), (evidence.EVIDENCE_NO_SECTION, "no-evidence"),
    7677:    (evidence.EVIDENCE_CITES_NOTHING, "no-evidence"), (evidence.EVIDENCE_NO_RECORD, "no-record"),
    7678:    (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_REFUSED, "refused"),
    7679:    (evidence.CITED_NEVER_RAN, "never-run"), (evidence.CITED_NO_EXIT, "no-exit"),
    7680:    (evidence.CITED_PART_RUN, "part-run"), (evidence.CITED_RED_RUN, "red-run"),
    7684:def mend_causes(role: str, problems: list[str]) -> list[str]:
    7686:    `MEND_MARKERS` cause, every arbiter problem `arbiter-answers`, one of no known shape `other`,
    7687:    and `other` alone when no problem names the reply. Each cause once, in `MEND_CAUSE_NAMES`
    7692:        else next((cause for marker, cause in MEND_MARKERS if marker in p), "other")
    7695:    return [c for c in MEND_CAUSE_NAMES if c in found]
    8161:    if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
    8162:        out["evidence"] = evidence._record_evidence(root, folder, target, session, task, calls)
    29:NAME = "008-reopen-drafts"
    73:def _change(

### Call 8

Command:
    F=plugins/factory/scripts/factory.py; sed -n 5009,5030p $F; sed -n 5174,5190p $F; sed -n 6755,6775p $F; sed -n 7665,7700p $F; sed -n 8040,8175p $F
Exit: 0
Output:
        m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
        if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent
        # What the session ran, from its own stream, beside the reply that owes evidence for it: a
        # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
        if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
            out["evidence"] = evidence._record_evidence(root, folder, target, session, task, calls)
        if mending:
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")
            with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind}\n")
        # The reply is filed for the person to read, and the run stops on the edit (276).
        if edited:
            return emit({**out, "problem": edited}, 1)
        # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in
        # the folder the change will commit, is said now, not first at the landing's gate.

### Call 9

Command:
    F=plugins/factory/scripts/factory.py; grep -n "mending =\|mending\b.*=\|append =\|append = \|MENDING\|LAND_TASKS =\|RESUMES =" $F | head -20
Exit: 0
Output:
    6743:LAND_TASKS = (
    6752:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")
    7357:    prompt, target, append = planned
    8027:    prompt, target, append = planned
    8029:    mending = task in ("mend", "land-mend", REASK, "land-reask")

### Call 10

Command:
    F=plugins/factory/scripts/factory.py; sed -n 7990,8040p $F; grep -n "def verdict_mend\|def builder_mend\|return .*, True$" $F | head
Exit: 0
Output:
        if (revise or recheck) and task != "spec":
            return emit({"refusals": ["--revise and --recheck are for --task spec"]}, 1)
        planned = _task(root, folder, state, task, role, decided, revise, recheck)
        if isinstance(planned, str):
            return emit({"refusals": [planned]}, 1)
        prompt, target, append = planned
        # A mend's causes are the stop it answers, read before its session changes the reply (290).
        mending = task in ("mend", "land-mend", REASK, "land-reask")
        if mending:
            causes = mend_causes(role, mend_problems(root, folder, cfg, state, task, target))
        # Under autopilot alone, the spec-writer, builder and approver are asked to name a contract
        # they'd break or relax (R20), which holds the change.
        if task in CONTRACT_TASKS and autopilot_running(root):
            prompt += "\n\n" + autopilot_part(task, policy_doc(root))
        # The file the approver judges, hashed before it reads it: the record's first line.
        judged = landing.checks_sha(folder)[:16] if task == "land-checks" else None
        if role in UI_REVIEWERS and task in ("review", "land-review", REASK, "land-reask"):
            if not ui_complete(cfg["ui"]):
                return emit({"refusals": ["the base branch's [ui] needs serve, shoot and paths"]}, 1)
    7069:def verdict_mend(folder: Path, state: dict, role: str | None) -> bool:

### Call 11

Command:
    F=plugins/factory/scripts/factory.py; sed -n 4691,4740p $F; sed -n 60,110p tests/factory_helpers.py
Exit: 0
Output:
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
        for artifact in ("spec.md", "plan.md"):
            (folder / artifact).write_text(f"# 008 — {artifact}\n\nWritten.\n", encoding="utf-8")
        return root


    def _run(capsys, fn, *args) -> tuple[int, dict]:
        code = fn(*args)
        return code, json.loads(capsys.readouterr().out)


    def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
        folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
        folder.mkdir(parents=True, exist_ok=True)
        body = "".join(f"- CHANGE: {c}\n" for c in changes)
        tail = EVIDENCE if role == "behaviour" else ""
        text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
        (folder / f"{role}.md").write_text(text, encoding="utf-8")
        if role == "behaviour":

### Call 12

Command:
    mkdir -p /tmp/337-survey && cat > /tmp/337-survey/survey.py <<'EOF'
    """337 survey: in-checkout cd moves in committed evidence records, and the call after each."""
    import importlib.util, re, subprocess, sys
    from pathlib import Path
    root = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("ev", root / "plugins/factory/scripts/evidence.py")
    ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
    def git(*a): return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True).stdout
    log = git("log", "--all", "--name-only", "--diff-filter=AM", "--format=C %H", "--", ".sdlc/work/*/build/*.evidence.md")
    newest, sha = {}, None
    for line in log.splitlines():
        if line.startswith("C "): sha = line[2:]
        elif line.strip() and line not in newest: newest[line] = sha
    print("records:", len(newest))
    pairs = 0
    for path, sha in sorted(newest.items()):
        name = path.split("/")[2]
        text = git("show", f"{sha}:{path}")
        tree = f"<path-to-clone>/.claude/worktrees/{name}"
        own = tree if tree in text else "<path-to-clone>"
        calls = ev.read_evidence_record(text)
        for i, c in enumerate(calls):
            for m in ev.CD_MOVES_RE.finditer(c["command"]):
                arg = m.group(1).strip()
                try: words = __import__("shlex").split(arg)
                except ValueError: continue
                if len(words) != 1: continue
                w = words[0].rstrip("/")
                inside = (w.startswith(own + "/") and not (own == "<path-to-clone>" and "/.claude/worktrees/" in w)) \
                    or (not w.startswith(("/", "~", "-", "$", "<")) and ".." not in w.split("/"))
                if not inside: continue
                nxt = calls[i + 1] if i + 1 < len(calls) and calls[i + 1]["run"] == c["run"] else None
                pairs += 1
                print(f"--- {path} run {c['run']} :: cd {w}")
                if nxt:
                    out = [l for l in nxt["output"].splitlines() if l.strip()]
                    print(f"    next: {nxt['command'][:150]!r} exit={nxt['exit']} out={out[-1][:150] if out else ''!r}")
                break
    print("pairs:", pairs)
    EOF
    cd <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call && python3 -I /tmp/337-survey/survey.py "$PWD" > /tmp/337-survey/out.txt 2>&1; head -3 /tmp/337-survey/out.txt; tail -1 /tmp/337-survey/out.txt; wc -l /tmp/337-survey/out.txt
Exit: 0
Output:
    records: 377
    --- .sdlc/work/246-own-files-and-readable-escalations/build/round-1.behaviour.evidence.md run 1 :: cd .sdlc/work/246-own-files-and-readable-escalations
        next: 'cd .sdlc/work/246-own-files-and-readable-escalations && sed -n 80,200p spec.md; ls build; cd ../../..; git status --short | head' exit=0 out=' M skills/ship/behaviour.md'
    pairs: 153
         308 /tmp/337-survey/out.txt

### Call 13

Command:
    cd /tmp/337-survey && grep -A1 '^---' out.txt | grep '    next:' | grep -v "next: '[^']*\bcd " | sed 's/^    next: //' | cut -c1-230 | sort | uniq | head -80; echo; grep -A1 '^---' out.txt | grep '    next:' | grep -vc "next: '[^']*\bcd "
Exit: 0
Output:
    'sed -n 960,1060p scripts/factory.py && echo ------- && sed -n 1140,1520p scripts/factory.py' exit=0 out='def cmd_start(root: Path, ident: str, purpose: str) -> int:'
    'sh /tmp/behaviour309r2.6NkxAP/extra.sh' exit=0 out='=== tickets left: 0'
    'uv run --group dev pytest -q -p no:cacheprovider tests/test_factory.py tests/test_factory_seed.py tests/test_train.py -n 4' exit=0 out='Command did not complete within its 600s timeout and was moved to the background (ID: be8es5l
    'uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_ship_stages_an_untracked_file_only_when_added tests/test_sdlc.py::test_ship_' exit=0 out='20 passed in 48.42s'
    'uv run --group dev pytest -q tests/test_autopilot.py -k every_signal 2>&1 | grep -E "^E " | head -3; grep -n "^def run_step\\|^def _failed\\|^def comman' exit=0 out='235-'
    'uv run --group dev pytest -q tests/test_factory_seed.py -n 4 2>&1 | tail -3' exit=0 out='10 passed in 2.39s'
    'uv run --group dev ruff check scripts/sdlc.py scripts/indicators.py tests/test_train.py tests/test_autopilot.py && uv run --group dev ruff format --ch' exit=0 out='4 files already formatted'
    "cd /tmp/sdlc328 && sed -i '' 's/^cfg = sdlc.load_config(home)/cfg = sdlc.load_config(home)[0]/' tools/esc.py && cd repo && uv run --quiet --with pytho" exit=1 out="['reported', 'fixed', 'retired', 'triaged', 'days_to_fix', 'open'
    "cd <path-to-clone>/.claude/worktrees/258-build-report-names-land && F=plugins/factory/skills/build/SKILL.md && grep -n 'ship\\|^## \\|land' $F | head -8" exit=0 out="563:  `/sdlc:ship` and `/sdlc:close`, the person's steps, when
    "cd <path-to-clone>/.claude/worktrees/261-build-from-a-seed && grep -n 'outside the seven\\|<<<<\\|>>>>\\|=======' AGENTS.md; ls .sdlc/work/261-build-from" exit=0 out='207:## Verification'
    "cd <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build && grep -n '^## Attempt\\|^Verdict\\|^GATE' .sdlc/work/273-direction-reaches-ru" exit=0 out=' M plugins/factory/scripts/run_state.py'
    "cd <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build && python3 - <<'EOF'\nimport re\ndef fix(path, fn):\n    s=open(path).read()\n   " exit=0 out='the commands their claims rest on, which `evidence_problems()
    "cd <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build && python3 - <<'EOF'\nimport re\npat=re.compile(r'<<<<<<< HEAD\\n(.*?)=======\\n(" exit=0 out=">>>>>>> c4709c4 (A person's direction reaches a running build
    "cd <path-to-clone>/.claude/worktrees/281-land-first-wording && git diff $(git merge-base HEAD main) -- . ':!tests' | grep '^[+-]' | head -150; uv run " exit=0 out='71 passed, 437 deselected in 0.97s'
    "mkdir -p /tmp/sdlc328/tools && cat > /tmp/sdlc328/tools/esc.py <<'EOF'\nimport importlib.util, json, sys\nfrom datetime import date\nfrom pathlib import " exit=0 out='Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-e
    "S=$(mktemp -d /tmp/behaviour309land.XXXXXX) && echo $S && sed -e 's#mkdir -p $d/runs$#mkdir -p $d; [ $n = 007-held ] \\&\\& mkdir $d/runs#' /tmp/behavio" exit=0 out='}'
    "sed -i '' 's|git diff --stat main...HEAD -- src/preview.py src/render.py|git diff --stat -- src/preview.py src/render.py src/drafts.py|' tests/fixture" exit=0 out="[This command modified 1 file you've previously read: tests/test_

    62
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call

### Call 14

Command:
    W=.sdlc/work/327-round-selector-runs-script; git show c8015fc5:$W/build/round-1.behaviour.evidence.md | sed -n 5,250p | grep -vE '^\s*$' | awk '/^### Call/{p=1} p' | grep -E '^(### Call|Command:|Exit:)|^    ' | awk '/^### Call/{n=0} {n++; if(n<=4) print}' | cut -c1-220
Exit: 0
Output:
    Command:
        grep -nE "subprocess|Popen|check_output|\-\-script|uv_run|uv_script|sys\.executable|os\.system|multiprocessing" tests/test_board_browser.py tests/test_metrics.py tests/test_modules.py tests/test_readiness.py tests/te
    Exit: 0
    ### Call 7
    Command:
        python3 -c '
        import importlib.util, pathlib, re
    ### Call 8
    Command:
        grep -nE -A3 "sys\.executable|uv_script|\"--script\"|\"uv\"|FACTORY_PY\b.*run|subprocess\.(run|Popen)\($" tests/test_autopilot.py tests/test_board.py tests/test_factory_park.py tests/test_factory_ui.py tests/test_hos
    Exit: 0
    ### Call 9
    Command:
        grep -nE -A4 "subprocess\.(run|Popen|check_output)\(" tests/test_board_browser.py tests/test_upstream.py tests/test_readiness.py tests/test_round_tests.py; grep -nE "FACTORY_SCRIPT|sdlc_path\(\)|\.__file__" tests/tes
    Exit: 0
    ### Call 10
    Command:
        uv run --quiet --group dev pytest -q tests/test_round_tests.py
    Exit: 0
    ### Call 11

### Call 15

Command:
    cd /tmp/337-survey && cat > ctx.py <<'EOF'
    import importlib.util, subprocess, sys, shlex
    from pathlib import Path
    root = Path(sys.argv[1]); spec = importlib.util.spec_from_file_location("ev", root / "plugins/factory/scripts/evidence.py")
    ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
    def git(*a): return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True).stdout
    log = git("log", "--all", "--name-only", "--diff-filter=AM", "--format=C %H", "--", ".sdlc/work/*/build/*.evidence.md")
    newest, sha = {}, None
    for line in log.splitlines():
        if line.startswith("C "): sha = line[2:]
        elif line.strip() and line not in newest: newest[line] = sha
    for path, sha in sorted(newest.items()):
        name = path.split("/")[2]; text = git("show", f"{sha}:{path}")
        tree = f"<path-to-clone>/.claude/worktrees/{name}"; own = tree if tree in text else "<path-to-clone>"
        calls = ev.read_evidence_record(text)
        for i, c in enumerate(calls):
            ins = []
            for m in ev.CD_MOVES_RE.finditer(c["command"]):
                try: w = shlex.split(m.group(1))
                except ValueError: w = ["?"]
                w = w[0].rstrip("/") if len(w) == 1 else "?"
                ins.append(w)
            if not ins: continue
            last = ins[-1]
            inside = last != own and ((last.startswith(own + "/") and not (own == "<path-to-clone>" and "/.claude/worktrees/" in last)) or (not last.startswith(("/", "~", "-", "$", "<", "?")) and ".." not in last.split("/")))
            if not inside: continue
            nxt = [d for d in calls[i+1:i+3] if d["run"] == c["run"]]
            print(f"=== {path.split('/')[2][:40]} {path.split('/')[-1]} run{c['run']} cd-exit={c['exit']} last-cd={last[-60:]}")
            out = [l for l in c['output'].splitlines() if l.strip()]
            print(f"   cd-call last out: {out[-1][:120] if out else ''!r}")
            for d in nxt:
                o = [l for l in d['output'].splitlines() if l.strip()]
                print(f"   next: {d['command'][:140]!r} exit={d['exit']} | {o[-1][:100] if o else ''!r}")
    EOF
    python3 -I ctx.py <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call > ctx.txt; grep -c '^===' ctx.txt; grep '^===' ctx.txt | awk '{print $4}' | sort | uniq -c
Exit: 0
Output:
    140
     131 run1
       5 run2
       4 run3
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call

### Call 16

Command:
    cd /tmp/337-survey && grep -B2 -A2 -E "next: '(cat spec|sed -n (120|1215|383|60,125|960|1955|486|1670|130,175)|for f in rev|git diff HEAD -- \.\./|find \. -name costs)" ctx.txt | cut -c1-260
Exit: 0
Output:
    --
    === 319-designing-card-spec-step round-1.evidence.md run1 cd-exit=0 last-cd=es/319-designing-card-spec-step/tests/fixtures/board/changes
       cd-call last out: 'One function.'
       next: 'find . -name costs.jsonl | head -2 | xargs head -2; cat 001-draft-labels/intent.md | sed -n 1,12p' exit=0 | '---'
       next: "mkdir -p 015-draft-filters/runs 016-draft-folders/runs && cat > 015-draft-filters/intent.md <<'EOF'\n---\nid: 015\nslug: draft-filters\ntier: 2\n" exit=0 | 'spec-writer.sessions'
    === 320-ugrep-o-ext round-1.behaviour.evidence.md run1 cd-exit=0 last-cd=.sdlc/work/320-ugrep-o-ext
    --
    === 321-fast-round-gate round-2.evidence.md run1 cd-exit=0 last-cd=plugins/factory/agents
       cd-call last out: "26:The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`"
       next: 'for f in reviewer-code.md arbiter.md reviewer-behaviour.md; do echo "== $f"; n=$(grep -n "\\[commands\\] check" $f | cut -d: -f1); sed -n "${n' exit=0 | '../../../tests/test_feature_map.py:197:    "agents/*.md",'
       next: 'cd <path-to-clone>/.claude/worktrees/321-fast-round-gate && python3 - <<\'EOF\'\nimport glob\na = "The repo\'s gate, the base branch\'s `[commands' exit=0 | "plugins/factory/agents/builder.md:60:The script's gate runs the whole su
    === 325-cases-from-base-tree round-1.behaviour.evidence.md run1 cd-exit=0 last-cd=.claude/worktrees/001-reopen-drafts
    --
    === 326-landing-step-memo round-1.behaviour.evidence.md run1 cd-exit=0 last-cd=.sdlc/work/326-landing-step-memo
       cd-call last out: '?? ./'
       next: 'git diff HEAD -- ../../../plugins ../../../tests; git diff main...HEAD --stat; ls checks.md decisions.md 2>&1' exit=1 | ' # -----------------------------------------------------'
       next: 'git diff HEAD -- ../../../plugins/factory/scripts/landing.py; cat notes.md' exit=0 | 'write.'
    === 327-round-selector-runs-script round-1.behaviour.evidence.md run1 cd-exit=1 last-cd=lector-runs-script/.sdlc/work/327-round-selector-runs-script
       cd-call last out: 'ls: spec.md: No such file or directory'
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call

### Call 17

Command:
    cd /tmp/337-survey && grep '^===' ctx.txt | grep -oE 'cd-exit=[^ ]+' | sort | uniq -c; grep -A3 -E '^=== .*cd-exit=(1|2|[3-9]|None|-)' ctx.txt | cut -c1-240
Exit: 0
Output:
       next: 'uv run --group dev pytest tests/test_train.py -q -n auto -k "memo or git or step"' exit=0 | '31 passed in 50.81s'
    --
    === 327-round-selector-runs-script round-1.behaviour.evidence.md run1 cd-exit=1 last-cd=lector-runs-script/.sdlc/work/327-round-selector-runs-script
       cd-call last out: 'ls: spec.md: No such file or directory'
       next: 'git diff' exit=0 | '     _write(repo, "docs/guide.md", "# Guide, again\\n")'
       next: 'cat tests/uv_run.py; grep -n "uv_run\\|uv_script\\|subprocess\\.\\(run\\|Popen\\|check_output\\|check_call\\|call\\)\\|FACTORY_PY =\\|SCRIPT =" tests/[' exit=0 | 'tests/train_driver.py:268:    subprocess.run(entry["run"], cwd=cwd,
    === 327-round-selector-runs-script round-1.behaviour.evidence.md run2 cd-exit=1 last-cd=lector-runs-script/.sdlc/work/327-round-selector-runs-script
       cd-call last out: 'ls: spec.md: No such file or directory'
       next: 'python3 -c \'\nimport importlib.util, pathlib, re\ns=importlib.util.spec_from_file_location("r", ".sdlc/round-tests.py"); r=importlib.util.modu' exit=0 | "unpicked but mention an interpreter: ['test_autopilot.py', 'test_board.py',
       next: 'ls tests/*.py | grep -v /test_; grep -nE "subprocess\\.|Popen|sys\\.executable|uv_script|\\"--script\\"|FACTORY_PY|SDLC_PY|\\bSCRIPT\\b" tests/fac' exit=0 | 'tests/test_upstream.py:100:        return subprocess.CompletedProcess(["
    === 327-round-selector-runs-script round-1.behaviour.evidence.md run3 cd-exit=1 last-cd=lector-runs-script/.sdlc/work/327-round-selector-runs-script
       cd-call last out: 'ls: spec.md: No such file or directory'
       next: 'python3 -c \'\nimport importlib.util, pathlib, re\ns=importlib.util.spec_from_file_location("r", ".sdlc/round-tests.py"); r=importlib.util.modu' exit=0 | "unpicked but mention an interpreter: ['test_autopilot.py', 'test_board.py',
       next: 'grep -n "str(factory.FACTORY_SCRIPT)" tests/test_autopilot.py' exit=0 | '2144:        [factory.sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", *args],'
    --
    === 328-escapes-read-against-reviews round-1.evidence.md run1 cd-exit=1 last-cd=repo
       cd-call last out: "['reported', 'fixed', 'retired', 'triaged', 'days_to_fix', 'open', 'escapes', 'unattributed', 'rate', 'important', 'impo"
       next: 'cd /tmp/sdlc328 && python3 -c "\nimport json;d=json.load(open(\'esc.json\'));b=d[\'bugs\']\ne=b[\'escapes\'];print(len(e), b[\'unattributed\'], b[\'rat' exit=0 | 'Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escape
       next: 'cd /tmp/sdlc328 && python3 -c "\nimport json;d=json.load(open(\'esc.json\'));b=d[\'bugs\']\nfor r in b[\'escapes\']:\n  print(\'##\',r[\'change\'],r[\'tie' exit=0 | 'Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-esc
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call

### Call 18

Command:
    cd /tmp/337-survey && awk '/^===/{h=$0; z=($0 ~ /cd-exit=0/); n=0; next} z && /next:/ && n==0 {n=1; if ($0 !~ /next: .[^ ]*cd / && $0 ~ /(tests\/|\.sdlc\/|plugins\/|scripts\/|docs\/)/) {print h; print}}' ctx.txt | cut -c1-260
Exit: 0
Output:
       next: 'S=<tmp>/tmp.8ebNPzuQF0; F="$PWD/plugins/factory/scripts/factory.py"; cd $S/host/.claude/worktrees/002-reopen-drafts && uv run --quiet --scri' exit=0 | 'Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-contin
    === 305-evidence-leftovers round-2.evidence.md run1 cd-exit=0 last-cd=
       next: 'grep -l "_placeholders\\|placeholders(\\|<path-to-clone>" tests/*.py | tr \'\\n\' \' \'' exit=0 | 'tests/test_evidence_record.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_land.py '
    === 309-gate-slot-queue round-1.behaviour.evidence.md run1 cd-exit=0 last-cd=worktrees/309-gate-slot-queue/.sdlc/work/309-gate-slot-queue
       next: 'git diff -- plugins/factory/scripts/factory.py scripts/sdlc.py scripts/factory_records.py scripts/board.py scripts/board.html' exit=0 | '</persisted-output>'
    === 315-encoding-on-windows land-3.behaviour.evidence.md run1 cd-exit=0 last-cd=s/315-encoding-on-windows/.sdlc/work/315-encoding-on-windows
       next: 'sed -n 486,530p scripts/factory_records.py; sed -n 5215,5265p tests/test_land.py; grep -n "_land_round\\|def _verdict" -A3 tests/test_land.py' exit=0 | '1865:            return path.read_text(encoding="utf-8")'
    === 321-fast-round-gate round-2.evidence.md run1 cd-exit=0 last-cd=plugins/factory/agents
       next: 'for f in reviewer-code.md arbiter.md reviewer-behaviour.md; do echo "== $f"; n=$(grep -n "\\[commands\\] check" $f | cut -d: -f1); sed -n "${n' exit=0 | '../../../tests/test_feature_map.py:197:    "agents/*.md",'
    === 325-cases-from-base-tree round-2.behaviour.evidence.md run1 cd-exit=0 last-cd=.claude/worktrees/001-reopen-drafts
       next: 'S=<tmp>/tmp.EMglOCsAfV; P="$PWD/scripts/sdlc.py"; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --' exit=0 | 'Shell cwd was reset to <path-to-clone>/.claude/worktrees/325-cases-from-base-t
    === 332-host-commands-without-plugin-env round-2.behaviour.evidence.md run1 cd-exit=0 last-cd=t-plugin-env/.sdlc/work/332-host-commands-without-plugin-env
       next: 'git diff docs/REFERENCE.md tests/test_hand_gate.py scripts/sdlc.py plugins/factory/scripts/factory.py scripts/closing.py scripts/retro.py sc' exit=0 | '     run `check`, and the hand gate\'s record has no `Scope:` line."""'
    === 333-git-hooks-without-plugin-env round-2.behaviour.evidence.md run1 cd-exit=0 last-cd=thout-plugin-env/.sdlc/work/333-git-hooks-without-plugin-env
       next: 'cat .sdlc/work/333-git-hooks-without-plugin-env/reviews/round-1/behaviour.md .sdlc/work/333-git-hooks-without-plugin-env/reviews/round-1/ver' exit=0 | ' 13 files changed, 345 insertions(+), 46 deletions(-)'
    === 335-change-folder-paths-ignored land-1.behaviour.evidence.md run1 cd-exit=0 last-cd=.sdlc/work/335-change-folder-paths-ignored
       next: 'git diff 3fde96c967ea8577f52d317d2beae5637c69b232...HEAD -- scripts skills docs' exit=0 | " If `.sdlc/work/` doesn't exist or `status` reports nothing open, say so plainly, skip Step 2, and p"
    === 335-change-folder-paths-ignored round-1.evidence.md run1 cd-exit=0 last-cd=ci335
       next: 'grep -n \'"ship"\' plugins/factory/scripts/landing.py | head; grep -n "def _sdlc" -A25 plugins/factory/scripts/factory.py | head -40' exit=0 | '8443-    return done.returncode, data if isinstance(data, dict) else None, done.stdout
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call

### Call 19

Command:
    cat > /tmp/337-survey/show.py <<'EOF'
    import importlib.util, subprocess, sys
    from pathlib import Path
    root = Path(sys.argv[1]); spec = importlib.util.spec_from_file_location("ev", root / "plugins/factory/scripts/evidence.py")
    ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
    def git(*a): return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True).stdout
    path, run, needle = sys.argv[2], int(sys.argv[3]), sys.argv[4]
    sha = git("log", "--all", "-1", "--diff-filter=AM", "--format=%H", "--", path).strip()
    calls = [c for c in ev.read_evidence_record(git("show", f"{sha}:{path}")) if c["run"] == run]
    for i, c in enumerate(calls):
        if needle in c["command"]:
            for d in calls[i:i+3]:
                print(f"### exit={d['exit']}\n{d['command'][:600]}\n--- out tail:\n" + "\n".join(d['output'].splitlines()[-4:])[:500] + "\n")
            break
    EOF
    for x in "309-gate-slot-queue/build/round-1.behaviour.evidence.md 1 .sdlc/work/309-gate-slot-queue" "332-host-commands-without-plugin-env/build/round-2.behaviour.evidence.md 1 .sdlc/work/<332>" "333-git-hooks-without-plugin-env/build/round-2.behaviour.evidence.md 1 .sdlc/work/<333>"; do set -- $x; echo "######## $1"; python3 -I /tmp/337-survey/show.py "$PWD" ".sdlc/work/$1" $2 "$3"; done 2>&1 | cut -c1-300
Exit: 0
Output:
    ######## 309-gate-slot-queue/build/round-1.behaviour.evidence.md 1 .sdlc/work/309-gate-slot-queue
    Traceback (most recent call last):
      File "/tmp/337-survey/show.py", line 6, in <module>
        path, run, needle = sys.argv[2], int(sys.argv[3]), sys.argv[4]
                                         ~~~^^^^^^^^^^^^^
    ValueError: invalid literal for int() with base 10: ''
    ######## 332-host-commands-without-plugin-env/build/round-2.behaviour.evidence.md 1 .sdlc/work/<332>
    Traceback (most recent call last):
      File "/tmp/337-survey/show.py", line 6, in <module>
        path, run, needle = sys.argv[2], int(sys.argv[3]), sys.argv[4]
                                         ~~~^^^^^^^^^^^^^
    ValueError: invalid literal for int() with base 10: ''
    ######## 333-git-hooks-without-plugin-env/build/round-2.behaviour.evidence.md 1 .sdlc/work/<333>
    Traceback (most recent call last):
      File "/tmp/337-survey/show.py", line 6, in <module>
        path, run, needle = sys.argv[2], int(sys.argv[3]), sys.argv[4]
                                         ~~~^^^^^^^^^^^^^
    ValueError: invalid literal for int() with base 10: ''

### Call 20

Command:
    S=/tmp/337-survey/show.py; W=.sdlc/work; python3 -I $S "$PWD" $W/309-gate-slot-queue/build/round-1.behaviour.evidence.md 1 "$W/309-gate-slot-queue &&" | cut -c1-300; echo "########"; python3 -I $S "$PWD" $W/332-host-commands-without-plugin-env/build/round-2.behaviour.evidence.md 1 "$W/332-host-commands-without-plugin-env &&" | cut -c1-300; echo "#######"; python3 -I $S "$PWD" $W/333-git-hooks-without-plugin-env/build/round-2.behaviour.evidence.md 1 "$W/333-git-hooks-without-plugin-env &&" | cut -c1-300
Exit: 0
Output:
    $ git diff --stat
    $ uv run --group dev ruff check .
    $ uv run --group dev ruff format --check .
    $ uv run --group dev pytest -q tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_modules.py::test_every_git_call_gets_git_env tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_nothing_local.p

    ### exit=0
    cat .sdlc/work/333-git-hooks-without-plugin-env/reviews/round-1/behaviour.md .sdlc/work/333-git-hooks-without-plugin-env/reviews/round-1/verified.md; ls .sdlc/work/333-git-hooks-without-plugin-env/checks.md .sdlc/work/333-git-hooks-without-
    --- out tail:
     tests/test_land.py                   |  35 ++++++++
     tests/test_modules.py                | 156 ++++++++++++++++++++++++++++++++++-
     tests/test_windows.py                |  27 ++++++
     13 files changed, 345 insertions(+), 46 deletions(-)

    ### exit=0
    git diff -- tests/test_modules.py docs/REFERENCE.md
    --- out tail:
    +
     def test_one_env_builder() -> None:
         """293 R8: `child_env()` is the one builder of a host command's or agent's environment:
         `factory.py` defines it, and neither it nor a bound module defines `share_env` or

### Call 21

Command:
    cat > /tmp/337-survey/when.py <<'EOF'
    import subprocess, sys, json, re
    root = sys.argv[1]
    def git(*a): return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout
    for arg in sys.argv[2:]:
        path, run, verdict = arg.split("|")
        sha = git("log", "--all", "-1", "--diff-filter=AM", "--format=%H", "--", path).strip()
        text = git("show", f"{sha}:{path}")
        sessions = re.findall(r"^Session: (\S+)", text, re.M)
        sess = sessions[int(run) - 1]
        folder = path.rsplit("/build/", 1)[0]
        costs = git("show", f"{sha}:{folder}/runs/costs.jsonl")
        start = next((json.loads(l).get("started") for l in costs.splitlines() if sess in l), None)
        ver = next((json.loads(l).get("version") or json.loads(l).get("claude_version") for l in costs.splitlines() if sess in l), None)
        print(start, verdict, path.split("/")[2][:34], path.split("/")[-1], "run", run, ver)
    EOF
    W=.sdlc/work; python3 -I /tmp/337-survey/when.py "$PWD" \
     "$W/250-person-steps-at-landing/build/round-1.evidence.md|1|CARRIED" \
     "$W/271-light-last-round-doc-rework/build/round-1.evidence.md|1|CARRIED" \
     "$W/273-direction-reaches-running-build/build/round-1.evidence.md|1|CARRIED" \
     "$W/274-decision-records-version/build/round-1.evidence.md|1|CARRIED" \
     "$W/293-park-module-and-child-env/build/round-1.evidence.md|1|CARRIED" \
     "$W/301-missing-verdict-mends/build/round-1.evidence.md|1|CARRIED" \
     "$W/308-ready-wait-cleared/build/round-3.evidence.md|1|CARRIED" \
     "$W/319-designing-card-spec-step/build/round-1.evidence.md|1|CARRIED" \
     "$W/321-fast-round-gate/build/round-2.evidence.md|1|CARRIED" \
     "$W/326-landing-step-memo/build/round-1.behaviour.evidence.md|1|CARRIED" \
     "$W/315-encoding-on-windows/build/land-3.behaviour.evidence.md|1|STAYED" \
     "$W/332-host-commands-without-plugin-env/build/round-2.behaviour.evidence.md|1|STAYED" \
     "$W/333-git-hooks-without-plugin-env/build/round-2.behaviour.evidence.md|1|STAYED" \
     "$W/335-change-folder-paths-ignored/build/land-1.behaviour.evidence.md|1|STAYED" | sort; git show HEAD~3:.sdlc/work/335-change-folder-paths-ignored/runs/costs.jsonl 2>/dev/null | head -1 | cut -c1-400
Exit: 0
Output:
    2026-12-04T07:46:47Z CARRIED 250-person-steps-at-landing round-1.evidence.md run 1 None
    2026-12-04T11:12:46Z CARRIED 271-light-last-round-doc-rework round-1.evidence.md run 1 None
    2026-12-04T11:15:48Z CARRIED 274-decision-records-version round-1.evidence.md run 1 None
    2026-12-04T11:16:35Z CARRIED 273-direction-reaches-running-buil round-1.evidence.md run 1 None
    2026-12-07T08:11:12Z CARRIED 293-park-module-and-child-env round-1.evidence.md run 1 None
    2026-12-07T12:11:29Z CARRIED 301-missing-verdict-mends round-1.evidence.md run 1 None
    2026-12-07T21:13:02Z CARRIED 308-ready-wait-cleared round-3.evidence.md run 1 None
    2026-12-08T01:05:31Z CARRIED 319-designing-card-spec-step round-1.evidence.md run 1 None
    2026-12-08T05:00:08Z CARRIED 321-fast-round-gate round-2.evidence.md run 1 None
    2026-12-08T08:25:16Z STAYED 315-encoding-on-windows land-3.behaviour.evidence.md run 1 None
    2026-12-08T09:26:44Z CARRIED 326-landing-step-memo round-1.behaviour.evidence.md run 1 None
    2026-12-11T01:41:46Z STAYED 332-host-commands-without-plugin-e round-2.behaviour.evidence.md run 1 None
    2026-12-11T04:19:46Z STAYED 333-git-hooks-without-plugin-env round-2.behaviour.evidence.md run 1 None
    2026-12-11T08:01:15Z STAYED 335-change-folder-paths-ignored land-1.behaviour.evidence.md run 1 None

### Call 22

Command:
    S=/tmp/337-survey/show.py; W=.sdlc/work; python3 -I $S "$PWD" $W/315-encoding-on-windows/build/land-3.behaviour.evidence.md 1 "cat build/land-3.md" | cut -c1-400; echo "########"; python3 -I $S "$PWD" $W/326-landing-step-memo/build/round-1.behaviour.evidence.md 1 "$W/326-landing-step-memo" | cut -c1-400
Exit: 0
Output:
     M ../../../plugins/factory/scripts/factory.py
     M ../../../plugins/factory/scripts/landing.py
     M ../../../tests/test_train.py
    ?? ./

    ### exit=1
    git diff HEAD -- ../../../plugins ../../../tests; git diff main...HEAD --stat; ls checks.md decisions.md 2>&1
    --- out tail:
    +    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    +
    +
     # -----------------------------------------------------

    ### exit=0
    git diff HEAD -- ../../../plugins/factory/scripts/landing.py; cat notes.md
    --- out tail:

    `_relanded_by_person()`'s and `_say_fixed()`'s `commit --amend` go through `_git_run()` too: R2
    holds every direct git call in `landing.py` to it, though the nit named only the four kinds of
    write.

### Call 23

Command:
    cd /tmp/337-survey && awk '/^===/{h=$0; z=($0 ~ /cd-exit=0/ && $0 ~ /behaviour/); n=0; next} z && /next:/ && n==0 {n=1; print h; print}' ctx.txt | cut -c1-250
Exit: 0
Output:
       next: 'git -C <path-to-clone>/.claude/worktrees/320-ugrep-o-ext diff' exit=0 | ' ]'
    === 325-cases-from-base-tree round-1.behaviour.evidence.md run1 cd-exit=0 last-cd=.claude/worktrees/001-reopen-drafts
       next: 'S=<tmp>/tmp.RJ3ZtEziTQ; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script <path-to-clone>/.cl' exit=0 | 'Shell cwd was reset to <path-to-clone>/.claude/worktrees/325-cases-from-base-t
    === 325-cases-from-base-tree round-2.behaviour.evidence.md run1 cd-exit=0 last-cd=.claude/worktrees/001-reopen-drafts
       next: 'S=<tmp>/tmp.EMglOCsAfV; P="$PWD/scripts/sdlc.py"; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --' exit=0 | 'Shell cwd was reset to <path-to-clone>/.claude/worktrees/325-cases-from-base-t
    === 326-landing-step-memo round-1.behaviour.evidence.md run1 cd-exit=0 last-cd=.sdlc/work/326-landing-step-memo
       next: 'git diff HEAD -- ../../../plugins ../../../tests; git diff main...HEAD --stat; ls checks.md decisions.md 2>&1' exit=1 | ' # -----------------------------------------------------'
    === 328-escapes-read-against-reviews round-1.behaviour.evidence.md run1 cd-exit=0 last-cd=.sdlc/work/328-escapes-read-against-reviews
       next: 'git diff main' exit=0 | ' ## Pass 2 — Contract'
    === 332-host-commands-without-plugin-env round-1.behaviour.evidence.md run1 cd-exit=0 last-cd=.sdlc/work/332-host-commands-without-plugin-env
       next: 'cd <path-to-clone>/.claude/worktrees/332-host-commands-without-plugin-env && git diff' exit=0 | '</persisted-output>'
    === 332-host-commands-without-plugin-env round-1.behaviour.evidence.md run1 cd-exit=0 last-cd=.claude/worktrees/001-check-python
       next: 'S="${TMPDIR:-/tmp}/behaviour-332" && sh "$S/e2e.sh" "$PWD" "$(mktemp -d "$S/after.XXXXXX")"' exit=0 | 'identical'
    === 332-host-commands-without-plugin-env round-2.behaviour.evidence.md run1 cd-exit=0 last-cd=t-plugin-env/.sdlc/work/332-host-commands-without-plugin-env
       next: 'git diff docs/REFERENCE.md tests/test_hand_gate.py scripts/sdlc.py plugins/factory/scripts/factory.py scripts/closing.py scripts/retro.py sc' exit=0 | '     run `check`, and the hand gate\'s record has no `Scope:` line."""'
    === 333-git-hooks-without-plugin-env round-2.behaviour.evidence.md run1 cd-exit=0 last-cd=thout-plugin-env/.sdlc/work/333-git-hooks-without-plugin-env
       next: 'cat .sdlc/work/333-git-hooks-without-plugin-env/reviews/round-1/behaviour.md .sdlc/work/333-git-hooks-without-plugin-env/reviews/round-1/ver' exit=0 | ' 13 files changed, 345 insertions(+), 46 deletions(-)'
    === 335-change-folder-paths-ignored land-1.behaviour.evidence.md run1 cd-exit=0 last-cd=.sdlc/work/335-change-folder-paths-ignored
       next: 'git diff 3fde96c967ea8577f52d317d2beae5637c69b232...HEAD -- scripts skills docs' exit=0 | " If `.sdlc/work/` doesn't exist or `status` reports nothing open, say so plainly, skip Step 2, and p"
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call

### Call 24

Command:
    git log --format='%h %ad %s' --date=iso-strict --grep='^Retrospective ' -3; git show 6fb91754 --stat | head; ls .sdlc/retros/ | tail -3
Exit: 0
Output:
    6fb91754 2026-12-11T19:08:21+08:00 Retrospective 2026-12-11
    53830318 2026-12-07T09:29:26+08:00 Retrospective 2026-12-07
    c4e14aa9 2026-11-22T16:30:06+08:00 Retrospective 2026-11-22
    commit 6fb91754c2cff9861e3ebf73ec130dc7b2b69fb1
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Fri Dec 11 19:08:21 2026 +0800

        Retrospective 2026-12-11

     .sdlc/DIRECTION.md         | 185 ++++++-------
     .sdlc/retros/2026-12-11.md | 667 +++++++++++++++++++++++++++++++++++++++++++++
     .sdlc/work/inbox.md        | 107 ++++++++
     3 files changed, 861 insertions(+), 98 deletions(-)
    2026-11-22.md
    2026-12-07.md
    2026-12-11.md

### Call 25

Command:
    grep -n -i "never-run\|never.ran\|spurious\|M31" .sdlc/retros/2026-12-11.md | head -30
Exit: 0
Output:
    83:### Autonomy: Two figures point the same way: agents' default calls held two times in three, and the escape rate fell to 0.02. The stops that added nothing were the spurious evidence stops, 1.23 per factory change, most of them "never-ru
    87:- Evidence: What changed underneath: Claude Code went from a mix of 2.1.323–2.1.332 to 2.1.332 only (46 of 46 changes). The plugin went from 1.12.0 (n 51) to 1.13.0, 1.14.0 and 1.14.1 (42, 2 and 2 of 46). Models were unchanged. Spurious
    88:- Recommendation: Find out why the behaviour and builder replies' evidence is read as "never-run" (41 of 54 stops). The likely cause is replies citing commands that don't appear in the session's own stream; fix that, or how evidence is c
    495:- Spurious stops: build 48, landing 6, in 29 of 44 changes (1.23 per change); by cause, a mend with two counted under each: never-run 41, part-run 11, no-exit 2, red-run 2, verdict-lines 2, read-cited 1, unknown 1; by role: behaviour 27

### Call 26

Command:
    for c in $(git log 53830318..6fb91754 --first-parent --format=%H --grep='^Close '); do n=$(git log -1 --format=%s $c | sed 's/^Close //'); git show "$c^1:.sdlc/work/$n/runs/mend-causes" 2>/dev/null | grep never-run | sed "s|^|$n |"; done | tee /tmp/337-survey/stops.txt | wc -l; cat /tmp/337-survey/stops.txt
Exit: 0
Output:
    307-retro-figure-gaps builder 2 never-run
    307-retro-figure-gaps builder 4 never-run
    305-evidence-leftovers builder 2 never-run
    305-evidence-leftovers behaviour 2 never-run
    305-evidence-leftovers behaviour 3 never-run
    304-docs-followups builder 1 never-run,part-run
    298-landing-hardening behaviour 1 never-run
    298-landing-hardening behaviour land-1 never-run
    306-status-seed-groups behaviour land-1 never-run
    301-missing-verdict-mends behaviour land-1 never-run
    301-missing-verdict-mends behaviour land-1 reask never-run
    300-evidence-path-placeholder behaviour 2 never-run
    294-open-a-waiting-seed-held builder 2 never-run
    294-open-a-waiting-seed-held behaviour 2 never-run
    296-factory-test-gaps behaviour 1 never-run
    296-factory-test-gaps behaviour land-1 never-run
    295-docs-and-style-paydown behaviour 1 never-run
    295-docs-and-style-paydown builder 2 never-run
    295-docs-and-style-paydown behaviour 2 never-run
    293-park-module-and-child-env behaviour 1 never-run

### Call 27

Command:
    grep -n "MEND_CAUSE_NAMES\|EVIDENCE_NAMES" -r scripts tests plugins | grep -v "^Binary"; grep -n "def test_each_mend_cause_comes_from_its_own_stop" -B5 -A40 tests/*.py | head -90
Exit: 0
Output:
    tests/test_factory_agent.py-1914-        "denied): run it again in a response of its own, with no other call beside it"
    tests/test_factory_agent.py-1915-    )
    tests/test_factory_agent.py-1916-    assert factory.mend_causes("builder", [refused]) == ["refused"], "322 R7"
    tests/test_factory_agent.py-1917-
    tests/test_factory_agent.py-1918-
    tests/test_factory_agent.py-1919-@pytest.mark.portable
    tests/test_factory_agent.py-1920-def test_a_mend_records_its_cause_beside_its_line(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_agent.py-1921-    """290 R1, R2: a mend and a reask each append their `runs/mended` line and, just before it,
    tests/test_factory_agent.py-1922-    that line with the stop's causes to `runs/mend-causes`; `runs/mended` holds no cause, and a
    tests/test_factory_agent.py-1923-    failed session writes neither."""
    tests/test_factory_agent.py-1924-    root = _change(tmp_path)
    tests/test_factory_agent.py-1925-    folder = root / ".sdlc" / "work" / NAME
    tests/test_factory_agent.py-1926-    _report(root, 1, "Built it. The gate passed.\n")
    tests/test_factory_agent.py-1927-    (folder / "runs").mkdir()
    tests/test_factory_agent.py-1928-    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    tests/test_factory_agent.py-1929-    causes, mended = folder / factory.MEND_CAUSES, folder / factory.MENDED
    tests/test_factory_agent.py-1930-    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    tests/test_factory_agent.py-1931-    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    tests/test_factory_agent.py-1932-    assert code == 1 and not causes.exists() and not mended.exists(), out
    tests/test_factory_agent.py-1933-    # The mended reply cites a command its session never ran: the reask's cause, not the mend's.

### Call 28

Command:
    sed -n 1820,1890p tests/test_factory_agent.py; sed -n 1933,1960p tests/test_factory_agent.py; sed -n 205,240p tests/test_modules.py; sed -n 55,70p scripts/factory_records.py
Exit: 0
Output:
        "cmd_ready", "ready",
    }  # fmt: skip

    # 171 R7: `verdicts` and the records it writes, which the board's copies follow, stay.
    # requirement's.
    REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    # The mends `agent` filed: `<role> <round>` for a build's, `<role> land-<n>` for a landing's.
    MENDED = Path("runs") / "mended"
    # Each mend's cause (290): its `MENDED` line, a space, then its causes `,`-joined.
    MEND_CAUSES = Path("runs") / "mend-causes"
    MEND_CAUSE_NAMES = (
        "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
        "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers",
        "refused", "other",
    )  # fmt: skip
    BUILDER_SESSIONS = Path("runs") / "builder.sessions"
    SESSIONS = ".sessions"
    # A Tier 2's spec-writer: its sessions, one id a line, each added as it starts, and the draft it
    # returns, which waits there for the person's yes (`factory.py`'s `agent --task spec`).
    SPEC_SESSIONS = Path("runs") / "spec-writer.sessions"

### Call 29

Command:
    sed -n 186,300p tests/test_evidence_record.py
Exit: 0
Output:
        for want, have in zip(calls[:3] + calls[:1], got[:3] + got[4:], strict=True):
            assert (have["command"], have["exit"], have["output"]) == (
                want["command"], want["exit"], want["output"]
            )  # fmt: skip
        assert got[2]["why"] == "it ran in the background"
        tail = got[3]["output"].splitlines()
        assert len(tail) == factory.evidence.EVIDENCE_TAIL == 20
        assert tail[0] == "line 11" and tail[-1] == "x" * factory.evidence.EVIDENCE_WIDTH == "x" * 240


    # Secret shapes, each built from parts so this file holds none of them whole.
    SECRETS = <redacted>
        "github": "gh" + "p_" + "A1b2C3d4" * 5,
        "github_pat": "github" + "_pat_" + "11ABCDEFG0" * 3,
        "anthropic": "sk-" + "ant-" + "api03-" + "Zz9" * 10,
        "openai": "sk-" + "proj" + "Qw3r" * 8,
        "aws": "AK" + "IA" + "ABCDEFGHIJ234567",
        "slack": "xo" + "xb-" + "1234567890-abcdefghij",
        "bearer": "eyJ" + "hbGciOi" * 4,
        "env": "s3cr3t-" + "value-42",

### Call 30

Command:
    grep -n "def _task" plugins/factory/scripts/factory.py; grep -n "return .*, \(True\|False\)$\|, append\b" plugins/factory/scripts/factory.py | sed -n 1,40p
Exit: 0
Output:
    7424:        return prompt, folder / "build" / f"round-{rnd}.md", False
    7426:        return head + prompt_part("build", "first"), folder / "build" / "round-1.md", False
    7489:        return prompt, reviews_dir / f"{role}.md", False
    7527:        return prompt, folder / "build" / f"round-{rnd + 1}.md", False
    7559:        return prompt, folder / "decision.md", False
    7605:            return told, folder / "decision.md", False
    7607:            return prompt_part("mend", "reason"), folder / "decision.md", False
    7624:        return verdict_told(reply), reply, False
    7627:        return evidence_mend(state["problems"], where), folder / where, False
    7656:        return f"{head}{own} {told}", folder / where, False
    7665:        return f"{own[0]}\n\n{mend[0]}", mend[1], False
    7669:    return f"{head}{prompt_part('review', 'main', round=reviewed)} {told}", reply, False
    7817:        return head + main, land_checks_path(folder, n), False
    7835:            return told, where / VERIFIED, False
    7837:            return verdict_told(where / f"{role}.md"), where / f"{role}.md", False
    7842:        return planned[0] + " " + told, planned[1], False
    7862:        return f"{own[0]} {told}", own[1], False
    8027:    prompt, target, append = planned
    10285:                return None, False
    10288:            return f"the dev server didn't answer on {port} in {timeout}s", False

### Call 31

Command:
    grep -n "^def _report\|^def _verdicts\|^def _cited\|^EVIDENCE\b\|^EVIDENCE =" -A12 tests/test_factory_agent.py | head -60; sed -n 1,40p tests/test_factory_agent.py | grep -n import
Exit: 0
Output:
    1817-    reply.parent.mkdir(parents=True, exist_ok=True)
    1818-    text = "VERDICT: PASS\n\nIt ran.\n" if rel.startswith("reviews/") else "Built it.\n"
    1819-    reply.write_text(f"{text}\n## Evidence\n\n$ {cited}\n", encoding="utf-8", newline="\n")
    1820-    factory.evidence.write_evidence_record(
    1821-        folder.parents[2], folder, reply, "s-test", "build", calls
    1822-    )
    1823-    return reply
    1824-
    1825-
    1826-def _call(command: str, exit: int | None = 0) -> dict:
    8:from __future__ import annotations
    10:import json
    11:import os
    12:import re
    13:import subprocess
    14:import sys
    15:from datetime import datetime
    16:from pathlib import Path
    18:import pytest
    19:from factory_helpers import (

### Call 32

Command:
    sed -n 19,40p tests/test_factory_agent.py; grep -n "def _report\|def _verdicts" -A10 tests/factory_helpers.py
Exit: 0
Output:
    198-
    199-# ---------------------------------------------------------------- the stop record (085)
    200-
    201-
    202-def _record(root, capsys, head: str) -> tuple[int, dict]:
    203-    return _run(capsys, factory.cmd_verdicts, root, "008", head, True)
    204-
    205-
    --
    221:def _report(root: Path, n: int, text: str) -> None:
    222-    """A builder report written as-is, evidence or not."""
    223-    folder = root / ".sdlc" / "work" / NAME / "build"
    224-    folder.mkdir(parents=True, exist_ok=True)
    225-    (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
    226-
    227-
    228-# ---------------------------------------------------------------- the supervisor
    229-
    230-
    231-def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:

### Call 33

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_a_mending_session_records_what_it_replaced tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read
Exit: 1
Output:
        @pytest.mark.portable
        def test_a_replaced_line_changes_no_call_read() -> None:
            """337 R6: a run's `Replaced:` header line leaves `read_evidence_record()`'s calls as they
            are, and `record_runs()` reads each run's session, task and digest, a run with no call
            included; the digest is of the distinct citations as `_command_key()` reads them, in any
            order."""
            calls = [_call("./check.sh", 0, "12 passed"), _call("git diff", 1, "x")]
            plain = factory.evidence.evidence_run_text(1, "s-1", "review", calls)
            plain += factory.evidence.evidence_run_text(2, "s-2", "reask", [])
            marked = factory.evidence.evidence_run_text(1, "s-1", "review", calls)
    >       marked += factory.evidence.evidence_run_text(2, "s-2", "reask", [], replaced="0123456789abcdef")
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: evidence_run_text() got an unexpected keyword argument 'replaced'

    tests/test_evidence_record.py:301: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_a_mending_session_records_what_it_replaced
    FAILED tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read
    2 failed in 1.12s

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)
    rep("import contextlib\nimport json\n", "import contextlib\nimport hashlib\nimport json\n")
    rep('''def _record_evidence(
        root: Path, folder: Path, target: Path, session: str, task: str, calls: list[dict] | None
    ) -> dict:
        """`write_evidence_record()` for one agent run, as `agent` reports it: the record's path, or
        why there is none, never raising. Either way `UNRECORDED` is told (`_note_unrecorded()`)."""
        problem = "the session gave no stream to read its calls from"
        if calls is not None:
            try:
                path = write_evidence_record(root, folder, target, session, task, calls)''',
    '''def _record_evidence(
        root: Path,
        folder: Path,
        target: Path,
        session: str,
        task: str,
        calls: list[dict] | None,
        replaced: str | None = None,
    ) -> dict:
        """`write_evidence_record()` for one agent run, as `agent` reports it: the record's path, or
        why there is none, never raising. Either way `UNRECORDED` is told (`_note_unrecorded()`).
        `replaced` is the digest of the reply this run wrote over (`citations_digest()`, 337 R6)."""
        problem = "the session gave no stream to read its calls from"
        if calls is not None:
            try:
                path = write_evidence_record(root, folder, target, session, task, calls, replaced)''')
    rep('''def evidence_run_text(k: int, session: str, task: str, calls: list[dict]) -> str:
        """Run `k`'s section of an evidence record: the session, the task, and each call's command,
        its exit (`Exit: none (<why>)` when it has none) and its output's last `EVIDENCE_TAIL` lines,
        each cut at `EVIDENCE_WIDTH` characters."""
        lines = [f"## Run {k}", "", f"Session: {session}", f"Task: {task}", ""]''',
    '''def evidence_run_text(
        k: int, session: str, task: str, calls: list[dict], replaced: str | None = None
    ) -> str:
        """Run `k`'s section of an evidence record: the session, the task, the digest of the reply
        it wrote over when it has one (`Replaced:`, 337 R6), and each call's command, its exit
        (`Exit: none (<why>)` when it has none) and its output's last `EVIDENCE_TAIL` lines, each cut
        at `EVIDENCE_WIDTH` characters."""
        lines = [f"## Run {k}", "", f"Session: {session}", f"Task: {task}"]
        lines += [f"{REPLACED}{replaced}", ""] if replaced else [""]''')
    rep('''def _command_key(command: str) -> str:''', '''# A run's header line naming the reply it wrote over by its citations' digest (337 R6): written
    # only by a mending task over a reply that had `## Evidence`. `read_evidence_record()` skips it, as
    # every line before a run's first call.
    REPLACED = "Replaced: "
    RUN_FIELD_RE = re.compile(r"^(Session|Task|Replaced): (.*)$")


    def record_runs(text: str) -> list[dict]:
        """Each `## Run` of an evidence record, oldest first, as `{"run", "session", "task",
        "replaced"}`, a run with no call included: its header read back (337 R6), `replaced` None
        when it has no `Replaced:` line."""
        runs: list[dict] = []
        for line in text.splitlines():
            if line.startswith("## Run "):
                runs.append({"run": len(runs) + 1, "session": None, "task": None, "replaced": None})
            elif line.startswith("### Call "):
                if runs:
                    runs[-1]["open"] = False
            elif runs and runs[-1].get("open", True) and (m := RUN_FIELD_RE.match(line)):
                runs[-1][m.group(1).lower()] = m.group(2).strip()
        return [{k: v for k, v in run.items() if k != "open"} for run in runs]


    def citations_digest(cited: list[str]) -> str:
        """The digest a reply's citations are known by (337 R6): the first 16 hex characters of a
        sha256 over its distinct `_command_key()`s, sorted and newline-joined, so order, repeats and
        runs of whitespace aside, the same citations give the same digest."""
        keys = sorted({_command_key(command) for command in cited})
        return hashlib.sha256("\\n".join(keys).encode("utf-8")).hexdigest()[:16]


    def _command_key(command: str) -> str:''')
    rep('''def write_evidence_record(
        root: Path, folder: Path, target: Path, session: str, task: str, calls: list[dict]
    ) -> Path:
        """Append run `k`'s section to the record of the reply at `target`, through `_own_folder()`
        and `_placeholders()`, each credential redacted (`redacted_calls()`), vouched for before it is
        written. Raises OSError when it can't: no''', '''def write_evidence_record(
        root: Path,
        folder: Path,
        target: Path,
        session: str,
        task: str,
        calls: list[dict],
        replaced: str | None = None,
    ) -> Path:
        """Append run `k`'s section to the record of the reply at `target`, through `_own_folder()`
        and `_placeholders()`, each credential redacted (`redacted_calls()`), vouched for before it is
        written, with `replaced`'s line when given (337 R6). Raises OSError when it can't: no''')
    rep("told = evidence_run_text(k, session, task, redacted_calls(calls))",
        "told = evidence_run_text(k, session, task, redacted_calls(calls), replaced)")
    p.write_text(t, newline="\n")
    EOF
    grep -n '"\\\\n".join(keys)\|"\\n".join(keys)' plugins/factory/scripts/evidence.py
Exit: 0
Output:
    381:    return hashlib.sha256("\n".join(keys).encode("utf-8")).hexdigest()[:16]

### Call 35

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_a_mending_session_records_what_it_replaced tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.71s

### Call 36

Command:
    grep -n "^NO_VERDICT\|^ABSENT\|^PYTEST" tests/test_evidence_record.py
Exit: 0
Output:
    940:ABSENT = 'git grep -n "old-name" -- docs'
    1159:PYTEST = "uv run --group dev pytest -q tests/test_a.py"
    1334:NO_VERDICT = (

### Call 37

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ---------------------------------------------------------------- 337: a copied reply

    DIFF = "git diff"
    READ = f"cd <path-to-clone>/.sdlc/work/{NAME} && cat intent.md; ls spec.md"


    def _replied(
        tmp_path, cited: list[str], runs: list[tuple[str, str, list[dict]]], replaced: list[str] | None
    ) -> list[str]:
        """`evidence_problems()` on a behaviour check citing `cited`, its record holding one run per
        `(session, task, calls)` in `runs`, the last one's `Replaced:` the digest of `replaced`'s
        citations (none when None)."""
        root = tmp_path / "repo"
        if not root.exists():
            root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        path = folder / "reviews" / "round-1" / "behaviour.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        lines = "".join(f"$ {c}\n" for c in cited)
        path.write_text(f"VERDICT: PASS\n\nIt ran.\n\n## Evidence\n\n{lines}", encoding="utf-8")
        record = factory.evidence.evidence_record(folder, path)
        if record.exists():
            record.unlink()
        digest = factory.evidence.citations_digest(replaced) if replaced is not None else None
        for k, (session, task, calls) in enumerate(runs, 1):
            mark = digest if k == len(runs) else None
            factory.evidence.write_evidence_record(root, folder, path, session, task, calls, mark)
        return factory.evidence.evidence_problems(root, folder, path, "behaviour")


    def test_a_copied_reply_is_named_copied(tmp_path) -> None:
        """337 R7: 327's reask shape. A fresh session ran one read of the change's folder and returned
        its predecessor's `## Evidence` unchanged, citing commands it never ran: each citation no run
        holds is named as copied, in words of its own, never as never ran."""
        cited = [f"cd <path-to-clone> && {PYTEST}", "uv run python3 .sdlc/round-tests.py"]
        review = ("s-1", "review", [_call(READ, 1), _call(DIFF, 0)])
        reask = ("s-2", "reask", [_call(READ, 1)])
        found = _replied(tmp_path, cited, [review, reask], cited)
        assert len(found) == 2, found
        for problem, command in zip(found, cited, strict=True):
            assert problem == (
                f"reviews/round-1/behaviour.md: `{command}`: {factory.evidence.CITED_COPIED}"
            ), problem
            assert factory.evidence.CITED_NEVER_RAN not in problem, problem
        words = factory.evidence.CITED_COPIED
        assert "ran none" in words and "replaced" in words and "this session" in words, words


    def test_a_reply_is_copied_only_when_its_session_ran_none_of_it(tmp_path) -> None:
        """337 R8: a reply is judged as today, never named copied, when its session ran a cited
        command itself, when its citations differ from the reply it replaced, when its record holds
        no `Replaced:` line, and when the runs holding its citations are its own session's (a resumed
        builder mend)."""
        never = factory.evidence.CITED_NEVER_RAN
        cited = [PYTEST, "uv run python3 .sdlc/round-tests.py"]
        review = ("s-1", "review", [_call(DIFF, 0)])

        def today(found: list[str]) -> None:
            assert found == [f"reviews/round-1/behaviour.md: `{cited[1]}`: {never}"], found

        # The session ran one cited command itself: an honest reply, the same twice.
        honest = ("s-2", "reask", [_call(READ, 1), _call(PYTEST, 0)])
        today(_replied(tmp_path, cited, [review, honest], cited))
        # Its citations differ from the reply it replaced.
        reask = ("s-2", "reask", [_call(READ, 1)])
        other = ("s-1", "review", [_call(DIFF, 0), _call(PYTEST, 0)])
        today(_replied(tmp_path, cited, [other, reask], [*cited, DIFF]))
        # A record from before this change: no `Replaced:` line.
        today(_replied(tmp_path, cited, [other, reask], None))
        # A resumed builder mend: the run that ran a citation is the latest run's own session.
        mend = ("s-1", "mend", [_call(READ, 1)])
        today(_replied(tmp_path, cited, [other, mend], cited))


    def test_a_copied_reply_keeps_every_problem(tmp_path) -> None:
        """337 R9: being copied excuses nothing. A copied reply mixing a command no run holds, one run
        with no exit and one run red: the never-ran one reads as copied, the no-exit one as today, and
        the red one, a behaviour check's finding, stays no problem; a copied reply whose citations
        all ran in an earlier session passes as today."""
        red, background = "./check.sh", "uv run pytest -q tests/test_b.py"
        cited = [PYTEST, red, background]
        review = ("s-1", "review", [_call(red, 1), _call(background, None, why="it ran in the background")])
        reask = ("s-2", "reask", [_call(READ, 1)])
        found = _replied(tmp_path, cited, [review, reask], cited)
        assert found == [
            f"reviews/round-1/behaviour.md: `{PYTEST}`: {factory.evidence.CITED_COPIED}",
            f"reviews/round-1/behaviour.md: `{background}`: {factory.evidence.CITED_NO_EXIT} "
            "(it ran in the background)",
        ], found
        ran = ("s-1", "review", [_call(PYTEST, 0), _call(red, 0)])
        assert _replied(tmp_path, [PYTEST, red], [ran, reask], [PYTEST, red]) == []
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "copied"
Exit: 1
Output:
            all ran in an earlier session passes as today."""
            red, background = "./check.sh", "uv run pytest -q tests/test_b.py"
            cited = [PYTEST, red, background]
            review = ("s-1", "review", [_call(red, 1), _call(background, None, why="it ran in the background")])
            reask = ("s-2", "reask", [_call(READ, 1)])
            found = _replied(tmp_path, cited, [review, reask], cited)
            assert found == [
    >           f"reviews/round-1/behaviour.md: `{PYTEST}`: {factory.evidence.CITED_COPIED}",
                                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                f"reviews/round-1/behaviour.md: `{background}`: {factory.evidence.CITED_NO_EXIT} "
                "(it ran in the background)",
            ], found
    E       AttributeError: module 'factory_evidence' has no attribute 'CITED_COPIED'

    tests/test_evidence_record.py:1605: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_copied_reply_is_named_copied - A...
    FAILED tests/test_evidence_record.py::test_a_reply_is_copied_only_when_its_session_ran_none_of_it
    FAILED tests/test_evidence_record.py::test_a_copied_reply_keeps_every_problem
    3 failed, 56 deselected in 0.45s

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py"); t = p.read_text()
    old = t[t.index("    never = factory.evidence.CITED_NEVER_RAN\n    cited = [PYTEST"):t.index("def test_a_copied_reply_keeps_every_problem")]
    new = '''    never = factory.evidence.CITED_NEVER_RAN
        cited = [PYTEST, "uv run python3 .sdlc/round-tests.py"]
        review = ("s-1", "review", [_call(DIFF, 0)])

        def today(runs: list, replaced: list[str] | None) -> None:
            found = _replied(tmp_path, cited, runs, replaced)
            assert found == _replied(tmp_path, cited, runs, None), "judged as with no line"
            assert len(found) == 1 and found[0].startswith(
                f"reviews/round-1/behaviour.md: `{cited[1]}`: {never}"
            ), found

        # The session ran one cited command itself: an honest reply, the same twice.
        today([review, ("s-2", "reask", [_call(READ, 1), _call(PYTEST, 0)])], cited)
        # Its citations differ from the reply it replaced.
        reask = ("s-2", "reask", [_call(READ, 1)])
        today([review, reask], [*cited, DIFF])
        # A record from before this change: no `Replaced:` line.
        today([review, reask], None)
        # A resumed builder mend: the run that ran a citation is the latest run's own session.
        other = ("s-1", "review", [_call(DIFF, 0), _call(PYTEST, 0)])
        today([other, ("s-1", "mend", [_call(READ, 1)])], cited)


    '''
    t = t.replace(old, new)
    t = t.replace('''    review = ("s-1", "review", [_call(red, 1), _call(background, None, why="it ran in the background")])''',
    '''    why = "it ran in the background"
        review = ("s-1", "review", [_call(red, 1), _call(background, None, why=why)])''')
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "copied" 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_copied_reply_is_named_copied - A...
    FAILED tests/test_evidence_record.py::test_a_reply_is_copied_only_when_its_session_ran_none_of_it
    FAILED tests/test_evidence_record.py::test_a_copied_reply_keeps_every_problem
    3 failed, 56 deselected in 0.66s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "only_when" 2>&1 | grep -E "^E " | head
Exit: 0
Output:
    E       AssertionError: ['reviews/round-1/behaviour.md: `uv run --group dev pytest -q tests/test_a.py`: the session never ran it', 'reviews/round-1/behaviour.md: `uv run python3 .sdlc/round-tests.py`: the session never ran it']
    E       assert (2 == 1)
    E        +  where 2 = len(['reviews/round-1/behaviour.md: `uv run --group dev pytest -q tests/test_a.py`: the session never ran it', 'reviews/round-1/behaviour.md: `uv run python3 .sdlc/round-tests.py`: the session never ran it'])

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py"); t = p.read_text()
    old = '''    # Its citations differ from the reply it replaced.
        reask = ("s-2", "reask", [_call(READ, 1)])
        today([review, reask], [*cited, DIFF])
        # A record from before this change: no `Replaced:` line.
        today([review, reask], None)
        # A resumed builder mend: the run that ran a citation is the latest run's own session.
        other = ("s-1", "review", [_call(DIFF, 0), _call(PYTEST, 0)])
        today([other, ("s-1", "mend", [_call(READ, 1)])], cited)
    '''
    new = '''    # Its citations differ from the reply it replaced.
        ran = ("s-1", "review", [_call(DIFF, 0), _call(PYTEST, 0)])
        reask = ("s-2", "reask", [_call(READ, 1)])
        today([ran, reask], [*cited, DIFF])
        # A record from before this change: no `Replaced:` line.
        today([ran, reask], None)
        # A resumed builder mend: the run that ran a citation is the latest run's own session.
        today([ran, ("s-1", "mend", [_call(READ, 1)])], cited)
    '''
    assert old in t
    p.write_text(t.replace(old, new), newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "copied" 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_copied_reply_is_named_copied - A...
    FAILED tests/test_evidence_record.py::test_a_copied_reply_keeps_every_problem
    2 failed, 1 passed, 56 deselected in 0.84s

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''CITED_REFUSED = "the harness refused every run of it before it started"
    ''', '''CITED_REFUSED = "the harness refused every run of it before it started"
    # A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.
    CITED_COPIED = (
        "the session ran none of what it cites, and the reply repeats the one it replaced: run each "
        "command in this session and cite those runs"
    )
    ''')
    rep('''def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:''',
    '''def _ran_in(calls: list[dict], key: str, own: str, name: str) -> bool:
        """Whether `calls` ran citation `key`, whole, as a part, or, for one led by a `cd` home, as
        the rest of it at home (`_home_cd()`, `_home_calls()`)."""
        call, part, _ = _expected_run(calls, key, name)
        if call is not None or part is not None:
            return True
        rest = _home_cd(key, {own, BARE_CLONE})
        if rest is None:
            return False
        call, part, _ = _expected_run(_home_calls(calls, own), rest, name)
        return call is not None or part is not None


    def _copied(text: str, calls: list[dict], cited: list[str], own: str, name: str) -> bool:
        """Whether a reply citing `cited`, its record's `text` and its started `calls`, is copied
        (337 R7, R8): the record's latest run names, by `Replaced:`, the digest of these very
        citations (`citations_digest()`), and no call of a run of that run's session ran any of them.
        A record with no such line, from before 337 included, is never copied."""
        runs = record_runs(text)
        if not cited or not runs or runs[-1]["replaced"] != citations_digest(cited):
            return False
        session = runs[-1]["session"]
        sessions = {run["run"] for run in runs if run["session"] == session}
        own_calls = [call for call in calls if call["run"] in sessions]
        return not any(_ran_in(own_calls, _command_key(c), own, name) for c in cited)


    def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:''')
    rep('''    recorded = read_evidence_record(record.read_text(encoding="utf-8"))''',
    '''    record_text = record.read_text(encoding="utf-8")
        recorded = read_evidence_record(record_text)''')
    rep('''    problems, citing, cited_home = [], 0, {own, BARE_CLONE}
    ''', '''    problems, citing, cited_home = [], 0, {own, BARE_CLONE}
        copied = _copied(record_text, calls, cited, own, folder.name)
    ''')
    rep('''        if call is None:
                first = key.removeprefix(NEGATED).split()[:1]''', '''        if call is None and copied:
                problems.append(f"{where}: `{shown}`: {CITED_COPIED}")
            elif call is None:
                first = key.removeprefix(NEGATED).split()[:1]''')
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "copied" 2>&1 | tail -4
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 56 deselected in 0.81s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: factory.py calls these in evidence.py; they should stay: ['citations_digest']
    E       assert not ['citations_digest']
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[evidence]
    1 failed, 128 passed in 10.40s

### Call 43

Command:
    sed -n 375,420p tests/test_modules.py
Exit: 0
Output:
        assert not missing, f"{module.name} lacks {sorted(missing)}"


    def test_close_push_and_the_lock_live_in_closing() -> None:
        """R1, by its own name."""
        test_the_named_code_lives_in_its_module(SDLC_PY, CLOSING_PY, CLOSING_NAMES)


    def test_the_update_check_lives_in_updates() -> None:
        """312 R1: the update check is `updates.py`'s, and the readers other modules share stay in
        `sdlc.py`, none of them taken by the module."""
        test_the_named_code_lives_in_its_module(SDLC_PY, UPDATES_PY, UPDATES_NAMES)
        left = SHARED_UPDATE_NAMES - _defined(_tree(SDLC_PY))
        assert not left, f"sdlc.py no longer defines {sorted(left)}"
        taken = SHARED_UPDATE_NAMES & _defined(_tree(UPDATES_PY))
        assert not taken, f"updates.py took {sorted(taken)}"


    def test_the_default_branch_is_still_a_common_name(tmp_path: Path) -> None:
        """312 R4: `UPSTREAM_COMMON` can't read `DEFAULT_TRUNK` while `upstream.py` loads, so

### Call 44

Command:
    grep -n "they should stay" -B25 tests/test_modules.py | head -50
Exit: 0
Output:
    635-    one top-level assignment is its binding."""
    636-    assigned = [
    637-        ast.unparse(node)
    638-        for node in _tree(RUN_STATE_PY).body
    639-        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    640-    ]
    641-    assert assigned == ["factory = None"], assigned
    642-
    643-
    644-@pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
    645-def test_the_line_between_script_and_module_holds(
    646-    script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    647-) -> None:
    648-    """R3: a function moves when it is a named entry or only moved code calls it. One the script
    649-    reaches in the module that isn't named should have stayed; one in the script that only the
    650-    module calls should have moved."""
    651-    script_tree, module_tree = _tree(script), _tree(module)
    652-    module_functions = set(_functions(module_tree))
    653-    stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
    654:    assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text()
    old = '''    "write_evidence_record",
        "_command_key",'''
    assert t.count(old) == 1
    t = t.replace(old, '''    "write_evidence_record", "REPLACED", "RUN_FIELD_RE", "record_runs", "citations_digest",
        "_command_key",''')
    old = '''    "CITED_REFUSED", "REFUSED_BEFORE_RUN", "_refused", "_refused_why",'''
    assert t.count(old) == 1
    t = t.replace(old, '''    "CITED_REFUSED", "CITED_COPIED", "REFUSED_BEFORE_RUN", "_refused", "_refused_why",
        "_ran_in", "_copied",''')
    p.write_text(t, newline="\n")
    p = Path("tests/test_factory_agent.py"); t = p.read_text()
    old = '''    if cause == "no-exit":
            _cited(folder, report, "./check.sh", [_call("./check.sh", None)])'''
    assert t.count(old) == 1
    t = t.replace(old, '''    if cause == "copied":
            # 337 R7: a fresh reask that ran one read and repeated the reply it replaced.
            cited = "uv run pytest -q tests/test_a.py"
            reply = _cited(folder, check, cited, [_call("git diff")])
            digest = factory.replaced_digest(reply)
            factory.evidence.write_evidence_record(
                root, folder, reply, "s-reask", "reask", [_call("cat intent.md", 1)], digest
            )
            return "behaviour", judged(check, "behaviour")
    ''' + old)
    p.write_text(t, newline="\n")
    EOF
    grep -n "pytest.param\|\"copied\"" tests/test_factory_agent.py | sed -n 1,5p; uv run --group dev pytest -q tests/test_modules.py "tests/test_factory_agent.py::test_each_mend_cause_comes_from_its_own_stop" 2>&1 | tail -4
Exit: 0
Output:
    1855:    if cause == "copied":
    ........................................................................ [ 50%]
    ......................................................................   [100%]
    142 passed in 11.65s

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f in ("plugins/factory/scripts/factory.py", "scripts/factory_records.py"):
        p = Path(f); t = p.read_text()
        old = '''    "refused", "other",
    )  # fmt: skip'''
        assert t.count(old) == 1, f
        p.write_text(t.replace(old, '''    "refused", "copied", "other",
    )  # fmt: skip'''), newline="\n")
    EOF
    uv run --group dev pytest -q "tests/test_factory_agent.py::test_each_mend_cause_comes_from_its_own_stop[copied]" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: ['reviews/round-1/behaviour.md: `uv run pytest -q tests/test_a.py`: the session ran none of what it cites, and the reply repeats the one it replaced: run each command in this session and cite those runs']
    E       assert ['other'] == ['copied']
    E
    E         At index 0 diff: 'other' != 'copied'

### Call 47

Command:
    uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 22%]
    ........................................................................ [ 33%]
    ........................................................................ [ 44%]
    ........................................................................ [ 55%]
    ........................................................................ [ 66%]
    ........................................................................ [ 77%]
    ........................................................................ [ 88%]
    ........................................................................ [ 99%]
    ......                                                                   [100%]
    654 passed in 38.11s

### Call 48

Command:
    grep -n "by_cause" docs/REFERENCE.md | head; grep -n "Shown, not said" -A40 plugins/factory/README.md | grep -n "cd\|never ran\|refused\|home" | head
Exit: 0
Output:
    1642:and `per_change`; then `by_cause`, the mends by the cause the factory recorded for each in
    9:435-  `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home

### Call 49

Command:
    sed -n 1638,1652p docs/REFERENCE.md; sed -n 425,445p plugins/factory/README.md
Exit: 0
Output:
      hand. A change is upgraded once and never back, and `fresh` holds an upgraded run where it is.
    - **Shown, not said.** Every builder report, resolver report and behaviour check ends with
      `## Evidence`: each command its claims rest on, cited as `$ <command>`, exactly as it ran it.
      The agent never copies an exit or output: after each run, `agent` writes every shell call the
      session ran, from its own stream, into the reply's evidence record (`build/round-<N>.evidence.md`
      and its kin), credentials redacted and vouched for in the records ledger, and the script checks
      each citation against that record (`evidence_problems()`), never the reply's own lines. A
      citation the check refuses is a stop, and its mend names each one; a behaviour check's failing
      command is its finding instead. The rules the check applies (a chain's parts,
      `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
      after a trip elsewhere, a record never written) are `scripts/evidence.py`'s
      docstring. A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session
      that tool instead: each agent that runs commands lists both, the check reads both alike, and
      close counts each by its own name (`Bash:git:push`, `PowerShell:git:push`). A verdict or
      decision that follows prose is read where it stands (`opening()`). A reply
      without its evidence, or holding answers the script can't read (verdict or decision lines that
      disagree, none of them first, a reply with no verdict or decision line at all, or an arbiter's
      answers in another shape), goes back to the agent that wrote it once a round, a
      landing round included, and its new reply is written over the old; a second stops the run.
      `agent` files the last of a session's replies that holds its answer, so a background task's

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, old, new):
        p = Path(f); t = p.read_text()
        assert t.count(old) == 1, (f, old[:50])
        p.write_text(t.replace(old, new), newline="\n")
    edit("plugins/factory/README.md",
    """  after a trip elsewhere, a record never written) are `scripts/evidence.py`'s
      docstring.""",
    """  after a trip elsewhere, a copied reply, a record never written) are `scripts/evidence.py`'s
      docstring.""")
    edit("docs/REFERENCE.md",
    """`runs/mend-causes` (a missing `## Evidence`, a citation never run, a file read with Read cited as
    run, verdict or decision lines, an arbiter's unread answers and the rest),""",
    """`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,
    whose session ran none of what it repeats from the reply it replaced, a file read with Read cited
    as run, verdict or decision lines, an arbiter's unread answers and the rest),""")
    edit("plugins/factory/scripts/evidence.py",
    """Refused runs (322).""",
    """A copied reply (337). A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its
    reply over the one it answers, so before it does, `agent` keeps that reply's citations as a
    digest (`citations_digest()`) on the new run's header line, `Replaced: <digest>` after `Task:`,
    which every reader of calls skips (`record_runs()` reads it). A reply whose citations have that
    very digest, none of which any run of the latest run's session ran (whole, as a part, or as the
    rest of a `cd` home, `_copied()`), repeats the reply it replaced: each citation that would be
    refused as never ran is refused in the copied words instead (`CITED_COPIED`), and every other
    problem reads as before. A record with no `Replaced:` line, a session that ran any citation itself
    (a resumed builder's mend included) and citations that differ are judged as ever.

    Refused runs (322).""")
    EOF
    grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:47:A copied reply (337). A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its
    plugins/factory/scripts/evidence.py:739:# A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.
    plugins/factory/README.md:436:  after a trip elsewhere, a copied reply, a record never written) are `scripts/evidence.py`'s
    docs/REFERENCE.md:1643:`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,

### Call 51

Command:
    uv run --group dev ruff format plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py && uv run --group dev ruff check . && git status --short
Exit: 1
Output:
    6 files left unchanged
    E501 Line too long (116 > 100)
        --> plugins/factory/scripts/factory.py:7679:101
         |
    7677 |     (evidence.EVIDENCE_CITES_NOTHING, "no-evidence"), (evidence.EVIDENCE_NO_RECORD, "no-record"),
    7678 |     (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_REFUSED, "refused"),
    7679 |     (evidence.CITED_COPIED, "copied"), (evidence.CITED_NEVER_RAN, "never-run"), (evidence.CITED_NO_EXIT, "no-exit"),
         |                                                                                                     ^^^^^^^^^^^^^^^^
    7680 |     (evidence.CITED_PART_RUN, "part-run"), (evidence.CITED_RED_RUN, "red-run"),
    7681 | )  # fmt: skip
         |

    Found 1 error.

### Call 52

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
Exit: 1
Output:
    E501 Line too long (116 > 100)
        --> plugins/factory/scripts/factory.py:7680:101
         |
    7678 |     (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_REFUSED, "refused"),
    7679 |     (evidence.CITED_COPIED, "copied"), (evidence.CITED_NEVER_RAN, "never-run"),
    7680 |     (evidence.CITED_NO_EXIT, "no-exit"), (evidence.CITED_PART_RUN, "part-run"), (evidence.CITED_RED_RUN, "red-run"),
         |                                                                                                     ^^^^^^^^^^^^^^^^
    7681 | )  # fmt: skip
         |

    Found 1 error.

### Call 53

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
Exit: 0
Output:
    All checks passed!
    394 files already formatted
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_modules.py
    ?? .sdlc/work/337-evidence-cwd-per-call/

### Call 54

Command:
    uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 32%]
    ........................................................................ [ 42%]
    ........................................................................ [ 53%]
    ........................................................................ [ 64%]
    ........................................................................ [ 75%]
    ........................................................................ [ 85%]
    ........................................................................ [ 96%]
    ........................                                                 [100%]
    672 passed in 37.23s

### Call 55

Command:
    grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py
Exit: 0
Output:
    plugins/factory/README.md:436:  after a trip elsewhere, a copied reply, a record never written) are `scripts/evidence.py`'s
    plugins/factory/scripts/evidence.py:47:A copied reply (337). A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its
    plugins/factory/scripts/evidence.py:739:# A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.
    docs/REFERENCE.md:1643:`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,

## Run 2

Session: 14e78afb-d7fe-4518-b1bb-a925cefefa82
Task: decided

### Call 1

Command:
    cat .sdlc/work/337-evidence-cwd-per-call/decisions.md; git status --short; grep -n "_home_calls" -A25 plugins/factory/scripts/evidence.py | sed -n 1,30p
Exit: 0
Output:
    51-very digest, none of which any run of the latest run's session ran (whole, as a part, or as the
    52-rest of a `cd` home, `_copied()`), repeats the reply it replaced: each citation that would be
    53-refused as never ran is refused in the copied words instead (`CITED_COPIED`), and every other
    54-problem reads as before. A record with no `Replaced:` line, a session that ran any citation itself
    55-(a resumed builder's mend included) and citations that differ are judged as ever.
    56-
    57-Refused runs (322). A call the harness refused before its command started, an auto mode
    58-classifier's denial or its no-verdict for a call sent beside others, known only by those words
    59-starting its `why` (`REFUSED_BEFORE_RUN`, `_refused()`), is no run: every judgement reads the
    60-calls that started, so an earlier run decides. A citation whose every run was refused is still a
    61-problem (`CITED_REFUSED`), naming the latest refusal and saying to run it again in a response of
    62-its own. A run that started and gave no exit (no result, a timeout) still counts. Which calls are
    63-left out is decided as the record is read; the record itself is never rewritten.
    64-
    65-Parts of a call (249, 263). A citation no call ran whole counts as run when it is one stage of a
    66-`|` pipeline or one command of a `;`, `&&` or `||` chain in a call that ran (`command_parts()`,
    --
    460:def _home_calls(calls: list[dict], own: str) -> list[dict]:
    461-    """The calls of `calls` (refused ones already left out) that ran from the session's own
    462-    checkout `own`, as the record writes it (305, 322 R6). Each `## Run` starts at home. A call ran

### Call 2

Command:
    W=.sdlc/work/327-round-selector-runs-script && git show c8015fc5:$W/build/round-1.behaviour.evidence.md > tests/fixtures/evidence-327-behaviour.evidence.md && git show c8015fc5:$W/reviews/round-1/behaviour.md > tests/fixtures/evidence-327-behaviour.md && ls tests/fixtures | grep evidence-
Exit: 0
Output:
    evidence-327-behaviour.evidence.md
    evidence-327-behaviour.md
    evidence-part-behaviour.evidence.md
    evidence-part-behaviour.md

### Call 3

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ---------------------------------------------------------------- 337 D1: a failed call moves nothing


    def test_a_failed_call_s_move_inside_the_checkout_moves_nothing(tmp_path) -> None:
        """337 R1, R2 (D1): a call that moved into a folder inside the session's own checkout and
        exited non-zero leaves the session at home, in a worktree's session and in the main
        checkout's; the same move exiting 0 still takes it away, as 305 and 322 read it; and the call
        that moved still didn't run at home, so citing its own command led by a `cd` home is refused."""
        tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
        home = f"cd <path-to-clone> && {PYTEST}"
        for into in (f"{tree}/.sdlc/work/{NAME}", f"<path-to-clone>/.claude/worktrees/{NAME}/plugins",
                     f".sdlc/work/{NAME}", "plugins/factory"):  # fmt: skip
            moving = f"cd {into} && cat intent.md; ls spec.md"
            assert _tree_runs(tmp_path, home, [_call(moving, 1), _call(PYTEST, 0)]) == [], into
            found = _tree_runs(tmp_path, home, [_call(moving, 0), _call(PYTEST, 0)])
            assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (into, found)
        moving = f"cd {tree}/.sdlc/work/{NAME} && cat intent.md; ls spec.md"
        found = _tree_runs(tmp_path, "cd <path-to-clone> && cat intent.md", [_call(moving, 1)])
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], "R2"
        # The main checkout's own session.
        root = tmp_path / "repo"
        moving = f"cd {root}/.sdlc/work/{NAME} && cat intent.md; ls spec.md"
        assert _judged(tmp_path, "build/round-1.md", f"Done.\n\n## Evidence\n\n$ {home}\n",
                       [_call(moving, 1), _call(PYTEST, 0)]) == []  # fmt: skip


    def test_a_failed_call_s_move_away_still_leaves(tmp_path) -> None:
        """337 R3 (D1): a failed call's move that isn't plainly inside the checkout still takes the
        session away: a `..`, `~`, `-`, a `$` expansion, a bare `cd` or `popd`, the main checkout
        from a worktree, and a relative move made while already away."""
        main = tmp_path / "repo"
        home = f"cd <path-to-clone> && {PYTEST}"
        _tree_runs(tmp_path, "true", [_call("true", 0)])
        for moving in ("cd .. && false", "cd ../x && false", "cd ~ && false", "cd - && false",
                       "cd $HOME/x && false", "cd && false", "pushd /opt/x && false",
                       "popd && false", f"cd {main} && false", f"cd {main}/.sdlc && false",
                       "cd `pwd`/x && false", "cd /opt/x && false"):  # fmt: skip
            found = _tree_runs(tmp_path, home, [_call(moving, 1), _call(PYTEST, 0)])
            assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (moving, found)
        away = [_call("cd /opt/x", 0), _call("cd sub && false", 1), _call(PYTEST, 0)]
        found = _tree_runs(tmp_path, home, away)
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], "already away"
        # From the main checkout, a worktree under it is another checkout.
        tree = f"<path-to-clone>/.claude/worktrees/{NAME}"
        for into in (tree, ".claude/worktrees/x"):
            found = _judged(tmp_path, "build/round-1.md", f"Done.\n\n## Evidence\n\n$ {home}\n",
                            [_call(f"cd {into} && false", 1), _call(PYTEST, 0)])  # fmt: skip
            assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], into


    REAL = "327-round-selector-runs-script"


    def test_327_s_behaviour_check_reads_as_run(tmp_path) -> None:
        """337 R4: 327's committed behaviour record and reply, read again: every citation whose
        command, after its leading `cd <own> && `, ran bare at the checkout is judged as run."""
        root = _change(tmp_path)
        tree = root / ".claude" / "worktrees" / REAL
        _git(root, "worktree", "add", "-q", "-b", REAL, str(tree), "main")
        folder = tree / ".sdlc" / "work" / REAL
        reply = folder / "reviews" / "round-1" / "behaviour.md"
        record = folder / "build" / "round-1.behaviour.evidence.md"
        for path, name in ((reply, "evidence-327-behaviour.md"),
                           (record, "evidence-327-behaviour.evidence.md")):  # fmt: skip
            path.parent.mkdir(parents=True, exist_ok=True)
            text = (FIXTURES / name).read_text(encoding="utf-8")
            if path == record:
                factory._vouch(tree, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\n")
        own = f"cd <path-to-clone>/.claude/worktrees/{REAL} && "
        calls = factory.evidence.read_evidence_record(record.read_text(encoding="utf-8"))
        bare = {" ".join(c["command"].split()) for c in calls}
        cited = factory.evidence.cited_commands(reply.read_text(encoding="utf-8"))
        ran = [c for c in cited if " ".join(c.removeprefix(own).split()) in bare]
        assert len(ran) >= 2, ran
        found = factory.evidence.evidence_problems(tree, folder, reply, "behaviour")
        for command in ran:
            shown = " ".join(command.split())
            assert not [p for p in found if f"`{shown}`" in p], (command, found)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "failed_call or 327" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    _________ test_a_failed_call_s_move_inside_the_checkout_moves_nothing __________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4559/test_a_failed_call_s_move_insi0')
        def test_a_failed_call_s_move_inside_the_checkout_moves_nothing(tmp_path) -> None:
    E           AssertionError: <tmp>/pytest-of-<user>/pytest-4559/test_a_failed_call_s_move_insi0/repo/.claude/worktrees/008-reopen-drafts/.sdlc/work/008-reopen-drafts
    E           assert ['build/round... ls spec.md`'] == []
    E
    E             Left contains one more item: 'build/round-1.md: `cd <path-to-clone> && uv run --group dev pytest -q tests/test_a.py`: the session never ran it; it ran `cd <path-to-clone>/.claude/worktrees/008-reopen-drafts/.sdlc/work/008-reop
    E             Use -v to get more diff
    E           AssertionError: ('cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && python3 -c \'
    E             import importlib.util, pathlib...tent.md decisions.md notes.md build/round-1.md build/round-1.gate.md build/round-1.files; ls checks.md spec.md 2>&1`'])
    E           assert not ["reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && python3 -c ' i...ntent.md decisions.md notes.md build/round-1.md build/round-1.gate.md build/round-1.files; ls ch
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_inside_the_checkout_moves_nothing
    FAILED tests/test_evidence_record.py::test_327_s_behaviour_check_reads_as_run
    2 failed, 1 passed, 59 deselected in 3.56s

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)
    rep('''def _home_calls(calls: list[dict], own: str) -> list[dict]:''', '''def _inside(arg: str, own: str) -> bool:
        """Whether `arg`, the text after a `cd`, `pushd` or `popd` made at home, plainly names a
        folder inside the session's own checkout `own` (337 R1, R3): one word, either a path under
        `own` as the record writes it or a relative path with no `..` part, no leading `/`, `~`, `-`
        or `<`, and no `$` or backtick, neither ever under another checkout's `.claude/worktrees/`. A
        bare move, or one `shlex` can't split, is never inside."""
        try:
            words = shlex.split(arg)
        except ValueError:
            return False
        if len(words) != 1:
            return False
        path = words[0].rstrip("/")
        if path.startswith(f"{own}/"):
            rest = path[len(own) + 1 :]
        elif path and not path.startswith(("/", "~", "-", "<")):
            rest = path
        else:
            return False
        parts = rest.split("/")
        if ".." in parts or "$" in rest or "`" in rest:
            return False
        return ".claude/worktrees" not in "/".join(parts[:2]) and "/.claude/worktrees/" not in f"/{rest}/"


    def _home_calls(calls: list[dict], own: str) -> list[dict]:''')
    rep('''    worktree. After a call, the session is home again when its output's last line is
        `CWD_RESET` naming `own`, or it moved only home; else a move elsewhere leaves it away.
        Conservative: a `cd` elsewhere in a subshell or a brace group counts as a move too, and a
        move with no reset line keeps the session away, the harness's rule not guessed."""''',
    '''    worktree. After a call, the session is home again when its output's last line is
        `CWD_RESET` naming `own`, or it moved only home; it stays home when it was there and the call
        exited non-zero with every move home or inside the checkout (`_inside()`, 337 D1: the
        committed records show a failed call's move never carrying); else a move elsewhere leaves it
        away. Conservative: a `cd` elsewhere in a subshell or a brace group counts as a move too, a
        call with no exit is read as one that moved, and a move with no reset line keeps the session
        away, the harness's rule not guessed."""''')
    rep('''        moves = [_home(m.group(1), {own}) for m in CD_MOVES_RE.finditer(call["command"])]
            if at_home and all(moves):
                home.append(call)
            lines = [line for line in call["output"].splitlines() if line.strip()]
            if lines and lines[-1].strip() == f"{CWD_RESET}{own}":
                at_home = True
            elif moves:''', '''        args = [m.group(1) for m in CD_MOVES_RE.finditer(call["command"])]
            moves = [_home(arg, {own}) for arg in args]
            if at_home and all(moves):
                home.append(call)
            lines = [line for line in call["output"].splitlines() if line.strip()]
            failed = call["exit"] not in (None, 0)
            if lines and lines[-1].strip() == f"{CWD_RESET}{own}":
                at_home = True
            elif at_home and failed and all(h or _inside(a, own) for h, a in zip(moves, args)):
                pass
            elif moves:''')
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    62 passed in 16.69s

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py"); t = p.read_text()
    old = '''    parts = rest.split("/")
        if ".." in parts or "$" in rest or "`" in rest:
            return False
        return ".claude/worktrees" not in "/".join(parts[:2]) and "/.claude/worktrees/" not in f"/{rest}/"
    '''
    new = '''    parts = rest.split("/")
        worktree = any(parts[i : i + 2] == [".claude", "worktrees"] for i in range(len(parts)))
        return not (worktree or ".." in parts or "$" in rest or "`" in rest)
    '''
    assert t.count(old) == 1
    t = t.replace(old, new).replace("for h, a in zip(moves, args)):", "for h, a in zip(moves, args, strict=True)):")
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev ruff format plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 1
Output:
    1 file reformatted, 1 file left unchanged
    E501 Line too long (102 > 100)
        --> tests/test_evidence_record.py:1616:101
         |
    1616 | # ---------------------------------------------------------------- 337 D1: a failed call moves nothing
         |                                                                                                     ^^

    Found 1 error.

### Call 6

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py"); t = p.read_text()
    t = t.replace("# ---------------------------------------------------------------- 337 D1: a failed call moves nothing",
                  "# ---------------------------------------------------------- 337 D1: a failed call moves nothing")
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    399 files already formatted
    [This command modified 1 file you've previously read: tests/test_evidence_record.py. Call Read before editing.]

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, old, new):
        p = Path(f); t = p.read_text()
        assert t.count(old) == 1, (f, old[:50])
        p.write_text(t.replace(old, new), newline="\n")
    edit("plugins/factory/scripts/evidence.py",
    """(`CWD_RESET`), or a move only home, brings it back. A move with no reset line keeps it away. A
    `cd` into any other directory still has to have run.
    """,
    """(`CWD_RESET`), or a move only home, brings it back. A move with no reset line keeps it away. A
    `cd` into any other directory still has to have run.

    A move inside the checkout (337, D1). A call that exited non-zero, made at home, whose every move
    is home or plainly inside the checkout (`_inside()`: a path under it, or a relative one with no
    `..`, `~`, `-`, `$`, backtick, or another checkout's `.claude/worktrees/`), leaves the session at
    home: every committed record shows such a call's move never carrying into the next, as 327's
    `cd <own>/.sdlc/work/<name> && cat …; ls spec.md` didn't. The call itself still didn't run at
    home. The same move in a call that exited 0, or with no exit, takes the session away as before:
    the records show it carrying as often as not, and a failed move outside the checkout is read as
    before too.
    """)
    edit("plugins/factory/README.md",
    """  `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
      after a trip elsewhere, a copied reply,""",
    """  `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
      after a trip elsewhere, a failed call's move inside the checkout, a copied reply,""")
    EOF
    uv run --group dev ruff check plugins/factory/scripts/evidence.py
Exit: 0
Output:
    All checks passed!

### Call 8

Command:
    cat > /tmp/337-survey/stops.py <<'EOF'
    """337: sort the window's never-run mend lines by cause, from each change's committed record."""
    import importlib.util, subprocess, sys
    from pathlib import Path
    root = Path(sys.argv[1]); old, new = sys.argv[2], sys.argv[3]
    spec = importlib.util.spec_from_file_location("ev", root / "plugins/factory/scripts/evidence.py")
    ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
    def git(*a): return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True).stdout
    MENDING = ("mend", "reask", "land-mend", "land-reask")
    tally, rows = {}, []
    for c in git("log", f"{old}..{new}", "--first-parent", "--format=%H", "--grep=^Close ").split():
        name = git("log", "-1", "--format=%s", c).strip().removeprefix("Close ")
        base = f"{c}^1:.sdlc/work/{name}"
        lines = git("show", f"{base}/runs/mend-causes").splitlines()
        seen = {}
        for line in lines:
            role, rnd, *rest = line.split()
            key = (role, rnd); seen[key] = seen.get(key, 0) + 1
            if "never-run" not in rest[-1]:
                continue
            label = rnd if rnd.startswith("land-") else f"round-{rnd}"
            rec = f"build/{label}.evidence.md" if role == "builder" else f"build/{label}.{role}.evidence.md"
            text = git("show", f"{base}/{rec}")
            runs = ev.record_runs(text) if text else []
            calls = ev.read_evidence_record(text) if text else []
            mends = [r for r in runs if r["task"] in MENDING]
            k = seen[key]
            if not text or len(mends) < k:
                cause = "unknown (no record of the mend)"
            else:
                mend = mends[k - 1]
                stopped = mend["run"] - 1
                own = f"<path-to-clone>/.claude/worktrees/{name}"
                own = own if own in text else "<path-to-clone>"
                sc = [x for x in calls if x["run"] == stopped]
                d1 = False
                for i, x in enumerate(sc):
                    args = [m.group(1) for m in ev.CD_MOVES_RE.finditer(x["command"])]
                    if args and x["exit"] not in (None, 0) and i + 1 < len(sc) and all(
                        ev._home(a, {own}) or ev._inside(a, own) for a in args
                    ) and not all(ev._home(a, {own}) for a in args):
                        d1 = True
                # the reply the mend answered is gone; the mend's own session: did it run little?
                mc = [x for x in calls if x["run"] == mend["run"]]
                fresh = mend["session"] != (runs[stopped - 1]["session"] if stopped >= 1 else None)
                if d1:
                    cause = "cwd: a failed in-checkout move (D1)"
                elif rest[0] == "reask" and fresh and len(mc) <= 2:
                    cause = "copied candidate: the mend's session ran <=2 calls"
                else:
                    cause = "rest"
            tally[cause] = tally.get(cause, 0) + 1
            rows.append(f"{name[:34]:34} {role:9} {rnd:7} {' '.join(rest)[:30]:30} {cause}")
    print("\n".join(rows)); print(); [print(f"{n:3} {k}") for k, n in sorted(tally.items(), key=lambda x: -x[1])]
    print(f"{sum(tally.values()):3} total")
    EOF
    cd <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call && python3 -I /tmp/337-survey/stops.py "$PWD" 53830318 6fb91754
Exit: 0
Output:
    305-evidence-leftovers             behaviour 3       never-run                      rest
    304-docs-followups                 builder   1       never-run,part-run             rest
    298-landing-hardening              behaviour 1       never-run                      rest
    298-landing-hardening              behaviour land-1  never-run                      rest
    306-status-seed-groups             behaviour land-1  never-run                      rest
    301-missing-verdict-mends          behaviour land-1  never-run                      rest
    301-missing-verdict-mends          behaviour land-1  reask never-run                rest
    300-evidence-path-placeholder      behaviour 2       never-run                      rest
    294-open-a-waiting-seed-held       builder   2       never-run                      rest
    294-open-a-waiting-seed-held       behaviour 2       never-run                      rest
    296-factory-test-gaps              behaviour 1       never-run                      rest
    296-factory-test-gaps              behaviour land-1  never-run                      rest
    295-docs-and-style-paydown         behaviour 1       never-run                      rest
    295-docs-and-style-paydown         builder   2       never-run                      rest
    295-docs-and-style-paydown         behaviour 2       never-run                      rest
    293-park-module-and-child-env      behaviour 1       never-run                      rest

     46 rest
      4 cwd: a failed in-checkout move (D1)
     50 total

### Call 9

Command:
    cd /tmp/337-survey && python3 - <<'EOF'
    from pathlib import Path
    p = Path("stops.py"); t = p.read_text()
    t = t.replace('''            d1 = False
                for i, x in enumerate(sc):''', '''            d1 = ok_in = away = False
                for i, x in enumerate(sc):
                    args0 = [m.group(1) for m in ev.CD_MOVES_RE.finditer(x["command"])]
                    lines0 = [l for l in x["output"].splitlines() if l.strip()]
                    if args0 and i + 1 < len(sc) and not all(ev._home(a, {own}) for a in args0):
                        if all(ev._home(a, {own}) or ev._inside(a, own) for a in args0):
                            ok_in = ok_in or x["exit"] == 0
                        elif not (lines0 and lines0[-1].startswith(ev.CWD_RESET)):
                            away = True''')
    t = t.replace('''            else:
                    cause = "rest"''', '''            elif ok_in:
                    cause = "a successful in-checkout move (not D1's)"
                elif away:
                    cause = "a move outside, no reset line"
                else:
                    cause = "rest: no move before it"''')
    p.write_text(t)
    EOF
    cd <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call && python3 -I /tmp/337-survey/stops.py "$PWD" 53830318 6fb91754 | tail -6
Exit: 0
Output:
     29 rest: no move before it
     10 a move outside, no reset line
      7 a successful in-checkout move (not D1's)
      4 cwd: a failed in-checkout move (D1)
     50 total

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/337-evidence-cwd-per-call/plan.md"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)
    rep('''renames a never-ran problem to `CITED_COPIED` when the reply is copied (R7–R9). `_home_calls()`
      and a new `_stays_home()` for R1–R3, **held on D1** (below). Docstring: *A copied reply*, and
      the in-checkout paragraph once D1 is answered.''',
    '''renames a never-ran problem to `CITED_COPIED` when the reply is copied (R7–R9). `_home_calls()`
      and a new `_inside()` for R1–R3 as D1 decided: a call that exited non-zero, every move home or
      inside the checkout, leaves the session at home. Docstring: *A copied reply* and *A move inside
      the checkout*.''')
    rep('''- `tests/test_evidence_record.py`: R6's reader test, R7–R9's copied tests; R1–R4's tests once D1
      is answered.''', '''- `tests/test_evidence_record.py`: R6's reader test, R7–R9's copied tests, R1–R4's tests.''')
    rep('''- `tests/fixtures/`: 327's record and reply from `c8015fc5` (R4), held with D1.''',
    '''- `tests/fixtures/evidence-327-behaviour.md` and `evidence-327-behaviour.evidence.md` (new):
      327's reply and record from `c8015fc5`, as committed (R4).''')
    rep('''5. **R1–R5, held on D1.** The survey below shows in-checkout moves that carried, which the spec's
       Design names as the case to escalate on rather than build R1 as written.''',
    '''5. **R1–R5, as D1 decided.** `_inside()` and the rule in `_home_calls()`; 327's fixture.''')
    rep('''Step 5 waits on D1's answer, then the R4 fixture (327's record and reply) and the 41-stop sort.''',
    '''Round 2 built step 5. R1 as built is D1's: only a call that exited non-zero keeps a move inside
    the checkout from carrying; the same move exiting 0 takes the session away as before (305, 322).
    D1 is read as about moves inside the checkout alone, the survey's scope, so a failed move outside
    reads as before (the spec's *Ask first* boundary); raised as a default.''')
    rep('''- R1–R5: held on D1.''', '''- R1, R2: `test_a_failed_call_s_move_inside_the_checkout_moves_nothing`.
    - R3: `test_a_failed_call_s_move_away_still_leaves`.
    - R4: `test_327_s_behaviour_check_reads_as_run`, from the fixtures.
    - R5: the existing tests, unedited, in the gate.''')
    rep('''mend, so sorting them means re-judging each record's runs against the reply that
    answered it. Left for the round after D1, so it is counted against the rule that lands.''',
    '''mend, so each is sorted from its record instead: the run the mend answered (the one before the
    `mend` or `reask` run) and the mend's own session (git reads only):

    | Cause, read from the stopped run | Lines |
    |---|---|
    | A failed call's move inside the checkout, then more calls: what D1 fixes (327 ×2, 308 b3, 309 b1 reask) | 4 |
    | A successful move inside the checkout, then more calls: D1 doesn't touch these | 7 |
    | A move outside the checkout with no reset line, then more calls | 10 |
    | No move before the stop: a citation that ran nowhere, as written or at all | 29 |
    | **Total** | **50** |

    No reask in the window is a copied candidate by its record: every reask session ran at least
    three calls of its own (327's reask ran eight, not the one the intent says), so whether its reply
    repeated the one it replaced can't be told now, the replaced text being gone; from this change on,
    `Replaced:` tells. The 41 the retrospective counts fall inside these 50 by its own rule. So this
    change's `cd` fix explains about one stop in twelve; most never-ran stops are citations of
    commands that ran nowhere, which the copied words now name only where a reply repeats the one it
    replaced.''')
    p.write_text(t, newline="\n")
    EOF
    grep -c "" .sdlc/work/337-evidence-cwd-per-call/plan.md
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 31, in <module>
      File "<stdin>", line 5, in rep
    AssertionError: mend, so sorting them means re-judging each record's runs ag
    113

### Call 11

Command:
    tail -8 .sdlc/work/337-evidence-cwd-per-call/plan.md
Exit: 0
Output:
    ### The window's never-ran stops (spec, Verification)

    The changes closed between the retrospectives of 2026-12-07 and 2026-12-11 hold 50 `never-run`
    lines in their `runs/mend-causes` (the retrospective counts 41 spurious stops, the mend and
    reask of one stop counted by its own rule). Each line's stopped reply was overwritten by its
    mend, so sorting them by cause means re-judging each record's runs against the reply that
    answered it. Left for the round after D1, so it is counted against the rule that lands.

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/337-evidence-cwd-per-call/plan.md"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)
    rep('''renames a never-ran problem to `CITED_COPIED` when the reply is copied (R7–R9). `_home_calls()`
      and a new `_stays_home()` for R1–R3, **held on D1** (below). Docstring: *A copied reply*, and
      the in-checkout paragraph once D1 is answered.''',
    '''renames a never-ran problem to `CITED_COPIED` when the reply is copied (R7–R9). `_home_calls()`
      and a new `_inside()` for R1–R3 as D1 decided: a call that exited non-zero, every move home or
      inside the checkout, leaves the session at home. Docstring: *A copied reply* and *A move inside
      the checkout*.''')
    rep('''- `tests/test_evidence_record.py`: R6's reader test, R7–R9's copied tests; R1–R4's tests once D1
      is answered.''', '''- `tests/test_evidence_record.py`: R6's reader test, R7–R9's copied tests, R1–R4's tests.''')
    rep('''- `tests/fixtures/`: 327's record and reply from `c8015fc5` (R4), held with D1.''',
    '''- `tests/fixtures/evidence-327-behaviour.md` and `evidence-327-behaviour.evidence.md` (new):
      327's reply and record from `c8015fc5`, as committed (R4).''')
    rep('''5. **R1–R5, held on D1.** The survey below shows in-checkout moves that carried, which the spec's
       Design names as the case to escalate on rather than build R1 as written.''',
    '''5. **R1–R5, as D1 decided.** `_inside()` and the rule in `_home_calls()`; 327's fixture.''')
    rep('''Step 5 waits on D1's answer, then the R4 fixture (327's record and reply) and the 41-stop sort.''',
    '''Round 2 built step 5. R1 as built is D1's: only a call that exited non-zero keeps a move inside
    the checkout from carrying; the same move exiting 0 takes the session away as before (305, 322).
    D1 is read as about moves inside the checkout alone, the survey's scope, so a failed move outside
    reads as before (the spec's *Ask first* boundary); raised as a default.''')
    rep('''- R1–R5: held on D1.''', '''- R1, R2: `test_a_failed_call_s_move_inside_the_checkout_moves_nothing`.
    - R3: `test_a_failed_call_s_move_away_still_leaves`.
    - R4: `test_327_s_behaviour_check_reads_as_run`, from the fixtures.
    - R5: the existing tests, unedited, in the gate.''')
    rep('''mend, so sorting them by cause means re-judging each record's runs against the reply that
    answered it. Left for the round after D1, so it is counted against the rule that lands.''',
    '''mend, so each is sorted from its record instead: the run the mend answered (the one before the
    `mend` or `reask` run) and the mend's own session (git reads only):

    | Cause, read from the stopped run | Lines |
    |---|---|
    | A failed call's move inside the checkout, then more calls: what D1 fixes (327 ×2, 308 b3, 309 b1 reask) | 4 |
    | A successful move inside the checkout, then more calls: D1 doesn't touch these | 7 |
    | A move outside the checkout with no reset line, then more calls | 10 |
    | No move before the stop: a citation that ran nowhere, as written or at all | 29 |
    | **Total** | **50** |

    No reask in the window is a copied candidate by its record: every reask session ran at least
    three calls of its own (327's reask ran eight, not the one the intent says), so whether its reply
    repeated the one it replaced can't be told now, the replaced text being gone; from this change on,
    `Replaced:` tells. The 41 the retrospective counts fall inside these 50 by its own rule. So this
    change's `cd` fix explains about one stop in twelve; most never-ran stops are citations of
    commands that ran nowhere, which the copied words now name only where a reply repeats the one it
    replaced.''')
    p.write_text(t, newline="\n")
    EOF
    tail -3 .sdlc/work/337-evidence-cwd-per-call/plan.md
Exit: 0
Output:
    change's `cd` fix explains about one stop in twelve; most never-ran stops are citations of
    commands that ran nowhere, which the copied words now name only where a reply repeats the one it
    replaced.

### Call 13

Command:
    python3 -I - "$PWD" <<'EOF'
    import importlib.util, subprocess, sys
    from pathlib import Path
    root = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("ev", root / "plugins/factory/scripts/evidence.py")
    ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
    def git(*a): return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True).stdout
    for c in git("log", "53830318..6fb91754", "--first-parent", "--format=%H", "--grep=^Close ").split():
        name = git("log", "-1", "--format=%s", c).strip().removeprefix("Close ")
        base = f"{c}^1:.sdlc/work/{name}"
        for path in git("ls-tree", "--name-only", f"{c}^1", f".sdlc/work/{name}/build/").split():
            if not path.endswith(".evidence.md"): continue
            text = git("show", f"{c}^1:{path}")
            calls = ev.read_evidence_record(text)
            for r in ev.record_runs(text):
                if r["task"] in ("reask", "land-reask"):
                    print(name[:30], path.rsplit("/", 1)[1], r["task"], len([x for x in calls if x["run"] == r["run"]]))
    EOF
Exit: 0
Output:
    327-round-selector-runs-script round-1.behaviour.evidence.md reask 8
    313-host-skill-cases round-3.behaviour.evidence.md reask 12
    309-gate-slot-queue round-1.behaviour.evidence.md reask 9
    309-gate-slot-queue round-2.behaviour.evidence.md reask 7
    301-missing-verdict-mends land-1.behaviour.evidence.md land-reask 7

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/337-evidence-cwd-per-call/plan.md"); t = p.read_text()
    old = "every reask session ran at least\nthree calls of its own"
    assert old in t
    p.write_text(t.replace(old, "each of the window's five reask\nsessions ran seven to twelve calls of its own"), newline="\n")
    EOF
    grep -n "five reask" .sdlc/work/337-evidence-cwd-per-call/plan.md
Exit: 0
Output:
    129:No reask in the window is a copied candidate by its record: each of the window's five reask

### Call 15

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 337
Exit: 1
Output:
            code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
            assert code == 0, out
            causes, mended = folder / factory.MEND_CAUSES, folder / factory.MENDED
            assert causes.read_text(encoding="utf-8") == "behaviour land-1 no-record\n"
            code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
            assert out["next"] == "reask", out
            code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
            assert code == 0, out
    >       assert causes.read_text(encoding="utf-8").splitlines() == [
                "behaviour land-1 no-record", "behaviour land-1 reask never-run"
            ]  # fmt: skip
    E       AssertionError: assert ['behaviour l...reask copied'] == ['behaviour l...sk never-run']
    E
    E         At index 1 diff: 'behaviour land-1 reask copied' != 'behaviour land-1 reask never-run'
    E         Use -v to get more diff

    tests/test_land.py:3675: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_landing_mend_records_its_cause_beside_its_line
    1 failed, 5467 passed, 55 skipped in 355.80s (0:05:55)

### Call 16

Command:
    grep -n "^NO_EXIT\|^def _replies" -A14 tests/test_land.py | head -40; sed -n 3670,3685p tests/test_land.py
Exit: 0
Output:
    3497-
    3498-    monkeypatch.setattr(factory, "_claude", fake)
    3499-    return calls
    3500-
        assert causes.read_text(encoding="utf-8") == "behaviour land-1 no-record\n"
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "reask", out
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 0, out
        assert causes.read_text(encoding="utf-8").splitlines() == [
            "behaviour land-1 no-record", "behaviour land-1 reask never-run"
        ]  # fmt: skip
        assert mended.read_text(encoding="utf-8") == "behaviour land-1\nbehaviour land-1 reask\n"


    @needs_uv
    def test_a_landing_mend_is_once_a_role_a_round(tmp_path, capsys, monkeypatch) -> None:
        """109 R3, R10: each role is mended once a landing round; a build round's mend and a
        landing's never use up each other's. An arbiter whose answers can't be read is resumed."""
        root, tree = _landing(tmp_path, capsys)

### Call 17

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_landing_mend_records_its_cause_beside_its_line
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 35.73s

### Call 18

Command:
    uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py tests/test_land.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 25%]
    ........................................................................ [ 33%]
    ........................................................................ [ 42%]
    ........................................................................ [ 50%]
    ........................................................................ [ 59%]
    ........................................................................ [ 67%]
    ........................................................................ [ 76%]
    ........................................................................ [ 84%]
    ........................................................................ [ 93%]
    ........................................................                 [100%]
    848 passed in 147.90s (0:02:27)

### Call 19

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    399 files already formatted

### Call 20

Command:
    grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py
Exit: 0
Output:
    plugins/factory/README.md:436:  after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never written) are `scripts/evidence.py`'s
    plugins/factory/scripts/evidence.py:56:A copied reply (337). A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its
    plugins/factory/scripts/evidence.py:783:# A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.
    docs/REFERENCE.md:1643:`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); t = p.read_text()
    old = """  `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
      after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never written) are `scripts/evidence.py`'s
      docstring."""
    new = """  `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
      after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never
      written) are `scripts/evidence.py`'s docstring."""
    assert old in t
    p.write_text(t.replace(old, new), newline="\n")
    EOF
    sed -n 434,437p plugins/factory/README.md
Exit: 0
Output:
      command is its finding instead. The rules the check applies (a chain's parts,
      `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
      after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never
      written) are `scripts/evidence.py`'s docstring. A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); t = p.read_text()
    old = "  written) are `scripts/evidence.py`'s docstring. A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session\n"
    assert old in t
    p.write_text(t.replace(old, "  written) are `scripts/evidence.py`'s docstring.\n  A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session\n"), newline="\n")
    EOF
    sed -n 434,439p plugins/factory/README.md; git diff --stat
Exit: 0
Output:
      command is its finding instead. The rules the check applies (a chain's parts,
      `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
      after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never
      written) are `scripts/evidence.py`'s docstring.
      A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session
      that tool instead: each agent that runs commands lists both, the check reads both alike, and
     docs/REFERENCE.md                   |   5 +-
     plugins/factory/README.md           |   5 +-
     plugins/factory/scripts/evidence.py | 174 ++++++++++++++++++++++++++++---
     plugins/factory/scripts/factory.py  |  26 ++++-
     scripts/factory_records.py          |   2 +-
     tests/test_evidence_record.py       | 199 ++++++++++++++++++++++++++++++++++++
     tests/test_factory_agent.py         |  55 ++++++++++
     tests/test_land.py                  |   3 +-
     tests/test_modules.py               |   5 +-
     9 files changed, 445 insertions(+), 29 deletions(-)

### Call 23

Command:
    grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py
Exit: 0
Output:
    plugins/factory/README.md:436:  after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never
    docs/REFERENCE.md:1643:`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,
    plugins/factory/scripts/evidence.py:56:A copied reply (337). A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its
    plugins/factory/scripts/evidence.py:783:# A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.

