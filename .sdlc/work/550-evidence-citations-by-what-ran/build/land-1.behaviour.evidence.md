# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 84659c93-fe91-4292-8692-5f591863beb9
Task: land-review

### Call 1

Command:
    cd .sdlc/work/550-evidence-citations-by-what-ran && ls -R . && cat intent.md spec.md checks.md decisions.md build/*.gate.md 2>/dev/null; cd ../../..; git diff --stat 6ccce588ee5cd09afe398d0cb4bf3f8187eb20f9...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
    idea: 2026-12-24-1
    depends_on: [549]
    serves: [O7, O6]
    origin: self
    ---

    # 550 — The evidence check matches a citation by what ran, not by how it is worded

    ## Problem

    The factory stops a builder report, a resolver report or a behaviour check whose `## Evidence`
    cites a command that doesn't match, as written, a call the session ran
    (`plugins/factory/scripts/evidence.py`, `_judged()`). The guard behind it is sound: a claim must
    rest on a command that ran, with its exit. But most of the module is now rules about how a
    citation is worded: a `cd` home and the calls that ran at home (`_home_cd()`, `_home_walk()`,
    `_home_run()`), a move inside the checkout or into a scratch folder that does or doesn't carry
    (`_inside()`, `_scratch()`), a part of a chain and whether its exit tells (`_part_exit()`,
    `_and_chain()`), a doubled backslash, a heredoc's lines, a copied reply. Each one was added after a
    ...
    </persisted-output>

### Call 2

Command:
    cd .sdlc/work/550-evidence-citations-by-what-ran; cat checks.md decisions.md build/land-1.gate.md build/land-accept.md decision.md; ls build/*.gate.md; echo "cpus=$SDLC_CPUS"; cd ../../..; git diff --stat 6ccce588ee5cd09afe398d0cb4bf3f8187eb20f9...HEAD -- . ':!.sdlc/work'
Exit: 0
Output:
    ! grep -nE '^(def )?(_home_walk|_home_run|_home_cd|_inside|_scratch|_undoubled|_copied|CITED_COPIED|CWD_RESET)\b' "$f" || exit 1
    was=$(git show "$SDLC_BASE:$f" | wc -l)
    now=$(wc -l < "$f")
    echo "evidence.py: $was lines, now $now"
    test "$was" -gt 0 && test $((was - now)) -ge 200
    ```

    ## The prompts are shorter

    R15: the three prompts that cite evidence lose 600 words between them, and no longer teach how to
    word a citation. Only writing the lessons back could fail it.

    ```sh
    cd plugins/factory || exit 1
    was=0
    now=0
    for a in builder resolver reviewer-behaviour; do
      was=$((was + $(git show "$SDLC_BASE:plugins/factory/agents/$a.md" | wc -w)))
    ...
    </persisted-output>

### Call 3

Command:
    cat plugins/factory/scripts/evidence.py; cat .sdlc/work/550-evidence-citations-by-what-ran/replay.py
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
    it would be in history for good. So is each match of a regular expression the base branch's
    `.sdlc/factory.toml` lists in `[evidence] redact` (354): text a host's own content check refuses,
    which the record, vouched and never edited, would otherwise carry into that check. The writer and
    the judge are each given the list by `factory.evidence_redact()`, its one reader, so the two never
    disagree; this module reads no config itself. The reply the record sits beside is filed with each
    such match written the same way (`factory._host_redacted()`, 414). Each version of the record is
    ...
    </persisted-output>

### Call 4

Command:
    sed -n 250,600p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        """`text` as a refusal quotes it (477): runs of ASCII whitespace one space, as ever, and each
        other space shown as its `\\uHHHH` escape, so the reader sees what the session ran."""
        spaced = ASCII_SPACE_RE.sub(" ", text).strip(ASCII_SPACE)
        return "".join(f"\\u{ord(c):04x}" if c.isspace() and c != " " else c for c in spaced)


    # The main checkout's root as `factory._placeholders()` writes it, where no worktree's place under
    # it follows: the one mark a citation may write for this change's own worktree too (300).
    # `factory.py`'s `CLONE_MARK`, pinned by `tests/test_modules.py`.
    BARE_CLONE = "<path-to-clone>"
    BARE_CLONE_RE = re.compile(rf"{re.escape(BARE_CLONE)}(?!/\.claude/worktrees/)")


    def _cloned(text: str, name: str) -> list[str]:
        """The commands citation `text` names a run by (300): itself, and, when it writes a bare
        `<path-to-clone>` (`BARE_CLONE_RE`), the same with each written as change `name`'s own
        worktree, `<path-to-clone>/.claude/worktrees/<name>`. One way only: a citation that spells
        out a worktree names only that worktree's runs, and another change's worktree is never its."""
        own = BARE_CLONE_RE.sub(f"{BARE_CLONE}/.claude/worktrees/{name}", text)
        return list(dict.fromkeys((text, own)))

### Call 5

Command:
    sed -n 600,1000p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        return list(dict.fromkeys([*texts, *(LEADING_CD_RE.sub(r"\1", t, count=1) for t in texts)]))


    def _chain(text: str) -> list[str]:
        """Citation `text`'s commands when it joins two or more by `&&`, `;` or a newline (550 R4), a
        pipeline one of them, an echoed exit dropped; empty for any other, one led by `! `, which
        negates its first alone, included."""
        parts = (_nested(ECHO_EXIT_RE.sub("", text)) or [[]])[-1]
        if text.startswith(NEGATED) or not {sep for sep, _ in parts} <= {"", "&&", ";", "|"}:
            return []
        units: list[str] = []
        for sep, part in parts:
            if sep != "|":
                units.append(part)
                continue
            # A heredoc's body follows the whole line that opens it, never the stage alone.
            line, newline, body = units[-1].partition("\n")
            opens = bool(HEREDOC_RE.search(line))
            units[-1] = f"{line} | {part}{newline}{body}" if opens else f"{units[-1]} | {part}"
        return units if len(units) > 1 else []

### Call 6

Command:
    sed -n 1000,1300p plugins/factory/scripts/evidence.py; grep -n "def \|^class " plugins/factory/scripts/evidence.py | sed -n 1,90p
Exit: 0
Output:
    1077:def _hook_refused(call: dict) -> bool:
    1090:def _reads_a_file(command: str) -> bool:
    1108:def _nested(command: str) -> list[list[tuple[str, str]]] | None:
    1118:    def level(start: int, closer: str, runs: bool = True) -> dict:
    1121:    def cut(end: int, sep: str = "") -> None:
    1128:    def close(end: int) -> None:
    1198:def _inside_run(calls: list[dict], text: str, name: str) -> Run | None:
    1219:def _unread_run(calls: list[dict], text: str, name: str) -> tuple[dict, str] | None:
    1235:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    1241:def never_ran_findings(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    1259:def _never_ran_shape(calls: list[dict], text: str, name: str, inside: bool) -> str:
    1266:    def ran(command: str) -> bool:
    1290:def _wrong(text: str, run: Run, role: str) -> str | None:
    1322:def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    1396:def _problem(text: str, never_ran: dict | None = None) -> dict:
    1401:def write_evidence_record(
    1447:def _result_text(content: object) -> str:
    1460:def session_calls(stdout: str) -> list[dict] | None:
    1514:def _not_executed(events: list[dict]) -> set[str]:
    1533:def _read_result(call: dict, block: dict) -> None:

### Call 7

Command:
    sed -n 1290,1400p plugins/factory/scripts/evidence.py; cat plugins/factory/agents/reviewer-behaviour.md | sed -n 60,200p
Exit: 0
Output:
      - OPTION: both, merged — nothing lost; a merge the spec never describes
      - WHY: the spec's reopen keeps one draft
    ```

    Name why you ask inside the brackets when you can, `[blocking: spec]` or `[default: policy]`:
    `spec` (the spec is silent on it, or has it wrong), `policy` (a rule or trade-off only the person
    sets), `scope` (whether it belongs in this change at all) or `version` (a version of something
    kept outside the repo, to approve). A reason is optional and decides nothing: `decisions` files it
    as a `- REASON:` line under the ledger line, for the retrospective, any other word as `other`.

    Something the person should know now, that stops nothing and asks them nothing (the spec's scope
    is wrong, a premise in it doesn't hold), is neither a CHANGE nor a decision: write it as one line,
    `- FINDING: <what you found, and why it matters>`. The supervisor tells the person at once, and the
    run goes on.

    Then `## Notes`: each check in `checks.md` and what you expect of it, and anything you couldn't
    run and why.

    **End with `## Evidence`:** cite each command your verdict rests on, as `$ <command>`. One that
    failed is your evidence for a CHANGE, never a stop; one you never ran is a stop.

### Call 8

Command:
    grep -n "def evidence_redact\|def vouched\|def _vouch\b\|def write_evidence_record" -A3 plugins/factory/scripts/*.py | head -40; grep -n "def \(record\|judge\|repo\|_repo\|change\)\w*\|^def \|^@pytest.fixture" tests/test_evidence_record.py | head -50; grep -n "evidence" tests/test_evidence_record.py | head -30
Exit: 0
Output:
    165:    calls = factory.evidence.session_calls(POWERSHELL.read_text(encoding="utf-8"))
    168:        "uv run --group dev pytest -q tests/test_other.py": factory.evidence.CITED_NEVER_RAN,
    169:        'python -c "import sys; sys.exit(1)"': factory.evidence.CITED_RED_RUN,
    170:        "Start-Sleep 3; Write-Output done": factory.evidence.CITED_NO_EXIT,
    171:        REFUSED_PS: factory.evidence.CITED_REFUSED,
    185:    assert factory.evidence.session_calls("") is None
    186:    assert factory.evidence.session_calls("claude: command not found\n[1, 2]\n") is None
    187:    assert factory.evidence.session_calls(_stream()) == []
    194:    calls = factory.evidence.session_calls(
    218:        return 0, [reply], None, None, factory.evidence.session_calls(stdout)
    236:    record, `build/round-<N>.evidence.md`, vouched before it is written; a later run appends."""
    242:    record = folder / "build" / "round-1.evidence.md"
    243:    assert out["evidence"] == {"record": f".sdlc/work/{NAME}/build/round-1.evidence.md",
    251:    assert _rows(root)[-1]["record"] == "build/round-1.evidence.md"
    253:    factory.evidence.write_evidence_record(
    259:    assert [c["exit"] for c in factory.evidence.read_evidence_record(again)] == [1, 0]
    266:    """R4: the record beside each reply that owes evidence, always under `build/`."""
    269:        ("build/round-3.md", "build/round-3.evidence.md"),
    270:        ("build/land-2.md", "build/land-2.evidence.md"),
    271:        ("reviews/round-3/behaviour.md", "build/round-3.behaviour.evidence.md"),

### Call 9

Command:
    sed -n 640,700p tests/test_evidence_record.py; sed -n 1,30p tests/test_evidence_record.py
Exit: 0
Output:
    import hashlib
    import json
    import re
    import tempfile
    from pathlib import Path

    import pytest
    from factory_helpers import NAME, _build_report, _change, _git, _run, factory, sdlc
    from test_prompts import Case, _reviewed
    from test_prompts import factory as prompted

    STREAM = Path(__file__).resolve().parent / "fixtures" / "stream-bash-calls.jsonl"
    SCRIPTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "scripts"

    # ---------------------------------------------------------------- R1: the mend names its problems

    BUILDER = "build/round-1.md: `./check.sh` has no `exit:` line"
    BEHAVIOUR = "reviews/round-1/behaviour.md's `## Evidence` shows no command run (`$ <command>`)"
    OTHER = "reviews/round-1/verified.md: C2 answered twice"

### Call 10

Command:
    git diff 6ccce588ee5cd09afe398d0cb4bf3f8187eb20f9...HEAD -- plugins/factory/agents plugins/factory/prompts plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills plugins/factory/scripts/factory.py
Exit: 0
Output:
    diff --git a/plugins/factory/skills/build/SKILL.md b/plugins/factory/skills/build/SKILL.md
    index 5504e6a9..240570d9 100644
    --- a/plugins/factory/skills/build/SKILL.md
    +++ b/plugins/factory/skills/build/SKILL.md
    @@ -306,10 +306,10 @@ run is stopped, its problems and the way on, for the board and `/sdlc:status`;
     `build/round-<N>.files` by `snapshot`; `decisions.md` for the calls the agents raise; `notes.md` for
     what the rounds don't resolve; with a `restart`, `decision-<n>.md` and `build/round-<R>.restart.md`
     by `restart`. Say that the run will ask them about any blocking decision, and that every builder
    -report and behaviour check must end with its `## Evidence` (each command its claims rest on, cited
    -as it ran it, which the script checks against what the session ran), or the change stops: the
    -behaviour check runs the spec's end-to-end path, and reads `checks.md`
    -without running it, which `/sdlc:ship` does under a prompt.
    +report and behaviour check must end with its `## Evidence` (each command its claims rest on, which
    +the script checks against what the session ran), or the change stops: the behaviour check runs the
    +spec's end-to-end path, and reads `checks.md` without running it, which `/sdlc:ship` does under a
    +prompt.

     ## Step 2 — WAIT for explicit approval

### Call 11

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.py" <<'EOF'
    import sys, tempfile
    from pathlib import Path
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path.cwd() / "tests"))
    from test_evidence_record import _call, _judged, factory

    tmp = Path(tempfile.mkdtemp())


    def case(label, cited, *calls, role="builder", raw=False):
        reply = cited if raw else f"Built.\n\n## Evidence\n\n```\n$ {cited}\n```\n"
        out = _judged(tmp, "build/round-1.md" if role == "builder" else "reviews/round-1/behaviour.md",
                      reply, list(calls), role=role)
        print(f"{label}: {[p.split('.md: ', 1)[-1][:170] for p in out]}")


    X = "uv run pytest -q"
    g, r = _call(X, 0), _call(X, 1)
    print("--- should pass")
    case("spec path cd && X", f"cd /some/where && {X}", g)
    case("cd .. ; X", f"cd .. ; {X}", g)
    case("cd quoted newline", f'cd "/a b"\n{X}', g)
    case("part of chain", "pytest -q | tail -3", _call("cd /opt/x && pytest -q | tail -3", 0))
    case("chain run apart", "a; b", _call("a", 0), _call("b", 0))
    case("doubled backslash", r"find . -exec ls {} \\;", _call(r"find . -exec ls {} \;", 0))
    case("inside subst, behaviour", "pytest", _call("v=$(pytest)", 0), role="behaviour")
    print("--- should stop")
    case("never ran", "uv run pytest tests/never.py", g)
    case("cd && never ran", "cd /x && make never", g)
    case("echo pytest", "pytest", _call("echo pytest", 0))
    case("prefix only", "pytest", _call("pytest -q", 0))
    case("argument after subst", "pytest", _call("echo $(date) pytest", 0), role="behaviour")
    case("heredoc body", "pytest", _call("cat <<'EOF'\npytest\nEOF", 0), role="behaviour")
    case("comment", "pytest", _call("echo $(date) # pytest", 0), role="behaviour")
    case("quoted", "pytest", _call("echo $(date) 'a; pytest'", 0), role="behaviour")
    case("inside subst, builder", "pytest", _call("v=$(pytest)", 0))
    case("red", f"cd /x && {X}", r)
    case("red as written beats later green", f"cd /a && {X}", _call(f"cd /a && {X}", 1), _call(f"cd /b && {X}", 0))
    case("red behind pipe", X, _call(f"{X} | tail", 0))
    case("red before ;", X, _call(f"{X}; echo done", 0))
    case("row: first before ;", "a && b", _call("x || a && b; c", 0))
    case("row: first skipped by ||", "a && b", _call("true || a && b", 0))
    case("row: first red before ;", "a; b", _call("z; a; b", 0))
    case("chain one red", "a && b", _call("a", 1), _call("b", 0))
    case("chain newline one red", "a\nb", _call("a", 1), _call("b", 0))
    case("chain one never", "a; b", _call("a", 0))
    case("chain ||", "a || b", _call("a", 0), _call("b", 0))
    case("! chain", "! a && b", _call("a", 1), _call("b", 0))
    case("! green", f"! {X}", g)
    case("printed line hides red", f"cd /x && {X}", r, _call("cat notes", 0, f"$ cd /x && {X}"))
    case("no exit", X, _call(X, None, why="run in the background"))
    case("no section", "Built.\n", g, raw=True)
    case("cites nothing", "## Evidence\n\nran it\n", g, raw=True)
    EOF
    uv run --group dev python "$S/e2e.py"
Exit: 0
Output:
    comment: ['`pytest`: the session never ran it']
    quoted: ['`pytest`: the session never ran it']
    inside subst, builder: ["`pytest`: it ran only as part of `v=$(pytest)`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    red: ['`cd /x && uv run pytest -q`: its last run exited 1']
    red as written beats later green: ['`cd /a && uv run pytest -q`: its last run exited 1']
    red behind pipe: ["`uv run pytest -q`: it ran only as part of `uv run pytest -q | tail`, whose exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"]
    red before ;: ["`uv run pytest -q`: it ran only as part of `uv run pytest -q; echo done`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    row: first before ;: ["`a && b`: it ran only as part of `x || a && b; c`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    row: first skipped by ||: ["`a && b`: it ran only as part of `true || a && b`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    row: first red before ;: ["`a; b`: it ran only as part of `z; a; b`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    chain one red: ['`a && b`: `a`: its last run exited 1']
    chain newline one red: ['`a`: its last run exited 1']
    chain one never: ['`a; b`: the session never ran it']
    chain ||: ['`a || b`: the session never ran it; it ran `a`']
    ! chain: ['`! a && b`: the session never ran it; it ran `a`']
    ! green: ['`! uv run pytest -q`: its last run exited 0, where `!` expects a non-zero exit']
    printed line hides red: ['`cd /x && uv run pytest -q`: its last run exited 1']
    no exit: ['`uv run pytest -q`: its last run has no exit (run in the background)']
    no section: ['build/round-1.md has no `## Evidence` section: each command your claims rest on, as `$ <command>`']
    cites nothing: ["build/round-1.md's `## Evidence` cites no command (`$ <command>`)"]

### Call 12

Command:
    uv run --group dev python <tmp>/tmp.9hrW4zUznh/e2e.py
Exit: 0
Output:
    comment: ['`pytest`: the session never ran it']
    quoted: ['`pytest`: the session never ran it']
    inside subst, builder: ["`pytest`: it ran only as part of `v=$(pytest)`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    red: ['`cd /x && uv run pytest -q`: its last run exited 1']
    red as written beats later green: ['`cd /a && uv run pytest -q`: its last run exited 1']
    red behind pipe: ["`uv run pytest -q`: it ran only as part of `uv run pytest -q | tail`, whose exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"]
    red before ;: ["`uv run pytest -q`: it ran only as part of `uv run pytest -q; echo done`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    row: first before ;: ["`a && b`: it ran only as part of `x || a && b; c`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    row: first skipped by ||: ["`a && b`: it ran only as part of `true || a && b`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    row: first red before ;: ["`a; b`: it ran only as part of `z; a; b`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    chain one red: ['`a && b`: `a`: its last run exited 1']
    chain newline one red: ['`a`: its last run exited 1']
    chain one never: ['`a; b`: the session never ran it']
    chain ||: ['`a || b`: the session never ran it; it ran `a`']
    ! chain: ['`! a && b`: the session never ran it; it ran `a`']
    ! green: ['`! uv run pytest -q`: its last run exited 0, where `!` expects a non-zero exit']
    printed line hides red: ['`cd /x && uv run pytest -q`: its last run exited 1']
    no exit: ['`uv run pytest -q`: its last run has no exit (run in the background)']
    no section: ['build/round-1.md has no `## Evidence` section: each command your claims rest on, as `$ <command>`']
    cites nothing: ["build/round-1.md's `## Evidence` cites no command (`$ <command>`)"]

