# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e22a66c8-94e7-4642-b689-a0cc8a2b2f1c
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/.sdlc/work/550-evidence-citations-by-what-ran; ls -R . ; cat intent.md checks.md decisions.md; cat build/round-2.gate.md; git -C ../../.. log --oneline -5; git -C ../../.. status --short; echo $SDLC_CPUS
Exit: 0
Output:
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M tests/prompts/land-mend-evidence.txt
     M tests/prompts/land-reask-evidence.txt
     M tests/prompts/mend-behaviour.txt
     M tests/prompts/mend-builder.txt
     M tests/prompts/patch-mend-builder.txt
     M tests/prompts/reask-builder.txt
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
    ?? .sdlc/work/550-evidence-citations-by-what-ran/
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran; cat .sdlc/work/550-evidence-citations-by-what-ran/spec.md; cat .sdlc/work/550-evidence-citations-by-what-ran/reviews/round-1/behaviour.md; cat .sdlc/work/550-evidence-citations-by-what-ran/replay.py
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

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran; cat plugins/factory/scripts/evidence.py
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
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran; grep -nE "def |^class |^[A-Z_]+ =" plugins/factory/scripts/evidence.py | head -90
Exit: 0
Output:
    969:LEADING_CD_RE = re.compile(
    974:def _bare_cd(text: str) -> list[str]:
    982:def _chain(text: str) -> list[str]:
    1001:def _found(calls: list[dict], refused: list[dict], text: str, name: str) -> list[tuple[str, Run]]:
    1007:    def run(command: str) -> Run | None:
    1022:def _flipped(exit: int, flip: bool) -> str | None:
    1032:EVIDENCE_NO_SECTION = f"has no `{EVIDENCE}` section"
    1033:EVIDENCE_CITES_NOTHING = f"`{EVIDENCE}` cites no command"
    1034:EVIDENCE_NO_RECORD = "evidence record"
    1035:CITED_NEVER_RAN = "the session never ran it"
    1036:CITED_NO_EXIT = "its last run has no exit"
    1037:CITED_PART_RUN = "it ran only as part of"
    1038:CITED_RED_RUN = "its last run exited"
    1039:CITED_REFUSED = "the harness refused every run of it before it started"
    1041:CITED_HOOK_REFUSED = "a hook refused its last run before it started"
    1044:CITED_UNSPLIT = "which the script can't split into its commands"
    1051:REFUSED_BEFORE_RUN = (
    1059:NOT_EXECUTED = "Claude Code never ran it: "
    1062:def _refused(call: dict) -> bool:
    1074:HOOK_REFUSED_RE = re.compile(r"^PreToolUse:(?:Bash|PowerShell) hook error: ")

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran; awk 'NR>=433 && NR<=458' plugins/factory/scripts/evidence.py; awk 'NR>=719 && NR<=1240' plugins/factory/scripts/evidence.py
Exit: 0
Output:
    def _unread_run(calls: list[dict], text: str, name: str) -> tuple[dict, str] | None:
        """The latest of `calls` the script can't read the commands of (`_nested()`) whose text holds
        citation `text`, a `! ` citation's bare command, as a whole-word run (473): `(call, reason)`.
        Read only for a citation no call ran, to say why: it never makes one pass."""
        found = [
            re.compile(rf"(?<![^{WORD_EDGE}]){re.escape(_command_key(t))}(?![^{WORD_EDGE}])")
            for t in _cloned(text.removeprefix(NEGATED).strip(), name)
        ]
        for call in reversed(calls):
            ran = ECHO_EXIT_RE.sub("", call["command"])
            reason = _split(ran)[1]
            if reason and _nested(ran) is None and any(f.search(_command_key(ran)) for f in found):
                return call, reason
        return None


    def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
        """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): each problem's
        words, as `_judged()`, the one judge, says them."""
        return [item["text"] for item in _judged(root, folder, reply, role)]

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran; uv run --group dev pytest -q tests/test_evidence_record.py -n 1 2>&1 | tail -5; git diff --numstat; grep -n "def \|^ROOT\|^import\|^from" tests/test_evidence_record.py | head -60
Exit: 0
Output:
    667:def _judged(tmp_path, rel: str, reply: str, *runs: list[dict], role: str = "builder"):
    685:def test_no_old_rules_remain() -> None:
    699:def test_a_typed_exit_never_passes(tmp_path, capsys, monkeypatch) -> None:
    711:def test_a_command_never_run_is_named(tmp_path) -> None:
    743:def test_a_behaviour_check_s_red_is_not_a_stop(tmp_path) -> None:
    761:def test_a_citation_matches_whole_commands_and_the_last_run_wins(tmp_path) -> None:
    766:    def judged(cited: str, *runs: list[dict]) -> list[str]:
    794:def test_without_a_record_the_reply_is_a_stop(tmp_path) -> None:
    840:def test_the_evidence_prompts_ask_for_citations() -> None:
    856:def test_a_call_splits_into_its_parts() -> None:
    877:def test_a_comment_ends_at_its_newline() -> None:
    904:def test_a_command_after_a_comment_line_counts_as_run(tmp_path) -> None:
    921:def test_a_blank_line_ends_a_part() -> None:
    939:def test_a_command_after_a_blank_line_counts_as_run(tmp_path) -> None:
    950:def test_a_call_splits_around_a_heredoc() -> None:
    991:def test_a_cited_heredoc_and_the_line_after_it_count_as_run(tmp_path, monkeypatch) -> None:
    1042:def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    1047:def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    1073:def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
    1109:def test_248_s_round_2_behaviour_check_has_no_evidence_problem(tmp_path) -> None:

### Call 7

Command:
    mkdir -p "$TMPDIR/b550r2" && cat > "$TMPDIR/b550r2/e2e.py" <<'EOF'
    import sys, tempfile
    from pathlib import Path
    sys.path.insert(0, "tests")
    from test_evidence_record import _call, _judged

    def case(label, cited, *runs, role="builder"):
        with tempfile.TemporaryDirectory() as d:
            got = _judged(Path(d), "build/round-1.md", f"## Evidence\n\n```\n$ {cited}\n```\n", *runs, role=role)
        print(f"{label}: {cited!r} {[c['command'] for c in runs]} -> {[g[-160:] for g in got] or 'PASS'}")

    case("cd dropped", "cd /w && pytest", _call("pytest", 0))
    case("never ran", "pytest other", _call("pytest", 0))
    case("backslashes", r"find . -exec ls {} \\;", _call(r"find . -exec ls {} \;", 0))
    case("chain apart", "a && b", _call("a", 0), _call("b", 0))
    case("kept: ; row, earlier masked", "a; b", _call("x && a; b", 0))
    case("kept: newline row", "a\nb", _call("x; a; b", 0))
    case("kept: row before more", "a; b", _call("a; b; c", 0))
    case("kept: skipped by ||", "a && b", _call("z || a && b", 0))
    case("kept: || then ;", "a; b", _call("z || a; b", 0))
    case("kept: pipe then ;", "a | t; b", _call("x; a | t; b", 0))
    case("kept: && then ;", "a && b; c", _call("x; a && b; c", 0))
    case("row all told", "a && b", _call("x; a && b", 0))
    case("row red", "a && b", _call("x; a && b", 1))
    case("row red last", "a; b", _call("x; a; b", 1))
    case("negated row", "! a; b", _call("x; a; b", 1))
    case("row in subshell", "a; b", _call("(x); a; b", 0))
    case("pipe", "pytest -q", _call("pytest -q | tail -3", 0))
    case("red", "pytest", _call("pytest", 1))
    case("no exit", "pytest", _call("pytest", None, why="run in the background"))
    case("argument", "pytest", _call("echo pytest", 0))
    case("heredoc body", "pytest", _call("cat <<EOF\npytest\nEOF", 0))
    case("behaviour red", "pytest", _call("pytest", 1), role="behaviour")
    EOF
    cd <path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    PYTHONPATH=tests uv run --group dev python "$TMPDIR/b550r2/e2e.py"
Exit: 1
Output:
    Traceback (most recent call last):
      File "<tmp>//b550r2/e2e.py", line 11, in <module>
        case("cd dropped", "cd /w && pytest", _call("pytest", 0))
        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<tmp>//b550r2/e2e.py", line 8, in case
        got = _judged(Path(d), "build/round-1.md", f"## Evidence\n\n```\n$ {cited}\n```\n", *runs, role=role)
      File "<path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/tests/test_evidence_record.py", line 680, in _judged
        factory.evidence.write_evidence_record(root, folder, path, f"s-{k}", "build", calls)
        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/plugins/factory/scripts/evidence.py", line 1427, in write_evidence_record
        told = evidence_run_text(k, session, task, redacted_calls(calls, shapes), replaced)
                                                   ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^
      File "<path-to-clone>/.claude/worktrees/550-evidence-citations-by-what-ran/plugins/factory/scripts/evidence.py", line 245, in redacted_calls
        {
        ...<4 lines>...
        }
    TypeError: 'str' object is not a mapping

### Call 9

Command:
    sed -i '' 's/, \*runs, role=role)$/, list(runs), role=role)/' "$TMPDIR/b550r2/e2e.py"
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    PYTHONPATH=tests uv run --group dev python "$TMPDIR/b550r2/e2e.py"
Exit: 0
Output:
    backslashes: 'find . -exec ls {} \\\\;' ['find . -exec ls {} \\;'] -> PASS
    chain apart: 'a && b' ['a', 'b'] -> PASS
    kept: ; row, earlier masked: 'a; b' ['x && a; b'] -> ["build/round-1.md: `a; b`: it ran only as part of `x && a; b`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    kept: newline row: 'a\nb' ['x; a; b'] -> ["build/round-1.md: `a`: it ran only as part of `x; a; b`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    kept: row before more: 'a; b' ['a; b; c'] -> ["build/round-1.md: `a; b`: it ran only as part of `a; b; c`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    kept: skipped by ||: 'a && b' ['z || a && b'] -> ["build/round-1.md: `a && b`: it ran only as part of `z || a && b`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    kept: || then ;: 'a; b' ['z || a; b'] -> ["build/round-1.md: `a; b`: it ran only as part of `z || a; b`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    kept: pipe then ;: 'a | t; b' ['x; a | t; b'] -> ["build/round-1.md: `a | t; b`: it ran only as part of `x; a | t; b`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    kept: && then ;: 'a && b; c' ['x; a && b; c'] -> ["build/round-1.md: `a && b; c`: it ran only as part of `x; a && b; c`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    row all told: 'a && b' ['x; a && b'] -> PASS
    row red: 'a && b' ['x; a && b'] -> ["build/round-1.md: `a && b`: it ran only as part of `x; a && b`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    row red last: 'a; b' ['x; a; b'] -> ['build/round-1.md: `a; b`: its last run exited 1']
    negated row: '! a; b' ['x; a; b'] -> ["build/round-1.md: `! a; b`: it ran only as part of `x; a; b`, whose exit doesn't tell for it: run it on its own"]
    row in subshell: 'a; b' ['(x); a; b'] -> ["build/round-1.md: `a; b`: it ran only as part of `(x); a; b`, whose exit doesn't tell for it: run it on its own, or join it with `&&`"]
    pipe: 'pytest -q' ['pytest -q | tail -3'] -> ["build/round-1.md: `pytest -q`: it ran only as part of `pytest -q | tail -3`, whose exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"]
    red: 'pytest' ['pytest'] -> ['build/round-1.md: `pytest`: its last run exited 1']
    no exit: 'pytest' ['pytest'] -> ['build/round-1.md: `pytest`: its last run has no exit (run in the background)']
    argument: 'pytest' ['echo pytest'] -> ['build/round-1.md: `pytest`: the session never ran it']
    heredoc body: 'pytest' ['cat <<EOF\npytest\nEOF'] -> ['build/round-1.md: `pytest`: the session never ran it']
    behaviour red: 'pytest' ['pytest'] -> PASS

### Call 11

Command:
    git diff --numstat -- plugins/factory/scripts/evidence.py
Exit: 0
Output:
    391	599	plugins/factory/scripts/evidence.py

### Call 12

Command:
    git diff --numstat
Exit: 0
Output:
    3	4	plugins/factory/agents/reviewer-docs.md
    3	4	plugins/factory/agents/reviewer-security.md
    3	4	plugins/factory/agents/reviewer-test.md
    1	1	plugins/factory/prompts/mend.md
    391	599	plugins/factory/scripts/evidence.py
    2	3	plugins/factory/scripts/factory.py
    4	4	plugins/factory/skills/build/SKILL.md
    1	1	tests/prompts/land-mend-evidence.txt
    1	1	tests/prompts/land-reask-evidence.txt
    1	1	tests/prompts/mend-behaviour.txt
    1	1	tests/prompts/mend-builder.txt
    1	1	tests/prompts/patch-mend-builder.txt
    1	1	tests/prompts/reask-builder.txt
    368	647	tests/test_evidence_record.py
    13	17	tests/test_factory_agent.py
    5	5	tests/test_factory_depth.py
    2	2	tests/test_land.py
    14	16	tests/test_modules.py
    5	2	tests/test_retro.py
    2	2	tests/test_skills.py

