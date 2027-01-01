# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6b2b3c61-f094-4c67-8eb1-796217b40fda
Task: build

### Call 1

Command:
    ls .sdlc/work/839-gate-records-hide-what-they-should && cat .sdlc/work/839-gate-records-hide-what-they-should/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
       leaves the record's own lines alone, and vouches for the result only when the record was vouched for
       before. Where an attempt's output starts inside a private key, everything up to the key's end is
       hidden. Files a person wrote, such as the intent, are not searched for these: rewriting a person's
       words is another decision.
    4. **Keep a landing's bisect honest.** `tests/failed_gate.py` reads failing test names from a red
       record, and a run where none of them exists counts as a pass. A half-hidden name would make the
       wrong change look at fault, so a name holding `<redacted>` names nothing and the whole check runs.
       The README says the same for a host's own `bisect_check`.
    5. **Tests.** For each record, on a pass and on a fail: a pattern and a fake credential are absent,
       and the record is still vouched for and read back the same. A key longer than the cut is hidden.
       The two corrected shapes. Cleaning twice. A change's own `factory.toml` is ignored. An older record
       is refused, then cleaned, then accepted. The bisect runs the whole check on a hidden name. One test
       lists the places that write command output into a change's folder, so a new one can't skip the
       cleaner.
    6. **Docs.** What `[evidence] redact` covers, in the factory README and in REFERENCE.md's part on the
       hand gate.
    ?? .sdlc/work/
    3dcb5903b Close 817-a-landing-records-what-made-it-ask
    700b96ee4 A landing records what made it ask, and drops the git reads it never uses
    1c8807811 Close 818-retro-skill-says-only-what-misleads

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py scripts/*.py tests/failed_gate.py && cat plugins/factory/scripts/evidence.py
Exit: 0
Output:
        1893 scripts/register_github.py
       10092 scripts/retro.py
        5034 scripts/run_records.py
       19065 scripts/sdlc.py
         269 scripts/updates.py
         502 scripts/upstream.py
         129 tests/failed_gate.py
       89130 total
    """The factory's evidence record (292, 642): what each agent session that builds or runs the change
    ran, written by the script from its own stream, and the one judgement made on it, said once.

    The record is written for the reviewers and the person (642). A builder report, a resolver report
    and a behaviour check (the reviewers that run the change, `RUNS_THE_CHANGE`; with the two,
    `EVIDENCE_ROLES`) each end with `## Evidence`: prose saying what was run and what it showed, which
    the script never parses. The code and test reviewers and the approver read the record beside the
    report, and a claim it contradicts is their finding, never a stop.

    The record. After each run, `agent` reads every shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`,
    ...
    </persisted-output>

### Call 3

Command:
    grep -n "redact\|REDACTED\|SECRET_\|_evidence_table\|forbidden_lines\|def cmd_defuse\|_accept_attempt\|Fallback:" plugins/factory/scripts/*.py scripts/*.py | grep -v "^plugins/factory/scripts/evidence.py"
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:7530:            new = _host_redacted(new, root)
    plugins/factory/scripts/factory.py:7534:    left = forbidden_lines(folder, root)
    plugins/factory/scripts/factory.py:8415:# `run()`), read into a fallback's `Fallback:` line (600).
    plugins/factory/scripts/factory.py:8858:        said += f"Fallback: {reason}\n"
    plugins/factory/scripts/factory.py:8915:    names it as `remote`; a fallback's ends them with `Fallback: <why>`, the remote's own reason
    plugins/factory/scripts/factory.py:13238:    # nor one the host's `[evidence] redact` names, as its record writes it (`_host_redacted()`).
    plugins/factory/scripts/factory.py:13239:    reply = _host_redacted(_placeholders(_own_folder(reply, folder.name), root), root)
    plugins/factory/scripts/factory.py:13309:    if task == "approve" and (lines := forbidden_lines(folder, root)):
    plugins/factory/scripts/factory.py:13457:    reply = _host_redacted(_placeholders(reply, main), main)
    plugins/factory/scripts/factory.py:14042:            out, why = _accept_attempt(root, folder, build, _accept_by(), cpus)
    plugins/factory/scripts/factory.py:14081:    """What `_accept_attempt()` passes `sdlc.py accept` as `--base`, for the checks' `SDLC_BASE`
    plugins/factory/scripts/factory.py:14102:def _accept_attempt(
    plugins/factory/scripts/factory.py:15449:    reply = _host_redacted(_placeholders(reply, main), main)
    plugins/factory/scripts/landing.py:2996:    accept` does (`factory._accept_attempt()`), and record the `PASS` or `FAIL` attempt on
    plugins/factory/scripts/landing.py:3051:            found, why = factory._accept_attempt(
    plugins/factory/scripts/train.py:2631:    (`factory.forbidden_lines()`: a home path, a change cited by its bare number, a term of the
    plugins/factory/scripts/train.py:2642:    in_folders = [f"{f.name}/{line}" for f in folders for line in factory.forbidden_lines(f, root)]
    plugins/factory/scripts/train.py:2659:    or isn't UTF-8, is skipped, as `factory.forbidden_lines()` skips one. When git can't list the
    plugins/factory/scripts/trial.py:842:        reply = factory._host_redacted(
    scripts/run_records.py:3310:# A check's line in `LAND_ACCEPT` (`factory.py`'s `_accept_attempt()`): its name, how it ended,

### Call 4

Command:
    grep -n "REDACTED\|SECRET_\|def \|redact" plugins/factory/scripts/evidence.py | head -80; sed -n 1,80p plugins/factory/scripts/evidence.py
Exit: 0
Output:
    The judgement (`_judged()`, the one judge, whose problems' words `evidence_problems()` gives). It
    reads the record alone, never the reply's lines (642). A reply with no record the script can trust
    (none there, one it didn't write, or one whose latest run couldn't be written, `runs/unrecorded`)
    is one problem naming the record (280). Past that, a behaviour check's latest run (563), or any run
    of a builder's or a resolver's record (642 R3), must hold a call that started and gave an exit,
    whatever the exit; else it is one problem, `RAN_NOTHING`. A failing command is a reviewer's
    finding, never a stop. The problems' words (`EVIDENCE_NO_RECORD`, `RAN_NOTHING`) live here once;
    `factory.py`'s `mend_causes()` reads them back as each mend's cause (290).

    The line with `factory.py`. This module is loaded by path and bound to a live view of `factory.py`'s
    names as `factory`, reading none while it loads. It runs no process: of `factory.py` it reaches the
    records ledger (`vouched()`, `_vouch()`), `_placeholders()`, `_own_folder()` and
    `evidence_redact()` alone, so each stays one implementation there. The mend, its prompts and its
    causes stay in `factory.py`.
    """

    from __future__ import annotations

    import contextlib
    import hashlib

### Call 5

Command:
    sed -n 120,200p plugins/factory/scripts/evidence.py; sed -n 720,765p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        factory._vouch(root, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path


    # The shell tools a session may be given (330): `Bash`, or `PowerShell` where it is the primary
    # shell on Windows. Each call of either is read by the same rules, and a record never says which.
    SHELL_TOOLS = ("Bash", "PowerShell")
    # A shell call's failure as Claude Code's stream gives it: its result's first line, when the
    # result is an error (`tests/fixtures/stream-bash-calls.jsonl`, `eval-trace-no-git.jsonl`).
    EXIT_CODE_RE = re.compile(r"^Exit code (-?\d+)$")
    # The habit of echoing a command's exit (`; echo "exit: $?"`, either quote, any spacing), which
    # makes the whole call exit 0: such a call's exit is the last `exit:` line it printed (244 R3).
    ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")


    def _result_text(content: object) -> str:
        """A `tool_result`'s content as text: a string as it is, a list of blocks as its text blocks
        joined by a newline, anything else empty."""

### Call 6

Command:
    sed -n 1330,1385p plugins/factory/scripts/factory.py; sed -n 7440,7545p plugins/factory/scripts/factory.py
Exit: 0
Output:
        for rel in sorted({line.rsplit(":", 1)[0] for line in forbidden_lines(folder, root)}):
            path = folder / rel
            text = path.read_text(encoding="utf-8")
            new = _defused(_own_folder(text, folder.name), root)
            if evidence.evidence_record(folder, path) is not None:
                new = _host_redacted(new, root)
            if new != text:
                path.write_text(new, encoding="utf-8", newline="\n")
                changed.append(rel)
        left = forbidden_lines(folder, root)
        return emit({"change": folder.name, "changed": changed, "left": left}, 1 if left else 0)


    @command(
        "defuse",
        "rewrite the refused shapes in a change's records",
        arg("id"),
    )
    def cli_defuse(root: Path, args) -> int:
        return cmd_defuse(root, args.id)

### Call 7

Command:
    sed -n 8400,8440p plugins/factory/scripts/factory.py; sed -n 8780,8960p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # How often `park --wait` reads the record again, in seconds.
    PARK_POLL = 5


    @command(
        "park",
        "wait out a parked change's retry, or clear a park past its deadline",
        arg("id"),
        exclusive(
            arg("--wait", action="store_true", help="until its retry or deadline; writes nothing"),
            arg(
                "--clear",
                action="store_true",
                help=f"remove an expired {run_records.PARKED.as_posix()}",
            ),
            required=True,
        ),
    )
    def cli_park(root: Path, args) -> int:

### Call 8

Command:
    grep -n "GATE_TAIL\|def _add_attempt\|_add_attempt(\|ACCEPT_TAIL\|_placeholders(out\|_placeholders(output" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:566:GATE_TAIL = 80
    plugins/factory/scripts/factory.py:7019:        attempt, why = _add_attempt(root, folder, path, "GATE", "PASS", lines, tail)
    plugins/factory/scripts/factory.py:7028:def _add_attempt(
    plugins/factory/scripts/factory.py:7038:        f"Last {GATE_TAIL} lines of its output:\n\n{tail}"
    plugins/factory/scripts/factory.py:8828:    output = _placeholders(output, root)
    plugins/factory/scripts/factory.py:8831:    tail = "".join(f"    {line}\n" for line in output.rstrip().splitlines()[-GATE_TAIL:])
    plugins/factory/scripts/factory.py:8864:    attempt, why = _add_attempt(root, folder, path, head, verdict, lines, tail)
    plugins/factory/scripts/factory.py:14137:        lines += [f"    {line}\n" for line in output[-GATE_TAIL:]] or ["    (no output)\n"]
    plugins/factory/scripts/landing.py:4668:        f"Last {factory.GATE_TAIL} lines of its output:\n\n"
    plugins/factory/scripts/train.py:2422:        f"Tree: unchanged\n\nLast {factory.GATE_TAIL} lines of its output:\n\n"
    plugins/factory/scripts/train.py:2709:        f"Last {factory.GATE_TAIL} lines of its output:\n\n"
    scripts/sdlc.py:5087:GATE_TAIL = 80
    scripts/sdlc.py:6756:    tail = "".join(f"    {line}\n" for line in output.rstrip().splitlines()[-GATE_TAIL:])
    scripts/sdlc.py:6764:        f"Last {GATE_TAIL} lines of its output:\n\n{tail}"

### Call 9

Command:
    sed -n 6960,7060p plugins/factory/scripts/factory.py; sed -n 14095,14170p plugins/factory/scripts/factory.py
Exit: 0
Output:
        no problem stopped them, and each gave an exit, passed or failed, none timed out or never
        started. What `cmd_accept()` and `cmd_precheck()` mark their held block by, so a short one
        still teaches `MACHINE_HISTORY`."""
        checks = found.get("checks") or []
        return bool(checks) and not found.get("problems") and all(
            c.get("exit") is not None and not c.get("timed_out") for c in checks
        )  # fmt: skip


    def _write_accept(
        root: Path,
        folder: Path,
        head: str,
        mark: str,
        build: str,
        lines: list[str],
        by: str | None = None,
        timed_out: str | None = None,
    ) -> tuple[int, str | None]:
        """Add an attempt to `build/land-accept.md`, vouched before it is written: `ACCEPT: <head>`

### Call 10

Command:
    sed -n 4640,4690p plugins/factory/scripts/landing.py; echo ----; sed -n 2400,2430p plugins/factory/scripts/train.py; echo ----; sed -n 2690,2720p plugins/factory/scripts/train.py
Exit: 0
Output:
        writes one; `Exit: reused` and no `Seconds:`, since nothing ran. Why it couldn't, or None."""
        folder = tree / factory.work_rel(tree) / name
        path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
        attempt = len((factory.read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        section = (
            f"## Attempt {attempt}\n\nVerdict: PASS\nCommand: {found['command']}\n"
            f"Reused: {found['from']} attempt {found['attempt']}, tree {found['tree'][:16]}\n"
            f"Build: {stacked[:16]}\nExit: reused\nTree: unchanged\n\n"
            f"Last {factory.GATE_TAIL} lines of its output:\n\n"
            f"    gate: reused from {found['from']}: the tree that lands is the tree it passed, but "
            "for the register and the change's own folder\n"
        )
        earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
        earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
        text = f"GATE: PASS\n{earlier}\n{section}"
        try:
            factory._vouch(tree, folder, path, text)
        except OSError as e:
            return (f"couldn't vouch for {path.relative_to(folder).as_posix()}, so reused no gate: "
                    f"{e}")  # fmt: skip

### Call 11

Command:
    sed -n 1,60p plugins/factory/scripts/parking.py; grep -n "def \|holder\|resource\|write_text\|_vouch" plugins/factory/scripts/parking.py | head -80
Exit: 0
Stages: 0 0
Output:
    152:def park_fields(
    174:        "step": step, "round": rnd, "resource": busy["resource"], "holder": busy["holder"],
    182:def park_text(fields: dict, notes: list[str]) -> str:
    188:        f"RESOURCE: {fields['resource']}", f"HOLDER: {fields['holder']}",
    196:def park_now(root: Path, folder: Path, cfg: dict, now: datetime) -> dict | None:
    214:def busy_line(busy: dict) -> str:
    216:    return f"busy: {busy['resource']} held by {busy['holder']} until {busy['until'] or 'unknown'}"
    219:def _gate_busy(root: Path, folder: Path, n: int, busy: dict, cfg: dict, land: bool) -> int:
    236:        factory._vouch(root, folder, path, text)
    241:    path.write_text(text, encoding="utf-8", newline="\n")
    248:def _agent_busy(
    268:        factory._vouch(root, folder, path, text)
    282:def drop_agent_park(folder: Path, task: str, role: str | None, rnd: int | None) -> None:
    303:def drop_gate_park(folder: Path) -> None:
    318:def _pause(seconds: float) -> None:
    325:def cmd_park(root: Path, ident: str, wait: bool = False, clear: bool = False) -> int:
    348:            why = (f"parked on {park['resource']} until {park['deadline']}: it clears itself at "
    371:def _waits(change: dict, names: list[str]) -> bool:
    377:def cmd_ready(root: Path) -> int:
    388:def ready(root: Path, paths: bool = True) -> list[dict]:

### Call 12

Command:
    sed -n 100,140p plugins/factory/scripts/parking.py; grep -n "def _placeholders" -A25 plugins/factory/scripts/factory.py
Exit: 0
Output:
    7406-    path: never inside a longer one, so `/tmp` leaves `/var/tmp` and `/tmpfoo` as they are. Then
    7407-    the login name, where no letter or digit borders it inside a path a mark begins, is
    7408-    `USER_MARK`, and never in prose, where a short name can be an ordinary word. Last, each shape
    7409-    the repo's scan refuses, its local terms included, is its placeholder (`_defused()`). Git
    7410-    names the main checkout resolved, so right after it, before `root`, each other absolute path
    7411-    that resolves under it, through a symlink, is marked too (`_through_links()`, 305)."""
    7412-    checkouts = _all_checkouts(root)
    7413-    main = checkouts[0] if checkouts else root
    7414-    text = run_records._through_links(run_records._marked(text, main, run_records.CLONE_MARK), main)
    7415-    text = run_records._marked(text, root, run_records.CLONE_MARK)
    7416-    for path, mark in (
    7417-        (Path.home(), run_records.HOME_MARK),
    7418-        (Path(tempfile.gettempdir()), run_records.TMP_MARK),
    7419-    ):
    7420-        text = run_records._marked(text, path, mark)
    7421-    if login := run_records._login():
    7422-        name = re.compile(rf"(?<![A-Za-z0-9]){re.escape(login)}(?![A-Za-z0-9])")
    7423-        marked = "|".join(
    7424-            re.escape(m)
    7425-            for m in (run_records.CLONE_MARK, run_records.HOME_MARK, run_records.TMP_MARK)

### Call 13

Command:
    sed -n 6680,6790p scripts/sdlc.py; grep -n "def _machine_at" -A30 scripts/sdlc.py
Exit: 0
Output:
    5314-    try:
    5315-        data = tomllib.loads(text)
    5316-    except tomllib.TOMLDecodeError:
    5317-        data = {}
    5318-    table = data.get("machine")
    5319-    slots = table.get("slots") if isinstance(table, dict) else None
    5320-    if not isinstance(slots, int) or isinstance(slots, bool) or slots < 1:
    5321-        slots = usable_cores()
    5322-    slots = max(1, slots)
    5323-    weight = run_records.step_weight("gate", slots)
    5324-    commands = (_config_at(home, f"refs/heads/{trunk}") or {}).get("commands", {})
    5325-    wide = all(
    5326-        isinstance(commands.get(key), str) and commands[key].strip()
    5327-        for key in ("round_check", "round_remote")
    5328-    )
    5329-    return {"slots": slots, "gate_weight": weight, "wide": wide}
    5330-
    5331-
    5332-# The minutes a park may last, as `parking.py`'s `_park()` takes `[park] deadline`: its default and
    5333-# its bounds, pinned to it by `tests/test_hand_gate.py`.

### Call 14

Command:
    sed -n 1,80p scripts/run_records.py; grep -n "^DEFUSE\|^def placeholders\|^def _marked\|^import\|^from\|^TERM_MARK\|^CONTROL_RE\|^HAND_GATE\|^def gate_attempts\|^LAND_ACCEPT\|^def read_gate" scripts/run_records.py
Exit: 0
Output:
    52:import getpass
    53:import hashlib
    54:import json
    55:import re
    56:import tempfile
    57:from collections import Counter
    58:from collections.abc import Iterator
    59:from datetime import UTC, datetime, timedelta
    60:from fractions import Fraction
    61:from pathlib import Path
    258:CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")
    390:LAND_ACCEPT = Path("build") / "land-accept.md"
    3694:HAND_GATE = Path("build") / "gate.md"
    3757:def gate_attempts(path: Path) -> list[dict]:
    3766:def read_gate_attempts(text: str) -> list[dict]:
    3823:def placeholders(text: str, root: Path, main: Path) -> str:
    3851:def _marked(text: str, path: Path, mark: str) -> str:
    3920:DEFUSE = (
    3929:TERM_MARK = "<term>"
    4635:CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")

### Call 15

Command:
    sed -n 3690,3960p scripts/run_records.py
Exit: 0
Output:
    TICKET_NAME = "sdlc-factory-gate-ticket-{}.json"
    TICKET_LOCK = "sdlc-factory-gate-ticket-{}.lock"
    TICKET_GLOB = "sdlc-factory-gate-ticket-*.json"
    URGENT_FILE = "sdlc-factory-gate-urgent.json"
    URGENT_AFTER = 30 * 60
    QUEUE_LEVELS = ("land", "urgent", "normal")
    # What a ticket waits for: a UI reviewer's is an `agent` ticket, its weight 2.
    TICKET_KINDS = ("gate", "accept", "agent")
    # Why a waiting step waits (359 R2): its slots not free, free with the machine short of memory,
    # or free with its cores not fitting (366 R6).
    TICKET_CAUSES = ("slots", "memory", "cpu")
    # What a gate (or an accept) weighs: three quarters of the pool (355 R2).
    GATE_SHARE = (3, 4)
    STEP_KINDS = ("gate", "accept", "agent", "ui-agent")


    def read_ticket(text: str) -> dict | None:
        """A ticket's fields from its JSON, or None for one that won't read: `change` a string,
        `level` `land` or `normal`, `dependents` and `pid` whole numbers, `dependents` never below 0,
        `since` a number of seconds, `kind` one of `TICKET_KINDS` and `weight` a whole number of 1 or

### Call 16

Command:
    cat tests/failed_gate.py; grep -rn "REDACTED\|_redacted\b\|SECRET_SHAPES\|SECRET_NAME\|redacted_calls\|_evidence_table\|evidence_redact" tests/ | awk -F: '{print $1}' | sort | uniq -c
Exit: 0
Stages: 0 0 0 0
Output:
    def main() -> int:
        """One line on stderr saying which runs and why; 0 to run pytest on the ids alone, else 1."""
        ids, why = named(os.environ.get(GATE_ENV), os.environ.get(ATTEMPT_ENV))
        if ids is None:
            print(f"check.sh --failed: running the whole check: {why}", file=sys.stderr)
            return 1
        print(f"check.sh --failed: running pytest alone, on {why}", file=sys.stderr)
        return 0


    if __name__ == "__main__":
        sys.exit(main())
       1 tests/test_autopilot.py
      12 tests/test_evidence_record.py
       1 tests/test_factory_agent.py
       3 tests/test_factory_loop.py
       1 tests/test_factory_seed.py
       3 tests/test_modules.py

### Call 17

Command:
    grep -n "REDACTED\|_redacted\b\|SECRET_SHAPES\|SECRET_NAME\|redacted_calls\|_evidence_table\|evidence_redact" tests/*.py; grep -n "evidence\b\|\"evidence\"" tests/test_modules.py | head -30
Exit: 0
Stages: 0 0
Output:
    42:EVIDENCE_PY = ROOT / "plugins" / "factory" / "scripts" / "evidence.py"
    389:# 292 R1: the evidence record: the session's calls read from its stream, the record `agent`
    395:    "_redacted", "redacted_calls", "_record_evidence", "_note_unrecorded", "unrecorded",
    492:    "evidence": EVIDENCE_PY,
    506:    "evidence": EVIDENCE_NAMES,
    722:        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
    1426:def test_the_evidence_lives_in_evidence() -> None:
    1427:    """292 R1, by its own name: every evidence name is `evidence.py`'s, and `factory.py` keeps
    1432:# 292 R4: the only `factory.<name>` the evidence module reaches: the records ledger, the
    1434:# branch's `[evidence] redact`, the one reader both the record and the judge ask.
    1460:    rules = ("## Evidence", "<redacted>", "[evidence] redact", "<path-to-clone>", "runs/unrecorded",
    1463:    assert not missing, f"evidence.py's docstring lacks {missing}"
    1467:    """292 R10: the factory README names `evidence.py` (695: AGENTS.md points there), and both
    1474:            assert "evidence.py" in text, f"{path.name} doesn't name evidence.py"
    1476:        assert not named, f"{path.name} names {named}: leave them to evidence.py's docstring"
    1790:    assert factory.evidence.factory.__dict__ is vars(factory)
    1833:        pytest.param(EVIDENCE_PY, "factory", id="evidence"),
    2019:    "_run_release_command", "cmd_publish", "_evidence", "_step_cleanup", "archive",
    2788:    ("evidence.py", "REPLY_RE"): "evidence's matches a builder report's or a reviewer's reply's "
    3128:    for rel in ("build/round-1.md", "reviews/land-1/test.md", "build/round-1.evidence.md",

### Call 18

Command:
    awk 'NR>=8600 && NR<=8830 && /^def |reason =|reason\b.*remote_reason/ {print NR": "$0}' plugins/factory/scripts/factory.py; sed -n 14170,14215p plugins/factory/scripts/factory.py; sed -n 1140,1152p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _note_line(folder: Path, line_re: re.Pattern, line: str) -> None:
        """Set `line` in `findings.md`'s note, by line: in place of the one `line_re` reads, else after
        the note's last line, before the first finding. A missing file is started from
        `FINDINGS_HEAD`."""
        path = folder / "findings.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else FINDINGS_HEAD
            warnings.append(
                f"park is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
                "[park] applies once it lands"
            )
        if "patch" in data and data.get("patch") != _base_factory(root).get("patch"):
            warnings.append(
                f"patch is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
                "[patch] applies once it lands"
            )
        if "evidence" in data and _evidence_table(data.get("evidence"))[0] != cfg["evidence"]:
            warnings.append(
                f"evidence is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
                "[evidence] applies once it lands"

### Call 19

Command:
    grep -n "def gate_path\|def land_gate_path\|def land_build_path\|def accept_path\|def patch_gate\|gate.md\"\|\.gate\.md\|build\.md" plugins/factory/scripts/factory.py scripts/run_records.py | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:6153:    "build/round-*.gate.md",
    plugins/factory/scripts/factory.py:6154:    "build/land-*.gate.md",
    plugins/factory/scripts/factory.py:6155:    "build/land-*.build.md",
    plugins/factory/scripts/factory.py:6157:    "build/gate.md",
    plugins/factory/scripts/factory.py:8893:    add the attempt to `build/round-<N>.gate.md`; with `land`, on the change as a landing rebased
    plugins/factory/scripts/factory.py:8894:    it, into `build/land-<n>.gate.md`. With `land` and `build`, its `[commands] build` instead,
    plugins/factory/scripts/factory.py:8895:    once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,
    plugins/factory/scripts/factory.py:8926:    `patch`, on the running patch round's build, into `build/patch-<k>.gate.md` (456 R12)."""
    plugins/factory/scripts/factory.py:13963:def accept_path(folder: Path) -> Path:
    scripts/run_records.py:205:# A red attempt of the factory's script gate, in `build/round-<N>.gate.md`.
    scripts/run_records.py:1267:    "gate": "build/patch-{k}.gate.md", "done": "build/patch-{k}.done.md",
    scripts/run_records.py:2281:        for p in (folder / "build").glob("land-*.gate.md")
    scripts/run_records.py:2401:    `build/<kind>-<n>.gate.md`."""
    scripts/run_records.py:2402:    return round_gate(folder, f"build/{kind}-{n}.gate.md", ledger)
    scripts/run_records.py:2818:    gates = [p for p in built.splitlines() if p.endswith(".gate.md")]
    scripts/run_records.py:3300:    (`round-<N>.gate.md`), `land` for a landing's (`land-<N>.gate.md`), `patch` for a patch
    scripts/run_records.py:3301:    round's (`patch-<k>.gate.md`), `build` for the slow gate a train's tip ran
    scripts/run_records.py:3302:    (`land-<n>.build.md`, 619), else None. A reader of one kind matches it exactly."""
    scripts/run_records.py:3303:    if name.startswith("land-") and name.endswith(".build.md"):
    scripts/run_records.py:3305:    if not name.endswith(".gate.md"):

### Call 20

Command:
    sed -n 6140,6175p plugins/factory/scripts/factory.py; sed -n 3290,3320p scripts/run_records.py
Exit: 0
Output:
        round's (`patch-<k>.gate.md`), `build` for the slow gate a train's tip ran
        (`land-<n>.build.md`, 619), else None. A reader of one kind matches it exactly."""
        if name.startswith("land-") and name.endswith(".build.md"):
            return "build"
        if not name.endswith(".gate.md"):
            return None
        return next((k for k in ("round", "land", "patch") if name.startswith(f"{k}-")), None)


    # A check's line in `LAND_ACCEPT` (`factory.py`'s `_accept_attempt()`): its name, how it ended,
    # and since 619 its seconds; the output under it is indented, so never one.
    ACCEPT_CHECK_RE = re.compile(
        r"^- (.+): (?:exit \S+, (?:passed|failed)|timed out after \d+s)(?:, (\d+(?:\.\d+)?)s)?"
        r"(?:, left .*)?$"
    )


    def accept_check_times(text: str) -> list[dict]:
        """Each check line of `LAND_ACCEPT`'s `text`, every attempt's, oldest first, as `{"name",
        "seconds"}`: seconds None for a line written before they were kept (619), never 0."""

### Call 21

Command:
    sed -n 1,60p tests/test_factory_loop.py | head -80; sed -n 85,125p tests/test_factory_loop.py; grep -ln "cmd_gate(" tests/*.py
Exit: 0
Output:
        cfg, warnings = factory.load_config(root)
        assert cfg["evidence"] == {"redact": [HOST_PATTERN]}, "never the change's own"
        assert any(w.startswith("evidence is read from the base branch") for w in warnings), warnings
        for table in ("redact = 'x'", "redact = [1]", "[evidence.redact]"):
            _, found = factory._evidence_table(tomllib.loads(f"[evidence]\n{table}\n")["evidence"])
            assert found and found[0].startswith("evidence"), (table, found)


    def test_light_is_a_table_checked_like_the_top_level(tmp_path: Path) -> None:
        root = _change(tmp_path)
        _on_base(root, '[light]\nreviewers = ["test"]\nrounds = 1\n')
        cfg, warnings = factory.load_config(root)
        assert cfg["light"] == {"reviewers": ["test"], "rounds": 1, "chosen": True} and warnings == []
    tests/test_board.py
    tests/test_factory_gate.py
    tests/test_factory_park.py
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_land_base.py
    tests/test_machine.py

### Call 22

Command:
    grep -n "HOST_PATTERN\s*=\|def base_redacts" -A14 tests/test_evidence_record.py | head -40; grep -n "def _gate_config\|def _gate\b\|def _gate(" -A25 tests/factory_helpers.py | head -70
Exit: 0
Stages: 0 0
Output:
    347-    takes the report in, no longer matches and the fix is gated again with no code edit (644)."""
    348-    report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
    349-    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    350-
    351-
    352-# ---------------------------------------------------------------- the step record (088)
    353-
    354-
    355-def _step(root: Path) -> Path:
    356-    return root / ".sdlc" / "work" / NAME / factory.run_records.STEP
    357-
    358-
    359-def _fields(root: Path) -> dict:
    360-    return factory.run_records.read_step(_step(root).read_text(encoding="utf-8"))
    361-
    362-
    363-# ---------------------------------------------------------------- an escalated change sent back
    364-
    365-
    366-RECONSIDERED = (

### Call 23

Command:
    sed -n 1,40p tests/test_factory_gate.py; grep -n "^def test" tests/test_factory_gate.py | head -8; sed -n "$(grep -n '^def test' tests/test_factory_gate.py | head -1 | cut -d: -f1),+30p" tests/test_factory_gate.py
Exit: 0
Output:
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"]) == ("gate", 1) and out["gate"]["current"] is None

        monkeypatch.setenv("FAKE_GATE_FAIL", "1")
        code, out = _gate(root, capsys)
        assert code == 1 and (out["verdict"], out["attempt"], out["exit"]) == ("FAIL", 1, "1")
        record = (folder / "build" / "round-1.gate.md").read_text(encoding="utf-8")
        assert record.startswith("GATE: FAIL\n") and "    base-ran" in record and "mine" not in record
        out = _verdicts(root, capsys)
        assert (out["next"], out["gate"]["fails"]) == ("fix", 1), "no reviewer on a red build"

        (folder / "runs").mkdir()
        (folder / "runs" / "builder.sessions").write_text("builder-1\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
        assert code == 0 and out["to"].endswith("build/round-1.md"), out
        argv = claude()[-1]["argv"]
        assert "The gate failed on round 1" in argv[1] and argv[-2:] == ["--resume", "builder-1"]
        report = (folder / "build" / "round-1.md").read_text(encoding="utf-8")
        assert report.startswith("Built slice 1.") and "the report" in report, "added, not replaced"
        assert _verdicts(root, capsys)["next"] == "gate", "a fixed build is gated again"

### Call 24

Command:
    grep -n "_accept_attempt\|def _checks\b\|checks.md" tests/test_factory_land*.py tests/factory_helpers.py | head -12; sed -n 1,80p tests/test_hand_gate.py | grep -n "def \|import\|^from" 
Exit: 0
Stages: 0 0
Output:
    11:import hashlib
    12:import importlib.util
    13:import json
    14:import os
    15:import re
    16:import subprocess
    17:import sys
    18:import tempfile
    19:import threading
    20:import time
    21:from pathlib import Path
    23:import orphans
    24:import pytest
    25:from factory_helpers import PRESSURE_SAMPLES
    30:def _load(name: str, path: Path):
    31:    spec = importlib.util.spec_from_file_location(name, path)
    32:    mod = importlib.util.module_from_spec(spec)
    60:def _git(root: Path, *args: str) -> str:
    67:def _write(path: Path, text: str) -> None:
    72:def _base_check(root: Path, command: str | None) -> None:

### Call 25

Command:
    sed -n 26,140p tests/test_hand_gate.py; grep -rln "_accept_attempt\|cmd_accept(" tests/ | head
Exit: 0
Stages: 0 0
Output:
        first = sdlc.hand_build(repo, "main")
        _write(_folder(repo) / "notes.md", "# Notes\n")
        _write(_folder(repo) / "build" / "gate.md", "GATE: PASS\n")
        _write(repo / ".sdlc" / "last-id", "8\n")
        assert sdlc.hand_build(repo, "main") == first, "the folder and the counter are no build"
        _write(repo / "src" / "new.py", "y = 1\n")
        second = sdlc.hand_build(repo, "main")
        assert second != first, "an untracked file is part of the build"
        (repo / "README.md").unlink()
        assert sdlc.hand_build(repo, "main") not in (first, second), "so is a deletion"


    @pytest.mark.portable
    def test_the_build_hash_moves_on_a_rebase_onto_a_moved_base(repo) -> None:
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", "built")
    tests/test_land_checks.py
    tests/test_land_base.py
    tests/test_acceptance.py
    tests/test_machine.py

### Call 26

Command:
    grep -n "cmd_gate(\|def _hand\b\|def test_the_hand_gate_records" tests/test_hand_gate.py | head -5; grep -n "_accept_attempt\|cmd_accept(" tests/test_land_checks.py | head -5
Exit: 0
Stages: 0 0
Output:
    174:    code = sdlc.cmd_gate(root, ident)
    240:    code = sdlc.cmd_gate(repo, ident)
    270:    assert factory.cmd_gate(repo, "008") == 1
    271:    assert sdlc.cmd_gate(repo, "008") == 1
    273:    assert factory.cmd_gate(repo, "008") == 0
    333:    assert "stopped here" in factory._accept_attempt(tmp_path, folder, "f0f0")[1]

### Call 27

Command:
    grep -n "^def test" tests/test_land_checks.py | head -5; grep -n "^def _checks\|^def _accept\|^def _land_change\|^def _ready" -A15 tests/test_land_checks.py | head -60; sed -n 1,50p tests/test_land_checks.py | grep -n "import\|from"
Exit: 0
Stages: 0 0
Output:
    64:def test_this_files_steps_run_in_process() -> None:
    78:def test_the_accept_digest_leaves_out_what_the_base_ignores(tmp_path) -> None:
    98:def test_factory_accept_records_sdlc_accepts_verdict(tmp_path, capsys) -> None:
    163:def test_a_pass_recorded_at_build_is_current_at_test(tmp_path, capsys) -> None:
    184:def test_precheck_runs_read_only_checks_and_marks_no_landing(tmp_path, capsys) -> None:
    9:from __future__ import annotations
    11:import json
    12:import os
    13:import re
    14:import subprocess
    15:import sys
    16:from pathlib import Path
    18:import in_process
    19:import pytest
    20:from factory_helpers import (
    25:from land_helpers import (

### Call 28

Command:
    sed -n 18,62p tests/test_land_checks.py; sed -n 98,162p tests/test_land_checks.py; sed -n 160,180p tests/test_hand_gate.py
Exit: 0
Output:
        _git(repo, "checkout", "-q", "main")
        _git(repo, "checkout", "-q", NAME)
        assert (repo / "src" / "app.py").read_bytes() == b"x = 2\r\n", "the checkout wrote CRLF"
        assert sdlc.hand_build(repo, "main") == first
        assert factory.hand_build(repo, "main") == first
        _write(repo / "src" / "app.py", "x = 3\n")
        assert sdlc.hand_build(repo, "main") != first, "a real edit still moves it"


    # ---------------------------------------------------------------- the command (R1–R5, R13, R14)


    def _gate(root: Path, capsys, ident: str = "008") -> tuple[int, dict | None]:
        code = sdlc.cmd_gate(root, ident)
        out = capsys.readouterr().out
        return code, json.loads(out) if out.strip() else None


    def _record(root: Path) -> str:
        return (_folder(root) / sdlc.run_records.HAND_GATE).read_text(encoding="utf-8")

### Call 29

Command:
    sed -n 340,430p tests/test_evidence_record.py; grep -n "^CHECKS\s*=" -A14 tests/land_helpers.py
Exit: 0
Output:
            assert value not in got and factory.evidence.REDACTED in got, (line, got)


    def test_the_record_holds_no_refused_line(tmp_path, capsys, monkeypatch) -> None:
        """R4: the record is written through `_own_folder()` and `_placeholders()`, so the repo's
    80:CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"
    81-
    82-
    83-def _resnap(tree: Path) -> None:
    84-    """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
    85-    the ones the landing adds (246)."""
    86-    hashes = factory._tree_hashes(tree, "main")
    87-    factory.snapshot_path(_folder(tree), 1).write_text(
    88-        "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
    89-    )
    90-
    91-
    92-def _held(tree: Path) -> Path:
    93-    """134: a root whose register is the change's `entries.md`, so `sdlc.py`'s own readers read
    94-    what the landing holds for close to file."""

### Call 30

Command:
    ls tests/ | head -100 | tr '\n' ' '; grep -n "portable\|static" tests/conftest.py | head; sed -n 1,30p tests/factory_helpers.py | grep -n "load\|sdlc\b"
Exit: 0
Stages: 0 0
Output:
    ci_skip.py conftest.py factory_helpers.py failed_gate.py fake_gh.py fixtures impact_gate.py impact_map.py in_process.py intents.py issue_history.py land_helpers.py lifecycles.py orphans.py prompts register_forms.py remote_gate.py round_gate
    94:    first, only the static tests `static_gate.STATIC` names (646)."""
    96:        "--static",
    98:        help="the static tests check.sh runs first: only those static_gate.py names",
    141:    Under `--static` (646), every test but those `static_gate.STATIC` names is; an id it names
    144:    if config.getoption("static"):
    146:            raise pytest.UsageError("--static picks its own tests: never with --round, --rest "
    148:        _keep_static(config, items)
    208:    """Under `--static`, a test file the set names no test of is never collected, so the step
    210:    if not config.getoption("static") or not collection_path.is_file():
    1:"""What the factory's test files share: `factory.py` and `sdlc.py` loaded by path, once, and the
    21:def _load(name: str, path: Path):
    24:    spec.loader.exec_module(mod)
    28:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    29:sdlc = _load("sdlc_for_factory", ROOT / "scripts" / "sdlc.py")

### Call 31

Command:
    uv run --group dev pytest -q tests/test_record_redaction.py -p no:cacheprovider 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
                   ^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'failed_gate' has no attribute 'HIDDEN'

    tests/test_record_redaction.py:180: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_record_redaction.py::test_a_comparison_hides_the_value_after_it
    FAILED tests/test_record_redaction.py::test_a_test_id_keeps_its_name - Attrib...
    FAILED tests/test_record_redaction.py::test_cleaning_twice_is_cleaning_once
    FAILED tests/test_record_redaction.py::test_a_key_whose_start_was_cut_is_hidden_to_its_end
    FAILED tests/test_record_redaction.py::test_the_patterns_are_checked_as_the_factory_checks_them
    FAILED tests/test_record_redaction.py::test_a_record_is_cleaned_in_its_output_alone
    FAILED tests/test_record_redaction.py::test_the_records_holding_output_are_named
    FAILED tests/test_record_redaction.py::test_every_writer_of_command_output_cleans_it
    FAILED tests/test_record_redaction.py::test_the_bisect_reads_a_hidden_name_as_none
    9 failed in 13.74s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_record_redaction.py -p no:cacheprovider 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: scripts/sdlc.py's cmd_gate doesn't clean what it keeps
    E           assert 'redacted(' in 'def cmd_gate(root: Path, ident: str) -> int:\n    """Run the base branch\'s `[commands] check` on a change built by h...eckout).as_posix()\n    print(json.dumps(out, indent=2, ensure_ascii=False))\n    ret
            import failed_gate
    >       assert failed_gate.HIDDEN == rr.REDACTED
    E       AttributeError: module 'failed_gate' has no attribute 'HIDDEN'
    FAILED tests/test_record_redaction.py::test_every_writer_of_command_output_cleans_it
    FAILED tests/test_record_redaction.py::test_the_bisect_reads_a_hidden_name_as_none
    2 failed, 7 passed in 13.29s

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    t = p.read_text()
    start = t.index("# What a record never holds (round 1, security C1)")
    end = t.index("def redacted_calls(")
    new = '''def _redacted(text: str, shapes: tuple[re.Pattern, ...] = ()) -> str:
        """`text` through `run_records.redacted()`, the one cleaner every committed record of a
        command's output is written through: each credential shape, then each of the host's `shapes`
        (`factory.evidence_redact()`, 354), written as `run_records.REDACTED`."""
        return factory.run_records.redacted(text, shapes)


    '''
    t = t[:start] + new + t[end:]
    p.write_text(t)
    EOF
    grep -n "REDACTED\|SECRET_" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    23:(`SECRET_SHAPES`), in the command and in all of the output before the tail is cut; a record is
    133:    (`factory.evidence_redact()`, 354), written as `run_records.REDACTED`."""

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    t = p.read_text()
    s = t.index("def _redacted(")
    e = t.index("def redacted_calls(")
    t = t[:s] + t[e:]
    t = t.replace('''    """Copies of `calls`, each one's command, output and why (when it has one) through
        `_redacted()` with the host's `shapes`: a refusal's why can quote the command it refused."""
        return [''', '''    """Copies of `calls`, each one's command, output and why (when it has one) through
        `run_records.redacted()` with the host's `shapes` (`factory.evidence_redact()`, 354), the one
        cleaner of every committed record of a command's output: a refusal's why can quote the
        command it refused."""
        clean = factory.run_records.redacted
        return [''')
    t = t.replace('''            "command": _redacted(call["command"], shapes),
                "output": _redacted(call["output"], shapes),
                "why": _redacted(call["why"], shapes) if call.get("why") else call.get("why"),''','''            "command": clean(call["command"], shapes),
                "output": clean(call["output"], shapes),
                "why": clean(call["why"], shapes) if call.get("why") else call.get("why"),''')
    p.write_text(t)
    EOF
    sed -n 18,32p plugins/factory/scripts/evidence.py; sed -n 66,76p plugins/factory/scripts/evidence.py
Exit: 0
Output:
    (`SECRET_SHAPES`), in the command and in all of the output before the tail is cut; a record is
    committed, so a secret in it would be in history for good. So is each match of a regular expression
    the base branch's `.sdlc/factory.toml` lists in `[evidence] redact` (354): text a host's own
    content check refuses, which the record, vouched and never edited, would otherwise carry into that
    check. The writer is given the list by `factory.evidence_redact()`, its one reader; this module
    reads no config itself. The reply the record sits beside is filed with each such match written the
    same way (`factory._host_redacted()`, 414). Paths are written through `_own_folder()` then
    `_placeholders()` (300, 498), so the checkout is `<path-to-clone>` and no line of it is one the
    repo's scan refuses.

    whatever the exit; else it is one problem, `RAN_NOTHING`. A failing command is a reviewer's
    finding, never a stop. The problems' words (`EVIDENCE_NO_RECORD`, `RAN_NOTHING`) live here once;
    `factory.py`'s `mend_causes()` reads them back as each mend's cause (290).

    The line with `factory.py`. This module is loaded by path and bound to a live view of `factory.py`'s
    names as `factory`, reading none while it loads. It runs no process: of `factory.py` it reaches the
    records ledger (`vouched()`, `_vouch()`), `_placeholders()`, `_own_folder()` and
    `evidence_redact()` alone, so each stays one implementation there. The mend, its prompts and its
    causes stay in `factory.py`.
    """

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    t = p.read_text()
    t = t.replace("""or bearer <redacted>, a `NAME=value` whose name holds a secret's word) is written as `<redacted>`
    (`SECRET_SHAPES`), in the command and in all of the output before the tail is cut; a record is
    committed, so a secret in it would be in history for good.""", """or bearer <redacted>, a `NAME=value` whose name holds a secret's word) is written as `<redacted>`
    (`run_records.redacted()`, the one cleaner every committed record of a command's output is
    written through, 839), in the command and in all of the output before the tail is cut; a record
    is committed, so a secret in it would be in history for good.""")
    t = t.replace("""records ledger (`vouched()`, `_vouch()`), `_placeholders()`, `_own_folder()` and
    `evidence_redact()` alone, so each stays one implementation there.""", """records ledger (`vouched()`, `_vouch()`), `_placeholders()`, `_own_folder()`,
    `evidence_redact()` and its binding of `run_records` alone, so each stays one implementation
    there.""")
    p.write_text(t)
    EOF
    grep -n "EVIDENCE_REACHES" -B2 -A22 tests/test_modules.py | sed -n 1,40p
Exit: 0
Stages: 0 0
Output:
    1453-
    1454-
    1455-def test_the_evidence_docstring_holds_the_rules() -> None:
    1456-    """292 R9, 642 R12: the module's docstring is the record's contract: the prose section it
    1457-    sits beside, the record's redaction and paths, its vouching and the note of a record never
    1458-    written, a pipe's stage exits, who runs the change, and the one judgement, ran nothing."""
    1459-    doc = " ".join((ast.get_docstring(_tree(EVIDENCE_PY)) or "").split())
    1460-    rules = ("## Evidence", "<redacted>", "[evidence] redact", "<path-to-clone>", "runs/unrecorded",
    1461-             "Stages:", "RUNS_THE_CHANGE", "RAN_NOTHING", "never parses")  # fmt: skip
    1462-    missing = [rule for rule in rules if rule not in doc]
    1463-    assert not missing, f"evidence.py's docstring lacks {missing}"
    1464-
    1465-
    1466-def test_the_docs_point_to_the_evidence_module() -> None:
    1467-    """292 R10: the factory README names `evidence.py` (695: AGENTS.md points there), and both
    1468-    leave its rules to its docstring: neither names a function it defines but
    1469-    `evidence_problems()`."""
    1470-    functions = set(_functions(_tree(EVIDENCE_PY))) - {"evidence_problems"}
    1471-    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    1472-        text = path.read_text(encoding="utf-8")

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    t = p.read_text()
    t = t.replace('''    "REPLY_RE", "RECORD_EXIT_RE", "REDACTED", "SECRET_NAME", "SECRET_SHAPES",
        "_redacted", "redacted_calls",''', '''    "REPLY_RE", "RECORD_EXIT_RE", "redacted_calls",''')
    t = t.replace('''# branch's `[evidence] redact`, the one reader both the record and the judge ask.
    EVIDENCE_REACHES = {"vouched", "_vouch", "_placeholders", "_own_folder", "evidence_redact"}''', '''# branch's `[evidence] redact`, the one reader both the record and the judge ask, and (839) the
    # records module, whose `redacted()` is every committed record's one cleaner.
    EVIDENCE_REACHES = {
        "vouched", "_vouch", "_placeholders", "_own_folder", "evidence_redact", "run_records",
    }  # fmt: skip''')
    p.write_text(t)
    p = Path("tests/test_evidence_record.py")
    t = p.read_text()
    t = t.replace("factory.evidence.REDACTED", "factory.run_records.REDACTED").replace("factory.evidence._redacted(", "factory.run_records.redacted(")
    p.write_text(t)
    EOF
    sed -n 388,400p tests/test_modules.py; grep -n "evidence\.\(REDACTED\|_redacted\)" tests/*.py
Exit: 0
Output:
    # 292 R1: the evidence record: the session's calls read from its stream, the record `agent`
    # writes, its redaction, and `evidence_problems()`'s one judgement of it (642: the record alone).
    EVIDENCE_NAMES = {
        "EVIDENCE", "EXIT_RE", "RUNS_THE_CHANGE", "EVIDENCE_ROLES", "UNRECORDED",
        "EVIDENCE_TAIL", "EVIDENCE_WIDTH", "EVIDENCE_INDENT", "EVIDENCE_NOTE",
        "REPLY_RE", "RECORD_EXIT_RE", "redacted_calls", "_record_evidence", "_note_unrecorded", "unrecorded",
        "evidence_record", "_indented", "evidence_run_text", "read_evidence_record",
        "write_evidence_record", "HEREDOC_RE", "_heredoc_end", "command_parts",
        "EVIDENCE_NO_RECORD", "RAN_NOTHING", "REFUSED_BEFORE_RUN", "NOT_EXECUTED", "_refused",
        "_not_executed", "evidence_problems", "_judged",
        "EXIT_CODE_RE", "ECHO_EXIT_RE", "_result_text", "session_calls", "_read_result",
        # 607: a pipe's stage exits, captured and kept in the record.

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    s = t.index("def _evidence(root: Path) -> tuple[dict, list[str]]:")
    e = t.index("# The minutes `[park] deadline` and `retry` may be")
    t = t[:s] + '''def _evidence(root: Path) -> tuple[dict, list[str]]:
        """`[evidence]` as the base branch holds it (354), read by `run_records.evidence_table()`, as
        the hand gate reads it (839): a change can't turn its own records' redaction off, or name
        what its own records hide."""
        return run_records.evidence_table(_base_factory(root).get("evidence", {}))


    def evidence_redact(root: Path) -> tuple[re.Pattern, ...]:
        """The base branch's `[evidence] redact`, compiled, its bad patterns left out
        (`run_records.redact_shapes()`): what every committed record of a command's output writes as
        `run_records.REDACTED`. Empty when unset."""
        return run_records.redact_shapes(_base_factory(root).get("evidence", {}))


    ''' + t[e:]
    t = t.replace('if "evidence" in data and _evidence_table(data.get("evidence"))[0] != cfg["evidence"]:',
                  'if "evidence" in data and run_records.evidence_table(data.get("evidence"))[0] != cfg["evidence"]:')
    t = t.replace("""    written as `evidence.REDACTED`, as the evidence record writes it (414)""", """    written as `run_records.REDACTED`, as the evidence record writes it (414)""")
    t = t.replace("        text = shape.sub(evidence.REDACTED, text)", "        text = shape.sub(run_records.REDACTED, text)")
    t = t.replace("    # as `evidence.REDACTED` (`evidence_redact()`). Unset, only the credential shapes are.", "    # as `run_records.REDACTED` (`evidence_redact()`). Unset, only the credential shapes are.")
    p.write_text(t)
    p = Path("tests/test_factory_loop.py")
    t = p.read_text()
    t = t.replace("factory._evidence_table(", "factory.run_records.evidence_table(")
    p.write_text(t)
    EOF
    grep -n "evidence\.REDACTED\|_evidence_table" plugins/factory/scripts/*.py scripts/*.py tests/*.py; grep -n "evidence.REDACTED" -r plugins docs README.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 38

Command:
    grep -n 'reason = _placeholders(remote_reason(runs\[0\]\["output"\]), root)\|    output = _placeholders(output, root)$' plugins/factory/scripts/factory.py; sed -n 8740,8790p plugins/factory/scripts/factory.py
Exit: 0
Output:
                # output theirs in order, its tree changed where either run changed it (R7).
                last = runs[-1]
                if remote is not None and len(runs) == 1:
                    command, decided = remote, remote_key
                slot, code, exit_text = last["slot"], last["code"], last["exit_text"]
                ran_on, unseen = runs[0]["ran_on"], runs[0]["unseen"]
                seconds = round(sum(r["seconds"] for r in runs), 1)
                waited = round(sum(r["waited"] for r in runs), 1)
                output = "".join(
                    r["output"] + ("\n" if r["output"] and not r["output"].endswith("\n") else "")
                    for r in runs
                )
                changed = sorted({p for r in runs for p in r["changed"]})
                # A remote's 75 is never a busy answer (R6): only the deciding run is read for one. A
                # remote's 75 decides alone only when it changed the tree, which never parks.
                busy = parking.busy_of(code, last["output"], cfg, root)
        # Busy only with the tree as the check found it: a check that edited the change and answered
        # busy is a failed attempt, or the next attempt's snapshot would take the edit in unseen.
        if busy and not changed and patch:
            # A patch round never parks: the person reruns it once the resource is free.

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''    lines, late = [], []
        for check in found.get("checks") or []:'''
    assert t.count(old) == 1
    t = t.replace(old, '''    lines, late, shapes = [], [], evidence_redact(root)
        for check in found.get("checks") or []:''')
    old = '''        output = _placeholders(str(check.get("output") or ""), root).rstrip().splitlines()
            lines += [f"    {line}\\n" for line in output[-GATE_TAIL:]] or ["    (no output)\\n"]
        lines += [f"- problem: {_placeholders(str(w), root)}\\n" for w in found.get("problems") or []]'''
    assert t.count(old) == 1, old
    t = t.replace(old, '''        # 839: cleaned whole before the cut, as the gate's output is.
            output = run_records.redacted(str(check.get("output") or ""), shapes)
            output = _placeholders(output, root).rstrip().splitlines()
            lines += [f"    {line}\\n" for line in output[-GATE_TAIL:]] or ["    (no output)\\n"]
        lines += [
            f"- problem: {_placeholders(run_records.redacted(str(w), shapes), root)}\\n"
            for w in found.get("problems") or []
        ]''')
    p.write_text(t)
    p = Path("plugins/factory/scripts/parking.py")
    t = p.read_text()
    old = '''    def clean(value: str) -> str:
            value = factory.run_records.CONTROL_RE.sub("", " ".join(value.split()))'''
    assert t.count(old) == 1
    t = t.replace(old, '''    shapes = factory.evidence_redact(root) if root else ()

        def clean(value: str) -> str:
            value = factory.run_records.CONTROL_RE.sub("", " ".join(value.split()))
            value = factory.run_records.redacted(value, shapes)''')
    t = t.replace('''    with every C0 and C1 control character dropped (it reaches a terminal, 229), marked
        (`_placeholders()` given `root`, which ends in `_defused()`; else `_defused()`) and cut to''', '''    with every C0 and C1 control character dropped (it reaches a terminal, 229), cleaned
        (`run_records.redacted()`, with the base branch's `[evidence] redact` given `root`, 839),
        marked (`_placeholders()` given `root`, which ends in `_defused()`; else `_defused()`) and cut to''')
    p.write_text(t)
    EOF
    sed -n 1,12p plugins/factory/scripts/parking.py
Exit: 0
Output:
    """parking — the factory's park and its readiness list, apart from `factory.py` (293).

    A host whose check needs something one change at a time may use says so with the base branch's
    `[park] exit` (`_park()`, a code from 2 to 255, unset by default, so nothing parks): a check that
    exits with exactly that code is answered busy (`busy_of()`). It may print any of
    `SDLC-BUSY-RESOURCE:`, `SDLC-BUSY-HOLDER:` and `SDLC-BUSY-UNTIL:`, the last line of each kind
    counting; each is made one line, every C0 and C1 control character dropped, its paths marked as
    placeholders, and cut to `BUSY_CUT` characters, marked before the cut. `RESOURCE` and `HOLDER` are
    `unknown` when not given. `UNTIL` is a UTC time (`YYYY-MM-DDTHH:MM:SSZ`) or whole minutes from now,
    and sets only the next retry, never the deadline; one that reads as neither is a note, and the
    retry is `[park] retry`'s.

### Call 40

Command:
    grep -n "def _base_factory_text" -A20 scripts/sdlc.py | head -30
Exit: 0
Stages: 0 0
Output:
    5298-    """The base branch's `.sdlc/factory.toml` as text, "" when it has none: what `_machine_at()`
    5299-    and `_park_deadline_at()` read, shown once by a reading that needs both (671 R9)."""
    5300-    return _git(home, "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}") or ""
    5301-
    5302-
    5303-def _machine_at(home: Path, trunk: str, text=_UNREAD) -> dict:
    5304-    """The machine's budget as the base branch's `factory.toml` holds it, never the checkout's, as
    5305-    `machine_pool.py`'s `_machine()` reads it (355 R14): `slots`, `[machine] slots` else the usable
    5306-    cores, and `gate_weight`; the gates' turns are one, which no config sets (475, 481). And
    5307-    `wide`, whether an agent's `small` command may take the wide room (598 R7): the base branch's
    5308-    `.sdlc/config.toml` naming both `[commands] round_check` and `round_remote`, as the factory's
    5309-    `_round_remote()` reads them. A change can't give its own gate, nor its agents, more room.
    5310-    Anything the factory would refuse, a missing file or one that won't parse is the default;
    5311-    `factory.py config` is what warns of a bad value. `text` is `_base_factory_text()`'s, when
    5312-    the caller has it."""
    5313-    text = _base_factory_text(home, trunk) if text is _UNREAD else text
    5314-    try:
    5315-        data = tomllib.loads(text)
    5316-    except tomllib.TOMLDecodeError:
    5317-        data = {}

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = "def _machine_at(home: Path, trunk: str, text=_UNREAD) -> dict:\n"
    t = t.replace(old, '''def _redact_at(home: Path, trunk: str) -> tuple[re.Pattern, ...]:
        """The base branch's `[evidence] redact` in its `factory.toml`, never the checkout's, compiled
        by `run_records.redact_shapes()` as the factory compiles it, whether or not the factory is
        enabled (839): what the hand gate's record hides. A missing file, one that won't parse, or a
        bad pattern leaves the patterns out, never the gate."""
        try:
            data = tomllib.loads(_base_factory_text(home, trunk))
        except tomllib.TOMLDecodeError:
            data = {}
        return run_records.redact_shapes(data.get("evidence", {}))


    ''' + old, 1)
    old = "    output = run_records.placeholders(output, checkout, _hand_main(checkout))\n"
    assert t.count(old) == 1
    t = t.replace(old, '''    # 839: each credential and match of the base branch's `[evidence] redact` hidden, the output
        # cleaned whole before the cut.
        output = run_records.redacted(output, _redact_at(home, trunk))
        output = run_records.placeholders(output, checkout, _hand_main(checkout))
    ''')
    p.write_text(t)
    EOF
    grep -n "^def cmd_gate" -A30 scripts/sdlc.py | grep -n "trunk\|home" | head
Exit: 0
Stages: 0 0 0
Output:
    10:6679-    home = main_root(root)
    11:6680-    based = load_config(home)[0]["git"]
    12:6681-    trunk = based["base"]
    13:6682-    if refusal := trunk_refusal(home, trunk, based["base_source"]):
    15:6684-    cfg = _config_at(home, f"refs/heads/{trunk}")
    30:6699-            f"{_shown(checkout, home)} is on {branch or '?'!r}, not {folder.name}: the record "

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/failed_gate.py")
    t = p.read_text()
    t = t.replace('''Anything else (a variable unset,''', '''An id holding `HIDDEN`, the mark a record writes for a credential or a match of the base
    branch's `[evidence] redact` (839), names nothing either: run alone, a half-hidden id matches no
    test, and a run that finds none would read as a pass. Anything else (a variable unset,''')
    t = t.replace('''UNNAMED = (''', '''# `run_records.REDACTED`, pinned to it by `tests/test_record_redaction.py`.
    HIDDEN = "<redacted>"
    UNNAMED = (''')
    old = '''    ids = list(dict.fromkeys(m.group(1).strip() for x in tail if (m := FAILED_RE.match(x))))
        n, said'''
    assert old in t
    t = t.replace(old, '''    ids = list(dict.fromkeys(m.group(1).strip() for x in tail if (m := FAILED_RE.match(x))))
        if any(HIDDEN in i for i in ids):
            return None, f"attempt {attempt}'s tail names a test id its record hides part of"
        n, said''')
    old = '''    if not ids:
            return None, f"{where} has no FAILED line"'''
    t = t.replace(old, old + '''
        if any(HIDDEN in i for i in ids):
            return None, f"{where} names a test id its record hides part of"''')
    p.write_text(t)
    EOF
    grep -n "^def test\|^def _record\|^RED\b\|^def _red" tests/test_failed_gate.py | head -20
Exit: 0
Stages: 0 0
Output:
    23:def _record(tmp_path: Path, *tails: list[str]) -> Path:
    37:def test_a_record_whose_failed_lines_match_its_count_names_them(tmp_path) -> None:
    45:def test_the_attempt_named_is_the_one_read(tmp_path) -> None:
    56:def test_a_decorated_summary_with_a_duration_reads(tmp_path) -> None:
    87:def test_a_record_it_cannot_name_runs_the_whole_check(tmp_path, tail, said) -> None:
    106:def test_no_record_to_read_runs_the_whole_check(tmp_path, where, attempt, said) -> None:
    113:def test_run_as_a_script_it_says_which_and_exits_by_it(tmp_path, monkeypatch, capsys) -> None:
    147:def test_a_remote_failures_block_names_its_ids_whatever_the_shard_summary_says(tmp_path) -> None:
    168:def test_a_remote_block_it_cannot_trust_names_none(tmp_path, extra, said) -> None:
    176:def test_a_remote_block_with_no_failed_line_names_none(tmp_path) -> None:
    182:def test_the_remote_block_s_lines_are_the_ones_remote_gate_prints() -> None:

### Call 43

Command:
    sed -n 1,110p tests/test_failed_gate.py; sed -n 140,180p tests/test_failed_gate.py
Exit: 0
Output:
            (["... and 3 more"], "cut"),
            (["ERROR tests/test_r.py::test_x - fixture 'y' not found"], "error"),
            (["ERROR: not found: tests/test_r.py::test_x"], "error"),
            (["scripts/sdlc.py:12:5: F401 `os` imported but unused"], "lint"),
            (["Would reformat: scripts/sdlc.py"], "lint"),
        ],
        ids=["cut", "an-error", "an-error-colon", "ruff", "format"],
    )
    def test_a_remote_block_it_cannot_trust_names_none(tmp_path, extra, said) -> None:
        """645: a block cut by `SUMMARY_MAX`, or naming an error, a ruff finding or a file to
        reformat, names none, so the whole check runs."""
        block = [*(f"FAILED {i}" for i in _remote_ids(2)), *extra]
        ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
        assert ids is None and said in why, why


    def test_a_remote_block_with_no_failed_line_names_none(tmp_path) -> None:
        """645: a block with no `FAILED` line names none, whatever the shard's summary says."""
        ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail([]))), "1")
        assert ids is None and "no FAILED" in why, why

### Call 44

Command:
    cat >> tests/test_failed_gate.py <<'EOF'


    def test_a_test_id_its_record_hides_part_of_names_none(tmp_path) -> None:
        """839: an id holding the mark a record writes for a secret names no test run alone, so the
        whole check runs, from pytest's own lines or a remote block."""
        tail = [f"FAILED tests/t.py::test_y[token=<redacted>, "1 failed in 1.0s"]
        ids, why = failed_gate.named(str(_record(tmp_path, tail)), "1")
        assert ids is None and "hides" in why, why
        block = [f"FAILED tests/t.py::test_y[token=<redacted>
        ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
        assert ids is None and "hides" in why, why
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_record_redaction.py")
    t = p.read_text()
    s = t.index("@pytest.mark.portable\ndef test_the_bisect_reads_a_hidden_name_as_none")
    t = t[:s] + '''@pytest.mark.portable
    def test_the_bisect_s_mark_is_the_records() -> None:
        """`tests/failed_gate.py` runs on the standard library alone, so it holds the mark's copy."""
        import failed_gate

        assert failed_gate.HIDDEN == rr.REDACTED
    '''
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_failed_gate.py tests/test_record_redaction.py -p no:cacheprovider 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .....................................                                    [100%]
    37 passed in 22.47s

### Call 45

Command:
    grep -n "Fallback: " tests/*.py | head; grep -n "SDLC-BUSY-HOLDER" tests/test_factory_park.py | head -5
Exit: 0
Stages: 0 0
Output:
    tests/remote_gate.py:27:fallback's says why the remote couldn't run instead, on its `Fallback: <why>` line (600).
    tests/remote_gate.py:45:where the factory reads the `Fallback: <why>` line of its gate record (600). Nothing it prints
    tests/test_factory_gate.py:490:    assert not [x for x in lines if x.startswith("Fallback: ")], lines
    tests/test_factory_gate.py:576:    """600: a remote's 75 writes `Fallback: <why>` where `Remote:` would stand, the remote's own
    tests/test_factory_gate.py:588:    assert lines[build - 1] == f"Fallback: {why}", lines
    tests/test_factory_gate.py:589:    assert [x for x in lines if x.startswith("Fallback: ")] == [f"Fallback: {why}"], lines
    tests/test_factory_gate.py:601:    [line] = [x for x in lines if x.startswith("Fallback: ")]
    tests/test_factory_gate.py:1025:        "Fallback: no reason printed",
    tests/test_record_redaction.py:99:Fallback: the remote said GH_TOKEN=<redacted>
    32:BUSY = 'printf "SDLC-BUSY-RESOURCE: staging db\\nSDLC-BUSY-HOLDER: 219-other\\n"; exit 75'
    116:        f"SDLC-BUSY-HOLDER: {'h' * 300}\n"
    152:        "SDLC-BUSY-RESOURCE: \x1b[31mstaging\x1b[0m db\x07\nSDLC-BUSY-HOLDER: a\x7fb\x9bc\x00d\tz\n"

### Call 46

Command:
    cd <home>/projects-partial 2>/dev/null; cd <path-to-clone>/.claude/worktrees/839-gate-records-hide-what-they-should && sed -n 540,610p tests/test_factory_gate.py; sed -n 100,135p tests/test_factory_park.py
Exit: 0
Output:
            "SDLC-BUSY-RESOURCE: first\n"
            f"SDLC-BUSY-RESOURCE:   db at {home}/stuff for secret-project  \r\n"
            f"SDLC-BUSY-HOLDER: {'h' * 300}\n"
            "noise SDLC-BUSY-UNTIL: not at a line start\n"
            "SDLC-BUSY-UNTIL: 10\n"
        )
        cfg = {"park": {"exit": 75, "deadline": 60, "retry": 5}}
        busy = factory.parking.busy_of(75, output, cfg, root)
        assert busy["resource"] == "db at <home>/stuff for <term>", busy
        assert busy["holder"] == "h" * 200
        assert busy["until"] == "10"


    def test_park_config_out_of_range_warns(tmp_path) -> None:
        """R4: `deadline` 1–1440 minutes, else 60 with a warning; `retry` likewise, else 5."""
        root = _change(tmp_path)
        _on_main(root, "[park]\nexit = 75\ndeadline = 2000\nretry = 0\nbogus = 1\n")
        cfg, warnings = factory.load_config(root)
        assert cfg["park"] == {"exit": 75, "deadline": 60, "retry": 5}
        assert sum("park." in w for w in warnings) == 3, warnings

### Call 47

Command:
    grep -n "^def _repo\|^def _ready\|^def _config\|^def _forge" -A22 tests/land_helpers.py | head -100
Exit: 0
Stages: 0 0
Output:
    201-        f"{head}: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: {build}\nExit: 0\n",
    202-        encoding="utf-8",
    203-        newline="\n",
    204-    )
    205-
    206-
    207-PRE = "pre-existing: README.md:2: the second line says two, and nothing reads it"
    208-BUG = f"- UNDONE: {PRE} → bug: med: README.md, docs/a.md: The second line is never read\n"
    209-
    210-
    211-NIT_NOTE = "The drafts list's comment still names the old flag"
    212-NIT_LINE = f"- UNDONE: {NIT_NOTE} → nit: README.md, docs/a.md: Say what the flag is {{docs S med}}"
    213-
    214-TERSE = "README.md:1: terse wording. Say what it is {docs S med}"
    215-
    216-
    217-def _nit(folder: Path, role: str, *nits: str) -> None:
    218-    """Add `- NIT:` lines to the build round's `role` review."""
    219-    path = folder / "reviews" / "round-1" / f"{role}.md"
    220-    path.write_text(path.read_text() + "".join(f"- NIT: {n}\n" for n in nits))

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_record_redaction.py")
    t = p.read_text()
    anchor = "# ---------------------------------------------------------------- the cleaner\n"
    t = t.replace(anchor, '''# What a noisy command prints, for the writers' tests: a listed pattern, a token, a comparison's
    # value, a failing test's id, and a private key longer than the record's 80-line tail, which a cut
    # after the cleaning would leave half of. `FAKE_OUT` carries it, so no record's `Command:` line does.
    HOST_PATTERN = WIDGET.pattern
    TEST_ID = "FAILED tests/test_x.py::TestSecret:<redacted> - assert token =<redacted> 'abc'"
    NOISY = "\\n".join(
        ["widget-42 is the fixture", f"GH_TOKEN=<redacted>, PRIVATE, *[KEY_LINE] * 100, PRIVATE_END,
         TEST_ID, "1 failed in 0.1s"]
    )  # fmt: skip
    PRINTS_NOISE = \'printf "%s\\\\n" "$FAKE_OUT"\'


    def assert_clean(text: str) -> None:
        """`text`, a record, holds no credential, no listed pattern and no line of the key, and keeps
        the failing test's name."""
        for hidden in (TOKEN, "widget-42", KEY_LINE, PRIVATE, PRIVATE_END, "'abc'"):
            assert hidden not in text, f"the record holds {hidden[:8]}…"
        assert "TestSecret:<redacted> in text and rr.REDACTED in text, text[-600:]


    ''' + anchor)
    p.write_text(t)
    EOF
    grep -n "PRINTS_NOISE" tests/test_record_redaction.py
Exit: 0
Output:
    35:PRINTS_NOISE = 'printf "%s\\n" "$FAKE_OUT"'

### Call 49

Command:
    sed -n 40,58p tests/test_factory_gate.py; grep -n "^def _remote_config\|^def _attempt_lines" -A10 tests/test_factory_gate.py | head -30
Exit: 0
Stages: 0 0
Output:
    117-
    118-def test_a_round_gate_runs_the_base_branchs_round_check(tmp_path, capsys) -> None:
    119-    """321 R2: with `check` and `round_check` on the base branch, a round gate runs the base
    120-    branch's `round_check`, never the checkout's own value."""
    121-    root = _change(tmp_path)
    122-    _round_config(root, "echo full-ran", "echo fast-ran")
    123-    (root / ".sdlc" / "config.toml").write_text(
    124-        '[commands]\ncheck = "echo mine"\nround_check = "echo my-fast"\n', encoding="utf-8"
    --
    422:def _remote_config(root: Path, fast: str, remote: str, check: str = "echo full-ran") -> None:
    423-    """The base branch's `check`, `round_check` and `round_remote`, in a pool of 6 slots: a gate
    424-    weighs 4 of them and is told 12 of 18 cores, an agent 1 and 3 (with `_cores(18)`)."""
    425-    extra = f"round_check = {json.dumps(fast)}\nround_remote = {json.dumps(remote)}\n"
    426-    _gate_config(root, check, extra=extra)
    427-    _on_main(root, "[machine]\nslots = 6\n")
    428-
    429-
    430-def _seen_holds(root: Path, out: Path) -> str:
    431-    """A shell command writing every live hold's JSON, one a line, and `SDLC_CPUS` to `out`."""
    432-    holds = shlex.quote(str(factory._slot_dir(root))) + "/" + factory.run_records.HOLD_GLOB

### Call 50

Command:
    grep -n "^def _on_main" -A14 tests/factory_helpers.py
Exit: 0
Output:
    306:def _on_main(root: Path, factory_toml: str) -> None:
    307-    """Commit `factory_toml` as the base branch's `.sdlc/factory.toml`, back on the change after."""
    308-    _git(root, "checkout", "-q", "main")
    309-    (root / ".sdlc").mkdir(exist_ok=True)
    310-    (root / ".sdlc" / "factory.toml").write_text(factory_toml, encoding="utf-8")
    311-    _git(root, "add", ".sdlc/factory.toml")
    312-    _git(root, "commit", "-q", "-m", "factory")
    313-    _git(root, "checkout", "-q", NAME)
    314-
    315-
    316-def _on_base(root: Path, factory_toml: str) -> None:
    317-    """`factory_toml` committed on the base branch too (`_on_main()`), where `reviewers`, `[light]`
    318-    (569 D8), `[models]` and the rest of what shapes a run are read from, and left in the change's
    319-    checkout as it was, its untracked copy there first set aside so the checkout can move."""
    320-    config = root / ".sdlc" / "factory.toml"

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_gate.py")
    t = p.read_text()
    t = t.replace('''    sdlc,
    )

    # ---------------------------------------------------------------- the gate
    ''', '''    sdlc,
    )
    from test_record_redaction import HOST_PATTERN, NOISY, PRINTS_NOISE, TOKEN, assert_clean

    # ---------------------------------------------------------------- the gate
    ''', 1)
    anchor = "def _attempt_keys(folder: Path, n: int) -> list[str]:"
    t = t.replace(anchor, '''def test_a_gate_record_hides_what_the_repo_never_commits(tmp_path, capsys, monkeypatch) -> None:
        """839: a red attempt and a green one keep no credential, no match of the base branch's
        `[evidence] redact` and no line of a key longer than the tail, a failing test's name kept; the
        record is still vouched for and reads back as before. A change's own patterns are ignored."""
        root = _change(tmp_path)
        _gate_config(root, f'{PRINTS_NOISE}; test -z "$FAKE_GATE_FAIL"')
        _on_main(root, f"[evidence]\\nredact = ['{HOST_PATTERN}']\\n")
        (root / ".sdlc" / "factory.toml").write_text("[evidence]\\nredact = []\\n", encoding="utf-8")
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 1)
        monkeypatch.setenv("FAKE_OUT", NOISY)
        monkeypatch.setenv("FAKE_GATE_FAIL", "1")
        assert _gate(root, capsys)[1]["verdict"] == "FAIL"
        _fixed(root)
        monkeypatch.delenv("FAKE_GATE_FAIL")
        assert _gate(root, capsys)[1]["verdict"] == "PASS"
        path = folder / "build" / "round-1.gate.md"
        assert_clean(path.read_text(encoding="utf-8"))
        assert factory.vouched(root, folder, path)
        attempts = factory.read_gate_file(path)["attempts"]
        assert [(a["verdict"], a["command"]) for a in attempts] == [
            ("FAIL", f'{PRINTS_NOISE}; test -z "$FAKE_GATE_FAIL"'),
            ("PASS", f'{PRINTS_NOISE}; test -z "$FAKE_GATE_FAIL"'),
        ]
        assert factory.forbidden_lines(folder, root) == [], "nothing for defuse to find"


    def test_a_fallbacks_reason_hides_a_credential(tmp_path, capsys, monkeypatch) -> None:
        """839: the `Fallback:` line is the remote's words, so it is cleaned as the tail is."""
        root = _change(tmp_path)
        said = f"The remote gate couldn't run: GH_TOKEN=<redacted> was refused. The gate to run here: x."
        monkeypatch.setenv("FAKE_SAID", said)
        _remote_config(root, "echo round-said", 'echo "$FAKE_SAID"; exit 75')
        _build_report(root, 1)
        assert _gate(root, capsys)[0] == 0
        [line] = [x for x in _attempt_lines(root / ".sdlc" / "work" / NAME) if x.startswith("Fallback")]
        assert TOKEN not in line and line.endswith("was refused"), line


    ''' + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_gate.py -k "hides" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 254 deselected in 2.43s

### Call 52

Command:
    sed -n 1,40p tests/test_factory_park.py | grep -n "import\|from\|^    _"
Exit: 0
Stages: 0 0
Output:
    9:from __future__ import annotations
    11:import ast
    12:import json
    13:import re
    14:import time
    15:from datetime import UTC, datetime, timedelta
    16:from pathlib import Path
    18:import pytest
    19:from factory_helpers import (
    22:    _build_report,
    23:    _change,
    24:    _gate_config,
    25:    _git,
    26:    _on_main,
    27:    _run,

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_park.py")
    t = p.read_text()
    anchor = "def test_park_config_out_of_range_warns(tmp_path) -> None:"
    t = t.replace(anchor, '''def test_busy_payload_hides_what_the_repo_never_commits(tmp_path) -> None:
        """839: what is held, by whom and until when keep no credential and no match of the base
        branch's `[evidence] redact`, so the park record a busy gate leaves holds neither."""
        from test_record_redaction import HOST_PATTERN, TOKEN

        root = _change(tmp_path)
        _on_main(root, f"[evidence]\\nredact = ['{HOST_PATTERN}']\\n")
        output = (
            "SDLC-BUSY-RESOURCE: db widget-42\\n"
            f"SDLC-BUSY-HOLDER: GH_TOKEN=<redacted>
            "SDLC-BUSY-UNTIL: widget-7\\n"
        )
        cfg = {"park": {"exit": 75, "deadline": 60, "retry": 5}}
        busy = factory.parking.busy_of(75, output, cfg, root)
        red = factory.run_records.REDACTED
        assert busy == {"resource": f"db {red}", "holder": f"GH_TOKEN=<redacted>, "until": red}, busy


    ''' + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_park.py -k "never_commits" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 44 deselected in 0.83s

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_checks.py")
    t = p.read_text()
    anchor = "# ------------------------------------------ checks cleared before ready (308 R6, R7, R11, R12)"
    t = t.replace(anchor, '''def test_the_accept_record_hides_what_the_repo_never_commits(tmp_path, capsys, monkeypatch) -> None:
        """839: a passing and a failing check's output keep no credential, no match of the base
        branch's `[evidence] redact` and no line of a key longer than the tail, a failing test's name
        kept; the record is still vouched for and reads back as before."""
        from test_record_redaction import HOST_PATTERN, NOISY, PRINTS_NOISE, assert_clean

        root = _repo(tmp_path)
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "factory.toml").write_text(
            f"[evidence]\\nredact = ['{HOST_PATTERN}']\\n", encoding="utf-8"
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "redact")
        tree = _ready(root, "noisy", "noisy's one")
        folder = _folder(tree)
        checks = CHECKS.replace("true", f"{PRINTS_NOISE}\\ntest -z \\"$FAKE_FAIL\\"")
        (folder / "checks.md").write_text(checks, encoding="utf-8")
        monkeypatch.setenv("FAKE_OUT", NOISY)
        monkeypatch.setenv("FAKE_FAIL", "1")
        assert _run(capsys, factory.cmd_accept, tree, "001")[1]["verdict"] == "FAIL"
        monkeypatch.delenv("FAKE_FAIL")
        assert _run(capsys, factory.cmd_accept, tree, "001")[1]["verdict"] == "PASS"
        record = folder / "build" / "land-accept.md"
        text = record.read_text(encoding="utf-8")
        assert_clean(text)
        assert factory.vouched(tree, folder, record)
        assert [a["verdict"] for a in factory.read_gate_file(record)["attempts"]] == ["FAIL", "PASS"]
        assert "- It runs: exit 1, failed" in text and "- It runs: exit 0, passed" in text


    ''' + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land_checks.py -k "never_commits" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 144 deselected in 0.61s

### Call 55

Command:
    sed -n 181,250p tests/test_hand_gate.py
Exit: 0
Output:
        ],
        ids=["no-base-branch", "no-check", "bad-config", "no-change", "ambiguous", "factory", "branch"],
    )
    def test_gate_refuses_and_writes_nothing(repo, capsys, setup, ident, why, tmp_path) -> None:
        """R2: each refusal exits 1, saying its own reason, before anything runs or is written: the
        base branch's check, which would leave a stamp, never runs (502 R8)."""
        stamp = tmp_path / "ran"
        _base_check(repo, f'touch "{stamp.as_posix()}"')
        setup(repo)
        code = sdlc.cmd_gate(repo, ident)
        said = capsys.readouterr()
        assert code == 1, said
        assert why in said.out + said.err, said
        assert not stamp.exists(), "the check ran"
        assert not (_folder(repo) / sdlc.run_records.HAND_GATE).exists()
        assert not (repo / ".sdlc" / "work" / "008-other-thing" / sdlc.run_records.HAND_GATE).exists()


    def _masked(text: str) -> list[str]:
        """`text`'s lines with what differs by run masked; a round attempt's `Worktree:` line, the

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py")
    t = p.read_text()
    anchor = "def _no_trunk(root: Path) -> None:"
    t = t.replace(anchor, '''def test_the_hand_gate_record_hides_what_the_repo_never_commits(repo, capsys, monkeypatch) -> None:
        """839: with or without the factory, a red attempt and a green one keep no credential, no
        match of the base branch's `[evidence] redact` and no line of a key longer than the tail, a
        failing test's name kept; the change's own `factory.toml` is ignored; the record is still
        vouched for and reads back as before."""
        from test_record_redaction import HOST_PATTERN, NOISY, PRINTS_NOISE, assert_clean

        _git(repo, "checkout", "-q", "main")
        _write(repo / ".sdlc" / "factory.toml", f"[evidence]\\nredact = ['{HOST_PATTERN}']\\n")
        _git(repo, "add", ".sdlc/factory.toml")
        _git(repo, "commit", "-q", "-m", "redact")
        _git(repo, "checkout", "-q", NAME)
        _base_check(repo, f'{PRINTS_NOISE}; test -z "$FAKE_FAIL"')
        _write(repo / ".sdlc" / "factory.toml", "[evidence]\\nredact = []\\n")
        monkeypatch.setenv("FAKE_OUT", NOISY)
        monkeypatch.setenv("FAKE_FAIL", "1")
        assert _gate(repo, capsys)[1]["verdict"] == "FAIL"
        monkeypatch.delenv("FAKE_FAIL")
        assert _gate(repo, capsys)[1]["verdict"] == "PASS"
        assert_clean(_record(repo))
        path = _folder(repo) / sdlc.run_records.HAND_GATE
        assert sdlc._hand_vouched(repo, _folder(repo), path)
        attempts = sdlc.run_records.gate_attempts(path)
        assert [(a["verdict"], a["exit"]) for a in attempts] == [("FAIL", "1"), ("PASS", "0")]


    ''' + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py -k "never_commits" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 93 deselected in 1.05s

### Call 57

Command:
    grep -n "cmd_defuse" tests/*.py | head -5
Exit: 0
Stages: 0 0
Output:
    tests/test_evidence_record.py:1282:    code, out = _run(capsys, factory.cmd_defuse, root, "008")
    tests/test_factory_gate.py:1377:    code, out = _run(capsys, factory.cmd_defuse, tree, "008")
    tests/test_factory_gate.py:1398:    code, out = _run(capsys, factory.cmd_defuse, root, "008")

### Call 58

Command:
    sed -n 1350,1410p tests/test_factory_gate.py; sed -n 1262,1300p tests/test_evidence_record.py
Exit: 0
Output:
        assert factory.forbidden_lines(folder) == [], "the host's patterns only given root"
        code, out = _run(capsys, factory.cmd_defuse, root, "008")
        assert code == 0 and out["changed"] == ["build/round-1.md"] and out["left"] == [], out
        assert target.read_text(encoding="utf-8").endswith("<redacted>\n")
        assert (folder / "notes.md").read_text(encoding="utf-8") == "Widget-9\n"


    def test_no_host_pattern_leaves_the_record_as_it_was(tmp_path, capsys, monkeypatch) -> None:
        """354: with no `[evidence] redact` on the base branch, the record is what it was before."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        reply = f"Built.\n\n## Evidence\n\n$ {HOSTED}\n"
        _session(monkeypatch, reply, _stream((HOSTED, "a.txt:3: Widget-42", False)))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and out["evidence"]["problem"] is None, out
        text = (folder / "build" / "round-1.evidence.md").read_text(encoding="utf-8")
        assert HOSTED in text and "a.txt:3: Widget-42" in text
        assert factory.run_records.redacted(HOSTED) == HOSTED
        filed = (folder / "build" / "round-1.md").read_text(encoding="utf-8")
        assert filed == reply, "414: a reply with no pattern is filed as it was"

### Call 59

Command:
    cat >> tests/test_record_redaction.py <<'EOF'


    # ---------------------------------------------------------------- a record written before


    def _older(folder: Path, rel: str, text: str, vouch: bool, root: Path) -> Path:
        """`text` at `rel` in the change's folder, as the script wrote a record before 839: vouched
        for when `vouch`."""
        path = folder / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        if vouch:
            factory._vouch(root, folder, path, text)
        return path


    def test_an_older_record_is_refused_then_cleaned_then_accepted(tmp_path, capsys) -> None:
        """839: a vouched gate record holding a credential or a listed pattern in its output is named
        by its line, never its text; `defuse` cleans the output alone, the record still vouched for
        and read back the same; a record no ledger vouched for is cleaned and stays unvouched."""
        from factory_helpers import NAME, _change, _on_main, _run

        root = _change(tmp_path)
        _on_main(root, f"[evidence]\nredact = ['{HOST_PATTERN}']\n")
        folder = root / ".sdlc" / "work" / NAME
        gate = _older(folder, "build/round-1.gate.md", GATE_RECORD, True, root)
        hand = _older(folder, "build/gate.md", GATE_RECORD, False, root)
        before = factory.read_gate_file(gate)["attempts"]
        lines = GATE_RECORD.splitlines()
        hidden = [n for n, line in enumerate(lines, 1) if "GH_TOKEN" in line or KEY_LINE in line
                  or PRIVATE_END in line or "widget-42" in line]  # fmt: skip
        found = factory.forbidden_lines(folder, root)
        assert found == [f"build/gate.md:{n}" for n in hidden] + [
            f"build/round-1.gate.md:{n}" for n in hidden
        ], found
        said = factory._leak_output(found)
        assert TOKEN not in said and "widget-42" not in said and "defuse" in said
        code, out = _run(capsys, factory.cmd_defuse, root, "008")
        assert code == 0 and out["left"] == [], out
        assert out["changed"] == ["build/gate.md", "build/round-1.gate.md"], out
        text = gate.read_text(encoding="utf-8")
        assert TOKEN not in text and KEY_LINE not in text and "widget-42" not in text
        assert "TestSecret:<redacted> in text and "Command: ./check.sh\n" in text
        assert factory.vouched(root, folder, gate), "still the script's record"
        assert not factory.vouched(root, folder, hand), "never vouched for by the cleaning"
        after = factory.read_gate_file(gate)["attempts"]
        assert [{k: v for k, v in a.items() if k != "tail"} for a in after] == [
            {k: v for k, v in a.items() if k != "tail"} for a in before
        ]
        assert factory.forbidden_lines(folder, root) == []
        code, out = _run(capsys, factory.cmd_defuse, root, "008")
        assert code == 0 and out["changed"] == [], "a cleaned record is never refused again"


    def test_a_persons_file_is_not_searched_for_credentials(tmp_path) -> None:
        """839: only a record's output is searched for the credential shapes: a person's words are
        theirs to rewrite."""
        from factory_helpers import NAME, _change

        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "notes.md").write_text(f"GH_TOKEN=<redacted>, encoding="utf-8")
        assert factory.forbidden_lines(folder, root) == []
    EOF
    uv run --group dev pytest -q tests/test_record_redaction.py -k "older or persons" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: []
    E       assert [] == ['build/gate....e.md:14', ...]
    E
    E         Right contains 8 more items, first extra item: 'build/gate.md:9'
    E         Use -v to get more diff
    1 failed, 1 passed, 9 deselected in 0.17s

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = t[t.index("def forbidden_lines(folder: Path, root: Path | None = None) -> list[str]:"):t.index("def _leak_output(")]
    new = '''def forbidden_lines(folder: Path, root: Path | None = None) -> list[str]:
        """Each line of a file in the change's folder that a shape in `DEFUSE` matches, or, given
        `root`, one of its terms (`_main_terms()`), or, in a reply that has an evidence record
        (`evidence.evidence_record()`), a match of the base branch's `[evidence] redact` (414), or, in
        a record of a command's output (`run_records.output_record()`), a line of that output that
        cleaning would change (`run_records.cleaned_record()`, with that list given `root`, 839), as
        `<path>:<line>`, the text never quoted: what the repo's scan, or the host's own content check,
        would refuse once it is committed, or what no record should keep."""
        shapes = [shape for shape, _ in run_records.DEFUSE] + _main_terms(root)
        pattern = re.compile("|".join(shapes), re.IGNORECASE)
        hosted = evidence_redact(root) if root is not None else ()
        found = []
        for path in sorted(p for p in folder.rglob("*") if p.is_file()):
            try:
                text = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            lines = text.splitlines()
            reply = hosted and evidence.evidence_record(folder, path) is not None
            rel = path.relative_to(folder).as_posix()
            cleaned = _cleaned_lines(text, hosted) if run_records.output_record(rel) else set()
            found += [
                f"{rel}:{n}"
                for n, line in enumerate(lines, 1)
                if pattern.search(line)
                or (reply and any(s.search(line) for s in hosted))
                or n in cleaned
            ]
        return found


    def _cleaned_lines(text: str, shapes: tuple[re.Pattern, ...]) -> set[int]:
        """The numbers, from 1, of the lines of an output record's `text` that cleaning it
        (`run_records.cleaned_record()`) would change or take out."""
        before = text.splitlines()
        after = run_records.cleaned_record(text, shapes).splitlines()
        changed = difflib.SequenceMatcher(None, before, after, autojunk=False).get_opcodes()
        return {n + 1 for tag, i, j, _, _ in changed if tag != "equal" for n in range(i, j)}


    '''
    t = t.replace(old, new)
    old = t[t.index("def cmd_defuse(root: Path, ident: str) -> int:"):t.index('@command(\n    "defuse",')]
    new = '''def cmd_defuse(root: Path, ident: str) -> int:
        """Rewrite each line in the change's folder that `forbidden_lines()` names, through
        `_own_folder()` and `_defused()`, a reply with an evidence record through `_host_redacted()`
        too (414), and a record of a command's output through `run_records.cleaned_record()`, its own
        lines left as they are (839), as the factory would have filed it: a record filed before the
        rule, or by hand. A file the ledger vouched for is vouched for again as it is rewritten, so
        the record still counts as the script's; one it didn't stays unvouched. Writes only those
        files, and only those shapes; prints what it changed and what is still refused (none, unless
        a file isn't text or can't be vouched for)."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        changed, problems, shapes = [], [], evidence_redact(root)
        for rel in sorted({line.rsplit(":", 1)[0] for line in forbidden_lines(folder, root)}):
            path = folder / rel
            text = path.read_text(encoding="utf-8")
            new = _defused(_own_folder(text, folder.name), root)
            if evidence.evidence_record(folder, path) is not None:
                new = _host_redacted(new, root)
            if run_records.output_record(rel):
                new = run_records.cleaned_record(new, shapes)
            if new == text:
                continue
            if vouched(root, folder, path):
                try:
                    _vouch(root, folder, path, new)
                except OSError as e:
                    problems.append(f"couldn't vouch for {rel}, so left it: {e}")
                    continue
            path.write_text(new, encoding="utf-8", newline="\\n")
            changed.append(rel)
        left = forbidden_lines(folder, root)
        out = {"change": folder.name, "changed": changed, "left": left}
        if problems:
            out["problems"] = problems
        return emit(out, 1 if left else 0)


    '''
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "^import difflib\|^import " plugins/factory/scripts/factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    126:import argparse
    127:import fnmatch
    128:import functools
    129:import hashlib
    130:import importlib.util
    131:import json
    132:import ntpath
    133:import os
    134:import posixpath
    135:import re
    136:import shlex
    137:import shutil
    138:import socket
    139:import stat
    140:import subprocess
    141:import sys
    142:import tempfile
    143:import threading
    144:import time
    145:import tomllib

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    t = t.replace("import argparse\nimport fnmatch\n", "import argparse\nimport difflib\nimport fnmatch\n", 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_record_redaction.py -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['build/gate.md:9', 'build/gate.md:14', 'build/gate.md:15', 'build/gate.md:16', 'build/gate.md:17', 'build/round-1.gate.md:9', ...]
    E       assert ['build/gate....te.md:9', ...] == ['build/gate....e.md:14', ...]
    E
    E         At index 4 diff: 'build/gate.md:17' != 'build/round-1.gate.md:9'
    E         Left contains 2 more items, first extra item: 'build/round-1.gate.md:16'
    E         Use -v to get more diff
    1 failed, 10 passed in 21.45s

### Call 62

Command:
    uv run --group dev pytest -q tests/test_record_redaction.py -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    11 passed in 21.69s

### Call 63

Command:
    echo "cpus=$SDLC_CPUS"; uv run --group dev ruff format scripts/run_records.py scripts/sdlc.py plugins/factory/scripts/factory.py plugins/factory/scripts/evidence.py plugins/factory/scripts/parking.py tests/failed_gate.py tests/test_record_redaction.py tests/test_modules.py tests/test_evidence_record.py tests/test_factory_loop.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_land_checks.py tests/test_hand_gate.py tests/test_failed_gate.py && uv run --group dev ruff check . 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    cpus=1
    5 files reformatted, 10 files left unchanged
    30 | TEST_ID = "FAILED tests/test_x.py::TestSecret:<redacted> - assert token =<redacted> 'abc'"
       |

    E501 Line too long (105 > 100)
       --> tests/test_record_redaction.py:188:101
        |
    186 |     scripts = [
    187 |         p.relative_to(ROOT).as_posix()
    188 |         for p in [*(ROOT / "plugins" / "factory" / "scripts").glob("*.py"), ROOT / "scripts" / "sdlc.py"]
        |                                                                                                     ^^^^^
    189 |     ]  # fmt: skip
    190 |     cut = re.compile(r"\[-(?:factory\.)?GATE_TAIL:\]")
        |

    Found 6 errors.
    [This command modified 4 files you've previously read: plugins/factory/scripts/factory.py, tests/test_record_redaction.py, tests/test_evidence_record.py, tests/test_land_checks.py. Call Read before editing.]

### Call 64

Command:
    uv run --group dev ruff check . --output-format concise 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/evidence.py:25:101: E501 Line too long (102 > 100)
    plugins/factory/scripts/parking.py:122:101: E501 Line too long (101 > 100)
    tests/failed_gate.py:22:101: E501 Line too long (151 > 100)
    tests/test_modules.py:394:101: E501 Line too long (105 > 100)
    tests/test_record_redaction.py:28:101: E501 Line too long (101 > 100)
    tests/test_record_redaction.py:188:101: E501 Line too long (105 > 100)
    Found 6 errors.

### Call 65

Command:
    sed -n 20,28p plugins/factory/scripts/evidence.py; sed -n 118,124p plugins/factory/scripts/parking.py; sed -n 14,24p tests/failed_gate.py; sed -n 390,396p tests/test_modules.py; sed -n 24,31p tests/test_record_redaction.py; sed -n 184,190p tests/test_record_redaction.py
Exit: 0
Output:
        "EVIDENCE", "EXIT_RE", "RUNS_THE_CHANGE", "EVIDENCE_ROLES", "UNRECORDED",
        "EVIDENCE_TAIL", "EVIDENCE_WIDTH", "EVIDENCE_INDENT", "EVIDENCE_NOTE",
        "REPLY_RE", "RECORD_EXIT_RE", "redacted_calls", "_record_evidence", "_note_unrecorded", "unrecorded",
        "evidence_record", "_indented", "evidence_run_text", "read_evidence_record",
        "write_evidence_record", "HEREDOC_RE", "_heredoc_end", "command_parts",


    # What a noisy command prints, for the writers' tests: a listed pattern, a token, a comparison's
    # value, a failing test's id, and a private key longer than the record's 80-line tail, which a cut
    # after the cleaning would leave half of. `FAKE_OUT` carries it, so no record's `Command:` line does.
    HOST_PATTERN = WIDGET.pattern
    TEST_ID = "FAILED tests/test_x.py::TestSecret:<redacted> - assert token =<redacted> 'abc'"
    NOISY = "\n".join(

    def test_every_writer_of_command_output_cleans_it() -> None:
        scripts = [
            p.relative_to(ROOT).as_posix()
            for p in [*(ROOT / "plugins" / "factory" / "scripts").glob("*.py"), ROOT / "scripts" / "sdlc.py"]
        ]  # fmt: skip
        cut = re.compile(r"\[-(?:factory\.)?GATE_TAIL:\]")

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(f, a, b):
        p = Path(f); t = p.read_text(); assert a in t, (f, a); p.write_text(t.replace(a, b, 1))
    rep("plugins/factory/scripts/evidence.py", """(`run_records.redacted()`, the one cleaner every committed record of a command's output is
    written through, 839), in the command and in all of the output before the tail is cut; a record
    is committed, so a secret in it would be in history for good. So is each match of a regular expression
    the base branch's""", """(`run_records.redacted()`, the one cleaner every committed record of a command's output is
    written through, 839), in the command and in all of the output before the tail is cut; a record
    is committed, so a secret in it would be in history for good. So is each match of a regular
    expression the base branch's""")
    rep("plugins/factory/scripts/parking.py", """    with every C0 and C1 control character dropped (it reaches a terminal, 229), cleaned
        (`run_records.redacted()`, with the base branch's `[evidence] redact` given `root`, 839),
        marked (`_placeholders()` given `root`, which ends in `_defused()`; else `_defused()`) and cut to
        `BUSY_CUT` characters""", """    with every C0 and C1 control character dropped (it reaches a terminal, 229), cleaned
        (`run_records.redacted()`, with the base branch's `[evidence] redact` given `root`, 839),
        marked (`_placeholders()` given `root`, which ends in `_defused()`; else `_defused()`) and
        cut to `BUSY_CUT` characters""")
    rep("tests/failed_gate.py", """test, and a run that finds none would read as a pass. Anything else (a variable unset, a file or attempt that can't be read, a ruff, format or validate
    failure, which stops `check.sh` before pytest, fewer or more ids than the count) names none, and
    the whole check runs.""", """test, and a run that finds none would read as a pass. Anything else (a variable unset, a file
    or attempt that can't be read, a ruff, format or validate failure, which stops `check.sh` before
    pytest, fewer or more ids than the count) names none, and the whole check runs.""")
    rep("tests/test_modules.py", """    "REPLY_RE", "RECORD_EXIT_RE", "redacted_calls", "_record_evidence", "_note_unrecorded", "unrecorded",
    """, """    "REPLY_RE", "RECORD_EXIT_RE", "redacted_calls", "_record_evidence", "_note_unrecorded",
        "unrecorded",
    """)
    rep("tests/test_record_redaction.py", """# after the cleaning would leave half of. `FAKE_OUT` carries it, so no record's `Command:` line does.""", """# after the cleaning would leave half of. `FAKE_OUT` carries it, so no `Command:` line holds it.""")
    rep("tests/test_record_redaction.py", """    scripts = [
            p.relative_to(ROOT).as_posix()
            for p in [*(ROOT / "plugins" / "factory" / "scripts").glob("*.py"), ROOT / "scripts" / "sdlc.py"]
        ]  # fmt: skip""", """    factory_scripts = (ROOT / "plugins" / "factory" / "scripts").glob("*.py")
        scripts = [p.relative_to(ROOT).as_posix() for p in [*factory_scripts, ROOT / "scripts" / "sdlc.py"]]""")
    EOF
    uv run --group dev ruff format tests/test_record_redaction.py >/dev/null; uv run --group dev ruff check . --output-format concise 2>&1 | tail -4; uv run --group dev ruff format --check . | tail -2
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/evidence.py:26:101: E501 Line too long (103 > 100)
    tests/failed_gate.py:24:101: E501 Line too long (122 > 100)
    Found 2 errors.
    557 files already formatted
    [This command modified 5 files you've previously read: tests/failed_gate.py, tests/test_modules.py, plugins/factory/scripts/parking.py, tests/test_record_redaction.py, plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 67

Command:
    sed -n 21,32p plugins/factory/scripts/evidence.py; sed -n 18,28p tests/failed_gate.py
Exit: 0
Output:
    (`run_records.redacted()`, the one cleaner every committed record of a command's output is
    written through, 839), in the command and in all of the output before the tail is cut; a record
    is committed, so a secret in it would be in history for good. So is each match of a regular
    expression the base branch's `.sdlc/factory.toml` lists in `[evidence] redact` (354): text a host's own
    content check refuses, which the record, vouched and never edited, would otherwise carry into that
    check. The writer is given the list by `factory.evidence_redact()`, its one reader; this module
    reads no config itself. The reply the record sits beside is filed with each such match written the
    same way (`factory._host_redacted()`, 414). Paths are written through `_own_folder()` then
    `_placeholders()` (300, 498), so the checkout is `<path-to-clone>` and no line of it is one the
    repo's scan refuses.
    summaries are one shard's alone (645): then the block's ids are named, once each, unless it is cut
    (`... and <k> more`), names an error, a ruff finding or a file to reformat, or no `FAILED` line.
    An id holding `HIDDEN`, the mark a record writes for a credential or a match of the base
    branch's `[evidence] redact` (839), names nothing either: run alone, a half-hidden id matches no
    test, and a run that finds none would read as a pass. Anything else (a variable unset, a file
    or attempt that can't be read, a ruff, format or validate failure, which stops `check.sh` before
    pytest, fewer or more ids than the count) names none, and the whole check runs. Standard library alone; it writes nothing.
    """

    from __future__ import annotations

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(f, a, b):
        p = Path(f); t = p.read_text(); assert a in t, (f, a); p.write_text(t.replace(a, b, 1))
    rep("plugins/factory/scripts/evidence.py", """is committed, so a secret in it would be in history for good. So is each match of a regular
    expression the base branch's `.sdlc/factory.toml` lists in `[evidence] redact` (354): text a host's own
    content check refuses, which the record, vouched and never edited, would otherwise carry into that
    check.""", """is committed, so a secret in it would be in history for good. So is each match of a regular
    expression the base branch's `.sdlc/factory.toml` lists in `[evidence] redact` (354): text a
    host's own content check refuses, which the record, vouched and never edited, would otherwise
    carry into that check.""")
    rep("tests/failed_gate.py", """pytest, fewer or more ids than the count) names none, and the whole check runs. Standard library alone; it writes nothing.""", """pytest, fewer or more ids than the count) names none, and the whole check runs. Standard library
    alone; it writes nothing.""")
    EOF
    uv run --group dev ruff check . --output-format concise 2>&1 | tail -2; uv run --group dev ruff format --check . | tail -1
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/evidence.py:28:101: E501 Line too long (111 > 100)
    Found 1 error.
    557 files already formatted
    [This command modified 2 files you've previously read: plugins/factory/scripts/evidence.py, tests/failed_gate.py. Call Read before editing.]

### Call 69

Command:
    uv run --group dev ruff check . --output-format concise 2>&1 | tail -1 && timeout 800 uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_record_redaction.py tests/test_evidence_record.py tests/test_modules.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_failed_gate.py tests/test_hand_gate.py tests/test_land_checks.py tests/test_evidence.py 2>&1 | grep -E "^FAILED|^ERROR|passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    Found 1 error.
    922 passed in 230.84s (0:03:50)

### Call 70

Command:
    uv run --group dev ruff check . --output-format concise 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/evidence.py:30:101: E501 Line too long (113 > 100)
    Found 1 error.

### Call 71

Command:
    uv run --group dev ruff check . --output-format concise 2>&1 | tail -1; git diff --stat
Exit: 0
Output:
    All checks passed!
     plugins/factory/scripts/evidence.py |  84 ++++++------------------
     plugins/factory/scripts/factory.py  | 127 +++++++++++++++++++++---------------
     plugins/factory/scripts/parking.py  |  15 +++--
     scripts/run_records.py              | 122 ++++++++++++++++++++++++++++++++++
     scripts/sdlc.py                     |  15 +++++
     tests/failed_gate.py                |  15 ++++-
     tests/test_evidence_record.py       |  16 +++--
     tests/test_factory_gate.py          |  40 ++++++++++++
     tests/test_factory_loop.py          |   4 +-
     tests/test_factory_park.py          |  18 +++++
     tests/test_failed_gate.py           |  11 ++++
     tests/test_hand_gate.py             |  26 ++++++++
     tests/test_land_checks.py           |  30 +++++++++
     tests/test_modules.py               |  11 ++--
     14 files changed, 396 insertions(+), 138 deletions(-)

### Call 72

Command:
    grep -n 'rf"""(\\b{SECRET_NAME}\|(re.compile(rf"\\A(?:(?!{PRIVATE_BEGIN}).)\*?{PRIVATE_END}", re.S), REDACTED),\|text = REDACTED.join(shape.sub' scripts/run_records.py
Exit: 0
Output:
    3947:    (re.compile(rf"\A(?:(?!{PRIVATE_BEGIN}).)*?{PRIVATE_END}", re.S), REDACTED),
    3955:            rf"""(\b{SECRET_NAME}["']?\s*(?:==?|:(?!:))\s*)("[^"\n]*"|'[^'\n]*'|[^\s,;]+)""",
    3978:        text = REDACTED.join(shape.sub(REDACTED, part) for part in text.split(REDACTED))

### Call 73

Command:
    uv run --group dev pytest -q -p no:cacheprovider "tests/test_record_redaction.py::test_a_comparison_hides_the_value_after_it" "tests/test_record_redaction.py::test_a_test_id_keeps_its_name" "tests/test_record_redaction.py::test_a_key_whose_start_was_cut_is_hidden_to_its_end" "tests/test_record_redaction.py::test_cleaning_twice_is_cleaning_once" 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       assert token =<redacted> 'abc'
    E       assert ('abc' not in "assert toke...acted> 'abc'"
    E           assert token =<redacted> 'abc'
    E       AssertionError: assert 'FAILED tests...ssertionError' == 'FAILED tests...ssertionError'
            text = f"{KEY_LINE}\n{KEY_LINE}\n{PRIVATE_END}\n3 passed"
    >       assert rr.redacted(text) == f"{rr.REDACTED}\n3 passed"
    E       AssertionError: assert 'MIIEvQIBADAN...ed>\n3 passed' == '<redacted>\n3 passed'
    E           3 passed
                    "12 passed",
    E       AssertionError: assert 'GH_TOKEN=<redacted> passed' == 'GH_TOKEN=<redacted> passed'
    FAILED tests/test_record_redaction.py::test_a_comparison_hides_the_value_after_it
    FAILED tests/test_record_redaction.py::test_a_test_id_keeps_its_name - Assert...

### Call 74

Command:
    grep -n "said = run_records.redacted(" -A2 plugins/factory/scripts/factory.py; grep -n "output = run_records.redacted(str(check" plugins/factory/scripts/factory.py; grep -n "value = factory.run_records.redacted(value, shapes)" plugins/factory/scripts/parking.py
Exit: 0
Output:
    8787:                    said = run_records.redacted(
    8788-                        remote_reason(runs[0]["output"]), evidence_redact(root)
    8789-                    )
    14151:        output = run_records.redacted(str(check.get("output") or ""), shapes)
    133:        value = factory.run_records.redacted(value, shapes)

### Call 75

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py::test_a_gate_record_hides_what_the_repo_never_commits tests/test_factory_gate.py::test_a_fallbacks_reason_hides_a_credential tests/test_land_checks.py::test_the_accept_record_hides_what_the_repo_never_commits tests/test_hand_gate.py::test_the_hand_gate_record_hides_what_the_repo_never_commits tests/test_factory_park.py::test_busy_payload_hides_what_the_repo_never_commits 2>&1 | grep -E "^E  +AssertionError|^FAILED|passed|failed" | head -14
Exit: 0
Stages: 1 0 0
Output:
    text = 'GATE: PASS\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: printf "%s\\n" "$FAKE_OUT"; test -z "$FAKE_GATE_FAIL"\nWorktree...RSA PRIVATE KEY-----\n    FAILED tests/test_x.py::TestSecret:<redacted> - assert token =<redacted> \'abc\'\n
    E           AssertionError: the record holds MIIEvQIB…
    E       AssertionError: Fallback: GH_TOKEN=<redacted> was refused
    text = "ACCEPT: PASS\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: d48c058734d9a0c6\n\n- It runs: exit 1, failed, 0.0s\n    MIIEvQ...D RSA PRIVATE KEY-----\n    FAILED tests/test_x.py::TestSecret:<redacted> - assert token =<redacted> 'abc'\n
    E           AssertionError: the record holds MIIEvQIB…
    text = 'GATE: PASS\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: printf "%s\\n" "$FAKE_OUT"; test -z "$FAKE_FAIL"\nBuild: 85ccf3...>\n    <redacted>\n    FAILED tests/test_x.py::TestSecret:<redacted> - assert token =<redacted> <redacted>\n
    E           AssertionError: the record holds widget-4…
    E       AssertionError: {'resource': 'db widget-42', 'holder': 'GH_TOKEN=<redacted>, 'until': 'widget-7'}
    FAILED tests/test_factory_gate.py::test_a_gate_record_hides_what_the_repo_never_commits
    FAILED tests/test_factory_gate.py::test_a_fallbacks_reason_hides_a_credential
    FAILED tests/test_land_checks.py::test_the_accept_record_hides_what_the_repo_never_commits
    FAILED tests/test_hand_gate.py::test_the_hand_gate_record_hides_what_the_repo_never_commits
    FAILED tests/test_factory_park.py::test_busy_payload_hides_what_the_repo_never_commits
    5 failed in 3.70s

### Call 76

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_record_redaction.py::test_an_older_record_is_refused_then_cleaned_then_accepted tests/test_failed_gate.py::test_a_test_id_its_record_hides_part_of_names_none 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: []
    E       assert [] == ['build/gate....te.md:9', ...]
            tail = [f"FAILED tests/t.py::test_y[token=<redacted>, "1 failed in 1.0s"]
            ids, why = failed_gate.named(str(_record(tmp_path, tail)), "1")
    E       AssertionError: the 1 test id attempt 1 of the red gate names
    E       assert (['tests/t.py::test_y[token=<redacted> is None)
    tests/test_failed_gate.py:194: AssertionError
    FAILED tests/test_record_redaction.py::test_an_older_record_is_refused_then_cleaned_then_accepted

### Call 77

Command:
    grep -n "        if vouched(root, folder, path):" plugins/factory/scripts/factory.py; grep -n 'names a test id its record hides part of"' tests/failed_gate.py
Exit: 0
Output:
    4661:            if vouched(root, folder, path):
    7533:        if vouched(root, folder, path):
    98:        return None, f"attempt {attempt}'s tail names a test id its record hides part of"
    123:        return None, f"{where} names a test id its record hides part of"

### Call 78

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_record_redaction.py::test_an_older_record_is_refused_then_cleaned_then_accepted tests/test_failed_gate.py::test_a_test_id_its_record_hides_part_of_names_none 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: still the script's record
    E       assert False
            tail = [f"FAILED tests/t.py::test_y[token=<redacted>, "1 failed in 1.0s"]
            ids, why = failed_gate.named(str(_record(tmp_path, tail)), "1")
            block = [f"FAILED tests/t.py::test_y[token=<redacted>
            ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    E       AssertionError: the 1 test id attempt 1's remote failures block names
    E       assert (['tests/t.py::test_y[token=<redacted> is None)

### Call 79

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_record_redaction.py::test_an_older_record_is_refused_then_cleaned_then_accepted 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'changed': [], 'left': ['build/gate.md:9', 'build/gate.md:14', 'build/gate.md:15', 'build/gate.md:16', 'build/gate.md:17', 'build/round-1.gate.md:9', ...]}
    E       assert (1 == 0)
    FAILED tests/test_record_redaction.py::test_an_older_record_is_refused_then_cleaned_then_accepted
    1 failed in 0.28s

### Call 80

Command:
    git grep -n "evidence\] redact\|redact =\|<redacted>" -- README.md docs plugins/factory/README.md AGENTS.md | head -20; grep -n "build/gate.md\|hand gate\|sdlc.py gate" docs/REFERENCE.md | head -12; grep -n "bisect_check" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1913:# redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
    plugins/factory/README.md:1991:`[evidence] redact` is for a host whose `[commands] check` refuses a pattern in its tracked text: a
    869:(`plugins/factory/README.md`, *Per-command slots*). A gate run by hand (`sdlc.py gate`) keeps a
    870:hold in the factory's shape while it runs, so the hand gate's hold counts on the board's machine
    895:command such a session runs, and the hand gate's check (`sdlc.py gate`) run with `SDLC_CPUS` set
    898:default pool of 18 on 18 cores a gate is told 13 and an agent session 1; for a hand gate without
    1016:build. They are read from the base branch alone, and ship and the hand gate still run `check`.
    2015:`gate it green` while a `gate` reason (`- ESCALATED: gate: <why>`) has no green hand gate on the
    2088:`/sdlc-factory:decide`, each gate reason by a current green hand gate) moves to Ready, its row
    2274:**The gate, run by hand.** `sdlc.py gate NNN` runs the base branch's `[commands] check` (never the
    2276:30 minutes, and adds the attempt to `.sdlc/work/NNN-slug/build/gate.md` in the factory's gate
    2293:git common dir, outside every worktree, and the factory reads a green hand gate only while a line
    2294:there vouches for it, so a `build/gate.md` written by hand clears nothing; `sdlc.py gate` refuses
    2301:the hand gate takes a gate's weight from the factory's pool of machine slots (`[machine] slots`,
    566:  by prefix; with `[commands] bisect_check` on the base branch, each prefix below the red tip that
    570:  it, that remote runs first when it pays, told the same, its 75 falling back to `bisect_check`
    585:  the change at fault, its reason naming `bisect_check`; a bisect's pass only settles the bisect,

### Call 81

Command:
    sed -n 1905,1920p plugins/factory/README.md; sed -n 1985,2005p plugins/factory/README.md; sed -n 2274,2300p docs/REFERENCE.md; sed -n 560,590p plugins/factory/README.md
Exit: 0
Output:
      here, as `land_remote`'s does to `check`. A remote runs first only when it pays (575): where
      the step's local figure, the 90th percentile of its own command's last 20 `seconds` in the
      machine history by step, level and scope, is under `REMOTE_PAYS` (2) times its remote key's
      overhead, the median of the remote's last 20 runs' seconds less the `SDLC-REMOTE-CHECK:
      <seconds>` its output gave, the remote doesn't run and the local command runs here at once on a
      gate's share (`remote_pays()`), the attempt saying `Weighed: … so here` where `Remote:` would
      stand, with a `why`; a remote the rule chose says `Weighed: … so remote` right before its
      `Remote:` line. With fewer than 5 of either figure, the remote runs first as it would without
      the rule, and no `Weighed:` line is written. A remote's last `SDLC-REMOTE-WARN: <text>` line,
      any host's, is a signal for the person alone (602): `_held_run()` keeps its text, control
      characters dropped and cut to `WARNING_CUT` (300), in `REMOTE_WARNING` in the git common dir,
      which a later remote run ending without one removes (one that timed out leaves it); the gate's
      JSON carries it as `remote_warning`, `check` says it on stderr, and `status` shows it under
      `■ Machine`. It never changes a verdict, an exit or a record line. A bisect's red next to a green ejects
      the change at fault, its reason naming `bisect_check`; a bisect's pass only settles the bisect,
      never the tip, a `TIP GATE:` or a `gate=` kind, and the new tip is gated by `check` (or
      `land_remote`). The loop
      says `train: gate reused from round-<N> on <change>`, and the change's `runs/land-train.md` a
      `REUSED GATE:` line. Its commit's `Sdlc-Landed:` line says what made the landing ask,
      `signals=<kind>,…|none|unknown` (817): the signal kinds of the reading that decided it, the

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(f, a, b):
        p = Path(f); t = p.read_text(); assert t.count(a) == 1, (f, a); p.write_text(t.replace(a, b, 1))
    R = "plugins/factory/README.md"
    rep(R, """[evidence]                                 # what an evidence record never holds, beyond a
                                               # credential, read from the base branch
    # redact = ['(?i)\\bwidget-\\d+\\b']          # each match written as <redacted> in a record's
                                               # commands, output and whys, and in the filed
                                               # reply: text your own check
                                               # refuses in any committed file""", """[evidence]                                 # what a committed record never holds, beyond a
                                               # credential, read from the base branch
    # redact = ['(?i)\\bwidget-\\d+\\b']          # each match written as <redacted> in an evidence
                                               # record's commands, output and whys, the filed
                                               # reply, and every gate's, acceptance check's and
                                               # park's record of what a command printed: text
                                               # your own check refuses in any committed file""")
    rep(R, """draft is committed with the change and copied into its `spec.md`), and `defuse` rewrites a
    change's reply filed before the rule.""", """draft is committed with the change and copied into its `spec.md`), and `defuse` rewrites a
    change's reply filed before the rule.

    Every record a change commits of what a command printed is cleaned the same way, with each
    credential shape an evidence record hides (a private key, a token, an `Authorization:<redacted>
    value, a `NAME=value`, `NAME: value` or `NAME == value` whose name holds a secret's word) written as
    `<redacted>` too: a gate's output, a remote's `Fallback:` reason, each acceptance check's output
    and problem lines in `build/land-accept.md`, and what a busy gate says is held, by whom and until
    when in its park. The whole output is cleaned before it is cut to its last 80 lines, so a key the
    cut falls inside is hidden whole; a test id's `::` is never read as a secret's name, so a failing
    test keeps its name unless its own parameters hold a secret. The gate and the checks are judged by
    what they really printed; only the record is cleaned, never its own lines. A landing, and the
    approver, stop on a record filed before this rule whose output still holds such text, naming its
    file and line, never the text; `defuse` cleans that output alone, and a record the ledger vouched
    for is vouched for again, so it still counts as the script's. A person's own files, such as the
    intent, are never searched for the credential shapes.""")
    rep(R, """  no reuse settles runs it in `check`'s place, told the tip's red gate record by absolute path
      (`SDLC_RED_GATE`) and the red attempt (`SDLC_RED_ATTEMPT`), its attempt""", """  no reuse settles runs it in `check`'s place, told the tip's red gate record by absolute path
      (`SDLC_RED_GATE`) and the red attempt (`SDLC_RED_ATTEMPT`); a `bisect_check` that reads failing
      test ids from that record runs the whole check when an id holds `<redacted>`, since run alone a
      half-hidden id matches nothing and would read as a pass; its attempt""")
    F = "docs/REFERENCE.md"
    rep(F, """`Seconds:`, `Waited:` and `Tree:` lines and the last 80 lines of its output, the main checkout and the change's checkout
    written `<path-to-clone>`,""", """`Seconds:`, `Waited:` and `Tree:` lines and the last 80 lines of its output, each credential (a
    private key, a token, an `Authorization:<redacted>
    secret's word) and each match of the base branch's `.sdlc/factory.toml` `[evidence] redact`
    written `<redacted>`, whether or not the factory is enabled, all of the output cleaned before it is
    cut; the main checkout and the change's checkout
    written `<path-to-clone>`,""")
    EOF
    git diff --stat -- plugins/factory/README.md docs/REFERENCE.md
Exit: 0
Output:
     docs/REFERENCE.md         |  6 +++++-
     plugins/factory/README.md | 29 +++++++++++++++++++++++------
     2 files changed, 28 insertions(+), 7 deletions(-)

### Call 83

Command:
    git grep -n "SECRET_SHAPES\|SECRET_NAME\|_evidence_table\|evidence\.REDACTED\|redacted_calls\|forbidden_lines\|factory.py defuse\|\bdefuse\b" -- README.md docs plugins/factory/README.md AGENTS.md scripts/*.py plugins/factory/scripts/*.py | grep -v "def \|^scripts/run_records.py:39[45]" | head -30
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/README.md:605:  the text. `factory.py defuse NNN` rewrites a folder's lines; a term in the change's code or
    plugins/factory/README.md:1871:file and line; `factory.py defuse NNN` rewrites it the same way.
    plugins/factory/README.md:2001:draft is committed with the change and copied into its `spec.md`), and `defuse` rewrites a
    plugins/factory/README.md:2014:file and line, never the text; `defuse` cleans that output alone, and a record the ledger vouched
    plugins/factory/scripts/evidence.py:685:    redacted (`redacted_calls()`, 354), vouched for before it is written. Raises OSError when it
    plugins/factory/scripts/evidence.py:699:    told = evidence_run_text(k, session, task, redacted_calls(calls, shapes))
    plugins/factory/scripts/factory.py:302:    "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold",
    plugins/factory/scripts/factory.py:7498:            "rewrite them (factory.py defuse <id> rewrites the shapes), then land again\n"
    plugins/factory/scripts/factory.py:7511:    """Rewrite each line in the change's folder that `forbidden_lines()` names, through
    plugins/factory/scripts/factory.py:7523:    for rel in sorted({line.rsplit(":", 1)[0] for line in forbidden_lines(folder, root)}):
    plugins/factory/scripts/factory.py:7541:    left = forbidden_lines(folder, root)
    plugins/factory/scripts/factory.py:7549:    "defuse",
    plugins/factory/scripts/factory.py:13323:    if task == "approve" and (lines := forbidden_lines(folder, root)):
    plugins/factory/scripts/factory.py:13327:            {**out, "problem": why + more + f"; factory.py defuse {folder.name.split('-', 1)[0]}"},
    plugins/factory/scripts/train.py:2631:    (`factory.forbidden_lines()`: a home path, a change cited by its bare number, a term of the
    plugins/factory/scripts/train.py:2642:    in_folders = [f"{f.name}/{line}" for f in folders for line in factory.forbidden_lines(f, root)]
    plugins/factory/scripts/train.py:2659:    or isn't UTF-8, is skipped, as `factory.forbidden_lines()` skips one. When git can't list the
    scripts/run_records.py:3939:SECRET_NAME = <redacted>
    scripts/run_records.py:3971:    """`text` with each credential shape (`SECRET_SHAPES`), then each of the host's `shapes` (the
    scripts/run_records.py:3975:    for shape, mark in SECRET_SHAPES:

### Call 84

Command:
    sed -n 598,608p plugins/factory/README.md; sed -n 1864,1872p plugins/factory/README.md; sed -n 2626,2640p plugins/factory/scripts/train.py; sed -n 7488,7500p plugins/factory/scripts/factory.py; sed -n 13316,13328p plugins/factory/scripts/factory.py
Exit: 0
Output:
            said = "\n".join(f"  {line}" for line in in_folders)
            parts.append(
                "in the change folders close would push (a home path, a change cited by its bare "
                f"number, a term in .sdlc/terms.local):\n{said}\n"
                "rewrite them (factory.py defuse <id> rewrites the shapes), then land again\n"
            )
        if pushed:
            with (folder / run_records.MENDED).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind}\n")
        # The reply is filed for the person to read, and the run stops on the edit (276) or the move.
        if edited or moved:
            return emit({**out, "problem": "; ".join(p for p in (edited, moved) if p)}, 1)
        # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in
        # the folder the change will commit, is said now, not first at the landing's gate.
        if task == "approve" and (lines := forbidden_lines(folder, root)):
            why = f"the folder holds lines the repo's scan refuses: {', '.join(lines[:5])}"
            more = f" and {len(lines) - 5} more" if len(lines) > 5 else ""
            return emit(
                {**out, "problem": why + more + f"; factory.py defuse {folder.name.split('-', 1)[0]}"},
                1,

### Call 85

Command:
    grep -rn "a term in .sdlc/terms.local)" tests/ | head; python3 - <<'EOF'
    from pathlib import Path
    def rep(f, a, b):
        p = Path(f); t = p.read_text(); assert t.count(a) == 1, (f, a); p.write_text(t.replace(a, b, 1))
    rep("plugins/factory/README.md", """  own worktree, for what the repo's leak scan refuses (a home path, a change cited by its bare
      number, a term in the main checkout's `.sdlc/terms.local`), and every""", """  own worktree, for what the repo's leak scan refuses (a home path, a change cited by its bare
      number, a term in the main checkout's `.sdlc/terms.local`, and, in a record of what a command
      printed, a credential or a match of `[evidence] redact`), and every""")
    rep("plugins/factory/scripts/train.py", """    (`factory.forbidden_lines()`: a home path, a change cited by its bare number, a term of the
        main checkout's `.sdlc/terms.local`), which close pushes;""", """    (`factory.forbidden_lines()`: a home path, a change cited by its bare number, a term of the
        main checkout's `.sdlc/terms.local`, or, in a record of what a command printed, a credential
        or a match of `[evidence] redact`, 839), which close pushes;""")
    rep("plugins/factory/scripts/factory.py", """            "in the change folders close would push (a home path, a change cited by its bare "
                f"number, a term in .sdlc/terms.local):\\n{said}\\n\"""", """            "in the change folders close would push (a home path, a change cited by its bare "
                "number, a term in .sdlc/terms.local, a secret in a record of a command's output):"
                f"\\n{said}\\n\"""")
    EOF
    grep -n "a secret in a record" plugins/factory/scripts/factory.py
Exit: 0
Output:
    7497:            "number, a term in .sdlc/terms.local, a secret in a record of a command's output):"

### Call 86

Command:
    git grep -n "run_records.py\b.*\|evidence.py" -- docs/CONTRIBUTING.md | head -8; git grep -n "redact" -- docs/CONTRIBUTING.md docs/FEATURES.md docs/PROCESS.md | head
Exit: 0
Stages: 1 0
Output:
    docs/CONTRIBUTING.md:409:Seven tables in `scripts/run_records.py` declare what the plugin's records go through, each once,
    docs/CONTRIBUTING.md:510:change's work was lost or one number given twice. `.sdlc/evidence.py` counts them per release
    docs/CONTRIBUTING.md:589:| `scripts/run_records.py` | the one reader of a factory run's records and the lifecycle tables, loaded by both `sdlc.py` and `factory.py`; pure, as `metrics.py` is |
    docs/CONTRIBUTING.md:590:| `scripts/change_records.py` | the change records' SQLite tables, built from what `retro.py` reads of history through `run_records.py`'s readers, `metrics.parse_trailers()` and `_findings_from_text()` (each stage,
    docs/CONTRIBUTING.md:603:| `plugins/factory/scripts/evidence.py` | the evidence record of each session's own calls, written for the reviewers, and the one judgement of it (a session that ran nothing), loaded and bound as `landing.py` is |
    docs/CONTRIBUTING.md:605:| `plugins/factory/scripts/tuning.py` | `tune`'s figures: each `factory.toml` setting beside what the window's run records show, read through `run_records.py`, loaded and bound as `landing.py` is |

### Call 87

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(f, a, b):
        p = Path(f); t = p.read_text(); assert t.count(a) == 1, (f, a); p.write_text(t.replace(a, b, 1))
    rep("docs/CONTRIBUTING.md", "| `scripts/run_records.py` | the one reader of a factory run's records and the lifecycle tables, loaded", "| `scripts/run_records.py` | the one reader of a factory run's records and the lifecycle tables, and the one cleaner of what a command printed into a record a change commits (`redacted()`), loaded")
    rep("scripts/run_records.py", """readers over them (`reading()`, `card_reading()`, `run_counts()` and the rest). What stays in""", """readers over them (`reading()`, `card_reading()`, `run_counts()` and the rest). And the one
    cleaner of what a command printed into a record a change commits (`redacted()`, `cleaned_record()`,
    839): each credential shape and each match of the base branch's `[evidence] redact`, as the
    factory's evidence record, gates and acceptance checks and the hand gate write it. What stays in""")
    EOF
    uv run --group dev ruff check . --output-format concise | tail -2; uv run --group dev ruff format --check . | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    557 files already formatted
    [This command modified 1 file you've previously read: scripts/run_records.py. Call Read before editing.]

### Call 88

Command:
    timeout 800 uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_record_redaction.py tests/test_failed_gate.py 2>&1 | grep -E "^FAILED|^E  +[A-Z]|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E         Left contains one more item: "plugins/factory/README.md:2012: 'the checks', write acceptance checks, or acceptance"
    E         Use -v to get more diff
    FAILED tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing - asser...
    1 failed, 827 passed in 72.96s (0:01:12)

### Call 89

Command:
    sed -n 2008,2014p plugins/factory/README.md
Exit: 0
Output:
    `<redacted>` too: a gate's output, a remote's `Fallback:` reason, each acceptance check's output
    and problem lines in `build/land-accept.md`, and what a busy gate says is held, by whom and until
    when in its park. The whole output is cleaned before it is cut to its last 80 lines, so a key the
    cut falls inside is hidden whole; a test id's `::` is never read as a secret's name, so a failing
    test keeps its name unless its own parameters hold a secret. The gate and the checks are judged by
    what they really printed; only the record is cleaned, never its own lines. A landing, and the
    approver, stop on a record filed before this rule whose output still holds such text, naming its

### Call 90

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_feature_map.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    16 passed in 2.51s

### Call 91

Command:
    git diff -- plugins/factory/scripts/factory.py scripts/sdlc.py plugins/factory/scripts/parking.py | head -300
Exit: 0
Stages: 0 0
Output:
    +    cut to `BUSY_CUT` characters: marked first, so a cut never leaves half a path unmarked."""
         want = (cfg.get("park") or {}).get("exit")
         if want is None or code != want:
             return None
         found = {m.group(1).lower(): m.group(2) for m in factory.BUSY_RE.finditer(output or "")}

    +    shapes = factory.evidence_redact(root) if root else ()
    +
         def clean(value: str) -> str:
             value = factory.run_records.CONTROL_RE.sub("", " ".join(value.split()))
    +        value = factory.run_records.redacted(value, shapes)
             return (factory._placeholders(value, root) if root else factory._defused(value))[
                 : factory.BUSY_CUT
             ]
    diff --git a/scripts/sdlc.py b/scripts/sdlc.py
    index 8edd4f26d..50692a4fb 100644
    --- a/scripts/sdlc.py
    +++ b/scripts/sdlc.py
    @@ -5300,6 +5300,18 @@ def _base_factory_text(home: Path, trunk: str | None) -> str:
         return _git(home, "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}") or ""

### Call 92

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 839 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 0.280 tests/test_failed_gate.py
    remote-gate-time 0.771 tests/test_folder_ignores.py
    remote-gate-time 16.970 tests/test_gate_queue.py
    remote-gate-time 0.905 tests/test_harness.py
    remote-gate-time 91.193 tests/test_land_base.py
    remote-gate-time 3.620 tests/test_metrics.py
    remote-gate-time 13.246 tests/test_questions.py
    remote-gate-time 4.735 tests/test_release_units.py
    remote-gate-time 17.308 tests/test_round_gate.py
    remote-gate-time 0.112 tests/test_run_records.py
    remote-gate-time 20.621 tests/test_sdlc.py
    remote-gate-time 1.259 tests/test_short_questions.py
    remote-gate-time 0.415 tests/test_spawn_git.py
    remote-gate-time 106.609 tests/test_train_patch.py
    remote-gate-time 53.119 tests/test_train_resolve.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionError: 487 git processes
    FAILED tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named - AssertionError: assert {'tests/test_....py': [], ...} == {'tests/test_....py': [], ...}
    Remote gate red (red at gate (4): pytest, gate (1): pytest): run 53167702707

### Call 93

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named 2>&1 | grep -E "^E  " | head -20; grep -n "def test_every_load_of_a_left_out_file_is_named" -B30 tests/test_round_gate.py | grep -n "LOADS\|= {" | head
Exit: 0
Stages: 0 0 0
Output:
    E       AssertionError: assert {'tests/test_....py': [], ...} == {'tests/test_....py': [], ...}
    E
    E         Omitting 11 identical items, use -vv to show
    E         Differing items:
    E         {'tests/test_land_checks.py': ['tests/test_record_redaction.py']} != {'tests/test_land_checks.py': []}
    E         Use -v to get more diff
    20:596-    named = {*round_gate.TRIGGERS, *round_gate.UNTRIGGERED}
    21:597-    named |= {p for paths in round_gate.TRIGGERS.values() for p in paths}

### Call 94

Command:
    sed -n 560,620p tests/test_round_gate.py; grep -n "test_land_checks\|test_record_redaction\|test_evidence_record" tests/round_gate.py | head
Exit: 0
Stages: 0 0
Output:
        for path in round_gate.TRIGGERS:
            if path != "tests/test_retro.py":
                assert "plugins/factory/scripts/train.py" in round_gate.TRIGGERS[path], path


    def test_every_load_of_a_left_out_file_is_named() -> None:
        """Outcome 3: whatever repo code a left-out file's tests import or load is either one of its
        triggers or named in `UNTRIGGERED` with its reason, so a new dependency is a choice made here,
        never a change that slips past a round."""
        unnamed = {
            path: sorted(
                p
                for p in loads(ROOT / path, triggers)
                if p not in triggers and p not in round_gate.UNTRIGGERED
            )
            for path, triggers in round_gate.TRIGGERS.items()
        }
        assert unnamed == {path: [] for path in round_gate.TRIGGERS}
        assert "scripts/retro.py" in loads(ROOT / "tests/test_retro.py")
    62:        for name in ("test_land_question", "test_land_checks", "test_land_base")

### Call 95

Command:
    sed -n 1,50p tests/test_record_redaction.py; tail -20 tests/factory_helpers.py; grep -n "^import\|^from" tests/factory_helpers.py
Exit: 0
Output:
            for p in paths:
                (root / p).parent.mkdir(parents=True, exist_ok=True)
                (root / p).write_text("answered\n", encoding="utf-8")
            reply = "Answered it.\n" + EVIDENCE
            return 0, [reply], None, None, said_calls(reply)

        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 0 and out["answered"], out
        _run(capsys, factory.cmd_snapshot, root, "008", 2)
        return folder
    6:from __future__ import annotations
    8:import importlib.util
    9:import json
    10:import shlex
    11:import shutil
    12:import subprocess
    13:from pathlib import Path
    15:import in_process
    16:import pytest

### Call 96

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_record_redaction.py")
    t = p.read_text()
    s = t.index('rr = factory.run_records\nTOKEN = <redacted>
    e = t.index("# ---------------------------------------------------------------- the cleaner")
    block = t[s:e]
    t = t[:s] + '''rr = factory.run_records
    WIDGET = re.compile(HOST_PATTERN)


    ''' + t[e:]
    t = t.replace("from factory_helpers import ROOT, factory\n", """from factory_helpers import (
        HOST_PATTERN,
        KEY_LINE,
        NOISY,
        PRIVATE,
        PRIVATE_END,
        ROOT,
        TOKEN,
        assert_clean,
        factory,
    )
    """)
    p.write_text(t)
    h = Path("tests/factory_helpers.py")
    ht = h.read_text()
    shared = '''

    # ---------------------------------------------------------------- a noisy command's output (839)
    #
    # What a noisy command prints, for the record writers' tests: a listed pattern, a token, a
    # comparison's value, a failing test's id, and a private key longer than a record's 80-line tail,
    # which a cut after the cleaning would leave half of. `FAKE_OUT` carries it, so no record's
    # `Command:` line holds it. Each secret is built from parts, so no file holds one whole.
    TOKEN = <redacted> + "p_" + "A1b2C3d4" * 5
    PRIVATE = <redacted> + "RSA PRIVATE KEY-----"
    PRIVATE_END = <redacted> + "RSA PRIVATE KEY-----"
    KEY_LINE = "MIIEvQIBADANBgkqhkiG9w0BAQEFAASC" + "Xy7" * 6
    HOST_PATTERN = r"(?i)\\bwidget-\\d+\\b"
    TEST_ID = "FAILED tests/test_x.py::TestSecret:<redacted> - assert token =<redacted> 'abc'"
    NOISY = "\\n".join(
        ["widget-42 is the fixture", f"GH_TOKEN=<redacted>, PRIVATE, *[KEY_LINE] * 100, PRIVATE_END,
         TEST_ID, "1 failed in 0.1s"]
    )  # fmt: skip
    PRINTS_NOISE = 'printf "%s\\\\n" "$FAKE_OUT"'


    def assert_clean(text: str) -> None:
        """`text`, a record, holds no credential, no listed pattern and no line of the key, and keeps
        the failing test's name."""
        for hidden in (TOKEN, "widget-42", KEY_LINE, PRIVATE, PRIVATE_END, "'abc'"):
            assert hidden not in text, f"the record holds {hidden[:8]}…"
        assert "TestSecret:<redacted> in text and factory.run_records.REDACTED in text, text[-600:]
    '''
    h.write_text(ht.rstrip("\n") + "\n" + shared)
    for f in ("tests/test_factory_gate.py",):
        q = Path(f); x = q.read_text()
        x = x.replace("from test_record_redaction import HOST_PATTERN, NOISY, PRINTS_NOISE, TOKEN, assert_clean\n", "")
        x = x.replace("    _verified,\n    factory,\n    needs_uv,\n    sdlc,\n)\n", "    _verified,\n    assert_clean,\n    factory,\n    needs_uv,\n    sdlc,\n)\n", 1)
        q.write_text(x)
    for f, old, new in (
        ("tests/test_factory_park.py", "    from test_record_redaction import HOST_PATTERN, TOKEN\n", "    from factory_helpers import HOST_PATTERN, TOKEN\n"),
        ("tests/test_land_checks.py", "    from test_record_redaction import HOST_PATTERN, NOISY, PRINTS_NOISE, assert_clean\n", "    from factory_helpers import HOST_PATTERN, NOISY, PRINTS_NOISE, assert_clean\n"),
        ("tests/test_hand_gate.py", "    from test_record_redaction import HOST_PATTERN, NOISY, PRINTS_NOISE, assert_clean\n", "    from factory_helpers import HOST_PATTERN, NOISY, PRINTS_NOISE, assert_clean\n"),
    ):
        q = Path(f); x = q.read_text(); assert old in x, f; q.write_text(x.replace(old, new))
    EOF
    grep -n "HOST_PATTERN\|NOISY\|PRINTS_NOISE\|TOKEN\b" tests/test_factory_gate.py | head -5; grep -n "test_evidence_record import HOST_PATTERN" tests/*.py
Exit: 0
Output:
    611:    _gate_config(root, f'{PRINTS_NOISE}; test -z "$FAKE_GATE_FAIL"')
    612:    _on_main(root, f"[evidence]\nredact = ['{HOST_PATTERN}']\n")
    616:    monkeypatch.setenv("FAKE_OUT", NOISY)
    627:        ("FAIL", f'{PRINTS_NOISE}; test -z "$FAKE_GATE_FAIL"'),
    628:        ("PASS", f'{PRINTS_NOISE}; test -z "$FAKE_GATE_FAIL"'),
    tests/test_factory_loop.py:57:from test_evidence_record import HOST_PATTERN, base_redacts

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    q = Path("tests/test_factory_gate.py"); x = q.read_text()
    old = "from factory_helpers import (\n    EVIDENCE,\n    FACTORY_PY,\n    FULL,\n    INTENT,\n    NAME,\n    PRESSURE_SAMPLES,\n    ROOT,\n"
    assert old in x
    x = x.replace(old, "from factory_helpers import (\n    EVIDENCE,\n    FACTORY_PY,\n    FULL,\n    HOST_PATTERN,\n    INTENT,\n    NAME,\n    NOISY,\n    PRESSURE_SAMPLES,\n    PRINTS_NOISE,\n    ROOT,\n    TOKEN,\n", 1)
    q.write_text(x)
    EOF
    uv run --group dev ruff check . --fix --output-format concise | tail -3; uv run --group dev ruff format . | tail -1; uv run --group dev pytest -q -p no:cacheprovider tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named tests/test_record_redaction.py "tests/test_factory_gate.py::test_a_gate_record_hides_what_the_repo_never_commits" tests/test_factory_gate.py::test_a_fallbacks_reason_hides_a_credential tests/test_land_checks.py::test_the_accept_record_hides_what_the_repo_never_commits tests/test_hand_gate.py::test_the_hand_gate_record_hides_what_the_repo_never_commits tests/test_factory_park.py::test_busy_payload_hides_what_the_repo_never_commits 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    Found 2 errors (2 fixed, 0 remaining).
    558 files left unchanged
    .................                                                        [100%]
    17 passed in 23.41s
    [This command modified 2 files you've previously read: tests/test_factory_gate.py, tests/test_record_redaction.py. Call Read before editing.]

### Call 98

Command:
    timeout 800 uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -E "^E  |passed|failed" | head -10; grep -n "def test_the_step_memos_change_no_step" -A40 tests/test_train.py | grep -n "git processes\|<=\|< \|BUDGET" | head
Exit: 0
Stages: 0 0 0
Output:
    E       AssertionError: 487 git processes
    E       assert 487 <= 485
    E        +  where 487 = len([('-C', '<tmp>/pytest-of-<user>/pytest-8989/test_the_step_memos_...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others',
    1 failed in 7.24s
    8:1431-    `TRAIN_GIT_BOUND` git processes, every in-process step's and `sdlc.py` call's counted."""
    33:1456-    assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"

### Call 99

Command:
    awk 'NR>=8640 && NR<=8700 && /cfg/ {print NR": "$0}' plugins/factory/scripts/factory.py | head; grep -n "TRAIN_GIT_BOUND =" -B4 tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_train.py-1415-# (596), each reply read and its checked record vouched, the bound that exactly. 547 with the
    tests/test_train.py-1416-# put-back's one `git status` for the edits left outside the ejected change's folder (634). 494
    tests/test_train.py-1417-# once each `sdlc.py` command asks git each question once (671), the bound that exactly. 485 once
    tests/test_train.py-1418-# `train --begin` asks no change's paths (817), the bound that exactly.
    tests/test_train.py:1419:TRAIN_GIT_BOUND = 485

### Call 100

Command:
    awk 'NR>=8620 && NR<=8790 && /cfg|load_config/ {print NR": "$0}' plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    8727:     cfg = load_config(root)[0]
    8730:     machine = cfg["machine"]

### Call 101

Command:
    sed -n 8724,8732p plugins/factory/scripts/factory.py
Exit: 0
Output:
            report = round_report(folder, n)
            if why := _unvouched_refusal(root, folder, path):
                return emit({"change": folder.name, "refusals": [why]}, 1)
        cfg = load_config(root)[0]
        # A landing's gate goes ahead of every build round's (309 R5).
        level = "land" if land else "normal"
        machine = cfg["machine"]
        cpus = machine_pool.machine_share(machine["gate_weight"], machine["slots"])
        # 567 R2, 572 R2, R3: a gate whose command the base branch also names a remote form of runs

### Call 102

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text()
    def rep(a, b):
        global t; assert t.count(a) == 1, a; t = t.replace(a, b)
    rep("""    cfg = load_config(root)[0]
        # A landing's gate goes ahead of every build round's (309 R5).""", """    cfg = load_config(root)[0]
        # 839: what the record hides of the output, the base branch's `[evidence] redact` as `cfg`
        # already read it.
        shapes = run_records.redact_shapes(cfg["evidence"])
        # A landing's gate goes ahead of every build round's (309 R5).""")
    rep("""                    said = run_records.redacted(
                            remote_reason(runs[0]["output"]), evidence_redact(root)
                        )
                        reason = _placeholders(said, root)""", """                    said = run_records.redacted(remote_reason(runs[0]["output"]), shapes)
                        reason = _placeholders(said, root)""")
    rep("""    output = _placeholders(run_records.redacted(output, evidence_redact(root)), root)""", """    output = _placeholders(run_records.redacted(output, shapes), root)""")
    p.write_text(t)
    EOF
    timeout 800 uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -E "^E  +assert|passed|failed" | head -3
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 7.88s

### Call 103

Command:
    uv run --group dev ruff check . --output-format concise | tail -1 && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py::test_a_gate_record_hides_what_the_repo_never_commits tests/test_factory_gate.py::test_a_fallbacks_reason_hides_a_credential tests/test_factory_gate.py::test_a_fallbacks_reason_names_no_path_here 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    558 files already formatted
    3 passed in 0.99s

### Call 104

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 839 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 105

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 839 2>&1 | tail -3; echo "exit=$?"
Exit: 0
Output:
    839-gate-records-hide-what-they-should: this code already passed an earlier check (2027-01-01T17:02:10Z), which the round's snapshot takes as its gate; nothing ran
    exit=0

### Call 106

Command:
    git status --short; git diff --stat | tail -1; git log --oneline -1
Exit: 0
Output:
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/train.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/factory_helpers.py
     M tests/failed_gate.py
     M tests/test_evidence_record.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_factory_park.py
     M tests/test_failed_gate.py
     M tests/test_hand_gate.py
     M tests/test_land_checks.py
     M tests/test_modules.py
    ?? .sdlc/work/
    ?? tests/test_record_redaction.py
     19 files changed, 467 insertions(+), 150 deletions(-)
    3dcb5903b Close 817-a-landing-records-what-made-it-ask

