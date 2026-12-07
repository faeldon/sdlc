# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9e1a7246-2122-4261-8a40-eb3759d12ec1
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/305-evidence-leftovers; ls .sdlc/work/305-evidence-leftovers .sdlc/work/305-evidence-leftovers/build; git log --oneline -3; git status --short; git diff main --stat
Exit: 0
Output:
     plugins/factory/scripts/evidence.py                |  65 +++-
     plugins/factory/scripts/factory.py                 | 354 +++---------------
     plugins/factory/scripts/landing.py                 |   2 +-
     plugins/factory/scripts/parking.py                 |   5 +-
     plugins/factory/skills/build/SKILL.md              |  31 +-
     scripts/factory_records.py                         |  45 ++-
     scripts/sdlc.py                                    |  56 +--
     skills/ship/behaviour.md                           |   4 +-
     templates/findings.md                              |   2 +-
     .../board/changes/011-draft-preview/findings.md    |   4 +-
     tests/test_board_browser.py                        |   4 +-
     tests/test_evidence_record.py                      |  71 ++++
     tests/test_factory.py                              | 406 +--------------------
     tests/test_factory_seed.py                         |   8 +-
     tests/test_findings.py                             |  29 +-
     tests/test_function_heat.py                        |  11 +-
     tests/test_hand_gate.py                            |  21 ++
     tests/test_modules.py                              |  43 +--
     tests/test_windows.py                              |  15 +-
     25 files changed, 396 insertions(+), 960 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/305-evidence-leftovers/.sdlc/work/305-evidence-leftovers; cat intent.md plan.md decisions.md build/round-1.md build/round-1.gate.md; ls runs
Exit: 0
Output:
        Plugin directory checks for <path-to-clone>/.claude/worktrees/305-evidence-leftovers/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    step.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/305-evidence-leftovers; git diff HEAD
Exit: 0
Output:
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index eb93027f..bd6929a0 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -949,10 +949,9 @@ shows `fixed`, and never raises again one the person dismissed. On a diff that t
     path, the file's note says `Fresh review: ran` or `Fresh review: skipped, <why>`. Each of ship's
     further passes that applies (*Risky paths*) adds its own line, `ran` or `skipped, <why>`:
     `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`. A behaviour check that ran
    -ends the file with an `## Evidence` section: each command on a `$ ` line, the tail of its output,
    -then `exit: <n>`, a note allowed after the code (`exit: 2 (hook refusal)`), the factory's one exit
    -rule. `sdlc.py findings` reads it as evidence, never as a finding, and reports a
    -command without its `exit:`, or `Behaviour check: ran` with no command. A finding's `By:` line names
    +ends the file with an `## Evidence` section: each command on a `$ ` line, then the tail of its
    +output, with no `exit:` line. `sdlc.py findings` reads it as evidence, never as a finding, and
    +reports `Behaviour check: ran` with no command. A finding's `By:` line names
     who raised it: none on ship's own, `fresh` for the fresh-context reviewer, `ship-security`,
     `ship-behaviour`, `ship-ui` or `ship-ux` for ship's further passes, or a factory role (`code`,
     `security`, `test`, `behaviour`, `ui`, `ux`). A factory run writes its agents'
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/305-evidence-leftovers; git diff HEAD -- plugins scripts skills templates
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

### Call 5

Command:
    grep -nE "def repo_root|def find_root|show-toplevel|root = |def _all_checkouts|def main_root" -A3 plugins/factory/scripts/factory.py | head -80; grep -n "2026-12-07-29" -B2 -A8 .sdlc/work/inbox.md; grep -n "symlink_is_marked" -B3 -A30 tests/test_hand_gate.py
Exit: 0
Output:
    294-    text = f"{linked}/x and {main}/y and {via}/z, not {link}/{repo.name}-other/w\n"
    295-    want = (
    296-        "<path-to-clone>/x and <path-to-clone>/y and <path-to-clone>/.claude/worktrees/"
    297-        "009-elsewhere/z, not "
    298-    )
    299-    ours = factory._placeholders(text, via)
    300-    assert ours.startswith(want) and ours.endswith(f"/link/{repo.name}-other/w\n"), ours
    301-    assert sdlc.factory_records.placeholders(text, via, sdlc._hand_main(via)) == ours
    302-
    303-
    304-def test_the_placeholders_are_the_factorys(repo, monkeypatch) -> None:
    305-    """R5: the main checkout, then the change's checkout, then home, then the temp directory and
    306-    the login name inside a marked path, from inside a worktree; then the scan's shapes, and the
    307-    terms in the main checkout's `.sdlc/terms.local` (nit 2026-11-18-72)."""
    308-    monkeypatch.setenv("HOME", str(repo.parent))
    309-    temp = repo.parent / "T"
    310-    temp.mkdir()
    311-    monkeypatch.setattr(tempfile, "tempdir", str(temp))
    312-    for name in ("LOGNAME", "USER", "LNAME", "USERNAME"):
    313-        monkeypatch.setenv(name, "drafter")

### Call 6

Command:
    S=/tmp/behaviour-305-r1; mkdir -p $S && cat > $S/e2e.py <<'EOF'
    import importlib.util, os, shutil, subprocess, sys, tempfile
    from pathlib import Path

    WT = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("factory", WT / "plugins/factory/scripts/factory.py")
    factory = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = factory
    spec.loader.exec_module(factory)
    ev = factory.evidence if hasattr(factory, "evidence") else None

    base = Path(tempfile.mkdtemp(prefix="b305-")).resolve()
    repo = base / "real" / "repo"
    repo.mkdir(parents=True)
    def git(*a, cwd=repo):
        return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, encoding="utf-8").stdout
    git("init", "-q", "-b", "main")
    git("config", "user.email", "t@example.com"); git("config", "user.name", "t")
    (repo / "a").write_text("a\n"); git("add", "a"); git("commit", "-qm", "a")
    tree = repo / ".claude/worktrees/009-x"
    git("worktree", "add", "-q", "-b", "009-x", str(tree))
    (base / "link").symlink_to(base / "real", target_is_directory=True)
    linked = base / "link" / "repo"

    # symlink: root taken the way factory.py's main takes it, from a cwd reached through the link
    os.chdir(linked / ".claude/worktrees/009-x")
    root = factory.repo_root()
    print("repo_root from linked cwd:", str(root).replace(str(base), "BASE"))
    for label, p in (("resolved", f"{repo}/x"), ("through link", f"{linked}/x"),
                     ("worktree through link", f"{linked}/.claude/worktrees/009-x/z")):
        print(f"  {label}: {factory._placeholders(p, root).replace(str(base), 'BASE')}")

    # the cd rule, record written and judged by the script itself
    folder = tree / ".sdlc/work/009-x"
    def judge(role, calls, cite):
        reply = folder / ("reviews/round-1/behaviour.md" if role == "behaviour" else "build/round-1.md")
        reply.parent.mkdir(parents=True, exist_ok=True)
        rec = factory.evidence_record(folder, reply)
        rec.unlink(missing_ok=True)
        factory.write_evidence_record(root, folder, reply, "s", "t",
            [{"command": c, "exit": x, "why": None, "output": ""} for c, x in calls])
        reply.write_text(f"## Evidence\n\n$ {cite}\n")
        out = factory.evidence_problems(root, folder, reply, role)
        print(f"[{role}] ran {[c for c, _ in calls]} cite {cite!r}\n   ->", out or "ok")

    ran = [("git status", 0)]
    for cite in (f"cd {tree} && git status", "cd <path-to-clone>/.claude/worktrees/009-x && git status",
                 "cd <path-to-clone> && git status", f'cd "{tree}/" && git status',
                 "cd /elsewhere && git status", "cd <path-to-clone>/.claude/worktrees/010-y && git status",
                 f"cd {repo} && git status", f"cd {linked}/.claude/worktrees/009-x && git status"):
        judge("behaviour", ran, cite.replace(str(base), str(base)))
    judge("builder", [("false", 1)], f"cd {tree} && false")
    judge("builder", [("cd /elsewhere", 0), ("git status", 0)], f"cd {tree} && git status")
    shutil.rmtree(base)

    # ship's reading of findings.md
    b2 = Path(tempfile.mkdtemp(prefix="b305f-")).resolve()
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=b2, check=True)
    f = b2 / ".sdlc/work/001-x"; f.mkdir(parents=True)
    (f / "intent.md").write_text("---\nid: 001\nslug: x\ntier: 1\nstage: build\n---\n\n# 001 — x\n")
    for label, body in (("no exit line", "## Evidence\n\n$ ./run\nhello\n"), ("no command", "## Evidence\n\nhello\n")):
        (f / "findings.md").write_text("# Findings\n\n> Behaviour check: ran\n\n" + body)
        done = subprocess.run(["uv", "run", "--quiet", "--script", str(WT / "scripts/sdlc.py"), "findings", "001"],
                              cwd=b2, capture_output=True, encoding="utf-8")
        print(f"--- sdlc.py findings, {label}: exit {done.returncode}\n{done.stdout}{done.stderr}")
    shutil.rmtree(b2)
    EOF
    uv run --quiet --group dev python /tmp/behaviour-305-r1/e2e.py "$PWD"
Exit: 1
Output:
    repo_root from linked cwd: BASE/real/repo/.claude/worktrees/009-x
      resolved: <path-to-clone>/x
      through link: <tmp>/b305-tpp33ote/link/repo/x
      worktree through link: <tmp>/b305-tpp33ote/link/repo/.claude/worktrees/009-x/z
    Traceback (most recent call last):
      File "/tmp/behaviour-305-r1/e2e.py", line 50, in <module>
        judge("behaviour", ran, cite.replace(str(base), str(base)))
      File "/tmp/behaviour-305-r1/e2e.py", line 37, in judge
        rec = factory.evidence_record(folder, reply)
              ^^^^^^^^^^^^^^^^^^^^^^^
    AttributeError: module 'factory' has no attribute 'evidence_record'

### Call 7

Command:
    grep -nE "evidence\.py|_load_evidence|evidence_problems|^evidence|_evidence = |\.evidence_record|\.write_evidence_record" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    135:    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py or
    143:def _load_evidence():
    144:    """`evidence.py`, beside this file: the evidence check (292), its docstring the rules, kept
    150:        "factory_evidence", Path(__file__).resolve().parent / "evidence.py"
    158:evidence = _load_evidence()
    6980:    if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:

### Call 8

Command:
    sed -i '' -e 's/factory\.evidence_record(/factory.evidence.evidence_record(/; s/factory\.write_evidence_record(/factory.evidence.write_evidence_record(/; s/factory\.evidence_problems(/factory.evidence.evidence_problems(/; /^ev = factory\.evidence/d' /tmp/behaviour-305-r1/e2e.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    uv run --quiet --group dev python /tmp/behaviour-305-r1/e2e.py "$PWD"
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

### Call 10

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked tests/test_evidence_record.py::test_a_cd_into_the_session_s_own_checkout_is_satisfied tests/test_evidence_record.py::test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied tests/test_evidence_record.py::test_a_cd_elsewhere_still_has_to_have_run tests/test_findings.py::test_behaviour_evidence_is_read_not_counted tests/test_findings.py::test_an_older_exit_line_is_only_output
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed in 8.17s

### Call 11

Command:
    grep -rnE "EVIDENCE_EXIT_RE|then .exit: <n>|without its .exit" --include=*.py --include=*.md scripts plugins skills templates docs defaults guide agents
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 12

Command:
    grep -rnE "EVIDENCE_EXIT_RE|then .exit: <n>|without its .exit" scripts plugins/factory/scripts plugins/factory/agents skills templates docs agents
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    grep -nE "def _linked_main|\(_linked_main\(|def repo_root|def change_root" plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:552:def repo_root() -> Path:
    plugins/factory/scripts/factory.py:582:def change_root(root: Path, ident: str) -> Path:
    plugins/factory/scripts/factory.py:4349:        (_linked_main(root, main), CLONE_MARK),
    plugins/factory/scripts/factory.py:4364:def _linked_main(root: Path, main: Path) -> Path:
    scripts/factory_records.py:1383:        (_linked_main(root, main), CLONE_MARK),
    scripts/factory_records.py:1402:def _linked_main(root: Path, main: Path) -> Path:

