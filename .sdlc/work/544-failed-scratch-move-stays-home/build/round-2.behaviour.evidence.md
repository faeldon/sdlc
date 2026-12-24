# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 877b453c-629a-4c37-a7f1-44198c9d0918
Task: review

### Call 1

Command:
    ls .sdlc/work/544-failed-scratch-move-stays-home .sdlc/work/544-failed-scratch-move-stays-home/reviews/* .sdlc/work/544-failed-scratch-move-stays-home/build; git log --oneline -6; echo $SDLC_CPUS
Exit: 0
Output:
    round-1.gate.md
    round-1.md
    round-2.directed.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/544-failed-scratch-move-stays-home/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    verified.md
    eef6f3ad File 2026-12-23-17
    8dade6a3 Close 540-fenced-prompts-arent-a-scaffold
    f714598b A written spec whose fenced example holds prompt lines reads as written
    de565e71 Close 538-train-print-reads-untracked-files
    1c829fc8 A train retries a refused change once a file in its uncommitted folder is fixed
    24055f1d Close 535-checkout-from-remote
    1

### Call 2

Command:
    git status --short; git diff main --stat; git diff main -- plugins/ scripts/ tests/
Exit: 0
Output:
     pyproject.toml                             |   2 +-
     scripts/board.py                           |  14 +--
     scripts/sdlc.py                            |  19 ++--
     scripts/trackers/github.py                 |  77 +++-------------
     tests/test_board.py                        |  22 +----
     tests/test_evidence_record.py              | 112 +++++++++++++++++++++++
     tests/test_factory_loop.py                 | 141 -----------------------------
     tests/test_modules.py                      |  10 +-
     tests/test_next_up.py                      |   3 +-
     tests/test_pull_review.py                  | 132 +--------------------------
     tests/test_sdlc.py                         |  75 ---------------
     tests/test_skills.py                       |  16 +---
     tests/test_supervisor.py                   |  81 +----------------
     uv.lock                                    |   4 +-
     26 files changed, 340 insertions(+), 775 deletions(-)
    diff --git a/plugins/factory/.claude-plugin/plugin.json b/plugins/factory/.claude-plugin/plugin.json
    index d7ca199b..b17e4849 100644
    --- a/plugins/factory/.claude-plugin/plugin.json
    ...
    </persisted-output>

### Call 3

Command:
    git diff HEAD --stat; git diff HEAD -- plugins/factory/scripts/evidence.py plugins/factory/README.md tests/test_modules.py
Exit: 0
Output:
    +    "cited_commands", "_cited",
         "_heredoc_end", "command_parts",
         "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
         "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
    @@ -2747,11 +2748,12 @@ def test_preview_cut_keeps_forty_lines(script: Path) -> None:
         assert cut == forty + "\n… 2 more lines, shown above"


    -def test_the_evidence_clone_mark_is_the_factorys() -> None:
    -    """305: the bare mark the evidence check reads a session's own checkout by is the one
    -    `_placeholders()` writes."""
    +def test_the_evidence_marks_are_the_factorys() -> None:
    +    """305, 544: the marks the evidence check reads a session's own checkout and a scratch
    +    directory by are the ones `_placeholders()` writes."""
         factory = _load("factory_clone_mark", FACTORY_PY)
         assert factory.evidence.BARE_CLONE == factory.run_records.CLONE_MARK
    +    assert factory.evidence.BARE_TMP == factory.run_records.TMP_MARK


     def test_the_bands_figures_are_autopilots(tmp_path) -> None:

### Call 4

Command:
    git diff HEAD -- tests/test_evidence_record.py; find <path-to-clone>/.claude/worktrees -path '*reviews/land-1/behaviour*' -path '*542*'; ls /tmp/replay542.py
Exit: 1
Output:
    +        [_call(f"{scratch} && {ABSENT}", None, why="it ran in the background")],
    +        [_call(f'{scratch} && false; echo "exit: $?"', 1, "exit: 1")],
    +        [_call("cd <tmp>/../x && false", 1)],
    +        [_call("cd <tmp>/$X && false", 1)],
    +        [_call("cd <tmp>/`pwd` && false", 1)],
    +        [_call("cd <tmp>/a\\b && false", 1)],
    +        [_call("cd <tmp>x/y && false", 1)],
    +        [_call(f"{scratch} && cd /opt/x && false", 1)],
    +        [_call("cd /opt/x", 0), _call(f"{scratch} && false", 1)],
    +        [_call(f"cd {main}/.claude/worktrees/002-other && false", 1)],
    +        [_call(f"cd {main} && false", 1)],
    +    ):
    +        found = _tree_runs(tmp_path, home, [*before, _call(PYTEST, 0)])
    +        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (before, found)
    +
    +
     REAL = "327-round-selector-runs-script"


    ls: /tmp/replay542.py: No such file or directory

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees; ls; ls */.sdlc/work/<542>*/reviews/land-1 */.sdlc/work/<542>*/build 2>/dev/null
Exit: 1
Output:
    536-pr-state-on-board-and-status
    543-release-removes-a-closed-proposals-branch
    544-failed-scratch-move-stays-home
    545-seed-notes-at-filing
    (eval):1: no matches found: */.sdlc/work/<542>*/reviews/land-1

### Call 6

Command:
    sed -n 920,1010p plugins/factory/scripts/evidence.py; sed -n 1455,1640p plugins/factory/scripts/evidence.py; grep -n "def _judged\b\|def _replied\|def _call\b" -A30 tests/test_evidence_record.py | head -90; grep -n "cited_commands\|_cited\b" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
    2036-    reask = ("s-2", "reask", [_call(READ, 1)])
    plugins/factory/scripts/evidence.py:5:cited as `$ <command>`, exactly as it ran it (`cited_commands()`). The agent never copies an exit
    plugins/factory/scripts/evidence.py:171:after it, up to the next `$ ` line, fence or `## ` heading (`_cited()`), are more of the command
    plugins/factory/scripts/evidence.py:868:def cited_commands(text: str) -> list[str] | None:
    plugins/factory/scripts/evidence.py:874:    session's calls tell, so `_judged()` reads those too (`_cited()`, 544 R1). None when the reply
    plugins/factory/scripts/evidence.py:876:    cited = _cited(text)
    plugins/factory/scripts/evidence.py:880:def _cited(text: str) -> list[tuple[str, str]] | None:
    plugins/factory/scripts/evidence.py:881:    """`cited_commands()`'s citations, each as `(command, longer)`, a pair once: `longer` is a
    plugins/factory/scripts/evidence.py:1364:    """Whether a reply citing `cited` (`_cited()`'s pairs), its record's `text` and its started
    plugins/factory/scripts/evidence.py:1402:def _ran_as_cited(calls: list[dict], text: str, own: str, name: str) -> bool:
    plugins/factory/scripts/evidence.py:1422:        if _ran_as_cited(calls, before, own, name):
    plugins/factory/scripts/evidence.py:1425:        if all(_ran_as_cited(calls, text, own, name) for _, text in parts):
    plugins/factory/scripts/evidence.py:1472:    cited = _cited(factory._placeholders(factory._own_folder(text, folder.name), root))
    plugins/factory/scripts/factory.py:9873:        cited = evidence.cited_commands(target.read_text(encoding="utf-8"))
    scripts/metrics.py:29:drift_ids=R<a>,R<b> untestable=<n> escalations=<n> escalations_cited=<n> restarts=<n>
    scripts/metrics.py:30:restarts_cited=<n>`, read back as `spec`, from the landed `spec.md` and
    scripts/metrics.py:2244:        fields["escalations_cited"] = len(cited)
    scripts/metrics.py:2246:        fields["restarts_cited"] = sum(1 for archive in restarts if archive in cited)
    scripts/retro.py:1334:    ("escalated", "escalations_cited"), ("restarted", "restarts_cited"),
    scripts/retro.py:1413:                1 for r in rows if failed(r, "untestable", "escalations_cited", "restarts_cited")

### Call 7

Command:
    grep -n "def citations_digest" -A14 plugins/factory/scripts/evidence.py; sed -n 1398,1450p plugins/factory/scripts/evidence.py; sed -n 9862,9885p plugins/factory/scripts/factory.py; grep -n "def _still_open" -A30 plugins/factory/scripts/evidence.py; grep -n "^HEREDOC_RE" -A3 plugins/factory/scripts/evidence.py
Exit: 0
Output:
    845-            if quote == "'":
    846-                quote = "" if ch == "'" else quote
    847-            elif ch == "\\":
    848-                i += 1
    849-            elif quote == "$":
    850-                quote = "" if ch == "'" else quote
    851-            elif quote == '"':
    852-                quote = "" if ch == '"' else quote
    853-            elif ch in "'\"":
    854-                quote = ch
    855-            elif line.startswith(ANSI_C_OPEN, i):
    856-                quote, i = "$", i + 1
    857-            elif line.startswith("<<<", i):
    858-                i += 2
    859-            elif m := HEREDOC_RE.match(line, i):
    860-                ends.append(m.group(3))
    823:HEREDOC_RE = re.compile(r"<<(-?)\s*(['\"]?)([A-Za-z_][\w.-]*)\2")
    824-# What opens an ANSI-C quote outside any other (481): inside it, as `_quoted_words()` reads it
    825-# (477), a `\\` escapes the character after it and a `'` alone closes it. `_split()` and
    826-# `_still_open()` keep it as their quote `$`.

### Call 8

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.py" <<'EOF'
    import importlib.util, sys, tempfile, pathlib
    sys.dont_write_bytecode = True
    tests = pathlib.Path(sys.argv[1])
    sys.path.insert(0, str(tests))
    spec = importlib.util.spec_from_file_location("t", tests / "test_evidence_record.py")
    t = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t)
    q = chr(36)
    here = 'S=/opt/e2e; mkdir "$S" && cat > "$S/e2e.py" <<\'EOF\'\nimport sys\n\nprint(sys.argv)\nEOF'
    run = 'uv run --no-project python -B "$S/e2e.py" "$S"'
    whole = here + "\n" + run
    def judge(name, evidence, calls, role="behaviour"):
        d = pathlib.Path(tempfile.mkdtemp())
        got = t._judged(d, "reviews/round-1/behaviour.md", "VERDICT: PASS\n\n## Evidence\n\n" + evidence, calls, role=role)
        print(name, "->", len(got), [g.split("`: ")[-1][:90] for g in got])
    fence = "```\n%s ls\n%s %s\n```\n\n## Notes\n\nx\n" % (q, q, whole)
    judge("542 shape, ran whole", fence, [t._call("ls", 0), t._call(whole, 0)])
    judge("542 shape, ran whole, exit 1, builder", fence, [t._call("ls", 0), t._call(whole, 1)], "builder")
    judge("never ran", fence, [t._call("ls", 0)])
    judge("trailing line differs", fence, [t._call("ls", 0), t._call(here + "\n" + run + " --x", 0)])
    judge("heredoc only ran, output pasted", "%s %s\n[ok]\n" % (q, here), [t._call(here, 0)])
    judge("blank line before the run line", "%s %s\n\n%s\n" % (q, here, run), [t._call(here + "\n\n" + run, 0)])
    judge("indented fence", "- x\n\n  ```\n  %s %s\n  ```\n" % (q, whole.replace("\n", "\n  ")), [t._call(whole, 0)])
    EOF
    uv run --group dev python "$S/e2e.py" "$PWD/tests"
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 303.3s, so the command didn't run

### Call 9

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.py" <<'EOF'
    import importlib.util, sys, tempfile, pathlib
    sys.dont_write_bytecode = True
    tests = pathlib.Path(sys.argv[1])
    sys.path.insert(0, str(tests))
    spec = importlib.util.spec_from_file_location("t", tests / "test_evidence_record.py")
    t = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t)
    q = chr(36)
    here = 'S=/opt/e2e; mkdir "$S" && cat > "$S/e2e.py" <<\'EOF\'\nimport sys\n\nprint(sys.argv)\nEOF'
    run = 'uv run --no-project python -B "$S/e2e.py" "$S"'
    whole = here + "\n" + run
    def judge(name, evidence, calls, role="behaviour"):
        d = pathlib.Path(tempfile.mkdtemp())
        got = t._judged(d, "reviews/round-1/behaviour.md", "VERDICT: PASS\n\n## Evidence\n\n" + evidence, calls, role=role)
        print(name, "->", len(got), [g.split("`: ")[-1][:90] for g in got])
    fence = "```\n%s ls\n%s %s\n```\n\n## Notes\n\nx\n" % (q, q, whole)
    judge("542 shape, ran whole", fence, [t._call("ls", 0), t._call(whole, 0)])
    judge("542 shape, ran whole, exit 1, builder", fence, [t._call("ls", 0), t._call(whole, 1)], "builder")
    judge("never ran", fence, [t._call("ls", 0)])
    judge("trailing line differs", fence, [t._call("ls", 0), t._call(here + "\n" + run + " --x", 0)])
    judge("heredoc only ran, output pasted", "%s %s\n[ok]\n" % (q, here), [t._call(here, 0)])
    judge("blank line before the run line", "%s %s\n\n%s\n" % (q, here, run), [t._call(here + "\n\n" + run, 0)])
    judge("indented fence", "- x\n\n  ```\n  %s %s\n  ```\n" % (q, whole.replace("\n", "\n  ")), [t._call(whole, 0)])
    EOF
    uv run --group dev python "$S/e2e.py" "$PWD/tests"
Exit: 0
Output:
    <tmp>/tmp.SExNHd0SzJ
    542 shape, ran whole -> 0 []
    542 shape, ran whole, exit 1, builder -> 1 ['its last run exited 1']
    never ran -> 1 ['the session never ran it']
    trailing line differs -> 1 ['the session never ran it; it ran `S=/opt/e2e; mkdir "$S" && cat > "$S/e2e.py" <<\'EOF\' impo']
    heredoc only ran, output pasted -> 0 []
    blank line before the run line -> 0 []
    indented fence -> 0 []

### Call 10

Command:
    uv run --group dev pytest -q -n 1 tests/test_evidence_record.py::test_a_citation_going_on_after_its_heredoc_names_its_call tests/test_evidence_record.py::test_output_pasted_under_a_heredoc_citation_breaks_nothing tests/test_evidence_record.py::test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing tests/test_evidence_record.py::test_a_scratch_move_that_may_have_carried_still_leaves tests/test_modules.py::test_the_evidence_marks_are_the_factorys
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 6.83s

### Call 11

Command:
    uv run --group dev python <tmp>/tmp.SExNHd0SzJ/e2e.py "$PWD/tests"
Exit: 0
Output:
    542 shape, ran whole -> 0 []
    542 shape, ran whole, exit 1, builder -> 1 ['its last run exited 1']
    never ran -> 1 ['the session never ran it']
    trailing line differs -> 1 ['the session never ran it; it ran `S=/opt/e2e; mkdir "$S" && cat > "$S/e2e.py" <<\'EOF\' impo']
    heredoc only ran, output pasted -> 0 []
    blank line before the run line -> 0 []
    indented fence -> 0 []

