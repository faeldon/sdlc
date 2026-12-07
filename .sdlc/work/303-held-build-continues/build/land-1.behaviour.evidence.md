# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6c510c4b-acab-4c94-b527-60777f55dd14
Task: land-review

### Call 1

Command:
    git status --short; git log --oneline bddbcc161418182b22ae506f8db92312e806ee03..HEAD; git diff --stat bddbcc161418182b22ae506f8db92312e806ee03...HEAD; ls .sdlc/work/303-held-build-continues .sdlc/work/303-held-build-continues/build .sdlc/work/303-held-build-continues/reviews/*
Exit: 0
Output:
    verified.md

    .sdlc/work/303-held-build-continues/reviews/round-3:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    ui.md
    ux.md
    verified.md

    .sdlc/work/303-held-build-continues/reviews/round-4:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    ui.md
    ux.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/303-held-build-continues/.sdlc/work/303-held-build-continues && cat intent.md spec.md
Exit: 0
Output:
    - **Reading every existing hold as an approval.** The holds made since 291 were answered to a question saying "starts no agent". Reading them as approving would spend paid runs nobody approved. They stay plain (R4).
    - **Hashing the question text as the record of the run.** The question changes between hold and release for reasons that aren't the run: the spec clause goes once `write-spec` runs, and the waits clause goes once they land. The digest is ov
    - **Storing the approval in `intent.md`'s frontmatter.** It would be committed with the change and would add a frontmatter key a host reads (Always Tier 2 on its own). Agents run in that tree. `runs/held.md` is already the hold's record, an
    - **A skill-side loop to wait for the close.** Bash loops can't be covered by an `allowed-tools` rule. `hold --wait` follows `park --wait`'s shape.
    - **Having `sdlc.py close` report released holds.** Core would have to judge factory approvals. `status` and the board already show a released hold after any close, by hand or by train.
    - **Approving the build behind a spec drafted after the hold.** It would build on a spec no one read, which only autopilot may do.

    ## Verification

    Run from the change's worktree:

    ```bash
    ./check.sh
    uv run --group dev pytest -q tests/test_factory.py tests/test_land.py tests/test_train.py tests/test_modules.py tests/test_skills.py -n auto
    uv run --group dev pytest -q -m portable
    ```

    Healthy output: ruff and the formatter report nothing, pytest is all green (the new tests named in R1–R13 among them), and `claude plugin validate --strict` passes.

    The person's own check, a paid run: in a supervisor session, hold a small change on an open one with `yes, build once <n> land`. See `/sdlc:status` read `waits on <n> to land, then builds on its approved run`. Land the waited-on change with

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/303-held-build-continues/.sdlc/work/303-held-build-continues && cat build/land-1.md conflicts.md decisions.md runs/land-step.md runs/land-times.jsonl runs/land-resolution runs/land-resolved; ls ../303-held-build-continues/runs; head -20 build/round-4.gate.md; cat decision.md reviews/round-4/behaviour.md; ls checks.md
Exit: 1
Output:
    - **A same-code change opened while the question was up (291):**
      - The record said `SEEN: 289` alone.
      - After 288 closed, `hold --wait` gave `starts: false`, naming 291 as a new wait the yes didn't weigh.
      - `hold --release` refused for the same reason.
      - `start` then spent the yes (`released.voided`) and asked a new question that offered a hold on 291.
    - **Mixed wait with no newcomer:**
      - The change held on 292, with 289 still overlapping as one the train absorbs.
      - After 292 closed, `hold --wait` and `start` gave `starts: true`.
      - `hold --release` spent the yes, and the next `start` gave `released: null`.
    - **`status`:** while waiting, it read `waits on 288 to land, then builds on its approved run`.
    - **Closes in the scratch repo:** these were empty `Close <change>` commits, not a real ship and close. I ran no real train, so the landing's report rests on its named tests.
    - **Not run:** I started no agent session. The build skill's background wait and builder start are the person's paid check in the spec's Verification section.
    - **`checks.md`:** the change has none, so there is nothing to predict.
    - **Whole suite:** `build/round-4.gate.md` reads PASS, and I didn't rerun it. The 68 named hold tests passed.

    ## Evidence

    $ S=$(mktemp -d) && cp <tmp>/tmp.PyfRDKS2sJ/e2e.py $S/e2e.py && python3 -I $S/e2e.py $S "$PWD"
    $ uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_modules.py tests/test_skills.py -k "held_question_approves or run_digest or run_field
    ls: checks.md: No such file or directory

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/303-held-build-continues && git diff bddbcc161418182b22ae506f8db92312e806ee03...HEAD -- plugins/factory/scripts scripts tests/test_modules.py
Exit: 0
Output:
    +        if not path.is_file():
    +            return cfg, warnings
    +        text = path.read_text(encoding="utf-8")
         try:
    -        data = tomllib.loads(path.read_text(encoding="utf-8"))
    +        data = tomllib.loads(text)
         except tomllib.TOMLDecodeError as e:
             return cfg, [*warnings, f"{CONFIG_FILE} won't parse: {e}"]
         warnings += [f"unknown key {key}" for key in data if key not in DEFAULTS]
    @@ -1482,6 +1485,38 @@ def _docs_round_can(start: dict) -> bool:
         return start["light"]["rounds"] < start["rounds"]


    +# The fields of a run a build's yes approves, as its question and preview name them (303 R2): with
    +# the base branch's `[commands] check` and `[review] sensitive`, `run_digest()` hashes them.
    +RUN_KEYS = ("tier", "reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui")
    +
    +
    ...
    </persisted-output>

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/303-held-build-continues && git diff bddbcc161418182b22ae506f8db92312e806ee03...HEAD -- plugins/factory/skills plugins/factory/README.md docs AGENTS.md
Exit: 0
Output:
     **For a seed, first open the change** the yes approved:

    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index db32653f..592fae22 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -360,6 +360,12 @@ cases' score or why they were skipped (run before any stack), each undone item's
     where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
     what was pushed, or that nothing was, and that nothing was tagged.

    +Then each hold the landing released, from the loop's `released`, naming the change: each open
    +change held on one that closed here, with nothing left to wait on. A plain hold (`approves`
    +null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
    +in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
    +whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks.
    +
     ## Out of scope

     - A change built by hand: `/sdlc:ship` and `/sdlc:close`.

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/303-held-build-continues && grep -n "def _host\|def host\|def _hold\|def _open\|def _close\|def test_.*hold\|def test_a_release\|def _run_start\|^def _factory\|^def _start\|def _git\|def _change" tests/test_factory.py | head -80
Exit: 0
Output:
    467:def test_hold_refuses(tmp_path, capsys, monkeypatch, case) -> None:
    531:def test_an_approving_hold_records_its_run_and_is_vouched(tmp_path, capsys, monkeypatch) -> None:
    557:def test_a_hold_from_before_asks_again(tmp_path, capsys) -> None:
    785:def test_a_hold_is_offered_only_for_the_same_code(tmp_path, capsys) -> None:
    837:def test_a_deleted_or_unread_path_holds(tmp_path, capsys) -> None:
    884:def test_a_mixed_wait_holds_only_on_the_same_code(tmp_path, capsys) -> None:
    910:def test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed(tmp_path, capsys) -> None:
    947:def test_the_hold_rule_is_stated_where_it_is_read() -> None:
    974:def test_a_released_hold_starts_only_when_nothing_changed(tmp_path, capsys, case) -> None:
    1023:def test_a_release_is_spent_once(tmp_path, capsys) -> None:
    1091:def test_hold_wait_returns_when_the_last_wait_closes(tmp_path, capsys, monkeypatch) -> None:
    1112:def test_hold_wait_returns_when_the_folder_goes(tmp_path, capsys, monkeypatch) -> None:
    1125:def test_hold_wait_returns_when_the_change_moves_on(tmp_path, capsys, monkeypatch) -> None:
    1140:def test_hold_wait_returns_at_its_bound_still_waiting(tmp_path, capsys, monkeypatch) -> None:
    1162:def test_the_build_skill_starts_a_released_hold_without_asking() -> None:
    1173:def test_the_land_skill_reports_released_holds() -> None:
    1182:def test_the_docs_name_the_approving_hold() -> None:
    1219:def test_a_mixed_wait_releases_once_the_holding_change_closes(tmp_path, capsys) -> None:
    1297:def test_a_hold_past_where_it_stands_never_releases(tmp_path, capsys) -> None:
    1320:def test_the_build_skill_waits_out_a_hold_in_the_open() -> None:

### Call 7

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.py" <<'EOF'
    import json, subprocess, sys
    from pathlib import Path

    S, PLUGIN = Path(sys.argv[1]), Path(sys.argv[2])
    ROOT = S / "host"
    FACTORY = PLUGIN / "plugins/factory/scripts/factory.py"
    CORE = PLUGIN / "scripts/sdlc.py"


    def write(p, text):
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")


    def git(cwd, *a):
        subprocess.run(["git", "-C", str(cwd), *a], check=True, capture_output=True)


    def run(script, cwd, *a):
        r = subprocess.run(["uv", "run", "--quiet", "--script", str(script), *a], cwd=cwd,
                           capture_output=True, encoding="utf-8", timeout=90)
        return r.returncode, r.stdout, r.stderr


    def f(cwd, *a):
        code, out, err = run(FACTORY, cwd, *a)
        try:
            return code, json.loads(out)
        except ValueError:
            return code, {"stdout": out, "stderr": err}


    def opened(name, stage="plan", depends=""):
        tree = ROOT / ".claude/worktrees" / name
        git(ROOT, "worktree", "add", "-q", "-b", name, str(tree), "main")
        ident, slug = name.split("-", 1)
        write(tree / ".sdlc/work" / name / "intent.md",
              f"---\nid: {ident}\nslug: {slug}\ntier: 1\nimpact: patch\nstage: {stage}\n"
              f"depends_on: [{depends}]\n---\n\n# {ident} — {slug}\n\n## Problem\n\nReal prose.\n")
        git(tree, "add", "-A")
        git(tree, "commit", "-q", "-m", f"wip {name}")
        return tree


    def status_lines(ident):
        code, out, err = run(CORE, ROOT, "status")
        lines = out.splitlines()
        for i, line in enumerate(lines):
            if ident in line:
                print("   status:", *lines[i:i + 3], sep="\n     ")
                return
        print("   status exit", code, out[-1500:], err[-1500:])


    def show(label, code, out, *keys):
        print(f"== {label}: exit {code}", json.dumps({k: out.get(k) for k in keys} if keys else out))


    write(ROOT / ".sdlc/config.toml", '[commands]\ncheck = "true"\n')
    write(ROOT / ".sdlc/factory.toml", "rounds = 3\n")
    write(ROOT / ".gitignore", ".claude/worktrees/\n")
    git(ROOT, "init", "-q", "-b", "main")
    git(ROOT, "config", "user.name", "t")
    git(ROOT, "config", "user.email", "t@example.com")
    git(ROOT, "add", "-A")
    git(ROOT, "commit", "-q", "-m", "init")

    opened("288-first-wait", "build")
    a = opened("008-reopen-drafts", depends="288")
    c, o = f(a, "start", "008", "--for", "build")
    hold = o.get("hold") or {}
    show("start while waiting", c, o, "hold", "released", "refusals")
    print("   question:", o.get("question"))
    c, o = f(a, "hold", "008", "--on", "288", "--approves", "build", "--run", "0" * 64)
    show("hold with a stale digest", c, o)
    c, o = f(a, "hold", "008", "--on", "288", "--approves", hold["approves"], "--run", hold["run"])
    show("approving hold", c, o)
    record = a / ".sdlc/work/008-reopen-drafts/runs/held.md"
    print(record.read_text())
    status_lines("008-reopen-drafts")
    c, o = f(a, "hold", "008", "--release")
    show("release while waiting", c, o, "refusals")
    git(ROOT, "commit", "-q", "--allow-empty", "-m", "Close 288-first-wait")
    c, o = f(a, "hold", "008", "--wait")
    show("wait after close", c, o)
    status_lines("008-reopen-drafts")
    c, o = f(a, "start", "008", "--for", "build")
    show("start after close", c, o, "released", "refusals")
    c, o = f(a, "hold", "008", "--release")
    show("release", c, o)
    c, o = f(a, "hold", "008", "--release")
    show("second release", c, o)
    c, o = f(a, "start", "008", "--for", "build")
    show("start after release", c, o, "released", "refusals")

    opened("290-second-wait", "build")
    b = opened("009-keep-drafts", depends="290")
    c, o = f(b, "start", "009", "--for", "build")
    h = o["hold"]
    c, o = f(b, "hold", "009", "--on", "290", "--approves", "build", "--run", h["run"])
    show("second approving hold", c, o)
    write(ROOT / ".sdlc/factory.toml", "rounds = 2\n")
    git(ROOT, "commit", "-q", "-am", "fewer rounds")
    git(ROOT, "commit", "-q", "--allow-empty", "-m", "Close 290-second-wait")
    c, o = f(b, "start", "009", "--for", "build")
    show("start after config change", c, o, "released", "refusals")
    write(ROOT / ".sdlc/factory.toml", "rounds = 3\n")
    git(ROOT, "commit", "-q", "-am", "rounds back")
    c, o = f(b, "start", "009", "--for", "build")
    show("start after config restored", c, o, "released", "refusals")

    opened("292-third-wait", "build")
    p = opened("010-list-drafts", depends="292")
    c, o = f(p, "start", "010", "--for", "build")
    print("   plain answer:", o["hold"]["plain"])
    c, o = f(p, "hold", "010", "--on", "292")
    show("plain hold", c, o)
    git(ROOT, "commit", "-q", "--allow-empty", "-m", "Close 292-third-wait")
    c, o = f(p, "start", "010", "--for", "build")
    show("start after plain hold", c, o, "released", "hold", "refusals")
    status_lines("010-list-drafts")
    EOF
    python3 -I "$S/e2e.py" "$S" "$PWD"
Exit: 0
Output:
    == release while waiting: exit 1 {"refusals": ["still waits on 288"]}
    == wait after close: exit 0 {"change": "008-reopen-drafts", "released": {"approves": "build", "on": ["288"], "since": "2026-12-07T23:47:26Z", "starts": true, "why": []}}
       status:
             ⚠  .claude/worktrees/008-reopen-drafts/.sdlc/work/008-reopen-drafts: missing created:
             ⚠  .claude/worktrees/008-reopen-drafts/.sdlc/work/008-reopen-drafts: missing updated:
             ⚠  .claude/worktrees/288-first-wait/.sdlc/work/288-first-wait: missing created:
    == start after close: exit 0 {"released": {"approves": "build", "on": ["288"], "since": "2026-12-07T23:47:26Z", "starts": true, "why": []}, "refusals": []}
    == release: exit 0 {"change": "008-reopen-drafts", "approves": "build", "on": ["288"], "released": "2026-12-07T23:47:30Z"}
    == second release: exit 1 {"change": "008-reopen-drafts", "released": {"approves": "build", "on": ["288"], "since": "2026-12-07T23:47:26Z", "starts": false, "why": ["its yes was spent: released 2026-12-07T23:47:30Z"]}, "refusals": ["its yes
    == start after release: exit 0 {"released": null, "refusals": []}
    == second approving hold: exit 0 {"change": "009-keep-drafts", "refusals": [], "depends_on": ["290"], "held": ".sdlc/work/009-keep-drafts/runs/held.md", "approves": "build"}
    == start after config change: exit 0 {"released": {"approves": "build", "on": ["290"], "since": "2026-12-07T23:47:31Z", "starts": false, "why": ["the run the yes approved is not the run that would start now: the base branch's factory config
    == start after config restored: exit 0 {"released": null, "refusals": []}
       plain answer: hold until 292 land, then ask me
    == plain hold: exit 0 {"change": "010-list-drafts", "refusals": [], "depends_on": ["292"], "held": ".sdlc/work/010-list-drafts/runs/held.md", "approves": null}
    == start after plain hold: exit 0 {"released": null, "hold": null, "refusals": []}
       status:
             ⚠  .claude/worktrees/010-list-drafts/.sdlc/work/010-list-drafts: missing created:
             ⚠  .claude/worktrees/010-list-drafts/.sdlc/work/010-list-drafts: missing updated:
             ⚠  .claude/worktrees/288-first-wait/.sdlc/work/288-first-wait: missing created:

### Call 8

Command:
    S=<tmp>/tmp.q1ZcONDO4o && cat > "$S/status.py" <<'EOF'
    import subprocess, sys
    from pathlib import Path

    S, PLUGIN = Path(sys.argv[1]), Path(sys.argv[2])
    ROOT = S / "host"


    def sh(*a, cwd=ROOT):
        return subprocess.run(a, cwd=cwd, capture_output=True, encoding="utf-8", timeout=90, check=True).stdout


    def script(rel, cwd, *a):
        return sh("uv", "run", "--quiet", "--script", str(PLUGIN / rel), *a, cwd=cwd)


    def opened(name, stage, depends=""):
        tree = ROOT / ".claude/worktrees" / name
        sh("git", "worktree", "add", "-q", "-b", name, str(tree), "main")
        ident, slug = name.split("-", 1)
        p = tree / ".sdlc/work" / name / "intent.md"
        p.parent.mkdir(parents=True)
        p.write_text(f"---\nid: {ident}\nslug: {slug}\ntier: 1\nimpact: patch\nstage: {stage}\ncreated: 2026-12-08\n"
                     f"updated: 2026-12-08\ndepends_on: [{depends}]\n---\n\n# {ident} — {slug}\n\n## Problem\n\nReal prose.\n",
                     encoding="utf-8")
        sh("git", "add", "-A", cwd=tree)
        sh("git", "commit", "-q", "-m", f"wip {name}", cwd=tree)
        return tree


    def status(label):
        out = script("scripts/sdlc.py", ROOT, "status")
        print("==", label)
        print("\n".join(x for x in out.splitlines() if "⚠" not in x))


    import json
    opened("294-fourth-wait", "build")
    t = opened("011-sort-drafts", "plan", "294")
    run = json.loads(script("plugins/factory/scripts/factory.py", t, "start", "011", "--for", "build"))["hold"]["run"]
    script("plugins/factory/scripts/factory.py", t, "hold", "011", "--on", "294", "--approves", "build", "--run", run)
    status("while waiting")
    sh("git", "commit", "-q", "--allow-empty", "-m", "Close 294-fourth-wait")
    status("after the close")
    EOF
    python3 -I "$S/status.py" "$S" "$PWD"
Exit: 0
Output:
                                  008 — reopen-drafts
                                  → waits on 288 to land, then /sdlc-factory:build 008
                                  needs you: fix: missing created:, fix: missing updated:
        009  T1 plan        ?  keep-drafts                  intent  · behind main by 5: /sdlc:ship brings it up to date  · touched 0m ago  · waits on 290
                                  009 — keep-drafts
                                  → waits on 290 to land, then /sdlc-factory:build 009
                                  needs you: fix: missing created:, fix: missing updated:
        010  T1 plan        ?  list-drafts                  intent  · behind main by 2: /sdlc:ship brings it up to date  · touched 0m ago  · waits on 292
                                  010 — list-drafts
                                  → waits on 292 to land, then /sdlc-factory:build 010
                                  needs you: fix: missing created:, fix: missing updated:
        288  T1 build       ?  first-wait                   intent  · behind main by 6: /sdlc:ship brings it up to date  · touched 0m ago
                                  288 — first-wait
                                  needs you: fix: missing created:, fix: missing updated:
        290  T1 build       ?  second-wait                  intent  · behind main by 5: /sdlc:ship brings it up to date  · touched 0m ago
                                  290 — second-wait
                                  needs you: fix: missing created:, fix: missing updated:
        292  T1 build       ?  third-wait                   intent  · behind main by 2: /sdlc:ship brings it up to date  · touched 0m ago
                                  292 — third-wait
                                  needs you: fix: missing created:, fix: missing updated:

### Call 9

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_modules.py tests/test_skills.py -k "held or hold or released or release_is_spent or run_digest or run_fields or seen_names or approving or land_skill_reports or record_is_one_name or record_names"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 49%]
    ........................................................................ [ 99%]
    .                                                                        [100%]
    145 passed in 26.24s

### Call 10

Command:
    git -C <tmp>/tmp.q1ZcONDO4o/host worktree remove --force .claude/worktrees/294-fourth-wait && git -C <tmp>/tmp.q1ZcONDO4o/host branch -q -D 294-fourth-wait
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --quiet --script "$PWD"/scripts/sdlc.py --help >/dev/null; S=<tmp>/tmp.q1ZcONDO4o; W="$PWD"; cd "$S/host" && uv run --quiet --script "$W"/scripts/sdlc.py status
Exit: 0
Output:
                                  → waits on 288 to land, then /sdlc-factory:build 008
                                  needs you: fix: missing created:, fix: missing updated:
        009  T1 plan        ?  keep-drafts                  intent  · behind main by 5: /sdlc:ship brings it up to date  · touched 0m ago  · waits on 290
                                  009 — keep-drafts
                                  → waits on 290 to land, then /sdlc-factory:build 009
                                  needs you: fix: missing created:, fix: missing updated:
        010  T1 plan        ?  list-drafts                  intent  · behind main by 2: /sdlc:ship brings it up to date  · touched 0m ago  · waits on 292
                                  010 — list-drafts
                                  → waits on 292 to land, then /sdlc-factory:build 010
                                  needs you: fix: missing created:, fix: missing updated:
        288  T1 build       ?  first-wait                   intent  · behind main by 6: /sdlc:ship brings it up to date  · touched 0m ago
                                  288 — first-wait
                                  needs you: fix: missing created:, fix: missing updated:
        290  T1 build       ?  second-wait                  intent  · behind main by 5: /sdlc:ship brings it up to date  · touched 0m ago
                                  290 — second-wait
                                  needs you: fix: missing created:, fix: missing updated:
        292  T1 build       ?  third-wait                   intent  · behind main by 2: /sdlc:ship brings it up to date  · touched 0m ago
                                  292 — third-wait
                                  needs you: fix: missing created:, fix: missing updated:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 12

Command:
    S=<tmp>/tmp.q1ZcONDO4o; R=$(mktemp -d) && python3 -I $S/e2e.py $R "$PWD" && python3 -I $S/status.py $R "$PWD" && git -C $R/host worktree remove --force .claude/worktrees/294-fourth-wait && git -C $R/host branch -q -D 294-fourth-wait && W="$PWD" && cd $R/host && uv run --quiet --script "$W"/scripts/sdlc.py status
Exit: 0
Output:
                                  → waits on 288 to land, then /sdlc-factory:build 008
                                  needs you: fix: missing created:, fix: missing updated:
        009  T1 plan        ?  keep-drafts                  intent  · behind main by 5: /sdlc:ship brings it up to date  · touched 0m ago  · waits on 290
                                  009 — keep-drafts
                                  → waits on 290 to land, then /sdlc-factory:build 009
                                  needs you: fix: missing created:, fix: missing updated:
        010  T1 plan        ?  list-drafts                  intent  · behind main by 2: /sdlc:ship brings it up to date  · touched 0m ago  · waits on 292
                                  010 — list-drafts
                                  → waits on 292 to land, then /sdlc-factory:build 010
                                  needs you: fix: missing created:, fix: missing updated:
        288  T1 build       ?  first-wait                   intent  · behind main by 6: /sdlc:ship brings it up to date  · touched 0m ago
                                  288 — first-wait
                                  needs you: fix: missing created:, fix: missing updated:
        290  T1 build       ?  second-wait                  intent  · behind main by 5: /sdlc:ship brings it up to date  · touched 0m ago
                                  290 — second-wait
                                  needs you: fix: missing created:, fix: missing updated:
        292  T1 build       ?  third-wait                   intent  · behind main by 2: /sdlc:ship brings it up to date  · touched 0m ago
                                  292 — third-wait
                                  needs you: fix: missing created:, fix: missing updated:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 13

Command:
    uv run --group dev pytest -q -n 4 tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 69%]
    ...............................                                          [100%]
    103 passed in 13.97s

### Call 14

Command:
    git grep -n -E '^(<<<<<<<|>>>>>>>) ' -- plugins scripts tests docs AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

