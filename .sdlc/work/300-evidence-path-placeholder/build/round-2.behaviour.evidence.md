# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 56405894-d9a8-4039-b684-c92cb9b66423
Task: review

### Call 1

Command:
    ls .sdlc/work/300-evidence-path-placeholder .sdlc/work/300-evidence-path-placeholder/build .sdlc/work/300-evidence-path-placeholder/reviews/*; git log --oneline -5; git status --short
Exit: 0
Output:
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/300-evidence-path-placeholder/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    verified.md
    f6d204ea Close 296-factory-test-gaps
    58a7c07d Close five gaps the factory's test reviewers left in its tests
    60e1d2cc Close 295-docs-and-style-paydown
    0e72a109 Pay down the docs and style nits, and tell the supervisor to run the gate in the background
    816bcd7a Retire 2026-12-07-24
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/300-evidence-path-placeholder/

### Call 2

Command:
    cat .sdlc/work/300-evidence-path-placeholder/intent.md .sdlc/work/300-evidence-path-placeholder/plan.md .sdlc/work/300-evidence-path-placeholder/decisions.md; cat .sdlc/work/300-evidence-path-placeholder/build/round-2.gate.md .sdlc/work/300-evidence-path-placeholder/build/round-2.md .sdlc/work/300-evidence-path-placeholder/reviews/round-1/behaviour.md; git diff
Exit: 0
Output:
    ran it", and each cost a paid mend (2026-12-07-14). The session record itself is written through
    `_placeholders()`, which turns a worktree root into `<path-to-clone>` rather than into the worktree
    path the reviewer cited, so the two sides never meet.

    A smaller gap from 263 sits in the same judgement (2026-12-04-56): under `set -o pipefail` a red
    pipeline is read as each stage's red, which is right for a plain citation but wrong for a negated
    `! X` citation whose pipeline failed in a later stage.

    ## Outcome

    - A cited command that differs from the one the session ran only where the citation writes
      `<path-to-clone>` for the main checkout's own path, or for a path under it (a worktree included),
      matches it, and is judged on that run.
    - A `<path-to-clone>` that stands for any other path still doesn't match, so a citation can't
      borrow another command's run.
    - The behaviour reviewer's brief tells it to cite as it ran, with the placeholder allowed, in the
      one form the check reads.
    - A negated `! X` citation whose pipeline failed only in a stage after `X` is not read as `X`'s red;
    ...
    </persisted-output>

### Call 3

Command:
    ls .sdlc/work/300-evidence-path-placeholder/runs; cat plugins/factory/scripts/evidence.py
Exit: 0
Output:
    or output, and the reply's own `exit:` lines and copied output are never read (244).

    The record. After each run, `agent` reads every Bash call the session ran itself from its own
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
    record's latest run of that exact command, runs of whitespace aside, an echoed exit
    (`; echo "exit: $?"`) dropped and a credential redacted as the record redacts it: one never run,
    ...
    </persisted-output>

### Call 4

Command:
    grep -n -A30 "^def _placeholders" plugins/factory/scripts/factory.py; grep -n "evidence_problems(\|write_evidence_record(\|_record_evidence(\|_placeholders(" plugins/factory/scripts/*.py; grep -n -A30 "^def _parted\|^def _change\|^def _call" tests/test_evidence_record.py | head -80
Exit: 0
Output:
    715-        _call("ruff check a.py && ruff format --check a.py && git status --short", 1),
    716-        _call("cat gate.md | head -12; ls build", 0),
    717-        _call("uv run pytest -q t.py | tail -3", None, why="it ran in the background"),
    718-    ]
    719-    for cited in ('grep -n "own\\|code" autopilot.py', "head -30", "ruff format --check a.py",
    720-                  "git status --short", "cat gate.md", "ls build"):  # fmt: skip
    721-        assert _parted(tmp_path, cited, calls, "behaviour") == [], cited
    722-    assert _parted(tmp_path, "cat other.md", calls, "behaviour") == [
    723-        "reviews/round-1/behaviour.md: `cat other.md`: the session never ran it; it ran "
    724-        "`cat gate.md | head -12; ls build`; " + factory.evidence.READ_NOT_RUN
    725-    ]
    726-    assert _parted(tmp_path, "uv run pytest -q t.py", calls, "behaviour") == [
    727-        "reviews/round-1/behaviour.md: `uv run pytest -q t.py`: its last run has no exit (it ran "
    728-        "in the background)"
    729-    ]
    730-    assert _parted(tmp_path, "code", calls, "behaviour")[0].endswith("the session never ran it"), (
    731-        "a quoted `|` splits nothing"
    732-    )
    733-
    734-

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_placeholder_citation_matches_its_checkouts_run tests/test_evidence_record.py::test_a_worktree_citation_borrows_no_other_checkouts_run tests/test_evidence_record.py::test_a_negated_pipefail_red_tells_only_the_last_stage tests/test_evidence_record.py::test_the_behaviour_brief_names_the_placeholder_form tests/test_modules.py::test_the_evidence_docstring_holds_the_rules
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed in 13.33s

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python - <<'EOF'
    import subprocess, sys, tempfile
    from pathlib import Path
    sys.path.insert(0, "tests")
    import test_evidence_record as t
    ev = t.factory.evidence

    with tempfile.TemporaryDirectory() as d:
        main = t._change(Path(d))
        tree = main / ".claude" / "worktrees" / t.NAME
        other = main / ".claude" / "worktrees" / "999-other"
        for path, branch in ((tree, "a"), (other, "b")):
            subprocess.run(["git", "-C", str(main), "worktree", "add", "-q", "-b", branch, str(path)], check=True)
        folder = tree / ".sdlc" / "work" / t.NAME
        (folder / "build").mkdir(parents=True, exist_ok=True)
        reply = folder / "build" / "round-1.md"
        def show(label, cited, calls, role="builder"):
            reply.write_text(f"Done.\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
            ev.evidence_record(folder, reply).unlink(missing_ok=True)
            ev.write_evidence_record(tree, folder, reply, "s", "build", calls)
            print(label, "->", ev.evidence_problems(tree, folder, reply, role))
        c = t._call
        run = "uv run --quiet --script {}/scripts/sdlc.py config"
        mine = f"<path-to-clone>/.claude/worktrees/{t.NAME}"
        show("1 bare placeholder, ran in worktree", run.format("<path-to-clone>"), [c(run.format(tree), 0)])
        show("2 raw worktree path cited", run.format(tree), [c(run.format(tree), 0)])
        show("3 bare placeholder, ran in /opt", run.format("<path-to-clone>"), [c(run.format("/opt/x"), 0)])
        show("4 bare placeholder, ran in other worktree", run.format("<path-to-clone>"), [c(run.format(other), 0)])
        show("5 my worktree red, main green, cite mine", run.format(mine), [c(run.format(tree), 1), c(run.format(main), 0)])
        show("6 cd mine red, cd main green, cite mine", f"cd {mine} && ./check.sh", [c(f"cd {tree} && ./check.sh", 1), c(f"cd {main} && ./check.sh", 0)])
        show("7 cite mine, only main ran", run.format(mine), [c(run.format(main), 0)])
        show("8 cite mine, only other ran", run.format(mine), [c(run.format(other), 0)])
        show("9 part: cite mine, mine red in chain, main green", run.format(mine), [c("true && " + run.format(tree), 1), c("true && " + run.format(main), 0)])
        show("10 negated, cite mine, mine exit 0, main exit 1", "! " + run.format(mine), [c(run.format(tree), 0), c(run.format(main), 1)])
        show("11 negated pipefail, later stage red", "! grep x f", [c("set -o pipefail; grep x f | head -3", 1)])
        show("12 plain pipefail red", "grep x f", [c("set -o pipefail; grep x f | head -3", 1)])
    EOF
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 bare placeholder, ran in worktree -> []
    2 raw worktree path cited -> []
    3 bare placeholder, ran in /opt -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script /opt/x/scripts/sdlc.py config`']
    4 bare placeholder, ran in other worktree -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <tmp>/tmpm_4ayx3m/repo/.claude/worktrees/999-other/
    5 my worktree red, main green, cite mine -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <tmp>/tmpm_4ayx3
    6 cd mine red, cd main green, cite mine -> ['build/round-1.md: `cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && ./check.sh`: the session never ran it; it ran `cd <tmp>/tmpm_4ayx3m/repo && ./check.sh`, `cd <path-to-clone> && ./chec
    7 cite mine, only main ran -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <tmp>/tmpm_4ayx3m/repo/scripts
    8 cite mine, only other ran -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <tmp>/tmpm_4ayx3m/repo/.claud
    9 part: cite mine, mine red in chain, main green -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: the session never ran it']
    10 negated, cite mine, mine exit 0, main exit 1 -> ['build/round-1.md: `! uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <tmp>/t
    11 negated pipefail, later stage red -> ["build/round-1.md: `! grep x f`: it ran only as part of `set -o pipefail; grep x f | head -3`, whose exit doesn't tell for it: run it on its own"]
    12 plain pipefail red -> ['build/round-1.md: `grep x f`: its last run exited 1']

### Call 7

Command:
    grep -n -B3 -A25 "^def _all_checkouts\|^def _own_folder" plugins/factory/scripts/factory.py; sed -n 660,700p plugins/factory/scripts/evidence.py; grep -n -B8 -A6 "_placeholders(_own_folder\|_record_evidence(root" plugins/factory/scripts/factory.py; grep -n -A25 "^def _change(" tests/test_evidence_record.py
Exit: 0
Output:
    6910-    text = reply if reply.endswith("\n") else reply + "\n"
    6911-    if judged:
    6912-        text = f"Judged: {judged}\n\n{text}"
    6913-    before = target.read_text(encoding="utf-8") if append else None
    --
    6921-    # so the session is never sent them again (273 R3); words written mid-session wait.
    6922-    sent = state.get("directing") or []
    6923-    m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
    6924-    if m and record_directed(root, folder, int(m.group(1)), sent):
    6925-        out["directed"] = sent
    6926-    # What the session ran, from its own stream, beside the reply that owes evidence for it: a
    6927-    # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
    6928-    if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
    6929:        out["evidence"] = evidence._record_evidence(root, folder, target, session, task, calls)
    6930-    if mending:
    6931-        landed = task in LAND_TASKS
    6932-        rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
    6933-        kind = f" {REASK}" if task in (REASK, "land-reask") else ""
    6934-        with (folder / MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
    6935-            f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")

### Call 8

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python - <<'EOF'
    import subprocess, sys, tempfile
    from pathlib import Path
    sys.path.insert(0, "tests")
    import test_evidence_record as t
    ev = t.factory.evidence

    with tempfile.TemporaryDirectory() as d:
        main = t._change(Path(d).resolve())
        tree = main / ".claude" / "worktrees" / t.NAME
        other = main / ".claude" / "worktrees" / "999-other"
        for path, branch in ((tree, "a"), (other, "b")):
            subprocess.run(["git", "-C", str(main), "worktree", "add", "-q", "-b", branch, str(path)], check=True)
        folder = tree / ".sdlc" / "work" / t.NAME
        (folder / "build").mkdir(parents=True, exist_ok=True)
        reply = folder / "build" / "round-1.md"
        def show(label, cited, calls, role="builder"):
            reply.write_text(f"Done.\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
            ev.evidence_record(folder, reply).unlink(missing_ok=True)
            ev.write_evidence_record(tree, folder, reply, "s", "build", calls)
            print(label, "->", ev.evidence_problems(tree, folder, reply, role))
        c = t._call
        run = "uv run --quiet --script {}/scripts/sdlc.py config"
        mine = f"<path-to-clone>/.claude/worktrees/{t.NAME}"
        show("1 bare placeholder, ran in worktree", run.format("<path-to-clone>"), [c(run.format(tree), 0)])
        show("2 raw worktree path cited", run.format(tree), [c(run.format(tree), 0)])
        show("3 bare placeholder, ran in /opt", run.format("<path-to-clone>"), [c(run.format("/opt/x"), 0)])
        show("4 bare placeholder, ran in other worktree", run.format("<path-to-clone>"), [c(run.format(other), 0)])
        show("5 mine red, main green, cite mine", run.format(mine), [c(run.format(tree), 1), c(run.format(main), 0)])
        show("6 cd mine red, cd main green, cite mine", f"cd {mine} && ./check.sh", [c(f"cd {tree} && ./check.sh", 1), c(f"cd {main} && ./check.sh", 0)])
        show("7 cite mine, only main ran", run.format(mine), [c(run.format(main), 0)])
        show("8 cite mine, only other ran", run.format(mine), [c(run.format(other), 0)])
        show("9 part: mine red in chain, main green, cite mine", run.format(mine), [c("true && " + run.format(tree), 1), c("true && " + run.format(main), 0)])
        show("10 negated: mine exit 0, main exit 1, cite mine", "! " + run.format(mine), [c(run.format(tree), 0), c(run.format(main), 1)])
        show("11 negated pipefail, later stage red", "! grep x f", [c("set -o pipefail; grep x f | head -3", 1)])
        show("12 plain pipefail red", "grep x f", [c("set -o pipefail; grep x f | head -3", 1)])
    EOF
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 bare placeholder, ran in worktree -> []
    2 raw worktree path cited -> []
    3 bare placeholder, ran in /opt -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script /opt/x/scripts/sdlc.py config`']
    4 bare placeholder, ran in other worktree -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <path-to-clone>/.claude/worktrees/999-other/scripts
    5 mine red, main green, cite mine -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: its last run exited 1']
    6 cd mine red, cd main green, cite mine -> ['build/round-1.md: `cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && ./check.sh`: its last run exited 1']
    7 cite mine, only main ran -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <path-to-clone>/scripts/sdlc.p
    8 cite mine, only other ran -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <path-to-clone>/.claude/workt
    9 part: mine red in chain, main green, cite mine -> ["build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: it ran only as part of `true && uv run --quiet --script <path-to-c
    10 negated: mine exit 0, main exit 1, cite mine -> ['build/round-1.md: `! uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: its last run exited 0, where `!` expects a non-zero exit']
    11 negated pipefail, later stage red -> ["build/round-1.md: `! grep x f`: it ran only as part of `set -o pipefail; grep x f | head -3`, whose exit doesn't tell for it: run it on its own"]
    12 plain pipefail red -> ['build/round-1.md: `grep x f`: its last run exited 1']

## Run 2

Session: b69ac6b3-4417-4bad-acfe-198467b87e3f
Task: mend

### Call 1

Command:
    ls -R .sdlc/work/300-evidence-path-placeholder; git status --short; git log --oneline -5
Exit: 0
Output:
    .sdlc/work/300-evidence-path-placeholder/runs:
    arbiter.sessions
    builder.sessions
    costs.jsonl
    held.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    stopped.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/300-evidence-path-placeholder/
    f6d204ea Close 296-factory-test-gaps
    58a7c07d Close five gaps the factory's test reviewers left in its tests
    60e1d2cc Close 295-docs-and-style-paydown
    0e72a109 Pay down the docs and style nits, and tell the supervisor to run the gate in the background
    816bcd7a Retire 2026-12-07-24

### Call 2

Command:
    git diff -- plugins tests
Exit: 0
Output:
    --- a/tests/test_modules.py
    +++ b/tests/test_modules.py
    @@ -164,7 +164,8 @@ EVIDENCE_NAMES = {
         "_redacted", "redacted_calls", "_record_evidence", "_note_unrecorded", "unrecorded",
         "evidence_record", "_indented", "evidence_run_text", "read_evidence_record",
         "write_evidence_record",
    -    "_command_key", "HEREDOC_RE", "_still_open", "cited_commands", "command_parts",
    +    "_command_key", "BARE_CLONE_RE", "_cloned", "HEREDOC_RE", "_still_open", "cited_commands",
    +    "command_parts",
         "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
         "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
         "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN", "CITED_RED_RUN",
    @@ -397,7 +398,7 @@ def test_the_evidence_docstring_holds_the_rules() -> None:
         written, and who runs the change."""
         doc = " ".join((ast.get_docstring(_tree(EVIDENCE_PY)) or "").split())
         rules = ("## Evidence", "$ <command>", "<redacted>", "pipefail", "`! `", "runs/unrecorded",
    -             "RUNS_THE_CHANGE")  # fmt: skip
    +             "RUNS_THE_CHANGE", "<path-to-clone>")  # fmt: skip
         missing = [rule for rule in rules if rule not in doc]
         assert not missing, f"evidence.py's docstring lacks {missing}"

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_placeholder_citation_matches_its_checkouts_run tests/test_evidence_record.py::test_a_worktree_citation_borrows_no_other_checkouts_run tests/test_evidence_record.py::test_a_negated_pipefail_red_tells_only_the_last_stage tests/test_evidence_record.py::test_the_behaviour_brief_names_the_placeholder_form tests/test_modules.py::test_the_evidence_docstring_holds_the_rules
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed in 0.87s

### Call 4

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python - <<'EOF'
    import subprocess, sys, tempfile
    from pathlib import Path
    sys.path.insert(0, "tests")
    import test_evidence_record as t
    ev = t.factory.evidence

    with tempfile.TemporaryDirectory() as d:
        main = t._change(Path(d).resolve())
        tree = main / ".claude" / "worktrees" / t.NAME
        other = main / ".claude" / "worktrees" / "999-other"
        for path, branch in ((tree, "a"), (other, "b")):
            subprocess.run(["git", "-C", str(main), "worktree", "add", "-q", "-b", branch, str(path)], check=True)
        folder = tree / ".sdlc" / "work" / t.NAME
        (folder / "build").mkdir(parents=True, exist_ok=True)
        reply = folder / "build" / "round-1.md"
        def show(label, cited, calls, role="builder"):
            reply.write_text(f"Done.\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
            ev.evidence_record(folder, reply).unlink(missing_ok=True)
            ev.write_evidence_record(tree, folder, reply, "s", "build", calls)
            print(label, "->", ev.evidence_problems(tree, folder, reply, role))
        c = t._call
        run = "uv run --quiet --script {}/scripts/sdlc.py config"
        mine = f"<path-to-clone>/.claude/worktrees/{t.NAME}"
        show("1 bare placeholder, ran in worktree", run.format("<path-to-clone>"), [c(run.format(tree), 0)])
        show("2 raw worktree path cited", run.format(tree), [c(run.format(tree), 0)])
        show("3 bare placeholder, ran in /opt", run.format("<path-to-clone>"), [c(run.format("/opt/x"), 0)])
        show("4 bare placeholder, ran in other worktree", run.format("<path-to-clone>"), [c(run.format(other), 0)])
        show("5 mine red, main green, cite mine", run.format(mine), [c(run.format(tree), 1), c(run.format(main), 0)])
        show("6 cd mine red, cd main green, cite mine", f"cd {mine} && ./check.sh", [c(f"cd {tree} && ./check.sh", 1), c(f"cd {main} && ./check.sh", 0)])
        show("7 cite mine, only main ran", run.format(mine), [c(run.format(main), 0)])
        show("8 cite mine, only other ran", run.format(mine), [c(run.format(other), 0)])
        show("9 part: mine red in chain, main green, cite mine", run.format(mine), [c("true && " + run.format(tree), 1), c("true && " + run.format(main), 0)])
        show("10 negated: mine exit 0, main exit 1, cite mine", "! " + run.format(mine), [c(run.format(tree), 0), c(run.format(main), 1)])
        show("11 negated pipefail, later stage red", "! grep x f", [c("set -o pipefail; grep x f | head -3", 1)])
        show("12 plain pipefail red", "grep x f", [c("set -o pipefail; grep x f | head -3", 1)])
    EOF
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 bare placeholder, ran in worktree -> []
    2 raw worktree path cited -> []
    3 bare placeholder, ran in /opt -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script /opt/x/scripts/sdlc.py config`']
    4 bare placeholder, ran in other worktree -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <path-to-clone>/.claude/worktrees/999-other/scripts
    5 mine red, main green, cite mine -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: its last run exited 1']
    6 cd mine red, cd main green, cite mine -> ['build/round-1.md: `cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && ./check.sh`: its last run exited 1']
    7 cite mine, only main ran -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <path-to-clone>/scripts/sdlc.p
    8 cite mine, only other ran -> ['build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <path-to-clone>/.claude/workt
    9 part: mine red in chain, main green, cite mine -> ["build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: it ran only as part of `true && uv run --quiet --script <path-to-c
    10 negated: mine exit 0, main exit 1, cite mine -> ['build/round-1.md: `! uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: its last run exited 0, where `!` expects a non-zero exit']
    11 negated pipefail, later stage red -> ["build/round-1.md: `! grep x f`: it ran only as part of `set -o pipefail; grep x f | head -3`, whose exit doesn't tell for it: run it on its own"]
    12 plain pipefail red -> ['build/round-1.md: `grep x f`: its last run exited 1']

### Call 5

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python - <<'EOF'
    import subprocess, sys, tempfile
    from pathlib import Path
    sys.path.insert(0, "tests")
    import test_evidence_record as t

    with tempfile.TemporaryDirectory() as d:
        real = Path(d).resolve() / "real"
        real.mkdir()
        link = Path(d).resolve() / "link"
        link.symlink_to(real)
        main = t._change(link)
        tree = main / ".claude" / "worktrees" / t.NAME
        subprocess.run(["git", "-C", str(main), "worktree", "add", "-q", "-b", "a", str(tree)], check=True)
        for label, path in (("main by link", main), ("main resolved", main.resolve())):
            shown = t.factory._placeholders(f"ls {path}/x", tree)
            print(label, "->", shown.replace(str(Path(d).resolve()), "SCRATCH"))
    EOF
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    main by link -> ls <tmp>/tmprhsd4zfj/link/repo/x
    main resolved -> ls <path-to-clone>/x

### Call 6

Command:
    grep -n "def _placeholders" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4298:def _placeholders(text: str, root: Path) -> str:

