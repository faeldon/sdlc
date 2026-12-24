# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7addd494-f9e9-4608-96c2-167da49bccab
Task: build

### Call 1

Command:
    git status --short | head -30 && git log --oneline -3 && ls -la .sdlc/work/545-seed-notes-at-filing && cat .sdlc/work/545-seed-notes-at-filing/*.md
Exit: 0
Output:
    8dade6a3 Close 540-fenced-prompts-arent-a-scaffold
    f714598b A written spec whose fenced example holds prompt lines reads as written
    total 88
    drwxr-xr-x@  7 jafaeldon  staff    224 Dec 23 23:21 .
    drwxr-xr-x@  4 jafaeldon  staff    128 Dec 23 20:51 ..
    -rw-r--r--@  1 jafaeldon  staff   5982 Dec 23 22:41 checks.md
    -rw-r--r--@  1 jafaeldon  staff   6463 Dec 23 20:52 intent.md
    -rw-r--r--@  1 jafaeldon  staff   5126 Dec 23 23:21 plan.md
    drwxr-xr-x@ 12 jafaeldon  staff    384 Dec 23 23:52 runs
    -rw-r--r--@  1 jafaeldon  staff  17589 Dec 23 20:52 spec.md
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    ...
    </persisted-output>

### Call 2

Command:
    git grep -n "FILED_NOTES\|notes\.md\|seed-notes\|design notes" -- . ':!.sdlc/work' ':!CHANGELOG.md' | cut -c1-260
Exit: 0
Output:
    <persisted-output>
    Output too large (39.5KB). Full output saved to: <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-545-seed-notes-at-filing/7addd494-f9e9-4608-96c2-167da49bccab/tool-results/b5q6g4fza.txt

    Preview (first 2KB):
    .sdlc/setup.json:93:    "notes.md": "sha256:b7a4be5bca95078c",
    AGENTS.md:144:`/sdlc-factory:build <register id> …`, which drafts a seed group's intent, its design notes
    AGENTS.md:145:(`notes.md`, never committed: `seed` starts it from the ones kept when the seeds were filed, 545,
    AGENTS.md:146:and `open-seed` moves it to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec
    AGENTS.md:279:an uncommitted register edit, and `drop` a held entry. An entry's design notes are never in it:
    AGENTS.md:280:they are filed beside the main checkout's other ignored reports (`FILED_NOTES`), moved with the
    docs/CONTRIBUTING.md:390:| `templates/` | the shape of a file the plugin writes itself, each time it creates or rewrites one (the change artifacts, direction doc, issue, `inbox.md`, `notes.md`); a host overrides one in `.sdlc/templates/`; o
    docs/FEATURES.md:75:- **`filed notes`**: the design notes of an idea or bug with more to it than its entry says, drafted by `/sdlc:idea` or `/sdlc:bug` when it is filed, shown in the filing question, and kept in `.sdlc/reports/notes/<id>.md
    docs/FEATURES.md:101:- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch, and keeps its design notes when there is more to say. Specifi
    docs/FEATURES.md:102:- **`/sdlc:bug`**: files, retags or retires a bug in the register (`--retire <id> <reason>` and `--retag <id> <tag>` do it straight away), with its severity and the change that introduced it, and keeps its design notes
    docs/FEATURES.md:190:- **`notes.md`**: free-form notes; an unticked line is left undone, and ship carries or drops each. Specified: `templates/notes.md`. Depends on: `change`.
    docs/REFERENCE.md:764:first adds a seed to a repo with none, and `notes.md` what a change's `notes.md` starts as, when a
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing/.sdlc/work/545-seed-notes-at-filing && cat intent.md plan.md checks.md; ls -la runs
Exit: 0
Output:
    grep -qE '/sdlc:intent<br/>calls:.*take-notes, sync' docs/PROCESS.md
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`seed` starts it from the ones kept when the seeds were filed'
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'seed starts it from the ones kept when the seeds were filed'
    for f in AGENTS.md plugins/factory/README.md; do
      if tr -s '[:space:]' ' ' < "$f" | grep -qF "the supervisor's design notes of the discussion"; then echo "$f: old text"; exit 1; fi
    done
    ```
    total 152
    drwxr-xr-x@ 12 jafaeldon  staff    384 Dec 23 23:52 .
    drwxr-xr-x@  7 jafaeldon  staff    224 Dec 23 23:21 ..
    -rw-r--r--@  1 jafaeldon  staff     74 Dec 23 23:53 builder.sessions
    -rw-r--r--@  1 jafaeldon  staff    380 Dec 23 20:49 costs.jsonl
    -rw-r--r--@  1 jafaeldon  staff  15233 Dec 23 23:57 machine-use.jsonl
    -rw-r--r--@  1 jafaeldon  staff  10132 Dec 23 23:57 machine-waits.jsonl
    -rw-r--r--@  1 jafaeldon  staff     76 Dec 23 23:52 owed.md
    -rw-r--r--@  1 jafaeldon  staff    394 Dec 23 23:53 session-start.jsonl
    -rw-r--r--@  1 jafaeldon  staff  17589 Dec 23 20:51 spec-draft.md
    -rw-r--r--@  1 jafaeldon  staff   2212 Dec 23 20:49 spec-questions.md
    -rw-r--r--@  1 jafaeldon  staff     37 Dec 23 20:45 spec-writer.sessions
    -rw-r--r--@  1 jafaeldon  staff    119 Dec 23 23:52 step.md

### Call 4

Command:
    git diff --stat && git status --short --ignored | grep -v '^ M' | head; git log -1 --format=%cd; date; for f in .sdlc/work/545-seed-notes-at-filing/runs/*; do echo "== $f"; head -c 1500 "$f"; echo; done
Exit: 0
Output:
    - **One shared file, or notes for each seed?** Notes for each seed, repeating what they share, as your notes say. The join drops a text it already holds whole.
    - **Does `seed` copy the filed notes, or does the supervisor rewrite them?** `seed` copies them (R10). The filed ones stay until `open-seed`, so a `no` at the build question loses nothing.
    - **Does `/sdlc:intent` move the notes itself?** No, it runs a new command, `take-notes <NNN>` (R6). That works from any checkout and reads the seeds from the written intent.
    - **What happens when the change is dropped?** The notes go back to each seed before the drop is recorded (R8). A group's seeds each get the whole text.

    **For you to decide**

    - **Close removing leftover notes (R9).** Autopilot builds from the entry alone, so its seeds' notes would otherwise stay in the main checkout for good. Fixing that touches `scripts/closing.py`, which gets the deep review. Without R9 the ch
    - **`/sdlc:spec` reading the notes (R21).** The intent's file list leaves this skill out, but its Outcome says the spec runs read the notes, and today the hand one doesn't. Without R21, notes moved by `/sdlc:intent` reach only a factory spe
    - **Editing an existing entry.** Discussing a filed seed
    == .sdlc/work/545-seed-notes-at-filing/runs/spec-writer.sessions
    1e4be43f-8282-4edd-bc23-807e4cf81cfc

    == .sdlc/work/545-seed-notes-at-filing/runs/step.md
    STEP: build
    ROUND: 1
    LIMIT: 3
    REVIEWERS: code, security, test, behaviour, docs
    SINCE: 2026-12-23T15:52:46Z
    DEPTH: full

### Call 5

Command:
    git diff scripts/ > /tmp/545-scripts.diff; wc -c /tmp/545-scripts.diff; head -c 26000 /tmp/545-scripts.diff
Exit: 75
Output:
    545-seed-notes-at-filing: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 6

Command:
    git diff plugins/factory/scripts plugins/factory/README.md plugins/factory/agents plugins/factory/prompts
Exit: 0
Output:
    @@ -12974,13 +13007,15 @@ def cmd_open_seed(root: Path, seed: str) -> int:
                 _vouch(main, change, change / run_records.SESSION_STARTS, trusted)
         # The design notes go to the worktree's ignored `.sdlc/reports/`, where the change's later
         # spec runs read them, never into its folder, which is committed (486 R10). A rerun finds
    -    # them moved.
    +    # them moved. The ones filed with the group's entries are in them, and go once they are there
    +    # (545); the folder's go last, so a rerun after any stop finds what is left to do.
         notes = folder / SEED_NOTES
         if notes.is_file():
    -        target = tree / CHANGE_NOTES
             _reports(tree)
    -        target.unlink(missing_ok=True)
    -        shutil.move(notes, target)
    +        shutil.copyfile(notes, tree / run_records.CHANGE_NOTES)
    +        if failed := remove_filed_notes(main, [e["id"] for e in _group_of(folder)]):
    +            out["notes_failed"] = failed
    +        notes.unlink()
         try:
             record_closes(main, change)
         except OSError as e:

### Call 7

Command:
    git diff skills/idea skills/bug
Exit: 0
Output:
    +register and commits it there, refusing if the main checkout has anything uncommitted or isn't on
    +`git.base`, then puts the entry back as it was in the worktree, which gets it from `git.base` when
    +it next comes up to date. On a refusal, say what it printed and stop. It never pushes.
    +
    +**Then the notes, once it is committed.** `Write` them as approved to the `path` that `notes` in
    +its report gives for the id, in the main checkout from anywhere. A null `path` means git wouldn't
    +ignore them there: write none, and give its `why`. For a retirement, `notes_removed` names the entry
    +whose notes went with it, and `notes_failed` any the script couldn't remove.

     ## Step 6 — Report and stop

    -Give the commit, the entry's id, and the next action: the command `status` names for it when the human
    -wants it built now, which starts the change that builds it (`/sdlc-factory:build` with the factory
    -enabled, `/sdlc:intent` otherwise), or nothing, and `/sdlc:status` puts it forward.
    +Give the commit, the entry's id, where its notes are when it has any, and the next action: the
    +command `status` names for it when the human wants it built now, which starts the change that builds
    +it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), or nothing, and
    +`/sdlc:status` puts it forward.

     ## Out of scope

### Call 8

Command:
    git diff skills/drop skills/intent skills/spec plugins/factory/skills AGENTS.md docs
Exit: 0
Output:
     enters the host's issue records (`upstream_send()`). And `/sdlc:review-pr`'s workspace in the git
     common dir (`REVIEW_DIR`): the pull request as read and the review drafted of it, which sends
     nothing and dirties no checkout. And the factory's seed path,
    -`/sdlc-factory:build <register id> …`, which drafts a seed group's intent, the supervisor's
    -design notes of the discussion it was designed in (`notes.md`, never committed: `open-seed` moves
    -them to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec (the
    -spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
    +`/sdlc-factory:build <register id> …`, which drafts a seed group's intent, its design notes
    +(`notes.md`, never committed: `seed` starts it from the ones kept when the seeds were filed, 545,
    +and `open-seed` moves it to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec
    +(the spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
     which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
     command until `open-seed` runs after the yes, refusing a draft, the notes, group or setup command
     that changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). And the factory's
    @@ -276,8 +276,11 @@ branch in the main checkout, so an entry never rides on a change's branch, where
     it and every landing would conflict on it. What ship and the factory's landing file or retire is
     held in the change's `entries.md` (`held_entries()`, the factory's copies pinned), and close commits
     it into the register only inside the `Close` commit, under the same `_main_lock()`; `ship` refuses
    ...
    </persisted-output>

### Call 9

Command:
    git diff scripts/
Exit: 0
Output:
     def _open_claims(home: Path) -> list[tuple[str, str]]:
    @@ -12022,6 +12217,8 @@ def _inbox_commit(root: Path, home: Path, state: dict, report: dict) -> int:
                 reason_lines.append(f"Reason {k}: {given[k]}")
         unused = [k for k in given if k not in actions["Retire"]]
         refusals += [f"--reason {k}: no entry by that id was removed" for k in unused]
    +    refusals += [f"--notes {k}: this commit files no entry by that id"
    +                 for k in state["notes"] if k not in actions["File"]]  # fmt: skip
         if refusals:
             return 1
         parts = [f"{s} {', '.join(i)}" for s, i in actions.items() if i]
    @@ -12061,6 +12258,9 @@ def _inbox_commit(root: Path, home: Path, state: dict, report: dict) -> int:
                 _splice_entries(tree_text, tree_head, ids), encoding="utf-8", newline="\n"
             )
             report["done"].append("worktree")
    +    report.update(remove_filed_notes(home, actions["Retire"]))
    +    if state["notes"]:
    +        report["notes"] = notes_paths(home, state["notes"])
         return 0

### Call 10

Command:
    git diff tests/test_bugs.py tests/test_register_lands.py tests/test_pull_request.py
Exit: 0
Output:
    +        intent.write_text(text, encoding="utf-8", newline="\n")
    +        assert sdlc.cmd_drop(tree, "001") == 0
    +    else:
    +        _ship(root, tree, folder)
    +        early = SimpleNamespace(main=root, branch=folder.name, report={})
    +        sdlc.closing._step_remove_notes(early)
    +        assert early.report == {}, "the register still holds both entries"
    +    monkeypatch.chdir(root)
    +    code, out = _close(root, "001", capsys)
    +    assert code == 0 and "delete branch" in out["done"], out
    +    left = sorted(p.stem for p in filed.iterdir())
    +    if case == "dropped":
    +        assert left == ["2026-10-01-1", *ids] and "notes_removed" not in out
    +    elif case == "stuck":
    +        assert out.get("notes_removed") == ["2026-10-01-2"], out
    +        assert left == ["2026-10-01-1", ids[1]]
    +        assert "2026-10-01-5" in str(out.get("notes_failed")) and out["refusals"] == []
    +    else:
    +        assert left == ["2026-10-01-1"] and out.get("notes_removed", []) == ids
    +        assert not {"notes_removed", "notes_failed"} & set(out) or case == "landed"

### Call 11

Command:
    git diff tests/test_factory_seed.py tests/test_output_checks.py tests/test_board.py tests/test_skills.py tests/test_stage_lifecycle.py tests/test_adoption.py tests/test_config_resolution.py tests/test_prompts.py tests/prompts
Exit: 0
Output:
    +        "design notes",
    +        "retirement",
    +        "the body as rendered",
    +    ],
         "sdlc:triage": ["entries", "`Issue:`", "`closes:`", "needs-info question"],
         "sdlc:review-pr": ["`review-pr --render`'s `preview`"],
         "sdlc:intent": ["frontmatter", "`## Problem`", "`## Outcome`"],
    diff --git a/tests/test_stage_lifecycle.py b/tests/test_stage_lifecycle.py
    index 248b97a3..8a12138b 100644
    --- a/tests/test_stage_lifecycle.py
    +++ b/tests/test_stage_lifecycle.py
    @@ -810,7 +810,7 @@ NAMES = {
         ),
         ("shipped dropped", "plan spike design build test ship"): (
             "closing._close_preview sdlc._open_change_names sdlc.cmd_groups sdlc.cmd_mark_spec "
    -        "sdlc.held_by_rebase sdlc.load_change sdlc.ready_to_close"
    +        "sdlc.cmd_take_notes sdlc.held_by_rebase sdlc.load_change sdlc.ready_to_close"
         ),
         ("shipped", "plan spike design build test ship dropped"): (
             "closing._through_pr factory._commit_failed run_records.landed_tip sdlc._shipped"

### Call 12

Command:
    sed -n 1610,1720p scripts/closing.py; grep -n "_run_close_steps\|_drop_record\|def _finish_steps\|_step_tell_issues" scripts/closing.py; echo ----; sed -n 12095,12235p scripts/sdlc.py; grep -n '"seed"\|cmd_seed' plugins/factory/scripts/*.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:364:    ranked_in_run = {r["seed"] for r in (state or {}).get("ranking") or []}
    plugins/factory/scripts/autopilot.py:384:        place = {r["seed"]: r["place"] for r in ranking}
    plugins/factory/scripts/autopilot.py:414:    """`RANKING_FILE`'s lines (513 R5), each `{"seed", "place", "priority", "by", "why"}` in its
    plugins/factory/scripts/autopilot.py:454:            lines.append({"seed": seed, "place": places[-1], "priority": priority.lower(),
    plugins/factory/scripts/autopilot.py:1113:            wave = [w["seed"] for w in plan["wave"]]
    plugins/factory/scripts/autopilot.py:1164:            row = {"seed": seed, "tier": int(tier.group(1)), "why": why, "group": group["risk"]}
    plugins/factory/scripts/autopilot.py:1168:            row = {"seed": seed, "why": why, "group": group["risk"]}
    plugins/factory/scripts/autopilot.py:1178:            row = {"seed": seed, "kind": kind, "why": why}
    plugins/factory/scripts/autopilot.py:1194:    if ordered and (pair := out_of_order([w["seed"] for w in plan["wave"]], ids)):
    plugins/factory/scripts/autopilot.py:1253:    ranked = {r["seed"]: r for r in state.get("ranking") or []}
    plugins/factory/scripts/autopilot.py:1312:        return {"seed": seed, "hold": "its Issue: line isn't #N, so its closes: can't be written",
    plugins/factory/scripts/autopilot.py:1320:        return {"seed": seed, "hold": f"the intent-writer failed: {why}", "results": [result]}
    plugins/factory/scripts/autopilot.py:1327:        return {"seed": seed, "hold": "the intent-writer's draft has no slug or tier 1|2",
    plugins/factory/scripts/autopilot.py:1330:        return {"seed": seed, "hold": f"tier {tier} is past the run's level "
    plugins/factory/scripts/autopilot.py:1345:        return {"seed": seed, "hold": f"sdlc.py new refused: {said.strip()[-300:]}",
    plugins/factory/scripts/autopilot.py:1349:        return {"seed": seed, "hold": f"{created} has no worktree", "results": [result]}
    plugins/factory/scripts/autopilot.py:1362:    return {"seed": seed, "change": created, "worktree": str(tree), "tier": int(tier),
    plugins/factory/scripts/autopilot.py:1456:    lines = {w["seed"]: w for w in (planned.get("plan") or {}).get("wave") or []}
    plugins/factory/scripts/autopilot.py:1743:            state["seeds"][left["seed"]] = {"change": None, "left": left["kind"],
    plugins/factory/scripts/autopilot.py:1748:        seed = opened["seed"]

### Call 13

Command:
    grep -n "^ENTRY_ID_RE\|^HEADING_RE\|^ENTRY_RE\|^ENTRY_HEAD" -A3 scripts/sdlc.py scripts/run_records.py; grep -n "def parse_entries" -A60 scripts/sdlc.py scripts/run_records.py | head -90; grep -n "def _group_of" -A14 plugins/factory/scripts/factory.py
Exit: 0
Output:
    scripts/sdlc.py-2391-    kind, value = entry_ref(ref)
    scripts/sdlc.py-2392-    if kind == "id":
    scripts/sdlc.py-2393-        return entry.get("id") == value
    scripts/sdlc.py-2394-    return _seed_title(entry["title"]) == value
    scripts/sdlc.py-2395-
    12860:def _group_of(folder: Path) -> list[dict]:
    12861-    """Each entry `entry.md` holds, as `seed` gave it: `id`, `kind` (its tag), `closes` and
    12862-    `origin` (`entry_fields()`)."""
    12863-    path = folder / run_records.SEED_ENTRY
    12864-    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    12865-    return [{"id": i, **entry_fields(e)} for i, e in run_records.seed_entries(text)]
    12866-
    12867-
    12868-def _group_closed(main: Path, group: list[dict], read=None) -> list[str]:
    12869-    """Why the group can't open now: an idea or bug no longer among `status`'s open seeds, said
    12870-    as `seed` says it (`not_open()`), or a nit an open change took (`_seed_nits()`, read only
    12871-    when the group holds a nit, from `read` when given)."""
    12872-    items, _, why, seeds = _seed_items(main)
    12873-    if why:
    12874-        return [why]

### Call 14

Command:
    echo "cpus=$SDLC_CPUS"; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_bugs.py tests/test_register_lands.py tests/test_factory_seed.py tests/test_output_checks.py tests/test_skills.py tests/test_feature_map.py
Exit: 0
Output:
    cpus=1
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    ........................................................................ [ 40%]
    ........................................................................ [ 48%]
    ........................................................................ [ 56%]
    ........................................................................ [ 64%]
    ........................................................................ [ 72%]
    ........................................................................ [ 80%]
    ........................................................................ [ 88%]
    ........................................................................ [ 96%]
    ..............................                                           [100%]
    894 passed in 183.66s (0:03:03)

### Call 15

Command:
    git diff > "$TMPDIR/545-before.diff" && shasum "$TMPDIR/545-before.diff"; wc -l < "$TMPDIR/545-before.diff"; grep -n '"notes": str(home / run_records' scripts/sdlc.py; grep -n 'elif not fenced and line.strip() in prompts' scripts/sdlc.py; grep -n 'if why := notes_unignored(tree\|def notes_unignored\|joined = run_records.joined_notes(\[had, \*\|if stage in ("shipped", "dropped"):\|if joined != had:\|remove_filed_notes(home, actions\|if state\["notes"\]:\|report\["notes"\] = notes_paths\|in state\["notes"\] if k not in' scripts/sdlc.py; grep -n 'if i not in held' scripts/closing.py; grep -n 'if filed and not notes\|joined_notes(texts_filed)\|failed := remove_filed_notes' plugins/factory/scripts/factory.py; grep -n "def _reports_dir" -A22 scripts/sdlc.py; grep -n "def seed_drafts" -A40 scripts/run_records.py; head -30 scripts/board.py | cat -n; grep -n "then its design notes" skills/idea/SKILL.md
Exit: 0
Output:
        12	factory. A run the factory stopped (`runs/stopped.md`, at `stage: build`) needs the person, with
        13	the record's problems and its way on, read by `run_records.read_stop()` as `status` reads
        14	it, but for a `mend` stop its supervisor is mending (`run_records.mending()`,
        15	`sdlc.mend_running()`), which stays Building, its track at the mended role's step. Its card's step
        16	track is the step the
        17	supervisor's last reading named (`runs/step.md`), timed against the median of that step in closed
        18	factory runs, read from history once per base-branch tip and kept in memory. A first spec draft
        19	records no step: a card at `plan` or `design` whose spec is still a scaffold shows a `spec` step,
        20	running while its newest spec-writer session hasn't returned, else waiting on the person once its
        21	draft is in (`_spec_progress()`, 319). A change landing (at
        22	`test` or `shipped` with a `runs/land-step.md`) shows the landing's track instead, from the step
        23	its last landing command recorded, a stop with its problems; a train card that isn't stopped says
        24	it runs unattended only while another process holds the train's run lock
        25	(`run_records.TRAIN_RUN_LOCK`, in the git common dir, the name `train.py` locks,
        26	tried by `sdlc.train_run_held()`), opened read-only and never created, and tried only while such
        27	a card exists, so `land-step.md` alone never claims a live loop; with the lock free, the card is
        28	under Needs you, its loop not running (401), as `status` reads it. Nothing
        29	here writes: four GET routes, every other method refused, `/file` serves only a file inside an
        30	open change's own folder, and `/autopilot` only the current autopilot run's `escalations.md` or
    191:will be appended, then its design notes when it has any (for an edit, the entry as it becomes; for

### Call 16

Command:
    uv run --group dev pytest -q --tb=line tests/test_bugs.py tests/test_register_lands.py tests/test_pull_request.py tests/test_factory_seed.py tests/test_board.py tests/test_output_checks.py tests/test_skills.py -k "filed_notes or notes_go or refuses_notes or git_doesnt_ignore or without_notes or retirement_removes or take_notes or drop_puts or drop_with_no or notes_of_what or notes_it_has or names_the_notes or fenced_prompt or names_its_preview or skill_runs_has_a_rule"; true
Exit: 0
Output:
    FAILED tests/test_bugs.py::test_inbox_commit_without_notes_is_as_before - Ass...
    FAILED tests/test_bugs.py::test_a_retirement_removes_the_seeds_notes[retired]
    FAILED tests/test_bugs.py::test_a_retirement_removes_the_seeds_notes[stuck]
    FAILED tests/test_bugs.py::test_take_notes_moves_a_changes_filed_notes[existing]
    FAILED tests/test_bugs.py::test_take_notes_refuses_and_is_never_preapproved
    FAILED tests/test_bugs.py::test_a_drop_puts_the_notes_back - AssertionError: ...
    FAILED tests/test_register_lands.py::test_close_removes_the_notes_of_what_it_retires[landed]
    FAILED tests/test_register_lands.py::test_close_removes_the_notes_of_what_it_retires[stuck]
    FAILED tests/test_pull_request.py::test_a_merged_change_s_seeds_lose_their_filed_notes
    FAILED tests/test_factory_seed.py::test_seed_starts_from_the_filed_notes[group]
    FAILED tests/test_factory_seed.py::test_seed_keeps_the_notes_it_has_and_discard_keeps_the_filed_ones
    FAILED tests/test_factory_seed.py::test_open_seed_removes_the_filed_notes[moved]
    FAILED tests/test_factory_seed.py::test_open_seed_removes_the_filed_notes[stopped]
    FAILED tests/test_factory_seed.py::test_nothing_else_names_the_notes - Assert...
    FAILED tests/test_board.py::test_filed_notes_are_no_seed_card - AssertionErro...
    FAILED tests/test_output_checks.py::test_a_fenced_prompt_line_is_no_gap[spec]
    FAILED tests/test_output_checks.py::test_a_fenced_prompt_line_is_no_gap[intent]
    FAILED tests/test_skills.py::test_every_wait_names_its_preview[sdlc:idea] - A...
    FAILED tests/test_skills.py::test_every_command_a_skill_runs_has_a_rule[sdlc:intent]
    22 failed, 69 passed, 1821 deselected in 23.01s

### Call 17

Command:
    git diff | diff - "$TMPDIR/545-before.diff" && echo RESTORED
Exit: 0
Output:
    RESTORED

### Call 18

Command:
    uv run --group dev pytest -q --tb=line tests/test_bugs.py -k "never_dirty or git_doesnt_ignore or take_notes_refuses"; true
Exit: 0
Output:
    FFF                                                                      [100%]
    =================================== FAILURES ===================================
    E   AssertionError: {'commit': 'File 2026-10-02-1', 'entries': [{'action': 'File', 'id': '2026-10-02-1'}], 'refusals': [], 'done': ['commit'], ...}
        assert (('2026-10-02-...6-10-02-1.md') == ('2026-10-02-1', None)

          At index 1 diff: '<tmp>/pytest-of-<user>/pytest-5160/test_inbox_commit_gives_no_pat0/repo/.sdlc/reports/notes/2026-10-02-1.md' != None
          Use -v to get more diff)
    <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing/tests/test_bugs.py:1396: AssertionError: {'commit': 'File 2026-10-02-1', 'entries': [{'action': 'File', 'id': '2026-10-02-1'}], 'refusals': [], 'done': ['com
    E   AssertionError: assert '?? .sdlc/rep...26-10-02-1.md' == ''

          + ?? .sdlc/reports/notes/2026-10-02-1.md
    <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing/tests/test_bugs.py:1457: AssertionError: assert '?? .sdlc/rep...26-10-02-1.md' == ''
    E   AssertionError: {'change': '001-x', 'notes': ['2026-10-01-1'], 'path': '<tmp>/pytes.../pytest-5160/test_take_notes_refuses_and_is0/repo/.claude/worktrees/001-x/.sdlc/reports/notes.md',
        assert (0 == 1)
    <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing/tests/test_bugs.py:1569: AssertionError: {'change': '001-x', 'notes': ['2026-10-01-1'], 'path': '<tmp>/pyt
    =========================== short test summary info ============================
    FAILED tests/test_bugs.py::test_inbox_commit_gives_no_path_git_doesnt_ignore
    FAILED tests/test_bugs.py::test_filed_notes_never_dirty_the_checkout - Assert...
    FAILED tests/test_bugs.py::test_take_notes_refuses_and_is_never_preapproved
    3 failed, 97 deselected in 40.20s

### Call 19

Command:
    git diff | diff - "$TMPDIR/545-before.diff" && echo RESTORED; echo "--- one file"; git grep -nE "writes one file|one file, the inbox" -- skills plugins docs README.md AGENTS.md scripts guide; echo "--- work.*"; git grep -nE "work\.(register|ignored|ignores|root)" -- docs README.md AGENTS.md skills plugins guide | cut -c1-200; echo "--- intent calls"; git grep -nE "groups, nits, new" -- docs README.md plugins skills guide | cut -c1-200; echo "--- inbox-commit"; git grep -n "inbox-commit" -- docs README.md plugins/factory/README.md guide | cut -c1-220; echo "--- old notes wording"; git grep -niE "supervisor's (design )?(notes|reading)|open-seed.{0,40}(moves|notes)|notes of the discussion" -- docs README.md AGENTS.md plugins skills guide scripts evals | cut -c1-240
Exit: 0
Output:
    docs/REFERENCE.md:1083:  or commit that did it), `wontfix`, `not-a-bug` or `duplicate`. `inbox-commit
    docs/REFERENCE.md:2207:(an `inbox-commit` subject since says `Retire` with its id), `carried` (still in the register) or
    docs/REFERENCE.md:2768:the register in an `inbox-commit` `Retire`, matched by id or by its title as the register held it, or `vanished` with none of
    --- old notes wording
    AGENTS.md:146:and `open-seed` moves it to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec
    docs/REFERENCE.md:1049:| `/sdlc-factory:build <id>` takes it | copied into the seed folder's `notes.md`, added to there, and moved to the same place in the worktree by `open-seed`, which removes the filed ones; a no leaves them |
    plugins/factory/README.md:1287:git, and `open-seed` moves what the change keeps into it:
    plugins/factory/README.md:1296:                                spec-writer; open-seed moves them to the worktree's ignored
    plugins/factory/README.md:1814:  and its `open-seed` removes them. A change's, `.sdlc/reports/notes.md` in its worktree, are
    plugins/factory/README.md:1815:  written by `open-seed` or by core's `take-notes`, read by the spec-writer, and put back by core's
    plugins/factory/scripts/factory.py:11760:# What `open-seed` moves from the seed folder into the change's, as they are: the spec-writer's
    plugins/factory/scripts/factory.py:11770:# The supervisor's design notes of the discussion a change was designed in (486), never
    plugins/factory/scripts/factory.py:12656:    # The supervisor's design notes, shown beside the drafts and hashed with them (486 R8, R9).
    plugins/factory/skills/build/seed.md:67:it is, a discussion with the person or a supervisor's reading, and stays as it is. When the seed
    plugins/factory/skills/build/seed.md:75:`open-seed` moves them to the change's worktree's ignored `.sdlc/reports/notes.md`, never into its
    scripts/run_records.py:3627:# The supervisor's design notes, never committed. A seed's, `<id>.md` in this folder of the main
    skills/bug/SKILL.md:186:> The supervisor's reading, not discussed; shown in the filing question on <today's date>.
    skills/idea/SKILL.md:157:> The supervisor's reading, not discussed; shown in the filing question on <today's date>.
    skills/intent/SKILL.md:71:discussion hold what the person decided, so don't ask it again; a supervisor's reading is a
    skills/spec/SKILL.md:55:hold what the person decided. A supervisor's reading is a proposal, not the person's decision:

### Call 20

Command:
    grep -n "reads the notes\|drop --check\|removes the seed folder\|cmd_seed\b\|factory.py seed\b" plugins/factory/README.md docs/*.md | cut -c1-260; awk 'length > 100 {print FILENAME": "FNR": "length}' plugins/factory/skills/build/seed.md skills/drop/SKILL.md skills/idea/SKILL.md skills/bug/SKILL.md | head -40; grep -n "take-notes. refuses" -A3 docs/REFERENCE.md; ls evals 2>/dev/null; grep -rn "idea" evals --include=*.yaml --include=*.md --include=*.json -l | head
Exit: 0
Output:
    skills/bug/SKILL.md: 238: 112
    skills/bug/SKILL.md: 239: 224
    skills/bug/SKILL.md: 250: 104
    skills/bug/SKILL.md: 281: 117
    1053:An edit or a retag leaves them as they are. `take-notes` refuses an id that names no single open
    1054-change, a dropped change and a checkout whose git doesn't ignore the path; rerun, it changes no
    1055-text.
    1056-
    close
    fixtures
    idea
    intent
    intent-product
    scaffold.sh
    setup
    ship
    ship-behaviour
    ship-open-finding
    spec
    (eval):1: no matches found: --include=*.yaml

### Call 21

Command:
    python3 - <<'E'
    import pathlib
    def sub(f,a,b):
        p=pathlib.Path(f); t=p.read_text(encoding="utf-8"); assert t.count(a)==1,(f,t.count(a)); p.write_text(t.replace(a,b),encoding="utf-8",newline="\n")
    sub("docs/REFERENCE.md","""that names no single open
    change, a dropped change and a checkout whose git doesn't ignore the path; rerun, it changes no
    text.
    ""","""that names no single open
    change, a shipped or dropped change and a checkout whose git doesn't ignore the path; rerun, it
    changes no text.
    """)
    sub("plugins/factory/skills/build/seed.md","""source line, a discussion or a reading nobody discussed (the preview names them in one line, `notes.path` and `notes.lines`); for a
    Tier 2 with a spec draft, the spec draft and its questions; then the run, as Step 1 shows it for a
    ""","""source line, a discussion or a reading nobody discussed (the preview names them in one line,
    `notes.path` and `notes.lines`); for a
    Tier 2 with a spec draft, the spec draft and its questions; then the run, as Step 1 shows it for a
    """)
    E
    git diff --stat docs/REFERENCE.md plugins/factory/skills/build/seed.md
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 4, in <module>
      File "<stdin>", line 3, in sub
    TypeError: write_text() got an unexpected keyword argument 'newline'
     docs/REFERENCE.md                    | 22 ++++++++++++++++++++++
     plugins/factory/skills/build/seed.md | 35 ++++++++++++++++++++++-------------
     2 files changed, 44 insertions(+), 13 deletions(-)

### Call 22

Command:
    sed -n 108,122p plugins/factory/skills/build/seed.md; uv run --quiet --script scripts/sdlc.py accept --help | head -30; uv run --quiet --script scripts/sdlc.py vet 545 | tail -20; cat .sdlc/work/545-seed-notes-at-filing/runs/step.md; which claude
Exit: 0
Output:
    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)
    usage: sdlc.py [-h]
                   {status,new,checkout,vet,ship,next,undone,bugs,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,deployed,pr-check,
    sdlc.py: error: unrecognized arguments: 545
    STEP: build
    ROUND: 1
    LIMIT: 3
    REVIEWERS: code, security, test, behaviour, docs
    SINCE: 2026-12-23T15:52:46Z
    DEPTH: full
    <home>/.nvm/versions/node/v20.0.0/bin/claude

### Call 23

Command:
    grep -n "def acceptance" -A45 scripts/sdlc.py | head -90; grep -n "def cmd_accept" -A40 scripts/sdlc.py | grep -n "write\|record" 
Exit: 0
Output:
    2012-            else:
    2013-                if sh:
    2014-                    sections[-1][1].append("\n".join(fence))
    2015-                fence = None
    2016-            continue
    2017-        if fence is not None:
    2018-            fence.append(line)
    2019-        elif line.startswith("## "):
    2020-            sections.append((line[3:].strip(), [], []))
    2021-        elif m := CHECK_LIMIT_RE.match(line):
    2022-            sections[-1][2].append(m.group(1))
    2023-    if fence is not None:
    2024-        out["problems"].append(f"{CHECKS}: a fenced block is never closed")
    2025-        return out
    2026-    seen: set[str] = set()
    2027-    for name, blocks, limits in sections:
    2028-        if name is None:
    2029-            if blocks:
    2030-                out["problems"].append(f"{CHECKS}: an `sh` block above the first `## ` check")
    2031-            continue

### Call 24

Command:
    uv run --quiet --script scripts/sdlc.py accept 545; echo "exit $?"; git status --short .sdlc; ls .sdlc/work/545-seed-notes-at-filing
Exit: 0
Output:
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "eef6f3ad7a2129f52544bb1fe9de63b99be7397c",
      "problems": [],
      "warnings": []
    }
    exit 0
    ?? .sdlc/work/545-seed-notes-at-filing/
    checks.md
    intent.md
    plan.md
    runs
    spec.md

### Call 25

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 545
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 26

Command:
    uv run --group dev pytest -q tests/test_bugs.py tests/test_register_lands.py tests/test_pull_request.py tests/test_factory_seed.py tests/test_board.py tests/test_output_checks.py tests/test_skills.py tests/test_feature_map.py -k "notes or fenced_prompt or names_its_preview or has_a_rule or feature_map or retirement_removes or loses_their"
Exit: 0
Output:
    ........................................................................ [ 60%]
    ...............................................                          [100%]
    119 passed, 1808 deselected in 40.46s

### Call 27

Command:
    uv run --quiet --script scripts/sdlc.py accept 545
Exit: 0
Output:
        },
        {
          "name": "Docs",
          "command": "set -e\nr=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md)\nfor s in '.sdlc/reports/notes/<id>.md' '`work.notes`' 'inbox-commit --notes <id>' 'sdlc.py take-notes <NNN>'; do\n  printf '%s' \"$r\" | grep -qF -- \"$s\" || { echo
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "eef6f3ad7a2129f52544bb1fe9de63b99be7397c",
      "problems": [],
      "warnings": []
    }

### Call 28

Command:
    ! git grep -n "It writes one file, the inbox" -- skills plugins docs README.md AGENTS.md scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 29

Command:
    ! git grep -nE "groups, nits, new, sync" -- docs README.md AGENTS.md plugins skills scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 30

Command:
    git diff | diff - "$TMPDIR/545-before.diff"; rm -f "$TMPDIR/545-before.diff"; git status --short | grep -v '^ M'; git log -1 --format='%h %s'; git diff --quiet HEAD -- .sdlc/work/inbox.md && echo register-untouched
Exit: 0
Output:
    < @@ -106,10 +112,10 @@ Then show, naming the seeds:
    ---
    > @@ -106,8 +112,8 @@ Then show, naming the seeds:
    437,438d436
    < -Tier 2 with a spec draft, the spec draft and its questions; then the run, as Step 1 shows it for a
    < -change. Say that the only spend so
    440,442c438,440
    < +source line, a discussion or a reading nobody discussed (the preview names them in one line,
    < +`notes.path` and `notes.lines`); for a Tier 2 with a spec draft, the spec draft and its questions;
    < +then the run, as Step 1 shows it for a change. Say that the only spend so
    ---
    > +source line, a discussion or a reading nobody discussed (the preview names them in one line, `notes.path` and `notes.lines`); for a
    >  Tier 2 with a spec draft, the spec draft and its questions; then the run, as Step 1 shows it for a
    >  change. Say that the only spend so
    444,445d441
    <  the spec is drafted once the hold is released), and that nothing exists yet but the seed folder.
    <  Then ask Step 2's question.
    ?? .sdlc/work/545-seed-notes-at-filing/
    eef6f3ad File 2026-12-23-17
    register-untouched

