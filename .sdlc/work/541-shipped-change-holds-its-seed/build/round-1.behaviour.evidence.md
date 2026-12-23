# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e477a64b-e47d-4f7f-9914-05accce64b3c
Task: review

### Call 1

Command:
    cd .sdlc/work/541-shipped-change-holds-its-seed; ls -R . ; cat intent.md checks.md decisions.md; ls build; cat build/round-1.gate.md
Exit: 75
Output:
    541-shipped-change-holds-its-seed: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 2

Command:
    git log --oneline main..HEAD; git status --short; git diff main...HEAD --stat
Exit: 75
Output:
    541-shipped-change-holds-its-seed: the machine's slots stayed short for 303s, so the command didn't run

### Call 3

Command:
    ls -R .sdlc/work/541-shipped-change-holds-its-seed; git log --oneline main..HEAD; git status --short; git diff main...HEAD --stat
Exit: 0
Output:
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-ui.sessions
    reviewer-ux.sessions
    session-start.jsonl
    step.md
     M .sdlc/setup.json
     M docs/REFERENCE.md
     M guide/process.md
     M scripts/board.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_next_up.py
     M tests/test_sdlc.py
    ?? .sdlc/work/541-shipped-change-holds-its-seed/

### Call 4

Command:
    cd .sdlc/work/541-shipped-change-holds-its-seed; cat intent.md; cat decisions.md; cat notes.md plan.md build/round-1.gate.md build/round-1.md
Exit: 0
Output:
    - **The board agrees** (`test_the_register_leaves_out_a_shipped_changes_seed`): went red with `register()` put back on `open`.

    Everything is restored, and the named tests pass (420). Two existing tests now compare against `holding`, the list `status` passes. I didn't run the full suite.

    **Left in `notes.md`:** the `■ Bugs` count still reads `open`, so a bug fixed by a shipped change counts as open until its close.

    - FINDING: The Outcome says a seed that comes after a shipped change's seed "stays `waiting` … as it would for an open change", but behind an open change such a seed reads `ready`, with that change's number in `depends_on` (since 294). The
    - FINDING: The Approach says `next_up()`'s `live` set frees a dropped change's seed even if one is passed by mistake. It does so only for `After:` seeds and nits: the seed itself would read `building`. No caller passes a dropped change, so
    - DECISION: [default: spec] Should a seed that comes after a shipped change's seed read `ready` with a wait on that change, as behind an open change? Going ahead with that unless told otherwise.
      - OPTION: `ready`, with the shipped change in `depends_on` — the same rule for open and shipped, and the new change can be held until the first one closes; the seed is listed before that close
      - OPTION: `waiting` until the `Close` commit — follows the Outcome's words; needs a separate rule for shipped changes, and the seed would go from `ready` back to `waiting` when the first change ships
      - WHY: the Outcome's first line says a shipped change holds seeds "exactly as an open change does"

    ## Evidence

    ```
    $ uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_sdlc.py::test_a_dropped_change_frees_its_seed tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed tests/tes
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    $ git grep -n 'next_up(.*a\["' -- scripts
    ```

### Call 5

Command:
    git diff
Exit: 0
Output:
    +    said = json.loads(_status(root, monkeypatch, capsys, "--json"))["next_up"]
    +    assert said["seeds"] == found["seeds"] and said["startable"] == 2, said
    +    text = _status(root, monkeypatch, capsys, "--all")
    +    assert "1 being built" in text and "Reopen drafts — 009-reopen-drafts" in text, text
    +    assert "/sdlc:intent 2026-10-01-1" not in text, text
    +
    +
    +def test_a_dropped_change_frees_its_seed(tmp_path: Path, monkeypatch, capsys) -> None:
    +    """541: a dropped change, not yet closed, holds nothing: its seed is ready to build again."""
    +    root = _seed_taken(tmp_path, monkeypatch, "dropped")
    +    assert sdlc.analyze(root)["holding"] == []
    +    said = json.loads(_status(root, monkeypatch, capsys, "--json"))["next_up"]
    +    standing = said["seeds"]["2026-10-01-1"]
    +    assert (standing["state"], standing["change"]) == ("ready", None), standing
    +    assert "2026-10-01-1" in [r["id"] for r in said["items"]], said["items"]
    +    assert said["seeds"]["2026-10-02-1"]["state"] == "waiting"
    +    assert said["startable"] == 3, "the seed and both nits"
    +
    +
     # ---------------------------------------------------------------- 291: a held change's wait

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed; grep -n 'building\|def cmd_seed\b' plugins/factory/scripts/factory.py | grep -in 'seed\|take' | head -30; grep -n 'open_names\|def _milestone_verdicts' -A3 scripts/sdlc.py | head -50; echo "SDLC_CPUS=$SDLC_CPUS"; mktemp -d
Exit: 75
Output:
    541-shipped-change-holds-its-seed: the machine's slots stayed short for 301.9s, so the command didn't run

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed; grep -n 'building\|def cmd_seed\b' plugins/factory/scripts/factory.py | grep -in 'seed\|take' | head -30; grep -n 'open_names\|def _milestone_verdicts' -A3 scripts/sdlc.py | head -50; echo "SDLC_CPUS=$SDLC_CPUS"; mktemp -d
Exit: 75
Output:
    541-shipped-change-holds-its-seed: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 8

Command:
    S=$(mktemp -d) && cd "$S" && git init -q -b main . && git config user.email t@example.com && git config user.name T && mkdir -p .sdlc/work && printf '# Ideas\n\nSeeds.\n\n## [2026-10-01-1] [idea] Reopen drafts\n\nWhy.\n\n## [2026-10-02-1] [idea] Share drafts\n\nWhy.\nAfter: 2026-10-01-1\n' > .sdlc/work/inbox.md && git add . && git commit -qm init && git worktree add -q -b 009-reopen-drafts .claude/worktrees/009-reopen-drafts && mkdir -p .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts && printf -- '---\nid: 009\nslug: reopen-drafts\ntier: 1\nstage: shipped\ncreated: 2026-10-04\nupdated: 2026-10-04\nidea: 2026-10-01-1\n---\n\n# 009\n' > .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts/intent.md && W=<path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed && uv run --quiet --script "$W"/scripts/sdlc.py status --all && uv run --quiet --script "$W"/scripts/sdlc.py status --json | python3 -I -c 'import json,sys; d=json.load(sys.stdin); n=d["next_up"]; print(n["seeds"]); print(n["startable"], [i["id"] for i in n["items"]])'
Exit: 0
Output:
    ■ Landing: 1
        009  reopen-drafts                → /sdlc:close 009

    ■ Next up: 1
        (no theme)
          idea  Share drafts  (82d)  → /sdlc:intent 2026-10-02-1
        1 being built
          2026-10-01-1 Reopen drafts — 009-reopen-drafts

    ■ Problems: 4
        ⚠  .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
        ⚠  .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts: intent.md: no `## Problem` section. /sdlc:intent Step 1 — Interview (Problem) supplies it.
        ⚠  .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
        ⚠  .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.

    ■ Needs you: 0
        nothing
    {'2026-10-01-1': {'state': 'building', 'change': '009-reopen-drafts', 'after': [], 'depends_on': []}, '2026-10-02-1': {'state': 'ready', 'change': None, 'after': [{'id': '2026-10-01-1', 'title': 'Reopen drafts', 'open': True, 'change': '009
    1 ['2026-10-02-1']
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed

### Call 9

Command:
    uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_sdlc.py::test_a_dropped_change_frees_its_seed tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed tests/test_board.py::test_the_register_is_status_s_ranking tests/test_next_up.py::test_status_json_carries_each_seeds_standing
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 1.61s

### Call 10

Command:
    grep -n 'already takes it' -B8 plugins/factory/scripts/factory.py; grep -n 'next_up\|being built\|building' skills/intent/SKILL.md | head; grep -n 'open_names' -B3 -A8 scripts/sdlc.py | head -60
Exit: 0
Output:
    11192-    whose `idea:` names it or that fixed it (`_shipped_refs()`, a fix matched id to id alone),
    11193-    dropped when gone from the register and an `inbox-commit` `Retire`
    11194-    named it (`retired_entries()`, walked only when a seed has gone), or vanished with none of
    --
    11208-            if closed:
    11209-                rows.append({"entry": ident, "kind": "change", "verdict": "closed",
    11210-                             "change": closed["name"], "date": closed["close_date"]})  # fmt: skip
    11211:            elif any(names_change(n, ident) for n in open_names):
    11212-                rows.append({"entry": ident, "kind": "change", "verdict": "open"})
    11213-            else:
    11214-                rows.append({"entry": ident, "kind": "change", "verdict": "unknown"})
    11215-        for seed in item["groups"]["seeds"]:
    11216-            # A shipped change's `idea:` and the `Groups:` line each name the seed by id or by
    11217-            # title, compared as written: id to id, title to title. A bug the change fixed is
    11218-            # named by id alone, on its intent's `fixes:` or its `Close` commit's `Sdlc-Fixes:`.
    11219-            shipped = next(
    --
    11520-
    11521-    done = []
    11522-    if milestones:

