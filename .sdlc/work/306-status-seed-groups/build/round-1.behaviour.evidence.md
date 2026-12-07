# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4cd950ee-a71f-485d-88a1-7ff801ea4fa0
Task: review

### Call 1

Command:
    cd .sdlc/work/306-status-seed-groups && ls -R . && cat intent.md spec.md decisions.md checks.md build/round-1.gate.md; git -C "../../.." log --oneline -6; git -C "../../.." status --short
Exit: 0
Output:
          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/sdlc.py
     M tests/test_factory_seed.py
     M tests/test_next_up.py
    ?? .sdlc/work/306-status-seed-groups/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/306-status-seed-groups && git diff && cat .sdlc/work/306-status-seed-groups/plan.md .sdlc/work/306-status-seed-groups/build/round-1.md
Exit: 0
Output:
    I also ran the full gate through `factory.py check 306` and it exited 0. It ran in the background with its output piped, so it isn't cited below; the script's own gate record is the result to rely on.

    plan.md matches what was built. Nothing was left in `notes.md`.

    - DECISION: [default] Offer a theme's group when it has two or more entries, at least one an idea or bug (so one idea plus one nit counts). Going ahead with this unless told otherwise.
      - OPTION: two or more entries, one an idea or bug — matches the intent's "all its entries"; flips the old test that said an idea and a nit are no group
      - OPTION: two or more ideas or bugs, nits added on top — keeps the old rule exactly; a theme with one idea and its nits is never offered as one change
      - WHY: the intent says a theme could be offered as one change with all its entries, and a group of nits alone already has its own nits line
    - DECISION: [default] A draft's lead, on its own line, names build with the draft's whole group (`/sdlc-factory:build <lead> <held ids>`). Going ahead with this unless told otherwise.
      - OPTION: name the draft's whole group — the one call `seed` takes again, so the line never points at a refusal
      - OPTION: name the lead alone, as before — `seed` refuses it because the lead's folder holds another group
      - WHY: Moves O3, never point the person at a command that would refuse

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_next_up.py tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it tests/test_factory_seed.py::test_status_names_build_only_where_seed_takes_it
    $ uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py tests/test_factory_seed.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py tests/test_factory_seed.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/306-status-seed-groups && grep -n "def cmd_seed\b" -A140 plugins/factory/scripts/factory.py; grep -n "def seed_command\|def next_up\|def _next_themes\|def seed_drafts" scripts/sdlc.py scripts/factory_records.py
Exit: 0
Output:
    8301-
    8302-def seed_scaffold(main: Path, slug: str, title: str) -> str | None:
    8303-    """The spec template as `sdlc.py`'s `render_template()` renders it for `new`, but with `NNN`
    8304-    kept, since no number exists before the yes: the slug, today and the title filled."""
    8305-    path = template_file(main, "spec.md")
    8306-    if path is None or not path.is_file():
    8307-        return None
    8308-    text = path.read_text(encoding="utf-8")
    8309-    stamp = date.today().isoformat()
    8310-    return text.replace("SLUG", slug).replace("YYYY-MM-DD", stamp).replace("TITLE", title)
    8311-
    8312-
    8313-def seed_spec_prompt(main: Path, folder: Path, words: str | None, recheck: bool) -> str:
    8314-    """The seed's spec-writer prompt: a revision's or a recheck's part to the session resumed,
    8315-    else `common.head` naming the seed folder and the main checkout, `spec.draft`, and
    8316-    `spec.seed`, which says the change isn't opened and its scaffold's `NNN` stays."""
    scripts/sdlc.py:8035:def seed_command(
    scripts/sdlc.py:8070:def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:
    scripts/sdlc.py:8273:def _next_themes(
    scripts/factory_records.py:1646:def seed_drafts(home: Path, now: float) -> list[dict]:

### Call 4

Command:
    sed -n 1600,1730p scripts/factory_records.py; sed -n 8070,8235p scripts/sdlc.py; grep -n "def _other_folders\|def _seed_nits\|def _seed_items\|def _location_refusals" -A40 plugins/factory/scripts/factory.py; grep -n "def _nit_claims" -A35 scripts/sdlc.py
Exit: 0
Output:
    8577-def _claimed_by(entry: dict, claims: list[tuple[str, str]]) -> str | None:
    8578-    """The first open change `claims` (`_open_claims()`) says builds or fixes this entry, by its
    8579-    folder name; None when none does."""
    8580-    return next((name for ref, name in claims if ref_matches(ref, entry)), None)
    8581-
    8582-
    8583-def _as_written(entry: dict | None) -> dict | None:
    8584-    """An entry as its own lines hold it: without `after`, which `parse_entries()` resolves to the
    8585-    title of an entry still in the file, so a neighbour's removal would read as an edit. The
    8586-    `After:` line as written stays in `fields`."""
    8587-    return entry and {k: v for k, v in entry.items() if k != "after"}
    8588-
    8589-
    8590-def _inbox_commit(root: Path, home: Path, state: dict, report: dict) -> int:
    8591-    """`cmd_inbox_commit()`'s work, under its lock: the exit code, with `report` filled in.
    8592-    `state` is what the command resolved before taking the lock."""
    8593-    cfg, register, rel = state["cfg"], state["register"], state["rel"]
    8594-    ids, in_tree = state["ids"], state["in_tree"]
    8595-    reasons, triaged, whys = state["reasons"], state["triaged"], state["whys"]
    8596-    refusals = report["refusals"]

### Call 5

Command:
    grep -n "def seed_draft\b" -A28 scripts/factory_records.py; grep -n "def cmd_nits" -A50 scripts/sdlc.py; grep -n "SEED_OPENED\|rmtree" plugins/factory/scripts/factory.py
Exit: 0
Output:
    2791-    i = 0
    2792-    while i < len(words):
    2793-        word = words[i]
    2794-        if ENTRY_ID_RE.match(word):
    2795-            group["ids"].append(word)
    2796-        elif word in GROUP_KEYS and i + 1 < len(words):
    2797-            value = words[i + 1]
    2798-            i += 1
    2799-            if word == "tier":
    2800-                group["tier"] = int(value) if value.isdigit() else value
    2801-            else:
    2802-                group["slug" if word == "as" else "after"] = slugify(value) or value
    2803-        else:
    2804-            bad.append(word)
    7929:SEED_ENTRY, SEED_SHOWN, SEED_OPENED = "entry.md", "shown", "opened"
    8202:    opened = folder / SEED_OPENED
    8217:            shutil.rmtree(folder)
    8776:    opened = folder / SEED_OPENED
    8847:    shutil.rmtree(folder)
    8940:        shutil.rmtree(copy)

### Call 6

Command:
    grep -n "def _nits_report" -A50 scripts/sdlc.py; grep -n "def factory_enabled" -A35 scripts/sdlc.py; grep -n "def _host\b" -A45 tests/test_factory_seed.py
Exit: 0
Output:
    100-        "branches": _git(root, "branch", "--list"),
    101-        "worktrees": _git(root, "worktree", "list", "--porcelain"),
    102-        "head": _git(root, "rev-parse", "HEAD"),
    103-    }
    104-
    105-
    106-SEEDS = ".sdlc/reports/seeds"
    107-# The one file outside a seed folder the seed path may write: `_reports()`'s `.gitignore`, which
    108-# keeps everything under `.sdlc/reports/` out of git.
    109-REPORTS_IGNORE = ".sdlc/reports/.gitignore"
    110-
    111-
    112-def _outside(before: dict, after: dict, seed: str) -> dict:
    113-    """The files written, changed or removed outside the seed's folder."""
    114-    inside = f"{SEEDS}/{seed}/"
    115-    keys = (before.keys() | after.keys()) - {REPORTS_IGNORE}
    116-    return {
    117-        k: k in after for k in keys if not k.startswith(inside) and before.get(k) != after.get(k)
    118-    }
    119-

### Call 7

Command:
    S=$(mktemp -d) && echo $S && cat > $S/e2e.sh <<'EOF'
    #!/bin/sh
    # usage: e2e.sh <worktree> <scratch>
    W=$1; H=$2/host
    mkdir -p $H/.sdlc/work $H/.claude
    cd $H || exit 1
    git init -q -b main
    printf '.claude/worktrees/\n' > .gitignore
    printf '{"enabledPlugins":{"sdlc-factory@sdlc":true}}\n' > .claude/settings.json
    cat > .sdlc/work/inbox.md <<'R'
    # Inbox

    ## [2026-10-01-1] [idea] Share drafts

    Theme: drafts

    Text.

    ## [2026-10-02-1] [bug] Saving twice

    Theme: drafts
    Severity: high

    Text.

    ## [2026-10-03-1] [idea] Keep drafts

    Theme: drafts

    Text.

    ## [2026-10-04-1] [nit] Tidy the draft list

    Theme: drafts
    Cost: S
    Raised: 2026-10-04

    Text.

    ## [2026-10-05-1] [idea] Keep logs

    Theme: logs

    Text.

    ## [2026-10-06-1] [nit] Trim the log

    Theme: logs
    Cost: S
    Raised: 2026-10-06

    Text.
    R
    git add -A && git commit -q -m init
    st() { uv run --quiet --script $W/scripts/sdlc.py status --all; }
    seed() { echo "--- seed $*"; uv run --quiet --script $W/plugins/factory/scripts/factory.py seed "$@" | grep -v '"intent_template"' | head -12; }
    echo "=== status, no drafts"; st
    seed 2026-10-05-1 2026-10-06-1
    echo "=== status, logs drafted"; st
    seed 2026-10-01-1 2026-10-03-1
    echo "=== status, two drafts"; st
    seed 2026-10-03-1
    seed 2026-10-01-1
    seed 2026-10-01-1 2026-10-03-1
    seed 2026-10-02-1 2026-10-04-1
    echo "=== status, theme group drafted"; st
    git status --porcelain
    EOF
    sh $S/e2e.sh "$PWD" $S
Exit: 0
Output:
    ■ Next up: 6
        drafts
          bug high  Saving twice  (66d)  → /sdlc-factory:build 2026-10-02-1 2026-10-04-1
          idea  Share drafts  (67d)  → /sdlc-factory:build 2026-10-01-1 2026-10-03-1
          idea  Keep drafts  (65d)  → held by seed 2026-10-01-1's draft
          nit S  Tidy the draft list  (64d)  → /sdlc:intent pay down the [drafts] nits
        logs
          idea  Keep logs  (63d)  → /sdlc-factory:build 2026-10-05-1 2026-10-06-1
          nit S  Trim the log  (62d)  → /sdlc:intent pay down the [logs] nits

    ■ Problems: 6
        ⚠  .sdlc/work/inbox.md: 2026-10-04-1 has no `Raised by: NNN-slug (pass)` line
        ⚠  .sdlc/work/inbox.md: 2026-10-04-1 has no `Paths:` line
        ⚠  .sdlc/work/inbox.md: 2026-10-04-1: Value must be one of med|low, got None
        ⚠  .sdlc/work/inbox.md: 2026-10-06-1 has no `Raised by: NNN-slug (pass)` line
        ⚠  .sdlc/work/inbox.md: 2026-10-06-1 has no `Paths:` line
        ⚠  .sdlc/work/inbox.md: 2026-10-06-1: Value must be one of med|low, got None

    ■ Needs you: 0
        nothing

### Call 8

Command:
    S=<tmp>/tmp.tAUzPbep5j; rm -rf $S/host/.sdlc/reports/seeds && cd $S/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/306-status-seed-groups/plugins/factory/scripts/factory.py seed 2026-10-02-1 2026-10-01-1 2026-10-03-1 2026-10-04-1
Exit: 0
Output:
        "2026-10-01-1",
        "2026-10-03-1"
      ],
      "fixes": [
        "2026-10-02-1"
      ],
      "nits": [
        "2026-10-04-1"
      ],
      "closes": [],
      "origin": "self",
      "intent_template": "<path-to-clone>/.claude/worktrees/306-status-seed-groups/templates/intent.md",
      "outcomes": null,
      "ids_from": "local",
      "base": "main",
      "worktree_setup": null,
      "depends_on": [],
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/306-status-seed-groups

### Call 9

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_next_up.py::test_a_themes_group_leaves_out_what_is_taken tests/test_next_up.py::test_a_seed_another_draft_holds_names_its_draft
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 40.35s

### Call 10

Command:
    sh <tmp>/tmp.tAUzPbep5j/e2e.sh "$PWD" <tmp>/tmp.tAUzPbep5j/run2
Exit: 0
Output:
    ■ Next up: 6
        drafts
          bug high  Saving twice  (66d)  → /sdlc-factory:build 2026-10-02-1 2026-10-04-1
          idea  Share drafts  (67d)  → /sdlc-factory:build 2026-10-01-1 2026-10-03-1
          idea  Keep drafts  (65d)  → held by seed 2026-10-01-1's draft
          nit S  Tidy the draft list  (64d)  → /sdlc:intent pay down the [drafts] nits
        logs
          idea  Keep logs  (63d)  → /sdlc-factory:build 2026-10-05-1 2026-10-06-1
          nit S  Trim the log  (62d)  → /sdlc:intent pay down the [logs] nits

    ■ Problems: 6
        ⚠  .sdlc/work/inbox.md: 2026-10-04-1 has no `Raised by: NNN-slug (pass)` line
        ⚠  .sdlc/work/inbox.md: 2026-10-04-1 has no `Paths:` line
        ⚠  .sdlc/work/inbox.md: 2026-10-04-1: Value must be one of med|low, got None
        ⚠  .sdlc/work/inbox.md: 2026-10-06-1 has no `Raised by: NNN-slug (pass)` line
        ⚠  .sdlc/work/inbox.md: 2026-10-06-1 has no `Paths:` line
        ⚠  .sdlc/work/inbox.md: 2026-10-06-1: Value must be one of med|low, got None

    ■ Needs you: 0
        nothing

