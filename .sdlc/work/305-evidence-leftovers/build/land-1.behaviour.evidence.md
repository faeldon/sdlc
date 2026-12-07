# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 88a8f069-dc1d-494d-8fbd-1ce46b837240
Task: land-review

### Call 1

Command:
    git status --short | head; git log --oneline 82a2237cb324067e2519bb0e39c13273a04802f4..HEAD; git diff --stat 82a2237cb324067e2519bb0e39c13273a04802f4...HEAD; ls -R .sdlc/work/305-evidence-leftovers
Exit: 0
Output:
    ux.md
    verified.md

    .sdlc/work/305-evidence-leftovers/runs:
    approver.sessions
    arbiter.sessions
    builder.sessions
    costs.jsonl
    land-step.md
    land-times.jsonl
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    reviewer-ui.sessions
    reviewer-ux.sessions
    step.md

### Call 2

Command:
    ls <path-to-clone>/.claude/worktrees/305-evidence-leftovers/.sdlc/work/305-evidence-leftovers/checks.md; git diff 82a2237cb324067e2519bb0e39c13273a04802f4...HEAD -- plugins scripts skills templates docs .sdlc/setup.json
Exit: 0
Output:
     The note says `Behaviour check: ran`, and the file ends with an `## Evidence` section. Each command
    -there is a `$ ` line, then the tail of what it printed, then `exit: <n>`. `sdlc.py findings` reads
    -that section as evidence, never as a finding, and reports a command without its `exit:`.
    +there is a `$ ` line, then the tail of what it printed, with no `exit:` line. `sdlc.py findings`
    +reads that section as evidence, never as a finding, and reports one with no `$ ` line.

     When the spec names no path to run, or the person declines a command's prompt, the note says
     `Behaviour check: skipped, <why>`, said in Step 4 too.
    diff --git a/templates/findings.md b/templates/findings.md
    index 8041bb4a..53196aea 100644
    --- a/templates/findings.md
    +++ b/templates/findings.md
    @@ -15,7 +15,7 @@
     > line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
     > their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
     > ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
    -> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.
    +> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

     ## F1. [<important|nit|pre-existing>] [<correctness|contract|cost|context>] <what's wrong>

### Call 3

Command:
    git diff 82a2237cb324067e2519bb0e39c13273a04802f4...HEAD -- tests; git log --oneline -8 82a2237cb324067e2519bb0e39c13273a04802f4
Exit: 0
Output:
    -    a group, a note after it allowed; the factory's lives in `evidence.py` (292 R7)."""
    -    want = r"^\s*exit:\s*(-?\d+)(?:\s.*)?$"
    -    assert _pattern(EVIDENCE_PY, "EXIT_RE") == want
    -    assert _pattern(SDLC_PY, "EVIDENCE_EXIT_RE") == want
    +def test_the_evidence_clone_mark_is_the_factorys() -> None:
    +    """305: the bare mark the evidence check reads a session's own checkout by is the one
    +    `_placeholders()` writes."""
    +    factory = _load("factory_clone_mark", FACTORY_PY)
    +    assert factory.evidence.BARE_CLONE == factory.CLONE_MARK


     def _band_states() -> list[dict]:
    82a2237c Close 304-docs-followups
    51413e80 Rewrap the remaining long lines, complete CONTRIBUTING's own-script list, and name the landing in the agents' prompts
    7e2a4625 Close 298-landing-hardening
    de576a95 The landing reads a wrapped recovery line, vouches the records it trusts, and closes five small gaps
    4e8fa754 Close 306-status-seed-groups
    3ea01c94 Status names build only for a seed no draft holds, and a theme's group takes its bugs and nits
    e9ff2b25 Close 299-module-tidy-up
    01bdb9bd The factory's modules are all under the Windows rules and the heat indicator, and the park's copies read their source

### Call 4

Command:
    grep -n -B2 -A8 "through_links\|venv-python" .sdlc/work/305-evidence-leftovers/findings.md | head -60; cat .sdlc/work/305-evidence-leftovers/notes.md; grep -rn "findings_evidence\|EVIDENCE_EXIT_RE\|\[.exit.\]" scripts plugins/factory/scripts skills agents tests | grep -v "call\[\|c\[.exit\|run\[" | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5182:    catch = cfg["park"]["exit"] is not None
    plugins/factory/scripts/factory.py:9128:        out["setup_ok"] = out["setup"]["exit"] == 0
    plugins/factory/scripts/parking.py:79:            out["exit"] = value
    plugins/factory/scripts/landing.py:171:                return {"command": command, "current": "PASS", "exit": g["exit"]}
    plugins/factory/scripts/landing.py:179:    return {"command": command, "current": current, "exit": last["exit"] if last else None}
    plugins/factory/scripts/landing.py:2775:        reason = (f"the gate failed on the stack up to {fault} (exit {g['exit']}), in "
    plugins/factory/scripts/landing.py:2837:        f"the build failed on the train's tip, {tip} (exit {last['exit']}), in {last['file']}: "
    plugins/factory/scripts/landing.py:2873:                "exit": attempt["exit"], "file": f"{name}/{path.relative_to(folder).as_posix()}",
    plugins/factory/scripts/landing.py:2903:                "exit": attempt["exit"], "prefix": train_live(state).index(name) + 1,
    plugins/factory/scripts/landing.py:3877:            f"the gate failed on the change as rebased (exit {gate['exit']}), in "
    plugins/factory/scripts/run_state.py:193:            f"the gate failed {gate['fails']} times in round {built}: exit {gate['exit']}"
    plugins/factory/scripts/run_state.py:501:    return out | {"exit": last["exit"] if last else None}, None
    tests/test_evidence_record.py:89:    assert (ok["exit"], ok["why"]) == (0, None)
    tests/test_evidence_record.py:91:    assert failed["exit"] == 1 and failed["output"].startswith("ls: .claude/worktrees/227-")
    tests/test_evidence_record.py:93:    assert refused["exit"] is None
    tests/test_evidence_record.py:95:    assert echoed["exit"] == 1, "its own exit, echoed, not the whole command's 0"
    tests/test_evidence_record.py:96:    assert background["exit"] is None and "background" in background["why"]
    tests/test_evidence_record.py:97:    assert cut["exit"] is None and "no result" in cut["why"]
    tests/test_evidence_record.py:239:        assert (have["command"], have["exit"], have["output"]) == (
    tests/test_evidence_record.py:240:            want["command"], want["exit"], want["output"]

### Call 5

Command:
    mkdir -p "${TMPDIR%/}"/b305-land && cat > "${TMPDIR%/}"/b305-land/e2e.py <<'EOF'
    import os, subprocess, sys, shutil, tempfile
    from pathlib import Path

    src = Path(sys.argv[1]).resolve()
    base = Path(tempfile.mkdtemp()).resolve()
    sys.path.insert(0, str(src / "tests"))
    from factory_helpers import NAME, _change, _git, factory, sdlc

    ev = factory.evidence
    _change(base)
    repo = base / "repo"
    tree = repo / ".claude" / "worktrees" / NAME
    _git(repo, "worktree", "add", "-q", "-b", "305-tree", str(tree), "main")
    folder = tree / ".sdlc" / "work" / NAME
    reply = folder / "reviews" / "round-1" / "behaviour.md"
    reply.parent.mkdir(parents=True, exist_ok=True)
    link = base / "link"
    link.symlink_to(base, target_is_directory=True)
    linked = link / "repo"

    def call(cmd, code=0):
        return {"command": cmd, "exit": code, "output": "", "why": None}

    def judge(label, cited, calls):
        reply.write_text(f"VERDICT: PASS\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
        rec = ev.evidence_record(folder, reply)
        rec.unlink(missing_ok=True)
        ev.write_evidence_record(tree, folder, reply, "s-1", "review", calls)
        print(label, "->", ev.evidence_problems(tree, folder, reply, "behaviour") or "accepted")

    P = "python3 -V"
    judge("cd bare mark", f"cd <path-to-clone> && {P}", [call(P)])
    judge("cd spelled worktree", f"cd <path-to-clone>/.claude/worktrees/{NAME} && {P}", [call(P)])
    judge("cd raw path", f"cd {tree} && {P}", [call(P)])
    judge("cd through link", f"cd {linked}/.claude/worktrees/{NAME} && {P}", [call(P)])
    judge("cd elsewhere", f"cd /opt/x && {P}", [call(P)])
    judge("cd other worktree", f"cd <path-to-clone>/.claude/worktrees/999-x && {P}", [call(P)])
    judge("session moved to main", f"cd <path-to-clone> && {P}", [call(f"cd {repo}"), call(P)])
    judge("cd home, red run", f"cd <path-to-clone> && {P}", [call(P, 1)])
    judge("linked run, marked citation", "ls <path-to-clone>/README.md", [call(f"ls {linked}/README.md")])
    judge("linked run, glob", "ls <path-to-clone>/*.md", [call(f"ls {linked}/*.md")])

    # ship's reader, through the CLI
    host = base / "host"
    host.mkdir()
    for a in (["init", "-q", "-b", "main"], ["config", "user.email", "a@example.com"],
              ["config", "user.name", "a"], ["commit", "-q", "--allow-empty", "-m", "init"]):
        _git(host, *a)
    work = host / ".sdlc" / "work" / "001-reopen-drafts"
    work.mkdir(parents=True)
    (work / "intent.md").write_text("---\nid: 001\nslug: reopen-drafts\ntier: 1\nstage: build\n---\n\n# 001\n", encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    for label, body in (("no exit line", "$ true\nok\n"), ("old exit line", "$ true\nexit: 0\n"), ("no command", "")):
        (work / "findings.md").write_text(f"# 001 — Findings\n\n> Behaviour check: ran\n\n## Evidence\n\n{body}", encoding="utf-8")
        r = subprocess.run(["uv", "run", "--quiet", "--script", str(src / "scripts" / "sdlc.py"), "findings", "001"],
                           cwd=host, env=env, capture_output=True, text=True, encoding="utf-8")
        print("findings:", label, "exit", r.returncode, r.stdout, r.stderr)
    shutil.rmtree(base)
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "${TMPDIR%/}"/b305-land/e2e.py "$PWD"
Exit: 0
Output:
        "security": null,
        "behaviour": {
          "ran": true
        },
        "ui": null,
        "ux": null,
        "docs": null
      },
      "evidence": [],
      "problems": [
        "findings.md: its note says `Behaviour check: ran`, and its `## Evidence` section holds no `$ <command>`"
      ],
      "counts": {
        "important": 0,
        "nit": 0,
        "preexisting": 0
      },
      "agents": 0,
      "trailer": "Sdlc-Findings: important=0 nit=0 preexisting=0 correctness=0 contract=0 cost=0 context=0 fixed=0 recorded=0 wrong=0 intentional=0 minor=0 fresh=0 fresh_wrong=0 agents=0 passes=0 passes_wrong=0"
    }

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_cd_into_the_session_s_own_checkout_is_satisfied tests/test_evidence_record.py::test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied tests/test_evidence_record.py::test_a_cd_elsewhere_still_has_to_have_run tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked tests/test_findings.py::test_behaviour_evidence_is_read_not_counted tests/test_findings.py::test_an_older_exit_line_is_only_output tests/test_modules.py::test_the_evidence_clone_mark_is_the_factorys
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed in 56.48s

### Call 7

Command:
    grep -n -A75 "^def evidence_problems" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    732-            elif known is None and piped:
    733-                problems.append(f"{where}: `{shown}`: {CITED_PART_RUN} `{whole}`, whose "
    734-                                "exit is its pipe's last stage's: run it unpiped, or after "
    735-                                "`set -o pipefail`")  # fmt: skip
    736-            elif known is None:
    737-                # `&&` tells a part's exit only when it is 0, which `!` refuses (300).
    738-                join = "" if key.startswith(NEGATED) else ", or join it with `&&`"
    739-                problems.append(f"{where}: `{shown}`: {CITED_PART_RUN} `{whole}`, whose "
    740-                                f"exit doesn't tell for it: run it on its own{join}")  # fmt: skip
    741-            elif wrong := _flipped(known, flip):
    742-                problems.append(f"{where}: `{shown}`: {wrong}")
    743-            continue
    744-        if call is None:
    745-            first = key.removeprefix(NEGATED).split()[:1]
    746-            alike = [k for k in dict.fromkeys(reversed(last))
    747-                     if k.removeprefix(NEGATED).split()[:1] == first]  # fmt: skip
    748-            ran = f"; it ran {', '.join(f'`{k}`' for k in alike[:3])}" if alike else ""
    749-            read = f"; {READ_NOT_RUN}" if _reads_a_file(command) else ""
    750-            problems.append(f"{where}: `{shown}`: {CITED_NEVER_RAN}{ran}{read}")
    751-        elif call["exit"] is None:

### Call 8

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "${TMPDIR%/}"/b305-land/e2e.py "$PWD"
Exit: 0
Output:
        "security": null,
        "behaviour": {
          "ran": true
        },
        "ui": null,
        "ux": null,
        "docs": null
      },
      "evidence": [],
      "problems": [
        "findings.md: its note says `Behaviour check: ran`, and its `## Evidence` section holds no `$ <command>`"
      ],
      "counts": {
        "important": 0,
        "nit": 0,
        "preexisting": 0
      },
      "agents": 0,
      "trailer": "Sdlc-Findings: important=0 nit=0 preexisting=0 correctness=0 contract=0 cost=0 context=0 fixed=0 recorded=0 wrong=0 intentional=0 minor=0 fresh=0 fresh_wrong=0 agents=0 passes=0 passes_wrong=0"
    }

