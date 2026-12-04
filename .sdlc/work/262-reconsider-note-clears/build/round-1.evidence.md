# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b20579a2-d6a7-4722-9fc6-8b9506bc84ec
Task: build

### Call 1

Command:
    ls .sdlc/work/262-reconsider-note-clears && cat .sdlc/work/262-reconsider-note-clears/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `plugins/factory/skills/decide/SKILL.md` needs no new step: a look is already asked one at a
      time. Its prose may name the reconsider look beside the others.
    - Tests in `tests/test_factory_decisions.py` and the `needs_of()` tests.
    - Nits taken in: 2026-11-22-23, 2026-11-21-38, 2026-11-20-58

    ## Constraints

    - `decide` answers nothing itself and its WAIT is unchanged: the reconsider note is one more
      look, recorded `seen` or in the person's words.
    - `sdlc.py` reads factory records only through `factory_records.py` (AGENTS.md, *The factory*).
    - An ESCALATE stays a landing signal; acknowledging the note never approves the change.

    ## Open questions

    - Should a change that is restarted with the person's words also count its reconsider note as
      answered, or is the archive enough?
    ?? .sdlc/work/262-reconsider-note-clears/
    43b77a1 File 2026-12-04-40
    f4a60d2 File 2026-12-04-39
    0620d85 Close 256-land-step-placeholders

### Call 2

Command:
    ls .sdlc/work/262-reconsider-note-clears/runs; grep -n "2026-11-22-23\|2026-11-21-38\|2026-11-20-58\|2026-12-04-39" -A8 .sdlc/work/inbox.md
Exit: 0
Output:
    --
    428:## [2026-11-22-23] [nit] `_park_deadline_at()` runs a `git show` for each build-stage change inside the status loop.
    429-
    430-Raised by the code review of 229-park-hardening, round 1: scripts/sdlc.py:11036: `_park_deadline_at()` runs a `git show` for each build-stage change inside the status loop. Read it once before the loop, as `_gate_jobs_at()` is.
    431-
    432-Theme: refactor
    433-Paths: scripts/sdlc.py
    434-Cost: S
    435-Value: low
    436-Raised by: 229-park-hardening (correctness)
    --
    785:## [2026-12-04-39] [bug] An escalated factory change stays under Needs you after every decision is answered
    786-
    787-`needs_of()` (`scripts/sdlc.py`, ~line 5562) adds "reconsider the approach" for any `decision.md` with a `## Reconsider the approach` section, and nothing clears it but landing or a rebuild: `/sdlc-factory:decide` answers every ledger i
    788-
    789-Severity: low
    790-Paths: scripts/sdlc.py, plugins/factory/skills/decide/SKILL.md, plugins/factory/scripts/factory.py
    791-Introduced by: 107-board-needs-you
    792-Theme: factory
    793-

### Call 3

Command:
    grep -n -i "reconsider" scripts/*.py plugins/factory/scripts/*.py plugins/factory/skills/*/*.md plugins/factory/agents/*.md tests/*.py | head -80
Exit: 0
Output:
    tests/test_factory_decisions.py:1057:    assert code == 0 and "decision-1.md" in prompt and "Reconsider" not in prompt
    tests/test_factory_decisions.py:1106:    (folder / "decision.md").write_text(RECONSIDERED, encoding="utf-8")
    tests/test_factory_loop.py:19:    RECONSIDERED,
    tests/test_factory_loop.py:1176:def test_an_exhausted_run_must_escalate_and_ask_to_reconsider(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1185:    assert out["next"] == "stop" and "Reconsider the approach" in out["problems"][0]
    tests/test_factory_loop.py:1188:    decision.write_text("DECISION: ESCALATE\n\nStuck.\n\n## Reconsider the approach\n\nSplit it.\n")
    tests/test_factory_loop.py:1214:    assert out["next"] == "stop" and "Reconsider the approach" in out["problems"][0]
    tests/test_factory_loop.py:1215:    (folder / "decision.md").write_text(RECONSIDERED)
    tests/test_factory_loop.py:1230:    (folder / "decision-1.md").write_text(RECONSIDERED)
    tests/test_factory_loop.py:1284:    "Under `## Reconsider the approach`, name the next step you'd take: a requirement to "
    tests/test_factory_loop.py:1773:    (folder / "decision-1.md").write_text(RECONSIDERED, encoding="utf-8")
    tests/test_factory_loop.py:1868:        "## Reconsider the approach\n\nSplit it.\n",
    tests/test_factory_loop.py:1869:        "## Reconsider the approach  \n\nSplit it.\n",
    tests/test_factory_loop.py:1871:    ids=["look", "backticked-look", "reconsider", "reconsider-trailing-space"],
    tests/test_factory_loop.py:1874:    """246 R12: one readable look reason, or a `## Reconsider the approach` section alone, is a
    tests/test_metrics.py:1283:    assert sdlc.factory_records.RECONSIDER == factory.RECONSIDER
    tests/test_prompts.py:169:def _restart(c: Case, reconsider: bool, words: bool) -> str:
    tests/test_prompts.py:171:        "\n## Reconsider the approach\n\nTry a queue.\n\n## Notes\n\nOld.\n" if reconsider else ""
    tests/test_prompts.py:316:    "build-restart": lambda c: _restart(c, reconsider=False, words=False),
    tests/test_prompts.py:317:    "build-restart-reconsider": lambda c: _restart(c, reconsider=True, words=False),

### Call 4

Command:
    sed -n 5730,5830p scripts/sdlc.py; sed -n 450,600p scripts/factory_records.py
Exit: 0
Output:
            "assumed": assumed, "cost": cost(folder), "reconsider": reconsider,
            "ledger_lines": ledger_lines, "reasons": read["reasons"], "looks": read["looks"],
            "accept": accept_verdict(folder), "specifying": read["specifying"],
        }  # fmt: skip


    def accept_verdict(folder: Path) -> str | None:
        """The verdict of the last attempt in the landing's acceptance record (`LAND_ACCEPT`), `PASS`
        or `FAIL`; None before one ran, or when its last attempt has no verdict line."""
        try:
            attempts = gate_attempts(folder / LAND_ACCEPT)
        except OSError:
            return None
        return attempts[-1]["verdict"] if attempts else None


    def reviewed(folder: Path, n: int) -> int:
        """How many replies in `reviews/round-<n>/` hold a verdict `opening()` reads, `verified.md`
        aside."""
        count = 0

### Call 5

Command:
    grep -n "def escalation_reasons\|def reasons\|def cmd_decisions\|def file_looks\|\"look\"\|'look'" plugins/factory/scripts/factory.py | head -40; sed -n 2520,2550p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def reconsider_section(text: str) -> str | None:
        """A decision's `## Reconsider the approach` section, its heading and lines up to the next
        `## ` heading, word for word; None when it has none."""
        lines = text.splitlines()
        if RECONSIDER not in [line.strip() for line in lines]:
            return None
        start = [line.strip() for line in lines].index(RECONSIDER)
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        return "\n".join(lines[start:end]).rstrip()


    def restart_state(folder: Path) -> tuple[dict | None, str | None]:
        """Whether a change at `stage: test` can go back to the factory, and how, or why not: the one
        reading `start` reports and `restart` acts on. An ESCALATE in `decision.md` goes back as
        `decision-<n>.md`, its new run starting at round R, one past the newest round built or
        reviewed. With no `decision.md`, a restart record for a round not yet built, whose archive
        exists, is a restart cut short, to finish. A READY, a decision that won't read, or neither,
        is refused. Writes nothing."""

### Call 6

Command:
    sed -n 2700,3000p plugins/factory/scripts/factory.py
Exit: 0
Output:
            body = path.read_text(encoding="utf-8") if path.is_file() else "# Decisions\n\n"
            body += "" if body.endswith("\n") else "\n"
            lines = []
            for line in (body + "".join(new_lines)).splitlines(keepends=True):
                m = LEDGER_RE.match(line)
                if m and m.group(1) == " " and m.group(2) in marks:
                    ticked = "- [x]" + line.rstrip("\r\n")[len("- [ ]") :]
                    line = f"{ticked}{marks[m.group(2)]}\n"
                lines.append(line)
                if m and m.group(2) in fills:
                    lines += fills[m.group(2)]
            path.write_text("".join(lines), encoding="utf-8", newline="\n")
        pending = [d["id"] for d in ledger if d["kind"] == "blocking" and d["open"]]
        assumed = [d["id"] for d in ledger if d["kind"] == "default" and d["open"]]
        bare = [d for d in assumed if len(next(e for e in ledger if e["id"] == d)["options"]) < 2]
        superseded = [k for k, v in marks.items() if v.startswith(SUPERSEDED)]
        return emit(
            {"change": folder.name, "decisions": ledger, "added": added}
            | {"pending": pending, "assumed": assumed, "superseded": superseded, "unmarked": unmarked}
            | {"settled": settled, "unsettled": unsettled, "bare": bare}

### Call 7

Command:
    grep -rn "escalation_reasons\|look_current\|\.reasons(\|factory_records\.reasons\|\breasons(lines" scripts plugins/factory/scripts | grep -v "def "; grep -n "REASON_RE\s*=\|LEDGER_RE\s*=\|LOOK_SOURCE_RE\s*=" scripts/factory_records.py plugins/factory/scripts/factory.py; sed -n 425,450p scripts/factory_records.py
Exit: 0
Output:
    def unwrapped(line: str) -> str:
        """`line` with the one pair of backticks `WRAPPED_RE` finds taken off, as `factory.py`'s
        `unwrapped()` does (a test pins the two); else `line` as it is."""
        m = WRAPPED_RE.match(line)
        if not m:
            return line
        return m.group(1) + (m.group(2) if m.group(2) is not None else m.group(3) + m.group(4))


    def reasons(lines: list[str]) -> list[dict]:
        """A decision's `gate` and `look` reasons, as `factory.py`'s `escalation_reasons()` reads them
        (a test pins the two): each `{"kind", "text"}`, in order."""
        found = []
        for line in lines:
            m = REASON_RE.match(unwrapped(line))
            if not m or re.fullmatch(r"D\d+", m.group(1)):
                continue
            word, text = m.group(1), m.group(2)

### Call 8

Command:
    grep -n "escalation_reasons\|factory_records.reasons\|reconsider_section" tests/*.py | head -30; grep -n "look" plugins/factory/skills/decide/SKILL.md | head -30
Exit: 0
Output:
    tests/test_factory_decisions.py:1522:def test_escalation_reasons_read_the_current_decision_alone(tmp_path) -> None:
    tests/test_factory_decisions.py:1537:    assert factory.escalation_reasons(folder) == [
    tests/test_factory_decisions.py:1546:    assert factory.escalation_reasons(folder) == []
    tests/test_factory_decisions.py:1564:    assert factory.escalation_reasons(folder) == [{"kind": "look", "text": text}]
    tests/test_factory_decisions.py:1595:    assert factory.escalation_reasons(folder) == []
    tests/test_modules.py:523:    "REVISION_RE", "RESTART_RE", "reconsider_section", "spec_counts",
    tests/test_modules.py:758:def test_reconsider_section_is_the_factorys(text) -> None:
    tests/test_modules.py:759:    """240 R1: core's `reconsider_section()` is a copy of `factory.py`'s, giving the same text."""
    tests/test_modules.py:762:    assert records.reconsider_section(text) == factory.reconsider_section(text)
    tests/test_metrics.py:1524:    """145: `factory_reasons()` reads a decision as `escalation_reasons()` does, and
    tests/test_metrics.py:1546:    assert sdlc.factory_records.reasons(text.splitlines()) == factory.escalation_reasons(folder)
    tests/test_metrics.py:1547:    assert len(factory.escalation_reasons(folder)) == 6
    22:escalates the rest, with any other reason it escalates for: a `look`, filed in the
    88:- A `look` item (`kind: look`, the approver's reason in `question`, its `reply` `decision.md`): read
    89:  the decision around it, and ask whether they have looked. The question names what to look at:
    94:  what they checked, as text. A look is never answered for them, and never by an agent.
    128:A look's answer is `→ decided: seen`, or the words they gave for what they checked.

### Call 9

Command:
    sed -n 1515,1600p tests/test_factory_decisions.py; sed -n 1520,1550p tests/test_metrics.py; sed -n 740,765p tests/test_modules.py; sed -n 15,30p plugins/factory/skills/decide/SKILL.md; sed -n 80,100p plugins/factory/skills/decide/SKILL.md
Exit: 0
Output:
    default and why it was chosen (`why`), and each alternative with its notes. Its options:

    - With `options`: the default first, labelled as its option text, then at most three alternatives,
      each its option text, its notes as the option's description. Any more are listed in the
      question's text, for the person to type.
    - With no `options` (a ledger from before them, or a bare line): `keep the default` and `change it`.
      For `change it`, ask what they want instead, as text.

    - A `look` item (`kind: look`, the approver's reason in `question`, its `reply` `decision.md`): read
      the decision around it, and ask whether they have looked. The question names what to look at:
      the reason's text before ` — `, the file, function or contract the approver put first (the whole
      reason, when it has no ` — `), then why. Its answers are `seen` and `checked something`, and the
      question says what each means: `seen` records it as acknowledged and accepted as built, without
      claiming they verified anything; `checked something` records what they verified, so for it, ask
      what they checked, as text. A look is never answered for them, and never by an agent.

    For a blocking item, the first option is the agent's recommendation, marked as such in its
    description. Hold each answer: the option the person chose, or their words when they typed one.
    Never fill in an answer they didn't give; an item dismissed, empty, timed out or refused is left
    open, and said so. These dialogs collect answers and record nothing.

### Call 10

Command:
    sed -n 1750,1785p tests/test_board.py; sed -n 80,120p plugins/factory/agents/approver.md; grep -rn -i "reconsider" docs README.md plugins/factory/README.md | head
Exit: 0
Output:
      - `- ESCALATED: look: <what to look at> — <why>` for anything else the person must look at: a
        Critical or High finding still open, a disagreement, a departure from the spec, a requirement
        with no test, or what touches a destructive operation, a secret or a published interface the
        person hasn't approved. Start with its target, the file, function or contract to see
        (`scripts/drafts.py: purge()`), then ` — ` and why it needs their eyes. The person
        acknowledges it in `/sdlc-factory:decide`, where the question names that target.

      An open ledger line keeps its own form (above). A reason with no line of its own is one the
      person can't clear without a rebuild, so give each its line, and keep `## Reconsider the
      approach` for a run that can't converge.
    - **For the person at ship**: what to look at first in the diff, and each published interface
      the change touches that the person already approved (above), with where they approved it.
    - **The release impact you propose**, on a line of its own, exactly `- IMPACT: <major|minor|patch|none>
      — <why>`: what someone holding the previous release has to do differently (`major`), can newly
    docs/REFERENCE.md:719:deadline that no stop has recorded yet, and `decide D<n>` for each unticked blocking decision; for an ESCALATE at `test`, `decide D<n>`, `confirm N defaults`, `reconsider the
    docs/REFERENCE.md:749:an unticked line, a look is unacknowledged, a gate reason isn't green, it asks to reconsider the
    docs/REFERENCE.md:1863:*Reconsider the approach* section name one of the spec's requirement ids as a whole word (a ledger
    plugins/factory/README.md:252:  ESCALATE and say, under `## Reconsider the approach`, what kept coming back.
    plugins/factory/README.md:258:  ESCALATE, naming under `## Reconsider the approach` the next step it would take: a requirement to
    plugins/factory/README.md:698:approver's ESCALATE that asks to reconsider the approach or gives a `gate` reason; an open default

### Call 11

Command:
    sed -n 714,724p docs/REFERENCE.md; sed -n 745,753p docs/REFERENCE.md; grep -n "look" plugins/factory/README.md | head -20
Exit: 0
Output:
    `(approver round <R>, look)`, its decide question quoting the target before ` — `),
    `gate it green` while a `gate` reason (`- ESCALATED: gate: <why>`) has no green hand gate on the
    change as it stands (below), and, with no such reason and no decision line at all in its ledger,
    flight), and **Needs you** for
    one with a file that won't read, at any stage, or whatever else it needs from the person, each
    card naming it on a `needs you:` line (the texts `/sdlc:status`'s `■ Needs you` gives, above):
    a run that stopped or a blocking decision at `build`, an ESCALATE at `test` while its ledger holds
    an unticked line, a look is unacknowledged, a gate reason isn't green, it asks to reconsider the
    approach, or it holds no decision at all, a landing that stopped, before its commit or after, and
    a written spec waiting on its approval. Each card's `next:` line names its own tool's command.
    An escalation whose every reason is cleared (each ledger line ticked, each look acknowledged in
    `/sdlc-factory:decide`, each gate reason by a current green hand gate) moves to Ready, badged
    77:  weighed and why it chose the default, asked in a dialog with the default first, and each `look`
    78:  the approver escalated for, naming what to look at (`seen`, acknowledged and accepted as built,
    79:  or what you checked). The approver files no look for a published interface you already approved
    159:- **`/sdlc-factory:review [paths…]`**: has the code and security reviewers look at code no change
    406:| `reviewer-ui` | how the change looks: theme fit, spacing, contrast, overflow at phone width, from screenshots | no |
    577:look = 2                                   # a look taken as seen
    654:a look as seen, a blocking call with its raiser's first option (`answer --by autopilot`), each
    776:(`escapes`), the slice of code to look at (`slice`), a report folder (`report-dir`) and the eval's

### Call 12

Command:
    grep -n "reconsider\|factory_records.reading\|card_reading" scripts/sdlc.py scripts/board.py scripts/closing.py scripts/retro.py | head; grep -n "^def \|^RECONSIDER\|^[A-Z_]* = " scripts/factory_records.py | head -80
Exit: 0
Output:
    150:LAND_STEP = Path("runs") / "land-step.md"
    151:LAND_STOPS = ("stop", "eject")
    152:LAND_STEPS = (
    158:RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
    159:MOVES_RE = re.compile(r"^MOVES: ?(\d*)\s*$")
    160:TRAIN_RE = re.compile(r"^TRAIN: (\d+) of (\d+)\s*$")
    161:WAITS_RE = re.compile(r"^WAITS: (.+?)\s*$")
    162:LAND_TIMES = Path("runs") / "land-times.jsonl"
    163:COSTS = Path("runs") / "costs.jsonl"
    166:PURPOSES = ("spec", "build", "rework", "gate-fix", "mend", "rerun", "land")
    167:WASTE = ("rework", "gate-fix", "mend", "rerun", "ejected", "dropped")
    168:EJECTIONS = Path("runs") / "ejections.jsonl"
    170:CONFLICTS = "conflicts.md"
    173:LAND_TRAIN = Path("runs") / "land-train.md"
    174:TRAIN_GATE_RE = re.compile(r"^GATE: (\d+) (PASS|FAIL) ([0-9a-f]+) (\S+)\s*$")
    175:LAND_ACCEPT = Path("build") / "land-accept.md"
    178:LAND_ASK_RE = re.compile(r"^build/land-(\d+)\.ask\.md$")
    181:PARTS = (*PURPOSES, "ejected", "dropped", "untagged")
    184:def opening(lines: list[str], regex: re.Pattern) -> tuple[int, re.Match] | None:
    195:def no_verdict(n: int, role: str, kind: str = "round") -> str:

### Call 13

Command:
    grep -n "def _vouch\|def _hand_digests\|_park_deadline_at\|_gate_jobs_at" scripts/sdlc.py
Exit: 0
Output:
    3111:def _hand_digests(checkout: Path, paths: list[str]) -> dict[str, str]:
    3289:def _gate_jobs_at(home: Path, trunk: str) -> int:
    3309:def _park_deadline_at(home: Path, trunk: str) -> int:
    3502:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    3581:    jobs = _gate_jobs_at(home, trunk) if factory_enabled(home)[0] else None
    11849:            factory_records.park(Path(root, rec["dir"]), _park_deadline_at(home, a["trunk"]))

### Call 14

Command:
    sed -n 3111,3135p scripts/sdlc.py; sed -n 3285,3330p scripts/sdlc.py; sed -n 3502,3530p scripts/sdlc.py; sed -n 11815,11870p scripts/sdlc.py
Exit: 0
Output:
                else None
            )
            # A gate run by hand (`gate`) says whether the build as it stands is green; a factory
            # run's gate is its own while it builds, and at `test` the hand gate clears a `gate` reason.
            folder = Path(root, rec["dir"])
            hand = not (folder / "runs").is_dir() or rec["stage"] == "test"
            rec["gate"] = hand_gate(folder, home, a["trunk"]) if hand else None
            # What it needs from the person, by the rules the board reads (`needs_of()`); a factory
            # run's decision and ledger only where it ran, and nothing but the two answers kept.
            seen = factory_records.reading(folder) if (folder / "runs").is_dir() else {"problems": []}
            reading = rec | seen | {
                "problems": rec["errors"] + seen["problems"],
                "spec_filled": "spec.md" in rec["artifacts"] and "spec.md" not in rec["unfilled"],
                # A landing stopped before its commit; one stopped after is in the ready list.
                "land_stop": factory_records.read_land_stop(folder) if rec["stage"] == "test" else None,
                "mode": "factory" if (folder / "runs").is_dir() else "manual",
                "change": f"{rec['id']}-{rec['slug']}",
                "now": datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
            }  # fmt: skip
            # A landing in flight, and a record that won't read, as the board reads them.

### Call 15

Command:
    grep -n "def _try_lock\|def _unlock\|_unlock\b" scripts/sdlc.py scripts/closing.py | head; 
Exit: 0
Output:
    scripts/closing.py:75:def _msvcrt_unlock(fd: int) -> None:
    scripts/closing.py:88:def _flock_unlock(fd: int) -> None:
    scripts/closing.py:93:_lock, _unlock = (_msvcrt_lock, _msvcrt_unlock) if os.name == "nt" else (_flock_lock, _flock_unlock)
    scripts/closing.py:146:            _unlock(fd)
    scripts/sdlc.py:3414:def _try_lock(fd: int) -> bool:
    scripts/sdlc.py:3463:                closing._unlock(fds[held])
    scripts/sdlc.py:3485:            closing._unlock(fds[held])
    scripts/sdlc.py:3523:            closing._unlock(fd)

### Call 16

Command:
    sed -n 3405,3432p scripts/sdlc.py; sed -n 60,95p scripts/closing.py
Exit: 0
Output:
    def _msvcrt_unlock(fd: int) -> None:
        import msvcrt

        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)


    def _flock_lock(fd: int) -> None:
        import fcntl

        fcntl.flock(fd, fcntl.LOCK_EX)


    def _flock_unlock(fd: int) -> None:
        pass  # closing the descriptor releases a flock


    # Each module is imported only where it exists: neither is at the top of the file.
    _lock, _unlock = (_msvcrt_lock, _msvcrt_unlock) if os.name == "nt" else (_flock_lock, _flock_unlock)

### Call 17

Command:
    sed -n 1,80p tests/test_factory_decisions.py; sed -n 1490,1520p tests/test_factory_decisions.py; sed -n 1600,1640p tests/test_factory_decisions.py; grep -n "needs_of" tests/*.py | head -20; sed -n 236,262p tests/factory_helpers.py
Exit: 0
Output:
    RECONSIDERED = (
        "DECISION: ESCALATE\n\nThe export kept failing review.\n\n"
        "## Reconsider the approach\n\nSplit the writer from the format.\nThen build the CSV first.\n\n"
        "## Notes\n\nNothing else.\n"
    )


    def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
        """A run whose rounds ran out with a change kept every round, escalated by the approver."""
        for n in range(1, rounds + 1):
            _round(root, n, code="CHANGES")
            _verified(root, n, kept=[f"code: code fix {n}"])
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text(decision, encoding="utf-8")
        return folder


    def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_restart, root, "008", words)

### Call 18

Command:
    sed -n 1640,1730p tests/test_factory_decisions.py; grep -n "^def _decision\|^def _ledger_text" -A8 tests/test_factory_decisions.py
Exit: 0
Output:
        assert "decisions still open or assumed in decisions.md" not in signals, signals
    237:def _ledger_text(root: Path) -> str:
    238-    return (root / ".sdlc" / "work" / NAME / "decisions.md").read_text(encoding="utf-8")
    239-
    240-
    241-def test_a_defaults_alternatives_reach_the_ledger_under_its_line(tmp_path, capsys) -> None:
    242-    """137 R1: the OPTION and WHY lines after a DECISION line are filed under its ledger line,
    243-    indented two spaces, in the reply's order; the line after them is no part of it."""
    244-    root = _change(tmp_path)
    245-    _build_report(root, 1, PAGING, "Then the next slice.\n  - OPTION: stray — not a decision's\n")
    --
    377:def _decision(root: Path, *lines: str, head: str = "DECISION: ESCALATE") -> None:
    378-    path = root / ".sdlc" / "work" / NAME / "decision.md"
    379-    path.write_text(head + "\n\nWhy.\n\n" + "".join(lines), encoding="utf-8")
    380-
    381-
    382-def test_the_approver_settles_one_default_and_escalates_another(tmp_path, capsys) -> None:
    383-    """137 R6: a SETTLED default is ticked as the approver's, its sub-lines kept; an ESCALATED one
    384-    stays open, its options filed from the approver's reply; `decision.md` is never edited."""
    385-    root = _change(tmp_path)

### Call 19

Command:
    grep -n '"rebuild"' plugins/factory/scripts/factory.py | head; sed -n 6070,6085p plugins/factory/scripts/factory.py
Exit: 0
Output:
    3119:            out["next"] = "rebuild"
            return prompt, folder / SPEC_DRAFT, False
        restart = state.get("restart")
        if task == "build" and restart and rnd == restart["round"]:
            # A fresh builder, told why the approver escalated: never resumed on the old approach.
            text = (folder / restart["archive"]).read_text(encoding="utf-8")
            prompt = head + prompt_part(
                "build", "restart", before=rnd - 1, rel=rel, archive=restart["archive"], round=rnd
            )
            section = reconsider_section(text)
            if section:
                prompt += "\n\n" + section
            if restart["words"]:
                words = read_restart_words(folder, restart["words"])
                prompt += "\n\n" + prompt_part("build", "restart-words", words=words)
            return prompt, folder / "build" / f"round-{rnd}.md", False
        if task == "build" and upgrade and rnd == upgrade["round"]:

### Call 20

Command:
    sed -n 3095,3130p plugins/factory/scripts/factory.py; grep -n "^def _answer" -A12 tests/test_factory_decisions.py
Exit: 0
Output:
                out["next"], out["then"] = "gate", f"sdlc.py gate {number}"
            else:
                out["next"] = "ship"
        return emit(out)


    @command(
    760:def _answer(root: Path, ident: str, answer: str) -> None:
    761-    path = root / ".sdlc" / "work" / NAME / "decisions.md"
    762-    lines = path.read_text(encoding="utf-8").splitlines()
    763-    lines = [
    764-        "- [x]" + ln[5:] + factory.DECIDED + answer if ln.startswith(f"- [ ] {ident} ") else ln
    765-        for ln in lines
    766-    ]
    767-    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    768-
    769-
    770-def test_ask_says_rebuild_when_an_answer_overturns_a_default(tmp_path, capsys) -> None:
    771-    """137 R14: with a line open, `decide`; once all are answered, an answer that isn't the kept
    772-    default means a rebuild, by `build` for an ESCALATE and by ship for a READY."""

### Call 21

Command:
    cat >> tests/test_factory_decisions.py <<'EOF'


    RECONSIDER_NOTE = (
        "## Reconsider the approach\n\nThe approach is sound. Only its scope was too narrow.\n"
        "Widen it next time.\n\n## Notes\n\nNothing else.\n"
    )
    RECONSIDER_LOOK = "reconsider the approach — The approach is sound."


    def test_an_answered_reconsider_note_leaves_needs_you(tmp_path, capsys) -> None:
        """262: a decision's `## Reconsider the approach` section is filed as one look line, its text
        the section's first sentence; `needs_of()` shows `reconsider the approach` and names decide
        while that look is open, and nothing once the person acknowledges it; `ask` then says ship."""
        root = _escalated_for(tmp_path, capsys, RECONSIDER_NOTE)
        folder = root / ".sdlc" / "work" / NAME
        assert _ledger_text(root) == (
            f"# Decisions\n\n- [ ] D1 (approver round 1, look): {RECONSIDER_LOOK}\n"
        )
        out = _run(capsys, factory.cmd_ask, root, "008", None)[1]
        assert [(i["id"], i["kind"], i["reply"], i["question"]) for i in out["items"]] == [
            ("D1", "look", "decision.md", RECONSIDER_LOOK)
        ], out
        rec = {"stage": "test", "id": "008", "problems": [], **sdlc.factory_records.reading(folder)}
        rec["needs"] = sdlc.needs_of(rec)
        assert rec["needs"] == ["reconsider the approach", "acknowledge D1"]
        assert sdlc.decide_step(rec) == "/sdlc-factory:decide 008" and not sdlc.answered(rec)
        _answer(root, "D1", "seen")
        rec = {"stage": "test", "id": "008", "problems": [], **sdlc.factory_records.reading(folder)}
        assert sdlc.needs_of(rec) == [] and sdlc.answered(rec)
        assert _run(capsys, factory.cmd_ask, root, "008", "D1")[1]["next"] == "ship"


    def test_a_reconsider_note_is_never_filed_from_an_archive(tmp_path, capsys) -> None:
        """262: a restart archives the decision as today: the archived note's look line is history,
        never asked, and the new decision's note is filed again for its own round."""
        root = _escalated_for(tmp_path, capsys, RECONSIDER_NOTE)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").rename(folder / "decision-1.md")
        assert factory.escalation_reasons(folder) == []
        reading = sdlc.factory_records.reading(folder)
        assert (reading["reconsider"], reading["looks"]) == (False, [])
        _round(root, 2)
        _decision(root, RECONSIDER_NOTE)
        assert _run(capsys, factory.cmd_decisions, root, "008")[1]["added"] == ["D2"]
        assert [d["id"] for d in sdlc.factory_records.reading(folder)["looks"]] == ["D2"]


    @pytest.mark.parametrize(
        ("section", "look"),
        [
            ("## Reconsider the approach\n\nSplit it.\nThen the CSV.\n", "Split it."),
            ("  ## Reconsider the approach  \nDrop R3, then\nretry. More.\n", "Drop R3, then retry."),
            ("## Reconsider the approach\n\n## Notes\n\nx\n", None),
            ("## Reconsider the approach\n\nNo full stop at all\n", "No full stop at all"),
        ],
        ids=["two-lines", "wrapped", "empty", "no-stop"],
    )
    def test_the_reconsider_look_is_the_sections_first_sentence(section, look) -> None:
        """262: the look's text, in `factory.py` and core's pinned copy alike."""
        text = "DECISION: ESCALATE\n\nWhy.\n\n" + section
        want = "reconsider the approach" + (f" — {look}" if look else "")
        assert factory.reconsider_look(text) == want
        assert sdlc.factory_records.reconsider_look(text) == want
        assert factory.reconsider_look("DECISION: ESCALATE\n\nWhy.\n") is None
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "reconsider_note or reconsider_look" 2>&1 | tail -15
Exit: 0
Output:
            text = "DECISION: ESCALATE\n\nWhy.\n\n" + section
            want = "reconsider the approach" + (f" — {look}" if look else "")
    >       assert factory.reconsider_look(text) == want
                   ^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_under_test' has no attribute 'reconsider_look'. Did you mean: 'reconsider_section'?

    tests/test_factory_decisions.py:1788: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_an_answered_reconsider_note_leaves_needs_you
    FAILED tests/test_factory_decisions.py::test_a_reconsider_note_is_never_filed_from_an_archive
    FAILED tests/test_factory_decisions.py::test_the_reconsider_look_is_the_sections_first_sentence[two-lines]
    FAILED tests/test_factory_decisions.py::test_the_reconsider_look_is_the_sections_first_sentence[wrapped]
    FAILED tests/test_factory_decisions.py::test_the_reconsider_look_is_the_sections_first_sentence[empty]
    FAILED tests/test_factory_decisions.py::test_the_reconsider_look_is_the_sections_first_sentence[no-stop]
    6 failed, 112 deselected in 1.08s

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        return "\\n".join(lines[start:end]).rstrip()
    '''
    assert s.count(old) == 1
    new = old + '''

    def reconsider_look(text: str) -> str | None:
        """The `look` reason a decision's `## Reconsider the approach` section stands for (262), filed
        in the ledger as the approver's other looks are: `reconsider the approach — <its first
        sentence>`, its lines joined on one line, or `reconsider the approach` alone for an empty
        section; None when it has none."""
        section = reconsider_section(text)
        if section is None:
            return None
        body = " ".join(line.strip() for line in section.splitlines()[1:] if line.strip())
        first = re.match(r"(.+?[.!?])(?=\\s|$)", body)
        sentence = first.group(1) if first else body
        return f"{RECONSIDER_LOOK} — {sentence}" if sentence else RECONSIDER_LOOK
    '''
    s = s.replace(old, new)
    old2 = '''        if word in REASON_KINDS:
                found.append({"kind": word, "text": text})
            else:
                found.append({"kind": "look", "text": f"{word}: {text}"})
        return found


    def look_current('''
    assert s.count(old2) == 1
    s = s.replace(old2, '''        if word in REASON_KINDS:
                found.append({"kind": word, "text": text})
            else:
                found.append({"kind": "look", "text": f"{word}: {text}"})
        if look := reconsider_look("\\n".join(lines)):
            found.append({"kind": "look", "text": look})
        return found


    def look_current(''')
    old3 = '''    found = []
        for line in path.read_text(encoding="utf-8").splitlines():
            m = REASON_RE.match(unwrapped(line))'''
    assert s.count(old3) == 1
    s = s.replace(old3, '''    found = []
        lines = path.read_text(encoding="utf-8").splitlines()
        for line in lines:
            m = REASON_RE.match(unwrapped(line))''')
    old4 = 'RECONSIDER = "## Reconsider the approach"\n'
    assert s.count(old4) == 1
    s = s.replace(old4, old4 + '# The text that opens the look line a `RECONSIDER` section is filed as (`reconsider_look()`).\nRECONSIDER_LOOK = "reconsider the approach"\n')
    p.write_text(s)
    EOF
    sed -n 2726,2745p plugins/factory/scripts/factory.py
Exit: 0
Output:
        path = folder / "decision.md"
        if not path.is_file():
            return [], {}, {}
        settles, escalated, confirms = [], {}, {}
        lines = path.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            if m := SETTLED_RE.match(line):
                settles.append((m.group(1), m.group(2)))
            elif m := CONFIRM_RE.match(line):
                confirms.setdefault(m.group(1), m.group(2))
            elif (m := ESCALATED_RE.match(unwrapped(line))) and m.group(1) not in escalated:
                options, chose = sub_lines(lines[i + 1 :])
                escalated[m.group(1)] = {"why": m.group(2), "options": options, "chose": chose}
        return settles, escalated, confirms


    def escalation_reasons(folder: Path) -> list[dict]:
        """The current `decision.md`'s `gate` and `look` reasons in order, never an archived
        decision's, each `{"kind", "text"}`: a word other than `gate`, `look` or `D<n>` is a `look`,
        its word kept in its text. [] without a decision."""

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    decision's, each `{"kind", "text"}`: a word other than `gate`, `look` or `D<n>` is a `look`,
        its word kept in its text. [] without a decision."""'''
    assert s.count(old) == 1
    s = s.replace(old, '''    decision's, each `{"kind", "text"}`: a word other than `gate`, `look` or `D<n>` is a `look`,
        its word kept in its text, and a `## Reconsider the approach` section one more `look`, last
        (`reconsider_look()`). [] without a decision."""''')
    p.write_text(s)

    p = Path("scripts/factory_records.py")
    s = p.read_text()
    old = 'RECONSIDER = "## Reconsider the approach"\n'
    s = s.replace(old, old + 'RECONSIDER_LOOK = "reconsider the approach"\n')
    old = '''def reasons(lines: list[str]) -> list[dict]:
        """A decision's `gate` and `look` reasons, as `factory.py`'s `escalation_reasons()` reads them
        (a test pins the two): each `{"kind", "text"}`, in order."""'''
    assert s.count(old) == 1
    s = s.replace(old, '''def reasons(lines: list[str]) -> list[dict]:
        """A decision's `gate` and `look` reasons, as `factory.py`'s `escalation_reasons()` reads them
        (a test pins the two): each `{"kind", "text"}`, in order, its Reconsider section's look last
        (`reconsider_look()`)."""''')
    p.write_text(s)
    EOF
    sed -n 444,460p scripts/factory_records.py; sed -n 840,860p scripts/factory_records.py
Exit: 0
Output:
            "escalations": escalations, "unread": unread, "blocking": blocking,
            "defaults": defaults, "looks": looks, "mends": mends,
        }  # fmt: skip


    def reconsider_section(text: str) -> str | None:
        """A decision's `## Reconsider the approach` section, its heading and lines up to the next
        `## ` heading, word for word; None when it has none. A copy of `factory.py`'s, pinned."""
        lines = text.splitlines()
        if RECONSIDER not in [line.strip() for line in lines]:
            return None
        start = [line.strip() for line in lines].index(RECONSIDER)
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        return "\n".join(lines[start:end]).rstrip()


    def spec_counts(show, listing) -> dict | None:
        """What a run left about its spec, for the `Sdlc-Spec` line (240): `draft`, the approved
        `SPEC_DRAFT`'s text or None; `writer`, whether a draft or a spec-writer session
        (`SPEC_SESSIONS`) exists; `models`, the distinct, sorted models of the `COSTS` rows whose role

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    s = p.read_text()
    old = '''    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        return "\\n".join(lines[start:end]).rstrip()
    '''
    assert s.count(old) == 1
    s = s.replace(old, old + '''

    def reconsider_look(text: str) -> str | None:
        """The `look` reason a decision's `## Reconsider the approach` section stands for (262):
        `reconsider the approach — <its first sentence>`, or the prefix alone for an empty section;
        None when it has none. A copy of `factory.py`'s, pinned."""
        section = reconsider_section(text)
        if section is None:
            return None
        body = " ".join(line.strip() for line in section.splitlines()[1:] if line.strip())
        first = re.match(r"(.+?[.!?])(?=\\s|$)", body)
        sentence = first.group(1) if first else body
        return f"{RECONSIDER_LOOK} — {sentence}" if sentence else RECONSIDER_LOOK
    ''')
    old = '''            found.append({"kind": "look", "text": f"{word}: {text}"})
        return found


    def reading('''
    assert s.count(old) == 1
    s = s.replace(old, '''            found.append({"kind": "look", "text": f"{word}: {text}"})
        if look := reconsider_look("\\n".join(lines)):
            found.append({"kind": "look", "text": look})
        return found


    def reading(''')
    old = '''            found["reconsider"] = RECONSIDER in [line.strip() for line in lines]
    '''
    assert s.count(old) == 1
    s = s.replace(old, "")
    old = '''    found["reasons"] = [
            r | {"filed": r["kind"] == "gate" or r["text"] in filed,
                 "cleared": r["kind"] == "look" and r["text"] in seen}
            for r in given
        ]  # fmt: skip
    '''
    assert s.count(old) == 1
    s = s.replace(old, old + '''    # The approver's Reconsider section is one more look (262): it asks for the approach to be
        # reconsidered only until the person acknowledges that look.
        note = reconsider_look("\\n".join(lines))
        found["reconsider"] = note is not None and note not in seen
    ''')
    old = '''    decision, whether it asks to reconsider the approach, the ledger's open blocking (`pending`)'''
    assert s.count(old) == 1
    s = s.replace(old, '''    decision, whether it still asks to reconsider the approach (a `RECONSIDER` section whose look,
        `reconsider_look()`, the person hasn't acknowledged), the ledger's open blocking (`pending`)''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "reconsider_note or reconsider_look" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 112 deselected in 0.44s

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''    card = _cards(repo)["040-esc-done"]
        assert (card["column"], card["needs"]) == ("needs-you", ["reconsider the approach"])
        assert card["answered"] is False
    '''
    assert s.count(old) == 1
    s = s.replace(old, '''    card = _cards(repo)["040-esc-done"]
        assert card["column"] == "needs-you" and card["answered"] is False
        assert card["needs"] == ["reconsider the approach", "read the escalation"], "not filed yet"
        # 262: filed as a look, it is asked; acknowledged, it leaves Needs you.
        look = "reconsider the approach — The store is wrong."
        _write(folder / "decisions.md", TICKED + f"- [ ] D3 (approver round 1, look): {look}\\n")
        card = _cards(repo)["040-esc-done"]
        assert card["needs"] == ["reconsider the approach", "acknowledge D3"]
        _write(folder / "decisions.md", TICKED + f"- [x] D3 (approver round 1, look): {look} → decided: seen\\n")
        card = _cards(repo)["040-esc-done"]
        assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True)
    ''')
    p.write_text(s)
    EOF
    grep -n "^def _escalated" -A25 tests/test_board.py | head -40
Exit: 0
Output:
    1231-    _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    1232-    _write(folder / "decision.md", "DECISION: ESCALATE\n\nThe spec leaves the retention open.\n")
    1233-    return folder
    1234-
    1235-
    1236-@pytest.mark.portable
    1237-def test_each_factory_signal_counts_only_at_its_stage(repo) -> None:
    1238-    """086: the stage is the only mark of the person's answer, so an escalation, a stop or a
    1239-    pending decision the person has moved past leaves Needs you for the column that answer leads
    1240-    to."""
    1241-    _escalated(repo, "020-esc-shipped", "shipped", commit=["src/a.py"])
    1242-    _escalated(repo, "021-esc-dropped", "dropped")
    1243-    _escalated(repo, "022-esc-by-hand", "test", commit=["src/b.py"])
    1244-    _escalated(repo, "023-esc-back", "build")
    1245-    stopped = _worktree(repo, "024-stop-shipped", 1, "shipped", commit=["src/c.py"], factory=True)
    1246-    _write(stopped / factory.STOPPED, factory.stop_text("024", "rerun", STOP_PROBLEMS))
    1247-    pending = _worktree(repo, "025-pend-shipped", 1, "shipped", commit=["src/d.py"], factory=True)
    1248-    _write(pending / "decisions.md", "- [ ] D1 (code round 1, blocking): purge after 30 days?\n")
    1249-    at_test = _worktree(repo, "027-pend-test", 1, "test", commit=["src/f.py"], factory=True)
    1250-    _write(at_test / "decisions.md", "- [ ] D1 (code round 1, blocking): purge after 30 days?\n")

### Call 26

Command:
    uv run --group dev ruff format -q tests/test_board.py && uv run --group dev pytest -q tests/test_board.py::test_an_answered_escalation_is_ready_to_ship 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E       AssertionError: assert ('needs-you',...oach'], False) == ('ready', [], True)
    E
    E         At index 0 diff: 'needs-you' != 'ready'
    E         Use -v to get more diff
    1 failed in 3.46s

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    s = p.read_text()
    for old, new in [
        ('    decision, reconsider = None, False\n    path = folder / DECISION_FILE\n', '    decision = None\n    path = folder / DECISION_FILE\n'),
        ('        decision = m.group(1) if m else None\n        reconsider = RECONSIDER in [line.strip() for line in lines]\n', '        decision = m.group(1) if m else None\n'),
        ('    # The approver\'s `gate` and `look` reasons and the look lines still open, as `status` reads\n    # them:', '    # The approver\'s `gate` and `look` reasons, the look lines still open and whether it still\n    # asks to reconsider the approach, as `status` reads them:'),
        ('"assumed": assumed, "cost": cost(folder), "reconsider": reconsider,', '"assumed": assumed, "cost": cost(folder), "reconsider": read["reconsider"],'),
    ]:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_an_answered_escalation_is_ready_to_ship 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed in 2.75s

### Call 28

Command:
    sed -n 505,540p tests/test_modules.py
Exit: 0
Output:
        "ROLE_RE", "mending",
        # 240: what a run left about its spec.
        "REVISION_RE", "RESTART_RE", "reconsider_section", "spec_counts",
        # 246: a reason line in backticks.
        "WRAPPED_RE", "unwrapped",
    }  # fmt: skip

    # R3: the names the copies had before, in `sdlc.py`, `closing.py` and `board.py`.
    OLD_NAMES = {
        *(f"FACTORY_{n}" for n in (
            "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
            "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
            "ROUND_RE", "UPGRADED_FILE_RE", "GATE_FAIL_RE", "REASON_KINDS", "DECIDED", "SETTLED",
            "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS", "LAND_STEPS", "AGENT_TIMEOUT",
            "RECONSIDER",
        )),
        "_factory_opening", "factory_stop", "factory_land_stop", "factory_landing",
        "factory_first_build", "factory_upgraded_build", "factory_newest_round", "factory_reasons",
        "factory_reading", "_gate_attempts", "_hand_placeholders", "_hand_login", "_hand_terms",
        "HAND_DEFUSE", "HAND_TERMS_FILE", "REVIEWER_ROLES", "_factory", "_reviewed", "_timed_rows",

### Call 29

Command:
    sed -n 470,504p tests/test_modules.py; grep -n "SHARED\b\|def test_.*shared\|_shape" tests/test_modules.py | head
Exit: 0
Output:
        "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
        "ROUND_RE", "UPGRADED_FILE_RE", "LIMIT_RE", "REVIEWERS_RE", "SINCE_RE", "STUCK_RE",
        "UNTESTABLE_RE", "MOVES_RE", "TRAIN_RE", "WAITS_RE", "GATE_FAIL_RE", "ATTEMPT_VERDICT_RE",
        "BUILD_RE", "SECONDS_RE", "WAITED_RE", "DEPTH_RE", "TRAIN_GATE_RE",
        # constants and paths
        "REASON_KINDS", "DECIDED", "SETTLED", "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS",
        "LAND_STEPS", "AGENT_TIMEOUT", "RECONSIDER", "VERIFIED", "COSTS", "LAND_TIMES", "PAUSES",
        "REVIEWERS", "OPEN_BOX", "NO_DECISION", "GARBLED_LEDGER", "HAND_GATE", "CLONE_MARK",
        "HOME_MARK", "TMP_MARK", "USER_MARK", "TERM_MARK", "DEFUSE", "TERMS_FILE", "DECISION_FILE",
        "LEDGER_FILE", "BUILDER_SESSIONS", "SESSIONS", "ARCHIVE_RE", "MENDED", "KEPT_ANSWER",
        "CONFIRMED", "SUPERSEDED", "LOOK_SEEN", "PURPOSES", "WASTE", "EJECTIONS", "PARTS",
        "LAND_TRAIN", "LAND_ACCEPT", "SPEC_SESSIONS", "SPEC_DRAFT",
        # 245: autopilot's run, as the board's band reads it.
        "AUTOPILOT_STATE", "AUTOPILOT_RUN_LOCK", "AUTOPILOT_FILES", "review_debt", "change_risk",
    716:def _shape(value):
    720:        return tuple(_shape(v) for v in value)
    722:        return ("dict", tuple(sorted((k, _shape(v)) for k, v in value.items())))
    728:def test_every_shared_name_is_the_factorys() -> None:
    740:    assert _shape(re.compile("a")) != _shape(re.compile("a", re.I)), "flags count"
    742:        name for name in shared if _shape(getattr(records, name)) != _shape(getattr(factory, name))

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    old = '''    # 246: a reason line in backticks.
        "WRAPPED_RE", "unwrapped",
    }  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, '''    # 246: a reason line in backticks.
        "WRAPPED_RE", "unwrapped",
        # 262: a Reconsider section, filed as a look.
        "RECONSIDER_LOOK", "reconsider_look",
    }  # fmt: skip''')
    old = '''    assert records.reconsider_section(text) == factory.reconsider_section(text)
    '''
    assert s.count(old) == 1
    s = s.replace(old, old + '''    assert records.reconsider_look(text) == factory.reconsider_look(text)
    ''')
    p.write_text(s)
    p = Path("tests/test_metrics.py")
    s = p.read_text()
    old = '''        "> - ESCALATED: look: quoted\\n`- ESCALATED: D4: wrapped default`\\n"
        )'''
    assert s.count(old) == 1, "m"
    s = s.replace(old, '''        "> - ESCALATED: look: quoted\\n`- ESCALATED: D4: wrapped default`\\n"
            # 262: a Reconsider section is one more look, last.
            "\\n## Reconsider the approach\\n\\nSplit it. Then retry.\\n"
        )''')
    s = s.replace('''    assert len(factory.escalation_reasons(folder)) == 6
    ''', '''    assert len(factory.escalation_reasons(folder)) == 7
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py tests/test_metrics.py::test_sdlcs_reasons_and_newest_round_are_the_factorys 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........................................................              [100%]
    59 passed in 9.97s

### Call 31

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_prompts.py tests/test_board.py tests/test_metrics.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 63%]
    ........................................s.sssssss...................s... [ 70%]
    ........................................................................ [ 77%]
    ........................................................................ [ 84%]
    ........................................................................ [ 91%]
    ........................................................................ [ 98%]
    ............                                                             [100%]
    991 passed, 29 skipped in 165.26s (0:02:45)

### Call 32

Command:
    sed -n 570,580p plugins/factory/README.md; sed -n 648,660p plugins/factory/README.md; sed -n 825,870p plugins/factory/scripts/autopilot.py; grep -n '"look"' plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        if unbuilt := factory.unbuilt_defaults(folder, open_lines):
            ids = ", ".join(d["id"] for d in unbuilt)
            causes.append(f"a reviewer's or the approver's default no build made: {ids}")
        checks, why = factory.landing._checks_now(folder, tree)
        if why:
            causes.append(f"its acceptance checks can't be read: {why}")
        for check in checks:
            if refused := factory.landing.read_only_command(check["command"], tree):
                causes.append(f"acceptance check {check['name']!r} isn't read-only: {refused}")
        return causes


    def contract_lines(folder: Path) -> list[str]:
        """Each `- CONTRACT:` or `- RELAX:` line an agent's reply in the change's folder holds."""
        found = []
        for path in sorted(folder.rglob("*.md")):
            rel = path.relative_to(folder).as_posix()
            if not rel.startswith(("build/", "reviews/", "decision", "runs/spec-draft")):
                continue
    60:DEBT_WEIGHTS = {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}

### Call 33

Command:
    sed -n 719,722p docs/REFERENCE.md; sed -n 747,752p docs/REFERENCE.md; sed -n 74,80p plugins/factory/README.md; sed -n 112,117p plugins/factory/agents/approver.md
Exit: 0
Output:
    `(approver round <R>, look)`, its decide question quoting the target before ` — `),
    card naming it on a `needs you:` line (the texts `/sdlc:status`'s `■ Needs you` gives, above):
    a run that stopped or a blocking decision at `build`, an ESCALATE at `test` while its ledger holds
    an unticked line, a look is unacknowledged, a gate reason isn't green, it asks to reconsider the
    approach, or it holds no decision at all, a landing that stopped, before its commit or after, and
    a written spec waiting on its approval. Each card's `next:` line names its own tool's command.
    An escalation whose every reason is cleared (each ledger line ticked, each look acknowledged in
      paths. The supervisor never ships: you land them.
    - **`/sdlc-factory:decide NNN`**, on one change at `stage: test`: its open decisions and assumed
      defaults, one at a time, each with its background, the default, the alternatives the agent
      weighed and why it chose the default, asked in a dialog with the default first, and each `look`
      the approver escalated for, naming what to look at (`seen`, acknowledged and accepted as built,
      or what you checked). The approver files no look for a published interface you already approved
      in the spec or an answer; it names it for ship instead. After one approval it writes your
        acknowledges it in `/sdlc-factory:decide`, where the question names that target.

      An open ledger line keeps its own form (above). A reason with no line of its own is one the
      person can't clear without a rebuild, so give each its line, and keep `## Reconsider the
      approach` for a run that can't converge.
    - **For the person at ship**: what to look at first in the diff, and each published interface

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); s = p.read_text()
        assert s.count(old) == 1, (path, old)
        p.write_text(s.replace(old, new))
    rep("docs/REFERENCE.md",
    """approach` (its `decision.md` holds that section), `acknowledge D<n>`""",
    """approach` (its `decision.md` holds that section, until the person acknowledges the look it is
    filed as, `reconsider the approach — <the section's first sentence>`), `acknowledge D<n>`""")
    rep("docs/REFERENCE.md",
    """an unticked line, a look is unacknowledged, a gate reason isn't green, it asks to reconsider the
    approach, or it holds""",
    """an unticked line, a look is unacknowledged (its reconsider note's among them), a gate reason
    isn't green, or it holds""")
    rep("plugins/factory/README.md",
    """  weighed and why it chose the default, asked in a dialog with the default first, and each `look`
      the approver escalated for, naming""",
    """  weighed and why it chose the default, asked in a dialog with the default first, and each `look`
      the approver escalated for (its `## Reconsider the approach` note one of them), naming""")
    rep("plugins/factory/agents/approver.md",
    """  person can't clear without a rebuild, so give each its line, and keep `## Reconsider the
      approach` for a run that can't converge.""",
    """  person can't clear without a rebuild, so give each its line, and keep `## Reconsider the
      approach` for a run that can't converge. That section is filed as one more look, its text the
      section's first sentence, so make that sentence the one the person most needs to read.""")
    rep("plugins/factory/skills/decide/SKILL.md",
    """  what they checked, as text. A look is never answered for them, and never by an agent.""",
    """  what they checked, as text. A look is never answered for them, and never by an agent. The
      approver's `## Reconsider the approach` section is filed as one of them, its question
      `reconsider the approach — <the section's first sentence>`: show the whole section with it.""")
    EOF
    git diff --stat
Exit: 0
Output:
     docs/REFERENCE.md                      |  7 ++--
     plugins/factory/README.md              |  2 +-
     plugins/factory/agents/approver.md     |  3 +-
     plugins/factory/scripts/factory.py     | 24 +++++++++++--
     plugins/factory/skills/decide/SKILL.md |  4 ++-
     scripts/factory_records.py             | 36 ++++++++++++++-----
     tests/test_board.py                    | 15 ++++++--
     tests/test_factory_decisions.py        | 64 ++++++++++++++++++++++++++++++++++
     tests/test_metrics.py                  |  4 ++-
     tests/test_modules.py                  |  3 ++
     10 files changed, 143 insertions(+), 19 deletions(-)

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep("""    ESCALATE what its ledger and decision still hold (each current `look` to acknowledge, and""",
    """    ESCALATE what its ledger and decision still hold (a `Reconsider` section until its look is
        acknowledged, each current `look` to acknowledge, and""")
    rep("""    cleared by a current green hand gate, and no `Reconsider` section.\"\"\"""",
    """    cleared by a current green hand gate, and any `Reconsider` section's look acknowledged.\"\"\"""")
    # nit 2026-11-22-23
    rep("""    now = datetime.now(UTC).timestamp()
        for rec in a["open"]:
            touched = last_touched(root, rec, a["trunk"])""",
    """    now = datetime.now(UTC).timestamp()
        # Read once, not per change: each read is a `git show` of the base branch.
        deadline = _park_deadline_at(home, a["trunk"])
        for rec in a["open"]:
            touched = last_touched(root, rec, a["trunk"])""")
    rep("""            factory_records.park(Path(root, rec["dir"]), _park_deadline_at(home, a["trunk"]))""",
    """            factory_records.park(Path(root, rec["dir"]), deadline)""")
    # nit 2026-11-21-38
    rep("""    ids = out.stdout.split() if out.returncode == 0 else []
        if len(ids) == len(listed):""",
    """    # A failed `hash-object` (its stderr unread) falls back to raw bytes below. That is safe: a
        # digest of another kind never matches a record's, so the worst it does is read a record as
        # stale, and only on the run after it failed.
        ids = out.stdout.split() if out.returncode == 0 else []
        if len(ids) == len(listed):""")
    # nit 2026-11-20-58
    rep("""        start = time.monotonic()
            while not _try_lock(fd):
                if time.monotonic() - start >= LEDGER_LOCK_WAIT:
                    raise OSError(f"the records ledger stayed locked for {LEDGER_LOCK_WAIT:g}s")""",
    """        start = time.monotonic()
            # A split pair: `closing.py` keeps only the blocking `_lock()` close's lock needs, so the
            # try without waiting is this module's `_try_lock()`; releasing is the same either way,
            # and `closing._unlock()` is the one copy of it.
            while not _try_lock(fd):
                if time.monotonic() - start >= LEDGER_LOCK_WAIT:
                    raise OSError(f"the records ledger stayed locked for {LEDGER_LOCK_WAIT:g}s")""")
    p.write_text(s)
    EOF
    grep -n "_park_deadline_at" scripts/sdlc.py tests/*.py | head
Exit: 0
Output:
    scripts/sdlc.py:3312:def _park_deadline_at(home: Path, trunk: str) -> int:
    scripts/sdlc.py:11844:    deadline = _park_deadline_at(home, a["trunk"])
    tests/test_hand_gate.py:637:        ours = sdlc._park_deadline_at(repo, "main")
    tests/test_modules.py:551:    "UI_DEFAULTS", "_park_deadline_at", "mend_running",

### Call 36

Command:
    grep -ln "parked past its deadline" tests/*.py; uv run --group dev ruff check scripts plugins/factory/scripts tests && uv run --group dev ruff format --check scripts plugins/factory/scripts tests
Exit: 1
Output:
    tests/test_board.py
    tests/test_autopilot.py
    tests/test_sdlc.py
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (129 > 100)
       --> scripts/factory_records.py:584:101
        |
    582 |         problems.append(GARBLED_LEDGER)
    583 |     # The approver's `gate` and `look` reasons, the look lines still open and whether it still
    584 |     # asks to reconsider the approach, as `status` reads them: `reading()` itself, so the card and `status` can't say two things.
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    585 |     read = reading(folder)
    586 |     return {
        |

    Found 1 error.

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py"); s = p.read_text()
    old = "    # asks to reconsider the approach, as `status` reads them: `reading()` itself, so the card and `status` can't say two things.\n"
    assert s.count(old) == 1
    s = s.replace(old, "    # asks to reconsider the approach, as `status` reads them: `reading()` itself, so the card\n    # and `status` can't say two things.\n")
    p.write_text(s)
    EOF
    uv run --group dev ruff check scripts plugins/factory/scripts tests && uv run --group dev ruff format --check scripts plugins/factory/scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    133 files already formatted
    [This command modified 1 file you've previously read: scripts/factory_records.py. Call Read before editing.]

### Call 38

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 262 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/262-reconsider-note-clears/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 39

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 262 > /tmp/check262.log 2>&1; echo "exit $?"; grep -E "passed|failed|error" /tmp/check262.log | head
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: box1p2q83). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-262-reconsider-note-clears/b2057

### Call 40

Command:
    for i in $(seq 60); do grep -qE "Validation passed|failed|Error" /tmp/check262.log 2>/dev/null && break; sleep 9; done; grep -E "[0-9]+ passed|failed|Validation" /tmp/check262.log | head
Exit: 0
Output:
    4467 passed, 30 skipped in 444.10s (0:07:24)
    ✔ Validation passed
    ✔ Validation passed

### Call 41

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_board.py::test_an_answered_escalation_is_ready_to_ship tests/test_modules.py tests/test_metrics.py::test_sdlcs_reasons_and_newest_round_are_the_factorys
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 40%]
    ........................................................................ [ 80%]
    ..................................                                       [100%]
    178 passed in 30.24s

### Call 42

Command:
    uv run --group dev ruff check scripts plugins/factory/scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 43

Command:
    uv run --group dev pytest -q tests/test_sdlc.py tests/test_hand_gate.py tests/test_records_ledger.py -k "park or vouch or digest or hand"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 96%]
    ...                                                                      [100%]
    75 passed, 310 deselected in 22.82s

