# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f29ca116-8f7c-4d14-a964-fae6f9d3640a
Task: land-review

### Call 1

Command:
    ls .sdlc/work/294-open-a-waiting-seed-held .sdlc/work/294-open-a-waiting-seed-held/build .sdlc/work/294-open-a-waiting-seed-held/reviews/*; git diff --stat f6d204ea00e30a83bf26db628a83fc0d278f5736...HEAD; git log --oneline f6d204ea00e30a83bf26db628a83fc0d278f5736..HEAD; git status --short
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    2 +
     .../runs/spec-draft.md                             |  256 ++++
     .../runs/spec-questions.md                         |   34 +
     .../runs/spec-writer.sessions                      |    1 +
     .../work/294-open-a-waiting-seed-held/runs/step.md |    6 +
     .sdlc/work/294-open-a-waiting-seed-held/spec.md    |  256 ++++
     docs/REFERENCE.md                                  |    8 +-
     plugins/factory/README.md                          |    8 +
     plugins/factory/scripts/factory.py                 |  183 ++-
     plugins/factory/skills/build/SKILL.md              |   49 +-
     scripts/sdlc.py                                    |   54 +-
     skills/intent/SKILL.md                             |   14 +-
     tests/test_factory_seed.py                         |  269 +++-
     tests/test_next_up.py                              |  123 +-
     50 files changed, 5060 insertions(+), 66 deletions(-)
    a819fcba A seed waiting on opened seeds can be opened now and held on their changes
     M .sdlc/work/294-open-a-waiting-seed-held/runs/land-step.md
     M .sdlc/work/294-open-a-waiting-seed-held/runs/land-times.jsonl
     M .sdlc/work/294-open-a-waiting-seed-held/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/294-open-a-waiting-seed-held/build/land-1.gate.md

### Call 2

Command:
    git diff f6d204ea00e30a83bf26db628a83fc0d278f5736...HEAD -- scripts plugins skills docs; ls .sdlc/work/294-open-a-waiting-seed-held/checks.md
Exit: 1
Output:
    -    open_titles = {e["title"] for e in ideas if e["title"] not in states}
    +    # What takes an `After:` seed (294 R2): the first open change naming it that isn't dropped,
    +    # which close will remove, whatever a dropped one names before it.
    +    live = {f"{r['id']}-{r['slug']}" for r in open_changes if r.get("stage") != "dropped"}
    +    taker = {
    +        e["title"]: next((c for ref, c in named if c in live and ref_matches(ref, e)), None)
    +        for e in ideas
    +    }
    +    open_titles = {
    +        e["title"] for e in ideas
    +        if e["title"] not in states or (holder[e["title"]] and not taker[e["title"]]
    +                                        and not is_building(e))
    +    }  # fmt: skip
         for e in ideas:
             states.setdefault(e["title"], _seed_state(e, open_titles, building))
         every = sorted((e for e in ideas if states[e["title"]] == "ready"), key=lambda e: e["date"])
    @@ -8206,7 +8217,35 @@ def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dic
         ]
         return {"items": items, "done_milestones": done, "warnings": warnings, "themes": themes,
                 "waiting": len(waiting), "building":

### Call 3

Command:
    git diff f6d204ea00e30a83bf26db628a83fc0d278f5736...HEAD -- plugins/factory/scripts
Exit: 0
Output:
         if not intent.is_file() or shown.get("intent") != _sha(intent):
    @@ -8592,13 +8694,14 @@ def _group_of(folder: Path) -> list[dict]:


     def _group_closed(main: Path, group: list[dict]) -> list[str]:
    -    """Why the group can't open now: an idea or bug no longer among `status`'s open seeds, or a
    -    nit an open change took (`_seed_nits()`, read only when the group holds a nit)."""
    -    items, _, why = _seed_items(main)
    +    """Why the group can't open now: an idea or bug no longer among `status`'s open seeds, said
    +    as `seed` says it (`not_open()`), or a nit an open change took (`_seed_nits()`, read only
    +    when the group holds a nit)."""
    +    items, _, why, seeds = _seed_items(main)
         if why:
             return [why]
         found = [
    -        f"{e['id']} is no longer an open seed: another change took it, or it left the register"
    +        not_open(e["id"], seeds)
             for e in group if e["kind"] != "nit" and not any(i.get("id") == e["id"] for i in items)
         ]  # fmt: skip
         nits = [e["id"] for e in group if e["kind"] == "nit"]

### Call 4

Command:
    git diff f6d204ea00e30a83bf26db628a83fc0d278f5736...HEAD -- scripts skills plugins/factory/skills
Exit: 0
Output:
     the register, the file `config`'s `work.register` names, if there is one, for a seed that matches what the human is describing; an
     argument that is an entry's id (`2026-10-01-2`, as `/sdlc:status` prints it) names that entry, and
     several ids name several, a theme's seeds taken as one change (`status --all` prints the command
    -for each theme): draft one Problem covering them all. Note
    +for each theme): draft one Problem covering them all. For an argument of register ids, also read
    +each one's standing:
    +
    +```bash
    +uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status --json
    +```
    +
    +Read `next_up.seeds`, keyed by id. It covers ideas and bugs only: an id the register holds as a
    +`[nit]` has no standing there, and is taken as before. A seed that is `waiting` (an `After:` seed
    +no change has taken yet) or `building` (an open change already takes it) is named with that
    +reason, each `After:` seed with whether a change has taken it, and the run stops; so does an id
    +the register has no entry for at all (no entry has that id). A `ready` seed's `depends_on` (the numbers of the changes that took its `After:` seeds) goes
    +on the draft's `depends_on:` line, the group's numbers once each, shown in Step 3. Note
     `docs.project.fields` too: the issue fields the repo's project doc turns on, which Step 1 asks
     about. Empty is the usual answer, and then there is nothing to ask. Note whether
     `docs.product` exists, and its `outcomes`: with a product doc, Step 1 asks what the change serves.

### Call 5

Command:
    sed -n 1,140p tests/test_factory_seed.py; grep -n "^def \|^class " tests/test_factory_seed.py
Exit: 0
Output:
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
    1392:def test_seed_refusals_say_why_a_seed_is_not_open(tmp_path, capsys) -> None:
    1417:def test_open_seed_says_why_a_seed_is_no_longer_open(tmp_path, capsys) -> None:
    1442:def _waiting_seed(tmp_path: Path, capsys, ids: list[str], tier: int, depends: str) -> tuple:
    1457:def test_seed_start_refuses_a_draft_that_drops_an_after_wait(tmp_path, capsys) -> None:
    1473:def test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec(tmp_path, capsys) -> None:
    1528:def test_a_held_seed_opens_at_plan_with_no_spec_and_holds(tmp_path, capsys) -> None:
    1560:def test_build_and_intent_write_the_after_wait() -> None:

### Call 6

Command:
    ls /tmp/b294.22ph4p /tmp/b294r2.MhGwIw 2>&1; cat /tmp/b294.22ph4p/e2e.sh /tmp/b294.22ph4p/cmp.py 2>/dev/null
Exit: 0
Output:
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

### Call 7

Command:
    mktemp -d /tmp/b294land.XXXXXX
Exit: 0
Output:
    /tmp/b294land.WRyzP9

### Call 8

Command:
    bash /tmp/b294.22ph4p/e2e.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294land.WRyzP9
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

### Call 9

Command:
    cat > /tmp/b294land.WRyzP9/extra.sh <<'EOF'
    #!/bin/bash
    # usage: extra.sh <worktree> <scratch>
    W=$1; H=$2/host2
    export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid
    F() { echo; echo "=== factory.py $*"; uv run --quiet --script $W/plugins/factory/scripts/factory.py "$@" > $2.out 2>&1; c=$?; python3 -c 'import json,sys
    d=json.load(open(sys.argv[1]))
    print({k:d[k] for k in ("refusals","depends_on","warnings","hold_only","hold","change") if k in d})' $2.out || cat $2.out; echo "[exit $c]"; }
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

    ## [2026-12-01-3] [idea] [building] Old tagged work

    Old.

    ## [2026-12-01-4] [idea] Follow the tagged work

    After: 2026-12-01-3

    Follow.

    ## [2026-12-01-5] [nit] The list logs twice

    Theme: drafts
    Paths: src/
    Cost: S
    Value: low
    Raised by: 007-keep-drafts (correctness)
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
    F seed 2026-12-01-3
    F seed 2026-12-01-4
    F seed 2026-12-01-4 --discard
    F seed 2026-12-01-1
    intent 2026-12-01-1 1 keep-drafts 2026-12-01-1 ""
    F start 2026-12-01-1 --for build
    F open-seed 2026-12-01-1
    F seed 2026-12-01-2 2026-12-01-5
    intent 2026-12-01-2 2 sync-drafts 2026-12-01-2 " [001]"
    F start 2026-12-01-2 --for build
    F seed 2026-12-01-2 --discard
    F seed 2026-12-01-2
    intent 2026-12-01-2 2 sync-drafts 2026-12-01-2 " [001]"
    F start 2026-12-01-2 --for build
    printf '# spec\n\n## Requirements\n\n1. Sync.\n' > .sdlc/reports/seeds/2026-12-01-2/spec.md
    F open-seed 2026-12-01-2
    F start 2026-12-01-2 --for build
    EOF
    bash /tmp/b294land.WRyzP9/extra.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294land.WRyzP9
Exit: 0
Output:
    === factory.py seed 2026-12-01-2 --discard
    {'refusals': []}
    [exit 0]

    === factory.py seed 2026-12-01-2
    {'refusals': [], 'depends_on': ['001'], 'warnings': []}
    [exit 0]

    === factory.py start 2026-12-01-2 --for build
    {'refusals': [], 'warnings': [], 'hold_only': True, 'hold': {'on': ['001'], 'answer': 'yes, hold until 001 land', 'typed': []}}
    [exit 0]

    === factory.py open-seed 2026-12-01-2
    {'refusals': [], 'change': '002-sync-drafts'}
    [exit 0]

    === factory.py start 2026-12-01-2 --for build
    {'refusals': ['no entry.md in .sdlc/reports/seeds/2026-12-01-2: run seed 2026-12-01-2 first'], 'warnings': [], 'hold_only': False, 'hold': None}
    [exit 1]

### Call 10

Command:
    python3 /tmp/b294.22ph4p/cmp.py <path-to-clone>/scripts/sdlc.py <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/scripts/sdlc.py
Exit: 0
Output:
    items identical: True 42
    seeds: 50 in main's output: False
    2026-11-21-33 ready None [] [(None, False, None)]
    2026-11-22-46 ready None [] [(None, False, None)]

### Call 11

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
    616 passed in 68.18s (0:01:08)

### Call 12

Command:
    grep -n '^SPEC_DRAFT\|^SEED_' plugins/factory/scripts/factory.py; grep -n -A6 '^def is_building\|^BUILDING\|^ENTRY_RE\|^INBOX_RE' scripts/sdlc.py; grep -n '\[building\]' tests/test_next_up.py tests/test_factory_seed.py | head
Exit: 0
Output:
    190-# A heading from before ids, `[2026-10-17]` with no count, read for good where history is: an
    191-# older intent's `idea:` may hold a whole heading (`_seed_title`). Never an entry.
    192-OLD_HEADING_RE = re.compile(r"^##\s*\[\d{4}-\d{2}-\d{2}(?:-\d+)?\]\s*\[[^\]]+\]\s*(.+)$")
    193-# The facts an entry holds as body lines, `Key: value`, read as text, the first of each kept. A
    194-# seed that waits on others has `After: "Some title", "Another"`, the titles quoted as a
    195-# milestone's `Groups:` line has them, and status holds it back while one is still open; `Issue:`
    --
    1749:def is_building(idea: dict) -> bool:
    1750-    """The idea is tagged `[building]`, which older versions of intent wrote and nothing writes
    1751-    now: read for good, alongside the open changes' claims (`_open_claims()`)."""
    1752-    return "building" in idea["status"].lower()
    1753-
    1754-
    1755-def is_nit(entry: dict) -> bool:
    tests/test_factory_seed.py:1345:## [{OLD}] [building] Older drafts work
    tests/test_factory_seed.py:1385:    assert OLD in warning and "[building]" in warning, warning
    tests/test_factory_seed.py:1406:        OLD: [f"{OLD} is tagged [building]"],
    tests/test_next_up.py:159:    """Tagged `[building]` (older registers), or named by a change open in a worktree while main
    tests/test_next_up.py:754:    and `building` names the change; a legacy `[building]` tag nobody names counts with none."""
    tests/test_next_up.py:798:    assert "      2026-10-04-1 Rename drafts — tagged [building]\n" in out

### Call 13

Command:
    sed -e 's/\[idea\] \[building\] Old tagged work/[building] Old tagged work/' -e 's#H=\$2/host2#H=$2/host3#' -e 's#mkdir -p \$H/.sdlc/work; cd \$H#mkdir -p $H/.sdlc/work; cd $H#' -e 's#> .sdlc/reports/seeds/2026-12-01-2/spec.md#> .sdlc/reports/seeds/2026-12-01-2/runs/spec-draft.md#' -e 's#^printf .\# spec#mkdir -p .sdlc/reports/seeds/2026-12-01-2/runs; &#' /tmp/b294land.WRyzP9/extra.sh > /tmp/b294land.WRyzP9/extra2.sh && bash /tmp/b294land.WRyzP9/extra2.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294land.WRyzP9; git status --short
Exit: 0
Output:
    === factory.py seed 2026-12-01-2
    {'refusals': [], 'depends_on': ['001'], 'warnings': []}
    [exit 0]

    === factory.py start 2026-12-01-2 --for build
    {'refusals': [], 'warnings': [], 'hold_only': True, 'hold': {'on': ['001'], 'answer': 'yes, hold until 001 land', 'typed': []}}
    [exit 0]

    === factory.py open-seed 2026-12-01-2
    {'refusals': ['a spec draft appeared since start showed none: run start 2026-12-01-2 again'], 'change': None}
    [exit 1]

    === factory.py start 2026-12-01-2 --for build
    {'refusals': [], 'warnings': [], 'hold_only': False, 'hold': {'on': ['001'], 'answer': 'yes, hold until 001 land', 'typed': ['change the tier']}}
    [exit 0]
     M .sdlc/work/294-open-a-waiting-seed-held/runs/land-step.md
     M .sdlc/work/294-open-a-waiting-seed-held/runs/land-times.jsonl
     M .sdlc/work/294-open-a-waiting-seed-held/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/294-open-a-waiting-seed-held/build/land-1.gate.md

