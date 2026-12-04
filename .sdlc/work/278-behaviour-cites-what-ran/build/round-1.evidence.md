# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f8873e22-a3c7-4137-b7cd-2f1dfd86188d
Task: build

### Call 1

Command:
    ls .sdlc/work/278-behaviour-cites-what-ran/ && cat .sdlc/work/278-behaviour-cites-what-ran/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - One sentence in `reviewer-behaviour.md`'s `## Evidence` instructions, and the same in the
      behaviour prompt part that names the gate record, if it does.
    - In `evidence_problems()` (`plugins/factory/scripts/factory.py`), when a cited `cat <path>` (or
      `head`/`tail`/`sed -n` of it) was never run but the session read that path with Read, word the
      refusal for that case; the session's record already holds its Read calls.
    - Tests in `tests/test_evidence_record.py` and the brief's pin.

    ## Constraints

    - What passes is unchanged: a cited command must still be one the session ran (244).
    - 263's multi-line and latest-run reading, now landed, stays as it is.

    ## Open questions

    - Should the builder's brief carry the same sentence, though no builder has hit it?
    ?? .sdlc/work/278-behaviour-cites-what-ran/
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal

### Call 2

Command:
    ls .sdlc/work/278-behaviour-cites-what-ran/runs; grep -n "Evidence\|Read\b\|gate record\|gate.md" plugins/factory/agents/reviewer-behaviour.md; grep -n "def evidence_problems\|def session_calls\|never ran it\|def read_evidence\|def is_read" plugins/factory/scripts/factory.py
Exit: 0
Output:
    builder.sessions
    5:tools: Read, Grep, Glob, Bash
    18:The change folder and round in the prompt. Read `intent.md` and `spec.md` (Tier 2) or the intent's
    24:`.sdlc/work/NNN-slug/build/round-N.gate.md`, green or no review would have started. Read it; never
    30:suite's result in your evidence, cite the record: `$ cat .sdlc/work/NNN-slug/build/round-N.gate.md`,
    81:Read `decisions.md` first: an answered decision is settled.
    95:run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`,
    2020:def is_read(command: str) -> bool:
    2062:def read_evidence(text: str, where: str) -> list[str]:
    2229:def read_evidence_record(text: str) -> list[dict]:
    2500:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    2556:            problems.append(f"{where}: `{shown}`: the session never ran it{ran}")
    6084:def session_calls(stdout: str) -> list[dict] | None:

### Call 3

Command:
    cat -n plugins/factory/agents/reviewer-behaviour.md
Exit: 0
Output:
      84 recommendation first, each `<option> — <its pros and cons>`, then one `- WHY:` line saying why you chose it. The ledger
      85 keeps them under the line, and the approver and the person weigh it from them:
      86
      87 ```
      88 - DECISION: [blocking] Should a draft reopened twice keep both edits? Recommend the newest.
      89   - OPTION: the newest — what the person saw last; the older edit is lost
      90   - OPTION: both, merged — nothing lost; a merge the spec never describes
      91   - WHY: the spec's reopen keeps one draft
      92 ```
      93
      94 Then `## Notes`: each check in `checks.md` and what you expect of it, and anything you couldn't
      95 run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`,
      96 written exactly as you ran it, with no `exit:` line and no copied output: the script reads each
      97 one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
      98 its last stage's). Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran,
      99 every line of it, or put the script in a file and cite that file's run. A cited command that failed is your evidence for a CHANGE, never a stop; one
     100 you never ran, or whose last run has no exit, is. A command a hook refused never ran, so it is no
     101 `$ ` line: list it under `## Notes`, as one you couldn't run, with the hook's message. A result
     102 without its `$` line is a claim, and the skill's script stops the run on a reply without this
     103 section.

### Call 4

Command:
    sed -n 2010,2110p plugins/factory/scripts/factory.py && echo ------- && sed -n 2220,2300p plugins/factory/scripts/factory.py && echo ----- && sed -n 2480,2580p plugins/factory/scripts/factory.py && echo ---- && sed -n 6070,6160p plugins/factory/scripts/factory.py
Exit: 0
Output:
            call.update(exit=0, why=None)
        else:
            call["why"] = "its result didn't say whether it failed"
        if call["exit"] == 0 and ECHO_EXIT_RE.search(call["command"]):
            echoed = [m.group(1) for m in map(EXIT_RE.match, text.splitlines()) if m]
            if echoed:
                call["exit"] = int(echoed[-1])
            else:
                call.update(exit=None, why="its echoed exit isn't in its output")


    def agent_env(root: Path) -> dict[str, str]:
        """The environment an agent session in `root` runs in: this one without the loops' markers
        (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), so no agent, and nothing it runs, is ever one
        of a loop's own children: `--by autopilot` and a train's in-loop steps stay the loops' alone
        (216 R2), whatever a session runs with its `Bash`; and with `SDLC_CPUS`, the share of the base
        branch's `gate_jobs` (237 R3), so a builder's own runs leave room for the gates beside it."""
        markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV)
        env = share_env(load_config(root)[0]["gate_jobs"])
        return {k: v for k, v in env.items() if k not in markers}

### Call 5

Command:
    grep -n "session_calls\|\"Read\"\|'Read'\|tool_use" plugins/factory/scripts/*.py scripts/*.py | head -40; grep -n "gate.md\|gate record" plugins/factory/scripts/factory.py | grep -i "behaviour\|prompt\|cite\|cat " | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2103:# own session's stream (`session_calls()`), one file per reply under the change's `build/`, where
    plugins/factory/scripts/factory.py:6084:def session_calls(stdout: str) -> list[dict] | None:
    plugins/factory/scripts/factory.py:6086:    --verbose` stream: the only reader of its `tool_use` and `tool_result` entries (244 R2). Each
    plugins/factory/scripts/factory.py:6091:    `parent_tool_use_id`) and every other tool are left out. None when no line is an event."""
    plugins/factory/scripts/factory.py:6105:        if event.get("parent_tool_use_id") or event.get("type") not in ("assistant", "user"):
    plugins/factory/scripts/factory.py:6112:            if event["type"] == "assistant" and block.get("type") == "tool_use":
    plugins/factory/scripts/factory.py:6122:                call = by_id.pop(str(block.get("tool_use_id")), None)
    plugins/factory/scripts/factory.py:6129:    """Fill `call`'s exit, why and output from its `tool_result` block, as `session_calls()`
    plugins/factory/scripts/factory.py:6168:    it ran (`session_calls()`, None with no stream). A session fails on a non-zero exit, no
    plugins/factory/scripts/factory.py:6182:    calls = session_calls(done.stdout or "")
    scripts/metrics.py:488:                if isinstance(block, dict) and block.get("tool_use_id") in dialogs:
    scripts/metrics.py:560:            if block.get("type") != "tool_use":
    scripts/metrics.py:588:        use = str(block.get("tool_use_id"))
    scripts/metrics.py:634:            if isinstance(block, dict) and block.get("type") == "tool_use":
    scripts/metrics.py:687:        tool, inp = uses.get(str(block.get("tool_use_id")), ("", {}))
    scripts/metrics.py:889:            call = calls.get(str(block.get("tool_use_id")))
    scripts/metrics.py:966:                            use = block.get("tool_use_id")
    scripts/metrics.py:1016:                        if block.get("type") != "tool_use":

### Call 6

Command:
    sed -n 6160,6260p plugins/factory/scripts/factory.py; grep -n "def evidence_record\|def evidence_run_text\|def redacted_calls\|def cited_commands" plugins/factory/scripts/factory.py
Exit: 0
Output:
    def record_cost(
        folder: Path, session: str, role: str, model: str, figures: dict,
        started: str | None = None, ended: str | None = None, tagged: dict | None = None,
    ) -> None:  # fmt: skip
        """Add one run's figures to the change's `runs/costs.jsonl`, with its session, role and
        model, when it `started` and `ended` (`_utc_now()`'s form, taken around the `claude` call:
        what `sdlc`'s close times the change's lead from), and what `tagged` says it was for: its
        `purpose`, `task`, and `round` or `land` (`cmd_agent()`). Numbers and names only, never a
        prompt or a reply."""
        path = folder / COSTS
        path.parent.mkdir(parents=True, exist_ok=True)
        times = {k: v for k, v in (("started", started), ("ended", ended)) if v}
        row = {"session": session, "role": role, "model": model, **figures, **times, **(tagged or {})}
        line = json.dumps(row)
    2162:def redacted_calls(calls: list[dict]) -> list[dict]:
    2190:def evidence_record(folder: Path, target: Path) -> Path | None:
    2208:def evidence_run_text(k: int, session: str, task: str, calls: list[dict]) -> str:
    2302:def cited_commands(text: str) -> list[str] | None:

### Call 7

Command:
    grep -n "gate\.md\|gate record\|gate's record" plugins/factory/scripts/factory.py | head -30; grep -rn "reviewer-behaviour" tests/*.py | head; grep -n "never ran it" tests/*.py | head
Exit: 0
Output:
    tests/test_evidence_record.py:610:    for name in ("builder.md", "resolver.md", "reviewer-behaviour.md"):
    tests/test_evidence_record.py:618:        if name != "reviewer-behaviour.md":
    tests/test_factory_depth.py:430:    assert owing == ["builder.md", "resolver.md", "reviewer-behaviour.md"], owing
    tests/test_factory_depth.py:431:    behaviour = " ".join((FACTORY / "agents" / "reviewer-behaviour.md").read_text("utf-8").split())
    tests/test_land.py:2840:    (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\n", encoding="utf-8")
    tests/test_train.py:1804:        f"{two}:reviewer-behaviour": {"reply": KEEPS},
    tests/test_train.py:1973:        f"{trees[1].name}:reviewer-behaviour": {"run": cancel},
    tests/test_train.py:2148:        f"{trees[1].name}:reviewer-behaviour": {"block": str(flag)},
    tests/test_train.py:2168:    assert {c["agent"] for c in calls()} == {"reviewer-behaviour"}, "the stacked ones reviewed"
    tests/test_skills.py:1453:    "reviewer-behaviour": {"Read", "Grep", "Glob", "Bash"},
    tests/test_evidence_record.py:511:        "build/round-1.md: `uv run pytest -q tests/test_a.py`: the session never ran it; it ran "
    tests/test_evidence_record.py:524:    assert found == ["build/round-1.md: `make`: the session never ran it"], "a fence hides `## `"
    tests/test_evidence_record.py:541:    assert found == ["reviews/land-1/behaviour.md: `npm run e2e`: the session never ran it; it ran "
    tests/test_evidence_record.py:561:        "build/round-1.md: `./check.sh`: the session never ran it; it ran `./check.sh --fast`"
    tests/test_evidence_record.py:670:        "reviews/round-1/behaviour.md: `cat other.md`: the session never ran it; it ran "
    tests/test_evidence_record.py:677:    assert _parted(tmp_path, "code", calls, "behaviour")[0].endswith("the session never ran it"), (
    tests/test_evidence_record.py:755:        f"build/round-1.md: `{cited}`: the session never ran it; it ran `{other}`"
    tests/test_evidence_record.py:764:    assert unrun[0].endswith(f"the session never ran it; it ran `{cited}`"), unrun
    tests/test_evidence_record.py:824:    assert len(found) == 1 and "the session never ran it" in found[0], found
    tests/test_evidence_record.py:826:    assert len(found) == 1 and "the session never ran it" in found[0], found

### Call 8

Command:
    sed -n 600,690p tests/test_evidence_record.py; sed -n 420,445p tests/test_factory_depth.py; grep -n "^def _\|^def evidence\|^from\|^import\|^[A-Z_]* = " tests/test_evidence_record.py | head -40
Exit: 0
Output:
    26:BEHAVIOUR = "reviews/round-1/behaviour.md's `## Evidence` shows no command run (`$ <command>`)"
    27:OTHER = "reviews/round-1/verified.md: C2 answered twice"
    60:def _stream(*calls: tuple[str, object, object]) -> str:
    149:def _session(monkeypatch, reply: str, stdout: str | None) -> list[list[str]]:
    164:CITES = "Built slice 1.\n\n## Evidence\n\n$ ./check.sh\n"
    167:def _rows(root: Path) -> list[dict]:
    219:LONG = [f"line {i}" for i in range(30)] + ["x" * 300]
    250:SECRETS = <redacted>
    261:PRIVATE = <redacted> + "RSA PRIVATE KEY-----"
    262:PRIVATE_END = <redacted> + "RSA PRIVATE KEY-----"
    386:DECIDING = "- DECISION: [blocking] Keep drafts forever? Recommend 30 days.\nVERDICT: CHANGES\n"
    441:def _call(command: str, exit: int | None, output: str = "", why: str | None = None) -> dict:
    445:def _judged(tmp_path, rel: str, reply: str, *runs: list[dict], role: str = "builder"):
    479:TYPED = "Built slice 1.\n\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"
    569:OLD = [
    601:AGENTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "agents"
    627:FIXTURES = Path(__file__).resolve().parent / "fixtures"
    651:def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    732:ABSENT = 'git grep -n "old-name" -- docs'
    803:PROBE = "python3 -I -c \"\nimport json\nprint(json.dumps({1: 2}))\nprint('done')\n\""

### Call 9

Command:
    ls plugins/factory/prompts/; grep -rn "gate" plugins/factory/prompts/ | head -20; cat plugins/factory/prompts/mend.md | head -60
Exit: 0
Output:
    ## verdict

    Your reply holds VERDICT: lines that disagree, so the script can't read your verdict. Reply again, the whole reply, with one VERDICT: line as the first line and nothing before it.

    ## decision

    Your reply holds DECISION: lines that disagree, so the script can't read your decision. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it.

    ## confirm

    Your decision is READY, but it rests on open defaults it may not carry to the landing: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it: ESCALATE, or give each default named a line i

    ## reason

    Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and neve

    ## arbitrate

    The script couldn't read your answers: ${problems}. Reply again, the whole reply, answering each change exactly once as plain text with no emphasis, `- KEPT: <role>: C<n>: <why>` or `- DROPPED: <role>: C<n>: <the change> — <why>`.

### Call 10

Command:
    sed -n 436,480p tests/test_evidence_record.py; sed -n 810,830p tests/test_evidence_record.py; tail -30 tests/test_evidence_record.py
Exit: 0
Output:
        pytest_ = "uv run --group dev pytest -q tests/test_a.py"
        piped = f"{pytest_} 2>&1 | tail -3"
        assert _parted(tmp_path, pytest_, [_call(piped, 0, "1 failed")]) == [
            f"build/round-1.md: `{pytest_}`: it ran only as part of `{piped}`, whose exit is its "
            "pipe's last stage's: run it unpiped, or after `set -o pipefail`"
        ]
        for pipefail in ("set -o pipefail; ", "set -euo pipefail\n", "cd wt; set -o pipefail && "):
            run = _call(f"{pipefail}{piped}", 0)
            assert _parted(tmp_path, pytest_, [run]) == [], pipefail
            red = _parted(tmp_path, pytest_, [{**run, "exit": 1}])
            assert len(red) == 1 and "unpiped" not in red[0], (pipefail, red)
        assert _parted(tmp_path, pytest_, [_call(f"set -o pipefail; {piped}", 1)]) == [
            f"build/round-1.md: `{pytest_}`: its last run exited 1"
        ], "a red pipe under pipefail is the stage's red"
        for unsure in ("a || set -o pipefail; ", "cd wt && set -o pipefail; ", "set +o pipefail; ",
                       "set -o pipefail | cat; ", "echo set -o pipefail; "):  # fmt: skip
            found = _parted(tmp_path, pytest_, [_call(f"{unsure}{piped}", 0)])
            assert "run it unpiped, or after `set -o pipefail`" in found[0], unsure
        found = _parted(tmp_path, pytest_, [_call(f"{pytest_} && make", 1)])
        assert found[0].endswith("run it on its own, or join it with `&&`"), "no pipe, 259's words"

### Call 11

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ---------------------------------------------------------------- 278: a file read, cited as run

    READ_WITH_READ = "if you read it with Read, it is no command: cite what you ran, or name the file in prose"


    def test_a_cited_file_read_never_run_says_so(tmp_path) -> None:
        """278: a cited `cat`, `head`, `tail` or `sed -n` of a file the session never ran is still
        refused, and its refusal says a file read with the Read tool is no command, to cite what ran
        or name the file in prose; any other command never run keeps 244's words, and a file read the
        session did run still passes."""
        gate = ".sdlc/work/NNN-slug/build/round-1.gate.md"
        for cited in (f"cat {gate}", f"head -20 {gate}", f"tail -n 5 {gate}", f"sed -n '1,9p' {gate}"):
            found = _parted(tmp_path, cited, [_call("git status", 0)], "behaviour")
            assert found == [
                f"reviews/round-1/behaviour.md: `{cited}`: the session never ran it; "
                + READ_WITH_READ
            ], found
            assert _parted(tmp_path, cited, [_call(cited, 0)], "behaviour") == [], cited
        for other in ("uv run pytest -q t.py", "cat", "sed 's/a/b/' f.md", "cat a.md | wc -l"):
            found = _parted(tmp_path, other, [_call("git status", 0)], "behaviour")
            assert found == [f"reviews/round-1/behaviour.md: `{other}`: the session never ran it"], (
                other, found
            )


    @pytest.mark.portable
    def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
        """278: the behaviour check's brief says, where it asks for `## Evidence` and where it names
        the gate record, that a file read with the Read tool is no command: it is named in prose,
        never cited as a `$ ` line."""
        text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
        said = "cite only a command you ran in a shell"
        assert said in text, said
        assert "A file you read with the Read tool is no command: name it in prose, never as a `$ ` line" in text
        gate, evidence = text.index("## What you're given"), text.index("End with `## Evidence`")
        assert text.count("Read tool is no command") == 2, "said at the gate record and at Evidence"
        assert text.index("Read tool is no command") < text.index("## What to run"), gate
        assert text.rindex("Read tool is no command") > evidence
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "file_read_never_run or cites_only_what_ran" 2>&1 | tail -15
Exit: 0
Output:
        def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
            """278: the behaviour check's brief says, where it asks for `## Evidence` and where it names
            the gate record, that a file read with the Read tool is no command: it is named in prose,
            never cited as a `$ ` line."""
            text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
            said = "cite only a command you ran in a shell"
    >       assert said in text, said
    E       AssertionError: cite only a command you ran in a shell
    E       assert 'cite only a command you ran in a shell' in "--- name: reviewer-behaviour description: Runs one change the way a person would check it worked — the end-to-end pat...ssage. A result without its `$` line is a claim, and the ski

    tests/test_evidence_record.py:914: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_cited_file_read_never_run_says_so
    FAILED tests/test_evidence_record.py::test_the_behaviour_brief_cites_only_what_ran_in_a_shell
    2 failed, 31 deselected in 0.79s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "file_read_never_run" 2>&1 | grep -E "^E" | head -5
Exit: 0
Output:
    E           AssertionError: ['reviews/round-1/behaviour.md: `cat .sdlc/work/NNN-slug/build/round-1.gate.md`: the session never ran it']
    E           assert ['reviews/rou...never ran it'] == ['reviews/rou...ile in prose']
    E
    E             At index 0 diff: 'reviews/round-1/behaviour.md: `cat .sdlc/work/NNN-slug/build/round-1.gate.md`: the session never ran it' != 'reviews/round-1/behaviour.md: `cat .sdlc/work/NNN-slug/build/round-1.gate.md`: the session never ra
    E             Use -v to get more diff

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:'''
    new = '''FILE_READERS = ("cat", "head", "tail")
    READ_NOT_RUN = "if you read it with Read, it is no command: cite what you ran, or name the file in prose"


    def _reads_a_file(command: str) -> bool:
        """Whether `command` is one `cat`, `head`, `tail` or `sed -n` of a file, alone: the shape a
        file read with the Read tool takes when it is cited as if it ran (278)."""
        if len(command_parts(command)) != 1:
            return False
        try:
            words = shlex.split(command)
        except ValueError:
            return False
        if not words or (words[0] not in FILE_READERS and words[:2] != ["sed", "-n"]):
            return False
        operands = [w for w in words[1:] if not w.startswith("-") and not w.isdigit()]
        return len(operands) > (words[0] == "sed")


    def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''            problems.append(f"{where}: `{shown}`: the session never ran it{ran}")'''
    new2 = '''            read = f"; {READ_NOT_RUN}" if _reads_a_file(command) else ""
                problems.append(f"{where}: `{shown}`: the session never ran it{ran}{read}")'''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    p.write_text(s)
    EOF
    grep -n "^def command_parts" plugins/factory/scripts/factory.py
Exit: 0
Output:
    2329:def command_parts(command: str) -> list[tuple[str, str]]:

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/reviewer-behaviour.md")
    s = p.read_text()
    old = '''check`; run only the named tests a finding rests on, beside the end-to-end path below. To show the
    suite's result in your evidence, cite the record: `$ cat .sdlc/work/NNN-slug/build/round-N.gate.md`,
    as you cite any command.
    '''
    new = '''check`; run only the named tests a finding rests on, beside the end-to-end path below. To show the
    suite's result in your evidence, run `cat .sdlc/work/NNN-slug/build/round-N.gate.md` in a shell and
    cite it as you ran it, as you cite any command, or name the record in prose. A file you read with
    the Read tool is no command: name it in prose, never as a `$ ` line.
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`,
    written exactly as you ran it,'''
    new = '''run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`;
    cite only a command you ran in a shell, written exactly as you ran it. A file you read with the
    Read tool is no command: name it in prose, never as a `$ ` line (the gate record, a review, a
    source file). Write each with'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 93,108p plugins/factory/agents/reviewer-behaviour.md
Exit: 0
Output:
    ```

    Then `## Notes`: each check in `checks.md` and what you expect of it, and anything you couldn't
    run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`;
    cite only a command you ran in a shell, written exactly as you ran it. A file you read with the
    Read tool is no command: name it in prose, never as a `$ ` line (the gate record, a review, a
    source file). Write each with with no `exit:` line and no copied output: the script reads each
    one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    its last stage's). Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran,
    every line of it, or put the script in a file and cite that file's run. A cited command that failed is your evidence for a CHANGE, never a stop; one
    you never ran, or whose last run has no exit, is. A command a hook refused never ran, so it is no
    `$ ` line: list it under `## Notes`, as one you couldn't run, with the hook's message. A result
    without its `$` line is a claim, and the skill's script stops the run on a reply without this
    section.

### Call 15

Command:
    sed -i '' 's/source file). Write each with with no `exit:` line/source file). Write each with no `exit:` line/' plugins/factory/agents/reviewer-behaviour.md && grep -n "Write each with" plugins/factory/agents/reviewer-behaviour.md && sed -i '' 's/assert "round-N.gate.md`, as you cite any command" in behaviour/assert "round-N.gate.md` in a shell and cite it as you ran it" in behaviour/' tests/test_factory_depth.py && grep -n "in a shell and cite" tests/test_factory_depth.py
Exit: 0
Output:
    99:source file). Write each with no `exit:` line and no copied output: the script reads each
    432:    assert "round-N.gate.md` in a shell and cite it as you ran it" in behaviour
    [This command modified 1 file you've previously read: plugins/factory/agents/reviewer-behaviour.md. Call Read before editing.]

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py")
    s = p.read_text()
    old = '''        "`cat gate.md | head -12; ls build`"
        ]'''
    new = '''        "`cat gate.md | head -12; ls build`; " + factory.READ_NOT_RUN
        ]'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    negated (`_expected_run()`, 255). With no record it can trust,'''
    new = '''    negated (`_expected_run()`, 255). A file read never run (`_reads_a_file()`) is refused
        in words saying a file read with the Read tool is no command (278). With no record it can trust,'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_evidence_record.py plugins/factory/scripts/factory.py tests/test_factory_depth.py && uv run --group dev ruff check tests/test_evidence_record.py plugins/factory/scripts/factory.py tests/test_factory_depth.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files reformatted, 1 file left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (132 > 100)
        --> plugins/factory/scripts/factory.py:2533:101
         |
    2531 |     expects a non-zero exit of the command after it, which the builder may have run bare or
    2532 |     negated (`_expected_run()`, 255). A file read never run (`_reads_a_file()`) is refused
    2533 |     in words saying a file read with the Read tool is no command (278). With no record it can trust, `read_evidence()`'s rules apply
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    2534 |     as before (R9). Each problem starts with the reply's path."""
    2535 |     where = reply.relative_to(folder).as_posix()
         |

    Found 1 error.

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    negated (`_expected_run()`, 255). A file read never run (`_reads_a_file()`) is refused
        in words saying a file read with the Read tool is no command (278). With no record it can trust, `read_evidence()`'s rules apply
        as before (R9).'''
    new = '''    negated (`_expected_run()`, 255). A file read never run (`_reads_a_file()`) is refused
        in words saying a file read with the Read tool is no command (278). With no record it can
        trust, `read_evidence()`'s rules apply as before (R9).'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    git diff -U1 plugins/factory/scripts/factory.py tests/test_factory_depth.py | head -70
Exit: 0
Output:
    -    as before (R9). Each problem starts with the reply's path."""
    +    negated (`_expected_run()`, 255). A file read never run (`_reads_a_file()`) is refused
    +    in words saying a file read with the Read tool is no command (278). With no record it can
    +    trust, `read_evidence()`'s rules apply as before (R9). Each problem starts with the reply's path."""
         where = reply.relative_to(folder).as_posix()
    @@ -2555,3 +2577,4 @@ def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[
                 ran = f"; it ran {', '.join(f'`{k}`' for k in alike[:3])}" if alike else ""
    -            problems.append(f"{where}: `{shown}`: the session never ran it{ran}")
    +            read = f"; {READ_NOT_RUN}" if _reads_a_file(command) else ""
    +            problems.append(f"{where}: `{shown}`: the session never ran it{ran}{read}")
             elif call["exit"] is None:
    diff --git a/tests/test_factory_depth.py b/tests/test_factory_depth.py
    index 324cb69..13a0f13 100644
    --- a/tests/test_factory_depth.py
    +++ b/tests/test_factory_depth.py
    @@ -431,3 +431,3 @@ def test_no_agent_prompt_lets_a_read_leave_its_exit_off() -> None:
         behaviour = " ".join((FACTORY / "agents" / "reviewer-behaviour.md").read_text("utf-8").split())
    -    assert "round-N.gate.md`, as you cite any command" in behaviour
    +    assert "round-N.gate.md` in a shell and cite it as you ran it" in behaviour
         mend = (FACTORY / "prompts" / "mend.md").read_text(encoding="utf-8")

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    trust, `read_evidence()`'s rules apply as before (R9). Each problem starts with the reply's path."""'''
    new = '''    trust, `read_evidence()`'s rules apply as before (R9). Each problem starts with the reply's
        path."""'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -rn "never ran it" scripts/ plugins/factory/README.md docs/ | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_depth.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_depth.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

### Call 20

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_depth.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 11%]
    ........................................................................ [ 23%]
    ........................................................................ [ 35%]
    ........................................................................ [ 47%]
    ........................................................................ [ 59%]
    ........................................................................ [ 71%]
    ........................................................................ [ 83%]
    ........................................................................ [ 95%]
    ..............................                                           [100%]
    606 passed in 24.64s

### Call 21

Command:
    ! git grep -n "as you cite any command" -- docs plugins README.md AGENTS.md
Exit: 1
Output:
    plugins/factory/agents/reviewer-behaviour.md:31:cite it as you ran it, as you cite any command, or name the record in prose. A file you read with

### Call 22

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/scripts/factory.py
     M tests/test_evidence_record.py
     M tests/test_factory_depth.py
    ?? .sdlc/work/278-behaviour-cites-what-ran/
    3a0763a File 2026-12-04-59, 2026-12-04-60

