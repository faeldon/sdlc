# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f1443210-ae39-4524-b767-ddd3b8eabf1b
Task: build

### Call 1

Command:
    ls .sdlc/work/292-evidence-module && cat .sdlc/work/292-evidence-module/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    uv run --group dev pytest -q -m portable
    ```
    This is what CI's Windows job runs. It is healthy when all of it passes, `test_modules.py` and `test_windows.py` included.

    ```bash
    git grep -nE '^(def |class )?(session_calls|evidence_problems|cited_commands|command_parts|write_evidence_record)\b' -- plugins/factory/scripts/factory.py
    ```
    This is healthy when it prints nothing.

    A person's check, not a requirement's: run one factory build on a small Tier 1 change after this lands, and see a builder report's evidence judged and its record written, `build/round-1.evidence.md` with `<redacted>` where a credential shap

    **Boundaries.**
    - **Always:** move code verbatim but for its binding prefixes; keep every name, signature, wording and record shape; keep `evidence_problems()` the one judge.
    - **Ask first:** adding `plugins/factory/scripts/evidence.py` to `[review] sensitive`; adding a row for it in `docs/CONTRIBUTING.md`'s file table, which today lists `landing.py` alone of the factory's modules; any rename.
    - **Never:** change a refusal's words, the record format, the redaction shapes or the mend causes; copy an evidence name into `factory_records.py`; split the other modules M30 names in this change.

    ?? .sdlc/work/292-evidence-module/
    685f11b1 Close 291-hold-until-dependencies-land
    239ace64 Build can open a change and hold it until what it depends on lands
    65a6a712 Close 289-landing-lands-first-time

### Call 2

Command:
    F=plugins/factory/scripts/factory.py && wc -l $F && grep -nE '^(def |class |[A-Z_]+ *=|_Names|landing|run_state|autopilot|import|from)' $F | head -120
Exit: 0
Output:
    397:DECIDED = " → decided: "
    400:DECIDED_AUTOPILOT = " → decided by autopilot: "
    402:LOOK_SEEN = "seen"
    405:SUPERSEDES_RE = re.compile(r"^\(supersedes (D\d+)\)\s*(.+)$")
    406:SUPERSEDED = " → superseded by "
    410:OPTION_RE = re.compile(r"^\s+- OPTION:\s*(.+?)\s+—\s+(.+?)\s*$")
    411:WHY_RE = re.compile(r"^\s+- WHY:\s*(.+?)\s*$")
    416:SETTLED_RE = re.compile(r"^\s*- SETTLED:\s*(D\d+):\s*(.+?)\s*$")
    417:CONFIRM_RE = re.compile(r"^\s*- CONFIRM:\s*(D\d+):\s*(.+?)\s*$")
    418:ESCALATED_RE = re.compile(r"^\s*- ESCALATED:\s*(D\d+):\s*(.+?)\s*$")
    423:REASON_RE = re.compile(r"^\s*- ESCALATED:\s*([^\s:]+):\s*(.+?)\s*$")
    424:REASON_KINDS = ("gate", "look")
    428:WRAPPED_RE = re.compile(r"^(\s*)(?:`(- .*)`|(- )`(.*)`)\s*$")
    429:LOOK_SOURCE_RE = re.compile(r"^approver round (\d+)$")
    430:SETTLED = " → settled by the approver: "
    432:KEPT_ANSWER = "the assumed default, confirmed"
    434:BUILT_RE = re.compile(r"^\s*- BUILT:\s*(D\d+)\b")
    437:VERSION_RE = re.compile(r"^(.*\S) @ (\S+)$")
    439:VERSION_LINE_RE = re.compile(r"^\s*- VERSION:\s*(D\d+):\s*(.+?)\s*$")
    442:NOTES_HEAD = """\

### Call 3

Command:
    cat tests/test_modules.py && sed -n 1,80p plugins/factory/scripts/landing.py
Exit: 0
Output:
        "_step_merge",
        "_step_verify",
        "_step_measure",
        "_step_archive",
        "_step_remove_folder",
        "_step_tell_issues",
        "_step_record",
        "_step_remove_worktree",
        "_step_delete_branch",
        "_step_push",
        "_step_cleanup",
        "_close_target",
        "_close_refusals",
        "_close_preview",
        "_close_steps",
        "_run_close_steps",
    }

    ...
    </persisted-output>

### Call 4

Command:
    F=plugins/factory/scripts/factory.py && sed -n 1,104p $F | head -5; sed -n 130,140p $F; sed -n 350,362p $F
Exit: 0
Output:
    # The registry: each command declares its own parser and its adapter, beside its handler, with
    # `@command`, and `main` builds the parsers from it (`_parser()`) and runs the adapter it names, so
    # adding or changing a command never edits `main`. `HELP_ORDER` pins the order `--help` lists them
    # in; a command it doesn't name follows, in the order it registered. A copy of these is in each of
    # `sdlc.py` and `factory.py`, which never imports the other, pinned by a test.
    class UsageError(Exception):
        """A command line the parser took but an adapter refuses: `main` prints it as the parser's own
    # What a builder report and a behaviour check end with: each command its claims rest on
    # (`$ <command>`), checked against the session's own record of it (`evidence_problems()`, 244),
    # never against the reply's own `exit:` lines: with no record the script can trust, the reply is a
    # stop naming the record (280).
    EVIDENCE = "## Evidence"
    # An `exit: <n>` line, as an echoed exit prints it (`ECHO_EXIT_RE`): a note may follow the code
    # after a space, and an `exit:` with no code is no exit (232). `sdlc.py`'s `EVIDENCE_EXIT_RE` is
    # the same pattern, pinned by `tests/test_modules.py` (244 R11).
    EXIT_RE = re.compile(r"^\s*exit:\s*(-?\d+)(?:\s.*)?$")
    # The reviewers whose replies owe evidence too: the ones that run the change.
    RUNS_THE_CHANGE = ("behaviour",)
    # The gate, the base branch's `[commands] check`, which this script runs on each build before any
    # reviewer, into `build/round-<N>.gate.md`: its first line the latest attempt's verdict, then one

### Call 5

Command:
    F=plugins/factory/scripts/factory.py && grep -nE '^(def |class |[A-Za-z_]+ *[:=])' $F | awk -F: '$1>2200 && $1<2900 || $1>6650 && $1<6820'
Exit: 0
Output:
    2718:CITED_PART_RUN = "it ran only as part of"
    2719:CITED_RED_RUN = "its last run exited"
    2722:FILE_READERS = ("cat", "head", "tail")
    2723:READ_NOT_RUN = (
    2728:def _reads_a_file(command: str) -> bool:
    2743:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    2820:def write_evidence_record(
    2847:NO_DECISION = (
    2853:def read_decision(folder: Path, exhausted: bool = False) -> tuple[str | None, str | None]:
    2875:def restart_path(folder: Path, n: int) -> Path:
    2879:def read_restart_words(folder: Path, ident: str) -> str | None:
    2889:def read_restarts(folder: Path) -> tuple[list[dict], list[str]]:
    6660:def _stream(stdout: str) -> tuple[list[str], list[dict]]:
    6700:EXIT_CODE_RE = re.compile(r"^Exit code (-?\d+)$")
    6703:ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")
    6706:def _result_text(content: object) -> str:
    6719:def session_calls(stdout: str) -> list[dict] | None:
    6763:def _read_result(call: dict, block: dict) -> None:
    6787:def agent_env(root: Path) -> dict[str, str]:
    6798:def _claude(

### Call 6

Command:
    cat > /tmp/names292.txt <<'EOF'
    EVIDENCE EXIT_RE RUNS_THE_CHANGE EVIDENCE_ROLES UNRECORDED EVIDENCE_TAIL EVIDENCE_WIDTH EVIDENCE_INDENT EVIDENCE_NOTE REPLY_RE RECORD_EXIT_RE REDACTED SECRET_NAME SECRET_SHAPES _redacted redacted_calls _record_evidence _note_unrecorded unrecorded evidence_record _indented evidence_run_text read_evidence_record write_evidence_record _command_key HEREDOC_RE _still_open cited_commands command_parts _pipefail _piped _part_exit _part_run NEGATED _expected_run _flipped EVIDENCE_NO_SECTION EVIDENCE_CITES_NOTHING EVIDENCE_NO_RECORD CITED_NEVER_RAN CITED_NO_EXIT CITED_PART_RUN CITED_RED_RUN FILE_READERS READ_NOT_RUN _reads_a_file evidence_problems EXIT_CODE_RE ECHO_EXIT_RE _result_text session_calls _read_result
    EOF
    python3 - <<'EOF'
    import re,pathlib,subprocess
    names=open('/tmp/names292.txt').read().split()
    files=subprocess.run(['git','ls-files','*.py'],capture_output=True,text=True).stdout.split()
    for f in files:
        src=pathlib.Path(f).read_text()
        lines=src.splitlines()
        for n in names:
            hits=[i+1 for i,l in enumerate(lines) if re.search(r'(?<![\w.])'+re.escape(n)+r'\b',l) or re.search(r'\bfactory\.'+re.escape(n)+r'\b',l)]
            if f.endswith('factory.py') and 'plugins' in f:
                hits=[h for h in hits if not (2270<=h<=2845 or 6698<=h<=6785 or 350<=h<=360)]
            if hits: print(f, n, hits[:40])
    EOF
Exit: 0
Output:
    tests/test_evidence_record.py write_evidence_record [192, 502]
    tests/test_evidence_record.py _command_key [295]
    tests/test_evidence_record.py cited_commands [864, 872, 876, 877]
    tests/test_evidence_record.py command_parts [680]
    tests/test_evidence_record.py _part_exit [814]
    tests/test_evidence_record.py READ_NOT_RUN [716]
    tests/test_evidence_record.py evidence_problems [5, 362, 366, 378, 399, 412, 418, 490, 503, 632, 639]
    tests/test_evidence_record.py session_calls [4, 86, 112, 115, 124, 125, 126, 133, 157]
    tests/test_factory_agent.py EVIDENCE [19, 1587, 1748]
    tests/test_factory_agent.py write_evidence_record [1725]
    tests/test_factory_agent.py evidence_problems [1740]
    tests/test_factory_gate.py EVIDENCE [20, 664]
    tests/test_factory_loop.py EVIDENCE [18, 2177, 2212]
    tests/test_findings.py EVIDENCE [619, 639, 651, 657]
    tests/test_indicators.py unrecorded [296]
    tests/test_land.py RUNS_THE_CHANGE [1766]
    tests/test_metrics.py unrecorded [498, 512, 1492]
    tests/test_modules.py EXIT_RE [1037, 1040]
    tests/test_retro.py unrecorded [2224, 2252, 2482, 2654, 2683, 2697, 3804, 3808, 3819]
    tests/train_driver.py RUNS_THE_CHANGE [42]

### Call 7

Command:
    python3 - <<'EOF'
    import re,pathlib,subprocess
    names=open('/tmp/names292.txt').read().split()
    files=subprocess.run(['git','ls-files','tests/*.py','plugins/*.py'],capture_output=True,text=True).stdout.split()
    pat=re.compile(r'(\w+)\.('+'|'.join(map(re.escape,names))+r')\b')
    pat2=re.compile(r'setattr\(\s*(\w+(?:\.\w+)?)\s*,\s*"('+'|'.join(map(re.escape,names))+r')"')
    pat3=re.compile(r'import (.*)')
    for f in files:
        for i,l in enumerate(pathlib.Path(f).read_text().splitlines(),1):
            for m in pat.finditer(l):
                print(f"{f}:{i}: {m.group(0)}")
            for m in pat2.finditer(l):
                print(f"{f}:{i}: SETATTR {m.group(0)}")
    EOF
    grep -n "from factory_helpers import\|^from\|^import" tests/test_evidence_record.py tests/test_decision_alternatives.py tests/test_factory_gate.py tests/test_factory_loop.py tests/test_findings.py tests/test_factory_agent.py | head -40
Exit: 0
Output:
    tests/test_factory_agent.py:18:from factory_helpers import (
    tests/test_factory_agent.py:1443:    from factory_helpers import _fixed, _gate, _gate_config
    tests/test_factory_loop.py:8:from __future__ import annotations
    tests/test_factory_loop.py:10:import copy
    tests/test_factory_loop.py:11:import inspect
    tests/test_factory_loop.py:12:import re
    tests/test_factory_loop.py:13:from pathlib import Path
    tests/test_factory_loop.py:15:import pytest
    tests/test_factory_loop.py:16:from factory_helpers import (
    tests/test_findings.py:4:from __future__ import annotations
    tests/test_findings.py:6:import importlib.util
    tests/test_findings.py:7:import json
    tests/test_findings.py:8:import subprocess
    tests/test_findings.py:9:from pathlib import Path
    tests/test_findings.py:11:import pytest
    tests/test_factory_gate.py:8:from __future__ import annotations
    tests/test_factory_gate.py:10:import json
    tests/test_factory_gate.py:11:import os
    tests/test_factory_gate.py:12:import re
    tests/test_factory_gate.py:13:import subprocess

### Call 8

Command:
    sed -n 85,145p tests/factory_helpers.py; grep -n "^factory\|^sdlc\|_load\b\|def _load" tests/factory_helpers.py | head
Exit: 0
Output:
        `write_evidence_record()` from the calls the reply says it ran (`said_calls()`), as `agent`
        writes one from a real session: a reply filed by hand is judged on its record, since 280
        judges no reply without one. A reply that owes no record is left as it is."""
        folder = next(p for p in reply.parents if p.parent.name == "work")
        record = factory.evidence_record(folder, reply)
        if record is None:
            return
        root = folder.parents[2]
        if record.is_file():
            record.unlink()
        text = reply.read_text(encoding="utf-8") if text is None else text
        factory.write_evidence_record(root, folder, reply, "s-test", "build", said_calls(text))


    def _verified(root: Path, n: int, kept: list[str] = (), dropped: list[str] = ()) -> None:
        """The arbiter's answer for round `n`: each `role: change` kept, or dropped with a reason."""
        folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    19:def _load(name: str, path: Path):
    26:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    27:sdlc = _load("sdlc_for_factory", ROOT / "scripts" / "sdlc.py")

### Call 9

Command:
    F=plugins/factory/scripts/factory.py && grep -n "_Names\|spec_from_file_location\|^landing\|^run_state\|^autopilot\|def _load" $F; grep -nw "evidence" $F | grep -v '^\S*:\s*#' | head -40
Exit: 0
Output:
    2441:    """Every call an evidence record holds, oldest first, as `{"run", "command", "exit", "why",
    2715:EVIDENCE_NO_RECORD = "evidence record"
    2744:    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): the one judge.
    2830:        raise OSError(f"{target.relative_to(folder).as_posix()} has no evidence record")
    4388:    evidence = (m.group(1) + (f":{m.group(2)}" if m.group(2) else "")) if m else where
    4392:             f"Evidence: {evidence}", f"Class: {item['role']} review, {which} {item['round']}",
    4555:    "build/*.evidence.md",
    6316:    "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
    6358:        "mend": {"evidence": "problems", "verdict": "", "decision": "", "confirm": "problems",
    6623:    the arbiter. A behaviour check owing evidence runs afresh instead."""
    7282:        f"only the builder and {', '.join(RUNS_THE_CHANGE)} owe evidence; a reviewer, the approver "
    7325:    ("holds no VERDICT", "verdict-lines"), (EVIDENCE_NO_SECTION, "no-evidence"),
    7326:    (EVIDENCE_CITES_NOTHING, "no-evidence"), (EVIDENCE_NO_RECORD, "no-record"),
    7359:    """The evidence mend's prompt for the reply at `where`, naming every problem found in it
    7362:        "mend", "evidence", problems="; ".join(p for p in problems if p.startswith(where))
    7621:    the run's figures in `runs/costs.jsonl`, and, for a reply that owes evidence
    7622:    (`EVIDENCE_ROLES`), its evidence record (`write_evidence_record()`), with the records ledger's
    7810:        out["evidence"] = _record_evidence(root, folder, target, session, task, calls)
    8684:def on_paths(evidence: str, paths: list[str] | None) -> bool | None:
    8689:    where = (evidence.split() or [""])[0].split(":", 1)[0].strip("`").rstrip("/")

### Call 10

Command:
    F=plugins/factory/scripts/factory.py && sed -n 10100,10170p $F; sed -n 4380,4395p $F; sed -n 8680,8700p $F; sed -n 6795,6850p $F
Exit: 0
Output:
        the file."""
        lines = reply.splitlines()
        if role in REVIEWERS:
            return any(map(VERDICT_RE.match, lines))
        if role == "approver":
            return any(map(CHECKS_RE.match if task == "land-checks" else DECISION_RE.match, lines))
        if role == "arbiter":
            return any(KEPT_RE.match(line) or DROPPED_RE.match(line) for line in lines)
        if role in ("spec-writer", "intent-writer"):
            return any(line.rstrip("\r\n") == "---" for line in lines)
        if role == "autopilot-planner":
            return any(re.match(r"^\s*(- WAVE:|NONE\s*$)", line) for line in lines)
        return EVIDENCE in [line.strip() for line in lines]


    def purpose_of(
        task: str, role: str, rnd: int | None, first: int, land: int | None, earlier: list[dict]
    ) -> str:
        """What a run of `task` for `role` is for, one of `PURPOSES`: a `rerun` when a row `earlier`
        in the change's `costs.jsonl` ran the same `RERUNNABLE` task for the same role in the same

### Call 11

Command:
    F=plugins/factory/scripts/factory.py && sed -n 7265,7335p $F; sed -n 7800,7815p $F; grep -n "^def _placeholders\|^def _own_folder\|^def vouched\|^def _vouch\b\|^def _vouch(" $F
Exit: 0
Output:
        # The directions and answers the prompt carried, recorded for the round the reply went to,
        # so the session is never sent them again (273 R3); words written mid-session wait.
        sent = state.get("directing") or []
        m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
        if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent
        # What the session ran, from its own stream, beside the reply that owes evidence for it: a
        # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
        if role in EVIDENCE_ROLES and evidence_record(folder, target) is not None:
            out["evidence"] = _record_evidence(root, folder, target, session, task, calls)
        if mending:
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
    4576:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    4604:def vouched(root: Path, folder: Path, path: Path) -> bool:
    4615:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    4891:def _placeholders(text: str, root: Path) -> str:
    5016:def _own_folder(text: str, name: str) -> str:

### Call 12

Command:
    grep -n "SCRIPTS\|landing.py\|autopilot.py" tests/test_windows.py | head; python3 - <<'EOF'
    import re
    names=[n for n in open('/tmp/names292.txt').read().split() if n[0].islower() or n[0]=='_']
    for f in ['AGENTS.md','plugins/factory/README.md','docs/CONTRIBUTING.md','docs/REFERENCE.md','README.md','docs/FEATURES.md','docs/PROCESS.md','.sdlc/REVIEW.md','.sdlc/SDLC.md']:
        t=open(f).read()
        for n in names:
            for m in re.finditer(r'(?<![\w.])'+re.escape(n)+r'\(\)',t):
                print(f,n,t[:m.start()].count('\n')+1)
    EOF
    grep -n "Shown, not said\|landing.py\|autopilot.py" plugins/factory/README.md
Exit: 0
Output:
    24:SCRIPTS = [
    32:    REPO / "plugins" / "factory" / "scripts" / "landing.py",
    196:@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
    207:@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
    230:@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
    336:    for script in SCRIPTS:
    AGENTS.md unrecorded 383
    AGENTS.md evidence_problems 380
    AGENTS.md session_calls 381
    plugins/factory/README.md command_parts 363
    plugins/factory/README.md session_calls 354
    351:- **Shown, not said.** Every builder report, resolver report and behaviour check ends with
    913:`scripts/autopilot.py`, loaded and bound the same way, so `[review] sensitive` can name it too.
    916:the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and

### Call 13

Command:
    sed -n 20,40p tests/test_windows.py; sed -n 345,380p plugins/factory/README.md; sed -n 900,925p plugins/factory/README.md
Exit: 0
Output:
    on its own, so it reads the register and the `Close` commits' trailers with copies of `sdlc.py`'s
    parsing, pinned by tests. For `fresh`, `upgrade`, landing, the seed path (`config`, `status
    --json`, `new` and `sync`) and autopilot (`new`, `status --json`, `config`) alone it runs the `sdlc.py` of its own version, beside it (`sdlc-path`: the clone's, or
    the cache's), so ship, base, upgrade, new and close have one implementation; another version is
    refused.

    Autopilot's own code (`autopilot`, its state, its loop, its holds and its budgets) lives in
    `scripts/autopilot.py`, loaded and bound the same way, so `[review] sensitive` can name it too.

    The landing's own code (`land`, `land-check`, `train`, `resolve` and `land-verdicts`, the one place
    the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    binds to a live view of its own names; its docstring says where the line between the two falls.
    It is apart so a repo's `[review] sensitive` can name it, as this one's does, without naming the
    whole script: a change to the landing is reviewed in depth, a change elsewhere in `factory.py`
    needn't be.

    ## License

    MIT. The agents adapt material from [Agent Skills](https://github.com/addyosmani/agent-skills) by
    Addy Osmani, under MIT: see `NOTICE`. The loop's shape is the idea behind zazencodes' "Software

### Call 14

Command:
    grep -rn "README" tests/*.py | grep -i factory | head -30; sed -n 376,386p AGENTS.md
Exit: 0
Output:
    tests/test_factory_depth.py:647:        [README_KEPT, "src/a.py:1: rename it"],
    tests/test_factory_depth.py:663:    config = '[review]\nsensitive = ["src/"]\n\n[docs]\ncontext = ["README.md"]\n'
    tests/test_factory_depth.py:664:    root = _docs_run(tmp_path, capsys, [README_KEPT], rounds=3, config=config)
    tests/test_factory_depth.py:672:    root = _docs_run(tmp_path / "a", capsys, [README_KEPT])
    tests/test_factory_depth.py:681:    root = _docs_run(tmp_path, capsys, [README_KEPT])
    tests/test_factory_depth.py:682:    _docs_rework(root, capsys, "README.md")
    tests/test_factory_depth.py:694:    root = _docs_run(tmp_path, capsys, [README_KEPT])
    tests/test_factory_depth.py:695:    _docs_rework(root, capsys, "README.md")
    tests/test_factory_depth.py:696:    _review(root, 3, "docs", "VERDICT: CHANGES", "README.md:2: and say it twice")
    clock only for a park (`now`, which its caller may give): a host's check exiting the base branch's
    `[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops; `STEPS` and the factory README's
    table bound every step. A builder report and a behaviour check end with `## Evidence`, citing
    the commands their claims rest on, which `evidence_problems()` alone judges against the record
    `agent` writes from the session's own stream (`session_calls()`, `build/*.evidence.md`, vouched),
    never the reply's own `exit:` lines; with no record it can trust, or one whose latest run couldn't
    be written (`runs/unrecorded`, `unrecorded()`), its evidence fails; a reply whose evidence fails,
    holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    `decision_preamble()`), a READY decision that leaves an open default it may not carry to the landing
    (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`; a `-

### Call 15

Command:
    grep -n "AGENTS\|README" tests/test_evidence_record.py tests/test_factory_docs.py tests/test_factory_agent.py tests/test_feature_map.py | head -30; grep -rn "pipefail\|redacted\|unrecorded\|Shown, not said\|session_calls\|command_parts" tests/*.py | grep -i "readme\|agents\|text\b\|in agents\|in readme\|doc" | head -20
Exit: 0
Output:
    tests/test_factory_docs.py:191:        ("", (("AGENTS.md", "Run tests/test_a.py.\n"),), "tests/test_a.py", True),
    tests/test_factory_docs.py:192:        ("", (("AGENTS.md", "Run test_a.py.\n"),), "tests/unit/test_a.py", True),
    tests/test_factory_docs.py:254:        '[docs]\ncontext = ["AGENTS.md", "CLAUDE.md"]\nreviewed = ["site/"]\n',
    tests/test_factory_docs.py:255:        ("AGENTS.md", "intro\nsee src/old.py for it\n"),
    tests/test_factory_docs.py:263:    assert text.startswith(" Docs: AGENTS.md, site/a.md.")
    tests/test_factory_docs.py:264:    assert "AGENTS.md:2 names src/old.py, renamed to src/new.py" in text
    tests/test_factory_docs.py:299:        for line in (ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").splitlines()
    tests/test_factory_docs.py:315:    text = _read("AGENTS.md")
    tests/test_factory_docs.py:322:    """264 R15: the factory README's account of a stopped run, its `stop` row and its
    tests/test_factory_docs.py:324:    lines = (ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").splitlines()
    tests/test_factory_agent.py:474:    (tree / "README.md").write_text("the change's line\n", encoding="utf-8")
    tests/test_factory_agent.py:477:    (root / "README.md").write_text("main's line\n", encoding="utf-8")
    tests/test_factory_agent.py:480:    assert out["conflicted"] == ["README.md"], out
    tests/test_factory_agent.py:483:    (tree / "README.md").write_text("main's line, and the change's\n", encoding="utf-8")
    tests/test_evidence_record.py:86:    calls = factory.session_calls(STREAM.read_text(encoding="utf-8"))
    tests/test_evidence_record.py:289:    text = factory.evidence_run_text(1, "s", "build", factory.redacted_calls(calls))
    tests/test_evidence_record.py:396:    assert "build/round-1.md: no evidence record: the ledger is locked" in unrecorded.read_text(
    tests/test_evidence_record.py:411:    assert "round-1.md" not in unrecorded.read_text(encoding="utf-8")
    tests/test_retro.py:2654:    assert agents["unrecorded"] == 0
    tests/test_retro.py:2697:    assert agents["unrecorded"] == 1

### Call 16

Command:
    sed -n 290,320p tests/test_factory_docs.py; sed -n 2130,2145p tests/test_factory_loop.py; grep -rln "plugins.*factory.*README\|README = ROOT" tests/ | xargs grep -n "redacted\|pipefail\|evidence\|Evidence" | grep -v "^tests/test_evidence_record" | head -20
Exit: 0
Output:
    tests/test_factory_depth.py:1:"""A run's depth, set by risk, the evidence a builder report and a behaviour check owe, the copies
    tests/test_factory_depth.py:262:    """280: a builder report with no evidence record stops the run naming the record, whatever
    tests/test_factory_depth.py:265:    _report(root, 1, "Built.\n\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n")
    tests/test_factory_depth.py:269:        "build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it "
    tests/test_factory_depth.py:282:    244 every agent whose reply ends with `## Evidence` cites each command exactly as it ran it,
    tests/test_factory_depth.py:290:        if "with `## Evidence`" in text:
    tests/test_factory_depth.py:304:def test_only_the_newest_report_owes_evidence(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:307:    _report(root, 1, "Built before evidence was asked for.\n")
    tests/test_factory_depth.py:314:def test_the_behaviour_check_owes_evidence_too(tmp_path, capsys) -> None:
    tests/test_prompts.py:280:    problems = ["reviews/round-1/verified.md: C2 answered twice", "build/round-1.md: no evidence",
    tests/test_prompts.py:290:    problems = ["build/round-1.md: no evidence",
    tests/test_prompts.py:465:    "land-reask-evidence": lambda c: _land_reask(c, "behaviour"),
    tests/test_prompts.py:479:    "land-mend-evidence": lambda c: _land_mend(c, "behaviour"),
    tests/test_prompts.py:540:    "The script can't accept your evidence",
    tests/test_prompts.py:668:    part = "## evidence\n" if name == "mend" else "## clean\n"
    tests/test_prompts.py:669:    _doctored(tmp_path, monkeypatch, name, part, "## evidences\n")
    tests/test_prompts.py:702:    edit nothing, answer `FIX: ALREADY MADE`, and prove it under `## Evidence`."""
    tests/test_prompts.py:707:    assert "FIX: ALREADY MADE" in told and "## Evidence" in told, told
    tests/test_autopilot.py:1554:        return 0, ["Built.\n\n## Evidence\n\n$ true\nexit: 0\n"], None, None
    tests/test_autopilot.py:1869:    "## Evidence\n\n$ true\nexit: 0\n"

### Call 17

Command:
    uv run --group dev pytest --collect-only -q 2>&1 | tail -2
Exit: 0
Output:
    4843 tests collected in 4.07s

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path('tests/test_modules.py'); s=p.read_text()
    def rep(a,b,count=1):
        global s
        assert s.count(a)==count,(a,s.count(a)); s=s.replace(a,b)
    rep('AUTOPILOT_PY = ROOT / "plugins" / "factory" / "scripts" / "autopilot.py"\n',
     'AUTOPILOT_PY = ROOT / "plugins" / "factory" / "scripts" / "autopilot.py"\nEVIDENCE_PY = ROOT / "plugins" / "factory" / "scripts" / "evidence.py"\n')
    rep('''# 171 R7: `verdicts` and the records it writes''','''# 292 R1: the evidence check: the session's calls read from its stream, the record `agent` writes,
    # its redaction, a reply's citations, the refusals' words and `evidence_problems()`'s judgement.
    EVIDENCE_NAMES = {
        "EVIDENCE", "EXIT_RE", "RUNS_THE_CHANGE", "EVIDENCE_ROLES", "UNRECORDED",
        "EVIDENCE_TAIL", "EVIDENCE_WIDTH", "EVIDENCE_INDENT", "EVIDENCE_NOTE",
        "REPLY_RE", "RECORD_EXIT_RE", "REDACTED", "SECRET_NAME", "SECRET_SHAPES",
        "_redacted", "redacted_calls", "_record_evidence", "_note_unrecorded", "unrecorded",
        "evidence_record", "_indented", "evidence_run_text", "read_evidence_record",
        "write_evidence_record",
        "_command_key", "HEREDOC_RE", "_still_open", "cited_commands", "command_parts",
        "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
        "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
        "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN", "CITED_RED_RUN",
        "FILE_READERS", "READ_NOT_RUN", "_reads_a_file", "evidence_problems",
        "EXIT_CODE_RE", "ECHO_EXIT_RE", "_result_text", "session_calls", "_read_result",
    }  # fmt: skip

    # 171 R7: `verdicts` and the records it writes''')
    rep('''        [RUN_STATE_PY, AUTOPILOT_PY],
            id="landing",''','''        [RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY],
            id="landing",''')
    rep('''        [LANDING_PY],
            id="run_state",''','''        [LANDING_PY, AUTOPILOT_PY, EVIDENCE_PY],
            id="run_state",''')
    rep('''        [LANDING_PY, RUN_STATE_PY],
            id="autopilot",
        ),
    ]''','''        [LANDING_PY, RUN_STATE_PY, EVIDENCE_PY],
            id="autopilot",
        ),
        pytest.param(
            FACTORY_PY,
            EVIDENCE_PY,
            "evidence",
            "factory",
            EVIDENCE_NAMES,
            [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY],
            id="evidence",
        ),
    ]''')
    rep('''        pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
        ],
    )
    def test_the_named_code''','''        pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
            pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
        ],
    )
    def test_the_named_code''')
    rep('''def test_run_state_defines_no_constant''','''def test_the_evidence_lives_in_evidence() -> None:
        """292 R1, by its own name: every evidence name is `evidence.py`'s, and `factory.py` keeps
        none of them."""
        test_the_named_code_lives_in_its_module(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES)


    # 292 R4: the only `factory.<name>` the evidence module reaches: the records ledger, the
    # placeholders and the folder-naming, each `factory.py`'s one implementation.
    EVIDENCE_REACHES = {"vouched", "_vouch", "_placeholders", "_own_folder"}


    def test_evidence_reaches_only_its_named_factory_names() -> None:
        """292 R4: the module runs no process and loads nothing: it imports neither `subprocess` nor
        `importlib`, and of `factory.py` it reaches the four names `EVIDENCE_REACHES` holds, no
        other."""
        tree = _tree(EVIDENCE_PY)
        imported = {
            alias.name.split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.Import | ast.ImportFrom)
            for alias in node.names
        } | {(n.module or "").split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        assert not imported & {"subprocess", "importlib"}, imported
        assert not {"subprocess", "importlib"} & _named(tree), "the module names no process or loader"
        reached = _reached(tree, "factory")
        assert reached == EVIDENCE_REACHES, f"it reaches {sorted(reached - EVIDENCE_REACHES)}"


    def test_the_evidence_docstring_holds_the_rules() -> None:
        """292 R9: the module's docstring is the evidence rules' contract: the section and its
        citations, the record's redaction, a pipe's exit, the negation, the note of a record never
        written, and who runs the change."""
        doc = " ".join((ast.get_docstring(_tree(EVIDENCE_PY)) or "").split())
        rules = ("## Evidence", "$ <command>", "<redacted>", "pipefail", "`! `", "runs/unrecorded",
                 "RUNS_THE_CHANGE")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc]
        assert not missing, f"evidence.py's docstring lacks {missing}"


    def test_the_docs_point_to_the_evidence_module() -> None:
        """292 R10: the factory README and AGENTS.md name `evidence.py` and leave its rules to its
        docstring: neither names a function it defines but `evidence_problems()`."""
        functions = set(_functions(_tree(EVIDENCE_PY))) - {"evidence_problems"}
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
            text = path.read_text(encoding="utf-8")
            assert "evidence.py" in text, f"{path.name} doesn't name evidence.py"
            named = sorted(f for f in functions if re.search(rf"(?<![\\w.]){re.escape(f)}\\(\\)", text))
            assert not named, f"{path.name} names {named}: leave them to evidence.py's docstring"


    def test_run_state_defines_no_constant''')
    rep('''    assert factory.autopilot.factory.__dict__ is vars(factory)
    ''','''    assert factory.autopilot.factory.__dict__ is vars(factory)
        assert factory.evidence.factory.__dict__ is vars(factory)
    ''')
    rep('''        pytest.param(AUTOPILOT_PY, "factory", id="autopilot"),
        ],
    )
    def test_the_modules_read_nothing''','''        pytest.param(AUTOPILOT_PY, "factory", id="autopilot"),
            pytest.param(EVIDENCE_PY, "factory", id="evidence"),
        ],
    )
    def test_the_modules_read_nothing''')
    rep('''    "path", [FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY], ids=lambda p: p.name''',
    '''    "path", [FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY], ids=lambda p: p.name''')
    rep('''    """244 R11: core's `EVIDENCE_EXIT_RE` and the factory's `EXIT_RE` are one pattern, the code
        a group, a note after it allowed."""
        want = r"^\\s*exit:\\s*(-?\\d+)(?:\\s.*)?$"
        assert _pattern(FACTORY_PY, "EXIT_RE") == want''','''    """244 R11: core's `EVIDENCE_EXIT_RE` and the factory's `EXIT_RE` are one pattern, the code
        a group, a note after it allowed; the factory's lives in `evidence.py` (292 R7)."""
        want = r"^\\s*exit:\\s*(-?\\d+)(?:\\s.*)?$"
        assert _pattern(EVIDENCE_PY, "EXIT_RE") == want''')
    p.write_text(s)
    EOF
    grep -n 'rf"(?<!' tests/test_modules.py
Exit: 0
Output:
    394:        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))

### Call 19

Command:
    uv run --group dev ruff format tests/test_modules.py && uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -20
Exit: 0
Output:
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/292-evidence-module/plugins/factory/scripts/evidence.py'

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_named_code_lives_in_its_module[evidence]
    FAILED tests/test_modules.py::test_the_evidence_lives_in_evidence - Assertion...
    FAILED tests/test_modules.py::test_evidence_reaches_only_its_named_factory_names
    FAILED tests/test_modules.py::test_the_evidence_docstring_holds_the_rules - F...
    FAILED tests/test_modules.py::test_the_docs_point_to_the_evidence_module - Fi...
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[run_state]
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[autopilot]
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[evidence]
    FAILED tests/test_modules.py::test_the_modules_are_loaded_by_path[evidence]
    FAILED tests/test_modules.py::test_the_modules_are_bound_live - AttributeErro...
    FAILED tests/test_modules.py::test_the_modules_read_nothing_while_loading[evidence]
    FAILED tests/test_modules.py::test_the_factory_never_loads_sdlc_py[evidence.py]
    FAILED tests/test_modules.py::test_the_exit_rule_is_one_rule - FileNotFoundEr...
    14 failed, 67 passed in 5.12s

### Call 20

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    def test_the_mend_markers_are_the_evidence_wordings() -> None:
        """292 R6: `mend_causes()` reads each evidence refusal's words from `evidence.py` itself, so
        the wording lives in one place: each of `MEND_MARKERS`' evidence markers is the module's
        object."""
        names = ("EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
                 "READ_NOT_RUN", "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN",
                 "CITED_RED_RUN")  # fmt: skip
        markers = [marker for marker, _ in factory.MEND_MARKERS]
        for name in names:
            wording = getattr(factory.evidence, name)
            assert any(marker is wording for marker in markers), name
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_mend_markers_are_the_evidence_wordings 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_mend_markers_are_the_evidence_wordings
    1 failed in 0.09s

### Call 21

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    fp=Path('plugins/factory/scripts/factory.py')
    L=fp.read_text().split('\n')  # L[i] is line i+1
    def rng(a,b): return L[a-1:b]
    assert L[349].startswith('# What a builder report') and L[359].startswith('RUNS_THE_CHANGE'), (L[349],L[359])
    assert L[2269].startswith('# The evidence record') and L[2843]=='    return path' and L[2846].startswith('NO_DECISION')
    assert L[6697].startswith('# A Bash call') and L[6783].startswith('            call.update(exit=None') and L[6786].startswith('def agent_env')
    words=rng(350,360); b1=rng(2270,2844); b2=rng(6698,6784)
    body='\n'.join(words)+'\n\n\n'+'\n'.join(b1)+'\n\n\n'+'\n'.join(b2)+'\n'
    for n in ('vouched','_vouch','_placeholders','_own_folder'):
        body=re.sub(r'(?<![\w.`])'+n+r'\(', 'factory.'+n+'(', body)
    head='''"""The factory's evidence check (292): DOCSTRING_TBD"""

    from __future__ import annotations

    import json
    import re
    import shlex
    from pathlib import Path

    # `factory.py`'s own names, bound by its loader to a live view of them: never read while loading.
    factory = None


    '''
    Path('plugins/factory/scripts/evidence.py').write_text(head+body)
    # cut from factory.py, bottom first; 6698..6786 (drop the two trailing blanks), 2270..2846, 350..360
    del L[6697:6786]
    del L[2269:2846]
    del L[349:360]
    fp.write_text('\n'.join(L))
    EOF
    grep -n "factory\.\|^import\|^from" plugins/factory/scripts/evidence.py; sed -n 340,356p plugins/factory/scripts/factory.py
Exit: 0
Output:
    589:    if before and not factory.vouched(root, folder, path):
    596:    run = factory._placeholders(factory._own_folder(told, folder.name), root)
    598:    factory._vouch(root, folder, path, text)
    # `move` edits `spec.md` (`move_spec()`), and the spec itself is the record of it.
    MOVE_ANSWER_RE = re.compile(r"^move (R\d+) to verification\b", re.I)
    # A requirement's first line in `## Requirements`: a list marker and `**` may come before `R<n>.`.
    REQ_ITEM_RE = re.compile(r"^(\s*(?:\d+\.\s+|[-*]\s+)?(\*\*)?(R\d+)\.(?(2)\*\*)?)\s*(.*)$")
    # A line that starts another item, any list marker or a requirement's id, ending the one before.
    ITEM_START_RE = re.compile(r"^\s*(?:\d+\.\s|[-*]\s|(?:\*\*)?R\d+\.)")
    # A Markdown heading of any level, which ends an item too.
    HEADING_LINE_RE = re.compile(r"^ {0,3}#{1,6}(?:\s|$)")
    MOVED = "Moved to Verification by D"
    MOVED_LINE_RE = re.compile(r"^- R\d+ \(moved by D\d+\), ")
    # The gate, the base branch's `[commands] check`, which this script runs on each build before any
    # reviewer, into `build/round-<N>.gate.md`: its first line the latest attempt's verdict, then one
    # `## Attempt <k>` section each. A red gate sends the builder back at most `GATE_FIXES` times a
    # round; one more red is a stop. A fix never counts as a round, which stays a reviewed one.
    GATE_TIMEOUT = 30 * 60
    # The longest a gate or `check` waits for a slot before giving up (222 R12): a gate past it parks
    # on the slot, a check exits 1. Two gates' worth, so a wait behind one full gate never parks.

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    fp=Path('plugins/factory/scripts/factory.py'); s=fp.read_text()
    names='''class _Names:
        """This module's own names, read when landing.py or run_state.py uses them, so a test's
        stand-in reaches it. The factory's own, as `sdlc.py`'s is its: the factory never imports
        `sdlc.py`."""

        def __init__(self, names: dict) -> None:
            self.__dict__ = names


    '''
    assert s.count(names)==1
    s=s.replace(names,'')
    anchor='from urllib.parse import urlparse\n'
    new=anchor+'''

    class _Names:
        """This module's own names, read when evidence.py, landing.py, run_state.py or autopilot.py
        uses them, so a test's stand-in reaches it. The factory's own, as `sdlc.py`'s is its: the
        factory never imports `sdlc.py`."""

        def __init__(self, names: dict) -> None:
            self.__dict__ = names


    def _load_evidence():
        """`evidence.py`, beside this file: the evidence check (292), its docstring the rules, kept
        apart so a change to it needn't reopen this whole file. Loaded by path, never imported, and
        bound to a live view of this module's globals as `factory`. Loaded here, before any other
        name, since this module reads its words while it loads (`MEND_MARKERS`); it reads nothing of
        this module's while it loads, so the names defined below reach it by the time it runs."""
        spec = importlib.util.spec_from_file_location(
            "factory_evidence", Path(__file__).resolve().parent / "evidence.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.factory = _Names(globals())
        return mod


    evidence = _load_evidence()
    '''
    assert s.count(anchor)==1
    s=s.replace(anchor,new)
    fp.write_text(s)
    EOF
    grep -n "^from urllib" -A3 plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    131:from urllib.parse import urlparse
    132-
    133-
    134-class _Names:

### Call 23

Command:
    python3 - <<'EOF'
    import re
    names=open('/tmp/names292.txt').read().split()
    for i,l in enumerate(open('plugins/factory/scripts/factory.py').read().splitlines(),1):
        for n in names:
            if re.search(r'(?<![\w.`])'+re.escape(n)+r'\b(?!`)',l) and not l.lstrip().startswith('#'):
                print(i,n,l.strip()[:110])
    EOF
Exit: 0
Output:
    6167 session_calls calls = session_calls(done.stdout or "")
    6193 EVIDENCE return EVIDENCE in [line.strip() for line in lines]
    6623 RUNS_THE_CHANGE if role in RUNS_THE_CHANGE:
    6632 RUNS_THE_CHANGE f"only the builder and {', '.join(RUNS_THE_CHANGE)} owe evidence; a reviewer, the approver "
    6675 EVIDENCE_NO_SECTION ("holds no VERDICT", "verdict-lines"), (EVIDENCE_NO_SECTION, "no-evidence"),
    6676 EVIDENCE_CITES_NOTHING (EVIDENCE_CITES_NOTHING, "no-evidence"), (EVIDENCE_NO_RECORD, "no-record"),
    6676 EVIDENCE_NO_RECORD (EVIDENCE_CITES_NOTHING, "no-evidence"), (EVIDENCE_NO_RECORD, "no-record"),
    6677 CITED_NEVER_RAN (READ_NOT_RUN, "read-cited"), (CITED_NEVER_RAN, "never-run"), (CITED_NO_EXIT, "no-exit"),
    6677 CITED_NO_EXIT (READ_NOT_RUN, "read-cited"), (CITED_NEVER_RAN, "never-run"), (CITED_NO_EXIT, "no-exit"),
    6677 READ_NOT_RUN (READ_NOT_RUN, "read-cited"), (CITED_NEVER_RAN, "never-run"), (CITED_NO_EXIT, "no-exit"),
    6678 CITED_PART_RUN (CITED_PART_RUN, "part-run"), (CITED_RED_RUN, "red-run"),
    6678 CITED_RED_RUN (CITED_PART_RUN, "part-run"), (CITED_RED_RUN, "red-run"),
    7159 EVIDENCE_ROLES if role in EVIDENCE_ROLES and evidence_record(folder, target) is not None:
    7159 evidence_record if role in EVIDENCE_ROLES and evidence_record(folder, target) is not None:
    7160 _record_evidence out["evidence"] = _record_evidence(root, folder, target, session, task, calls)

### Call 24

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    fp=Path('plugins/factory/scripts/factory.py'); L=fp.read_text().split('\n')
    names=open('/tmp/names292.txt').read().split()
    for ln in (6167,6193,6623,6632,6675,6676,6677,6678,7159,7160):
        l=L[ln-1]
        for n in names:
            l=re.sub(r'(?<![\w.`])'+re.escape(n)+r'\b(?!`)','evidence.'+n,l)
        L[ln-1]=l
    # rename the two locals
    s='\n'.join(L)
    old1='''    evidence = (m.group(1) + (f":{m.group(2)}" if m.group(2) else "")) if m else where'''
    assert s.count(old1)==1; s=s.replace(old1,old1.replace('    evidence =','    cited ='))
    old2='''             f"Evidence: {evidence}", f"Class'''
    assert s.count(old2)==1; s=s.replace(old2,old2.replace('{evidence}','{cited}'))
    old3='''def on_paths(evidence: str, paths: list[str] | None) -> bool | None:'''
    assert s.count(old3)==1; s=s.replace(old3,old3.replace('evidence:','said:'))
    old4='''    where = (evidence.split() or [""])[0]'''
    assert s.count(old4)==1; s=s.replace(old4,old4.replace('(evidence.split','(said.split'))
    fp.write_text(s)
    EOF
    grep -n "def on_paths" -A6 plugins/factory/scripts/factory.py; grep -rn "on_paths(" plugins/factory/scripts/*.py tests/*.py | grep "evidence=" ; uv run --group dev ruff check plugins/factory/scripts/ && uv run --group dev ruff format plugins/factory/scripts/
Exit: 1
Output:
    6630 |         )  # fmt: skip
    6631 |     return (
    6632 |         f"only the builder and {', '.join(evidence.RUNS_THE_CHANGE)} owe evidence; a reviewer, the approver "
         |                                                                                                     ^^^^^^^^^
    6633 |         "and the arbiter are mended to answer in their shape"
    6634 |     )
         |

    E501 Line too long (120 > 100)
        --> plugins/factory/scripts/factory.py:6677:101
         |
    6675 |     ("holds no VERDICT", "verdict-lines"), (evidence.EVIDENCE_NO_SECTION, "no-evidence"),
    6676 |     (evidence.EVIDENCE_CITES_NOTHING, "no-evidence"), (evidence.EVIDENCE_NO_RECORD, "no-record"),
    6677 |     (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_NEVER_RAN, "never-run"), (evidence.CITED_NO_EXIT, "no-exit"),
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^
    6678 |     (evidence.CITED_PART_RUN, "part-run"), (evidence.CITED_RED_RUN, "red-run"),
    6679 | )  # fmt: skip
         |

    Found 3 errors.

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    fp=Path('plugins/factory/scripts/factory.py'); s=fp.read_text()
    a='''        f"only the builder and {', '.join(evidence.RUNS_THE_CHANGE)} owe evidence; a reviewer, the approver "
            "and the arbiter are mended to answer in their shape"'''
    b='''        f"only the builder and {', '.join(evidence.RUNS_THE_CHANGE)} owe evidence; a reviewer, "
            "the approver and the arbiter are mended to answer in their shape"'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_NEVER_RAN, "never-run"), (evidence.CITED_NO_EXIT, "no-exit"),
        (evidence.CITED_PART_RUN, "part-run"), (evidence.CITED_RED_RUN, "red-run"),'''
    b='''    (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_NEVER_RAN, "never-run"),
        (evidence.CITED_NO_EXIT, "no-exit"), (evidence.CITED_PART_RUN, "part-run"),
        (evidence.CITED_RED_RUN, "red-run"),'''
    assert s.count(a)==1; s=s.replace(a,b)
    fp.write_text(s)
    fp=Path('plugins/factory/scripts/evidence.py'); s=fp.read_text()
    a='''            lines.append(factory._placeholders(factory._own_folder(f"{rel}: {' '.join(why.split())}",
                                                       folder.name), root))  # fmt: skip'''
    b='''            said = factory._own_folder(f"{rel}: {' '.join(why.split())}", folder.name)
                lines.append(factory._placeholders(said, root))'''
    assert s.count(a)==1; s=s.replace(a,b)
    fp.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ tests/ && uv run --group dev ruff format plugins/factory/scripts/ tests/
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    144 files left unchanged
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 26

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    names=open('/tmp/names292.txt').read().split()
    pat=re.compile(r'\bfactory\.('+'|'.join(map(re.escape,sorted(names,key=len,reverse=True)))+r')\b')
    for f in ['plugins/factory/scripts/landing.py','plugins/factory/scripts/run_state.py','tests/factory_helpers.py','tests/test_evidence_record.py','tests/test_factory_agent.py','tests/test_land.py','tests/train_driver.py']:
        p=Path(f); s=p.read_text()
        s2,n=pat.subn(r'factory.evidence.\1',s)
        p.write_text(s2); print(f,n)
    EOF
    git diff --stat; uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
        --> tests/test_land.py:1766:101
         |
    1764 | def _verdict(role: str, verdict: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    1765 |     lines = [f"VERDICT: {verdict}", *(f"- CHANGE: {c}" for c in changes)]
    1766 |     evidence = "\n## Evidence\n$ true\nexit: 0\n" if role in factory.evidence.RUNS_THE_CHANGE else ""
         |                                                                                                     ^
    1767 |     return "\n".join(lines) + "\n" + evidence
         |

    E501 Line too long (101 > 100)
      --> tests/train_driver.py:42:101
       |
    40 |     change."""
    41 |     lines = [f"VERDICT: {says}", *(f"- CHANGE: {c}" for c in changes)]
    42 |     evidence = "\n## Evidence\n$ true\nexit: 0\n" if role in factory.evidence.RUNS_THE_CHANGE else ""
       |                                                                                                     ^
    43 |     return "\n".join(lines) + "\n" + evidence
       |

    Found 9 errors.

### Call 27

Command:
    uv run --group dev ruff format . 2>/dev/null; uv run --group dev ruff check . 2>&1 | grep -- "-->"
Exit: 0
Output:
    4 files reformatted, 374 files left unchanged
        --> plugins/factory/scripts/landing.py:3647:101

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path('plugins/factory/scripts/landing.py'); s=p.read_text()
    a='''    own = (*factory.RESOLVE_RECORDS, marker.relative_to(folder), report, record, factory.evidence.UNRECORDED,
               LAND_RESOLUTION)  # fmt: skip'''
    b='''    own = (*factory.RESOLVE_RECORDS, marker.relative_to(folder), report, record,
               factory.evidence.UNRECORDED, LAND_RESOLUTION)  # fmt: skip'''
    assert s.count(a)==1; p.write_text(s.replace(a,b))
    EOF
    uv run --group dev ruff check . 2>&1 | tail -1; git diff --stat -- tests/test_evidence_record.py tests/test_land.py tests/train_driver.py tests/test_factory_agent.py
Exit: 0
Output:
    All checks passed!
     tests/test_evidence_record.py | 125 +++++++++++++++++++++++++-----------------
     tests/test_factory_agent.py   |   6 +-
     tests/test_land.py            |   4 +-
     tests/train_driver.py         |   4 +-
     4 files changed, 86 insertions(+), 53 deletions(-)

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path('plugins/factory/scripts/evidence.py'); s=p.read_text()
    a='"""The factory\'s evidence check (292): DOCSTRING_TBD"""'
    b='''"""The factory's evidence check (292): the rules a reply's `## Evidence` is judged by, said once.

    Every builder report, resolver report and behaviour check (`EVIDENCE_ROLES`, the reviewers that
    run the change being `RUNS_THE_CHANGE`) ends with `## Evidence`: each command its claims rest on,
    cited as `$ <command>`, exactly as it ran it (`cited_commands()`). The agent never copies an exit
    or output, and the reply's own `exit:` lines and copied output are never read (244).

    The record. After each run, `agent` reads every Bash call the session ran itself from its own
    `stream-json` stream (`session_calls()`, the only reader of its `tool_use` and `tool_result`
    entries; a sub-agent's calls left out) into the reply's evidence record, `build/<kind>-<n>.evidence.md`
    or `build/<kind>-<n>.<role>.evidence.md` (`evidence_record()`): one `## Run <k>` section a run,
    appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
    none: run in the background, refused, no result) and its output's last `EVIDENCE_TAIL` (20) lines.
    Each credential shape it holds (a private key block, a token, an `Authorization:<redacted>
    a `NAME=value` whose name holds a secret's word) is written as `<redacted>` (`SECRET_SHAPES`), in
    the command and in all of the output before the tail is cut; a record is committed, so a secret in
    it would be in history for good. Each version of the record is vouched for in the records ledger
    before it is written (`factory._vouch()`), and a record the script didn't write is never added to.

    The judgement (`evidence_problems()`, the one judge). Each citation is checked against the
    record's latest run of that exact command, runs of whitespace aside, an echoed exit
    (`; echo "exit: $?"`) dropped and a credential redacted as the record redacts it: one never run,
    one whose last run has no exit, and, for the builder and the resolver, one that exited non-zero, is
    a problem naming the command, and its mend names each. A `$ ` line no call ran but a call printed
    is copied output, not a citation. For a role in `RUNS_THE_CHANGE` the behaviour check's failing
    command is its finding, never a stop. A file read never run (one `cat`, `head`, `tail` or
    `sed -n`) is refused in words saying a file read with the Read tool is no command (278).

    Parts of a call (249, 263). A citation no call ran whole counts as run when it is one stage of a
    `|` pipeline or one command of a `;`, `&&` or `||` chain in a call that ran (`command_parts()`,
    quotes respected; a substitution, subshell, heredoc or background `&` never split), but for the
    builder and the resolver only where that call's exit is the part's own: the last stage of the last
    command, or of any command in a trailing `&&` run when the call exited 0, so `pytest … | tail`
    never passes a failed pytest, and its refusal says to run it unpiped or after `set -o pipefail`,
    under which every stage is read as the last. A citation is judged by its latest run, whole or as a
    part whose exit the call tells, so a green `fix && X` clears an earlier red `X`.

    Multi-line citations (263). A citation whose quote or heredoc is still open at a line's end, or
    whose line ends in `\\\\`, reads on through the lines after it, as the shell would.

    Negation (255). A citation led by `! ` expects the command after it to exit non-zero, run bare or
    negated, so a check that something is gone passes when nothing matches and fails while a match
    remains; one never run still fails.

    No record, no judgement (280). A reply with no record the script can trust (none there, one it
    didn't write, or one whose latest run couldn't be written, which `agent` notes in
    `runs/unrecorded`, `UNRECORDED`) is never judged on its own lines: its evidence is one problem
    naming the record.

    The refusals' words (`EVIDENCE_NO_SECTION`, `CITED_NEVER_RAN` and their kin) live here once;
    `factory.py`'s `mend_causes()` reads them back as each mend's cause (290).

    The line with `factory.py`. This module is loaded by path and bound to a live view of `factory.py`'s
    names as `factory`, reading none while it loads. It runs no process: of `factory.py` it reaches the
    records ledger (`vouched()`, `_vouch()`), `_placeholders()` and `_own_folder()` alone, so each stays
    one implementation there. The mend, its prompts and its causes stay in `factory.py`.
    """'''
    assert s.count(a)==1; p.write_text(s.replace(a,b))
    EOF
    uv run --group dev ruff check plugins/factory/scripts/evidence.py 2>&1 | tail -3
Exit: 0
Output:
       |

    Found 1 error.

### Call 30

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py 2>&1 | grep -B2 -A6 "^E\|-->"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (103 > 100)
      --> plugins/factory/scripts/evidence.py:10:101
       |
     8 | The record. After each run, `agent` reads every Bash call the session ran itself from its own
     9 | `stream-json` stream (`session_calls()`, the only reader of its `tool_use` and `tool_result`
    10 | entries; a sub-agent's calls left out) into the reply's evidence record, `build/<kind>-<n>.evidence.md`
       |                                                                                                     ^^^
    11 | or `build/<kind>-<n>.<role>.evidence.md` (`evidence_record()`): one `## Run <k>` section a run,

### Call 31

Command:
    uv run --group dev ruff check . && uv run --group dev pytest -q tests/test_modules.py tests/test_evidence_record.py 2>&1 | tail -6
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    E           assert 'evidence.py' in '# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **man...he idea behind zazencodes\' "Software\nFactory for Claude Code"; no text of it is u

    tests/test_modules.py:393: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_docs_point_to_the_evidence_module - As...
    1 failed, 115 passed in 27.26s

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path('plugins/factory/README.md'); s=p.read_text()
    start=s.index('- **Shown, not said.** Every builder report')
    end=s.index('  A verdict or decision that\n  follows prose', start) if '  A verdict or decision that\n  follows prose' in s else None
    print(repr(s[start:start+50]))
    seg_end=s.index("its own lines: its evidence is a problem naming the record. ", start)+len("its own lines: its evidence is a problem naming the record. ")
    old=s[start:seg_end]
    new='''- **Shown, not said.** Every builder report, resolver report and behaviour check ends with
      `## Evidence`: each command its claims rest on, cited as `$ <command>`, exactly as it ran it.
      The agent never copies an exit or output: after each run, `agent` writes every Bash call the
      session ran, from its own stream, into the reply's evidence record (`build/round-<N>.evidence.md`
      and its kin), credentials redacted and vouched for in the records ledger, and the script checks
      each citation against that record (`evidence_problems()`), never the reply's own lines. A
      citation that fails the check is a stop, and its mend names each one. The rules the check
      applies (a chain's parts, `set -o pipefail`, a `! ` citation, a record never written) are
      `scripts/evidence.py`'s docstring. '''
    s=s[:start]+new+s[seg_end:]
    p.write_text(s)
    EOF
    sed -n 349,372p plugins/factory/README.md
Exit: 0
Output:
      The agent never copies an exit or output: after each run, `agent` writes every Bash call the
      session ran, from its own stream, into the reply's evidence record (`build/round-<N>.evidence.md`
      and its kin), credentials redacted and vouched for in the records ledger, and the script checks
      each citation against that record (`evidence_problems()`), never the reply's own lines. A
      citation that fails the check is a stop, and its mend names each one. The rules the check
      applies (a chain's parts, `set -o pipefail`, a `! ` citation, a record never written) are
      `scripts/evidence.py`'s docstring. A verdict or decision that
      follows prose is read where it stands (`opening()`). A reply without its evidence, or holding
      answers the script can't read (verdict or decision lines that disagree, none of them first, or
      an arbiter's answers in another shape), goes back to the agent that wrote it once a round, a
      landing round included, and its new reply is written over the old; a second stops the run.
      `agent` files the last of a session's replies that holds its answer, so a background task's
      notice answered after a verdict never replaces it. The gate
      itself is the script's, so "the gate passes" is never taken on an agent's word.
    - **Depth follows risk.** With `[review] sensitive` set in the base branch's
      `.sdlc/config.toml`, a diff touching none of those paths runs the light depth (`[light]` below);
      one touching any runs the full depth, and a run never lightens. With no list, every run is full.
      Unless you set `[light] reviewers` yourself, the light rounds add the behaviour reviewer at
      either tier, the check every landing runs first, and a Tier 2's add the test reviewer too, which
      reads the tests against the spec's numbered requirements, each only when the full depth runs it:

### Call 33

Command:
    grep -n "runs/unrecorded\|unrecorded()" AGENTS.md; uv run --group dev pytest -q tests/test_modules.py::test_the_docs_point_to_the_evidence_module tests/test_feature_map.py tests/test_factory_docs.py tests/test_nothing_local.py 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .................................................                        [100%]
    49 passed in 7.75s

### Call 34

Command:
    uv run --group dev pytest -q -n auto tests/test_windows.py tests/test_modules.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_land.py tests/test_factory_depth.py tests/test_factory_loop.py tests/test_prompts.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 95%]
    ....................................                                     [100%]
    828 passed in 75.24s (0:01:15)

### Call 35

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 292
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/292-evidence-module/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 36

Command:
    ! git grep -nE '^(def |class )?(session_calls|evidence_problems|cited_commands|command_parts|write_evidence_record)\b' -- plugins/factory/scripts/factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 37

Command:
    grep -n "sensitive" -A6 .sdlc/config.toml | head -12
Exit: 0
Output:
    30:sensitive = [
    31-  ".claude-plugin/",
    32-  ".claude/settings.json",
    33-  "scripts/trackers/",
    34-  "check.sh",
    35-  ".github/workflows/",
    36-  "scripts/closing.py",

### Call 38

Command:
    sed -n 36,45p .sdlc/config.toml
Exit: 0
Output:
      "scripts/closing.py",
      "plugins/factory/scripts/landing.py",
      "plugins/factory/scripts/autopilot.py",
    ]
    # What setup copies into a host: a revert here never reaches a host that already ran setup.
    irreversible = ["defaults/", "templates/"]

    [release]
    # The plugins' version lives in their manifests and in pyproject.toml, bumped together: sdlc and
    # the optional sdlc-factory always release as one version.

### Call 39

Command:
    uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_evidence_record.py tests/test_windows.py tests/test_factory_agent.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 27%]
    ........................................................................ [ 40%]
    ........................................................................ [ 54%]
    ........................................................................ [ 68%]
    ........................................................................ [ 81%]
    ........................................................................ [ 95%]
    .......................                                                  [100%]
    527 passed in 44.65s

### Call 40

Command:
    git status --short
Exit: 0
Output:
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M tests/factory_helpers.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_windows.py
     M tests/train_driver.py
    ?? .sdlc/work/292-evidence-module/
    ?? plugins/factory/scripts/evidence.py

