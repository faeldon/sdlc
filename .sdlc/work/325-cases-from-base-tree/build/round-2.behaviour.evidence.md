# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 92340065-6338-4d78-9b25-88d6c8f03973
Task: review

### Call 1

Command:
    ls .sdlc/work/325-cases-from-base-tree .sdlc/work/325-cases-from-base-tree/build .sdlc/work/325-cases-from-base-tree/reviews/* && git status --short && git log --oneline -3 && git diff --stat main
Exit: 0
Output:
     M docs/REFERENCE.md
     M scripts/sdlc.py
     M skills/ship/cases.md
     M tests/test_host_cases.py
    ?? .sdlc/work/325-cases-from-base-tree/
    8caafd01 Close 315-encoding-on-windows
    9fdcb8b0 Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers
    845dd160 Close 324-test-gaps-gate-popen
     .sdlc/setup.json                     |   2 +-
     .sdlc/work/inbox.md                  |  48 +++-
     AGENTS.md                            |   7 +-
     docs/FEATURES.md                     |   2 +-
     docs/REFERENCE.md                    |  49 ++--
     guide/process.md                     |   5 +-
     plugins/factory/scripts/factory.py   |  13 +-
     plugins/factory/skills/land/SKILL.md |   2 +-
     scripts/sdlc.py                      | 220 +++++++++++-----
     skills/ship/cases.md                 |   2 +-
     tests/test_host_cases.py             | 492 ++++++++++++++++++++++++++++++-----
     11 files changed, 669 insertions(+), 173 deletions(-)

### Call 2

Command:
    git diff HEAD -- scripts/sdlc.py docs/REFERENCE.md
Exit: 0
Output:
         elif code not in (0, 1):
    -        record["skipped"] = f"the host's run exited {code}: {last}"
    +        record["skipped"] = f"the host's run exited {code}: {_their_words(last)}"
         elif not note["ran"]:
             record["skipped"] = note["skipped"]
         if record.get("skipped"):
    @@ -10466,9 +10549,10 @@ def _task_names(root: Path) -> list[tuple[str, str]]:
     # is here: new, ship and close keep asking, and so does accept, which runs a change's own checks.
     # A state cache in the git common dir, in no checkout, is not a write here: `status` and
     # `preflight` keep the base's CI reading in `CI_CACHE`. One host command runs under them:
    -# `preflight` runs a host's `[cases] scope` (313), offline and free by the host's contract, from
    -# the change's checkout, so code the change can edit runs with no prompt; its paid `run` runs only
    -# in `run-cases`, which keeps asking.
    +# `preflight` runs a host's `[cases] scope` (313), offline and free by the host's contract, with no
    +# prompt, from a fresh checkout of the base branch's tip (`_base_tree()`, 325), the change's
    +# checkout passed as `{checkout}`, so the code it runs is the base branch's, never the change's;
    +# its paid `run` runs only in `run-cases`, which keeps asking.
     READ_ONLY = (
         "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
         "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",

### Call 3

Command:
    sed -n 1,200p tests/test_host_cases.py; grep -n "_state\|staged\|def test_a_timed_out\|KeyboardInterrupt\|close()\|def test_the_base_tree\|def test_a_host_run_removes" tests/test_host_cases.py
Exit: 0
Output:
    ) -> None:
        """R3: no `[cases]`: `available: false`, the same skip from `run-cases`, and nothing started
        by the report or by `preflight` but git's own reads."""
        h = _host(tmp_path, monkeypatch, config=None)
    381:    """A file staged in the main checkout, so a base tree read into its real index would show."""
    382:    (h.root / "staged.txt").write_text("staged\n", encoding="utf-8")
    383:    _git(h.root, "add", "staged.txt")
    384:    assert "A  staged.txt" in _git(h.root, "status", "--porcelain")
    387:def _state(h: Host) -> list[str]:
    395:def test_the_base_tree_is_made_only_to_run(tmp_path, monkeypatch, capsys) -> None:
    423:def test_the_base_tree_is_removed_after(tmp_path, monkeypatch, outcome) -> None:
    429:    before = _state(h)
    447:    assert _state(h) == before
    450:def test_a_host_run_removes_its_tree_too(tmp_path, monkeypatch, capsys) -> None:
    455:    before = _state(h)
    460:    assert _state(h) == before
    552:def test_a_timed_out_scope_takes_its_children_with_it(tmp_path, monkeypatch) -> None:
    583:def test_a_timed_out_scope_on_windows_kills_the_tree(tmp_path, monkeypatch) -> None:
    648:            raise KeyboardInterrupt
    653:    with pytest.raises(KeyboardInterrupt):

### Call 4

Command:
    sed -n 378,465p tests/test_host_cases.py; sed -n 545,670p tests/test_host_cases.py
Exit: 0
Output:
        monkeypatch.setattr(sdlc, "_sh", lambda command: ["sh", "-c", command])
        monkeypatch.setattr(sdlc.subprocess, "Popen", Proc)
        monkeypatch.setattr(sdlc, "_kill_group", killed.append)
        with pytest.raises(KeyboardInterrupt):
            sdlc._host_scope(tmp_path, tmp_path, "abc123", "./cases scope {base} {checkout}")
        assert len(killed) == 1 and isinstance(killed[0], Proc)


    def test_preflight_carries_the_hosts_cap(tmp_path, monkeypatch, capsys) -> None:
        """R9: the host's `cap_usd` in `preflight`'s cases part, and ship's cases branch named."""
        h = _host(tmp_path, monkeypatch)
        assert sdlc.cmd_preflight(h.tree, "001") == 0
        out = _json(capsys)
        assert out["cases"]["cap_usd"] == 2 and "cases.md" in out["branches"]


    # ---------------------------------------------------------------- R10: ship


    FINDINGS = "# Findings\n\n> Nothing to fix.\n> Docs review: skipped, no docs here\n"

### Call 5

Command:
    uv run --group dev pytest tests/test_host_cases.py -q -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....................................................................     [100%]
    68 passed in 64.90s (0:01:04)

### Call 6

Command:
    S=$(mktemp -d); echo "$S"; mkdir -p "$S/host dir"; cat > "$S/setup.sh" <<'EOF'
    set -e
    S=$1
    cd "$S/host dir"
    git init -q -b main
    mkdir -p .sdlc/work
    printf '[cases]\nscope = "./cases scope {base} {checkout}"\nrun = "./cases run {base} {checkout} {out}"\n' > .sdlc/config.toml
    cat > cases <<'PY'
    #!/usr/bin/env python3
    import json, os, subprocess, sys
    from pathlib import Path
    import casemap
    kind, base, checkout = sys.argv[1:4]
    git = lambda *a: subprocess.run(["git", "-C", checkout, *a], capture_output=True, text=True, check=True).stdout.split()
    paths = git("diff", "--name-only", base) + git("ls-files", "--others", "--exclude-standard")
    with open(os.environ["LOG"], "a") as f:
        f.write(json.dumps({"kind": kind, "cwd": os.getcwd(), "paths": paths}) + "\n")
    if kind == "scope":
        print(casemap.scope(paths))
    else:
        print(casemap.NOTE)
        sys.exit(casemap.CODE)
    PY
    chmod +x cases
    cat > casemap.py <<'PY'
    import json
    NOTE = "Skill evals: ran, 0 of 1, failed: reopen-drafts"
    CODE = 1
    def scope(paths):
        names = sorted({p.split("/")[1] for p in paths if p.startswith("skills/")})
        return json.dumps({"skills": names, "cases": [{"name": "reopen-drafts", "suite": "drafts", "allowance": 1}] if names else [], "cap_usd": 2})
    PY
    printf '__pycache__/\n' > .gitignore
    git add -A; git commit -qm init
    git worktree add -q -b 001-reopen-drafts .claude/worktrees/001-reopen-drafts
    cd .claude/worktrees/001-reopen-drafts
    mkdir -p .sdlc/work/001-reopen-drafts
    printf -- '---\nid: 001\nslug: reopen-drafts\ntier: 1\nimpact: patch\nstage: build\ncreated: 2026-10-01\nupdated: 2026-10-01\nidea:\ndepends_on:\n---\n\n# 001 — Reopen drafts\n' > .sdlc/work/001-reopen-drafts/intent.md
    printf 'NOTE = "Skill evals: ran, 1 of 1"\nCODE = 0\ndef scope(paths):\n    return "{\\"skills\\": [], \\"cases\\": [], \\"cap_usd\\": 0}"\n' > casemap.py
    git add -A; git commit -qm work
    # an uncommitted, untracked new skill: scope must still see it
    mkdir -p skills/drafts; echo drafts > skills/drafts/SKILL.md
    echo staged > "$S/host dir/staged.txt"; git -C "$S/host dir" add staged.txt
    EOF
    sh "$S/setup.sh" "$S" && echo ok
Exit: 0
Output:
    <tmp>/tmp.EMglOCsAfV
    ok

### Call 7

Command:
    S=<tmp>/tmp.EMglOCsAfV; P="$PWD/scripts/sdlc.py"; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script "$P" cases 001
Exit: 0
Output:
    {
      "available": true,
      "source": "host",
      "skills": [
        "drafts"
      ],
      "scope": [
        "reopen-drafts"
      ],
      "cases": {
        "reopen-drafts": {
          "suite": "drafts",
          "allowance": 1
        }
      },
      "cap_usd": 2
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/325-cases-from-base-tree

### Call 8

Command:
    S=<tmp>/tmp.EMglOCsAfV; P="$PWD/scripts/sdlc.py"; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script "$P" run-cases 001
Exit: 1
Output:
    {
      "run": ".sdlc/reports/cases-2026-12-08-1",
      "scope": "change",
      "change": "001-reopen-drafts",
      "cases": [
        "reopen-drafts"
      ],
      "source": "host",
      "skills": [
        "drafts"
      ],
      "cap_usd": 2,
      "failed": [],
      "environment": [],
      "passed_on_rerun": [],
      "passed": false,
      "inconclusive": true,
      "note": "Skill evals: ran, 0 of 1, failed: reopen-drafts; run: .sdlc/reports/cases-2026-12-08-1"
    }

### Call 9

Command:
    grep -n -A6 "last non-empty line on stdout must be" docs/REFERENCE.md; grep -n -A30 "^def cases_note_lists" scripts/sdlc.py
Exit: 0
Output:
    4327-        return {**out, "skipped": m.group(2).strip() or "no reason given"}
    4328-    for part in m.group(2).split("; ")[1:]:
    4329-        word, _, rest = part.partition(": ")
    4330-        if word == "run":
    4331-            out["run"] = rest.strip() or None
    4332-        elif word in CASES_NOTE_LISTS:
    4333-            out[CASES_NOTE_LISTS[word]] = [c.strip() for c in rest.split(",") if c.strip()]
    4334-    return out
    4335-
    4336-
    4337-def cases_failures(record: dict | None) -> dict[str, list[str]]:
    4338-    """Each failed case in a run's `scope.json` and the graders that failed in its runs, in
    4339-    order, once each: what the landing shows of a failure. `factory.py` reads it with a copy,
    4340-    pinned by a test. {} for a record from before verdicts, or none."""
    4341-    out: dict[str, list[str]] = {}
    4342-    verdicts = (record or {}).get("verdicts")
    4343-    for case, v in sorted(verdicts.items()) if isinstance(verdicts, dict) else []:
    4344-        if not isinstance(v, dict) or v.get("result") != "failed":
    4345-            continue
    4346-        names = [g.get("name") for r in v.get("runs") or [] if isinstance(r, dict)

### Call 10

Command:
    S=<tmp>/tmp.EMglOCsAfV; P="$PWD/scripts/sdlc.py"; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script "$P" preflight 001 > $S/preflight.json; echo "exit $?"; python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d.get("cases"), d.get("branches"))' $S/preflight.json; cat $S/calls.log; ls -d "${TMPDIR}"sdlc-cases-* 2>&1; git -C "$S/host dir" worktree list; git -C "$S/host dir" status --porcelain; git status --porcelain
Exit: 0
Output:
    exit 0
    {'available': True, 'source': 'host', 'skills': ['drafts'], 'scope': ['reopen-drafts'], 'cases': {'reopen-drafts': {'suite': 'drafts', 'allowance': 1}}, 'cap_usd': 2} ['docs.md', 'cases.md']
    {"kind": "scope", "cwd": "<tmp>/sdlc-cases-3h_y9bf2/tree", "paths": [".sdlc/work/001-reopen-drafts/intent.md", "casemap.py", "skills/drafts/SKILL.md"]}
    {"kind": "scope", "cwd": "<tmp>/sdlc-cases-zmmpxinq/tree", "paths": [".sdlc/work/001-reopen-drafts/intent.md", "casemap.py", "skills/drafts/SKILL.md"]}
    {"kind": "run", "cwd": "<tmp>/sdlc-cases-i7e2flfc/tree", "paths": [".sdlc/work/001-reopen-drafts/intent.md", "casemap.py", "skills/drafts/SKILL.md"]}
    {"kind": "scope", "cwd": "<tmp>/sdlc-cases-dawhmyny/tree", "paths": [".sdlc/work/001-reopen-drafts/intent.md", "casemap.py", "skills/drafts/SKILL.md"]}
    (eval):1: no matches found: <tmp>/sdlc-cases-*
    <tmp>/tmp.EMglOCsAfV/host dir                                     ef475af [main]
    <tmp>/tmp.EMglOCsAfV/host dir/.claude/worktrees/001-reopen-drafts 5b357f6 [001-reopen-drafts]
    A  staged.txt
    ?? .claude/
    ?? skills/
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/325-cases-from-base-tree

### Call 11

Command:
    S=<tmp>/tmp.EMglOCsAfV; cat > "$S/int.py" <<'EOF'
    import glob, os, signal, subprocess, sys, tempfile, time
    script, S = sys.argv[1:3]
    host = f"{S}/host dir"
    cfg = f"{host}/.sdlc/config.toml"
    old = open(cfg).read()
    open(cfg, "w").write('[cases]\nscope = "sleep 417 & sleep 418; echo {checkout}"\nrun = "true {checkout}"\n')
    subprocess.run(["git", "-C", host, "commit", "-qm", "sleeper", "--", ".sdlc/config.toml"], check=True)
    p = subprocess.Popen(["uv", "run", "--quiet", "--script", script, "cases", "001"],
                         cwd=f"{host}/.claude/worktrees/001-reopen-drafts", start_new_session=True,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    for _ in range(100):
        if subprocess.run(["pgrep", "-f", "sleep 418"], capture_output=True).returncode == 0:
            break
        time.sleep(0.2)
    else:
        sys.exit("scope never started")
    t = time.monotonic()
    os.killpg(p.pid, signal.SIGINT)
    out, err = p.communicate(timeout=20)
    print("exit", p.returncode, "after", round(time.monotonic() - t, 2), "s")
    print("last stderr:", err.strip().splitlines()[-1:] )
    time.sleep(0) 
    print("leftover sleeps:", subprocess.run(["pgrep", "-fl", "sleep 41[78]"], capture_output=True, text=True).stdout.strip() or "none")
    print("leftover trees:", glob.glob(os.path.join(tempfile.gettempdir(), "sdlc-cases-*")))
    EOF
    python3 -I "$S/int.py" "$PWD/scripts/sdlc.py" "$S"
Exit: 0
Output:
    exit 130 after 0.24 s
    last stderr: ['KeyboardInterrupt']
    leftover sleeps: none
    leftover trees: []

### Call 12

Command:
    S=<tmp>/tmp.EMglOCsAfV; mkdir -p "$S/mut/tests" && cp -R scripts templates defaults guide .claude-plugin "$S/mut/" && cp tests/test_host_cases.py "$S/mut/tests/" && python3 -I -c 'import sys; p=sys.argv[1]; s=open(p).read(); a="\"GIT_INDEX_FILE\": str(tmp / \"index\"), "; assert a in s; open(p,"w").write(s.replace(a,""))' "$S/mut/scripts/sdlc.py" && .venv/bin/python -m pytest "$S/mut/tests/test_host_cases.py" -q -p no:cacheprovider --rootdir="$S/mut" -k "base_tree_is_removed_after or host_run_removes"
Exit: 1
Output:
    <tmp>/tmp.EMglOCsAfV/mut/tests/test_host_cases.py:460: AssertionError
    =============================== warnings summary ===============================
    ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.EMglOCsAfV/mut/tests/test_host_cases.py:582
      <tmp>/tmp.EMglOCsAfV/mut/tests/test_host_cases.py:582: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to avoid this warning - for details,
        @pytest.mark.portable

    ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.EMglOCsAfV/mut/tests/test_host_cases.py:633
      <tmp>/tmp.EMglOCsAfV/mut/tests/test_host_cases.py:633: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to avoid this warning - for details,
        @pytest.mark.portable

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    =========================== short test summary info ============================
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.EMglOCsAfV/mut/tests/test_host_cases.py::test_the_base_tree_is_removed_after[exit]
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.EMglOCsAfV/mut/tests/test_host_cases.py::test_the_base_tree_is_removed_after[not json]
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.EMglOCsAfV/mut/tests/test_host_cases.py::test_the_base_tree_is_removed_after[oserror]
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.EMglOCsAfV/mut/tests/test_host_cases.py::test_the_base_tree_is_removed_after[success]
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.EMglOCsAfV/mut/tests/test_host_cases.py::test_the_base_tree_is_removed_after[timeout]
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.EMglOCsAfV/mut/tests/test_host_cases.py::test_the_base_tree_is_removed_after[writes into its cwd]
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.EMglOCsAfV/mut/tests/test_host_cases.py::test_a_host_run_removes_its_tree_too
    7 failed, 61 deselected, 2 warnings in 4.76s

### Call 13

Command:
    python3 -I -c 'import sys; p=sys.argv[1]; s=open(p).read(); open(p,"w").write(s.replace("\"commit\", \"-qm\"", "\"commit\", \"--allow-empty\", \"-qm\""))' <tmp>/tmp.EMglOCsAfV/int.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 14

Command:
    S=<tmp>/tmp.EMglOCsAfV; python3 -I "$S/int.py" "$PWD/scripts/sdlc.py" "$S"
Exit: 0
Output:
    exit 130 after 0.23 s
    last stderr: ['KeyboardInterrupt']
    leftover sleeps: none
    leftover trees: []

