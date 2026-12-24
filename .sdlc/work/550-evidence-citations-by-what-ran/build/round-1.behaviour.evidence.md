# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 560a78fd-84b2-45e7-a53a-62261e987fbd
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran; W=.sdlc/work/550-evidence-citations-by-what-ran; git status --short; git log --oneline -8; ls -R $W; echo $SDLC_CPUS
Exit: 0
Output:
    round-1.gate.md
    round-1.md

    .sdlc/work/550-evidence-citations-by-what-ran/runs:
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-test.sessions
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/.sdlc/work/550-evidence-citations-by-what-ran; cat spec.md intent.md
Exit: 0
Output:
    - A citation of a command no call ran, by any reading, still stops the change. The looser match
      must not let an agent cite a passing run it never made.
    - A builder's red run still stops it, and a command it ran inside a chain whose exit doesn't tell
      for that command is never read as a pass.
    - 490's never-ran findings keep their shape, so the next retrospective can compare its rate with
      this one's.

    ## Open questions

    - ~~How loose is a "command within a call": a whole `&&`, `;` or `|` part, or any substring at word
      boundaries?~~ Resolved: whole commands, one or several in a row, never a substring; in a call the
      script can't split, at a command's place (spec R1, R5).
    - ~~Does the copied-reply rule (337) still earn its place once citations match by what ran?~~
      Resolved: no; it only reworded a refusal, and goes (spec R13, R14).
    - ~~Which of `_expected_run()`'s `! ` handling, the hook-refusal words (402) and the file-read
      refusal (278) are guard, and which are wording rules?~~ Resolved: the `! ` handling and the
      hook refusal are guard; the file-read words are kept so the never-ran count stays comparable
      (spec R8).
    - ~~Is replaying every committed record a test the gate can run, or a one-off check?~~ Resolved:
      a `checks.md` section the landing runs, never a suite test (spec R12).

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/.sdlc/work/550-evidence-citations-by-what-ran; cat checks.md decisions.md build/round-1.gate.md build/round-1.md; wc -l replay.py plan.md
Exit: 0
Output:
    **`plan.md`** now names the functions as built, plus the build skill and `tests/test_retro.py`. There is no `notes.md`; nothing was left over.

    - DECISION: [default: spec] Should a citation without `2>&1` match a call that only adds it? Going ahead with yes unless told otherwise.
      - OPTION: yes, match it — it only merges output, so the exit is the same; the citation differs from the call by that one word
      - OPTION: only for a command inside a longer call, as before — stays closer to the old judge; a lone call with `2>&1` is refused although it ran
      - WHY: R12 counts such a refusal as a false stop

    ## Evidence

    ```
    $ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 550
    $ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py -n 2
    $ uv run --group dev python "$TMPDIR/checks.py"
    $ PYTHONPATH=tests uv run --group dev python "$TMPDIR/e2e.py"
    $ ! git grep -nE "copied reply|cd. home after|into a scratch|exactly as you ran it" -- README.md docs plugins/factory/README.md plugins/factory/agents plugins/factory/prompts plugins/factory/skills plugins/factory/scripts
    $ git status --short && git log --oneline -1
    ```
         201 replay.py
          72 plan.md
         273 total

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran; cat plugins/factory/scripts/evidence.py | sed -n '1,120p'; grep -nE '^(def|class|[A-Z_]+ =)' plugins/factory/scripts/evidence.py
Exit: 0
Output:
    1230:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    1236:def never_ran_findings(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    1246:SHAPE_INSIDE = "inside"
    1247:SHAPE_PIPE = "pipe"
    1248:SHAPE_CHAIN = "chain"
    1249:SHAPE_CD = "cd"
    1250:SHAPE_ALIKE = "alike"
    1251:SHAPE_UNSEEN = "unseen"
    1254:def _never_ran_shape(calls: list[dict], text: str, name: str, inside: bool) -> str:
    1285:def _wrong(text: str, run: Run, role: str) -> str | None:
    1317:def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    1391:def _problem(text: str, never_ran: dict | None = None) -> dict:
    1396:def write_evidence_record(
    1433:SHELL_TOOLS = ("Bash", "PowerShell")
    1436:EXIT_CODE_RE = re.compile(r"^Exit code (-?\d+)$")
    1439:ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")
    1442:def _result_text(content: object) -> str:
    1455:def session_calls(stdout: str) -> list[dict] | None:
    1509:def _not_executed(events: list[dict]) -> set[str]:
    1528:def _read_result(call: dict, block: dict) -> None:

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran; sed -n '1,140p' tests/test_evidence_record.py; cat .sdlc/work/550-evidence-citations-by-what-ran/replay.py
Exit: 0
Output:
                    record = f"{stem.removesuffix('.md')}.evidence.md"
                    text = blobs([(commit, f"{folder}/{record}")]).get((commit, f"{folder}/{record}"))
                    role = "behaviour" if row["reply"].endswith("behaviour.md") else "builder"
                    root = Path(scratch) / f"never-{k}" / name
                    ran = before_mend(text or "", row["mend"])
                    cited = as_cited(new, row["cited"], new.read_evidence_record(ran))
                    held = (ran, f"## Evidence\n\n$ {cited}\n")
                    found = refused(new, root, row["reply"], record, held, role)
                    verdict = "still refused" if found else "passes"
                    print(f"{verdict}: {name} {row['mend']} ({row['shape']}): `{row['cited'][:300]}`")
        print(f"\n# Taken by the base's judge and refused by this one: {len(worse)}")
        print("\n".join(worse))
        print(f"\n# Refused as never ran, though a call ran it: {len(false)}")
        print("\n".join(false))
        print("\n" + ", ".join(f"{v} {k}" for k, v in counts.items()))
        return 1 if worse or false or not counts["records"] else 0


    if __name__ == "__main__":
        sys.exit(main())

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran; grep -nE "def (_filed|_problems|_judge|_reply|_change)\b" -A22 tests/test_evidence_record.py tests/factory_helpers.py | head -90; sed -n 1085,1232p plugins/factory/scripts/evidence.py; sed -n 890,1020p plugins/factory/scripts/evidence.py; sed -n 1285,1400p plugins/factory/scripts/evidence.py
Exit: 0
Output:
                problems.append(_problem(f"{where}: `{shown}`: {words}; {READ_NOT_RUN}"))
                continue
            shape = _never_ran_shape(calls, command, folder.name, bool(unread))
            finding = {"cited": shown, "shape": shape, "named": named_calls}
            problems.append(_problem(f"{where}: `{shown}`: {words}", finding))
        if not citing:
            problems.append(_problem(f"{where}'s {EVIDENCE_CITES_NOTHING} (`$ <command>`)"))
        return problems


    def _problem(text: str, never_ran: dict | None = None) -> dict:
        """One of `_judged()`'s problems: its words, and its never-ran finding or None (490 R5)."""
        return {"text": text, "never_ran": never_ran}


    def write_evidence_record(
        root: Path,
        folder: Path,
        target: Path,
        session: str,

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran; sed -n 1396,1432p plugins/factory/scripts/evidence.py; grep -nE "write_evidence_record|^def _(judged|filed|record|problems|check|said)" -B1 -A20 tests/test_evidence_record.py | head -70; S=$(mktemp -d); echo $S
Exit: 0
Output:
    694-
    695-
    696-TYPED = "Built slice 1.\n\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"
    697-
    698-
    699-def test_a_typed_exit_never_passes(tmp_path, capsys, monkeypatch) -> None:
    700-    """R7: a builder report that types `exit: 0` under `./check.sh`, whose session's last run of
    --
    1597-        calls = factory.evidence.session_calls(stream)
    1598:        factory.evidence.write_evidence_record(root, folder, path, f"s-{k}", "build", calls)
    1599-    return factory.evidence.evidence_problems(root, folder, path, role), record
    1600-
    1601-
    1602-def test_a_refused_run_is_no_run_for_judging(tmp_path) -> None:
    1603-    """322 R2: 2026-12-08-19's shape: the cited command ran green, then the harness refused it
    1604-    in the same run and again in the mend's run; it is judged by the green run. Red, it is red
    1605-    for the builder and no stop for the behaviour check."""
    1606-    reply = f"Built.\n\n## Evidence\n\n$ {PYTEST}\n"
    1607-    for exit, want in ((0, []), (1, [f"build/round-1.md: `{PYTEST}`: its last run exited 1"])):
    <tmp>/tmp.tB3e7E8txv

### Call 8

Command:
    mkdir -p "$TMPDIR/b550" && cat > "$TMPDIR/b550/e2e.py" <<'EOF'
    import sys, tempfile
    from pathlib import Path
    from factory_helpers import NAME, _change, factory

    def call(c, exit=0, out=""):
        return {"command": c, "exit": exit, "why": None, "output": out}

    tmp = Path(tempfile.mkdtemp())
    root = _change(tmp)
    folder = root / ".sdlc" / "work" / NAME
    path = folder / "build" / "round-1.md"
    path.parent.mkdir(parents=True, exist_ok=True)

    def judge(cited, calls, role="builder"):
        path.write_text(f"Built.\n\n## Evidence\n\n```\n{cited}\n```\n", encoding="utf-8")
        rec = factory.evidence.evidence_record(folder, path)
        rec.unlink(missing_ok=True)
        factory.evidence.write_evidence_record(root, folder, path, "s", "build", calls)
        out = factory.evidence.evidence_problems(root, folder, path, role)
        print(f"{role:9} cite={cited!r} ran={[(c['command'], c['exit']) for c in calls]}\n   -> {out}")

    X = "pytest -q tests/a.py"
    for d in (str(root), "/some/other", "..", '"$TMPDIR/x y"'):
        judge(f"$ cd {d} && {X}", [call(X)])
    judge("$ pytest -q | tail -3", [call("cd /opt/x && pytest -q | tail -3")])
    judge("$ never-run --x", [call(X)])
    judge("$ pytest", [call("echo pytest"), call("pytest -q")])
    judge("$ pytest", [call("echo pytest")], "behaviour")
    judge("$ make a && make b", [call("make a"), call("make b")])
    judge("$ make a && make b", [call("make a"), call("make b", 1)])
    judge("$ make a; make c", [call("make a")])
    judge("$ date", [call("echo $(date)")])
    judge("$ date", [call("echo $(date)")], "behaviour")
    judge("$ pytest", [call("echo $(date) pytest")], "behaviour")
    judge("$ rm -x", [call("cat <<'E' > f\nrm -x\nE")], "behaviour")
    judge("$ rm -x", [call("cat <<'E' > f\n(rm -x)\n$(rm -x)\nE")], "behaviour")
    judge("$ rm -x", [call("echo 'a; rm -x' \"(rm -x)\" # ; rm -x")], "behaviour")
    judge("$ find . -exec ls {} \\\\;", [call("find . -exec ls {} \\;")])
    judge(f"$ cd /a && {X}", [call(f"cd /a && {X}", 1), call(f"cd /b && {X}")])
    judge(f"$ cd /a && {X}", [call(X, 1, out=f"$ cd /a && {X}")])
    judge(f"$ {X}", [call(X, 1)])
    judge(f"$ {X}", [call(X, 1)], "behaviour")
    judge(f"$ {X}", [call(X, None)], "behaviour")
    judge(f"$ {X}", [call(f"{X} | tail -1")])
    judge(f"$ ! {X}", [call(X, 0)])
    EOF
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran && PYTHONPATH=tests uv run --group dev python "$TMPDIR/b550/e2e.py"
Exit: 0
Output:
    behaviour cite='$ rm -x' ran=[("cat <<'E' > f\n(rm -x)\n$(rm -x)\nE", 0)]
       -> ['build/round-1.md: `rm -x`: the session never ran it']
    behaviour cite='$ rm -x' ran=[('echo \'a; rm -x\' "(rm -x)" # ; rm -x', 0)]
       -> ['build/round-1.md: `rm -x`: the session never ran it']
    builder   cite='$ find . -exec ls {} \\\\;' ran=[('find . -exec ls {} \\;', 0)]
       -> []
    builder   cite='$ cd /a && pytest -q tests/a.py' ran=[('cd /a && pytest -q tests/a.py', 1), ('cd /b && pytest -q tests/a.py', 0)]
       -> ['build/round-1.md: `cd /a && pytest -q tests/a.py`: its last run exited 1']
    builder   cite='$ cd /a && pytest -q tests/a.py' ran=[('pytest -q tests/a.py', 1)]
       -> ['build/round-1.md: `cd /a && pytest -q tests/a.py`: its last run exited 1']
    builder   cite='$ pytest -q tests/a.py' ran=[('pytest -q tests/a.py', 1)]
       -> ['build/round-1.md: `pytest -q tests/a.py`: its last run exited 1']
    behaviour cite='$ pytest -q tests/a.py' ran=[('pytest -q tests/a.py', 1)]
       -> []
    behaviour cite='$ pytest -q tests/a.py' ran=[('pytest -q tests/a.py', None)]
       -> ['build/round-1.md: `pytest -q tests/a.py`: its last run has no exit (no exit)']
    builder   cite='$ pytest -q tests/a.py' ran=[('pytest -q tests/a.py | tail -1', 0)]
       -> ["build/round-1.md: `pytest -q tests/a.py`: it ran only as part of `pytest -q tests/a.py | tail -1`, whose exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"]
    builder   cite='$ ! pytest -q tests/a.py' ran=[('pytest -q tests/a.py', 0)]
       -> ['build/round-1.md: `! pytest -q tests/a.py`: its last run exited 0, where `!` expects a non-zero exit']

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran; git diff --numstat; git diff docs plugins/factory/README.md plugins/factory/agents/builder.md plugins/factory/agents/resolver.md plugins/factory/agents/reviewer-behaviour.md plugins/factory/prompts; git check-ignore -v .sdlc/work/550-evidence-citations-by-what-ran/__pycache__/replay.cpython-314.pyc
Exit: 0
Output:
    -result without its `$` line is a claim, and the skill's
    -script stops the run on a reply without this section.
    +run and why.
    +
    +**End with `## Evidence`:** cite each command your verdict rests on, as `$ <command>`. One that
    +failed is your evidence for a CHANGE, never a stop; one you never ran is a stop.
    diff --git a/plugins/factory/prompts/mend.md b/plugins/factory/prompts/mend.md
    index 0514bd86..86c4af0d 100644
    --- a/plugins/factory/prompts/mend.md
    +++ b/plugins/factory/prompts/mend.md
    @@ -7,7 +7,7 @@

     ## evidence

    -The script can't accept your evidence: ${problems}. Run each command named again, unpiped and never inside a substitution, a subshell or a background job, and reply again, the whole reply, ending with ## Evidence: each command your claims
    +The script can't accept your evidence: ${problems}. Run each command named again, then reply again, the whole reply, ending with ## Evidence.

     ## verdict

    .gitignore:2:__pycache__/	.sdlc/work/550-evidence-citations-by-what-ran/__pycache__/replay.cpython-314.pyc

### Call 10

Command:
    PYTHONPATH=tests uv run --group dev python "$TMPDIR/b550/e2e.py"
Exit: 0
Output:
    behaviour cite='$ rm -x' ran=[("cat <<'E' > f\n(rm -x)\n$(rm -x)\nE", 0)]
       -> ['build/round-1.md: `rm -x`: the session never ran it']
    behaviour cite='$ rm -x' ran=[('echo \'a; rm -x\' "(rm -x)" # ; rm -x', 0)]
       -> ['build/round-1.md: `rm -x`: the session never ran it']
    builder   cite='$ find . -exec ls {} \\\\;' ran=[('find . -exec ls {} \\;', 0)]
       -> []
    builder   cite='$ cd /a && pytest -q tests/a.py' ran=[('cd /a && pytest -q tests/a.py', 1), ('cd /b && pytest -q tests/a.py', 0)]
       -> ['build/round-1.md: `cd /a && pytest -q tests/a.py`: its last run exited 1']
    builder   cite='$ cd /a && pytest -q tests/a.py' ran=[('pytest -q tests/a.py', 1)]
       -> ['build/round-1.md: `cd /a && pytest -q tests/a.py`: its last run exited 1']
    builder   cite='$ pytest -q tests/a.py' ran=[('pytest -q tests/a.py', 1)]
       -> ['build/round-1.md: `pytest -q tests/a.py`: its last run exited 1']
    behaviour cite='$ pytest -q tests/a.py' ran=[('pytest -q tests/a.py', 1)]
       -> []
    behaviour cite='$ pytest -q tests/a.py' ran=[('pytest -q tests/a.py', None)]
       -> ['build/round-1.md: `pytest -q tests/a.py`: its last run has no exit (no exit)']
    builder   cite='$ pytest -q tests/a.py' ran=[('pytest -q tests/a.py | tail -1', 0)]
       -> ["build/round-1.md: `pytest -q tests/a.py`: it ran only as part of `pytest -q tests/a.py | tail -1`, whose exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"]
    builder   cite='$ ! pytest -q tests/a.py' ran=[('pytest -q tests/a.py', 0)]
       -> ['build/round-1.md: `! pytest -q tests/a.py`: its last run exited 0, where `!` expects a non-zero exit']

