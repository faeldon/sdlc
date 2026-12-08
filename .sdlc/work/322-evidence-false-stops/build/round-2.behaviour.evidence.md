# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f3a7aa83-eeb7-4d0d-89e6-34d5b187a6de
Task: review

### Call 1

Command:
    ls .sdlc/work/322-evidence-false-stops .sdlc/work/322-evidence-false-stops/build .sdlc/work/322-evidence-false-stops/reviews/*; git status --short; git log --oneline | head -5
Exit: 0
Output:
    behaviour.md
    code.md
    docs.md
    test.md
    verified.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_modules.py
    ?? .sdlc/work/322-evidence-false-stops/
    23e893be File 2026-12-08-19
    93faea67 File 2026-12-08-18
    431b017c Close 312-split-sdlc-py
    36c48af1 sdlc.py's self-contained jobs move into modules of their own
    9397daea Close 318-evidence-park-leftovers

### Call 2

Command:
    git diff plugins/factory/scripts/evidence.py; cat .sdlc/work/322-evidence-false-stops/intent.md; ls .sdlc/work/322-evidence-false-stops/runs
Exit: 0
Output:
    - ~~Can `session_calls()` tell a classifier's no-verdict, or another refusal from before the
      command ran, from a run that started and never returned, from what the `stream-json` stream
      holds? Or does the check have to match the refusal's words?~~ Resolved: it matches the
      refusal's words, which the record already holds (spec R1).
    - ~~Does the stream record the working directory each call ran in?~~ Resolved: no; each
      `## Run` starts at home and the harness's `Shell cwd was reset to` line brings a session back
      (spec R6).
    - ~~Should a cited command whose only runs were refused before they started be a stop at all?~~
      Resolved: still a stop that spends the mend, worded to rerun it alone (spec R3).
    arbiter.sessions
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md

### Call 3

Command:
    ls ../ ; find <path-to-clone>/.claude/worktrees -name 'round-3.behaviour*' -path '*313*'; ls "$TMPDIR/beh322"; git log --all --format='%h %s' | grep -i 313 | head; grep -n "^def \|^class " tests/test_evidence_record.py | head -90
Exit: 0
Output:
    1034:def test_a_placeholder_citation_matches_its_checkouts_run(tmp_path) -> None:
    1066:def test_a_worktree_citation_borrows_no_other_checkouts_run(tmp_path) -> None:
    1097:def test_a_cd_into_the_session_s_own_checkout_is_satisfied(tmp_path) -> None:
    1115:def _in_tree(tmp_path, cited: str, calls: list[dict]) -> list[str]:
    1134:def test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied(tmp_path) -> None:
    1154:def test_a_cd_elsewhere_still_has_to_have_run(tmp_path) -> None:
    1178:def test_a_negated_pipefail_red_tells_only_the_last_stage(tmp_path) -> None:
    1203:def test_a_cited_file_read_never_run_says_so(tmp_path) -> None:
    1224:def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
    1242:def test_the_behaviour_brief_names_the_placeholder_form() -> None:
    1254:def test_the_mend_markers_are_the_evidence_wordings() -> None:
    1278:def test_a_refusal_is_only_the_harness_s_words() -> None:
    1293:def _streamed(tmp_path, reply: str, *streams: str, role: str = "builder") -> tuple[list, Path]:
    1313:def test_a_refused_run_is_no_run_for_judging(tmp_path) -> None:
    1328:def test_a_citation_only_refused_says_to_rerun_it_alone(tmp_path) -> None:
    1359:def test_a_run_that_started_with_no_exit_still_counts(tmp_path) -> None:
    1368:def test_judging_never_rewrites_a_record(tmp_path) -> None:
    1385:def _tree_runs(tmp_path, cited: str, *runs: list[dict]) -> list[str]:
    1400:def test_a_cd_home_after_a_trip_elsewhere(tmp_path) -> None:
    1446:def test_the_evidence_prompts_ask_for_a_response_of_its_own() -> None:

### Call 4

Command:
    cat "$TMPDIR/beh322/judge313.py"; echo "$TMPDIR"; cd <path-to-clone>/.claude/worktrees/322-evidence-false-stops; sed -n 570,605p tests/test_evidence_record.py; sed -n 55,82p tests/test_evidence_record.py
Exit: 0
Output:
        for i, (command, content, is_error) in enumerate(calls):
            use = {
                "type": "tool_use",
                "id": f"toolu_{i}",
                "name": "Bash",
                "input": {"command": command},
            }
            lines.append({"type": "assistant", "parent_tool_use_id": None,
                          "message": {"role": "assistant", "content": [use]}})  # fmt: skip
            if content is not None:
                result = {"tool_use_id": f"toolu_{i}", "type": "tool_result", "content": content,
                          "is_error": is_error}  # fmt: skip
                lines.append({"type": "user", "parent_tool_use_id": None,
                              "message": {"role": "user", "content": [result]}})  # fmt: skip
        lines.append({"type": "result", "subtype": "success", "is_error": False, "result": "Done."})
        return "".join(json.dumps(line) + "\n" for line in lines)


    @pytest.mark.portable
    def test_session_calls_reads_a_real_stream() -> None:

### Call 5

Command:
    uv run --quiet --with python-frontmatter --with pyyaml python "$TMPDIR/beh322/judge313.py" <path-to-clone>/.claude/worktrees/322-evidence-false-stops
Exit: 0
Output:
    own: <path-to-clone>/.claude/worktrees/313-host-skill-cases
    3 0 HOME       ls -R .sdlc/work/313-host-skill-cases; git status --short; git log --oneline -5; ls -d /tmp/behaviour313*
    3 0 away reset cd /tmp/behaviour313r3m.8mPY0G && ls -a . host; for f in *.sh *.py; do echo "=== $f"; cat "$f"; done
    3 0 HOME       d=$(mktemp -d /tmp/behaviour313r3e.XXXXXX) && cp /tmp/behaviour313r3m.8mPY0G/setup.sh "$d/setup.sh" && echo "$d"
    3 0 HOME       uv run --group dev pytest -q -n 4 tests/test_host_cases.py tests/test_land.py -k "half_set or inconclusive or unread or cases or note"
    3 0 HOME       uv run --quiet --script scripts/sdlc.py cases 313
    3 0 HOME       uv run --quiet --script scripts/sdlc.py config
    3 0 HOME       grep -n -i "inconclusive" docs/REFERENCE.md
    3 0 HOME       sh /tmp/behaviour313r3e.cf2C73/setup.sh /tmp/behaviour313r3e.cf2C73
    3 1 away       cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.
    3 1 away       cp /tmp/behaviour313r3e.cf2C73/run-own.sh /tmp/behaviour313r3e.cf2C73/run.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-t
    3 0 away reset cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.
    3 0 away reset cp /tmp/behaviour313r3e.cf2C73/scope-bad.sh /tmp/behaviour313r3e.cf2C73/scope.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <pa
    PROBLEMS: []
    record unchanged: True

### Call 6

Command:
    mkdir -p "$TMPDIR/beh322" && cat > "$TMPDIR/beh322/refused.py" <<'EOF'
    """Stream -> record -> judge, in a scratch git repo of its own."""
    import importlib.util, json, subprocess, sys, tempfile
    from pathlib import Path
    sys.dont_write_bytecode = True
    code = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("factory", code / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    ev = f.evidence
    NV = ("The server-side auto mode classifier gave no verdict for Bash: another call in this response "
          "was changed after auto mode reviewed it, or could not be confirmed unchanged")
    T = "uv run pytest -q tests/test_drafts.py"

    def stream(*calls):
        lines = [{"type": "system", "subtype": "init", "session_id": "s"}]
        for i, (command, content, err) in enumerate(calls):
            lines.append({"type": "assistant", "parent_tool_use_id": None, "message": {"role": "assistant",
                "content": [{"type": "tool_use", "id": f"t{i}", "name": "Bash", "input": {"command": command}}]}})
            lines.append({"type": "user", "parent_tool_use_id": None, "message": {"role": "user",
                "content": [{"type": "tool_result", "tool_use_id": f"t{i}", "content": content, "is_error": err}]}})
        lines.append({"type": "result", "subtype": "success", "is_error": False, "result": "Done."})
        return "".join(json.dumps(x) + "\n" for x in lines)

    def judge(label, cited, *streams):
        root = Path(tempfile.mkdtemp(dir=Path(__file__).parent)) / "repo"
        folder = root / ".sdlc/work/001-reopen-drafts"
        (folder / "build").mkdir(parents=True)
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        reply = folder / "build/round-1.md"
        reply.write_text("Built.\n\n## Evidence\n\n" + "".join(f"$ {c}\n" for c in cited), encoding="utf-8")
        for k, s in enumerate(streams, 1):
            ev.write_evidence_record(root, folder, reply, f"s-{k}", "build", ev.session_calls(s))
        found = ev.evidence_problems(root, folder, reply, "builder")
        print(label, "->", found, "| causes:", f.mend_causes("builder", found) if found else [])

    judge("green then refused twice", [T], stream((T, "58 passed", False), (T, NV, True)), stream((T, NV, True)))
    judge("only refused", [T], stream((T, NV, True)), stream((T, NV, True)))
    judge("only refused, line printed by another call", [T, "./check.sh"],
          stream(("tail -3 build/round-0.md", f"## Evidence\n\n$ {T}", False), ("./check.sh", "ok", False), (T, NV, True)))
    judge("only refused, cd home", [f"cd <path-to-clone> && {T}"], stream((T, NV, True)))
    judge("never ran", [T], stream(("ls", "a", False)))
    judge("ran only elsewhere", [f"cd <path-to-clone> && {T}"], stream(("cd /opt/scratch/host && ls", "a", False), (T, "ok", False)))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    uv run --quiet --with python-frontmatter --with pyyaml python "$TMPDIR/beh322/refused.py" <path-to-clone>/.claude/worktrees/322-evidence-false-stops
Exit: 0
Output:
    green then refused twice -> [] | causes: []
    only refused -> ['build/round-1.md: `uv run pytest -q tests/test_drafts.py`: the harness refused every run of it before it started (The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed aft
    only refused, line printed by another call -> ['build/round-1.md: `uv run pytest -q tests/test_drafts.py`: the harness refused every run of it before it started (The server-side auto mode classifier gave no verdict for Bash: another call in
    only refused, cd home -> ['build/round-1.md: `cd <path-to-clone> && uv run pytest -q tests/test_drafts.py`: the harness refused every run of it before it started (The server-side auto mode classifier gave no verdict for Bash: another call i
    never ran -> ['build/round-1.md: `uv run pytest -q tests/test_drafts.py`: the session never ran it'] | causes: ['never-run']
    ran only elsewhere -> ['build/round-1.md: `cd <path-to-clone> && uv run pytest -q tests/test_drafts.py`: the session never ran it; it ran `cd /opt/scratch/host && ls`'] | causes: ['never-run']

### Call 8

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "a_refus or only_refused or started_with_no_exit or never_rewrites or cd_home_after or cd_into_the_worktree or cd_elsewhere or response_of_its_own or mend_markers"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed, 43 deselected in 28.02s

