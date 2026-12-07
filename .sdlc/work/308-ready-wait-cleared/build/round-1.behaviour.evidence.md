# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 60c67be5-1395-4c6c-95c1-8ae36485da60
Task: review

### Call 1

Command:
    ls .sdlc/work/308-ready-wait-cleared .sdlc/work/308-ready-wait-cleared/build && git status --short && git log --oneline -3 && git diff main --stat
Exit: 0
Output:
     plugins/factory/scripts/run_state.py  |  23 +-
     plugins/factory/skills/build/SKILL.md |  52 +++--
     plugins/factory/skills/land/SKILL.md  |  12 +-
     scripts/closing.py                    |  44 +++-
     scripts/factory_records.py            |  37 +++
     scripts/metrics.py                    |  68 +++++-
     scripts/retro.py                      |  31 ++-
     tests/test_archive.py                 |  66 +++++-
     tests/test_autopilot.py               |  51 +++++
     tests/test_factory.py                 | 406 +-------------------------------
     tests/test_factory_depth.py           |  26 ++-
     tests/test_factory_loop.py            |  27 +++
     tests/test_factory_seed.py            |   8 +-
     tests/test_land.py                    | 164 ++++++++++++-
     tests/test_metrics.py                 |  46 ++++
     tests/test_modules.py                 |  15 ++
     tests/test_retro.py                   |  34 ++-
     tests/test_skills.py                  |   3 +-
     tests/test_train.py                   |  29 +++
     27 files changed, 943 insertions(+), 812 deletions(-)

### Call 2

Command:
    git diff HEAD -- scripts/ plugins/factory/scripts/
Exit: 0
Output:
     def land_batch(main: Path, state: dict, names: list[str]) -> dict:
    -    """Land `names` as a train by autopilot: each one's read-only checks run first (`accept`), then
    +    """Land `names` as a train by autopilot: each one's read-only checks run first (`accept`),
    +    unless its accept record is already a current `PASS` (`precheck`'s, 308), then
         `land-check` (a change it excludes, or one with skills' cases in scope or a person's step,
         held), then `train --begin --by autopilot` and `train --run`; a train stop the loop can't
         take is ended with `train --stop`, which puts every change not landed back, and those are
    @@ -1263,7 +1265,12 @@ def land_batch(main: Path, state: dict, names: list[str]) -> dict:
             mine = state["changes"][name]
             tree = Path(mine["worktree"])
             folder = tree / factory.work_rel(tree) / name
    -        if factory.landing._checks_now(folder, tree)[0]:
    +        # A current `PASS`, `precheck`'s during the build (308 R10), needs no run before the
    +        # train, which runs the checks again as stacked.
    +        if (
    +            factory.landing._checks_now(folder, tree)[0]
    +            and factory.landing._accept_state(tree, folder) != "PASS"
    +        ):
    ...
    </persisted-output>

### Call 3

Command:
    git diff HEAD -- plugins/factory/skills plugins/factory/README.md docs AGENTS.md; grep -n "read_only_command\|def _accept_state\|def accept_build\|def cmd_precheck" -r plugins/factory/scripts; grep -n "^def \|^class " tests/test_land.py | head -60; grep -n "def test_close_splits\|def test_no_split\|def test_lead_trailer\|def test_ready" -r tests
Exit: 0
Output:
     reads the train's run lock, for the board
    -(`train_run_held()`), autopilot's state and run lock in the git common dir (`AUTOPILOT_STATE`,
    -`AUTOPILOT_RUN_LOCK`) and its run's report folder, `.sdlc/reports/autopilot/<id>/` (its costs,
    +(`train_run_held()`), the train log in the git common dir (`TRAIN_LOG`), for close's split of
    +`ready_wait` by cause (`_ready_split()`, 308), autopilot's state and run lock in the git common
    +dir (`AUTOPILOT_STATE`, `AUTOPILOT_RUN_LOCK`) and its run's report folder,
    +`.sdlc/reports/autopilot/<id>/` (its costs,
     `escalations.md` and `summary.md`), for the board's band (`autopilot_band()`), a seed group's
     private folder, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards (`seed_drafts()`), and
     the base branch's `[ui]` and the screenshot sets under
    @@ -370,9 +372,11 @@ and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`; it runs `
     `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
     `verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
     `runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    -session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the vouched answered
    -and directed round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the
    -clock only for a park (`now`, which its caller may give): a host's check exiting the base branch's
    +session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), the vouched
    ...
    </persisted-output>

### Call 4

Command:
    grep -n "def test_" tests/test_land.py | grep -in "precheck\|recorded_at\|checks_passed"; grep -n "def test_close_splits\|def test_no_split" tests/test_archive.py; grep -n "def _accept_state\|def read_only_command\|def _checks_now\|def _land_readiness" -A40 plugins/factory/scripts/landing.py | head -150; grep -n "def read_gate_file" -A40 plugins/factory/scripts/factory.py; grep -n "def gate_attempts\|def read_gate_attempts" -A30 scripts/factory_records.py
Exit: 0
Output:
    1373-                {"verdict": None, "build": None, "exit": None, "seconds": None, "waited": None,
    1374-                 "command": None, "tail": []}
    1375-            )  # fmt: skip
    1376-            in_tail = False
    1377-        elif in_tail and line.startswith("    "):
    1378-            attempts[-1]["tail"].append(line[4:])
    1379-        elif attempts and line.startswith("Command: "):
    1380-            attempts[-1]["command"] = line[len("Command: ") :].strip()
    1381-        elif attempts and TAIL_RE.match(line):
    1382-            in_tail = True
    1383-        elif attempts and (m := ATTEMPT_VERDICT_RE.match(line)):
    1384-            attempts[-1]["verdict"] = m.group(1)
    1385-        elif attempts and (m := BUILD_RE.match(line)):
    1386-            attempts[-1]["build"] = m.group(1)
    1387-        elif attempts and line.startswith("Exit: "):
    1388-            attempts[-1]["exit"] = line[len("Exit: ") :].strip()
    1389-        elif attempts and (m := SECONDS_RE.match(line)):
    1390-            attempts[-1]["seconds"] = float(m.group(1))
    1391-        elif attempts and (m := WAITED_RE.match(line)):
    1392-            attempts[-1]["waited"] = float(m.group(1))

### Call 5

Command:
    sed -n 1,66p tests/test_land.py; sed -n 176,222p tests/test_land.py; sed -n 1920,2100p tests/test_land.py; sed -n 2440,2560p tests/test_archive.py; grep -rn "land-accept\|accept_path\|ACCEPT" scripts plugins/factory/scripts | grep -v "^plugins/factory/scripts/landing.py:13[0-9][0-9]"
Exit: 0
Output:
    scripts/factory_records.py:696:    """The verdict of the last attempt in the landing's acceptance record (`LAND_ACCEPT`), `PASS`
    scripts/factory_records.py:699:        attempts = gate_attempts(folder / LAND_ACCEPT)
    scripts/factory_records.py:1076:    `LAND_ACCEPT`; `resolves`, the `resolve` rows of `LAND_TIMES`; `conflicts`, the files
    scripts/factory_records.py:1109:        "accepts": len(read_gate_attempts(show(LAND_ACCEPT.as_posix()) or "")),
    plugins/factory/scripts/landing.py:3910:    for record in (factory.land_gate_path(folder, n), factory.accept_path(folder)):
    plugins/factory/scripts/landing.py:3932:            f"{factory.accept_path(folder).relative_to(folder).as_posix()}: ship it by hand"
    plugins/factory/scripts/factory.py:3997:    "build/land-accept.md",
    plugins/factory/scripts/factory.py:5406:LAND_ACCEPT = Path("build") / "land-accept.md"
    plugins/factory/scripts/factory.py:7449:def accept_path(folder: Path) -> Path:
    plugins/factory/scripts/factory.py:7451:    return folder / LAND_ACCEPT
    plugins/factory/scripts/factory.py:7473:    the attempt to `build/land-accept.md`, in the gate file's shape: never reading or running
    plugins/factory/scripts/factory.py:7483:    path = accept_path(folder)
    plugins/factory/scripts/factory.py:7505:    `build` to `build/land-accept.md`, vouched: what `cmd_accept()` and `cmd_precheck()` both run.
    plugins/factory/scripts/factory.py:7507:    path = accept_path(folder)
    plugins/factory/scripts/factory.py:7534:    """Add an attempt to `build/land-accept.md`, vouched before it is written: `ACCEPT: <head>`
    plugins/factory/scripts/factory.py:7539:    path = accept_path(folder)
    plugins/factory/scripts/factory.py:7547:    text = f"ACCEPT: {head}\n{earlier}\n{section}"
    plugins/factory/scripts/run_state.py:14:`spec.md`, a stop), the vouched `build/land-accept.md` and whether `checks.md` exists (whether
    plugins/factory/scripts/run_state.py:131:    vouched `build/land-accept.md` holds an attempt (a pass, a failure or a held one) on the build
    plugins/factory/scripts/run_state.py:135:    path = factory.accept_path(folder)

### Call 6

Command:
    sed -n 690,720p scripts/factory_records.py; sed -n 1095,1125p scripts/factory_records.py; grep -rn "accept_verdict\|\[.accepts.\]\|\"accepts\"" scripts plugins/factory/scripts; sed -n 3900,3940p plugins/factory/scripts/landing.py; grep -n "ACCEPT_RE\|ATTEMPT_VERDICT_RE =" scripts/factory_records.py plugins/factory/scripts/factory.py; grep -n "forged_records\|def _unvouched_refusal" -n plugins/factory/scripts/factory.py | head; grep -n "^CHECKS\b\|^CHECKS =" -A8 tests/test_land.py
Exit: 0
Output:
            )
        out = {"change": folder.name, "round": n, "reviews": reviews, "missing": missing,
               "resolved": resolved, "fixed": fixed, "gate": gate, "accept": accept,
               "problems": problems, "mend": [], "reask": []}  # fmt: skip
        asks = any(r["verdict"] == "CHANGES" for r in reviews.values())
        replied = bool(problems) and set(problems) <= replies
        if replied and left:
            out["next"], out["mend"] = "mend", left
    scripts/factory_records.py:1301:ATTEMPT_VERDICT_RE = re.compile(r"^Verdict: (PASS|FAIL)\s*$")
    plugins/factory/scripts/factory.py:397:ATTEMPT_VERDICT_RE = re.compile(r"^Verdict: (PASS|FAIL)\s*$")
    4222:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    446:CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"
    447-
    448-
    449-def _folder(tree: Path) -> Path:
    450-    return tree / ".sdlc" / "work" / tree.name
    451-
    452-
    453-def _resnap(tree: Path) -> None:
    454-    """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are

### Call 7

Command:
    sed -n 1255,1360p scripts/retro.py; grep -n "accepts\|acceptance" scripts/retro.py docs/REFERENCE.md | head -30
Exit: 0
Output:
            "fresh": 0, "fresh_wrong": 0, "fresh_counted": 0,
        }  # fmt: skip


    def _add_findings(total: dict, found: dict) -> None:
        """Add one change's `Sdlc-Findings` to `total`. Counts add whatever the trailer's age; its
    scripts/retro.py:1301:                "total": sum(c["accepts"] for c in lands),
    scripts/retro.py:1302:                "changes": sum(1 for c in lands if c["accepts"]),
    scripts/retro.py:1303:                "per_change": _share(sum(c["accepts"] for c in lands), n),
    scripts/retro.py:1336:                "accepts": c["counts"]["accepts"],
    docs/REFERENCE.md:106:`commands.close_cleanup` under `close_cleanup_runs`, and each acceptance check) run as `sh -c "<command>"` from the repo root on every platform: `/bin/sh` on macOS and
    docs/REFERENCE.md:144:  itself, leaving out the gate and the change's acceptance checks, each command behind the
    docs/REFERENCE.md:379:is what a change's acceptance checks start as; its one example section's prompts make an untouched
    docs/REFERENCE.md:783:acceptance checks says how many (`acceptance: 2`), and once a factory landing has run them, how its
    docs/REFERENCE.md:784:last run went (`acceptance: 2, passed`).
    docs/REFERENCE.md:825:is landing shows the landing's track instead (its acceptance checks or cases, then ship, rebase,
    docs/REFERENCE.md:826:resolving, stacking or waiting, gate, acceptance run again after the commit, review, arbitrate,
    docs/REFERENCE.md:929:A change may keep its **acceptance checks** in `.sdlc/work/NNN-slug/checks.md`: proof that only a
    docs/REFERENCE.md:993:the nits its diff touches, the issues on its `closes:` line, its acceptance checks, its earlier
    docs/REFERENCE.md:1900:`ready_wait` by what it waited on, as five fields right after it: `wait_checks` (its acceptance

### Call 8

Command:
    grep -rn "accept_stops\|acceptance step\|accept stops\|accept steps" scripts docs tests guide skills
Exit: 0
Output:
    scripts/retro.py:1229:    bisections, base moves, accept stops and conflicts, over the changes a factory landing made;
    scripts/retro.py:1300:            "accept_stops": {
    scripts/retro.py:2218:    the landing's gates, ejections, bisections, base moves, accept stops and conflicts, each with
    scripts/retro.py:2248:        f"- Accept stops: {land['accept_stops']['total']} "
    scripts/retro.py:2249:        f"({_num(land['accept_stops']['per_change'])} per change), in "
    scripts/retro.py:2250:        f"{land['accept_stops']['changes']} of {n}.",
    docs/RETRO-SCORECARD.md:157:  landing's events: `pipeline.landing`'s gates, ejections, bisections, base moves, accept stops
    docs/REFERENCE.md:1578:any; `accept_stops`, the attempts in `build/land-accept.md`, each a stop for the person, with
    tests/test_retro.py:4406:    above 1, counted once though two changes' records name it), base moves, accept stops and
    tests/test_retro.py:4440:    assert landing["accept_stops"] == {"total": 2, "changes": 1, "per_change": 1.0}
    tests/test_retro.py:4679:def test_bisections_and_accept_stops_carry_per_change_null_over_none(tmp_path: Path) -> None:
    tests/test_retro.py:4685:    assert landing["accept_stops"] == {"total": 0, "changes": 0, "per_change": None}
    guide/review.md:56:- **acceptance**: the change's acceptance checks run. Ship: its acceptance step. Factory: the

### Call 9

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.py" <<'EOF'
    import json, subprocess, sys, tempfile
    from pathlib import Path
    wt = Path(sys.argv[1]); sys.path.insert(0, str(wt / "tests"))
    import test_land as t
    F = ["uv", "run", "--quiet", "--script", str(wt / "plugins/factory/scripts/factory.py")]
    def cli(cwd, *a):
        r = subprocess.run([*F, *a], cwd=cwd, capture_output=True, encoding="utf-8")
        print(f"--- {' '.join(a)} -> exit {r.returncode}")
        try:
            return json.loads(r.stdout)
        except ValueError:
            print(r.stdout[-1500:], r.stderr[-1500:]); return {}
    def pick(d, *k): print({x: d.get(x) for x in k})
    for label, cmd in (("pass", "grep -q two README.md"), ("held", "python3 -c pass")):
        print("=====", label)
        root = t._repo(Path(tempfile.mkdtemp(dir=sys.argv[2])))
        tree, folder = t._at_build(root, label, t.CHECKS.replace("true", cmd))
        pick(cli(tree, "verdicts", "001"), "next", "problems")
        pick(cli(tree, "precheck", "001"), "ran", "verdict", "held", "refusals")
        pick(cli(tree, "verdicts", "001"), "next", "problems")
        cli(tree, "stage", "001", "test")
        pick(cli(tree, "verdicts", "001"), "next", "problems")
        out = cli(root, "land-check")
        for c in out.get("batch", []): pick(c, "change", "checks", "signals")
        q = out.get("question") or ""
        i = q.find("its acceptance"); print("question clause:", q[i:i+80] if i >= 0 else q[:300])
        print("shown:", [l for l in (out.get("shown") or "").splitlines() if "grep" in l or "python3" in l])
        rec = folder / "build" / "land-accept.md"
        print(rec.read_text())
        print("attempts retro would count as accept_stops:", len(t.sdlc.factory_records.gate_attempts(rec)),
              "| land-step exists:", (folder / "runs/land-step.md").exists(),
              "| land-times exists:", (folder / "runs/land-times.jsonl").exists())
        if label == "pass":
            pick(cli(root, "train", "--begin", "--by", "person", "001"), "state", "refusals")
            pick(cli(root, "train", "--stop"), "state", "refusals")
            log = root / ".git" / "sdlc-factory-trains.jsonl"
            print(log.read_text() if log.is_file() else "no train log")
    EOF
    uv run --group dev python "$S/e2e.py" "$PWD" "$S"
Exit: 0
Output:
    {'ran': False, 'verdict': None, 'held': "It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names", 'refusals': None}
    --- verdicts 001 -> exit 0
    {'next': 'stop', 'problems': ['build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it cites can be checked']}
    --- stage 001 test -> exit 0
    --- verdicts 001 -> exit 0
    {'next': 'stop', 'problems': ['build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it cites can be checked']}
    --- land-check -> exit 0
    {'change': '001-held', 'checks': [{'name': 'It runs', 'command': 'python3 -c pass', 'passed': False}], 'signals': ['acceptance checks to run: 1']}
    question clause: its acceptance checks run as shown, and again as stacked, committed, stacked in
    shown: ['  - It runs: python3 -c pass']
    ACCEPT: HELD

    ## Attempt 1

    Held: It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names
    Build: 145a25c943df02af

    - held: It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names

    attempts retro would count as accept_stops: 1 | land-step exists: False | land-times exists: False

### Call 10

Command:
    cat > "<tmp>/tmp.HBzbx41LVA/train.py" <<'EOF'
    import subprocess, sys, tempfile
    from pathlib import Path
    wt = Path(sys.argv[1]); sys.path.insert(0, str(wt / "tests"))
    import test_land as t
    F = ["uv", "run", "--quiet", "--script", str(wt / "plugins/factory/scripts/factory.py")]
    def cli(cwd, *a):
        r = subprocess.run([*F, *a], cwd=cwd, capture_output=True, encoding="utf-8")
        print(f"--- {' '.join(a)} -> exit {r.returncode}\n{r.stdout[:600]}{r.stderr[-600:]}")
    root = t._repo(Path(tempfile.mkdtemp(dir=sys.argv[2])))
    tree, folder = t._at_build(root, "trained")
    cli(tree, "precheck", "001")
    cli(tree, "stage", "001", "test")
    cli(root, "train", "--begin", "001", "--by", "person")
    cli(root, "train", "--stop")
    log = root / ".git" / "sdlc-factory-trains.jsonl"
    print(log.read_text() if log.is_file() else "no train log")
    EOF
    uv run --group dev python <tmp>/tmp.HBzbx41LVA/train.py "$PWD" <tmp>/tmp.HBzbx41LVA
Exit: 0
Output:
      "base": "main",
      "tip": "0e6622aa9c34ec12fbbaab73c08a48629ca4e8aa"
    }

    --- train --stop -> exit 0
    {
      "state": "stopped",
      "reason": "the train was stopped",
      "put_back": [
        {
          "change": "001-trained",
          "undo": null,
          "head": "0e6622aa9c34"
        }
      ],
      "problems": []
    }

    {"began": "2026-12-07T15:21:01Z"}
    {"began": "2026-12-07T15:21:01Z", "ended": "2026-12-07T15:21:02Z"}

### Call 11

Command:
    uv run --group dev pytest -q -n 4 tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_no_split_without_events_or_by_hand tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_train.py::test_train_begin_and_end_are_logged tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback tests/test_autopilot.py::test_autopilot_takes_precheck tests/test_autopilot.py::test_land_batch_skips_a_current_pass tests/test_factory_depth.py::test_build_question_names_the_precheck
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 5.28s

### Call 12

Command:
    grep -n -B2 -A3 "accept_stops" docs/REFERENCE.md; git status --short | head -40
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/

### Call 13

Command:
    rm -rf <tmp>/tmp.HBzbx41LVA
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: be13c1df-6a0a-4bab-9031-874a97294f8c
Task: mend

### Call 1

Command:
    ls .sdlc/work/308-ready-wait-cleared .sdlc/work/308-ready-wait-cleared/build .sdlc/work/308-ready-wait-cleared/reviews/round-1; git status --short; git log --oneline -5; git diff main...HEAD --stat
Exit: 0
Output:
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/
    57d2a31f Update 2026-11-22-26
    cc1d17bc Retire 2026-11-21-7, 2026-12-04-61
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32

### Call 2

Command:
    git diff -- plugins scripts
Exit: 0
Output:
    <persisted-output>
    Output too large (51.9KB). Full output saved to: <home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/be13c1df-6a0a-4bab-9031-874a97294f8c/tool-results/bhl4t0xau.txt

    Preview (first 2KB):
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 2e7aad03..ffe65600 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -409,6 +409,7 @@ in `/sdlc:status`.
     | `spec` | `plan` or `design` | your yes to the upgraded change's spec | you |
     | `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
     | `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again | `AGENT_TIMEOUT` |
    +| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read-only list, else held, an att
     | `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in | the next step taken: the loop names it until it runs |
     | `done` | `test` | nothing: the run has handed the change back | terminal |
     | `stop` | `build` | its way: `ship` after an agent's commit, read it and ship it by hand; `mend`, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies; `reask` once that mend is used, your rerun, w
    @@ -868,7 +869,7 @@ so the next change to these defaults can be decided from a window of runs.
     stage allows the step, where `HEAD` was, what verdict each review holds, the arbiter's
    ...
    </persisted-output>

### Call 3

Command:
    ls .sdlc/work/308-ready-wait-cleared/checks.md; grep -n "def _repo\|def _at_build\|^CHECKS\|def test_.*precheck\|def test_.*ready\|def test_.*split\|def test_.*cleared" tests/test_land.py tests/test_archive.py tests/test_metrics.py tests/test_retro.py tests/test_train.py
Exit: 0
Output:
    tests/test_land.py:1986:def test_precheck_holds_a_check_off_the_list(tmp_path, capsys) -> None:
    tests/test_land.py:2008:def test_precheck_refuses_outside_stage_build(tmp_path, capsys) -> None:
    tests/test_land.py:2062:def test_a_failed_held_or_stale_precheck_lands_as_today(tmp_path, capsys, how) -> None:
    tests/test_land.py:4062:def test_a_fix_already_made_goes_on_without_a_commit(tmp_path, capsys) -> None:
    tests/test_land.py:4079:def test_a_fix_already_made_is_still_a_signal(tmp_path, capsys) -> None:
    tests/test_land.py:4498:def test_land_check_shows_how_each_reason_was_cleared(tmp_path, capsys) -> None:
    tests/test_train.py:314:def _repo(tmp_path: Path, check: str | None = None) -> Path:
    tests/test_train.py:2679:def test_a_train_fix_already_made_goes_on_to_the_gate(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3269:CHECKS_HEAD = "# Checks\n\n> Acceptance checks.\n"
    tests/test_metrics.py:258:def test_a_turn_longer_than_its_stage_is_split_across_the_segments(tmp_path: Path) -> None:
    tests/test_metrics.py:1502:def test_a_cleared_escalation_still_measures_as_escalate(tmp_path: Path) -> None:
    tests/test_metrics.py:1907:def test_without_a_landing_ready_waits_until_close() -> None:
    tests/test_metrics.py:1962:def test_ready_split_parts_sum_to_ready_wait() -> None:
    tests/test_metrics.py:1986:def test_lead_trailer_writes_the_split_after_ready_wait() -> None:
    tests/test_retro.py:71:def _repo(tmp_path: Path) -> Path:
    tests/test_retro.py:566:def test_escape_rate_is_split_by_the_introducing_change_s_way(tmp_path: Path) -> None:
    tests/test_retro.py:810:def test_retro_commit_refuses_a_report_already_there(tmp_path: Path, capsys) -> None:
    tests/test_retro.py:2564:def test_review_sources_split_ship_from_the_agents(tmp_path: Path) -> None:
    tests/test_retro.py:2836:def test_ready_causes_share_only_changes_with_the_split() -> None:
    tests/test_retro.py:4958:def _report(root: Path) -> str:

### Call 4

Command:
    S=$(mktemp -d /tmp/behaviour308.XXXXXX) && echo "$S" && cat > "$S/e2e.py" <<'EOF'
    import json, subprocess, sys, tempfile
    from pathlib import Path
    wt = Path(sys.argv[1]); sys.path.insert(0, str(wt / "tests"))
    import test_land as t
    F = ["uv", "run", "--quiet", "--script", str(wt / "plugins/factory/scripts/factory.py")]
    def cli(cwd, *a):
        r = subprocess.run([*F, *a], cwd=cwd, capture_output=True, encoding="utf-8")
        print(f"--- {' '.join(a)} -> exit {r.returncode}")
        try:
            return json.loads(r.stdout)
        except ValueError:
            print(r.stdout[-1500:], r.stderr[-1500:]); return {}
    def pick(d, *k): print({x: d.get(x) for x in k})
    for label, cmd in (("pass", "grep -q two README.md"), ("held", "python3 -c pass")):
        print("=====", label)
        root = t._repo(Path(tempfile.mkdtemp(dir=sys.argv[2])))
        tree, folder = t._at_build(root, label, t.CHECKS.replace("true", cmd))
        pick(cli(tree, "verdicts", "001"), "next", "problems")
        pick(cli(tree, "precheck", "001"), "ran", "verdict", "held", "refusals")
        pick(cli(tree, "verdicts", "001"), "next", "problems")
        cli(tree, "stage", "001", "test")
        pick(cli(tree, "verdicts", "001"), "next", "problems")
        out = cli(root, "land-check")
        for c in out.get("batch", []): pick(c, "change", "checks", "signals")
        q = out.get("question") or ""
        i = q.find("its acceptance"); print("question clause:", q[i:i+80] if i >= 0 else q[:300])
        print("shown:", [l for l in (out.get("shown") or "").splitlines() if "grep" in l or "python3" in l or "passed" in l])
        rec = folder / "build" / "land-accept.md"
        print(rec.read_text())
        print("attempts retro would count as accept_stops:", len(t.sdlc.factory_records.gate_attempts(rec)),
              "| land-step exists:", (folder / "runs/land-step.md").exists(),
              "| land-times exists:", (folder / "runs/land-times.jsonl").exists())
        if label == "pass":
            pick(cli(root, "train", "--begin", "001", "--by", "person"), "state", "refusals")
            pick(cli(root, "train", "--stop"), "state", "refusals")
            log = root / ".git" / "sdlc-factory-trains.jsonl"
            print(log.read_text() if log.is_file() else "no train log")
    EOF
Exit: 0
Output:
    /tmp/behaviour308.xwDEJu

### Call 5

Command:
    uv run --group dev python /tmp/behaviour308.xwDEJu/e2e.py "$PWD" /tmp/behaviour308.xwDEJu
Exit: 0
Output:
    {'ran': False, 'verdict': None, 'held': "It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names", 'refusals': None}
    --- verdicts 001 -> exit 0
    {'next': 'stop', 'problems': ['build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it cites can be checked']}
    --- stage 001 test -> exit 0
    --- verdicts 001 -> exit 0
    {'next': 'stop', 'problems': ['build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it cites can be checked']}
    --- land-check -> exit 0
    {'change': '001-held', 'checks': [{'name': 'It runs', 'command': 'python3 -c pass', 'passed': False}], 'signals': ['acceptance checks to run: 1']}
    question clause: its acceptance checks run as shown, and again as stacked, committed, stacked in
    shown: ['  - It runs: python3 -c pass']
    ACCEPT: HELD

    ## Attempt 1

    Held: It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names
    Build: 145a25c943df02af

    - held: It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names

    attempts retro would count as accept_stops: 1 | land-step exists: False | land-times exists: False

### Call 6

Command:
    uv run --group dev pytest -q -n 4 tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_no_split_without_events_or_by_hand tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_train.py::test_train_begin_and_end_are_logged tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback tests/test_autopilot.py::test_autopilot_takes_precheck tests/test_autopilot.py::test_land_batch_skips_a_current_pass tests/test_factory_depth.py::test_build_question_names_the_precheck
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 5.42s

### Call 7

Command:
    grep -rn "accept_stops\|acceptance step\|accept stops\|accept steps\|Accept stops" scripts docs tests guide skills
Exit: 0
Output:
    scripts/retro.py:1229:    bisections, base moves, accept stops and conflicts, over the changes a factory landing made;
    scripts/retro.py:1300:            "accept_stops": {
    scripts/retro.py:2218:    the landing's gates, ejections, bisections, base moves, accept stops and conflicts, each with
    scripts/retro.py:2248:        f"- Accept stops: {land['accept_stops']['total']} "
    scripts/retro.py:2249:        f"({_num(land['accept_stops']['per_change'])} per change), in "
    scripts/retro.py:2250:        f"{land['accept_stops']['changes']} of {n}.",
    docs/REFERENCE.md:1578:any; `accept_stops`, the attempts in `build/land-accept.md`, each a stop for the person, with
    docs/RETRO-SCORECARD.md:157:  landing's events: `pipeline.landing`'s gates, ejections, bisections, base moves, accept stops
    tests/test_retro.py:4406:    above 1, counted once though two changes' records name it), base moves, accept stops and
    tests/test_retro.py:4440:    assert landing["accept_stops"] == {"total": 2, "changes": 1, "per_change": 1.0}
    tests/test_retro.py:4679:def test_bisections_and_accept_stops_carry_per_change_null_over_none(tmp_path: Path) -> None:
    tests/test_retro.py:4685:    assert landing["accept_stops"] == {"total": 0, "changes": 0, "per_change": None}
    tests/test_retro.py:5014:    for label in ("Landing gates:", "Ejections:", "Bisections:", "Base moves:", "Accept stops:"):
    guide/review.md:56:- **acceptance**: the change's acceptance checks run. Ship: its acceptance step. Factory: the

### Call 8

Command:
    grep -n "land-accept\|LAND_ACCEPT\|def gate_attempts\|accepts" scripts/factory_records.py scripts/retro.py; sed -n 1285,1315p scripts/retro.py; sed -n 1574,1582p docs/REFERENCE.md; git diff -- scripts/factory_records.py scripts/retro.py
Exit: 0
Output:
         measured = {id(c) for c, _ in led}
         return {
             "measured": len(led), "unmeasured": len(changes) - len(led), "groups": rows,
    -        "ways": ways, "shares": shares,
    +        "ways": ways, "shares": shares, "ready_causes": causes,
             **_coverage(changes, lambda c: id(c) in measured, _lead_why),
         }  # fmt: skip

    @@ -1519,6 +1539,11 @@ def _lead_text(lead: dict) -> str:
             for k, v in lead["shares"].items()
         ]
         text = f"\n\nLead time's shares: {', '.join(said)}." if said else ""
    +    causes = lead.get("ready_causes") or {}
    +    if causes:
    +        n = next(iter(causes.values()))["changes"]
    +        by = ", ".join(f"{READY_NAMES[k]} {round(v['share'] * 100)}%" for k, v in causes.items())
    +        text += f" Ready and waiting by cause (of {n}): {by}."
         n = lead["unmeasured"]
         if n:
             text += f" {n} change{' has' if n == 1 else 's have'} no lead time recorded."

### Call 9

Command:
    git status --short .sdlc && ls .sdlc/work/308-ready-wait-cleared
Exit: 0
Output:
    ?? .sdlc/work/308-ready-wait-cleared/
    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

