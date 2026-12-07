# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3ad32e46-061d-4b61-8823-5b01ece51fb3
Task: review

### Call 1

Command:
    ls .sdlc/work/294-open-a-waiting-seed-held .sdlc/work/294-open-a-waiting-seed-held/build && git status --short | head -20 && git log --oneline -5 && git diff --stat main...HEAD
Exit: 0
Output:
    .sdlc/work/294-open-a-waiting-seed-held/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M skills/intent/SKILL.md
     M tests/test_factory_seed.py
     M tests/test_next_up.py
    ?? .sdlc/work/294-open-a-waiting-seed-held/
    816bcd7a Retire 2026-12-07-24
    aff71496 Close 293-park-module-and-child-env
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env
    61532b4c Close 297-ship-case-graders
    5d2831f8 The ship cases' graders pass a run that did right

### Call 2

Command:
    git diff
Exit: 0
Output:
     `.sdlc/work/inbox.md` feed it: `[bug]` in place of `[idea]` marks something already broken, and an
     `After: <id>, <id>` line in a seed's body makes it wait while any seed it names is still in the
    -register and not being built. An idea or a bug may also carry a `Theme:` line, as every nit
    +register and not being built (a change at `stage: dropped` builds nothing). Once every seed it
    +names is taken by an open change, it can be opened, by `/sdlc-factory:build <id>` or
    +`/sdlc:intent <id>`, with those changes' numbers on its `depends_on:`, and the factory offers to
    +hold it until they land. `status --json` gives each idea's and bug's standing as `next_up.seeds`,
    +by id: its `state` (`ready`, `waiting` or `building`), the `change` taking it, each `After:` seed
    +with its `id`, `title`, whether it is still `open` and the `change` taking it, and `depends_on`,
    +those changes' numbers. An idea or a bug may also carry a `Theme:` line, as every nit
     does, a `Priority: high|med|low` line (`check` reports any other word, and a `Priority:` on a
     nit, whose `Cost:` and `Value:` rank it), and an `Origin: host` line when it was found using the
     plugin in another repo, never naming which; `/sdlc:intent` proposes it as the change's `origin:`. Each line's command is the one that starts it: `/sdlc-factory:build <id>` when the factory is
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 6a82480a..bab7326a 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -52,6 +52,14 @@ It then runs `hold <NNN> --on <numbers>`, which sets `depends_on:` in place, wri
    ...
    </persisted-output>

### Call 3

Command:
    git diff scripts/sdlc.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    +    arg(
    +        "--json",
    +        action="store_true",
    +        help="Next up's ranked items and each seed's standing (seeds) as JSON",
    +    ),
     )
     def cli_status(root: Path, home: Path, args) -> int:
         a = analyze(root)
    @@ -12085,7 +12124,10 @@ def cli_status(root: Path, home: Path, args) -> int:
             outcomes = None if product is None else [
                 i["id"] for i in product["items"] if i["status"] == "open"
             ]  # fmt: skip
    -        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"]},
    +        # And each seed's standing (294): its state, its `After:` seeds and the changes taking
    +        # them, which build's seed path and `/sdlc:intent <id>` read.
    +        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
    +                                      "seeds": found["seeds"]},
                               "direction": direction_open(home, cfg),
                               "outcomes": outcomes}))  # fmt: skip
             return 0

### Call 4

Command:
    git diff skills plugins/factory/skills plugins/factory/README.md; ls .sdlc/work/294-open-a-waiting-seed-held/runs; ls .sdlc/work/inbox.md; grep -n "def \|^import\|^class " tests/test_factory_seed.py | head -80
Exit: 0
Output:
    1022:def test_worktree_setup_runs_once_after_new_and_never_before_the_yes(
    1035:    def stop(*a, **k):
    1057:    def stop_trees(*a, **k):
    1072:def test_a_failed_worktree_setup_is_reported_not_a_stop(tmp_path, capsys, monkeypatch) -> None:
    1088:def test_setup_sees_no_marker_and_no_share(tmp_path, monkeypatch) -> None:
    1100:def test_open_seed_refuses_under_autopilot(tmp_path, capsys, monkeypatch) -> None:
    1117:def test_a_held_seed_opens_with_depends_on_and_no_builder_run(
    1168:def test_nothing_public_before_the_yes(tmp_path, capsys, monkeypatch, gh) -> None:
    1199:def test_seed_copies_are_autopilots(tmp_path) -> None:
    1212:def _status_commands(root: Path, monkeypatch) -> dict[str, str]:
    1220:def test_status_names_build_only_where_seed_takes_it(tmp_path, capsys, monkeypatch) -> None:
    1255:def _bash_commands(text: str) -> list[tuple[int, str]]:
    1268:def test_build_skill_opens_a_seed_behind_its_one_wait() -> None:
    1289:def test_build_skill_opens_a_group_and_reports_its_setup() -> None:
    1308:def test_seed_commands_are_documented() -> None:
    1357:def _after_host(tmp_path: Path, config: str = "") -> Path:
    1370:def test_seed_gives_the_after_seeds_changes_as_depends_on(tmp_path, capsys) -> None:
    1389:def test_seed_refusals_say_why_a_seed_is_not_open(tmp_path, capsys) -> None:
    1414:def test_open_seed_says_why_a_seed_is_no_longer_open(tmp_path, capsys) -> None:
    1439:def _waiting_seed(tmp_path: Path, capsys, ids: list[str], tier: int, depends: str) -> tuple:

### Call 5

Command:
    grep -n -A30 "^def sdlc_path" plugins/factory/scripts/factory.py; grep -n -A25 "^def cmd_hold" plugins/factory/scripts/factory.py | head -60; ls .sdlc/work/294-open-a-waiting-seed-held/checks.md
Exit: 1
Output:
    5100-    if autopilot_running(root):
    5101-        return emit({"refusals": ["a hold is the person's answer: never under autopilot"]}, 1)
    5102-    folder, refusal = find_change(root, ident)
    5103-    if refusal:
    5104-        return emit({"refusals": [refusal]}, 1)
    5105-    intent = folder / "intent.md"
    5106-    text = intent.read_text(encoding="utf-8")
    5107-    meta = frontmatter(text)
    5108-    tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
    5109-    out: dict = {"change": folder.name, "refusals": []}
    5110-    if (tier, meta.get("stage")) not in HOLDS:
    5111-        allowed = " or ".join(f"tier {t} at stage: {s}" for t, s in sorted(HOLDS))
    5112-        out["refusals"].append(
    5113-            f"a hold is for {allowed}, before any builder; {folder.name} is tier {tier} at "
    5114-            f"stage: {meta.get('stage')}"
    5115-        )
    5116-    ids = DEP_ID_RE.findall(on or "")
    5117-    base = _base(root)
    5118-    if not ids:
    ls: .sdlc/work/294-open-a-waiting-seed-held/checks.md: No such file or directory

### Call 6

Command:
    S=$(mktemp -d /tmp/b294.XXXXXX); echo $S
    cat > $S/e2e.sh <<'EOF'
    #!/bin/bash
    # usage: e2e.sh <worktree> <scratch>
    W=$1; S=$2; H=$S/host
    export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid
    F() { echo; echo "=== factory.py $*"; uv run --quiet --script $W/plugins/factory/scripts/factory.py "$@"; echo "[exit $?]"; }
    mkdir -p $H/.sdlc/work; cd $H
    printf '.claude/worktrees/\n' > .gitignore
    cat > .sdlc/work/inbox.md <<'R'
    # Inbox

    > The register.

    ## [2026-12-01-1] [idea] Keep reopened drafts

    Reopened drafts vanish.

    ## [2026-12-01-2] [idea] Sync kept drafts

    After: 2026-12-01-1

    Sync them.

    ## [2026-12-01-3] [idea] Merge kept drafts

    After: 2026-12-01-1, 2026-12-01-2

    Merge them.
    R
    git init -q -b main; git add -A; git commit -qm init
    intent() { # lead tier slug idea depends
    cat > .sdlc/reports/seeds/$1/intent.md <<I
    ---
    id: NNN
    slug: $3
    tier: $2
    stage: plan
    depends_on:$5
    origin: self
    idea: $4
    ---

    # NNN — $3

    ## Problem

    Drafts.

    ## Outcome

    - Drafts are kept.
    I
    [ $2 = 1 ] && printf '\n## Approach\n\nKeep them.\n' >> .sdlc/reports/seeds/$1/intent.md
    }
    F seed 2026-12-01-2
    F seed 2026-12-09-9
    F seed 2026-12-01-1
    intent 2026-12-01-1 1 keep-drafts 2026-12-01-1 ""
    F start 2026-12-01-1 --for build
    F open-seed 2026-12-01-1
    F seed 2026-12-01-1
    F seed 2026-12-01-3
    F seed 2026-12-01-2
    intent 2026-12-01-2 2 sync-drafts 2026-12-01-2 ""
    F start 2026-12-01-2 --for build
    intent 2026-12-01-2 2 sync-drafts 2026-12-01-2 " [001]"
    F start 2026-12-01-2 --for build
    F open-seed 2026-12-01-2
    T=$H/.claude/worktrees/002-sync-drafts
    cd $T && F hold 002 --on 001
    F start 002 --for build
    cat $T/.sdlc/work/002-sync-drafts/intent.md $T/.sdlc/work/002-sync-drafts/spec.md; ls $T/.sdlc/work/002-sync-drafts $T/.sdlc/work/002-sync-drafts/runs
    cd $H
    echo "=== status --json"; uv run --quiet --script $W/scripts/sdlc.py status --json
    echo "=== status"; uv run --quiet --script $W/scripts/sdlc.py status
    EOF
    bash $S/e2e.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held $S
Exit: 0
Output:
    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Next up: 1
        Ready to build: 0
        Needs a decision: 1
          idea  Merge kept drafts  (6d)  → /sdlc:intent 2026-12-01-3
        Themes:
          (no theme)  1 (1 idea), oldest 6d
        2 being built

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_next_up.py tests/test_factory_seed.py tests/test_skills.py -n 4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 23%]
    ........................................................................ [ 35%]
    ........................................................................ [ 46%]
    ........................................................................ [ 58%]
    ........................................................................ [ 70%]
    ........................................................................ [ 81%]
    ........................................................................ [ 93%]
    ........................................                                 [100%]
    616 passed in 170.06s (0:02:50)

### Call 8

Command:
    S=/tmp/b294.22ph4p
    cat > $S/drop.sh <<'EOF'
    #!/bin/bash
    # usage: drop.sh <worktree> <scratch>: mark 001 dropped in the scratch host, then ask again
    W=$1; S=$2; H=$S/host
    sed -i '' 's/^stage: plan$/stage: dropped/' $H/.claude/worktrees/001-keep-drafts/.sdlc/work/001-keep-drafts/intent.md
    cd $H
    for i in 2026-12-01-1 2026-12-01-3; do uv run --quiet --script $W/plugins/factory/scripts/factory.py seed $i; echo "[exit $?]"; done
    uv run --quiet --script $W/scripts/sdlc.py status --json
    EOF
    bash $S/drop.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held $S; git status --short
Exit: 0
Output:
    }
    [exit 0]
    {
      "seed": "2026-12-01-3",
      "folder": ".sdlc/reports/seeds/2026-12-01-3",
      "refusals": [
        "2026-12-01-3 waits on its After: seeds, 2026-12-01-1 (no change has taken it) and 2026-12-01-2 (taken by 002-sync-drafts): it opens once a change has taken each"
      ]
    }
    [exit 1]
    {"next_up": {"items": [{"rule": "idea", "label": "idea", "title": "Keep reopened drafts", "id": "2026-12-01-1", "kind": "idea", "theme": null, "issues": [], "age_days": 6, "severity": null, "priority": null, "after": [], "command": "/sdlc:i
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M skills/intent/SKILL.md
     M tests/test_factory_seed.py
     M tests/test_next_up.py
    ?? .sdlc/work/294-open-a-waiting-seed-held/

### Call 9

Command:
    grep -n -B30 'holder = {e\["title"\]' scripts/sdlc.py; grep -n 'next_up(home, cfg\|next_up(' scripts/sdlc.py scripts/board.py; grep -n -B3 -A12 'found = next_up' scripts/sdlc.py | head -60; grep -n -A12 'dropped' tests/test_next_up.py | head -60
Exit: 0
Output:
    918-        _entry("2026-10-01", "Reopen drafts"),
    919-        _after("2026-10-02", "Share drafts", "Reopen drafts"),
    920-    )
    921:    dropped = [{"id": "009", "slug": "reopen", "stage": "dropped", "ideas": ["2026-10-01-1"]}]
    922:    share = _next(root, dropped)["seeds"]["2026-10-02-1"]
    923-    assert share["state"] == "waiting" and share["depends_on"] == [], share
    924-    assert share["after"][0]["change"] is None, share
    925:    assert _next(root, dropped)["waiting"] == 1
    926-
    927-
    928-@pytest.mark.portable
    929-def test_an_opened_and_held_seed_is_building_not_waiting(tmp_path: Path) -> None:
    930-    """294 R3: once a change names the seed on `idea:`, it is `building`, in neither `items` nor
    931-    the waiting count, so never both a waiting seed and a held change."""
    932-    root = _repo(tmp_path)
    933-    _ideas(
    934-        root,
    935-        _entry("2026-10-01", "Reopen drafts"),
    936-        _after("2026-10-02", "Share drafts", "Reopen drafts"),
    937-    )

### Call 10

Command:
    grep -n '"dropped"\|== .dropped\|!= .dropped\|a\["open"\]' scripts/sdlc.py | head -40; grep -n -A60 '^def analyze' scripts/sdlc.py | grep -n 'open\|dropped'
Exit: 0
Output:
    8843:        if r["stage"] in (None, "ship", "shipped", "dropped"):
    11875:    for rec in a["open"]:
    11947:    mark = "  (dropped)" if rec.get("kind") == "dropped" else ""
    12122:        found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    12147:    for rec in a["open"] + a["ready"]:
    12152:    for rec in a["open"]:
    12213:    alive = [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
    12214:        r["branch"] for r in a["ready"] if r["kind"] != "dropped"
    12216:    for rec in a["open"]:
    12224:    open_ids = [f"{r['id']}-{r['slug']}" for r in a["open"]]
    12232:    a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    12234:    fixing = {f for r in a["open"] for f in r.get("fixes") or []}
    5:1907-    # Each change against the product doc on its own branch: one opened before the doc landed
    18:1920-        rec["undone"] = open_items(folder)
    27:1929-        if stage == "dropped":
    30:1932-            reached = (frontmatter_list(text, "dropped_at") or [""])[0]
    36:1938-                        "detail": f"dropped_at must be one of {'|'.join(REACHED)}, got {reached!r}",
    39:1941-            if not dropped_reason(text):
    44:1946-                        "detail": f"stage: dropped with no `## {DROPPED}` section saying why: "
    51:1953-        # A finding still `open` is a review not yet answered, which only `ship` refuses.

### Call 11

Command:
    S=/tmp/b294.22ph4p
    cat > $S/cmp.py <<'EOF'
    """usage: cmp.py <main sdlc.py> <changed sdlc.py>: status --json items from each, from the cwd."""
    import json, subprocess, sys
    a, b = (json.loads(subprocess.run(["uv", "run", "--quiet", "--script", p, "status", "--json"],
            capture_output=True, text=True, check=True).stdout) for p in sys.argv[1:3])
    print("items identical:", json.dumps(a["next_up"]["items"]) == json.dumps(b["next_up"]["items"]), len(b["next_up"]["items"]))
    seeds = b["next_up"]["seeds"]
    print("seeds:", len(seeds), "in main's output:", "seeds" in a["next_up"])
    for k, v in seeds.items():
        if v["after"]:
            print(k, v["state"], v["change"], v["depends_on"], [(x["id"], x["open"], x["change"]) for x in v["after"]])
    EOF
    python3 $S/cmp.py <path-to-clone>/scripts/sdlc.py <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/scripts/sdlc.py; git status --short
Exit: 0
Output:
    items identical: True 41
    seeds: 52 in main's output: False
    2026-11-21-33 ready None [] [(None, False, None)]
    2026-11-22-46 ready None [] [(None, False, None)]
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M skills/intent/SKILL.md
     M tests/test_factory_seed.py
     M tests/test_next_up.py
    ?? .sdlc/work/294-open-a-waiting-seed-held/

### Call 12

Command:
    bash /tmp/b294.22ph4p/e2e.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294.22ph4p/run2
Exit: 0
Output:
    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Next up: 1
        Ready to build: 0
        Needs a decision: 1
          idea  Merge kept drafts  (6d)  → /sdlc:intent 2026-12-01-3
        Themes:
          (no theme)  1 (1 idea), oldest 6d
        2 being built

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

### Call 13

Command:
    bash /tmp/b294.22ph4p/drop.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294.22ph4p/run2
Exit: 0
Output:
      "closes": [],
      "origin": "self",
      "intent_template": "<path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/templates/intent.md",
      "outcomes": null,
      "ids_from": "local",
      "base": "main",
      "worktree_setup": null,
      "depends_on": [],
      "warnings": []
    }
    [exit 0]
    {
      "seed": "2026-12-01-3",
      "folder": ".sdlc/reports/seeds/2026-12-01-3",
      "refusals": [
        "2026-12-01-3 waits on its After: seeds, 2026-12-01-1 (no change has taken it) and 2026-12-01-2 (taken by 002-sync-drafts): it opens once a change has taken each"
      ]
    }
    [exit 1]
    {"next_up": {"items": [{"rule": "idea", "label": "idea", "title": "Keep reopened drafts", "id": "2026-12-01-1", "kind": "idea", "theme": null, "issues": [], "age_days": 6, "severity": null, "priority": null, "after": [], "command": "/sdlc:i

### Call 14

Command:
    python3 /tmp/b294.22ph4p/cmp.py <path-to-clone>/scripts/sdlc.py <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/scripts/sdlc.py
Exit: 0
Output:
    items identical: True 41
    seeds: 52 in main's output: False
    2026-11-21-33 ready None [] [(None, False, None)]
    2026-11-22-46 ready None [] [(None, False, None)]

