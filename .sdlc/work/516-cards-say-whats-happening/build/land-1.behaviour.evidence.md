# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9c0d8b8f-6ae0-4fb9-b7bf-f4efb34d1c5e
Task: land-review

### Call 1

Command:
    cd .sdlc/work/516-cards-say-whats-happening; ls -R; cat intent.md spec.md checks.md decisions.md
Exit: 0
Output:
    serves: [O6]
    origin: host
    ---

    # 516 — The board's cards say what is really happening: a patch round in progress, and a deploy handed to the person

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Two of the board's cards say less, or something other, than what is going on, so the person reads a
    change as idle or failed when it is neither.

    - **A patch round shows no progress (2026-12-20-30).** The card's round track knows build rounds
      (`B<n>`) and landing rounds (`L<n>`) alone, so while a patch round's builder, gate and reviewers
      work, the card has no `→ now:` line (`scripts/board.html`'s `now-line`), and the only sign is the
      next-step text `scripts/board.py` gives a change at `stage: test` ("the factory is patching it, in
    ...
    </persisted-output>

### Call 2

Command:
    git diff 36e715d5ffe6876c76b7b2fd26dc9746f9faba42...HEAD --stat; cat .sdlc/work/516-cards-say-whats-happening/build/land-1*.md
Exit: 0
Output:
        ...                                                                      [100%]
        56 passed, 19 skipped in 6.38s

    Resolved the conflict in `tests/test_board.py`. The targeted tests pass.

    **What conflicted:** `test_rounds_are_labelled_b_and_landings_l`. 514 deleted it, because it read the page script as text, and replaced it with node-run tests. 516 had left it in and added one line, which asserted the `P<k>` label for a pat

    **What I kept**
    - **514's deletion:** the old test is gone, since a side that deletes a test is a deletion to keep. I removed the whole conflict block and kept the `@pytest.mark.portable` decorator that belongs to the next test, `test_the_page_labels_a_lan
    - **516's intent:** its `P` row labels are still covered by `test_a_patching_card_says_patching_now`, which runs `roundRows` under node. It asserts the labels `["B1","P1","P2","L1"]`, the `patching · <label>` line, and the "builds:" line. S
    - **Nothing from 513, 515 or 517 touched this region.**

    I noticed nothing else to flag.

    ## Evidence

    ```
    $ grep -c '^<<<<<<<\|^>>>>>>>' tests/test_board.py
    $ uv run --group dev pytest -q tests/test_board.py -k "patching or landing_card or page_labels" -n 2
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/.sdlc/work/516-cards-say-whats-happening; cat spec.md
Exit: 0
Output:
    - **`stopped` with a `handover: true` flag.** Every pinned reader would go on calling it `stopped`, so only the readers that remembered the flag would change their words. A state of its own makes every reader that words a deploy handle it,
    - **Reusing `[park] exit`.** A park is a busy resource the factory retries before a deadline. A handover is the person's step that nothing retries, so one shared code would make each look like the other. The intent rules this out.
    - **Bringing back `SDLC-OWED:` lines or a list of steps.** 488 removed both. One opt-in exit code plus one optional `command` reads far less, and the outcome never depends on the text.
    - **Reading the person's command from any line, or from the whole output.** It would be unbounded and would read lines close never keeps. The kept tails are already bounded and already shown to the person.
    - **Exit codes 2–255, as `[park] exit` allows.** 126 and 127 are the shell's "can't run", and 128 and above are its signals. Either one listed would turn a real failure into "waiting on you".
    - **Running `patch-verdicts` for the live step.** That is `factory.py`, which core never runs. It also runs the evidence checks and git, on every poll.
    - **A step file the patch round writes.** It would be a new record, which the factory would have to vouch for and keep in step. The round's own records already say how far it has got.
    - **Folding the patch round into `entry["progress"]`.** It would change `land_stop` and the landing track that `status` reads alike, so the card and `status` could disagree.
    - **Dropping the next-step text in favour of the P row (the subtraction).** The row says how far the round has got. The text is what the person does next, and today it says `/sdlc-factory:land` for a put-back change mid-patch, which is wron

    ## Verification

    - `./check.sh`: ruff, the format check, pytest, then `claude plugin validate --strict`, all passing, with no test collected as zero.
    - `uv run --group dev pytest -q tests/test_deploy.py tests/test_config_resolution.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_modules.py -n auto`: all pass. The new handover, patch-row
    - `uv run --quiet --script scripts/sdlc.py drift`: reports nothing. `sdlc.py config` shows `"land_deploy_handover": []`.
    - `uv run --quiet --script scripts/sdlc.py accept <NNN>`: the two `checks.md` sections pass.
    - The person's checks, not requirements:
      - On a scratch host, set `land_deploy = "sh deploy.sh {id}"` with a script that prints `{"command": "! make deploy -- {id}"}` and exits 77, and `land_deploy_handover = [77]`. Close a change, then look at the board: the card should read `d
      - Look at a card during a real patch round: `P1`, `→ now: patching · gate`, `P1 builds: D6`. This is the board's UI pass, at the person's prompt.

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/.sdlc/work/516-cards-say-whats-happening; cat checks.md decisions.md; cat build/round-1.gate.md | head -60; cat reviews/round-1/behaviour.md; ls build reviews/land-1
Exit: 0
Output:
      - **The supervisor reads a handover as the person's (R18): I expect it to pass.** In `orienting.md`, pick 1 holds "a deploy that stopped". Pick 2 holds "a deploy waiting on the person". Pick 1 does not contain "waiting on the person".
    - I did not run the whole suite, which is the gate's job.

    ## Evidence

    ```
    $ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_deploy.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_status.py -k "deploy or patch or waiting or round or precedence"
    $ uv run --group dev pytest -q -rs tests/test_board.py -k "patch or deploy or labelled"
    ```
    build:
    land-1.evidence.md
    land-1.md
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    reviews/land-1:

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/516-cards-say-whats-happening && uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_deploy.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_status.py tests/test_config_resolution.py tests/test_modules.py -k "deploy or patch or waiting or handover or handed or precedence or run_records or defines or nothing_gets" 2>&1 | tail -30
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................................................................ss...... [ 36%]
    .s...s.s.....sss..s.......sssssssss..s.................................. [ 72%]
    ........................................................                 [100%]
    181 passed, 19 skipped in 71.21s (0:01:11)

### Call 6

Command:
    sed -n 1,140p tests/test_adoption.py; grep -n "^def \|^class " tests/test_deploy.py | head -40
Exit: 0
Output:
    326:def test_a_waiting_deploy_lands_and_holds_the_next_close(tmp_path, capsys, monkeypatch) -> None:
    374:def test_a_change_cannot_turn_on_its_own_handover(tmp_path, capsys, monkeypatch) -> None:
    393:def test_a_hung_deploy_and_what_it_started_are_ended(tmp_path, capsys, monkeypatch) -> None:
    417:def _alive(pid: int) -> bool:
    431:def test_the_deploy_starts_in_a_group_of_its_own(tmp_path, monkeypatch, name) -> None:
    483:def test_a_refused_push_never_runs_the_deploy(tmp_path, capsys, monkeypatch) -> None:
    505:def test_a_deploy_that_cannot_start_is_stopped_with_why(tmp_path, capsys, monkeypatch, how) -> None:
    546:def _owe(root: Path, change: str, entry: dict | None) -> None:
    551:def _lock_file(root: Path, branch: str) -> Path:
    555:def _held(root: Path, branch: str):
    563:def _waits(tmp_path: Path) -> str:
    570:def test_the_lock_is_held_for_the_deploys_life(tmp_path, capsys, monkeypatch) -> None:
    597:def test_a_rerun_after_a_stop_before_the_deploy_runs_it_once(tmp_path, capsys, monkeypatch) -> None:
    613:def test_a_rerun_never_runs_a_started_deploy(tmp_path, capsys, monkeypatch) -> None:
    634:def test_a_deploy_another_close_started_in_the_gap_is_never_run(
    674:def test_a_rerun_beside_a_running_deploy_runs_nothing(tmp_path, capsys, monkeypatch) -> None:
    705:def test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing(
    727:def test_a_dropped_change_runs_no_deploy_and_is_never_refused(
    791:def test_each_deploy_line_says_only_what_happened(entry, running, said) -> None:
    805:def test_deploys_of_tries_the_lock_and_never_makes_one(tmp_path) -> None:

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py drift; uv run --quiet --script scripts/sdlc.py config | grep -n land_deploy
Exit: 0
Output:
          "guide": "<path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ]
          }
        }
      }
    }
    21:    "land_deploy": null,
    22:    "land_deploy_handover": []

### Call 8

Command:
    mkdir -p /tmp/beh516 && cat > /tmp/beh516/e2e.py <<'EOF'
    import os, subprocess, sys, tempfile, json, time, urllib.request
    from pathlib import Path
    clone = Path(sys.argv[1]); sys.path.insert(0, str(clone / "tests"))
    import intents
    S = str(clone / "scripts" / "sdlc.py")
    env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV",)} | {
        "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
    root = Path(tempfile.mkdtemp(dir="/tmp/beh516")) / "host"
    (root / ".sdlc").mkdir(parents=True)
    (root / "deploy.sh").write_text('echo ran >> ../deploy.log\necho "{\\"command\\": \\"touch ran-person-$1\\"}"\necho "task: failed" >&2\nexit 77\n')
    (root / ".sdlc/config.toml").write_text('[commands]\nland_deploy = "sh deploy.sh {id}"\nland_deploy_handover = [77]\n[git]\npush = []\n')
    (root / ".gitignore").write_text(".claude/worktrees/\n")
    def run(cwd, *a):
        p = subprocess.run(["uv", "run", "--quiet", "--script", S, *a], cwd=cwd, env=env, capture_output=True, text=True)
        print(f"--- {' '.join(a)} -> {p.returncode}")
        return p
    def git(cwd, *a): subprocess.run(["git", "-C", str(cwd), *a], env=env, check=True, capture_output=True)
    git(root, "init", "-q", "-b", "main"); git(root, "add", "-A"); git(root, "commit", "-qm", "init")
    def ship(n, slug):
        p = run(root, "new", slug, "--tier", "1", "--worktree"); assert p.returncode == 0, p.stderr
        tree = root / ".claude/worktrees" / f"{n}-{slug}"
        f = tree / ".sdlc/work" / f"{n}-{slug}" / "intent.md"
        f.write_text(intents.written(f.read_text()).replace("impact:\n", "impact: none\n", 1))
        (tree / f"{slug}.txt").write_text("x\n")
        p = run(tree, "ship", n, "--add", f"{slug}.txt"); assert p.returncode == 0, p.stdout + p.stderr
        git(tree, "commit", "-qm", f"ship {n}")
    ship("001", "one"); ship("002", "two")
    p = run(root, "close", "001"); r = json.loads(p.stdout); print(json.dumps({k: r.get(k) for k in ("done", "deploy")}, indent=1))
    p = run(root, "close", "001"); print(p.stdout[-600:])
    p = run(root, "close", "002"); print((p.stdout + p.stderr)[-900:])
    p = run(root, "status"); print(p.stdout[:1500])
    b = subprocess.Popen(["uv", "run", "--quiet", "--script", S, "board", "--port", "8799", "--no-open"], cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        for _ in range(40):
            try:
                state = json.load(urllib.request.urlopen("http://127.0.0.1:8799/state.json", timeout=2)); break
            except OSError:
                time.sleep(0.5)
        print(json.dumps(state, indent=1)[:2500])
    finally:
        b.terminate(); b.wait(timeout=10)
    p = run(root, "deployed", "001"); print(p.stdout)
    p = run(root, "status"); print(p.stdout[:600])
    print("deploy.log:", (root.parent / "deploy.log").read_text().split() if (root.parent / "deploy.log").exists() else list(root.rglob("deploy.log")))
    print("person command ran:", [str(x) for x in root.parent.rglob("ran-person*")])
    EOF
    grep -n "add_argument(\"--\(port\|no-open\|open\)" scripts/sdlc.py scripts/board.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py board --help
Exit: 0
Output:
    usage: sdlc.py board [-h] [--port PORT]

    options:
      -h, --help   show this help message and exit
      --port PORT

### Call 10

Command:
    sed -i '' 's/, "--no-open"//' /tmp/beh516/e2e.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --group dev python /tmp/beh516/e2e.py "$PWD"
Exit: 0
Output:
    ■ Ready: 0

    ■ Landing: 1
        002  two                          → /sdlc:close 002  (behind main by 2: rebase and ship again)

    ■ Unreleased: 1
        set release.version_files in .sdlc/config.toml to release them
        001  one                          ?

    ■ Setup: no record of the plugin version that set this repo up (now 2.1.0)  /sdlc:setup

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

    deploy.log: ['ran']
    person command ran: []

### Call 12

Command:
    grep -c land_deploy_handover docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/close/SKILL.md; for p in 'land_deploy_handover = [77]' '- `waiting`: it exited with a code' '`deploy · waiting on you`'; do tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF -- "$p"; done; tr -s '[:space:]' ' ' < AGENTS.md | grep -cF '`waiting` on an exit'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF '`waiting` on you'; tr -s '[:space:]' ' ' < skills/close/SKILL.md | grep -cF '`deploy.state` `waiting`'; grep -n "a deploy that stopped\|a deploy waiting on the person\|waiting on the person\|^[12]\. \|^\*\*To finish" plugins/factory/prompts/orienting.md
Exit: 0
Output:
    docs/REFERENCE.md:3
    AGENTS.md:1
    plugins/factory/README.md:1
    skills/close/SKILL.md:1
    1
    1
    1
    1
    1
    1
    57:1. The pipeline is broken: a red base branch, a `vet --strict` problem, a deploy that stopped, a
    59:2. A running change waits on the person: a blocking decision, a stop the supervisor can't mend, or
    61:   waits on their word too; and a deploy waiting on the person, one whose exit the base's
    64:**To finish**
    125:- The host's deploy and cleanup: each close runs the deploy once, and a deploy that stopped or

### Call 13

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_deploy.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_status.py tests/test_config_resolution.py tests/test_modules.py -k "deploy or patch or waiting or handover or handed or precedence or run_records or defines or nothing_gets"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................................................................ss...... [ 36%]
    .s...s.s.....sss..s.......sssssssss..s.................................. [ 72%]
    ........................................................                 [100%]
    181 passed, 19 skipped in 64.49s (0:01:04)

