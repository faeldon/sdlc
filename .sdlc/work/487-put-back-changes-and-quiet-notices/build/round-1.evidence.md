# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9e8d5b6f-a2b1-4015-9601-af1cb2377ea1
Task: build

### Call 1

Command:
    ls .sdlc/work/487-put-back-changes-and-quiet-notices && cat .sdlc/work/487-put-back-changes-and-quiet-notices/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - Why the hook read 1.15.0 while running 2.0.0 from a clone: which copy's hook ran, the cache's or
      the clone's, and whether `in_place()` is asked of the right root.

    ## Approach

    Read the put-back state in core the way `_unlanded_shipped()` reads it, through a copy in
    `factory_records.py` pinned to the factory's, and have `_close_line()` and the board's next step
    name `/sdlc-factory:land NNN` for it. Find which copy the session-start hook runs from and make
    `update_nudge()` say nothing about the installed version when the running copy is read in place.
    At agent exit, print `rules_note()` only when `CLAUDE_SEEN`'s newest version differs from the one
    it last told, recorded in the same file; `status` keeps reading it as now. Remeasure the train's
    git calls on the base and restate `STEP_GIT_BOUND` and its comment.

    Nits taken in: 2026-12-20-28.
    ?? .sdlc/work/487-put-back-changes-and-quiet-notices/
    78020df2 Close 484-landing-reuses-a-green-build-gate
    a3cbb494 A landing reuses a change's green build gate when the base moved by the register alone
    368ac72e File 2026-12-20-30

### Call 2

Command:
    grep -n "_unlanded_shipped" -r scripts plugins tests | head -30; grep -n "_close_line" -r scripts tests | head; grep -n "rules_note\|CLAUDE_SEEN" -r scripts plugins tests | head -50; grep -n "STEP_GIT_BOUND" -n tests/test_train.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:10579:def rules_note(version: object) -> str | None:
    plugins/factory/scripts/factory.py:10596:    """`rules_note()` for `CLAUDE_SEEN`'s JSON text, or None for one that won't read. `factory.py`
    plugins/factory/scripts/factory.py:10602:    return rules_note(data.get("version")) if isinstance(data, dict) else None
    plugins/factory/scripts/factory.py:10856:        _record_write(where / CLAUDE_SEEN, json.dumps(seen) + "\n")
    tests/test_gate_queue.py:1184:    seen = _common(root) / factory.CLAUDE_SEEN
    tests/test_gate_queue.py:1192:    said = factory.rules_note(newer)
    tests/test_machine.py:2335:    """425: `rules_note()` says, in one line, that a `claude` newer than `RULES_MATCH_CONFIRMED`
    tests/test_machine.py:2338:    note = factory.rules_note(factory._version_text(version))
    tests/test_machine.py:2344:        assert factory.rules_note(odd) is None
    tests/test_machine.py:2350:    """425: a plan for per-command holds records the `claude` version it read in `CLAUDE_SEEN`,
    tests/test_machine.py:2353:    seen = _common(root) / factory.CLAUDE_SEEN
    tests/test_machine.py:2361:    assert factory.seen_note(text) == factory.rules_note(factory._version_text(NEWER))
    tests/test_machine.py:2376:    seen = _common(root) / factory.CLAUDE_SEEN
    tests/test_machine.py:2379:    assert warnings.count(factory.rules_note(factory._version_text(NEWER))) == 1, warnings
    tests/test_machine.py:2973:    said = factory.rules_note(factory._version_text(NEWER))
    tests/test_modules.py:1983:    machine |= {"RULES_MATCH_CONFIRMED", "CLAUDE_SEEN"}
    tests/test_modules.py:1984:    for name in ("rules_note", "seen_note"):
    1288:    `STEP_GIT_BOUND`. One drive serves all four (416)."""
    1314:    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    5697:STEP_GIT_BOUND = 156

### Call 3

Command:
    sed -n 9395,9440p plugins/factory/scripts/factory.py; sed -n 10500,10540p plugins/factory/scripts/factory.py; sed -n 10560,10610p plugins/factory/scripts/factory.py; sed -n 10820,10870p plugins/factory/scripts/factory.py
Exit: 0
Output:
            off = json.loads((where / COMMAND_SLOTS_OFF).read_text(encoding="utf-8"))
            if off.get("version") == _version_text(version):
                return None
        with suppress(OSError):
            seen = {"version": _version_text(version), "at": _utc_now()}
            _record_write(where / CLAUDE_SEEN, json.dumps(seen) + "\n")
        return {"root": root, "change": change, "level": level, "record": record, "where": where,
                "version": _version_text(version)}  # fmt: skip


    def command_prefix(plan: dict, log: Path) -> str:
        """The wrapper a per-command session's `CLAUDE_CODE_SHELL_PREFIX` names (R3): a `sh` script
        that hands the script Claude Code gives it to this very file's `command-run`, for the plan's
        change, its level, its folder and the session's `log`, so the wrapper, `command-run` and the
        session's launcher are always one version's code. Claude Code runs the prefix as one path,
        never split into words, so the arguments live here. Pure but for finding `uv` on PATH."""
        words = [shutil.which("uv") or "uv", "run", "--quiet", "--script", str(FACTORY_SCRIPT),
                 "command-run", "--root", str(plan["root"]), "--change", plan["change"],
                 "--level", plan["level"], "--log", str(log)]  # fmt: skip
        if plan["record"] is not None:

### Call 4

Command:
    sed -n 13860,13920p scripts/sdlc.py; sed -n 14100,14135p scripts/sdlc.py
Exit: 0
Output:
        print(f"\n■ Needs you: {len(recs) + len(closing) + len(deploys)}")
        if not recs and not closing and not deploys:
            print("    nothing")
        for d in deploys:
            print(f"  ⧗ {d['said']}")
        indent = " " * 30
        for rec in recs + closing:
            lines = _change_lines(rec, a) if rec in recs else [_close_line(rec, a)]
            for line in lines:
                print(line)
            needs = ", ".join(rec.get("needs") or []) or f"stage {rec.get('stage') or '?'}"
            step = decide_step(rec)
            print(f"{indent}needs you: {needs}" + (f"  {step}" if step else ""))
        if tildes and tildes[-1] == "needs-you":
            print(STATUS_TILDE)


    def _alive(a: dict, ready: list[dict]) -> list[str]:
        """Every change still open by name: `analyze()`'s open ones and those in `ready` but dropped."""
        return [f"{r['id']}-{r['slug']}" for r in a["open"]] + [

### Call 5

Command:
    grep -n "sdlc:close" scripts/sdlc.py scripts/board.py scripts/board*.js scripts/*.html 2>/dev/null | head -40; ls scripts
Exit: 0
Output:
    (eval):1: no matches found: scripts/board*.js
    board.html
    board.py
    ci_reading.py
    closing.py
    factory_records.py
    indicators.py
    metrics.py
    retro.py
    sdlc.py
    trackers
    updates.py
    upstream.py

### Call 6

Command:
    grep -n "sdlc:close\|'close'\|\"close\"" scripts/sdlc.py scripts/board.py scripts/board.html | head -60
Exit: 0
Output:
    scripts/sdlc.py:451:PUSH_POINTS = ("close", "release")
    scripts/sdlc.py:4824:        f"{change}'s deploy is pending: its close stopped before its deploy ran; rerun /sdlc:close "
    scripts/sdlc.py:6665:        report["refusals"].append(f"{name} is shipped: close it with /sdlc:close")
    scripts/sdlc.py:6750:    """Worktrees whose change is shipped or dropped but still standing: what /sdlc:close is for.
    scripts/sdlc.py:9887:    "close",
    scripts/sdlc.py:11203:                    "close": None,
    scripts/sdlc.py:11216:                "close": None,
    scripts/sdlc.py:11230:            "close": "completed" if verdict == "resolved" else "not planned",
    scripts/sdlc.py:11970:            and not r["close"]
    scripts/sdlc.py:11976:        err = found.mark(n, r["comment"], r["marker"], parent=r["parent"], close=r["close"])
    scripts/sdlc.py:13504:        refused.append(f"{rec['branch']} is {rec['kind']} but not closed: /sdlc:close {rec['id']}")
    scripts/sdlc.py:13889:    """A shipped or dropped change's line, naming `/sdlc:close`: marked dropped, or behind the base
    scripts/sdlc.py:13894:    return f"    {rec['id']}  {rec['slug']:<28} → /sdlc:close {rec['id']}{mark}"
    scripts/board.py:112:LAND_TRACK = ("ship", "rebase", "gate", "acceptance", "review", "arbitrate", "close")
    scripts/board.py:115:    "gate": 2, "build": 2, "recheck": 3, "review": 4, "mend": 4, "arbitrate": 5, "close": 6,
    scripts/board.py:132:LAND_TIMES_STEPS = ("ship", "rebase", "stack", "checks", "build", "recheck", "close")
    scripts/board.py:154:    each shipped or dropped one still waiting on `/sdlc:close`."""
    scripts/board.py:1293:        hand = f"/sdlc:close {ident}" if stage in CLOSED else f"/sdlc:ship {ident}"
    scripts/board.py:1316:        return f"/sdlc:close {entry['id']}"
    scripts/board.html:1188:    : d.state === "pending" ? `Rerun /sdlc:close ${number}, or run the deploy by hand, then:`

### Call 7

Command:
    sed -n 145,175p scripts/board.py; sed -n 1260,1330p scripts/board.py
Exit: 0
Output:
            return (
                f"the factory is landing it, at {landing.get('step')}: wait for it, or "
                f"/sdlc-factory:land {entry['id']} if its session ended"
            )
        if stage in CLOSED:
            return f"/sdlc:close {entry['id']}"
        if entry.get("stopped"):
            if mend := sdlc.mend_running(entry):
                # A stop its supervisor is mending (233): the person waits, unless its session ended.
                return (
                    f"the factory is mending the {mend['role']}: wait for it, or "
                    f"/sdlc-factory:build {entry['id']} if its session ended"
                )
            return entry["stopped"]["next"]
        if ids and stage == "build":
            return decide
        if step := sdlc.decide_step(entry):
            # An escalation at `test` is answered one item at a time in the factory's `decide`, a
            # look decided there too (465 R11).
            asked = [n.removeprefix("confirm ") for n in entry["needs"] if n.startswith("confirm ")]

### Call 8

Command:
    grep -n "def _by_state\|def unclosed\|\"kind\": \"shipped\"\|kind.*shipped\|def column\|def landing_of\|def _landing_commit" scripts/sdlc.py scripts/board.py scripts/factory_records.py plugins/factory/scripts/landing.py | head -30
Exit: 0
Output:
    scripts/sdlc.py:6762:        if kind in ("shipped", "dropped"):
    scripts/sdlc.py:6782:        if kind in ("shipped", "dropped"):
    scripts/sdlc.py:7827:def column(entry: dict) -> str:
    scripts/sdlc.py:10280:                rows.append({"entry": seed, "kind": "seed", "verdict": "shipped",
    scripts/sdlc.py:13798:def _by_state(a: dict) -> dict[str, tuple[list[dict], list[dict]]]:
    plugins/factory/scripts/landing.py:3567:def _landing_commit(tree: Path, name: str) -> str | None:

### Call 9

Command:
    sed -n 6745,6830p scripts/sdlc.py; sed -n 13798,13830p scripts/sdlc.py; sed -n 3555,3600p plugins/factory/scripts/landing.py
Exit: 0
Output:
        return head if factory.frontmatter(intent.strip()).get("stage") == "shipped" else None


    def _put_back(tree: Path, folder: Path, mine: dict) -> tuple[str | None, str | None]:
        """A change's branch back at its pre-train commit (`_back_to()`: before `train --begin` moved
        it, 422), `git reset --keep`, its records from the
        train's attempt (the gate files, its landing round, its steps) checked out into its folder
        for the caller to record over and amend in: the undo, and why it couldn't."""
        if factory._rebasing(tree):
            factory._git(tree, "rebase", "--abort")
        head = factory._git(tree, "rev-parse", "HEAD") or ""
        back = _back_to(mine)
        if not back or head == back:
            return None, None
        _amend_record(tree, folder)  # dirty records into the stacked commit, so the reset is clean
        kept = factory._git(tree, "rev-parse", "HEAD") or head
        done = _git_run(tree, ["reset", "-q", "--keep", back])
        if done.returncode:
            return None, f"git reset --keep {back[:12]} refused: {done.stderr.strip()[-300:]}"
        rel = folder.relative_to(tree).as_posix()

### Call 10

Command:
    grep -n "^LANDED\|Sdlc-Landed" plugins/factory/scripts/factory.py | head -5; grep -n "Sdlc-Landed\|LANDED" scripts/sdlc.py scripts/factory_records.py scripts/closing.py | head -20
Exit: 0
Output:
    12612:# carries a risk signal (`land-check`), recorded on each change's commit as `Sdlc-Landed: by=auto`.
    12637:LANDED = "Sdlc-Landed"
    12977:    no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. One a person shipped and
    scripts/sdlc.py:8646:            # landed it (a factory landing's `Sdlc-Landed`), on the change's: all trailers.

### Call 11

Command:
    sed -n 8630,8660p scripts/sdlc.py; grep -n "landed\|trailer" plugins/factory/scripts/landing.py | grep -in "ship\b\|--trailer\|sdlc_path" | head -20
Exit: 0
Output:
            close_sha, parent, close_date, close_at, subject = (line.split("\x00") + [""] * 4)[:5]
            name = subject[len(CLOSE_PREFIX) :].strip() if subject.startswith(CLOSE_PREFIX) else ""
            if DIR_RE.match(name) and parent:
                at = f"{close_sha}^:{work_rel(home)}/{name}/intent.md"
                text = _git(home, "show", at) if read else None
                rec = _change_record(name, text, parent, closed=True, read=read)
                # What close measured, on its own commit, and what ship's review found and who
                # landed it (a factory landing's `Sdlc-Landed`), on the change's: all trailers.
                rec["metrics"] = rec["findings"] = rec["landed"] = None
                if read:
                    rec["metrics"] = metrics.parse_trailers(
                        _git(home, "show", "-s", "--format=%B", close_sha)
                    )
                    own = metrics.parse_trailers(_git(home, "show", "-s", "--format=%B", parent))
                    rec["findings"] = (own or {}).get("findings")
                    rec["landed"] = (own or {}).get("landed")
                found.append(
                    {**rec, "close_sha": close_sha, "close_date": close_date, "close_at": close_at}
                )
        return found

### Call 12

Command:
    grep -n "ready_to_close\|held_by_rebase" scripts/sdlc.py scripts/board.py | head; grep -n "def _entry\b\|def _entry(" scripts/board.py
Exit: 0
Output:
    scripts/sdlc.py:6749:def ready_to_close(root: Path) -> list[dict]:
    scripts/sdlc.py:6770:def held_by_rebase(root: Path) -> list[dict]:
    scripts/sdlc.py:6772:    resolves), shaped as `ready_to_close()`'s: their worktree's HEAD is detached, so it can't see
    scripts/sdlc.py:13502:    for rec in ready_to_close(home):
    scripts/sdlc.py:14186:        alive = _alive(a, ready_to_close(root) + held_by_rebase(home))
    scripts/sdlc.py:14196:    a["ready"] = ready_to_close(root) + held_by_rebase(home)
    scripts/board.py:440:    in it (a landing's, on a conflict its agent resolves), when `ready_to_close()` can't see
    scripts/board.py:442:    closing = {r["branch"] for r in sdlc.ready_to_close(root)}
    460:def _entry(

### Call 13

Command:
    sed -n 14180,14260p scripts/sdlc.py
Exit: 0
Output:
            # What it needs from the person, by the rules the board reads (`needs_of()`); a factory
            # run's decision and ledger only where it ran, and nothing but the two answers kept.
            # The records ledger vouches for what the build was sent and a patch round (456 R4).
            where = _ledger_dir(home)
            ledger = where / factory_records.RECORDS_LEDGER if where else None
            seen = (
                factory_records.reading(folder, ledger)
                if (folder / "runs").is_dir()
                else {"problems": []}
            )
            reading = rec | seen | {
                "problems": rec["errors"] + seen["problems"],
                "spec_filled": "spec.md" in rec["artifacts"] and "spec.md" not in rec["unfilled"],
                # A landing stopped before its commit; one stopped after is in the ready list.
                "land_stop": factory_records.read_land_stop(folder) if rec["stage"] == "test" else None,
                "mode": run_mode(folder),
                "change": f"{rec['id']}-{rec['slug']}",
                "now": datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
            }  # fmt: skip
            # A landing in flight, and a record that won't read, as the board reads them.

### Call 14

Command:
    sed -n 14260,14320p scripts/sdlc.py
Exit: 0
Output:
            )
        a["all"] = getattr(args, "all", False)
        open_ids = [f"{r['id']}-{r['slug']}" for r in a["open"]]
        versioned = bool(cfg["release"]["version_files"]) or bool(named_units(cfg))
        a["release"] = unreleased(home, cfg, open_ids, read=versioned)
        rel_cfg = cfg["release"]
        a["release_due_after"] = (rel_cfg["due_after_changes"], rel_cfg["due_after_days"])
        a["retro_due"] = retro_due(home, cfg)
        a["unpushed"] = _nudge(home, cfg)
        a["cases_nudge"] = cases_nudge(_cases_report(home, None))
        # Here, not in `analyze()`: `vet` never reads the registers for what comes next.
        a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
        words = severities(home, cfg)
        fixing = {f for r in a["open"] for f in r.get("fixes") or []}
        bugs = [b for b in bug_entries(home, words)[0] if b["id"] not in fixing]
        a["bugs"] = bugs_summary(bugs, words, date.fromisoformat(a["today"]))
        a["setup"] = setup_nudge(root)
        a["update"] = updates.update_nudge(root)
        a["gate_queue"] = gate_queue(home)
        a["machine"] = machine_use(home, cfg["git"]["base"])

### Call 15

Command:
    sed -n 430,640p scripts/board.py
Exit: 0
Output:
        entry["upgraded"] = rec["stage"] == "plan" and sdlc.factory_records.upgraded(folder)
        # What an approving hold approves (303), so its next step names the approved run.
        entry["held_approves"] = sdlc.factory_records.held_approves(folder) if entry["held"] else None
        entry["problems"] = problems
        entry["spec_filled"] = "spec.md" in entry["artifacts"] and "spec.md" not in entry["unfilled"]
        # A step its supervisor owes, with nothing running on it (435 R11), as `status` reads it.
        if entry["mode"] == "factory":
            entry["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        fields = read(
            sdlc.factory_records.OWED.as_posix(),
            lambda: (stall or sdlc._stall_reading(home))(folder, entry),
            {"owed": None, "live": None, "autopilot_held": False},
        )
        entry.update(fields)
        entry["stalled"] = sdlc.stalled_of(entry)
        # What it needs from the person, by the rules `status` reads too, and whether an escalation
        # is answered: read from its files on every request, never stamped.
        entry["needs"] = sdlc.needs_of(entry)
        entry["answered"] = sdlc.answered(entry)
        entry.update(unbuilt_row(entry))

### Call 16

Command:
    sed -n 1960,2010p tests/test_modules.py; grep -n "^def test_\|getsource" tests/test_modules.py | head -80; sed -n 1,60p scripts/factory_records.py
Exit: 0
Output:
    from __future__ import annotations

    import getpass
    import hashlib
    import json
    import re
    import tempfile
    import time
    from collections import Counter
    from collections.abc import Iterator
    from datetime import UTC, datetime, timedelta
    from fractions import Fraction
    from pathlib import Path

    # ---------------------------------------------------------------- the run's records
    #
    # The files, by name: the approver's decision and the ledger in the folder, a builder's sessions.
    DECISION_FILE = "decision.md"
    LEDGER_FILE = "decisions.md"

### Call 17

Command:
    grep -n "^def \(frontmatter\|_frontmatter\|front\)\|^LANDED\|stage:" scripts/factory_records.py | head; grep -n "^def frontmatter" -A15 plugins/factory/scripts/factory.py; sed -n 1885,1905p tests/test_modules.py; grep -n "def _source_of" -A12 tests/test_modules.py
Exit: 0
Output:
        drift = sorted(
            name for name in shared if _shape(getattr(records, name)) != _shape(getattr(factory, name))
        )
        assert not drift, f"these differ from factory.py's: {drift}"


    def test_the_park_records_names_stay_pinned() -> None:
    2230:def _source_of(path: Path, name: str) -> str:
    2231-    """The source of the top-level function or assignment `name` in the script at `path`."""
    2232-    text = path.read_text(encoding="utf-8")
    2233-    for node in ast.parse(text).body:
    2234-        if getattr(node, "name", None) == name or any(
    2235-            getattr(t, "id", None) == name for t in getattr(node, "targets", [])
    2236-        ):
    2237-            return ast.get_source_segment(text, node)
    2238-    raise AssertionError(f"{path.name} has no {name}")
    2239-
    2240-
    2241-def test_preview_cut_is_a_pinned_copy() -> None:
    2242-    """210 R4: `factory.py` never imports `sdlc.py`, so it holds a copy of the cut every WAIT's

### Call 18

Command:
    grep -n "def .*front\|stage\b.*re.compile\|STAGE_RE" scripts/factory_records.py | head; grep -n "factory_records\.\(frontmatter\|_front\)" scripts/*.py | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    cat hooks/hooks.json; sed -n 1,80p scripts/updates.py; grep -n "^def \|in_place" scripts/updates.py
Exit: 0
Output:
        """The installs that apply here and are older than `latest`, one per plugin and scope, in
        the order their updates run. One read from a folder is never stale."""
    11:read in place from a clone (its root has `.git`, `sdlc.in_place()`) is never told to update, and is
    15:The readers of the plugin's installs (`release_source()`, `in_place()`, `plugin_installs()`, the
    53:def latest_release(source: str | None) -> tuple[str | None, str | None]:
    78:def _stale(installs: list[dict], latest: str | None) -> list[dict]:
    88:def update_line(running: str | None, data: dict) -> str | None:
    110:def _update_cache_path(root: Path) -> Path | None:
    115:def read_update_cache(root: Path) -> dict | None:
    130:def check_update(root: Path, home: Path, fresh: bool) -> dict:
    156:def update_nudge(root: Path) -> str | None:
    159:    if sdlc.in_place():
    165:def installed_check(home: Path) -> dict:
    171:    if sdlc.in_place():
    189:def update_report(root: Path, home: Path) -> dict:
    198:        "in_place": sdlc.in_place(),
    206:    if report["in_place"]:
    238:def hook_line(root: Path, home: Path) -> str | None:
    242:    if sdlc.in_place() or sdlc._ledger_dir(root) is None:
    254:def cmd_update(root: Path, home: Path, mode: str | None) -> int:

### Call 20

Command:
    sed -n 78,290p scripts/updates.py; grep -n "def in_place" -A20 scripts/sdlc.py; grep -n "def setup_nudge" -A40 scripts/sdlc.py
Exit: 0
Output:
    13282-
    13283-
    13284-# ---------------------------------------------------------------- the plugin's installs
    13285-#
    13286-# Where releases are tagged, whether the running copy is read in place, and the installs
    13287-# `claude plugin list` reports: read by the update check (`scripts/updates.py`), upstream bugs
    13288-# (`scripts/upstream.py`) and the retrospective, so they stay here, where each reads them.
    13289-UPDATE_TIMEOUT = 10  # seconds, for `git ls-remote` and for `claude plugin list`, each
    13290-# The plugins one release carries, in the order their steps run, and the marketplace they're from.
    13291-UPDATE_PLUGINS = ("sdlc", "sdlc-factory")
    13292-UPDATE_MARKETPLACE = "sdlc"
    13293-# Least specific first: the order steps run in, and the reverse of which install wins.
    13294-SCOPE_ORDER = ("user", "project", "local")
    13295-
    13296-
    13297-def release_source() -> str | None:
    13298-    """The running manifest's `repository`, where releases are tagged; None when it names none."""
    13299-    try:
    13300-        path = PLUGIN_DIR / ".claude-plugin" / "plugin.json"
    13301-        repo = json.loads(path.read_text(encoding="utf-8")).get("repository")

### Call 21

Command:
    timeout 30 claude plugin list --json 2>&1 | head -80; ls ~/.claude/plugins/cache/sdlc/ 2>&1; ls ~/.claude/plugins/cache/sdlc/sdlc 2>&1
Exit: 1
Output:
    (eval):1: command not found: timeout
    ls: <home>/.claude/plugins/cache/sdlc/: No such file or directory
    ls: <home>/.claude/plugins/cache/sdlc/sdlc: No such file or directory

### Call 22

Command:
    claude plugin list --json 2>&1 | python3 -c "import json,sys; [print({k:r.get(k) for k in ('id','version','scope','projectPath','installPath','enabled')}) for r in json.load(sys.stdin) if 'sdlc' in str(r.get('id'))]"; ls ~/.claude/plugins/cache/
Exit: 1
Output:
    ls: <home>/.claude/plugins/cache/: No such file or directory

### Call 23

Command:
    sed -n 13327,13420p scripts/sdlc.py; grep -n "^PLUGIN_DIR" scripts/sdlc.py
Exit: 0
Output:
            version = i["version"] if SEMVER_RE.match(i["version"] or "") else "0.0.0"
            return (_scope_rank(i["scope"]) if i["scope"] in SCOPE_ORDER else -1, _semver(version))

        return max(here, key=rank)


    def _checked_now() -> str:
        """The time a cache is written, as the update and CI caches' `checked` hold it: UTC, to the
        second, with its offset, which `datetime.fromisoformat()` reads back."""
        return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%S+00:00")


    @command(
        "update",
        "whether a newer release is out, and this host's steps to take it, as JSON",
        exclusive(
            arg(
                "--hook", action="store_true", help="the SessionStart hook's line, from the day's check"
            ),
    234:PLUGIN_DIR = Path(__file__).resolve().parent.parent

### Call 24

Command:
    ls plugins/factory/ plugins/factory/hooks 2>&1; grep -rn "SessionStart" --include=*.json . 2>/dev/null | grep -v node_modules | head; grep -n "installed\b.*running\|is installed\|installed .* while\|this session runs" -r scripts plugins/factory/scripts | head
Exit: 0
Output:
    ls: plugins/factory/hooks: No such file or directory
    plugins/factory/:
    agents
    MACHINE.md
    NOTICE
    prompts
    README.md
    scripts
    skills
    hooks/hooks.json:4:    "SessionStart": [
    scripts/metrics.py:284:# A run of the gate by hand, `sdlc.py gate NNN`, wherever the plugin is installed: a `check`. A
    scripts/metrics.py:317:# plugin is installed, as `HAND_GATE_RE` allows: a `step` event, and the stage it belongs to.
    scripts/updates.py:102:        return f"sdlc {latest} is out (this session runs {running}): /sdlc:update"
    scripts/updates.py:166:    """Whether this session runs an older copy than is installed here: `restart_first` true when
    scripts/trackers/github.py:98:        """Why this tracker can't run here, or None. Reads no network: whether `gh` is installed
    scripts/sdlc.py:12229:# before the path stands in for wherever the plugin is installed, which differs per machine and

### Call 25

Command:
    grep -n "2026-12-20-22\]\|2026-12-20-22$\|2026-12-20-21\|2026-12-20-28" -A14 .sdlc/work/inbox.md | head -70
Exit: 0
Output:
    114-An acceptance check in `checks.md` written against `git merge-base main HEAD` (say, "no test or figure moved since the change began") passes in the change's worktree. It fails once the train stacks the change on another, because the mer
    115-Theme: factory
    116-Origin: host
    117-Raised 2026-12-20.
    --
    179:## [2026-12-20-28] [nit] remeasure STEP_GIT_BOUND and restate its comment
    180-
    181-Left undone by 484-landing-reuses-a-green-build-gate, filed as a nit when it landed: `STEP_GIT_BOUND` (`tests/test_train.py`) says it was measured at 142 plus 10%. The base commit already measures 156, exactly at the bound, so any later
    182-See .sdlc/work/484-landing-reuses-a-green-build-gate/notes.md in its commit.
    183-
    184-Theme: tests
    185-Paths: tests/test_train.py
    186-Cost: S
    187-Value: med
    188-Raised by: 484-landing-reuses-a-green-build-gate
    189-
    190-## [2026-12-20-29] [idea] Fold factory._unseen_paths() and landing._all_untracked_outside() into one reader. They are copies in two modules, so this needs a pinned-copy decision.
    191-
    192-Left undone by 484-landing-reuses-a-green-build-gate, carried forward when it landed: `factory._unseen_paths()` (484) and `landing._all_untracked_outside()` both list untracked paths outside a change, each with its own exemptions. Foldi
    193-See .sdlc/work/484-landing-reuses-a-green-build-gate/notes.md in its commit.

### Call 26

Command:
    grep -n "plugin-dir\|CLAUDE_PLUGIN_ROOT\|SessionStart\|startup" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    git tag | tail -5; git show v1.15.0:scripts/updates.py 2>/dev/null | grep -n "def hook_line" -A16; git show v1.15.0:scripts/updates.py | grep -n "def update_line" -A22
Exit: 0
Output:
    91-    release found, no installs read, or sdlc here read from a folder."""
    92-    latest = data.get("latest")
    93-    installs = data.get("installs") or []
    94-    if not latest or data.get("installs_reason"):
    95-        return None
    96-    top = sdlc.most_specific(installs, "sdlc")
    97-    if top is None or top["local_source"]:
    98-        return None
    99-    # This form also fires when the install is already updated and only the restart is missing:
    100-    # /sdlc:update handles that through `update`'s `restart_first`.
    101-    if sdlc._older(running, latest):
    102-        return f"sdlc {latest} is out (this session runs {running}): /sdlc:update"
    103-    stale = _stale(installs, latest)
    104-    if not stale:
    105-        return None
    106-    named = ", ".join(f"{i['plugin']} {i['version']} at {i['scope']} scope" for i in stale)
    107-    return f"sdlc {latest} is out ({named}): /sdlc:update"
    108-
    109-
    110-def _update_cache_path(root: Path) -> Path | None:

### Call 28

Command:
    grep -rn "readFromFolder" tests | head -8; grep -n "def test.*hook" tests/test_updates.py 2>/dev/null | head -30; ls tests | grep -i updat
Exit: 0
Output:
    tests/fixtures/plugin-list.json:65:      "readFromFolder": "@OTHER@/sdlc",
    tests/fixtures/plugin-list.json:77:      "readFromFolder": "@OTHER@/plugins/publish",
    test_update.py

### Call 29

Command:
    cat tests/fixtures/plugin-list.json | head -90; grep -n "^def test\|in_place" tests/test_update.py | head -60
Exit: 0
Output:
    306:def test_a_stale_cache_is_checked_again(
    320:def test_a_failed_check_is_cached_as_null(
    334:def test_hook_is_silent_when_it_can_t_tell(
    359:def test_in_place_is_never_told(
    371:    assert report["in_place"] is True and report["steps"] == []
    375:def test_an_unreadable_git_is_read_in_place(tmp_path: Path, monkeypatch) -> None:
    383:        assert sdlc.in_place() is True
    387:    assert sdlc.in_place() is False, "a copy with no `.git` is not in place"
    390:def test_steps_in_order(tmp_path: Path, host: Path, plugin: Path, claude: dict, capsys) -> None:
    408:def test_no_steps_when_everything_is_current(
    422:def test_update_refreshes_the_day_s_cache(
    433:def test_installed_runs_no_network_and_writes_no_cache(
    444:def test_status_reads_the_cache_alone(
    498:def test_hook_says_setup_is_behind(host: Path, plugin: Path, claude: dict, capsys) -> None:
    506:def test_hook_prefers_the_release_line(host: Path, plugin: Path, claude: dict, capsys) -> None:
    514:def test_hook_setup_half_never_fails_the_session(
    533:def test_hook_end_to_end(tmp_path: Path, host: Path, releases: Path, claude: dict) -> None:
    564:def test_docs_list_the_five_steps_in_order(rel: str, heading: str) -> None:
    585:def test_the_maps_name_the_hook_and_the_command() -> None:
    594:def test_reference_says_the_hook_carries_setup_s_line() -> None:

### Call 30

Command:
    sed -n 1,120p tests/test_update.py; sed -n 175,250p tests/test_update.py; sed -n 285,375p tests/test_update.py
Exit: 0
Output:
        assert _hook(host, capsys) == ""


    def test_in_place_is_never_told(
        host: Path, plugin: Path, claude: dict, argvs: list, capsys
    ) -> None:
        """R5: a running copy with `.git` gets no line, no step and no network call, even from a
        fresh cache that would say a release is out."""
        _hook(host, capsys)
        (plugin / ".git").mkdir()
        argvs.clear()
        assert _hook(host, capsys) == ""
        assert sdlc.updates.update_nudge(host) is None
        assert sdlc.updates.cmd_update(host, host, None) == 0
        report = json.loads(capsys.readouterr().out)
        assert report["in_place"] is True and report["steps"] == []
        assert _network(argvs) == []


    def test_an_unreadable_git_is_read_in_place(tmp_path: Path, monkeypatch) -> None:

### Call 31

Command:
    sed -n 2345,2385p tests/test_machine.py; sed -n 2940,2990p tests/test_machine.py; sed -n 1170,1200p tests/test_gate_queue.py; grep -n 'AGENT_HOLD\["note"\]\|AGENT_HOLD.get("note")' plugins/factory/scripts/factory.py
Exit: 0
Output:
        confirmed = ".".join(map(str, factory.RULES_MATCH_CONFIRMED))
        seen.write_text(json.dumps({"version": confirmed}), encoding="utf-8")
        assert sdlc.machine_use(root)["rules"] is None
        assert not [ln for ln in _status(root, capsys, monkeypatch) if "Machine" in ln]
        newer = f"{confirmed}1"
        seen.write_text(json.dumps({"version": newer}), encoding="utf-8")
        said = factory.rules_note(newer)
        assert sdlc.machine_use(root)["rules"] == said and said
        lines = _status(root, capsys, monkeypatch)
        at = lines.index("■ Machine")
        assert lines[at + 1] == f"    ⚠  {said}", lines[at : at + 2]
        fds = _live_holds(root, HELD)
        try:
            lines = _status(root, capsys, monkeypatch)
        finally:
    10478:    (`command_audit()`, R11), the note left in `AGENT_HOLD["note"]`, and its wrappers and log are
    10527:            AGENT_HOLD["note"] = "; ".join(n for n in notes if n) or None
    12311:        note = AGENT_HOLD.get("note")
    12514:            note = AGENT_HOLD.get("note")
    14119:        note = AGENT_HOLD.get("note")

### Call 32

Command:
    sed -n 2895,2942p tests/test_machine.py; grep -n "^def _record_write" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
        assert left == [], f"the log or wrapper stays: {left}"
        return out


    6743:def _record_write(path: Path, text: str, append: bool = False) -> None:
    6744-    """Write one of the machine's records: replaced atomically, or with `append` added to the end
    6745-    of `path`, its folder made first. Raises what the write raises; every caller drops `OSError`.
    6746-    An append never follows a symlink (409): a record in a change's tree is the builder's to
    6747-    replace, so a link there raises `OSError` rather than writing where it points, and where `os`
    6748-    has `O_NOFOLLOW` (not on Windows) the open refuses one swapped in after the check too."""
    6749-    if not append:
    6750-        _write_atomic(path, text)
    6751-        return
    6752-    path.parent.mkdir(parents=True, exist_ok=True)
    6753-    if path.is_symlink():
    6754-        raise OSError(f"{path} is a symlink")
    6755-    flags = os.O_WRONLY | os.O_APPEND | os.O_CREAT
    6756-    flags |= getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
    6757-    with open(os.open(path, flags, 0o666), "a", encoding="utf-8", newline="\n") as f:
    6758-        f.write(text)

### Call 33

Command:
    sed -n 1280,1320p tests/test_train.py; sed -n 5685,5700p tests/test_train.py
Exit: 0
Output:
        assert gates == [trees[2].name], "one gate, at the tip, in change 3's worktree"
        assert steps.index(("gate", trees[2].name)) < min(
            i for i, (step, _) in enumerate(steps) if step == "review"
        ), "before any reviewer"
            runs[name] = seen
        assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
        steps = [o for o in runs["on"] if o["state"] or o["verdict"] in ("PASS", "FAIL")]
        assert len(steps) >= 6, f"the steps printed too little to compare: {runs['on']}"
        assert runs["off"] == runs["on"]


    # The git calls the steps a driven train of three takes (`land`, `gate --land`, `land --close`)
    # start in this process, at most: measured at 149 with the step memos (326 R6, notes.md), and at
    # 395 with `git_memo` stood out; 146 on the base branch before 388, 142 with every command's memo
    # and the base's `factory.toml` read once a commit (388 R9, its notes.md), the bound that plus 10%.
    # Still 142 with 407's cuts to the readings, so left as it was (407's notes.md, `## Bounds`).
    STEP_GIT_BOUND = 156


    # ---------------------------------------------------------------- a kept change at landing (311)

### Call 34

Command:
    awk 'NR<1280 && /^def test_/{l=NR": "$0} END{print l}' tests/test_train.py; echo $SDLC_CPUS
Exit: 0
Output:
    1278: def test_a_green_train_of_three_gates_once(tmp_path, capsys, monkeypatch) -> None:
    1

### Call 35

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_green_train_of_three_gates_once 2>&1 | grep -E "git calls in|passed|failed"
Exit: 0
Output:
            assert read <= READING_GIT_BOUND, f"{read} git calls in {len(spans)} readings"
    >       assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    E       AssertionError: 156 git calls in 7 steps
    1 failed in 17.25s

### Call 36

Command:
    cat > .sdlc/work/487-put-back-changes-and-quiet-notices/plan.md <<'EOF'
    # Plan — 487 put-back changes and quiet notices

    > Tier 1, written because the Approach touches six files. What gets built, in what order, and how
    > each part is proved.

    ## Files to change

    - `plugins/factory/scripts/factory.py`: a pure `landed_tip(body, intent)`, the rule
      `landing._landing_commit()` applies to a branch tip's message and its `intent.md`, which that
      function now calls; `rules_told()`, the agent exit's note, once per version, recorded as
      `told` in `CLAUDE_SEEN`; `command_slots()` keeps `told` when it rewrites the file.
    - `scripts/factory_records.py`: pinned copies of `landed_tip()` and `frontmatter()` (under
      `factory.py`'s names, with `LANDED`), so core reads a put-back change by the factory's rule.
    - `scripts/sdlc.py`: `put_back(home, branch, trunk)`, the two git reads `_unlanded_shipped()` makes
      (no `Close <branch>` on the base's first parents; the tip's message and intent), judged by
      `factory_records.landed_tip()`; status's ready loop sets `rec["put_back"]`; `_close_line()` names
      `/sdlc-factory:land NNN` for it.
    - `scripts/board.py`: a shipped card reads `put_back` the same way, and its next step names
      `/sdlc-factory:land NNN` for it.
    - `tests/test_train.py`: `STEP_GIT_BOUND` remeasured.
    - Tests: `tests/test_modules.py` (the pins), a status and board test of both shipped cases,
      `tests/test_machine.py` (a second exit says nothing), `tests/test_update.py` (the in-place copy
      beside an older install).

    Reused: `factory_records.LANDED`-style shared-name pinning (`test_every_shared_name_is_the_factorys`),
    `_source_of()` pins, `_git()` in `sdlc.py`, `_record_write()` in `factory.py`.

    ## Work order

    1. **The bound.** Remeasure `STEP_GIT_BOUND` on the base (156) and set it to 171 with its comment.
    2. **Put back, status.** Test: a shipped change whose tip carries `Sdlc-Landed:` and no `Close`
       commit reads `/sdlc-factory:land NNN` in `status`; one shipped by hand reads `/sdlc:close NNN`.
       Then `landed_tip()` in both scripts, the pin, `put_back()` and `_close_line()`.
    3. **Put back, board.** Test the board's next step for the same two; then the card's field.
    4. **Rules note once.** Test: two `agent` exits under the same newer `claude`: the first's note
       names it, the second's doesn't; a later newer version is told again. Then `rules_told()`.
    5. **The hook.** Test: a running copy read in place, an older marketplace install beside it and a
       newer release: the hook and `status` print no version line.

    ## Tests

    - Outcome 1: `test_status_names_land_for_a_put_back_change` (status), `test_board_names_land_for_a_put_back_change`
      (board), `test_landed_tip_is_the_factorys` (pin).
    - Outcome 2: `test_a_clone_beside_an_older_install_is_never_told`.
    - Outcome 3: `test_agent_says_a_newer_claude_once_per_version`.
    - Outcome 4: the bound itself, `test_a_green_train_of_three_gates_once`.

    ## Rollback

    Nothing outside git: `CLAUDE_SEEN` gains a `told` key, which older code ignores (it reads
    `version` only). `git revert` undoes the rest.
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 37

Command:
    grep -rn "→ /sdlc:close" tests | head -10; grep -rln "def _next_step\|next_step(" tests | head
Exit: 0
Output:
    tests/test_board.py:3181:    assert "    030  draft-land                   → /sdlc:close 030\n" in tail
    tests/test_board.py:3183:    assert "    032  draft-running                → /sdlc:close 032" in landing
    tests/test_board.py:3765:    assert "030  draft-land                   → /sdlc:close 030" in landing, landing
    tests/test_board.py:3766:    assert "067  hand-landing                 → /sdlc:close 067" in landing, landing
    tests/test_board.py:3768:    assert out.count("→ /sdlc:close 030") == 1
    tests/test_board.py

### Call 38

Command:
    sed -n 3120,3190p tests/test_board.py; sed -n 3720,3775p tests/test_board.py; grep -n "def next_step\|def _next\b\|^def \w*next\w*(" scripts/board.py
Exit: 0
Output:
        _git(repo, "commit", "-q", "-m", "main moves")
        stopped = subprocess.run(["git", "-C", str(tree), "rebase", "main"], capture_output=True,
                                 encoding="utf-8")  # fmt: skip
        assert stopped.returncode != 0
        assert "030-draft-land" not in {r["branch"] for r in sdlc.ready_to_close(repo)}
        assert "030-draft-land" in sdlc.rebasing_branches(repo)
        out, _ = _status(repo, monkeypatch, capsys)
        landing = "\n".join(_sections(out)["Landing"])
        assert "030  draft-land                   → /sdlc:close 030" in landing, landing
        assert "067  hand-landing                 → /sdlc:close 067" in landing, landing
        assert re.search(r"^    031  T1 test ", landing, re.M), landing
        assert out.count("→ /sdlc:close 030") == 1
        _git(tree, "rebase", "--abort")


    @pytest.mark.portable
    def test_status_places_each_change_under_its_board_column(repo, monkeypatch, capsys) -> None:
        """151 R9: one change built by hand and one by the factory at each of the six states, each
        under the `status` heading that is its board column's label."""
    1226:def next_action(entry: dict) -> str:

### Call 39

Command:
    grep -n "^def _landing_at\|^def _hand_at_state\|^def _status\|^def _cards\|^def repo\|^def _sections\|^def _change\b\|^def _make_change\|^def _shipped" tests/test_board.py
Exit: 0
Output:
    78:def _change(root: Path, name: str, tier: int, stage: str, title: str, depends: str = "") -> Path:
    89:def repo(tmp_path: Path) -> Path:
    131:def _cards(root: Path) -> dict[str, dict]:
    2213:def _status(root: Path, monkeypatch, capsys) -> tuple[str, dict]:
    2684:def _landing_at(
    3389:def _hand_at_state(root: Path, state: str, name: str | None = None) -> str:
    3623:def _sections(out: str) -> dict[str, list[str]]:
    4574:def _status_next(root: Path) -> dict:

### Call 40

Command:
    sed -n 60,140p tests/test_board.py; sed -n 2213,2225p tests/test_board.py; sed -n 2684,2740p tests/test_board.py; sed -n 3389,3440p tests/test_board.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_restart_cut_short_at_test_is_building(repo) -> None:
        """145 R15: a factory change at `test` with no decision is still building."""
        _worktree(repo, "045-fac-cut", 2, "test", commit=["src/cut.py"], factory=True)
        assert _cards(repo)["045-fac-cut"]["column"] == "building"


    def test_a_hand_change_is_ready_by_review_or_a_green_gate_never_a_red_one(repo, capsys) -> None:
        """145 R16: Ready once ship's review wrote `findings.md`, or the hand gate is current and
        green; never while it is current and red, whatever the review says."""
        _main_check(repo, "test ! -e RED")
        reviewed = _worktree(repo, "046-hand-reviewed", 1, "build", commit=["src/r.py"])
        _write(reviewed / "findings.md", "# Findings\n")
        green = _worktree(repo, "047-hand-green", 1, "build", commit=["src/g.py"])
        assert _hand_gate(sdlc.checkout_of(green), "047") == 0
        red = _worktree(repo, "048-hand-red", 1, "build", commit=["src/x.py", "RED"])
        _write(red / "findings.md", "# Findings\n")
        assert _hand_gate(sdlc.checkout_of(red), "048") == 1
        capsys.readouterr()

### Call 41

Command:
    grep -n "^def _worktree" -A40 tests/test_board.py
Exit: 0
Output:
    217-
    218-@pytest.mark.portable
    219-def test_a_change_built_by_hand_moves_on_as_its_branch_and_review_do(repo) -> None:
    220-    """Nothing moves `stage:` on a change built by hand between `plan` and `shipped` (080), so the
    221-    board reads how far it has got from what it touched and whether ship's review has run."""
    222-    _worktree(repo, "006-draft-tags", 1, "plan", commit=["src/tags.py"])
    223-    _worktree(repo, "007-draft-notes", 1, "plan", commit=[".sdlc/work/inbox.md", ".sdlc/last-id"])
    224-    _worktree(repo, "008-draft-sort", 1, "plan", dirty=["src/sort.py"])
    225-    folder = _worktree(repo, "009-draft-share", 1, "plan", commit=["src/share.py"])
    226-    _write(folder / "findings.md", "# Findings\n")
    227-    _worktree(repo, "010-draft-sync", 2, "plan", commit=["src/sync.py"])
    228-    _worktree(repo, "011-draft-lock", 1, "build", commit=["src/lock.py"], factory=True)
    229-    cards = _cards(repo)
    230-    seen = {n: (c["column"], c["seen"]) for n, c in cards.items() if n >= "006"}
    231-    assert seen == {
    232-        "006-draft-tags": ("building", "build"),
    233-        "007-draft-notes": ("planned", None),  # only its folder, the register and the counter
    234-        "008-draft-sort": ("building", "build"),  # uncommitted, in its own worktree
    235-        "009-draft-share": ("ready", "ready"),
    236-        "010-draft-sync": ("planned", None),  # a Tier 2 with no spec yet

### Call 42

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 75
Output:
    487-put-back-changes-and-quiet-notices: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 43

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: <tmp>/pytest-of-<user>/pytest-2992/test_a_put_back_change_names_t0/repo/.sdlc/work — 4 open, 7 total   today: 2026-12-20
    E
    E         ■ Planned: 1
    E             001  T1 plan      33d  reopen-drafts                intent notes  · 1 undone  · 1 open question(s)  · touched 0m ago
    E                                       001 — Reopen drafts
    E
    E         ■ Designing: 1
    E             002  T2 design    33d  draft-history                checks intent spec~  · 1 open question(s)  · touched 0m ago  · waits on 001

### Call 44

Command:
    sed -n 12630,12645p plugins/factory/scripts/factory.py
Exit: 0
Output:
    UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV", MACHINE_HELD)
    # What the approver proposes as the change's release impact, read by land.
    # The release impacts, a copy of `sdlc.py`'s `IMPACTS`, pinned by `tests/test_train.py`: what a
    # person may give a change at the landing (`train --begin --impact`, 275).
    IMPACTS = ("major", "minor", "patch", "none")
    IMPACT_RE = re.compile(r"^\s*- IMPACT:\s*(major|minor|patch|none)\b")
    # Who passed the batch's gate, on each landed change's commit: the person, or no one (`auto`).
    LANDED = "Sdlc-Landed"
    FRESH_SKIPPED = "Fresh review: skipped, the factory's rounds stand in"
    # What the approver proposes for each undone notes.md item, and for each irreversible path the
    # diff touches: read by land-check, which shows them, and by land, which writes them. A
    # `pre-existing:` item may be proposed as a bug, `→ bug: <severity>: <path>[, <path>…]: <title>`,
    # and any item as a nit, `→ nit: <path>[, <path>…]: <title> {<theme> <cost> <value>}` (371): the
    # bug's `paths: title` split, less the severity, and the reviewers' weights, any cost and value
    # read so the landing can say why one outside the rubric is carried as a seed instead.
    UNDONE_RE = re.compile(r"^\s*- UNDONE:\s*(.+?)\s+→\s+(seed|dropped|bug|nit):\s*(.+?)\s*$")

### Call 45

Command:
    sed -n 555,600p scripts/factory_records.py
Exit: 0
Output:
            return False, None
        lines = text.splitlines()
        step = STEP_RE.match(lines[0]) if lines else None
        if not step:
            return False, f"{LAND_STEP.as_posix()} doesn't open with STEP:"
        name = RENAMED.get(step.group(1), step.group(1))
        return name in LAND_STEPS and name not in LAND_STOPS, None


    def in_train(folder: Path, stage: str | None) -> bool:
        """Whether a factory landing in flight in `folder` (`landing()`) has a place in a train
        (`TRAIN: k of n`), so a `train --run` takes its steps, and the train's run lock
        (`TRAIN_RUN_LOCK`) says whether one runs (401). Never raises."""
        if not landing(folder, stage)[0]:
            return False
        try:
            rec = read_land_step((folder / LAND_STEP).read_text(encoding="utf-8", errors="replace"))
        except OSError:
            return False
        return bool(rec and rec["train"])

### Call 46

Command:
    grep -n "^def _git(" -A25 scripts/sdlc.py | head -40
Exit: 0
Output:
    1121-    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    1122-    key = (str(root), args)
    1123-    if cls == "keep" and memo is not None and key in memo:
    1124-        return memo[key]
    1125-    if cls == "write" and _GIT_MEMO is not None:
    1126-        _GIT_MEMO.clear()
    1127-    try:
    1128-        out = subprocess.run(
    1129-            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,
    1130-            env=git_env(),
    1131-        )  # fmt: skip
    1132-        answer = out.stdout.strip()
    1133-    except (subprocess.CalledProcessError, FileNotFoundError):
    1134-        answer = None
    1135-    if cls == "keep" and memo is not None:
    1136-        memo[key] = answer
    1137-    return answer
    1138-
    1139-
    1140-def _utf8_streams() -> None:

### Call 47

Command:
    grep -n "^CLOSE_PREFIX" scripts/sdlc.py; grep -n "^def work_rel" -A6 scripts/sdlc.py
Exit: 0
Output:
    8442:CLOSE_PREFIX = "Close "
    1373:def work_rel(root: Path) -> str:
    1374-    """The change folder of `root`'s repo, relative to a checkout's root: `WORK`. Every path to it,
    1375-    on disk and in git, is built from this, so nothing names the folder twice."""
    1376-    return WORK
    1377-
    1378-
    1379-def work_dir(root: Path) -> Path:

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = '''        rec["needs"] = needs_of(reading)
            rec["column"] = column(reading | {"needs": rec["needs"], "mode": None})
    '''
    new = '''        rec["needs"] = needs_of(reading)
            rec["column"] = column(reading | {"needs": rec["needs"], "mode": None})
            # A shipped change a stopped train put back lands again through the factory (487).
            rec["put_back"] = rec["kind"] == "shipped" and put_back(home, rec["branch"], a["trunk"])
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''def _close_line(rec: dict, a: dict) -> str:
        """A shipped or dropped change's line, naming `/sdlc:close`: marked dropped, or behind the base
        branch while its landing hasn't stopped (a stopped one says so on its `needs you:` line)."""
        mark = "  (dropped)" if rec.get("kind") == "dropped" else ""
        if not mark and rec.get("behind") and not rec.get("needs"):
            mark = f"  (behind {a.get('trunk')} by {rec['behind']}: rebase and ship again)"
        return f"    {rec['id']}  {rec['slug']:<28} → /sdlc:close {rec['id']}{mark}"
    '''
    new = '''def _close_line(rec: dict, a: dict) -> str:
        """A shipped or dropped change's line, naming `/sdlc:close`, or `/sdlc-factory:land` for one a
        stopped train put back (`put_back()`, 487): marked dropped, or behind the base branch while its
        landing hasn't stopped (a stopped one says so on its `needs you:` line)."""
        mark = "  (dropped)" if rec.get("kind") == "dropped" else ""
        if not mark and rec.get("behind") and not rec.get("needs"):
            mark = f"  (behind {a.get('trunk')} by {rec['behind']}: rebase and ship again)"
        step = "/sdlc-factory:land" if rec.get("put_back") else "/sdlc:close"
        return f"    {rec['id']}  {rec['slug']:<28} → {step} {rec['id']}{mark}"
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    t = p.read_text()
    old = '''    # When it was opened (455 R9), for its foot and its wait.
    '''
    new = '''    # A shipped change a stopped train put back (487), as `status` reads it: landed again through
        # the factory, never closed by hand.
        entry["put_back"] = rec["stage"] == "shipped" and read(
            "its branch", lambda: sdlc.put_back(home, name, trunk), False
        )
        # When it was opened (455 R9), for its foot and its wait.
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''    if stage in CLOSED:
            return f"/sdlc:close {entry['id']}"
    '''
    new = '''    if stage in CLOSED:
            return f"/sdlc-factory:land {entry['id']}" if entry.get("put_back") else f"/sdlc:close {entry['id']}"
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev ruff format scripts/board.py scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_board.py tests/test_train.py
Exit: 0
Output:
    2 files reformatted, 5 files left unchanged
    [This command modified 2 files you've previously read: scripts/sdlc.py, scripts/board.py. Call Read before editing.]

### Call 50

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    1 passed in 1.78s

### Call 51

Command:
    sed -n 2241,2250p tests/test_modules.py
Exit: 75
Output:
    487-put-back-changes-and-quiet-notices: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 52

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_landed_tip_is_the_factorys tests/test_modules.py::test_every_shared_name_is_the_factorys tests/test_modules.py::test_factory_records_is_pure_and_loaded_once tests/test_modules.py::test_no_factory_record_is_named_outside_its_reader 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    4 passed in 1.70s

### Call 53

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_agent_says_a_newer_claude_once_per_version 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: {'refusals': ["verdicts says 'stop', not 'build'"]}
    E       assert (1 == 0)
    1 failed in 37.69s

### Call 54

Command:
    grep -n "^def _pool\|^def _real_session" -A30 tests/test_machine.py | head -80
Exit: 0
Output:
    2546-            calls[-1]["during"] = during(k.get("env"))
    2547-        return subprocess.CompletedProcess(argv, 0, stdout, "")
    2548-
    2549-    monkeypatch.setattr(factory.subprocess, "run", run)
    2550-    return calls
    2551-
    2552-
    2553-@pytest.mark.parametrize("level", ["normal", "land"])
    2554-def test_a_session_is_given_its_command_wrapper_as_its_shell_prefix(
    2555-    tmp_path, monkeypatch, slots_on, level
    2556-) -> None:
    2557-    """R3, D7: the session's argv is left as it was but for its timeout hook (374 R7); its env
    2558-    names a wrapper of its own in the git common dir as `CLAUDE_CODE_SHELL_PREFIX`, an executable
    2559-    that runs this very script's `command-run` for the change, its level, its folder and a log of
    2560-    its own; the session holds nothing, so its env has no `SDLC_MACHINE_HELD`. Wrapper and log
    2561-    are gone once it ends."""
    2562-    root = _pool(tmp_path, monkeypatch)
    2563-    folder = root / ".sdlc" / "work" / NAME
    2564-
    2565-    def during(env):

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    t = p.read_text()
    old = '''    root = _pool(tmp_path, monkeypatch)
        seen = _common(root) / factory.CLAUDE_SEEN
        monkeypatch.setattr(factory, "_claude_version", lambda: NEWER)
        said = factory.rules_note(factory._version_text(NEWER))
        assert _audited(root, capsys, monkeypatch, 0)["note"] == said
        assert "note" not in _audited(root, capsys, monkeypatch, 0), "said once for this version"
        assert factory.seen_note(seen.read_text(encoding="utf-8")) == said, "status still reads it"
        later = (*NEWER[:-1], NEWER[-1] + 1)
        monkeypatch.setattr(factory, "_claude_version", lambda: later)
        assert _audited(root, capsys, monkeypatch, 0)["note"] == factory.rules_note(
            factory._version_text(later)
        )
        assert "note" not in _audited(root, capsys, monkeypatch, 0)
    '''
    new = '''    root = _pool(tmp_path, monkeypatch)
        seen = _common(root) / factory.CLAUDE_SEEN
        folder = root / ".sdlc" / "work" / NAME
        fresh = tmp_path / "fresh"
        shutil.copytree(folder, fresh)

        def exit_note() -> str | None:
            # Each exit a fresh round-1 build of the same change, its folder as it began.
            shutil.rmtree(folder)
            shutil.copytree(fresh, folder)
            return _audited(root, capsys, monkeypatch, 0).get("note")

        monkeypatch.setattr(factory, "_claude_version", lambda: NEWER)
        said = factory.rules_note(factory._version_text(NEWER))
        assert exit_note() == said
        assert exit_note() is None, "said once for this version"
        assert factory.seen_note(seen.read_text(encoding="utf-8")) == said, "status still reads it"
        later = (*NEWER[:-1], NEWER[-1] + 1)
        monkeypatch.setattr(factory, "_claude_version", lambda: later)
        assert exit_note() == factory.rules_note(factory._version_text(later))
        assert exit_note() is None
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "^import shutil" tests/test_machine.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 56

Command:
    sed -n 1,30p tests/test_machine.py | grep -n "^import\|^from"
Exit: 0
Output:
    3:from it, through the gate queue, and is told its share of the machine in `SDLC_CPUS`."""
    5:from __future__ import annotations
    7:import importlib.util
    8:import inspect
    9:import json
    10:import os
    11:import re
    12:import shlex
    13:import subprocess
    14:import sys
    15:import threading
    16:from contextlib import ExitStack, contextmanager, suppress
    17:from datetime import datetime, timedelta
    18:from pathlib import Path
    20:import pytest
    21:from factory_helpers import (

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    t = p.read_text()
    t = t.replace("import shlex\nimport subprocess\n", "import shlex\nimport shutil\nimport subprocess\n", 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_machine.py::test_agent_says_a_newer_claude_once_per_version 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: said once for this version
    E       assert "claude 2.1.347 is newer than 2.1.346, the newest whose Bash rule matching was rechecked: per-command holds still read...ules as matching the agent's own command; a person rechecks it by the recipe in the factory README's Per
    E        +  where "claude 2.1.347 is newer than 2.1.346, the newest whose Bash rule matching was rechecked: per-command holds still read...ules as matching the agent's own command; a person rechecks it by the recipe in the factory README's
    1 failed in 1.33s

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''    return rules_note(data.get("version")) if isinstance(data, dict) else None


    # Written only by the audit'''
    new = '''    return rules_note(data.get("version")) if isinstance(data, dict) else None


    def rules_told(where: Path, version: str) -> str | None:
        """`rules_note()` for an agent's exit, said once a version (487): the note the first exit
        under `version` meets, recorded as `CLAUDE_SEEN`'s `told`, and None at a later exit whose
        `told` already names it. `start` and `status` read `version` alone and say it as before. A
        record that won't read or write leaves the note said, never dropped."""
        note = rules_note(version)
        if note is None:
            return None
        path = where / CLAUDE_SEEN
        try:
            seen = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            seen = None
        seen = seen if isinstance(seen, dict) else {"version": version}
        if seen.get("told") == version:
            return None
        with suppress(OSError):
            _record_write(path, json.dumps({**seen, "told": version}) + "\\n")
        return note


    # Written only by the audit'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''    with suppress(OSError):
            seen = {"version": _version_text(version), "at": _utc_now()}
            _record_write(where / CLAUDE_SEEN, json.dumps(seen) + "\\n")
    '''
    new = '''    with suppress(OSError):
            seen = {"version": _version_text(version), "at": _utc_now()}
            # The version an agent's exit last told (`rules_told()`, 487), kept across sessions.
            with suppress(OSError, ValueError, AttributeError):
                told = json.loads((where / CLAUDE_SEEN).read_text(encoding="utf-8")).get("told")
                seen |= {"told": told} if isinstance(told, str) else {}
            _record_write(where / CLAUDE_SEEN, json.dumps(seen) + "\\n")
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''            notes = (rules_note(plan["version"]), command_audit(plan, log, done))'''
    new = '''            notes = (rules_told(plan["where"], plan["version"]), command_audit(plan, log, done))'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''# The `claude` version the newest per-command session ran under, in the git common dir: written by
    # `command_slots()` from the version it already read, read by `start` and `status`.'''
    new = '''# The `claude` version the newest per-command session ran under, in the git common dir: written by
    # `command_slots()` from the version it already read, read by `start` and `status`; and `told`,
    # the version an agent's exit last said the note for (`rules_told()`, 487).'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_machine.py tests/test_modules.py && uv run --group dev pytest -q tests/test_machine.py::test_agent_says_a_newer_claude_once_per_version tests/test_machine.py::test_agent_says_a_newer_claude_in_its_note tests/test_machine.py::test_per_command_holds_record_the_claude_they_ran_under tests/test_machine.py::test_start_says_a_newer_claude_once 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    3 files left unchanged
    5 passed in 1.75s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 59

Command:
    grep -rn "newer \`claude\`\|newer claude\|CLAUDE_SEEN\|sdlc-factory-claude-seen" --include=*.md . | grep -v "^./.sdlc/work" | head
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md

### Call 60

Command:
    git grep -n -e 'newer `claude`' -e 'claude-seen' -- '*.md' ':!.sdlc/work' | head
Exit: 0
Output:
    plugins/factory/README.md:434:  capture shows. A newer `claude` holds per command on the same reading, and the session audit
    plugins/factory/README.md:436:  otherwise. Nothing checks the reading on a newer `claude` by itself, so the factory says so:
    plugins/factory/README.md:438:  `sdlc-factory-claude-seen.json` in the git common dir, from the version it already read, and
    plugins/factory/README.md:478:  `claude` version, and `agent` says so in a `note`. A newer `claude` tries

### Call 61

Command:
    git grep -n "_unlanded_shipped\|put back\|put-back" -- docs/REFERENCE.md plugins/factory/README.md | head
Exit: 0
Output:
    docs/REFERENCE.md:1118:decision, so a change they shipped, dropped or put back to `build` leaves Needs you for the column
    docs/REFERENCE.md:1628:(one it changes is put back and the release refused), and the end of whose output is kept on the
    plugins/factory/README.md:232:  put-back keeps it. A train state written before this held a fix the landing no longer makes:
    plugins/factory/README.md:757:and at `stage: shipped` for a change a train put back. Its question and preview name each answer
    plugins/factory/README.md:768:of the change, or, for a change a train put back, amends it into the landing commit. A round
    plugins/factory/README.md:1107:                                commit, or an amend of a put-back change's

### Call 62

Command:
    git grep -n "→ /sdlc:close\|close line\|/sdlc:close NNN" -- docs README.md skills | head
Exit: 0
Output:
    docs/REFERENCE.md:998:/sdlc:close NNN` line, and a factory landing in flight on its change's line.
    skills/close/SKILL.md:55:run `sdlc.py status` instead and ask which of the changes with a `→ /sdlc:close` line under
    skills/close/SKILL.md:158:     finish with `/sdlc:close NNN` from a session in the main checkout.
    skills/drop/SKILL.md:112:     `/sdlc:close NNN` from a session in the main checkout.
    skills/drop/SKILL.md:114:     committed on the branch, so a rerun is `/sdlc:close NNN`, which picks up where it stopped.
    skills/ship/SKILL.md:479:`--git-common-dir`), end the report with the next step: **`/sdlc:close NNN`**. It brings the
    skills/status/SKILL.md:56:the shipped or dropped changes waiting on close, each a `→ /sdlc:close NNN` line, and a factory
    skills/status/SKILL.md:184:2. A `→ /sdlc:close NNN` line under `Landing` — `/sdlc:close NNN` lands it.

### Call 63

Command:
    sed -n 994,1000p docs/REFERENCE.md; sed -n 53,60p skills/status/SKILL.md; sed -n 180,190p skills/status/SKILL.md
Exit: 0
Output:
    `■ Stalled`, just above Needs you and printed only when it holds a change, lists each factory
    **The open changes come under the board's states**, in its order: `■ Planned`, `■ Designing`,
    `■ Building`, `■ Ready` and `■ Landing`, each with its count, an empty one alone. They are the
    board's columns by the same rule, so a change is under the heading its card is in. `Landing` holds
    the shipped or dropped changes waiting on close, each a `→ /sdlc:close NNN` line, and a factory
    landing in flight.

    **`■ Stalled`, when it shows, sits just above it**: each factory change left idle at a step its
    supervisor owes, with nothing running on it, and under it `stalled at <step> since HH:MM UTC:
    change in flight (marked neither `quiet` nor `stopped`) is never picked: say it's in flight in the
    shape line.

    1. Anything `vet --strict` flags as broken — fix the pipeline before extending it.
    2. A `→ /sdlc:close NNN` line under `Landing` — `/sdlc:close NNN` lands it.
    3. A `stopped` change, or a quiet one already at `stage: build` or later — finish what's started
       before opening more. A stopped one's command is its own `→` line, and its `⚠` lines are the why.
    4. A quiet change others are declared to depend on: nothing that reads a thing can be built, or
       pointed at it, until the thing exists.
    5. `Unpushed` — `/sdlc:publish`, from the main checkout: landed work on one machine alone is work
       that can be lost, and the issues it closes still read as open.

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    old = '''lists each shipped or dropped change waiting on close, a stopped rebase's included, on a `→
    /sdlc:close NNN` line, and a factory landing in flight on its change's line.'''
    new = '''lists each shipped or dropped change waiting on close, a stopped rebase's included, on a `→
    /sdlc:close NNN` line, but `→ /sdlc-factory:land NNN` for one a stopped train put back (its
    landing commit on its branch, no `Close` commit for it on the base), which lands again through the
    train's gate, and a factory landing in flight on its change's line. The board's next step says the
    same.'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    p = Path("skills/status/SKILL.md")
    t = p.read_text()
    old = '''the shipped or dropped changes waiting on close, each a `→ /sdlc:close NNN` line, and a factory
    landing in flight.'''
    new = '''the shipped or dropped changes waiting on close, each a `→ /sdlc:close NNN` line (`→
    /sdlc-factory:land NNN` for one a stopped train put back), and a factory landing in flight.'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''2. A `→ /sdlc:close NNN` line under `Landing` — `/sdlc:close NNN` lands it.'''
    new = '''2. A `→ /sdlc:close NNN` line under `Landing` — `/sdlc:close NNN` lands it; a `→
       /sdlc-factory:land NNN` line, a change a stopped train put back, lands through the factory.'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 65

Command:
    sed -n 125,172p tests/test_update.py; sed -n 444,470p tests/test_update.py
Exit: 0
Output:
        assert sdlc.cli_status(host, host, argparse.Namespace(all=False)) == 0
        assert f"■ Update: {LINE}" in capsys.readouterr().out
        assert _network(argvs) == []
        path = sdlc.updates._update_cache_path(host)
        data = json.loads(path.read_text(encoding="utf-8"))
        path.write_text(json.dumps(data | {"latest": None}), encoding="utf-8")
        assert sdlc.updates.update_nudge(host) is None
        old = (datetime.now(UTC) - timedelta(days=2)).isoformat()
        path.write_text(json.dumps(data | {"checked": old}), encoding="utf-8")
        assert sdlc.updates.update_nudge(host) is None
        path.unlink()
        assert sdlc.updates.update_nudge(host) is None


    # ---------------------------------------------------------------- setup's line (213)


    def _behind(host: Path, plugin: Path, recorded: str, running: str) -> None:
        """`host` set up by a plugin at `recorded`, a config key new since, and `running` now."""
        source = sdlc.release_source()

### Call 66

Command:
    uv run --group dev pytest -q tests/test_update.py::test_a_clone_beside_an_older_install_is_never_told 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    1 passed in 1.30s

### Call 67

Command:
    ! uv run --group dev pytest -q tests/test_update.py::test_a_clone_beside_an_older_install_is_never_told
Exit: 0
Output:
        ) -> None:
            """487: a session running a clone read in place, newer than the release, with an older
            marketplace install beside it that applies here (the recorded rows' 1.10.0) and the day's check
            that install's copy left in the shared cache: the clone's hook prints no version line, and its
            `status` none either, so the older install's version is never said against the running one."""
            assert _hook(host, capsys), "the cached copy's own check says its line"
            clone = tmp_path / "clone"
            _manifest(clone, "1.12.0", sdlc.release_source())
            (clone / ".git").mkdir()
            monkeypatch.setattr(sdlc, "PLUGIN_DIR", clone)
            argvs.clear()
    >       assert _hook(host, capsys) == ""
    E       assert '{"systemMess...lc:update"}\n' == ''
    E
    E         + {"systemMessage": "sdlc 1.11.0 is out (sdlc 1.10.0 at user scope, sdlc 1.10.0 at project scope, sdlc-factory 1.10.0 at project scope): /sdlc:update"}

    tests/test_update.py:388: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_update.py::test_a_clone_beside_an_older_install_is_never_told
    1 failed in 0.42s

### Call 68

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    All checks passed!
    240 files already formatted

### Call 69

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_update.py tests/test_patch_round.py tests/test_modules.py -n 1
Exit: 1
Output:
            module_functions = set(_functions(module_tree))
            stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
            assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
            called_by_module = _reached(module_tree, binding)
            called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
            should_move = []
            for name, node in _functions(script_tree).items():
                if name not in called_by_module or name in called_beside:
                    continue
                rest = [n for n in script_tree.body if n is not node]
                if not any(name in _named(n) for n in rest):
                    should_move.append(name)
    >       assert not should_move, f"only {module.name} calls these; they should move: {should_move}"
    E       AssertionError: only landing.py calls these; they should move: ['landed_tip']
    E       assert not ['landed_tip']

    tests/test_modules.py:785: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    1 failed, 777 passed, 68 skipped in 141.32s (0:02:21)

### Call 70

Command:
    grep -n "LANDING_PY\|landing.py" tests/test_modules.py | head -20
Exit: 0
Output:
    2:in `plugins/factory/scripts/landing.py`, each loaded by path and bound to a live view of its
    27:LANDING_PY = ROOT / "plugins" / "factory" / "scripts" / "landing.py"
    325:        LANDING_PY,
    338:        [LANDING_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],
    347:        [LANDING_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],
    356:        [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, PARKING_PY, HOLDING_PY],
    365:        [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, HOLDING_PY],
    374:        [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY],
    440:        pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),
    562:    test_the_named_code_lives_in_its_module(FACTORY_PY, LANDING_PY, LANDING_NAMES)
    870:        pytest.param(LANDING_PY, "factory", id="landing"),
    898:    """452 R5: each close key `landing.py` compares is a key `sdlc.py` reads, under the same
    912:    [FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],
    916:    """R9, 171 R8: `factory.py`, `landing.py` and `run_state.py` never import `sdlc.py` nor load
    945:    FACTORY_PY, LANDING_PY, AUTOPILOT_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
    1207:    ("landing.py", "_land_close_step"): ["{'GIT_EDITOR': 'true'}"],
    1208:    ("landing.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    1210:    ("landing.py", "_base_tree"): [
    1214:    ("landing.py", "_base_ignored"): ["{'GIT_DIR': gitdir, 'GIT_WORK_TREE': str(where)}"],
    1225:    ("landing.py", "_git_run"): ["factory.git_env(env)"] * 2,

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py")
    t = f.read_text()
    start = t.index("\n\ndef landed_tip(")
    end = t.index("\n\nFRESH_SKIPPED", start)
    block = t[start:end]
    t = t[:start] + "\n" + t[end+2:]
    f.write_text(t)
    l = Path("plugins/factory/scripts/landing.py")
    s = l.read_text()
    new = '''def landed_tip(body: str, intent: str) -> bool:
        """Whether a branch tip is a landing's commit, from its message and its `intent.md` there:
        `Sdlc-Landed:` on a line of the message, and the intent at `stage: shipped`. A tip with no
        intent is "" and never one. `_landing_commit()` reads a tip by it, and `sdlc`'s status and
        board a change a train put back (487); `factory_records.py` holds the same source, its
        `factory.` names its own. Pure."""
        if f"\\n{factory.LANDED}: " not in "\\n" + body.strip():
            return False
        return factory.frontmatter(intent.strip()).get("stage") == "shipped"


    def _landing_commit(tree: Path, name: str) -> str | None:'''
    assert s.count("def _landing_commit(tree: Path, name: str) -> str | None:") == 1
    s = s.replace("def _landing_commit(tree: Path, name: str) -> str | None:", new, 1)
    s = s.replace("return head if factory.landed_tip(body, intent) else None", "return head if landed_tip(body, intent) else None")
    l.write_text(s)
    r = Path("scripts/factory_records.py")
    u = r.read_text()
    old = u[u.index("def landed_tip("):u.index("\n\n\ndef in_train(")]
    newr = '''def landed_tip(body: str, intent: str) -> bool:
        """Whether a branch tip is a landing's commit, from its message and its `intent.md` there:
        `Sdlc-Landed:` on a line of the message, and the intent at `stage: shipped`. A tip with no
        intent is "" and never one. `_landing_commit()` reads a tip by it, and `sdlc`'s status and
        board a change a train put back (487); `factory_records.py` holds the same source, its
        `factory.` names its own. Pure."""
        if f"\\n{LANDED}: " not in "\\n" + body.strip():
            return False
        return frontmatter(intent.strip()).get("stage") == "shipped"'''
    u = u.replace(old, newr)
    u = u.replace("""# caller runs git (`sdlc.put_back()`); these copies of `factory.py`'s judge what it read.""",
     """# caller runs git (`sdlc.put_back()`); these copies of `factory.py`'s and `landing.py`'s judge what
    # it read.""")
    r.write_text(u)
    m = Path("tests/test_modules.py")
    v = m.read_text()
    old = '''    """487: core reads a change a stopped train put back by the factory's own rule, a pinned copy
        of `landed_tip()` and the `frontmatter()` it reads with, under `LANDED`'s value (which
        `test_every_shared_name_is_the_factorys` compares); and it judges a tip as the factory does."""
        for name in ("landed_tip", "frontmatter"):
            assert _source_of(RECORDS_PY, name) == _source_of(FACTORY_PY, name), name
        records = _load("factory_records_landed", RECORDS_PY)
        factory = _load("factory_landed_theirs", FACTORY_PY)
        assert records.LANDED == factory.LANDED
    '''
    new = '''    """487: core reads a change a stopped train put back by the factory's own rule, a pinned copy
        of `landing.py`'s `landed_tip()`, the factory's names in it read bare, and of `factory.py`'s
        `frontmatter()` it reads with, under `LANDED`'s value (which
        `test_every_shared_name_is_the_factorys` compares); and it judges a tip as the factory does."""
        theirs = _source_of(LANDING_PY, "landed_tip").replace("factory.", "")
        assert _source_of(RECORDS_PY, "landed_tip") == theirs
        assert _source_of(RECORDS_PY, "frontmatter") == _source_of(FACTORY_PY, "frontmatter")
        records = _load("factory_records_landed", RECORDS_PY)
        factory = _load("factory_landed_theirs", FACTORY_PY)
        assert records.LANDED == factory.LANDED
    '''
    assert v.count(old) == 1
    v = v.replace(old, new)
    v = v.replace("        assert records.landed_tip(body, intent) is factory.landed_tip(body, intent) is want",
                  "        assert records.landed_tip(body, intent) is factory.landing.landed_tip(body, intent) is want")
    m.write_text(v)
    EOF
    grep -n "landed_tip" plugins/factory/scripts/*.py scripts/*.py tests/test_modules.py; grep -n "^LANDING_NAMES" -A3 tests/test_modules.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3567:def landed_tip(body: str, intent: str) -> bool:
    plugins/factory/scripts/landing.py:3590:    return head if landed_tip(body, intent) else None
    scripts/factory_records.py:611:def landed_tip(body: str, intent: str) -> bool:
    scripts/sdlc.py:6793:    line, and its branch's tip the landing's commit (`factory_records.landed_tip()` of the tip's
    scripts/sdlc.py:6809:    return factory_records.landed_tip(body, intent)
    tests/test_modules.py:2248:def test_landed_tip_is_the_factorys() -> None:
    tests/test_modules.py:2250:    of `landing.py`'s `landed_tip()`, the factory's names in it read bare, and of `factory.py`'s
    tests/test_modules.py:2253:    theirs = _source_of(LANDING_PY, "landed_tip").replace("factory.", "")
    tests/test_modules.py:2254:    assert _source_of(RECORDS_PY, "landed_tip") == theirs
    tests/test_modules.py:2267:        assert records.landed_tip(body, intent) is factory.landing.landed_tip(body, intent) is want
    132:LANDING_NAMES = {
    133-    "cmd_land",
    134-    "cmd_land_close",
    135-    "cmd_land_check",

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for p in ("plugins/factory/scripts/landing.py", "scripts/factory_records.py"):
        f = Path(p); t = f.read_text()
        old = """    board a change a train put back (487); `factory_records.py` holds the same source, its
        `factory.` names its own. Pure.\"\"\""""
        new = """    board a change a train put back (487); `factory_records.py` holds the same source, reading
        the factory's names as its own. Pure.\"\"\""""
        assert t.count(old) == 1, p
        f.write_text(t.replace(old, new))
    EOF
    uv run --group dev ruff format scripts plugins tests && uv run --group dev ruff check scripts plugins tests && uv run --group dev pytest -q tests/test_modules.py tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing tests/test_patch_round.py -n 1
Exit: 0
Output:
    240 files left unchanged
    All checks passed!
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 38%]
    ........................................................................ [ 76%]
    .............................................                            [100%]
    189 passed in 33.25s
    [This command modified 2 files you've previously read: scripts/factory_records.py, plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/487-put-back-changes-and-quiet-notices/plan.md")
    t = p.read_text()
    old = """- `plugins/factory/scripts/factory.py`: a pure `landed_tip(body, intent)`, the rule
      `landing._landing_commit()` applies to a branch tip's message and its `intent.md`, which that
      function now calls; `rules_told()`, the agent exit's note, once per version, recorded as
      `told` in `CLAUDE_SEEN`; `command_slots()` keeps `told` when it rewrites the file.
    - `scripts/factory_records.py`: pinned copies of `landed_tip()` and `frontmatter()` (under
      `factory.py`'s names, with `LANDED`), so core reads a put-back change by the factory's rule."""
    new = """- `plugins/factory/scripts/landing.py`: a pure `landed_tip(body, intent)`, the rule
      `_landing_commit()` applied inline to a branch tip's message and its `intent.md`, which that
      function now calls. It lives in `landing.py`, its only caller, as `test_modules.py`'s line between
      script and module asks (first drafted in `factory.py`, moved when that test said so).
    - `plugins/factory/scripts/factory.py`: `rules_told()`, the agent exit's note, once per version,
      recorded as `told` in `CLAUDE_SEEN`; `command_slots()` keeps `told` when it rewrites the file.
    - `scripts/factory_records.py`: pinned copies of `landed_tip()` (`landing.py`'s, its `factory.`
      names read bare), `frontmatter()` (`factory.py`'s) and `LANDED`, so core reads a put-back change
      by the factory's rule."""
    assert t.count(old) == 1
    t = t.replace(old, new)
    t = t.replace("""5. **The hook.** Test: a running copy read in place, an older marketplace install beside it and a
       newer release: the hook and `status` print no version line.""",
    """5. **The hook.** Test: a running copy read in place, an older marketplace install beside it and a
       newer release: the hook and `status` print no version line. As built, the in-place copy was
       already silent (`hook_line()` and `update_nudge()` ask `in_place()` of the running copy's own
       root), so the test pins it, and no code changed; the line seen came from a copy not read in
       place (see the report's FINDING).""")
    t = t.replace("""- `plugins/factory/README.md`""", "")
    t = t.replace("""- `tests/test_train.py`: `STEP_GIT_BOUND` remeasured.""", """- `tests/test_train.py`: `STEP_GIT_BOUND` remeasured.
    - Docs: the factory README's Per-command slots (the note once a version), `docs/REFERENCE.md`'s
      status section and `skills/status/SKILL.md` (the `→ /sdlc-factory:land NNN` line).""")
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 74

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 487
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/487-put-back-changes-and-quiet-notices/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it run

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 75

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing tests/test_modules.py::test_landed_tip_is_the_factorys tests/test_machine.py::test_agent_says_a_newer_claude_once_per_version tests/test_update.py::test_a_clone_beside_an_older_install_is_never_told tests/test_train.py::test_a_green_train_of_three_gates_once
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 36.10s

### Call 76

Command:
    git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_board.py
     M tests/test_machine.py
     M tests/test_modules.py
     M tests/test_train.py
     M tests/test_update.py
    ?? .sdlc/work/487-put-back-changes-and-quiet-notices/

## Run 2

Session: 9e8d5b6f-a2b1-4015-9601-af1cb2377ea1
Task: mend
Replaced: 2bdfb4438a0795d1

### Call 1

Command:
    uv run --group dev ruff format scripts plugins tests && uv run --group dev ruff check scripts plugins tests && uv run --group dev pytest -q tests/test_modules.py tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing tests/test_patch_round.py -n 1
Exit: 0
Output:
    240 files left unchanged
    All checks passed!
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 38%]
    ........................................................................ [ 76%]
    .............................................                            [100%]
    189 passed in 41.47s

