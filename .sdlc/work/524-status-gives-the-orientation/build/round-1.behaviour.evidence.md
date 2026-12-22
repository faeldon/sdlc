# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2f8f1621-7599-4bb0-a11e-8e42187ee2b2
Task: review

### Call 1

Command:
    git status --short | head -20; git log --oneline main..HEAD; ls .sdlc/work/524-status-gives-the-orientation .sdlc/work/524-status-gives-the-orientation/build .sdlc/work/524-status-gives-the-orientation/reviews; git diff --stat main...HEAD; echo CPUS=$SDLC_CPUS
Exit: 0
Output:
     M tests/test_stalled.py
     M tests/test_status.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/524-status-gives-the-orientation/
    ?? skills/status/factory.md
    ls: .sdlc/work/524-status-gives-the-orientation/reviews: No such file or directory
    .sdlc/work/524-status-gives-the-orientation:
    build
    checks.md
    intent.md
    plan.md
    runs
    spec.md

    .sdlc/work/524-status-gives-the-orientation/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    CPUS=1

### Call 2

Command:
    git diff main -- scripts skills plugins/factory/prompts && cat skills/status/factory.md; ls .sdlc/work/524-status-gives-the-orientation/runs; cat .sdlc/work/524-status-gives-the-orientation/decisions.md 2>/dev/null
Exit: 1
Output:
    -3. **Recommended next** — one item, a quiet open change (`NNN-slug`) or a `Next up` line, with a
    -   sentence on *why it's the one* (unblocks others, smallest, oldest, already half-built, the
    -   milestone it moves, marked high) and the exact command to run.
    -4. **Runners-up** — at most two, one line each. One may be a theme from `Themes:` when its entries
    -   would go well together as one change.
    +by line. Give them what the tool didn't, in one layout of three parts, in this order. Each part opens
    +with its name as a bold line in capitals, with a `---` rule between parts, no `###` heading and no
    +checkbox:
    +
    +```markdown
    +**FOCUS PRIORITIES**
    +
    +- S2 · finish the drafts milestone · #1
    +
    +---
    +
    +**WHERE THINGS STAND**

    -Pick the recommendation on this order of precedence, stopping at the first that applies. An open
    -change in flight (marked n

### Call 3

Command:
    git diff main -- scripts/sdlc.py scripts/run_records.py
Exit: 0
Output:
             lines, _ = instructions(home, cfg["git"]["base"], alive)
    -        # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null.
    +        # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null, and the
    +        # train under way as the text shows it, or null (524).
             print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                           "seeds": found["seeds"], "startable": found["startable"]},
                               "direction": direction_open(home, cfg),
                               "outcomes": outcomes, "instructions": lines,
    -                          "changes": _stalled_changes(root, home, a),
    -                          "deploys": deploys_of(home)}))  # fmt: skip
    +                          "changes": _stalled_changes(root, home, a, cfg["git"]["base"]),
    +                          "train": train_of(home), "deploys": deploys_of(home)}))  # fmt: skip
             return 0
         a["ready"] = ready_to_close(root) + held_by_rebase(home)
         a["deploys"] = deploys_of(home)
    +    a["factory"] = factory_enabled(home)[0]
    +    a["train"] = train_of(home)
         # Unconfigured, status shows only a count, so the intents behind it aren't read.
         cfg = load_config(home)[0]
         a["trunk"] = cfg["git"]["base"]

### Call 4

Command:
    sed -n '/^## Step 3/,$p' skills/status/SKILL.md; cat skills/status/factory.md; cat .sdlc/work/524-status-gives-the-orientation/intent.md
Exit: 0
Output:
    - The status skill stays read-only, one `sdlc.py status` call (plus `vet --strict`), and reads no
      process doc or change artifact but in its Step 4.
    - No factory-only command, file or word appears in the report of a host without the factory.
    - The order of picks in the skill's Step 3 stays the rule the numbered steps follow.

    ## Open questions

    - ~~Which of sweep's, train's and `instruct --list`'s facts does `sdlc.py status` lack today, and
      can each be read without the factory's own logic (`loop_state()`, which sweep uses)?~~ Resolved:
      two, a run at `build` with no owed record and nothing running (R3, R4), and a train's order and
      step (R5 to R7); both read without `loop_state()`. How-to-check words are already printed.
    - ~~Does the side file take the orientation's whole *Reading and judging* part, or only what the
      status report needs, leaving the rest in `orienting.md` for the supervisor?~~ Resolved: only what
      the report needs (landing, overlaps, instruction checks, the groups); the rest stays in
      `orienting.md`, which the hook prints whole (R15, R17).
    - ~~Does the orientation's **Focus priorities** part (progress per ranked instruction) come into
      status too, or stay the supervisor's?~~ Resolved: it comes in, the ranked lines always and their
      progress only with the factory (R9, R15).
    - ~~Does editing the status skill put paid skill cases in scope at the landing, and if so, which?~~
      Resolved: no, no case in `evals/` covers `status`.

### Call 5

Command:
    grep -n -B1 -A2 -e 'factory.md' -e 'Bash(' -e 'sdlc.py status ' skills/status/SKILL.md; grep -n -e '■ Factory: enabled' -e '■ Train' -e 'first record' docs/REFERENCE.md AGENTS.md; grep -n -e 'one thing to do next' -e 'one next action' README.md docs/FEATURES.md; git diff --stat main -- plugins/factory/hooks/hooks.json; grep -n -A45 '^def factory_enabled' scripts/sdlc.py; grep -n -e 'def member_state' -e 'def read_land_step' -e 'def read_step' -A25 scripts/run_records.py
Exit: 0
Output:
    1969-        return None
    1970-
    1971-    def field(regex: re.Pattern) -> str | None:
    1972-        found = [m.group(1) for m in map(regex.match, lines) if m]
    1973-        return found[0] if found else None
    1974-
    1975-    rnd, moves, limit = field(ROUND_RE), field(MOVES_RE), field(LIMIT_RE)
    1976-    train = next((m for m in map(TRAIN_RE.match, lines) if m), None)
    1977-    return {
    1978-        "step": step.group(1), "round": int(rnd) if rnd else None,
    1979-        "moves": int(moves) if moves else None, "limit": int(limit) if limit else None,
    1980-        "since": field(SINCE_RE), "after": field(AFTER_RE),
    1981-        "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
    1982-        "train": {"k": int(train.group(1)), "n": int(train.group(2))} if train else None,
    1983-        "waits": field(WAITS_RE),
    1984-    }  # fmt: skip
    1985-
    1986-
    1987-def read_land_times(text: str) -> list[dict]:
    1988-    """`runs/land-times.jsonl`'s rows, as `factory.py`'s `read_land_times()` reads them (a test

### Call 6

Command:
    grep -n -e 'STALLED\|^def test_.*stall\|def test_.*train\|def _repo\|def project\|def factory' tests/test_stalled.py tests/test_status.py | head -60; grep -n -A12 'def read_train' plugins/factory/scripts/train.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_stalled.py:319:def test_a_run_killed_before_its_first_record_is_stalled_everywhere(tmp_path, capsys) -> None:
    tests/test_stalled.py:333:def test_a_run_with_no_record_that_moves_is_stalled_nowhere(tmp_path, capsys, why) -> None:
    tests/test_status.py:57:def _repo(tmp_path: Path) -> Path:
    tests/test_status.py:368:def test_status_names_the_landing_when_a_train_holds_the_deploy(
    tests/test_status.py:483:def test_status_prints_the_train_and_json_carries_it(tmp_path, capsys, monkeypatch) -> None:
    tests/test_status.py:514:def test_status_leaves_the_train_out_with_none(tmp_path, capsys, monkeypatch) -> None:
    tests/test_status.py:529:def test_reading_the_train_writes_nothing(tmp_path, capsys, monkeypatch) -> None:
    plugins/factory/scripts/factory.py:11417:def read_train(root: Path) -> dict | None:
    plugins/factory/scripts/factory.py-11418-    """The train under way, or None: no file, or one that won't read."""
    plugins/factory/scripts/factory.py-11419-    path = train.train_path(root)
    plugins/factory/scripts/factory.py-11420-    if path is None or not path.is_file():
    plugins/factory/scripts/factory.py-11421-        return None
    plugins/factory/scripts/factory.py-11422-    try:
    plugins/factory/scripts/factory.py-11423-        data = json.loads(path.read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py-11424-    except (OSError, ValueError):
    plugins/factory/scripts/factory.py-11425-        return None
    plugins/factory/scripts/factory.py-11426-    ok = isinstance(data, dict) and isinstance(data.get("order"), list)
    plugins/factory/scripts/factory.py-11427-    return data if ok and isinstance(data.get("changes"), dict) else None
    plugins/factory/scripts/factory.py-11428-
    plugins/factory/scripts/factory.py-11429-

### Call 7

Command:
    sed -n 250,360p tests/test_stalled.py; sed -n 470,545p tests/test_status.py; grep -n -A45 '^def last_touched' scripts/sdlc.py; grep -n -A22 'def train_run_held' scripts/sdlc.py
Exit: 75
Output:
    524-status-gives-the-orientation: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 8

Command:
    sed -n 250,360p tests/test_stalled.py; sed -n 470,545p tests/test_status.py; grep -n -A45 '^def last_touched' scripts/sdlc.py; grep -n -A22 'def train_run_held' scripts/sdlc.py
Exit: 0
Output:
    4402-    tries a lock: opened read-only, never created, a free one let go at once. The board and
    4403-    `status` both ask it, once a reading and only with a train landing in flight (401)."""
    4404-    common = git_common_dir(home)
    4405-    return common is not None and _ticket_alive(common / run_records.TRAIN_RUN_LOCK)
    4406-
    4407-
    4408-def _loop_reading(home: Path):
    4409-    """`(folder, stage) -> bool` for one reading of `status`: whether the change in `folder` is
    4410-    a train landing in flight (`run_records.in_train()`) that no loop runs, the train's run
    4411-    lock tried once, when the first such change is met, and never with none (401)."""
    4412-    held: list[bool] = []
    4413-
    4414-    def idle(folder: Path, stage: str | None) -> bool:
    4415-        if not run_records.in_train(folder, stage):
    4416-            return False
    4417-        if not held:
    4418-            held.append(train_run_held(home))
    4419-        return not held[0]
    4420-
    4421-    return idle

### Call 9

Command:
    S=$(mktemp -d /tmp/b524.XXXXXX) && echo $S && cat > $S/e2e.sh <<'EOF'
    set -e
    P=<path-to-clone>/.claude/worktrees/524-status-gives-the-orientation
    export UV_CACHE_DIR="$(uv cache dir)"
    S=$(cd "$(dirname "$0")" && pwd)
    export HOME=$S/home
    mkdir -p $HOME
    R=$S/repo
    rm -rf $R; git init -q -b main $R; cd $R
    git config user.name t; git config user.email t@example.com
    mkdir -p .sdlc/work .claude
    printf '[commands]\ncheck = "true"\n' > .sdlc/config.toml
    printf '.claude/worktrees/\n.claude/settings.json\n' > .gitignore
    printf '# Inbox\n' > .sdlc/work/inbox.md
    git add -A; git commit -qm init
    for n in 001-reopen-drafts 002-sort-drafts 003-tag-drafts; do
      git worktree add -q -b $n .claude/worktrees/$n
      d=.claude/worktrees/$n/.sdlc/work/$n
      mkdir -p $d/runs
      printf -- '---\nid: %s\nslug: %s\ntier: 1\nstage: build\ncreated: 2026-12-01\nupdated: 2026-12-01\n---\n\n# %s\n\n## Problem\n\nx\n' ${n%%-*} ${n#*-} $n > $d/intent.md
      printf 'STEP: gate\nROUND: 1\n' > $d/runs/step.md
      find $d -exec touch -t 202612010000 {} +
    done
    run() { echo "===== $1"; shift; uv run --quiet --script $P/scripts/sdlc.py "$@"; }
    snap() { find $R -type f -not -path '*/__pycache__/*' -exec stat -f '%N %m %z' {} + | sort; }
    run "no settings" status
    printf '{"enabledPlugins": {"sdlc-factory@sdlc": false}}\n' > .claude/settings.json
    run "disabled" status | grep -ic factory || true
    printf '{"enabledPlugins": {"sdlc-factory@sdlc": true}}\n' > .claude/settings.json
    printf '{"order": ["002-sort-drafts", "003-tag-drafts", "001-reopen-drafts"], "changes": {"002-sort-drafts": {"landed": true}, "003-tag-drafts": {"ejected": true}, "001-reopen-drafts": {}}}' > .git/sdlc-factory-train.json
    snap > $S/before
    run "enabled, train" status
    run "json" status --json
    snap > $S/after
    echo "===== tree diff"; diff $S/before $S/after && echo unchanged
    printf 'not json' > .git/sdlc-factory-train.json
    run "garbled train" status
    EOF
    bash $S/e2e.sh
Exit: 0
Output:
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.

    ■ Stalled: 3
        001  T1 build     21d  reopen-drafts                intent  · quiet, touched 21d ago
                                  001-reopen-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 001
        002  T1 build     21d  sort-drafts                  intent  · quiet, touched 21d ago
                                  002-sort-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 002
        003  T1 build     21d  tag-drafts                   intent  · quiet, touched 21d ago
                                  003-tag-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 003

    ■ Needs you: 0
        nothing

### Call 10

Command:
    grep -n -e '"sdlc-path"' -e 'def cmd_sdlc_path' -A6 plugins/factory/scripts/factory.py | head -30; grep -n -e '⧗' -e 'the factory is patching it' scripts/sdlc.py | head; git status --short | head -30
Exit: 0
Output:
    11014-
    8092:        f"the factory is patching it, in patch round {patch['round']}: wait for it, "
    14219:            print(f"  ⧗ {d['said']}")
    14437:        print(f"  ⧗ {d['said']}")
     M AGENTS.md
     M README.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_modules.py
     M tests/test_stage_lifecycle.py
     M tests/test_stalled.py
     M tests/test_status.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/524-status-gives-the-orientation/
    ?? skills/status/factory.md

### Call 11

Command:
    uv run --group dev pytest -q tests/test_status.py tests/test_stalled.py -k 'train or no_owed or no_record or factory or plugin'
Exit: 0
Output:
    ......................                                                   [100%]
    22 passed, 37 deselected in 10.29s

### Call 12

Command:
    bash /tmp/b524.Zveybd/e2e.sh
Exit: 0
Output:
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.

    ■ Stalled: 3
        001  T1 build     21d  reopen-drafts                intent  · quiet, touched 21d ago
                                  001-reopen-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 001
        002  T1 build     21d  sort-drafts                  intent  · quiet, touched 21d ago
                                  002-sort-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 002
        003  T1 build     21d  tag-drafts                   intent  · quiet, touched 21d ago
                                  003-tag-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 003

    ■ Needs you: 0
        nothing

