# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 38cfaa9b-09fc-4ede-bf04-0ed022df9816
Task: build

### Call 1

Command:
    ls .sdlc/work/616-factory-tunes-its-settings/ && cat .sdlc/work/616-factory-tunes-its-settings/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    machine's slots, the reviewers and rounds at full and light depth, which roles run on which model
    at which effort, the light depth's threshold, `max_runs`, and the autopilot's bounds. Each was set
    by hand, once, and is changed only when someone notices something. The factory's own records
    already hold what would show whether a setting is right: each run's cost and time by role, how
    often each reviewer's `CHANGE` lines the arbiter kept or dropped, rounds per change, machine waits
    by cause, red round gates, and mends by cause.

    `/sdlc:setup tune` (561) puts each core config key beside the repo's own figures and proposes
    edits behind one approval, but it never edits `.sdlc/factory.toml`, and `sdlc` can't read the
    factory's settings or most of its records. Nothing does the same for the factory. So a reviewer
    whose findings the arbiter almost always drops keeps running every round, a role on a costly model
    keeps it where a cheaper one would do, and the slots stay where they were set while agents wait.

    ## Outcome

    - `factory.py tune` prints each `.sdlc/factory.toml` setting beside the figures the factory's run
      records hold for it, read-only, in the same shape as `sdlc.py tune`: the key, its value, its
      default, whether the file sets it, whether changing it could lighten a review, and each figure
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/616-factory-tunes-its-settings/intent.md
Exit: 0
Output:
    - Read-only up to the yes: git reads and files alone, no agent, no host command, no network.
    - Never propose a setting from a figure taken over too few runs to mean anything: the figure's `n`
      is always shown, and the skill says when it is too small to act on.
    - The autopilot's `[autopilot] guards` and anything that guards a review are proposed only with
      `lightens review:` first.
    - The new skill counts toward O7's token measure: keep it short, and put what only some runs need
      in a side file.

    ## Open questions

    - ~~Which settings have figures enough to propose from today, and which only get `unmeasured` until
      the records hold more?~~ Resolved: the panel, rounds, each role's model and effort,
      `machine.slots`, `land.batch`, `land.moves` and `autopilot.debt`; the rest show none until a
      record holds one, and a figure over fewer than 5 changes is `few` (spec R4–R11).
    - ~~Should `/sdlc-factory:tune` also be offered from `/sdlc:setup tune` when the factory is enabled,
      or stay its own skill?~~ Resolved: its own skill, with no pointer from setup's tune (spec,
      Alternatives rejected).
    - ~~Does the retrospective name a factory setting worth tuning, the way it names a core key, or is
      that left to this skill?~~ Resolved: left to this skill; a retro pointer would be a change of its
      own.

### Call 3

Command:
    cat .sdlc/work/616-factory-tunes-its-settings/spec.md
Exit: 0
Output:
    id: 616
    slug: factory-tunes-its-settings
    kind: spec
    created: 2026-12-26
    updated: 2026-12-26
    ---

    # 616 — The factory tunes its own settings from what its runs show · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    R1. `factory.py tune`, run from any checkout, reads the main checkout (`main_checkout()`) and prints one JSON object with the parts `window`, `keys`, `overall`, `max_runs` and `warnings`, a key or an `overall` row a line, as `sdlc.py tune`'

    ...
    </persisted-output>

### Call 4

Command:
    cat .sdlc/work/616-factory-tunes-its-settings/plan.md; ls -R .sdlc/work/616-factory-tunes-its-settings/runs | head -50; git status --short; git log --oneline -3
Exit: 0
Output:
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/616-factory-tunes-its-settings/
    b8a3eb4e File 2026-12-27-9, 2026-12-27-10
    f3bc440a Close 604-marshal-adds-ready-changes
    21b2abf2 The marshal adds ready changes with no signal to a train under way

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings/.sdlc/work/616-factory-tunes-its-settings/runs && cat held.md spec-questions.md; ls -la; git -C ../../../.. log --oneline -1 -- .sdlc/work/616-factory-tunes-its-settings
Exit: 0
Output:
    - **The contract change (flagged in *Contracts touched*).** Should the factory commit the approved edit through `sdlc.py setup-commit` (`tune --commit`)? Yes means AGENTS.md's "`landing.py` is the one place it commits" gains `tune --commit`
    - **The commit's subject.** Reusing `setup-commit` means `Refresh the sdlc setup for <version>`, the same subject `/sdlc:setup tune`'s edits land under. A subject of its own (`Tune the factory's settings`) needs a flag on `setup-commit`, wh
    - **Seeds: filed behind the yes, or printed?** This spec prints `/sdlc:idea …` lines for you to type, as the factory's `eval` and `review` hand you `/sdlc:bug` lines. Filing them behind the one yes, as `/sdlc:setup tune` does, saves those s
    - **The pull-request path.** With `[git] land = "pr"`, `tune --commit` proposes through setup's own pull request, and `/sdlc:setup` brings it in once merged. That needs a side file (`pr.md`) restating part of setup's `pull-request.md` for t
    - **Should `/sdlc:setup tune` point to `/sdlc-factory:tune` when the factory is enabled?** Not in this spec: setup's `tune.md` keeps "Never edit `.sdlc/factory.toml`". Adding a one-line pointer there costs core skill tokens (O7) for every h
    - **Should the retrospective name factory settings worth tuning?** Not in this spec. The retrospective already reports the figures (spend by role, machine waits, depth). Having it point at `/sdlc-factory:tune` would be a retro change of its

    **Nits and design notes:** no nits were offered and none was taken in, so the Requirements have no `Nits taken in:` line. No design notes were named.
    total 128
    drwxr-xr-x@ 11 <term>  staff    352 27 Dec 11:17 .
    drwxr-xr-x@  6 <term>  staff    192 26 Dec 21:37 ..
    -rw-r--r--@  1 <term>  staff     37 27 Dec 11:17 builder.sessions
    -rw-r--r--@  1 <term>  staff    390 26 Dec 21:33 costs.jsonl
    -rw-r--r--@  1 <term>  staff    205 27 Dec 11:17 held.md
    -rw-r--r--@  1 <term>  staff    473 27 Dec 11:17 machine-use.jsonl
    -rw-r--r--@  1 <term>  staff    290 27 Dec 11:17 machine-waits.jsonl
    -rw-r--r--@  1 <term>  staff    264 27 Dec 11:17 session-start.jsonl
    -rw-r--r--@  1 <term>  staff  30150 26 Dec 21:36 spec-draft.md
    -rw-r--r--@  1 <term>  staff   3358 26 Dec 21:33 spec-questions.md
    -rw-r--r--@  1 <term>  staff     37 26 Dec 21:25 spec-writer.sessions

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings && ls plugins/factory/scripts plugins/factory/skills tests | head -120 && wc -l plugins/factory/scripts/*.py scripts/run_records.py scripts/retro.py && echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    test_register_github.py
    test_register_lands.py
    test_register_move.py
    test_registry.py
    test_release_lifecycle.py
    test_release_pull_request.py
        2387 plugins/factory/scripts/autopilot.py
        1763 plugins/factory/scripts/evidence.py
       15868 plugins/factory/scripts/factory.py
         940 plugins/factory/scripts/holding.py
        4331 plugins/factory/scripts/landing.py
        1203 plugins/factory/scripts/machine_pool.py
         417 plugins/factory/scripts/parking.py
         983 plugins/factory/scripts/patch_round.py
         740 plugins/factory/scripts/run_state.py
        3793 plugins/factory/scripts/train.py
        4251 scripts/run_records.py
        8418 scripts/retro.py
       45094 total
    SDLC_CPUS=1

### Call 7

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^DEFAULTS\|^ROLES\|^FIXED_MODELS\|^SCALED\|^def model_for\|^EFFORT_KEYS\|^EFFORT_DEFAULTS\|^REMOVED_KEYS\|^def load_config\|^def closes\|^def _load_run_records\|^def _sdlc\|^def main_checkout\|^def max_runs\|^HELP_ORDER\|^def cmd_escapes\|holding\b.*=\|_load_bound\|^def _bind\|^CONFIG_FILE\|^def autopilot_running\|SDLC_FACTORY_AGENT_SESSION\|^def _git\b\|^def work_rel\|^def _base\b\|^def _sensitive\|^FACTORY_KEYS\|^def cmd_config\|^GATE_FIXES\|^def main\b\|add_parser(\"escapes\"\|add_parser(\"config\"" $F | head -80
Exit: 0
Stages: 0 0
Output:
    531:GATE_FIXES = 2
    631:CONFIG_FILE = Path(".sdlc") / "factory.toml"
    846:def _git(root: Path, *args: str) -> str | None:
    1015:def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
    1412:def model_for(role: str, cfg: dict, tier: int | None, level: str) -> str:
    1562:def work_rel(root: Path) -> str:
    1568:def max_runs(cfg: dict) -> int:
    1582:def _base(root: Path) -> str | None:
    1701:def _sensitive(root: Path, base: str) -> list[str]:
    2143:def cmd_config(root: Path) -> int:
    5813:AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    6927:def autopilot_running(root: Path) -> bool:
    12200:def _sdlc(
    13052:def closes(root: Path, base: str) -> tuple[dict[str, dict], list[dict]]:
    13080:def cmd_escapes(root: Path, limit: int) -> int:
    13253:def main_checkout(root: Path) -> Path:
    13986:        found = f", holding the findings of {days}" if (days := spike_days(start)) else ""
    15199:def _binds(host: str, port: int) -> bool:
    15676:holding = _load_holding()
    15828:def main() -> int:

### Call 8

Command:
    F=plugins/factory/scripts/factory.py; sed -n 150,420p $F
Exit: 0
Output:
    )
    # The stages a factory step moves a change between, those the stage table's `stage` rows move to
    # (523). `shipped` stays `sdlc ship`'s alone.
    STAGES = tuple(
        s for s in run_records.STAGE_LIFECYCLE["states"]
        if any((to, by) == (s, "stage") for _, to, by in run_records.STAGE_LIFECYCLE["transitions"])
    )  # fmt: skip
    # What each step may start from: a build alone, since the factory's spec skill was retired (517).
    # A build left at `stage: build` by a run that stopped resumes; a Tier 2 at `plan` starts with the
    # spec-writer's draft, shown before the run's one gate.
    STARTS = {"build": run_records.STAGE_LIFECYCLE["starts"]}
    # The approver's answer on a `checks.md` changed since the person's yes (`--task land-checks`).
    CHECKS_RE = re.compile(r"^CHECKS: (HARMLESS|ESCALATE)\s*$")
    # A problem in code the change didn't touch: filed for later, never reworked.
    PREEXISTING_RE = re.compile(r"^\s*- PREEXISTING:\s*(.+?)\s*$")
    # A reviewer's nit, under its `## Notes`: recorded in findings.md, never verified or reworked.
    # (`NIT_RE` is the register's `[nit]` heading.)
    FINDING_NIT_RE = re.compile(r"^\s*- NIT:\s*(.+?)\s*$")
    # A nit's weights, which its reviewer writes at its end by the process doc's rubric: `{<theme>
    # <cost> <value>}`, one word each. Read off the nit's text; a nit without them, or with a word the

### Call 9

Command:
    F=plugins/factory/scripts/factory.py; sed -n 1000,1110p $F; sed -n 1405,1440p $F; sed -n 1555,1600p $F; sed -n 1695,1720p $F
Exit: 0
Output:
    def _sensitive(root: Path, base: str) -> list[str]:
        return _review_list(root, base, "sensitive")


    def _irreversible(root: Path, base: str) -> list[str]:
        return _review_list(root, base, "irreversible")


    def _base_command(root: Path, base: str, key: str) -> str | None:
        """`[commands] <key>` as the base branch holds it (`check`, `build`, `build_when`), never this
        checkout's: a change can't edit the gate it is judged by. None when the base branch names
        none, or only blanks."""
        try:
            data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
        except tomllib.TOMLDecodeError:
            return None
        commands = data.get("commands")
        value = commands.get(key) if isinstance(commands, dict) else None
        return value if isinstance(value, str) and value.strip() else None

### Call 10

Command:
    F=plugins/factory/scripts/factory.py; sed -n 1110,1135p $F; grep -n "^CONFIG\|^DEBT_WEIGHTS\|^RISK_WEIGHTS\|^def autopilot_config" -A25 plugins/factory/scripts/autopilot.py | head -110
Exit: 0
Stages: 0 0
Output:
    185-    warnings: list[str] = []
    186-    if not isinstance(table, dict):
    187-        table, warnings = {}, ["autopilot must be a table"]
    188-    cfg = dict(CONFIG)
    189-    for key, value in table.items():
    190-        if key in ("debt_weights", "risk_weights") and isinstance(value, dict):
    191-            continue
    192-        flag = key == "enabled" and isinstance(value, bool)
    193-        if flag or key in ("parallel", "wait", "debt", "risk") and _whole(value):
    194-            cfg[key] = value
    195-        elif key == "guards" and isinstance(value, list) and all(isinstance(v, str) for v in value):
    196-            cfg[key] = list(value)
    197-        else:
    198-            warnings.append(f"autopilot.{key} isn't a setting autopilot reads, or has a bad value")
    199-    debt = table.get("debt_weights") if isinstance(table.get("debt_weights"), dict) else {}
    200-    risk = table.get("risk_weights") if isinstance(table.get("risk_weights"), dict) else {}
    201-    cfg["debt_weights"], more = _weights(
    202-        dict(DEBT_WEIGHTS), debt, "debt_weights", set(DEBT_WEIGHTS)
    203-    )
    204-    warnings += more

### Call 11

Command:
    F=plugins/factory/scripts/factory.py; sed -n 204,225p plugins/factory/scripts/autopilot.py; sed -n 2130,2200p $F; grep -n "autopilot_config\|autopilot = _load\|^def _load_holding" $F | head
Exit: 0
Stages: 0 0
Output:
        closing = f"… {more} more line{'s' if more > 1 else ''}{where}"
        return "\n".join([*lines[:PREVIEW_LINES], closing])


    # What `start --for build` says on Windows (330 R8), where Claude Code may give a headless session
    # `PowerShell` and no `Bash`: a warning and the preview's last line, never a refusal.
    SHELL_UNKNOWN = (
        "Shell: on Windows a headless agent session gets the Bash or the PowerShell tool by Claude "
        "Code's own settings, which the script can't read without a paid run; every factory agent "
        "that runs commands lists both, and a session given neither stops at its first evidence check"
    )


    def shell_note(platform: str) -> str | None:
        """`SHELL_UNKNOWN` on Windows (`win32`), else None: which shell a session gets is Claude Code's
        choice, read by nothing here, and `claude` is never run to learn it (330 R8)."""
        return SHELL_UNKNOWN if platform == "win32" else None
    344:    # Autopilot's table (216), read from the base branch alone by `autopilot.autopilot_config()`.
    15661:def _load_holding():
    15712:autopilot = _load_autopilot()

### Call 12

Command:
    F=plugins/factory/scripts/factory.py; sed -n 15640,15730p $F; sed -n 13040,13130p $F
Exit: 0
Output:
                     "unattributed": unattributed, "unknown_change": unknown})  # fmt: skip


    @command(
        "escapes",
        "escaped bugs and the diffs that let them in",
        arg("--limit", type=int, default=10),
    )
    def cli_escapes(root: Path, args) -> int:
        return cmd_escapes(root, args.limit)


    def _reports(root: Path) -> Path:
        """`.sdlc/reports/`, made with the `.gitignore` that keeps everything in it out of git."""
        reports = root / run_records.REPORTS
        reports.mkdir(parents=True, exist_ok=True)
        ignore = reports / ".gitignore"
        if not ignore.is_file():
            ignore.write_text("*\n", encoding="utf-8", newline="\n")
        return reports

### Call 13

Command:
    grep -n "def cmd_tune" -A45 scripts/sdlc.py; grep -n "def _records_at" -A40 scripts/retro.py
Exit: 0
Output:
    1424-    return round(part / n, 2) if n else None
    1425-
    1426-
    1427-def _cost_why(c: dict, waste: bool = False) -> str:
    1428-    """Why a change's cost (174 R8), or with `waste` its waste (R9), isn't measured: no rows (by
    1429-    hand, or a factory run that recorded none), rows from before purposes, or rows with no
    1430-    dollars, which are never read as $0."""
    1431-    if c["rec"].get("source") == "issue":
    1432-        return "dropped through a pull request: unrecorded"
    1433-    if not c["rows"]:
    1434-        factory = (c["rec"].get("metrics") or {}).get("mode") == "factory"
    1435-        return "no agent runs recorded" if factory else "built by hand"
    1436-    if waste and c["untagged"]:
    1437-        return "runs recorded before purposes"
    1438-    return "no cost reported"
    1439-
    1440-
    1441-def _sums(rows: list[dict]) -> dict:
    1442-    """Rows' dollars (a row with none adds nothing), minutes and count."""
    1443-    return {

### Call 14

Command:
    grep -n "tune" scripts/sdlc.py | head -30; grep -n "^def tune\|^def _tune\|^TUNE\|^def _row\|^def _figure" scripts/retro.py
Exit: 0
Output:
    145:    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "tune",
    1136:# None. Opened only by `retro.py`'s `retro()`, `retro_report()`, `retro_insights()` and `tune()`.
    12164:    "tune",
    12168:def cli_tune(root: Path, home: Path, args) -> int:
    12169:    return retro.cmd_tune(root)
    15467:    "tune", "groom",
    2135:def _figure(values: list) -> dict:
    4396:def _row_note(value, block: dict | None) -> str:
    7864:def _tune_notes(home: Path, cfg: dict) -> dict[str, str]:
    7888:def _tune_row(figure: str, value: object, n: int | None, of: str, why: str) -> dict:
    7896:def _tune_window(home: Path, trunk: str | None) -> list[dict]:
    7929:def _tune_figures(
    8098:def tune(home: Path, cfg: dict) -> dict:

### Call 15

Command:
    sed -n 7780,8200p scripts/retro.py; sed -n 2125,2160p scripts/retro.py
Exit: 0
Output:
        """How the window's landings were gated (484 R12), from history alone: `kinds`, each of
        `metrics.LANDED_GATES` and `unknown` (a `Sdlc-Landed` without `gate=`, every landing from
        before) over `landings`, the changes a factory landing made, a run's alone; `alone`, the landed
        changes in a train of one (`TRAIN: 1 of 1`) of those with a train line, a train whose mate was
        ejected not among them; `seconds`, the median seconds of the landing gate attempts that ran,
        `check`'s and `land_rest`'s apart, a bisect's in neither (564 R10); `saved_s`, an estimate:
        `reused` times `check`'s median, plus `rest` times `check`'s less `land_rest`'s, null when a
        median it needs is unknown; and
        `ready_wait`'s median for the changes that landed alone and in trains of two or more, from
        `Sdlc-Lead`. `check`'s and `land_rest`'s medians are of attempts run here alone; `seconds`'
        `land_remote` is the full landing attempts a `land_remote` decided (`Remote:`, 572 R9)."""
        # A factory run's landings alone: a change built by hand counts nowhere here.
        landings = [c for c in landings if c["counts"] is not None]
        kinds = dict.fromkeys((*sdlc.metrics.LANDED_GATES, "unknown"), 0)
        for c in landings:
            kind = (c["rec"].get("landed") or {}).get("gate")
            kinds[kind if kind in kinds and kind != "unknown" else "unknown"] += 1
        landed = [c for c in window if c["counts"] is not None and c["counts"]["landed"]]
        sized = [c for c in landed if c["counts"].get("train_size") is not None]
        ran = [g for c in landed for g in c["counts"]["gates"]

### Call 16

Command:
    grep -n "^def run_counts\|^def pipeline_counts\|^def spend_rows\|^def autonomy_counts\|^def machine_waits\|^def use_by_step\|^def _median\|^def median\|^def p85\|^def _p85\|^def percentile" scripts/run_records.py
Exit: 0
Output:
    2397:def run_counts(show, listing) -> dict | None:
    2457:def autonomy_counts(show, listing) -> dict | None:
    2754:def pipeline_counts(show, listing) -> dict | None:
    2963:def spend_rows(show, dropped: bool = False) -> dict:
    3883:def machine_waits(text: str) -> list[dict]:
    3941:def use_by_step(rows: list[dict]) -> dict[str, dict]:

### Call 17

Command:
    sed -n 2397,2560p scripts/run_records.py
Exit: 0
Output:
        mends = {"build": 0, "landing": 0}
        said = {}
        for line in (show(MEND_CAUSES.as_posix()) or "").splitlines():
            head, _, names = line.rpartition(" ")
            said[head] = names.split(",")
        causes: dict[str, int] = {}
        roles: dict[str, int] = {}
        # Each never-run mend's `MENDED` line, and its role (490).
        never: dict[str, str] = {}
        for line in (show(MENDED.as_posix()) or "").splitlines():
            if re.fullmatch(r"\S+ \d+", line):
                mends["build"] += 1
            elif re.fullmatch(r"\S+ land-\d+", line):
                mends["landing"] += 1
            else:
                continue
            role = line.split(" ", 1)[0]
            role = RENAMED.get(role, role)
            roles[role] = roles.get(role, 0) + 1
            named = said.get(line)

### Call 18

Command:
    sed -n 2560,2600p scripts/run_records.py; sed -n 2754,3060p scripts/run_records.py
Exit: 0
Output:
        `build`, `review` or `arbitrate` row is shared by round R−1's senders, each weighing the same,
        sent R−1. A row with no task or round, a `rework` row with no KEPT line, a follower with no
        sender, and any other task are `unattributed`. Shares are exact: whole micro-dollars and
        ten-thousandths of a minute, leftovers by largest remainder (`_apportion()`), so a row's shares
        sum to its dollars and minutes; a row with no dollars shares none, but its minutes."""
        kept: dict[int, Counter] = {}

        def own(row: dict) -> tuple[dict[str, Fraction], str | None]:
            if row["task"] in SENDERS:
                return {SENDERS[row["task"]]: Fraction(1)}, None
            rnd = row["round"]
            if rnd not in kept:
                text = show(f"reviews/round-{rnd}/{VERIFIED}") or ""
                roles = (m.group(1) for m in map(KEPT_RE.match, text.splitlines()) if m)
                kept[rnd] = Counter(r if r in REVIEWERS else "other" for r in roles)
            lines = kept[rnd]
            if not lines:
                return {"unattributed": Fraction(1)}, NO_ARBITER
            total = sum(lines.values())
            return {role: Fraction(n, total) for role, n in lines.items()}, None

### Call 19

Command:
    sed -n 3860,3990p scripts/run_records.py; grep -n "^COSTS\|^MACHINE_WAITS\|^MACHINE_USE\|machine-waits.jsonl\|machine-use.jsonl" scripts/run_records.py | head
Exit: 0
Stages: 0 0
Output:
            if row["memory"]:
                out["memory"].append((cut, row["until"]))
        return out


    # Autopilot's run lock (216 R1), in the git common dir, held by `autopilot --run` for its whole
    # life on an open descriptor, as `train --run` holds its own; its children are told by
    # `AUTOPILOT_RUN_ENV`, which names the lock file. `--by autopilot` is accepted only while that env
    # names this repo's lock and another process holds it (`autopilot_running()`, R2), so no skill, no
    # person and no other loop can record a call as autopilot's.
    AUTOPILOT_RUN_LOCK = "sdlc-factory-autopilot-run.lock"
    # The run's state, beside `TRAIN_STATE` in the git common dir, never in a tree: the bounds as
    # approved, the base branch's `[autopilot]` fixed at `--begin`, and every change and call.
    AUTOPILOT_STATE = "sdlc-factory-autopilot.json"
    # Where the eval and the review write, uncommitted: a folder that ignores itself, so a run never
    # dirties a checkout and needs nothing of setup.
    REPORTS = Path(".sdlc") / "reports"
    342:COSTS = Path("runs") / "costs.jsonl"
    3690:MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"
    3691:MACHINE_USE = Path("runs") / "machine-use.jsonl"

### Call 20

Command:
    cat .sdlc/work/616-factory-tunes-its-settings/runs/costs.jsonl; head -3 .sdlc/work/616-factory-tunes-its-settings/runs/machine-use.jsonl .sdlc/work/616-factory-tunes-its-settings/runs/machine-waits.jsonl; grep -rn "def test.*spend_rows\|spend_rows(" tests/*.py | head; grep -n "def record_cost" -A40 plugins/factory/scripts/factory.py | grep -n "effort"
Exit: 0
Stages: 0 0
Output:
    {"session": "a6f5154d-4a35-4b38-9a69-fe8a0e3eec69", "role": "spec-writer", "model": "opus", "effort": "high", "model_from": "config", "cost_usd": 3.984472400000001, "duration_ms": 475625, "turns": 61, "in": 94, "out": 51711, "cache_create":
    ==> .sdlc/work/616-factory-tunes-its-settings/runs/machine-use.jsonl <==
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-27T03:17:22Z", "until": "2026-12-27T03:17:22Z", "wall": 0.073, "cpu": 0.065, "peak_kb": 9168}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-27T03:17:32Z", "until": "2026-12-27T03:17:32Z", "wall": 0.064, "cpu": 0.05, "peak_kb": 8688}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-27T03:17:38Z", "until": "2026-12-27T03:17:38Z", "wall": 0.05, "cpu": 0.04, "peak_kb": 13856}

    ==> .sdlc/work/616-factory-tunes-its-settings/runs/machine-waits.jsonl <==
    {"step": "command", "kind": "agent", "since": "2026-12-27T03:17:17Z", "until": "2026-12-27T03:17:22Z", "pool": 5.0, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-27T03:17:27Z", "until": "2026-12-27T03:17:32Z", "pool": 5.1, "memory": 0.0, "took": true}
    tests/test_retro.py:5354:    spent = fr.spend_rows(_run({"runs/costs.jsonl": RESUMED})[0])
    tests/test_retro.py:5365:    assert [r["usd"] for r in fr.spend_rows(_run({"runs/costs.jsonl": fell})[0])["rows"]] == [
    tests/test_retro.py:5368:    assert fr.spend_rows(_run({})[0]) == {"rows": [], "unknown": 0, "untagged": 0}
    tests/test_retro.py:5389:    spent = fr.spend_rows(_run(files)[0])
    tests/test_retro.py:5398:    gone = fr.spend_rows(_run(files)[0], dropped=True)
    tests/test_retro.py:5412:    return fr.rework_causes(show, fr.spend_rows(show, dropped=dropped)["rows"])
    4:10657-    *, effort: str | None = None, model_from: str = "config",
    7:10660-    model, the `effort` it passed (None when it passed no flag, `effort_args()`) and whose choice
    15:10668-    passed = effort if effort_args(effort) else None
    16:10669-    row = {"session": session, "role": role, "model": model, "effort": passed,

### Call 21

Command:
    ls tests | sed -n 120,200p; sed -n 5340,5400p tests/test_retro.py; grep -n "^fr\b\|^fr =\|def _run(" tests/test_retro.py
Exit: 0
Output:
                 ended="2026-11-01T10:00:00Z"),
            _row("l2", 0.6, "land", role="code", task="land-review", land=2,
                 ended="2026-11-02T10:00:00Z"),
            _row("old", 0.1, None),
        ]) + "\n"  # fmt: skip
        ejected = json.dumps({"at": "2026-11-01T10:00:00Z", "land": 1, "cause": "gate"}) + "\n"
        files = {"runs/costs.jsonl": costs, "runs/ejections.jsonl": ejected}
        spent = fr.spend_rows(_run(files)[0])
        parts = [r["part"] for r in spent["rows"]]
        assert parts == ["build", "gate-fix", "rerun", "ejected", "land", "untagged"], parts
        assert set(parts) <= set(fr.PARTS) and spent["untagged"] == 1
        by_part = Counter()
        for r in spent["rows"]:
            by_part[r["part"]] += r["usd"]
        assert round(sum(by_part.values()), 4) == 2.85
        assert "untagged" not in fr.WASTE and {"ejected", "dropped"} <= set(fr.WASTE)
        gone = fr.spend_rows(_run(files)[0], dropped=True)
        assert [r["part"] for r in gone["rows"]] == ["dropped"] * 5 + ["untagged"]

    4148:def _run(files: dict[str, str]):

### Call 22

Command:
    sed -n 1,140p tests/test_tune.py; wc -l tests/test_tune.py tests/factory_helpers.py
Exit: 0
Output:
        assert noted('[review]\nsensitive = ["src/"]\n', factory=True) == {}


    # ---------------------------------------------------------------- the figures (R2 to R7)

    READY = history.READY
    STEP = "STEP: approve\nROUND: 1\nLIMIT: 3\nREVIEWERS: code\nSINCE: 2026-10-01T10:00:00Z\n"
    LEAD = (
        "Sdlc-Lead: lead=100 queued=5 agents=40 idle=20 idle_decide=10 idle_asked=0 idle_gate=5 "
        "idle_slot=0 idle_rest=5 ready_wait=30 wait_checks=5 wait_asked=5 wait_train=10 wait_slot=0 "
        "wait_rest=10 landing=5 source=runs"
    )


    def _numbers(mode: str, stops: int) -> tuple[str, ...]:
        """The trailers close writes for a measured change: its stops, prompts, extra stops and rework
        within it."""
         604 tests/test_tune.py
         496 tests/factory_helpers.py
        1100 total

### Call 23

Command:
    grep -n "^def _repo\|^def _close\|^def _config\|^def _factory\|^def _git\|^def _record\|^READY\|^def _gate_file\|^def _use_row\|^def _wait_row\|^def _land_step" -A22 tests/test_retro.py | head -230
Exit: 0
Stages: 0 0
Output:
    6743-    folder = f".sdlc/work/{name}"
    6744-    lines = [json.dumps(r) for r in rows] + (["not a row"] if garbled else [])
    6745-    texts = {f"{folder}/decision.md": "DECISION: READY\n"}
    6746-    if lines:
    6747-        texts[f"{folder}/runs/ejections.jsonl"] = "\n".join(lines) + "\n"
    6748-    for k in range(1, asks + 1):
    6749-        texts[f"{folder}/build/land-{k}.ask.md"] = "Name the drafts by date.\n"
    6750-    return texts
    6751-
    6752-
    6753-def test_overrides_are_read_from_each_factory_changes_commit(tmp_path: Path) -> None:
    6754-    """180 R6: ejections by cause, stops by train (a row with no train once per change), and the
    6755-    fixes asked at landing, over the factory changes, a dropped one's tip included; a line that
    6756-    doesn't parse is passed over, and a change built by hand isn't in `n`."""
    6757-    root = _repo(tmp_path)
    6758-    t1, t2 = "2026-10-02T09:00:00Z", "2026-10-02T11:00:00Z"
    6759-    row = lambda cause, train=None: {"at": t2, "land": 1, "cause": cause,  # noqa: E731
    6760-                                     **({"train": train} if train else {})}  # fmt: skip
    6761-    landed = {
    6762-        "001-reopen-drafts": ([row("gate", t1), row("stop", t2)], 2),

### Call 24

Command:
    sed -n 108,172p tests/test_retro.py; sed -n 1,80p tests/factory_helpers.py
Exit: 0
Output:
    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
        )
        return out.stdout.strip()


    def slug_holding(monkeypatch, *words: str) -> Path:
        """Run the factory as if from a worktree whose slug holds `words` (443): a builder's prompt
        names `factory.FACTORY_SCRIPT` by its path (`check_line()`), so a test asserting one of the
        words absent from a prompt passes here only if it reads the prompt `unpathed()`. The path."""
        slug = "-".join(sdlc.slugify(w) for w in words)
        script = Path("/clone/.claude/worktrees", f"999-{slug}", "plugins/factory/scripts/factory.py")
        monkeypatch.setattr(factory, "FACTORY_SCRIPT", script)
        return script


    def unpathed(prompt: str) -> str:
        """`prompt` with the factory script's path, as `check_line()` quotes it, made `<factory.py>`:
        the prompt's own words, none from the worktree's name (443)."""

### Call 25

Command:
    F=plugins/factory/scripts/factory.py; sed -n 12200,12260p $F; sed -n 13253,13270p $F; grep -n "AGENT_SESSION_ENV" $F | head -20; grep -n "def _refused\|def refuse\b\|^def _refusal" $F
Exit: 0
Output:
    7075:    `AGENT_SESSION_ENV`, which an agent's own commands get back (`session_marker()`, 378 R4); with
    7089:        AGENT_SESSION_ENV, EFFORT_ENV,
    8324:    Refused, writing nothing, inside an agent's session (`AGENT_SESSION_ENV`, R4), at any stage
    8329:    if os.environ.get(AGENT_SESSION_ENV):
    8330:        why = f"tell is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
    8539:    if os.environ.get(AGENT_SESSION_ENV):
    8540:        return f"{what} is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
    8611:    (`AGENT_SESSION_ENV`), with no words, a name that is no id, a rank that is none (485 R3) or a
    8702:    (`AGENT_SESSION_ENV`) nothing. Else a line naming `orienting.md` by its path in the running
    8708:    if os.environ.get(AGENT_SESSION_ENV):
    9583:    told[AGENT_SESSION_ENV] = "1"
    14683:    if os.environ.get(AGENT_SESSION_ENV):
    14685:            f"a spike is the person's, in a session of their own: {AGENT_SESSION_ENV} is set"
    15063:    elif mode and os.environ.get(AGENT_SESSION_ENV):
    15064:        refusal = f"a spike is the person's, in a session of their own: {AGENT_SESSION_ENV} is set"
    8682:    def refuse(rows: list[dict]) -> str | None:
    8744:    def refuse(rows: list[dict]) -> str | None:
    10584:def _refused_for_room(call: dict) -> bool:
    10611:def _refused_outside(call: dict) -> bool:
    12295:    def refuse(why: str) -> int:

### Call 26

Command:
    F=plugins/factory/scripts/factory.py; sed -n 8530,8545p $F; sed -n 6927,6945p $F; grep -n "def cmd_setup_commit" -A60 scripts/sdlc.py | head -90
Exit: 0
Stages: 0 0
Output:
    16053-            refusals.append(why)
    16054-        else:
    16055-            named.append(given.replace("\\", "/"))
    16056-    named = list(dict.fromkeys([*named, MANIFEST]))
    16057-    status = dict((p, xy) for xy, p in _status_entries(home))
    16058-    staged = [p for p in named if p in status and status[p][0] not in " ?"]
    16059-    if staged:
    16060-        refusals.append("staged changes setup didn't make: " + ", ".join(staged))
    16061-    first = _git(home, "cat-file", "-e", f"HEAD:{HOST_DIR}/config.toml") is None
    16062-    report["subject"] = SETUP_SUBJECTS[0] if first else SETUP_SUBJECTS[1] + str(plugin_version())
    16063-    report["commit"] = [p for p in named if p in status]
    16064-    report["unchanged"] = [p for p in named if p not in status]
    16065-    if check_only:
    16066-        for p in report["commit"]:
    16067-            if status[p] == "??":
    16068-                report["dirty"][p] = (home / p).read_text(encoding="utf-8", errors="replace")
    16069-            else:
    16070-                report["dirty"][p] = _git(home, "diff", "HEAD", "--", p) or ""
    16071-    elif not report["commit"]:
    16072-        refusals.append("nothing to commit: no path named differs from HEAD")

### Call 27

Command:
    grep -n '"setup-commit"' -B2 -A14 scripts/sdlc.py | head -40; ls skills/setup; sed -n 1,200p skills/setup/tune.md
Exit: 0
Output:
    <The figure and its n, the code to write, and the exact config lines that land with it, in
    backticks. No line but Theme: starts with # or with a word and a colon.>
    Theme: <a word the register already uses>
    Raised <today's date>.
    ```

    Then go to Step 4 in `SKILL.md`.

    ## After the yes

    Seeds first, while nothing else is uncommitted, since `inbox-commit` refuses beside a config edit:
    append them to the register, commit them, and only then edit the config, in Step 5.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit
    ```

    If it refuses, say what it printed and that the seeds are in the register, uncommitted, then go on
    with the config edits, which stand alone. With no config edit, stop there: Step 5 has nothing to do.

### Call 28

Command:
    cat plugins/factory/skills/eval/SKILL.md; ls plugins/factory/skills/*/
Exit: 0
Output:
    SKILL.md

    plugins/factory/skills/eval/:
    SKILL.md

    plugins/factory/skills/instruct/:
    SKILL.md

    plugins/factory/skills/land/:
    cases.md
    pr.md
    resume.md
    SKILL.md
    steps.md

    plugins/factory/skills/review/:
    SKILL.md

    plugins/factory/skills/spike/:
    SKILL.md

### Call 29

Command:
    grep -n "GATED\|READS_CONFIG\|PREVIEW_NAMES\|def test_skills_were_found" -A12 tests/test_skills.py | head -150
Exit: 0
Stages: 0 0
Output:
    550:@pytest.mark.parametrize("name", sorted(READS_CONFIG))
    551-def test_skills_read_host_specifics_from_config(name: str) -> None:
    552-    text = BY_ID[name].read_text(encoding="utf-8")
    553-    script = SCRIPTS[name.split(":")[0]]
    554-    assert f"{script} config" in text, f"{name}: run `{script} config` in Step 0"
    555-    # A key read only in a step a side file holds is read all the same.
    556-    text = _skill_text(BY_ID[name])
    557:    for key in READS_CONFIG[name]:
    558-        short = key.split(".", 1)[1]
    559-        assert key in text or f"`{short}`" in text, f"{name}: never reads {key}"
    560-
    561-
    562-# Each skill that reads the process or review doc reads the plugin's guide with it: a host's doc
    563-# holds only its answers, so a reader of the host's doc alone misses the process itself.
    564-READS_GUIDE = {
    565-    "sdlc:intent": ["docs.process.guide"],
    566-    "sdlc:spec": ["docs.process.guide", "docs.review.guide"],
    567-    "sdlc:ship": ["docs.process.guide", "docs.review.guide"],
    568-    "sdlc:retro": ["docs.process.guide"],
    569-    "sdlc:bug": ["docs.process.guide"],

### Call 30

Command:
    sed -n 100,122p tests/test_skills.py; sed -n 195,240p tests/test_skills.py; sed -n 274,300p tests/test_skills.py; sed -n 314,326p tests/test_skills.py; sed -n 339,368p tests/test_skills.py; sed -n 388,475p tests/test_skills.py
Exit: 0
Output:
        order = re.search(r"\*\*What the argument is\*\*.*?\n\n", post.content, re.S)
        assert order, "sdlc:bug: no argument order"
        flat = " ".join(order.group(0).split())
        assert f"`{RETAG_FLAG}`" in flat
        assert flat.index(f"`{RETAG_FLAG}`") < flat.index("an entry's id alone")
        bullet = re.search(r"(?m)^- \*\*`--retag[^\n]*(?:\n  [^\n]*)*", post.content)
        assert bullet, "sdlc:bug: Step 2 has no `--retag` bullet"
        words = " ".join(bullet.group(0).split())
        assert "asks no other question" in words
        for part in ("`idea`", "`bug`", "`Severity:`", "`severities`", "`[nit]`"):
            assert part in words, f"--retag names no {part}"
        assert RETAG_QUESTION in " ".join(_wait_section("sdlc:bug").split())
        idea = frontmatter.load(BY_ID["sdlc:idea"])
        assert "--retag" not in idea["argument-hint"] + idea["description"] + idea.content


    def test_retros_rating_has_no_preview() -> None:
        """210 R10: retro asks two questions in one call; only the approval's yes previews a draft."""
        flat = " ".join(_wait_section("sdlc:retro").split())
        assert "The rating has no preview" in flat

### Call 31

Command:
    grep -n "WAIT" -A40 skills/setup/SKILL.md | head -70; cat skills/setup/pull-request.md
Exit: 0
Output:
    ```

    Never pass an `approves` from an earlier question, or one nobody answered.

    - Exit 0 with `state` `proposed`: the pull request is open and waiting, and the files here are as the
      base branch has them again. `refs/sdlc/proposed/` keeps the commit.
    - Exit 0 with `state` `merged`: it is in the base branch here, and nothing was committed.
    - Exit 1: a step refused, with `done` saying what was. A rerun goes on from there, and opens no
      second pull request.

    ## Step 6

    For a refresh that waits, give `pr.url`, its approvals and checks, and `then` as printed, in place of
    the commit's `sha`. With `auto_merge` `false`, give `why`, and that a person merges it on GitHub with
    *Rebase and merge*, never squash or a merge commit. Say that the files come back here when it has
    merged and `/sdlc:setup` has run again, and that `drift` and `readiness` read as before until then.
    With `left`, name the files edited since, left as they are.

    For one just finished, say the base branch here holds it. With `uncounted`, say what the next
    retrospective will read it as. With `branch_left` or `proposal_left`, say what is still there and why.

### Call 32

Command:
    grep -n "^def _row" -A16 tests/test_retro.py; grep -n "^RESUMED" -A3 tests/test_retro.py
Exit: 0
Output:
    5324-    """One `costs.jsonl` row as `factory.py agent` writes it: `cost` the session's running total."""
    5325-    row = {
    5326-        "session": session,
    5327-        "role": kw.pop("role", "builder"),
    5328-        "model": kw.pop("model", "opus"),
    5329-        "duration_ms": kw.pop("ms", 60000),
    5330-        **({"purpose": purpose} if purpose else {}),
    5331-        **kw,
    5332-    }
    5333-    return json.dumps(row if cost is None else {**row, "cost_usd": cost})  # fmt: skip
    5334-
    5335-
    5336-RESUMED = "\n".join([
    5337-    _row("b", 0.5, task="build", round=1),
    5338-    _row("b", 0.75, "rework", task="rework", round=1),
    5339-    _row("b", None, "mend", task="mend", round=2),
    5336:RESUMED = "\n".join([
    5337-    _row("b", 0.5, task="build", round=1),
    5338-    _row("b", 0.75, "rework", task="rework", round=1),
    5339-    _row("b", None, "mend", task="mend", round=2),

### Call 33

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_spend_rows_carry_their_effort 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_retro.py:5382: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_spend_rows_carry_their_effort - KeyError: 'e...
    1 failed in 3.56s

### Call 34

Command:
    python3 - <<'EOF'
    p='scripts/run_records.py'
    s=open(p).read()
    old='''        task, rnd = row.get("task"), row.get("round")
            rows.append({
                "usd": usd, "minutes": round(minutes, 4), "role": str(row.get("role") or "unknown"),
                "model": str(row.get("model") or "unknown"), "session": session, "part": part,
                "task": task if isinstance(task, str) else None,'''
    new='''        task, rnd, effort = row.get("task"), row.get("round"), row.get("effort")
            rows.append({
                "usd": usd, "minutes": round(minutes, 4), "role": str(row.get("role") or "unknown"),
                "model": str(row.get("model") or "unknown"), "session": session, "part": part,
                "effort": effort if isinstance(effort, str) else None,
                "task": task if isinstance(task, str) else None,'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old2='''    `{"rows": [...], "unknown": n, "untagged": n}`, each row its `usd`, `minutes`, `role`,
        `model`, `session` and `part` (one of `PARTS`).'''
    new2='''    `{"rows": [...], "unknown": n, "untagged": n}`, each row its `usd`, `minutes`, `role`,
        `model`, `session`, `part` (one of `PARTS`) and `effort` (the row's, None without one, 616).'''
    assert s.count(old2)==1
    s=s.replace(old2,new2)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "spend_rows or row_dollars or one_part" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed, 449 deselected in 0.25s

### Call 35

Command:
    grep -rn "spend_rows" scripts plugins tests --include=*.py | grep -v "^scripts/run_records.py:29" | head -20
Exit: 0
Output:
    scripts/run_records.py:344:# ejection or stop: `factory.py`'s, read by `spend_rows()`.
    scripts/run_records.py:358:# The parts a row's spend lands in (`spend_rows()`), core's own: each purpose, what became of the
    scripts/run_records.py:3032:    """What sent each of `spend_rows()`'s `rows` back, parallel to them: None for a row whose part
    scripts/retro.py:1524:    dropped change's tip, through `run_records.spend_rows()` alone: dollars and agent-minutes
    scripts/retro.py:1538:        spent = fr.spend_rows(show, dropped=gone)
    tests/test_retro.py:5354:    spent = fr.spend_rows(_run({"runs/costs.jsonl": RESUMED})[0])
    tests/test_retro.py:5365:    assert [r["usd"] for r in fr.spend_rows(_run({"runs/costs.jsonl": fell})[0])["rows"]] == [
    tests/test_retro.py:5368:    assert fr.spend_rows(_run({})[0]) == {"rows": [], "unknown": 0, "untagged": 0}
    tests/test_retro.py:5372:def test_spend_rows_carry_their_effort() -> None:
    tests/test_retro.py:5381:    rows = sdlc.run_records.spend_rows(_run({"runs/costs.jsonl": costs})[0])["rows"]
    tests/test_retro.py:5403:    spent = fr.spend_rows(_run(files)[0])
    tests/test_retro.py:5412:    gone = fr.spend_rows(_run(files)[0], dropped=True)
    tests/test_retro.py:5426:    return fr.rework_causes(show, fr.spend_rows(show, dropped=dropped)["rows"])
    tests/test_modules.py:2093:    "_terms", "placeholders", "timed_rows", "land_sinces", "autonomy_counts", "spend_rows",

### Call 36

Command:
    grep -n "^RENAMED\|^REVIEWERS\|^DECISION_FILE\|^VERIFIED\b\|^VERIFIED =" -A3 scripts/run_records.py; grep -n "^def _effort\b" -A25 plugins/factory/scripts/factory.py; grep -n "def _machine\b" -A30 plugins/factory/scripts/machine_pool.py | head -40; grep -n "^def _git\b" -A20 plugins/factory/scripts/factory.py
Exit: 0
Output:
    847-    """stdout of a git command run in `root`, or None if git is absent or the command fails."""
    848-    code, out = _git_call(root, args, "text")
    849-    return out.strip() if code == 0 else None
    850-
    851-
    852-def _git_z(root: Path, *args: str) -> list[str] | None:
    853-    """The `\\0`-separated fields a git listing run with `-z` prints in `root`, read as git printed
    854-    them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
    855-    is absent or the command fails."""
    856-    code, out = _git_call(root, args, "z")
    857-    return [f for f in out.split("\0") if f] if code == 0 else None
    858-
    859-
    860-def _utf8_streams() -> None:
    861-    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
    862-    `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
    863-    for stream in (sys.stdout, sys.stderr):
    864-        with suppress(AttributeError, ValueError, OSError):
    865-            stream.reconfigure(encoding="utf-8")
    866-

### Call 37

Command:
    grep -n "^def _autopilot_calls" -A30 scripts/run_records.py | head -40; grep -n "^def light_reviewers\|^def _base_panel" -A25 plugins/factory/scripts/factory.py | head -70; grep -n "^def \(_\)\?\(median\|p85\|percentile\|quantile\|_spread\|spread\)" scripts/run_records.py plugins/factory/scripts/*.py
Exit: 0
Output:
    1504-    light = cfg["light"]
    1505-    if light.get("chosen"):
    1506-        return list(light["reviewers"])
    1507-    extra = {"behaviour"} | ({"test"} if tier == 2 else set())
    1508-    wanted = {*light["reviewers"], *(extra & set(cfg["reviewers"]))}
    1509-    return [r for r in run_records.REVIEWERS if r in wanted]
    1510-
    1511-
    1512-def skippable_reviewers(cfg: dict, tier: int | None) -> list[str]:
    1513-    """The light panel's reviewers a run's builder may leave out (569): `light_reviewers()` less
    1514-    its floor, `[light] reviewers` as `cfg` resolves it, so none once a host set the list, and
    1515-    never a reviewer that joins by its own rule (`JOINING`), which neither list holds."""
    1516-    floor = set(cfg["light"]["reviewers"])
    1517-    return [r for r in light_reviewers(cfg, tier) if r not in floor]
    1518-
    1519-
    1520-def light_fields(cfg: dict, tier: int | None) -> dict:
    1521-    """`start`'s `light` for a change at `tier`: `[light]` as `cfg` resolves it, its `reviewers`
    1522-    as `depth()` will expect them and the `skippable` ones (569 R13), which the run's digest
    1523-    hashes with the rest of `RUN_KEYS`."""

### Call 38

Command:
    grep -n "def _median\|def _p85\|def _spread\|def _percentile" -A12 scripts/retro.py | head -50; grep -n "^def _memo_commands\|^def memo_call" -A12 plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
    687-
    688-    @functools.wraps(fn)
    689-    def call(*args, **kwargs):
    690-        with globals()["git_memo"]():
    691-            return fn(*args, **kwargs)
    692-
    --
    697:def _memo_commands(mod) -> None:
    698-    """Every `cmd_*` of a module loaded by path wrapped with `memo_call` in place, as it is bound:
    699-    it can't name `factory` while it is defined. Its own calls by bare name reach the wrapped one,
    700-    and nest into the same memo."""
    701-    for name, fn in list(vars(mod).items()):
    702-        if name.startswith("cmd_") and callable(fn) and not getattr(fn, "_memo_call", False):
    703-            setattr(mod, name, memo_call(fn))
    704-
    705-
    706-_memo_commands(evidence)  # loaded before `memo_call` was defined
    707-
    708-
    709-@contextmanager

### Call 39

Command:
    grep -n "FACTORY_BOUND\|def test_no_name_is_defined_twice_across_the_split\|def test_the_docs_point_to_the_new_modules" -A25 tests/test_modules.py | head -150
Exit: 0
Stages: 0 0
Output:
    957-        both = (_defined(_tree(module)) & elsewhere) - {"factory"}
    958-        assert not both, f"{module.name} defines these again: {sorted(both)}"
    959-
    960-
    961-# 500 R8: the calls that start git, by the function's own name under any owner, and the commands
    962-# that would commit a change.
    963-GIT_STARTERS = {"_git_run", "_git"}
    964-SUBPROCESS_STARTERS = {"run", "Popen", "check_output", "check_call", "call"}
    965-COMMITTING_CALLS = {"_land_commit", "_amend_patch"}
    966-
    967-
    968-def _argv(call: ast.Call) -> list[ast.expr]:
    969-    """A call's positional arguments, a list or tuple literal among them read as its items."""
    970-    out: list[ast.expr] = []
    971-    for arg in call.args:
    972-        value = arg.value if isinstance(arg, ast.Starred) else arg
    973-        out.extend(value.elts if isinstance(value, ast.List | ast.Tuple) else [value])
    974-    return out
    975-
    976-

### Call 40

Command:
    sed -n 1,60p tests/test_modules.py; sed -n 380,449p tests/test_modules.py; sed -n 536,555p tests/test_modules.py; grep -n "Mechanism\|HOLDING_PY\|holding" tests/test_modules.py | head -40
Exit: 0
Stages: 0 0
Output:
    1253:        assert "holding.py" in text, f"{path.name} doesn't name holding.py"
    1255:        assert not named, f"{path.name} names {named}: leave them to holding.py's docstring"
    1324:    `## Mechanism` names each one too, with its docstring as its rules, so a new module is on the
    1328:    mechanism = readme.split("\n## Mechanism\n", 1)[1].split("\n## ", 1)[0]
    1334:        assert path.name in mechanism, f"the README's Mechanism doesn't name {path.name}"
    1433:    assert factory.holding.factory.__dict__ is vars(factory)
    1470:        pytest.param(HOLDING_PY, "factory", id="holding"),
    1517:        HOLDING_PY,
    1553:    FACTORY_PY, LANDING_PY, AUTOPILOT_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
    1804:# literal holding a `GIT_*` key, as written, so a value dropped, changed or spread over
    2341:    FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
    2361:    ("holding.py", "release_state"): "holding's is whether an approving hold starts its run now; "
    2481:    bound = {LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
    2553:    """R7's checker: each string literal in `source`, outside a docstring and holding no
    2706:    """497 R5: a ledger holding a clarified direction, a clarified finding answer and a blocking
    3041:    factory README's `## Mechanism`, autopilot's state, its run lock and the run's report folder
    3044:    mechanism = readme.split("\n## Mechanism\n", 1)[1].split("\n## ", 1)[0]
    3045:    assert f"\n{CORES_READS_HEADING}\n" in mechanism, "the section isn't under ## Mechanism"
    3090:    """455 R8: core's `held_since()` reads `runs/held.md`'s `SINCE:` as `holding.held_record()`
    3097:    theirs = factory.holding.held_record(tmp_path)

### Call 41

Command:
    sed -n 600,640p tests/test_modules.py; sed -n 1310,1345p tests/test_modules.py; sed -n 1420,1560p tests/test_modules.py; sed -n 2330,2370p tests/test_modules.py; sed -n 2470,2500p tests/test_modules.py
Exit: 0
Output:
        bound = {LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
                 TRAIN_PY, PATCH_PY, MACHINE_PY}  # fmt: skip
        scripts = [
            *sorted((ROOT / "scripts").glob("*.py")),
            *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
            *FACTORY_SIDE,
        ]
        missing = {}
        for path in scripts:
            reads = _reads_through(path.read_text(encoding="utf-8"))
            gone = reads["run_records"] - ours
            if path in bound:
                gone |= {f"factory.{name}" for name in reads["factory"] - factory_names}
            if gone:
                missing[path.name] = sorted(gone)
        assert not missing, f"read through a binding but defined nowhere: {missing}"


    def test_the_board_and_close_read_records_through_sdlc() -> None:
        """163 R2: the board and close reach the module as `sdlc.run_records`, never loading or

### Call 42

Command:
    sed -n 640,816p tests/test_modules.py
Exit: 0
Output:
                if said in ("INBOX", "register_path"):
                    found.add(getattr(top, "name", None) or ast.unparse(top.targets[0]))
        return found


    def test_only_the_backend_opens_the_register_s_file() -> None:
        """553 R12: `register_file.py` alone reads or writes the current register's file; everything
        else in `scripts/` that names it is listed with its reason."""
        found = {
            (path.name, name)
            for path in sorted((ROOT / "scripts").rglob("*.py"))
            if path != REGISTER_FILE_PY
            for name in _names_the_register(path.read_text(encoding="utf-8"))
        }
        assert not found - set(NAMES_THE_REGISTER), (
            f"read and write the register through `register_of()`: {found - set(NAMES_THE_REGISTER)}"
        )
        assert not set(NAMES_THE_REGISTER) - found, "listed and no longer naming it"
        planted = 'def peek(root):\n    return (root / ".sdlc/work/inbox.md").read_text()\n'
        assert _names_the_register(planted) == {"peek"}, "the control"

### Call 43

Command:
    grep -n "PAIRS\b" -B3 -A40 tests/test_modules.py | sed -n 1,200p | grep -v "^--$" | awk 'NR>40' | head -120
Exit: 0
Stages: 0 0 0 0 0
Output:
    1393-        for node in ast.walk(tree)
    1394-        if isinstance(node, ast.Attribute)
    1395-        and node.attr == "path"
    1396-        and isinstance(node.value, ast.Name)
    1397-        and node.value.id == "sys"
    1398-    ]
    1399-    assert not path_reads, f"{script.name} touches sys.path at {path_reads}"
    1400-    loads = [
    1401-        node
    1402-        for node in ast.walk(tree)
    1403-        if isinstance(node, ast.Call)
    1404-        and isinstance(node.func, ast.Attribute)
    1405-        and node.func.attr == "spec_from_file_location"
    1406-        and any(
    1407-            isinstance(c, ast.Constant) and c.value == module.name
    1408-            for arg in node.args
    1409-            for c in ast.walk(arg)
    1410-        )
    1411-    ]
    1412-    assert len(loads) == 1, f"{script.name} loads {module.name} by path once"

### Call 44

Command:
    sed -n 1,60p plugins/factory/scripts/holding.py; grep -n "^factory\|^from\|^import" plugins/factory/scripts/holding.py
Exit: 0
Output:
    `factory.py` calls `holding.<name>`, its modules `factory.holding.<name>`, and the tests
    `factory.holding.<name>`. `factory` is unbound while this file loads, so nothing evaluated at load
    may read it.
    """

    from __future__ import annotations

    import keyword
    import re
    import time
    from pathlib import Path

    factory = None

    52:from __future__ import annotations
    54:import keyword
    55:import re
    56:import time
    57:from pathlib import Path
    59:factory = None

### Call 45

Command:
    grep -rn "def test_docs_spell_each_constant_as_the_code_does" -A40 tests/ | head -60
Exit: 0
Stages: 0 0
Output:
    tests/test_feature_map.py-433-def test_tell_and_amend_are_on_both_maps() -> None:
    tests/test_feature_map.py-434-    """378 R16, 517 R18: the person's write mid-run, `tell`, and the spec's fixed edits, `amend`
    tests/test_feature_map.py-435-    and `rewrite`, each have an entry in the feature map and a place on the process map."""
    tests/test_feature_map.py-436-    entries = _entries()
    tests/test_feature_map.py-437-    [build] = [ln for ln in _text(PROCESS).splitlines() if 'fbuild["/sdlc-factory:build' in ln]
    tests/test_feature_map.py-438-    calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    tests/test_feature_map.py-439-    for term in ("tell", "amend", "rewrite"):
    tests/test_feature_map.py-440-        assert term in entries, term
    tests/test_feature_map.py-441-        assert term in calls, term
    tests/test_feature_map.py-442-
    tests/test_feature_map.py-443-
    tests/test_feature_map.py-444-def test_instruct_is_on_both_maps() -> None:
    tests/test_feature_map.py-445-    """434 R15: the person's write about the queue, `instruct`, has an entry in the feature map,
    tests/test_feature_map.py-446-    and a place on the process map among the calls of the build and land skills, which read it."""
    tests/test_feature_map.py-447-    entries = _entries()
    tests/test_feature_map.py-448-    assert "instruct" in entries
    tests/test_feature_map.py-449-    lines = _text(PROCESS).splitlines()
    tests/test_feature_map.py-450-    for skill in ('fbuild["/sdlc-factory:build', 'land["/sdlc-factory:land'):
    tests/test_feature_map.py-451-        [line] = [ln for ln in lines if skill in ln]
    tests/test_feature_map.py-452-        calls = line.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")

### Call 46

Command:
    grep -n "escapes\|def _cli\|COMMANDS\[" tests/test_factory_eval.py | head -20; grep -n "def main\b" -A40 plugins/factory/scripts/factory.py | head -50; sed -n 1,60p tests/conftest.py
Exit: 0
Output:
    )


    def _find_git(path: str) -> str | None:
        """The first `git` on `path` that is an executable file, by POSIX's rules whatever a test
        stands in for `sys.platform` or `shutil.which`; None for none, or one with no folder. Looked
        up on every call: a test may add a fake `git` to a folder already on `PATH`."""
        for folder in path.split(os.pathsep):
            git = os.path.join(folder, "git")
            if folder and os.path.isfile(git) and os.access(git, os.X_OK):
                return git
        return None


    def _spawn_git(self, args, *rest, **kwargs) -> None:
        """`Popen.__init__`, giving a bare `git` call with nothing that rules out `posix_spawn` the
        `git` on the call's `PATH` and `close_fds=False`; any other call goes through as given."""
        if (
            not rest
            and isinstance(args, (list, tuple))

### Call 47

Command:
    grep -n "^STEP =\|^LAND_STEP\|^LAND_TRAIN\|^EJECTIONS\|^MENDED\|^MEND_CAUSES\|^AUTOPILOT_NOTES\|^AUTOPILOT_NOTE_RE\|^PANEL_RECORD_RE\|^DROPPED_RE\|^CHANGE_RE\|^VERDICT_RE\|^DECISION_RE\|^SKIPPED_RE\|^LEDGER_RE\|^DECIDED_AUTOPILOT\|^DECIDED =\|^def read_step" -A2 scripts/run_records.py | head -80
Exit: 0
Stages: 0 0
Output:
    --
    285:LAND_STEPS = (
    286-    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "gate", "build", "recheck",
    287-    "review", "mend", "arbitrate", "patch", "close", "eject",
    --
    347:EJECTIONS = Path("runs") / "ejections.jsonl"
    348-# Core's own record of the files `sdlc.py resolve` merged, read by `resolved_files()`.
    349-CONFLICTS = "conflicts.md"
    --
    352:LAND_TRAIN = Path("runs") / "land-train.md"
    353-TRAIN_GATE_RE = re.compile(r"^GATE: (\d+) (PASS|FAIL) ([0-9a-f]+) (\S+)\s*$")
    354-LAND_ACCEPT = Path("build") / "land-accept.md"
    --
    1326:PANEL_RECORD_RE = re.compile(r"^round-(\d+)\.panel\.md$")
    1327-PANEL_SKIP_RE = re.compile(r"^SKIP: ([a-z]+): (.+?)\s*$")
    1328-PANEL_NONE = "SKIP: none"
    --
    2281:def read_step(text: str) -> dict | None:
    2282-    """`runs/step.md`'s fields, as `factory.py`'s `read_step()` reads them (a test pins the two),
    2283-    or None when it doesn't open with a `STEP:` line."""

### Call 48

Command:
    sed -n 2281,2330p scripts/run_records.py; grep -n "^def read_land_step" -A20 scripts/run_records.py | head -25
Exit: 0
Stages: 0 0
Output:
    2308-    """`runs/land-step.md`'s fields, as `factory.py`'s `read_land_step()` reads them (a test pins
    2309-    the two), or None when it doesn't open with a `STEP:` line."""
    2310-    lines = text.splitlines()
    2311-    step = STEP_RE.match(lines[0]) if lines else None
    2312-    if not step:
    2313-        return None
    2314-
    2315-    def field(regex: re.Pattern) -> str | None:
    2316-        found = [m.group(1) for m in map(regex.match, lines) if m]
    2317-        return found[0] if found else None
    2318-
    2319-    rnd, moves, limit = field(ROUND_RE), field(MOVES_RE), field(LIMIT_RE)
    2320-    train = next((m for m in map(TRAIN_RE.match, lines) if m), None)
    2321-    return {
    2322-        "step": step.group(1), "round": int(rnd) if rnd else None,
    2323-        "moves": int(moves) if moves else None, "limit": int(limit) if limit else None,
    2324-        "since": field(SINCE_RE), "after": field(AFTER_RE),
    2325-        "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
    2326-        "train": {"k": int(train.group(1)), "n": int(train.group(2))} if train else None,
    2327-        "waits": field(WAITS_RE),

### Call 49

Command:
    grep -n "^def opening" -A12 scripts/run_records.py; grep -n "^WAIT_CAUSES" scripts/run_records.py; grep -n "^def _review_list" -A15 plugins/factory/scripts/factory.py; grep -n "^def _land\b\|^def _ui\b\|^def _patch_cfg\|^def _evidence\b" plugins/factory/scripts/factory.py
Exit: 0
Output:
    1604:def _review_list(root: Path, base: str, key: str) -> list[str]:
    1605-    """`[review] <key>` as the base branch holds it, never this checkout's: a change can't lighten
    1606-    its own review by editing the list."""
    1607-    try:
    1608-        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    1609-    except tomllib.TOMLDecodeError:
    1610-        return []
    1611-    review = data.get("review")
    1612-    listed = review.get(key) if isinstance(review, dict) else None
    1613-    return [p for p in listed if isinstance(p, str)] if isinstance(listed, list) else []
    1614-
    1615-
    1616-# `[docs] context`'s default, a copy of `sdlc.py`'s `CONFIG_KEYS`, pinned by a test: what a host
    1617-# that sets no `[docs]` has its docs reviewer read.
    1618-CONTEXT_DEFAULT = ("CLAUDE.md", ".claude/CLAUDE.md", "AGENTS.md")
    1619-
    1235:def _land(root: Path) -> tuple[dict, list[str]]:
    1309:def _evidence(root: Path) -> tuple[dict, list[str]]:
    1352:def _ui(root: Path) -> tuple[dict, list[str]]:
    8919:def _patch_cfg(root: Path) -> tuple[dict, list[str]]:

### Call 50

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config | python3 -c "import json,sys; d=json.load(sys.stdin); [print(k, json.dumps(v)[:150]) for k,v in d.items()]"
Exit: 0
Stages: 0 0
Output:
    config_file ".sdlc/factory.toml"
    reviewers ["code", "security", "test", "behaviour"]
    rounds 3
    light {"reviewers": ["code"], "rounds": 2, "chosen": false}
    models {"approver": "sonnet"}
    mode "auto"
    land {"auto": true, "batch": 5, "moves": 3, "behind": 20, "probe": null}
    ui {"serve": "sh tests/fixtures/board/serve.sh {fixture} {port}", "url": "http://127.0.0.1:{port}", "pages": ["/"], "paths": ["scripts/board.html", "scri
    machine {"slots": 18, "gate_weight": 13, "wide": true}
    park {"exit": null, "deadline": 60, "retry": 5}
    evidence {"redact": []}
    patch {"review_lines": 200}
    effort {"spec-writer": "high", "builder": "medium", "code": "medium", "security": "high", "test": "medium", "behaviour": "medium", "ui": "medium", "ux": "med
    warnings []

### Call 51

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_tune.py -x 2>&1 | tail -5
Exit: 0
Stages: 2 0
Output:
    =========================== short test summary info ============================
    ERROR tests/test_factory_tune.py - AttributeError: module 'factory_under_test...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.29s

### Call 52

Command:
    sed -i '' 's/    pre = _factory_only_before(tmp_path)\n//' /dev/null; uv run --group dev pytest -q -p no:randomly tests/test_factory_tune.py 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
            .. doctest::

                >>> post = frontmatter.load('tests/yaml/hello-world.txt')
                >>> with open('tests/yaml/hello-world.txt') as f:
                ...     post = frontmatter.load(f)

            """
            if is_readable(fd):
                text = fd.read()

            elif can_open(fd):
    >           with open(fd, "r", encoding=encoding) as f:
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E           FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings/plugins/factory/skills/tune/SKILL.md'

    .venv/lib/python3.12/site-packages/frontmatter/__init__.py:166: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_factory_tune.py::test_tune_counts_each_reviewer_s_kept_and_dropped_lines
    FAILED tests/test_factory_tune.py::test_tune_skill_writes_nothing_before_its_wait
    2 failed, 16 passed in 8.85s

### Call 53

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_tune.py --deselect tests/test_factory_tune.py::test_tune_skill_writes_nothing_before_its_wait 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
    .................                                                        [100%]
    17 passed, 1 deselected in 9.24s

### Call 54

Command:
    time (uv run --quiet --script plugins/factory/scripts/factory.py tune > /tmp/616-tune.json); head -c 600 /tmp/616-tune.json; echo; grep -c . /tmp/616-tune.json; python3 -c "
    import json; d=json.load(open('/tmp/616-tune.json')); print(d['window'], d['max_runs'], d['warnings'])
    for k in d['keys']:
        if k['figures']: print(k['key'], json.dumps(k['figures'])[:300])
    for r in d['overall']: print(json.dumps(r)[:300])"
Exit: 0
Output:
    effort.spec-writer [{"figure": "spend per change at high", "value": {"usd": {"median": 2.9, "p85": 4.73}, "minutes": {"median": 7.24, "p85": 9.96}}, "n": 12, "of": "changes"}]
    effort.builder [{"figure": "spend per change at high", "value": {"usd": {"median": 11.37, "p85": 20.3}, "minutes": {"median": 81.41, "p85": 139.29}}, "n": 12, "of": "changes"}, {"figure": "spend per change at medium", "value": {"usd": {"med
    effort.code [{"figure": "spend per change at medium", "value": {"usd": {"median": 0.22, "p85": 0.47}, "minutes": {"median": 0.44, "p85": 2.86}}, "n": 29, "of": "changes"}]
    effort.security [{"figure": "spend per change at high", "value": {"usd": {"median": 0.79, "p85": 2.09}, "minutes": {"median": 1.21, "p85": 6.39}}, "n": 19, "of": "changes"}]
    effort.test [{"figure": "spend per change at medium", "value": {"usd": {"median": 0.21, "p85": 0.51}, "minutes": {"median": 0.52, "p85": 1.83}}, "n": 23, "of": "changes"}]
    effort.behaviour [{"figure": "spend per change at medium", "value": {"usd": {"median": 0.33, "p85": 0.51}, "minutes": {"median": 1.49, "p85": 5.1}}, "n": 28, "of": "changes"}]
    effort.ui [{"figure": "spend per change at medium", "value": {"usd": {"median": 0.13, "p85": 0.25}, "minutes": {"median": 0.2, "p85": 0.34}}, "n": 4, "of": "changes", "few": true}]
    effort.ux [{"figure": "spend per change at medium", "value": {"usd": {"median": 0.17, "p85": 0.3}, "minutes": {"median": 0.29, "p85": 0.48}}, "n": 4, "of": "changes", "few": true}]
    effort.docs [{"figure": "spend per change at medium", "value": {"usd": {"median": 0.14, "p85": 0.33}, "minutes": {"median": 0.28, "p85": 0.64}}, "n": 29, "of": "changes"}]
    effort.arbiter [{"figure": "spend per change at medium", "value": {"usd": {"median": 0.12, "p85": 0.27}, "minutes": {"median": 0.17, "p85": 0.44}}, "n": 6, "of": "changes"}]
    effort.approver [{"figure": "spend per change at medium", "value": {"usd": {"median": 0.16, "p85": 0.2}, "minutes": {"median": 0.28, "p85": 0.32}}, "n": 29, "of": "changes"}]
    effort.resolver [{"figure": "spend per change at medium", "value": {"usd": {"median": 0.15, "p85": 0.53}, "minutes": {"median": 0.55, "p85": 9.76}}, "n": 6, "of": "changes"}]
    effort.marshal [{"figure": "spend per change at medium", "value": {"usd": {"median": 0.32, "p85": 0.43}, "minutes": {"median": 0.28, "p85": 0.36}}, "n": 2, "of": "changes", "few": true}]
    land.batch [{"figure": "train sizes", "value": {"median": 4, "p85": 5}, "n": 29, "of": "changes"}, {"figure": "ejections by cause", "value": {"gate": 3}, "n": 29, "of": "changes"}]
    land.moves [{"figure": "base moves per landed change", "value": {"median": 0, "p85": 0}, "n": 29, "of": "changes"}]
    autopilot.debt [{"figure": "autopilot's calls, by whether the person overturned", "value": null, "n": 0, "unmeasured": "autopilot made no call in the window"}]
    machine.slots [{"figure": "waits for the machine per change by cause, seconds", "value": {"pool": {"median": 1375.85, "p85": 2045.8}, "memory": {"median": 0.0, "p85": 0.0}, "unknown": {"median": 0.0, "p85": 0.0}}, "n": 16, "of": "changes"},
    {"figure": "red round gates per build", "value": {"red": 0, "builds": 35, "rate": 0.0}, "n": 29, "of": "changes"}
    {"figure": "mends by cause and by role", "value": {"mends": 13, "causes": {"part-run": 12, "red-run": 3}, "roles": {"builder": 13}}, "n": 29, "of": "changes"}
    {"figure": "spend per factory change", "value": {"usd": {"median": 5.75, "p85": 18.93}, "minutes": {"median": 53.49, "p85": 128.91}}, "n": 29, "of": "changes"}

### Call 55

Command:
    grep -n "def _rule_covers\|def _covers\|def _matches_rule\|fnmatch\|def test_every_bash_command_has_a_rule\|def test_every_rule_is_used\|def _commands\b\|def _bash_commands" -A12 tests/test_skills.py | head -90
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 56

Command:
    grep -n "^def test_\|^def _" tests/test_skills.py | head -80
Exit: 0
Stages: 0 0
Output:
    1113:def test_the_retro_wait_asks_the_rating_second_in_its_dialog() -> None:
    1127:def test_the_retro_skill_reads_the_last_rating() -> None:
    1137:def test_retro_counts_through_the_script_and_records_after_its_gate() -> None:
    1156:def test_retro_proposes_review_changes_as_seeds_and_never_writes_them() -> None:
    1182:def test_retro_closes_its_own_loop_and_release_says_when_one_is_due() -> None:
    1198:def test_ship_records_its_findings_and_close_and_retro_name_the_numbers() -> None:
    1219:def test_nits_are_offered_early_recorded_at_ship_and_counted_by_retro() -> None:
    1245:def test_ship_files_the_agents_recorded_nits() -> None:
    1267:def test_the_land_description_names_what_a_landing_runs() -> None:
    1276:def test_the_factory_reviewers_weigh_their_nits() -> None:
    1287:def test_a_comment_is_written_only_where_the_code_cant_say_it() -> None:
    1308:def test_bug_files_by_the_script_and_never_writes_introduced_by_unasked() -> None:
    1319:def test_bug_asks_which_kind_before_filing_upstream() -> None:
    1333:def test_bug_shows_the_upstream_body_before_its_wait() -> None:
    1351:def test_idea_files_by_the_script_from_any_checkout() -> None:
    1372:def _handles_the_register(text: str) -> list[str]:
    1383:def test_no_filing_skill_handles_the_register_itself(name: str) -> None:
    1399:def test_the_register_scan_finds_the_old_wording(said: str) -> None:
    1405:def test_filing_an_entry_needs_no_edit_tool(name: str) -> None:
    1412:def test_the_register_is_read_through_the_script(name: str) -> None:

### Call 57

Command:
    grep -rln "allowed-tools" tests/*.py | head; grep -n "^def test_" tests/test_allowed_tools.py 2>/dev/null | head -30
Exit: 0
Stages: 2 0
Output:
    tests/test_autopilot.py
    tests/test_factory_docs.py
    tests/test_factory_spike.py
    tests/test_harness.py
    tests/test_skills.py

### Call 58

Command:
    grep -n "allowed-tools\|^def test_" tests/test_harness.py | head -40; grep -n "allowed-tools" -B3 -A3 tests/test_factory_docs.py | head -40
Exit: 0
Stages: 0 0
Output:
    118:def test_harness_records_version_commands_flags_and_plugins(repo: Path, claude: dict) -> None:
    128:    assert {"--worktree", "--print", "--allowed-tools", "--allowedTools", "--help"} <= set(
    140:def test_a_part_harness_cant_read_is_null_with_its_reason(
    156:def test_harness_without_claude_writes_nothing(repo: Path, monkeypatch, capsys) -> None:
    164:def test_harness_runs_no_session_without_probe(repo: Path, claude: dict) -> None:
    172:def test_the_probe_keeps_only_built_ins(repo: Path, claude: dict) -> None:
    203:def test_a_key_the_init_event_lacks_is_null_with_its_reason(
    218:def test_the_snapshot_holds_no_path_or_account_detail(repo: Path, claude: dict) -> None:
    231:def test_a_bare_rerun_keeps_the_days_probe(repo: Path, claude: dict) -> None:
    241:def test_the_snapshot_leaves_the_checkout_clean(repo: Path, claude: dict) -> None:
    249:def test_the_help_reader_takes_two_space_rows_only() -> None:
    262:def test_the_snapshot_diff_reads_files_alone(tmp_path: Path) -> None:
    288:def test_harness_is_registered_and_never_read_only() -> None:
    538-    assert "`change R<n> to:`" in lookup and "`drop R<n>`" in lookup, lookup
    539-    assert "`rewrite`" in lookup, lookup
    540-    rule = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rewrite *)'
    541:    assert rule in frontmatter.load(BUILD_SKILL)["allowed-tools"]
    542-    assert factory.CHANGE_ANSWER_RE.match("change R2 to: it lists drafts")
    543-    assert factory.DROP_ANSWER_RE.match("drop R2") and "rewrite" in factory.STEPS
    544-

### Call 59

Command:
    grep -rln "rule is used\|unused rule\|every_rule\|bash block" tests/*.py; grep -rn "def test_.*rule" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_agent.py
    tests/test_factory_spike.py
    tests/test_factory_seed.py
    tests/test_evals.py
    tests/test_skills.py
    tests/test_retro_hosts.py
    tests/test_checkout.py:874:def test_no_rule_grants_it() -> None:
    tests/test_factory_agent.py:1416:def test_the_scaffold_rule_is_sdlc_s_own(tmp_path: Path) -> None:
    tests/test_board.py:4260:def test_the_column_rule_is_sdlcs_alone() -> None:
    tests/test_factory_docs.py:209:def test_ship_and_the_factory_join_by_the_same_rule(tmp_path, docs, files, touched, joins) -> None:
    tests/test_defaults.py:160:def test_every_shipped_file_takes_the_shape(name: str, rule) -> None:
    tests/test_evidence_record.py:706:def test_no_old_rules_remain() -> None:
    tests/test_evals.py:102:def test_every_settings_copy_holds_every_rule(settings: str) -> None:
    tests/test_factory_loop.py:2297:def test_a_rule_flipping_asks_the_rest(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_gate.py:2129:def test_only_a_pass_by_the_gates_rule_counts(tmp_path, capfd, monkeypatch, case) -> None:
    tests/test_factory_gate.py:2970:def test_a_short_step_runs_here_by_the_rule(tmp_path, capfd, monkeypatch, pair) -> None:

### Call 60

Command:
    grep -n "bash block\|rule is used\|allowed-tools" tests/test_skills.py | head -20; sed -n 534,550p tests/test_skills.py; ls tests | grep -i "perm\|tool\|bash"
Exit: 0
Output:
    1796:    return [t for t in frontmatter.load(skill)["allowed-tools"] if t.startswith("Bash")]
    1801:    assert "Bash" not in frontmatter.load(skill)["allowed-tools"]
    1810:    assert not uncovered, f"{_id(skill)}: no allowed-tools rule for {uncovered}"
    def test_skills_run_the_script_through_uv(skill: Path) -> None:
        """The script declares its own dependencies, so every call goes through `uv run --script`,
        whatever the host has or lacks. A call through a host's interpreter works only in a host that
        happens to have the libraries, which is how the plugin first failed to be portable. Each
        plugin's skills run its own script: the factory's installed copy has no `sdlc.py` beside it."""
        text = _skill_text(skill)
        script = SCRIPTS[_plugin(skill)]
        calls = [ln for ln in text.splitlines() if f"scripts/{script}" in ln]
        assert calls, f"{_id(skill)}: never runs {script}"
        for ln in calls:
            assert f'uv run --quiet --script "${{CLAUDE_PLUGIN_ROOT}}"/scripts/{script}' in ln, ln
        other = SCRIPTS["sdlc" if _plugin(skill) == "sdlc-factory" else "sdlc-factory"]
        assert f"scripts/{other}" not in text, f"{_id(skill)} reaches the other plugin's script"
        assert "/bin/python" not in text


    @pytest.mark.parametrize("name", sorted(READS_CONFIG))

### Call 61

Command:
    sed -n 1777,1880p tests/test_skills.py
Exit: 0
Output:
    def test_ship_branches_are_the_files_beside_ship() -> None:
        """`preflight` names each of ship's branch files from the script's table: a file the table
        lacks is never read, and an entry with no file is a read that fails."""
        ship = BY_ID["sdlc:ship"]
        assert list(sdlc.SHIP_BRANCHES) and set(sdlc.SHIP_BRANCHES) == {
            p.name for p in _side_files(ship)
        }
        text = ship.read_text(encoding="utf-8")
        assert "${CLAUDE_PLUGIN_ROOT}/skills/ship/<file>" in text
        assert "whether a branch applies is the script's call" in " ".join(text.split())


    def test_ship_s_skill_stays_under_its_budget() -> None:
        """Every ship run reads `SKILL.md` whole: what only some runs need goes in a branch file.
        210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
        245's `--shipping` marks every run's steps for the board, so it stays too: by 3 more. 254's
        pointers to `assumed.md` and `--confirmed` sit in the steps that read every branch: by 5."""
        lines = len(BY_ID["sdlc:ship"].read_text(encoding="utf-8").splitlines())
        assert lines <= 488, f"ship's SKILL.md is {lines} lines"

### Call 62

Command:
    grep -n "def _record_pr" -A50 scripts/closing.py | grep -n '"commits"\|"approves"\|"land"\|"state"\|"asks"\|"question"\|"then"\|"behind"\|docstring\|"""' | head -30
Exit: 0
Stages: 0 0 0
Output:
    2:4602-    """Take a record one step further through its pull request, or with `--check` say what that step
    9:4609-    a base that moved; `proposed` waits; `merged` finishes, whatever the key says by then."""
    21:4621-    said = (r.answer or {}).get("state")
    30:4630-    r.report["state"] = r.stands

### Call 63

Command:
    sed -n 4601,4700p scripts/closing.py | grep -n "report\[" | head -30
Exit: 0
Stages: 0 0 0
Output:
    30:    r.report["state"] = r.stands
    91:    r.report["pr"] = {k: v for k, v in answer.items() if k not in ("state", "head", "sha")}

### Call 64

Command:
    grep -n '"commits"\|"approves"\|\["land"\]\|"land": \|"behind"\|"left"' scripts/closing.py | head -20
Exit: 0
Stages: 0 0
Output:
    2164:    land = at["git"]["land"] if at else "local"
    2192:    c.report["land"] = "pr"  # said on a refusal too, so the skill knows which way this is
    2349:    back = int((c.entry or {}).get("commits") or 1) + 1 if ours else 1
    2534:        c.fold = {"tip": sha, "start": start, "commits": commits, "deletes": here}
    2593:    return "; ".join(f"{f['author']}: {f['subject']}" for f in fold["commits"])
    2712:    made = {"commit": commit, "commits": int(count), "base": c.tip}
    2841:    credited = _credited(message, email, [(f["author"], f["email"]) for f in fold["commits"]])
    2856:         "credited": not _an_agent(f["author"], f["email"])} for f in fold["commits"]
    2927:    count = via.get("commits")
    2938:    return {"commit": commit, "commits": count, "base": base, "close": close, "pushed": close}, None
    3249:    pr, count = f"#{entry['number']}", int(entry["commits"])
    3690:            report["fold"] = {"tip": c.fold["tip"], "commits": [
    3691:                {k: v for k, v in f.items() if k != "email"} for f in c.fold["commits"]
    3726:        for f in (c.fold or {}).get("commits", [])
    3733:        report["approves"] = _commands_key(ran, c.fold)
    3798:            "refusals": [], "done": [], "skipped": [], "undo": None, "land": "pr",
    4384:    return {**left, "deletes": deletes, "why": why, "command": command, "approves": approves}
    4395:        agreed = left["approves"] is not None and r.asked == left["approves"]
    4510:    asked = dict.fromkeys(("question", "preview", "approves"))
    4516:        asked = {"question": _release_question(r), "approves": r.key,

### Call 65

Command:
    grep -n '"sdlc-factory:spike",$\|"sdlc-factory:spike": \[\],\|"sdlc-factory:spike": \["`spike\|"sdlc-factory:spike",$' tests/test_skills.py
Exit: 0
Output:
    116:    "sdlc-factory:spike",
    237:    "sdlc-factory:spike": [],
    249:        "sdlc-factory:spike",
    363:    "sdlc-factory:spike": ["`spike --question`'s `preview`"],

### Call 66

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_skills.py tests/test_factory_tune.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 41%]
    ........................................................................ [ 51%]
    ........................................................................ [ 61%]
    ........................................................................ [ 72%]
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    ...................................................                      [100%]
    699 passed in 24.25s

### Call 67

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_feature_map.py tests/test_modules.py tests/test_factory_docs.py tests/test_surface.py 2>&1 | grep -E "FAILED|passed|failed|Error" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['/sdlc-factory:tune'] == []
    tests/test_feature_map.py:86: AssertionError
    E       AssertionError: assert ['/sdlc-factory:tune'] == []
    tests/test_feature_map.py:140: AssertionError
    E           AssertionError: AGENTS.md doesn't name tuning.py
    tests/test_modules.py:1333: AssertionError
    E       AssertionError: assert {'sdlc-factory:tune'} == set()
    tests/test_surface.py:478: AssertionError
    FAILED tests/test_feature_map.py::test_every_fixed_term_has_an_entry - Assert...
    FAILED tests/test_feature_map.py::test_the_process_map_holds_every_stage_skill_and_wait
    FAILED tests/test_modules.py::test_the_docs_name_every_factory_module - Asser...
    FAILED tests/test_surface.py::test_every_skill_says_where_it_runs - Assertion...
    4 failed, 294 passed in 45.60s

### Call 68

Command:
    sed -n 455,480p tests/test_surface.py; sed -n 60,140p tests/test_feature_map.py
Exit: 0
Output:
        assert {feature for feature, *_ in rows} <= set(entries)
        line = "- **`x`**: y. Overlaps: {}. Specified: `README.md`. Depends on: nothing."
        for bad in ("`skill:x` (unevaluated)", "`command:x` (adopted)", "command:x (keep)",
                    "`command:x` (keep), `command:x` (wrap)"):  # fmt: skip
            assert sdlc.retro.overlap_markers(line.format(bad))[1], bad
        late = "- **`x`**: y. Specified: `README.md`. Overlaps: `command:x` (keep). Depends on: z."
        assert sdlc.retro.overlap_markers(late)[1]
        good = line.format("`flag:--worktree` (wrap), `agent:Explore` (keep)")
        assert sdlc.retro.overlap_markers(good) == (
            [("x", "flag", "--worktree", "wrap"), ("x", "agent", "Explore", "keep")],
            [],
        )


    def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
        """R13: every skill is on the map, every stage written `stage: <value>`, and its `WAIT:` nodes
        are exactly the skills whose `SKILL.md` has a WAIT heading."""
        text = _text(PROCESS)
        assert len(re.findall(r"^```mermaid\nflowchart ", text, re.M)) == 3, "three loops"
        assert [s for s in _skills() if s not in text] == []

### Call 69

Command:
    grep -n "^SKILL_RUNS" -A30 scripts/retro.py | head -40; grep -n "sdlc-factory:eval\|sdlc-factory:spike" docs/FEATURES.md docs/PROCESS.md | head; 
Exit: 0
Stages: 0 0
Output:
    4641-    "sdlc-factory:build": "supervised",
    4642-    "sdlc-factory:decide": "outside",
    4643-    "sdlc-factory:eval": "outside",
    4644-    "sdlc-factory:instruct": "outside",
    4645-    "sdlc-factory:land": "supervised",
    4646-    "sdlc-factory:review": "outside",
    4647-    # Before the change exists: what a spike costs is its row, carried into the change (584).
    4648-    "sdlc-factory:spike": "outside",
    4649-}
    4650-
    4651-# A command's registration, read from a script's text: `@command("name"` or `@command(` with the
    4652-# name on the next line. `factory.py` is never imported; the copy is pinned to both registries.
    4653-COMMAND_RE = re.compile(r'@command\(\s*"([a-z][a-z0-9-]*)"')
    4654-# A plugin script's command in a skill's bash, `…/scripts/sdlc.py" ship 179`.
    docs/FEATURES.md:121:- **`/sdlc-factory:spike`**: settles an open seed's question by trying, just before its spec, in a session the person starts (with ultracode on if they choose), moved into a throwaway checkout of the base branch, `.clau
    docs/FEATURES.md:125:- **`/sdlc-factory:eval`**: replays the factory's reviewers on the diffs that let real bugs through, and scores which would have caught each. Specified: `plugins/factory/skills/eval/SKILL.md`. Depends on: `seed`, `facto
    docs/FEATURES.md:224:- **`Sdlc-Spike`**: a spike's time, kept apart from rework: the change's own `stage: spike`, and after its keys the spikes run on its seed before it existed, `seed=` (how many) and `seed_kept=` (how many appended their
    docs/PROCESS.md:26:  seeds -.->|before its spec| fspike["/sdlc-factory:spike, in a session of its own<br/>calls: config, spike<br/>tries it in a throwaway checkout of the base branch"]
    docs/PROCESS.md:27:  fspike --> wfspike["WAIT: /sdlc-factory:spike"]
    docs/PROCESS.md:107:  feval["/sdlc-factory:eval<br/>calls: config, escapes, score, report-dir<br/>replays reviewers on escaped bugs"] --> wfeval["WAIT: /sdlc-factory:eval"]

### Call 70

Command:
    sed -n 95,130p docs/PROCESS.md; grep -n "escapes" docs/PROCESS.md docs/FEATURES.md | head
Exit: 0
Stages: 0 0
Output:
      wfreview --> seeds
      wfeval --> report["writes: a report under .sdlc/reports/"]
      seeds --> next["the next /sdlc:intent, or /sdlc-factory:build with the factory on"]
    ```

    ## Lifecycles

    What stands between two commands is in one of a few states, each declared once in
    `scripts/run_records.py` with the moves between them and the guards that ask which state it is in.
    Each diagram below is drawn from its table, and `tests/test_lifecycles.py` fails when the two
    differ, printing the one to paste. A start or an end (`[*]`) is no record of it at all. Some
    states are stored: a change's stage on its `stage:` line, a deploy's `deploying`, `stopped` or
    `waiting` in its record, a train member's `landed` or `ejected` in the train's file. The rest, a
    deploy's `running` included, are worked out on each read from the records and locks named here.

    ### A change's stages: `STAGE_LIFECYCLE`

    The `stage:` line of the change's `intent.md` is the state. `plan` is a change opened, `design` a
    docs/PROCESS.md:107:  feval["/sdlc-factory:eval<br/>calls: config, escapes, score, report-dir<br/>replays reviewers on escaped bugs"] --> wfeval["WAIT: /sdlc-factory:eval"]
    docs/FEATURES.md:247:- **`hosts`**: the counts from the host repos listed in the plugin's own repo's gitignored `.sdlc/hosts.local` (changes closed and dropped, by way and tier, stops and time, escapes, version lag, the plugin's names they

### Call 71

Command:
    grep -n "PATCH_PY\|PATCH_NAMES\|patch_round" tests/test_modules.py | head -40; grep -n "^RECORDS_PY" tests/test_modules.py
Exit: 0
Output:
    904:        for node in _tree(PATCH_PY).body
    927:        pytest.param(PATCH_PY, "patch_round", PATCH_NAMES, id="patch_round"),
    955:    for module, other in ((TRAIN_PY, PATCH_PY), (PATCH_PY, TRAIN_PY)):
    1000:@pytest.mark.parametrize("module", [TRAIN_PY, PATCH_PY], ids=lambda p: p.name)
    1001:def test_the_train_and_the_patch_round_commit_nothing(module: Path) -> None:
    1028:    """500 R13: no function in `factory.py` binds a local named `train` or `patch_round`, by an
    1041:        for name in ("train", "patch_round"):
    1060:def test_the_patch_round_docstring_holds_the_rules() -> None:
    1061:    """500 R14: `patch_round.py`'s docstring is the patch round's contract."""
    1062:    doc = _module_doc(PATCH_PY)
    1067:    assert not missing, f"patch_round.py's docstring lacks {missing}"
    1436:    assert factory.patch_round.factory.__dict__ is vars(factory)
    1473:        pytest.param(PATCH_PY, "factory", id="patch_round"),
    1519:        PATCH_PY,
    1554:    TRAIN_PY, PATCH_PY,
    2342:    TRAIN_PY, PATCH_PY, MACHINE_PY,
    2482:             TRAIN_PY, PATCH_PY, MACHINE_PY}  # fmt: skip
    3368:    reads as `run_records.<name>`; `patch_round_rows()` reads each ask fixture's answers,
    3386:    rows = {r["round"]: r for r in records.patch_round_rows(folder, ledger)}
    2064:RECORDS_PY = ROOT / "scripts" / "run_records.py"

### Call 72

Command:
    sed -n 915,935p tests/test_modules.py; sed -n 1510,1525p tests/test_modules.py
Exit: 0
Output:
    ) -> None:
        """500 R6: a function of `landing.py` that the module reaches as `factory.landing.<name>`,
        that nothing else in `landing.py` names and that `factory.py` doesn't reach as
        `landing.<name>`, should have moved; and a function of the module that `landing.py` reaches
        [
            FACTORY_PY,
            LANDING_PY,
            RUN_STATE_PY,
            AUTOPILOT_PY,
            EVIDENCE_PY,
            PARKING_PY,
            HOLDING_PY,
            TRAIN_PY,
            PATCH_PY,
        ],  # fmt: skip
        ids=lambda p: p.name,
    )
    def test_the_factory_never_loads_sdlc_py(path: Path) -> None:
        """R9, 171 R8: `factory.py`, `landing.py` and `run_state.py` never import `sdlc.py` nor load
        it by path; the factory runs `sdlc.py` as a process (`_sdlc()`), and copies what it parses."""

### Call 73

Command:
    grep -n '^PATCH_PY = \|    "patch_round": PATCH_PY,\|    "patch_round": PATCH_NAMES,\|        pytest.param(FACTORY_PY, PATCH_PY, PATCH_NAMES, id="patch_round"),\|    assert factory.patch_round.factory.__dict__ is vars(factory)\|        pytest.param(PATCH_PY, "factory", id="patch_round"),\|^        PATCH_PY,$\|^    TRAIN_PY, PATCH_PY,$\|^    TRAIN_PY, PATCH_PY, MACHINE_PY,$\|             TRAIN_PY, PATCH_PY, MACHINE_PY}  # fmt: skip' tests/test_modules.py
Exit: 0
Output:
    41:PATCH_PY = ROOT / "plugins" / "factory" / "scripts" / "patch_round.py"
    458:    "patch_round": PATCH_PY,
    469:    "patch_round": PATCH_NAMES,
    628:        pytest.param(FACTORY_PY, PATCH_PY, PATCH_NAMES, id="patch_round"),
    1436:    assert factory.patch_round.factory.__dict__ is vars(factory)
    1473:        pytest.param(PATCH_PY, "factory", id="patch_round"),
    1519:        PATCH_PY,
    1554:    TRAIN_PY, PATCH_PY,
    2342:    TRAIN_PY, PATCH_PY, MACHINE_PY,
    2482:             TRAIN_PY, PATCH_PY, MACHINE_PY}  # fmt: skip

### Call 74

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_modules.py tests/test_feature_map.py tests/test_surface.py 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: tuning.py defines these again: ['_figures', '_notes']
    E       assert not {'_figures', '_notes'}
    E           AssertionError: AGENTS.md doesn't name tuning.py
    E           assert 'tuning.py' in '# AGENTS.md\n\nThis file provides guidance to coding agents, Claude Code included, when working with code in this\nre...  matching `LICENSE`.\n\nTests load `scripts/sdlc.py` by path with `importlib`, since
    E            +  where 'tuning.py' = PosixPath('<path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings/plugins/factory/scripts/tuning.py').name
    FAILED tests/test_modules.py::test_no_name_is_defined_twice_across_the_split
    FAILED tests/test_modules.py::test_the_docs_name_every_factory_module - Asser...
    2 failed, 258 passed in 44.65s

### Call 75

Command:
    grep -n "def _key_figures\|def _light_notes\|^_key_figures\|^_light_notes" plugins/factory/scripts/*.py scripts/run_records.py; grep -n "_figures(\|_notes(" plugins/factory/scripts/tuning.py
Exit: 0
Output:
    103:    figures, overall = _figures(ran, cfg, gone)
    104:    notes = _notes(main, base, cfg)
    160:def _notes(main: Path, base: str | None, cfg: dict) -> dict[str, str]:
    233:def _figures(ran: list[dict], cfg: dict, gone: str | None) -> tuple[dict, list[dict]]:

### Call 76

Command:
    find . -name MACHINE.md -not -path "./node_modules/*" | grep -v "/.claude/worktrees/.*/.claude"; grep -n "^## \|^### " plugins/factory/README.md | head -60; grep -n "holding.py" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    ./plugins/factory/MACHINE.md
    16:## Where it sits
    432:## Rounds that converge
    957:### The loop's states
    990:### The patch round
    1047:## Decisions that are yours
    1236:## The agents
    1289:### Each agent's effort, and Fable on your word
    1321:## What it leaves in the change's folder
    1574:## Configuration: `.sdlc/factory.toml`
    1716:## Autopilot
    1853:### Why these defaults
    1887:## Mechanism
    2029:### What sdlc reads and writes of the factory's
    2100:## License
    1965:in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change

### Call 77

Command:
    sed -n 1690,1716p plugins/factory/README.md; sed -n 1955,1975p plugins/factory/README.md; grep -n -i "tun" plugins/factory/MACHINE.md | head -20
Exit: 0
Stages: 0 0
Output:
    rules: change a rule there, not here.

    The park (the host's busy answer, `runs/parked.md`, `park --wait` and `park --clear`) and `ready`'s
    list live in `scripts/parking.py`, loaded and bound the same way. Its docstring is the park's
    rules and what `ready` lists: change a rule there, not here.

    What a build waits on (`depends_on:` and the open changes that touch what it names, with each
    overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
    in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    a rule there, not here.

    The machine's pool (the budget and the weights, the gate queue and its slots, the holds and the
    records they leave, admission by measured fit, and the memory and CPU readings) lives in
    `scripts/machine_pool.py`, loaded and bound the same way. Its docstring is the pool's rules, and
    *One machine budget* and `MACHINE.md` say what a person sees of them. Its constants stay in
    `factory.py`, but for its records' names, read in `run_records.py`.

    The person's writes mid-run, `tell` into a change's `decisions.md` and `instruct` into the
    supervisor ledger (`cmd_instruct()`), stay in `factory.py`, each refused in an agent's session.
    253:## Tuning

### Call 78

Command:
    sed -n 245,300p plugins/factory/MACHINE.md; grep -n "landing.py. is the one place it commits\|and the factory's .build., .eval.\|are each loaded by path and bound to .factory.py.'s names" AGENTS.md
Exit: 0
Output:
    - **`[machine] slots`** on the base branch is the pool's size, and the one bound. Raising it lets
      more start at once, and each step's `SDLC_CPUS` shrinks to match. Lowering it does the
      opposite. Size it from the evidence below, not by feel.
    - **`[commands] round_check`** gives a build round's gate a narrower check (the round's changed
      paths) than the landing's full `check`. A round's gate is measured apart from a landing's, so
      a lighter round check soon books fewer slots by measured fit and starts sooner.
    - **How many changes you run at once** is the biggest lever. Each running build's agent commands
      and gates draw from the same pool. More changes than the pool can feed only lengthen every
      queue.
    - **The evidence:**
      - each change's `runs/machine-use.jsonl`: per step, the cores it used against the share it was
        given, and the slots it held;
      - `runs/machine-waits.jsonl`: per wait, its seconds on slots or cores and on memory;
      - the `Sdlc-Use` (and `Sdlc-Lead`'s wait) trailers close writes from those files onto each
        `Close` commit;
      - the retrospective's cores-used and wait figures, by step and by cause.

      A step that uses well under its share most of the time points to a pool that could be larger.
      Long `cores reserved` waits with low slot use point to load the factory doesn't book.
    336:`git_env()`. `landing.py` is the one place it commits, through `sdlc`'s own `ship` and `close`; a

### Call 79

Command:
    sed -n 326,345p AGENTS.md; grep -n "the factory's .build." AGENTS.md
Exit: 0
Output:
    whether it is enabled (`factory_enabled()`). `factory.py` never imports `sdlc.py`, nor `sdlc` runs
    `factory.py`: each reads the other's files with copies of its parsing, pinned by tests, and the
    factory README's *What sdlc reads and writes of the factory's* lists all `sdlc` touches; a run's
    records alone are read in `scripts/run_records.py`, which both load. Agents that judge have no
    Write; only the builder and the resolver edit, no agent commits, and no agent but the builder runs
    `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent` is the one place it
    runs `claude`, and `_run_check()` the one place it runs a host's command, but for `open-seed`'s
    `worktree_setup`, `shots`' `[ui]` commands and `land-check`'s `[land] probe`, whose `SDLC-PROBE:`
    line is a signal alone. Every child gets `child_env()`, built on `host_env()`, and every git call
    `git_env()`. `landing.py` is the one place it commits, through `sdlc`'s own `ship` and `close`; a
    batch lands as a train (`train.py`), its `train --run` stopped between steps by `--cancel`. No agent
    edits an approved spec (`move`, `amend` and `rewrite`, on the person's answer, are its only edits),
    and `tell` and `instruct` are refused in an agent's session. A record is a verdict only while the
    records ledger vouches for it (`vouched()`), and the landing approves itself only when no change
    carries a risk signal (`Sdlc-Landed: by=auto`). `landing.py`, `train.py`, `patch_round.py`,
    `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and `run_state.py` are
    each loaded by path and bound to `factory.py`'s names, each one's docstring its rules, and the
    README's *Mechanism* names each; `STEPS` and the README's table bound every step.

    369:  the factory's `build`, `eval`, `review`, `land`, `decide`, `instruct` and `spike`) have exactly

### Call 80

Command:
    sed -n 368,372p AGENTS.md
Exit: 0
Output:
      `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
      `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, `review-pr`, and
      the factory's `build`, `eval`, `review`, `land`, `decide`, `instruct` and `spike`) have exactly
      one heading containing `WAIT`, in `SKILL.md`, which asks its literal question in an
      `AskUserQuestion` dialog (2–4 answers, publish's and review-pr's `no` first, only a chosen yes

### Call 81

Command:
    sed -n 336,348p AGENTS.md; sed -n 366,374p AGENTS.md
Exit: 0
Output:
    `setup-commit`, behind `/sdlc-factory:tune`'s yes (616); a batch lands as a train (`train.py`),
    its `train --run` stopped between steps by `--cancel`. No agent edits an approved spec (`move`, `amend` and `rewrite`, on the person's answer, are its only edits),
    and `tell` and `instruct` are refused in an agent's session. A record is a verdict only while the
    records ledger vouches for it (`vouched()`), and the landing approves itself only when no change
    carries a risk signal (`Sdlc-Landed: by=auto`). `landing.py`, `train.py`, `patch_round.py`,
    `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py`, `tuning.py` and
    `run_state.py` are each loaded by path and bound to `factory.py`'s names, each one's docstring its
    rules, and the README's *Mechanism* names each; `STEPS` and the README's table bound every step.

    **Autopilot: `scripts/autopilot.py`.** `/sdlc-factory:autopilot` is the one mode whose single WAIT
    approves a bounded run in which intents are opened and specs copied and built on unseen. A seed
    - **Skills** (`tests/test_skills.py`): `name` in frontmatter equals the directory name; the
      description is >80 chars and says when *not* to use it; `disable-model-invocation: true` and
      `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
      `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, `review-pr`, and
      the factory's `build`, `eval`, `review`, `land`, `decide`, `instruct`, `spike` and `tune`) have
      exactly
      one heading containing `WAIT`, in `SKILL.md`, which asks its literal question in an
      `AskUserQuestion` dialog (2–4 answers, publish's and review-pr's `no` first, only a chosen yes
      approves), its yes options carrying what the yes writes as their `preview` (cut past 40 lines to

### Call 82

Command:
    git grep -n "sdlc-factory:spike\|factory:instruct" -- README.md docs plugins/factory/README.md plugins/factory/.claude-plugin .claude-plugin AGENTS.md | grep -v "^docs/FEATURES.md:121\|PROCESS.md:2[67]"; git grep -n -i "eight skills\|nine skills\|skills: \`build\`\|\`escapes\`, \`report-dir\`" -- README.md docs plugins/factory | head
Exit: 0
Stages: 1 0
Output:
    AGENTS.md:139:`begin_ranking()`); and `/sdlc-factory:spike`'s throwaway checkout of the base branch, its branch
    docs/FEATURES.md:86:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), recorded through `/sdlc-factory:instruct` and kept
    docs/FEATURES.md:122:- **`/sdlc-factory:instruct`**: records what the person says about the factory's queue as one line of the supervisor ledger, or renames, re-ranks, re-checks or closes a line, each behind a question that shows the line a
    docs/FEATURES.md:225:- **`Sdlc-Spike`**: a spike's time, kept apart from rework: the change's own `stage: spike`, and after its keys the spikes run on its seed before it existed, `seed=` (how many) and `seed_kept=` (how many appended their
    docs/PROCESS.md:40:  instruct["/sdlc-factory:instruct, at any time<br/>calls: config, instruct<br/>writes: a line of the supervisor ledger"] --> winstruct["WAIT: /sdlc-factory:instruct"]
    docs/REFERENCE.md:1420:| `/sdlc-factory:spike <id>` ends with a yes | its findings appended as one `## From a spike, <day>` section, made into the ignored file when there was none; with the register on GitHub issues the spike is refused |
    docs/REFERENCE.md:1422:| `/sdlc-factory:build <id>` takes it | copied into the seed folder's `notes.md`, added to there, and moved to the same place in the worktree by `open-seed`, which removes the filed ones; a no leaves them. A `(needs a
    docs/REFERENCE.md:3362:  state and the records ledger, never in a tree. `/sdlc-factory:instruct <words>` records one,
    docs/REFERENCE.md:3516:(`/sdlc-factory:spike`) is costed at its end by `sdlc.py branch-figures <branch> --since <time>`,
    plugins/factory/README.md:65:supervisor offers `/sdlc-factory:spike <id>`, to run in a session of your own, and ends its turn;
    plugins/factory/README.md:185:- **`/sdlc-factory:instruct [words]`**: records what you want of the queue (*land 430 alone first*)
    plugins/factory/README.md:189:- **`/sdlc-factory:spike <register id> [question]`**, from the main checkout, in a session of its
    plugins/factory/README.md:1142:context. `/sdlc-factory:instruct <words>` records one. It drafts a short name (*Build the newer
    plugins/factory/README.md:1533:A spike on a seed (`/sdlc-factory:spike`) keeps its state beside them, ignored too, and only its

### Call 83

Command:
    sed -n 160,205p plugins/factory/README.md; git grep -n "sdlc-factory:eval" -- README.md docs/REFERENCE.md docs/CONTRIBUTING.md | head
Exit: 0
Stages: 1 0
Output:
      as one line the supervisor picks by, behind one question that shows it as it will be recorded;
      renames, re-ranks or closes one the same way; with no words, lists the open lines (*Your
      instructions about the queue*, below).
    - **`/sdlc-factory:spike <register id> [question]`**, from the main checkout, in a session of its
      own that you start (with `claude --effort ultracode` when you want its workflows; nothing in the
      plugin turns it on), never the supervisor's. It settles by trying what no one could settle by
      reading, just before a seed's spec: `factory.py spike <id> --begin` makes a throwaway checkout of
      the base branch, `.claude/worktrees/spike-<id>` on `sdlc-spike/<id>` (names no reader of change
      worktrees takes for a change, nor numbering for a number), the session moves in with
      `EnterWorktree`, and works there with Claude Code's own tools, the suite through
      `spike <id> --check`, which holds a gate's weight in the machine's pool. It commits nothing. Its
      one question shows the `## From a spike, <date>` section exactly as the end appends it to the
      seed's filed notes, under a line saying it is what the spike showed and never your decision; the
      yes appends it, the no throws it away, and either way `--end` records the spike's tokens and
      minutes from the transcripts on its branch (`sdlc.py branch-figures`) and removes the checkout
      and its branch (`git branch -d` alone: a branch holding a commit is kept, for you to delete).
      The spec-writer reads the section once the seed is built, and close reports the cost as
      `Sdlc-Spike`'s `seed*` keys. Refused on an open change (whose own `stage: spike` serves), a seed
      `seed` has a folder for, the register on GitHub issues, an agent's session and autopilot; and
      `seed` refuses a seed with a spike standing. A seed whose notes mark a question `(needs a

### Call 84

Command:
    sed -n 205,240p plugins/factory/README.md; grep -n "sdlc-factory:eval\|sdlc-factory:review" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
      before a change's second patch round, on a failure whose pair (the change patched last, the
      change it hit) the train met before, before a change's conflict is resolved a second time, and
      before a red tip is bisected. It answers `CONTINUE` (the rule's own step), `ORDER <change>, …`
      (each change kept after what it `depends_on:`), `PUT BACK <change>` (ejected, `cause`
      `marshal`, back to you under Needs you), `STOP`, or, on a red tip, `FAULT <change>` with whole
      lines of the red output quoted as `EVIDENCE:`, none of them a part of a line or as short as
      `FAIL`, which skips the bisect. The script checks each ruling before it acts on it, records it
      beside the reply, and takes the rule's own step on one it refuses or on no reply. Beside any
      ruling but `STOP`, its `ADD: <change>` lines may name a change that became ready while the train
      ran (604): where `[land] auto` is on, and only in a train you began, the script adds one on top
      only when `land-check`'s own reading finds no signal, its dependencies are in the train or
      closed and `[land] batch` holds; it lands `by=auto joined=mid-train`, never as yours. One with
      a signal is proposed for the next landing instead, in the loop's report and `status`; a change
      you left out at the begin, or one an open instruction names, is never added. A change the
      gate ejected keeps its stack's conflict resolution (`runs/land-resolution`), and its next stack
      replays it with no resolver when the conflict's two sides are the same; one a review or a
      refusal ejected is resolved afresh. A change at least
    415:- **`/sdlc-factory:eval [--limit N]`**: replays the reviewers on the diffs that let real bugs
    420:- **`/sdlc-factory:review [paths…]`**: has the code and security reviewers look at code no change
    424:  put `/sdlc-factory:review` on a `/schedule` routine: it still stops at its approval.

### Call 85

Command:
    sed -n 405,432p plugins/factory/README.md
Exit: 0
Output:
    itself, so neither ever dirties a checkout.

    - **`/sdlc-factory:eval [--limit N]`**: replays the reviewers on the diffs that let real bugs
      through (each `[bug]` with an `Introduced by:`, and each bug a change fixed, from its `Close`
      commit's `Sdlc-Fixes`), as text, read-only, and scores which reviewer raised a `CHANGE:` on each
      bug's paths, against the last eval. Run it before and after changing a reviewer's prompt or
      model: keep the change only if the score holds or rises.
    - **`/sdlc-factory:review [paths…]`**: has the code and security reviewers look at code no change
      touches (your paths; else the `[review] sensitive` paths; else the least recently changed
      files; never a path an open change touches) and writes what they find as proposed `[bug]`
      entries. It files nothing: `/sdlc:bug <report>` files the ones you pick. To run it regularly,
      put `/sdlc-factory:review` on a `/schedule` routine: it still stops at its approval.

    The agents never commit, push or merge, and the run stops if `HEAD` moves; only the landing
    commits, through `sdlc`'s own ship, and pushes, through its close. **Under the factory, no plan
    is read by you in plan mode first**: the builder writes a `plan.md` only if it helps, and your
    approval of the run accepts it unseen. That is the trade this layer makes; the reviewers check the
    build against the spec, and against the plan when there is one.

    ## Rounds that converge

### Call 86

Command:
    git grep -n "one place it commits\|only place it commits\|only the landing commits\|never commits\b" -- README.md docs plugins/factory/README.md | head; grep -n "^### What sdlc reads" -A30 plugins/factory/README.md | grep -n -i "skill\|SKILL_RUNS" | head
Exit: 0
Stages: 0 1 0
Output:
    (Bash completed with no output)

### Call 87

Command:
    grep -n "^### What sdlc reads and writes of the factory's" -A60 plugins/factory/README.md | head -70
Exit: 0
Stages: 0 0
Output:
    2096-  (`TRAIN_STATE`), for a landed change's deploy's way on, whether its `order` names the change
    2097-  (`deploys_of()`, 463), and for `status`'s Train section, each change's state in it
    2098-  (`run_records.train_members()`), whether the marshal added it mid-train (`joined`), a live
    2099-  one's step read from its `runs/land-step.md` (`train_of()`, 524), and each change the train
    2100-  proposed for the next landing, with why (`next`, `run_records.train_next()`, 604); and the
    2101-  train log in the git common dir (`TRAIN_LOG`), for close's split
    2102-  of `ready_wait` by cause (`_ready_split()`, 308).
    2103-- **The supervisor ledger in the git common dir** (`SUPERVISOR_LEDGER`), for `status`'s and the
    2104-  board's *Your instructions* (`instructions()`, 434).
    2105-- **Autopilot's state and run lock in the git common dir** (`AUTOPILOT_STATE`,
    2106-  `AUTOPILOT_RUN_LOCK`) and its run's report folder, `.sdlc/reports/autopilot/<id>/` (its costs,
    2107-  `escalations.md` and `summary.md`), for the board's band (`autopilot_band()`).
    2108-- **A seed group's private folder**, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards
    2109-  (`seed_drafts()`).
    2110-- **The design notes**, at `run_records.py`'s two paths. The ones kept when a seed is filed,
    2111-  `.sdlc/reports/notes/<id>.md` in the main checkout, are core's: the factory's `seed` reads them
    2112-  and its `open-seed` removes them. With the register on GitHub issues they are a comment on the
    2113-  seed's issue instead, which `seed` reads through `sdlc.py entries --notes` and nothing removes.
    2114-  A change's, `.sdlc/reports/notes.md` in its worktree, are written by `open-seed` or by core's
    2115-  `take-notes`, read by the spec-writer, and put back by core's `drop` for each seed the register

### Call 88

Command:
    uv run --quiet --script scripts/sdlc.py accept 616 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
        },
        {
          "name": "The docs name the factory's tune",
          "command": "a=$(tr -s '[:space:]' ' ' < AGENTS.md) && r=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) && m=$(tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md) && printf '%s' \"$a\" | grep -qF '`instruct`, `spike` and `tune`)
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
      "base": "b8a3eb4ef3b872a7381578b13252f4d4114ab424",
      "problems": [],
      "warnings": []
    }

### Call 89

Command:
    git status --short; uv run --quiet --script scripts/sdlc.py accept 616 2>&1 | grep -c '"passed": true'
Exit: 0
Stages: 0 0
Output:
     M AGENTS.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M plugins/factory/MACHINE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
    ?? .sdlc/work/616-factory-tunes-its-settings/
    ?? plugins/factory/scripts/tuning.py
    ?? plugins/factory/skills/tune/
    ?? tests/test_factory_tune.py
    3

### Call 90

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . 2>&1 | tail -5; uv run --group dev pytest -q -p no:randomly -n 1 tests/test_modules.py tests/test_feature_map.py tests/test_surface.py tests/test_factory_tune.py tests/test_skills.py tests/test_factory_docs.py tests/test_nothing_local.py 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    All checks passed!
    176 +     expected = {k for k in _expected_keys() if any(fnmatch.fnmatchcase(k, p) for p in LIGHTENS)}
    177 |     assert {k["key"] for k in out["keys"] if k["guards_review"] is True} == expected
        |

    2 files would be reformatted, 520 files already formatted
    1010 passed in 70.98s (0:01:10)

### Call 91

Command:
    uv run --group dev ruff format --check . 2>&1 | grep "Would reformat"; uv run --group dev ruff format tests/test_factory_tune.py plugins/factory/scripts/tuning.py plugins/factory/scripts/factory.py && git diff --stat
Exit: 0
Output:
    2 files reformatted, 1 file left unchanged
     AGENTS.md                          | 20 ++++++-----
     docs/FEATURES.md                   |  1 +
     docs/PROCESS.md                    |  2 ++
     plugins/factory/MACHINE.md         |  3 ++
     plugins/factory/README.md          | 32 +++++++++++++++--
     plugins/factory/scripts/factory.py | 73 +++++++++++++++++++++++++++++++++++++-
     scripts/retro.py                   |  1 +
     scripts/run_records.py             |  5 +--
     tests/test_modules.py              | 23 ++++++++++--
     tests/test_retro.py                | 14 ++++++++
     tests/test_skills.py               |  5 ++-
     11 files changed, 160 insertions(+), 19 deletions(-)
    [This command modified 2 files you've previously read: tests/test_factory_tune.py, plugins/factory/scripts/tuning.py. Call Read before editing.]

### Call 92

Command:
    grep -n "pinned=True)  # fmt: skip" plugins/factory/scripts/factory.py | head -3; sed -n 15715,15720p plugins/factory/scripts/factory.py
Exit: 0
Output:
    15718:                                 pinned=True)  # fmt: skip
                return emit({"refusals": [why]}, 1)
            flags = [*(["--check"] if check else []), *(["--approved", approved] if approved else [])]
            code, data, said = _sdlc(["setup-commit", *flags, CONFIG_FILE.as_posix()], main,
                                     pinned=True)  # fmt: skip
            if data is None:
                print(said.strip() or "sdlc.py setup-commit printed nothing", file=sys.stderr)

### Call 93

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_tune.py --deselect tests/test_factory_tune.py::test_tune_skill_writes_nothing_before_its_wait 2>&1 | grep -E "^E  +(assert|Assert|AssertionError)|^FAILED|passed|failed" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'figure': 'train sizes', 'value': {'median': 4.0, 'p85': 5}, 'n': 2, 'of': 'changes', ...}
    E       assert ({'median': 4.0, 'p85': 5}, 2) == ({'median': 3, 'p85': 3}, 1)
    E       AssertionError: {'mends': 3, 'causes': {'no-evidence': 1, 'red-run': 1, 'unknown': 1}, 'roles': {'builder': 1, 'code': 1}}
    E       assert 3 == 2
    E       assert {'light.revie...s never used'} == {'light.revie...epth runs it'}
    E           AssertionError: assert (['setup-comm...'), False, {}) == (['setup-comm...o'), True, {})
    FAILED tests/test_factory_tune.py::test_tune_prints_a_key_a_line_and_writes_nothing
    FAILED tests/test_factory_tune.py::test_tune_lists_every_key_once - Assertion...
    FAILED tests/test_factory_tune.py::test_tune_marks_the_keys_that_can_lighten_a_review
    FAILED tests/test_factory_tune.py::test_a_figure_over_too_few_changes_says_few
    FAILED tests/test_factory_tune.py::test_tune_reads_the_newest_thirty_closes
    FAILED tests/test_factory_tune.py::test_tune_counts_each_reviewer_s_kept_and_dropped_lines
    FAILED tests/test_factory_tune.py::test_tune_splits_rounds_by_depth - Asserti...
    FAILED tests/test_factory_tune.py::test_tune_splits_a_role_s_spend_by_model_and_effort
    FAILED tests/test_factory_tune.py::test_tune_reads_the_machine_waits_and_use
    FAILED tests/test_factory_tune.py::test_tune_reads_the_landing_figures - Asse...
    FAILED tests/test_factory_tune.py::test_tune_overall_rows - AssertionError: {...
    FAILED tests/test_factory_tune.py::test_tune_notes_only_what_holds - assert {...
    FAILED tests/test_factory_tune.py::test_tune_commit_names_the_factory_config_alone
    13 failed, 4 passed, 1 deselected in 7.88s

### Call 94

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_tune.py::test_a_figure_is_unmeasured_never_zero tests/test_factory_tune.py::test_tune_refuses_a_config_that_won_t_parse tests/test_factory_tune.py::test_tune_with_no_history_says_why_once tests/test_factory_tune.py::test_tune_skill_writes_nothing_before_its_wait tests/test_retro.py::test_spend_rows_carry_their_effort "tests/test_skills.py::test_every_wait_names_its_preview[sdlc-factory:tune]" 2>&1 | grep -E "^E  +(assert|Assert|AssertionError)|^FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'figure': 'changes that reached the rounds set now', 'value': {'reached': 0, 'rounds': 3}, 'n': 0, 'of': 'changes', ...}
    E           assert ({'reached': 0, 'rounds': 3} is None)
    E       assert 0 == 1
    E       AssertionError: {'', '--commit'}
    E       assert ({'', '--commit'} and {'', '--commit'} <= {'', '--commit --check'}
            from before 454, or one whose session passed no flag), never a default."""
    E       AssertionError: assert [None, None, None, None] == ['high', None, None, None]
    E           AssertionError: sdlc-factory:tune: its preview names no 'diff': "the edit to `.sdlc/factory.toml` with each `dirty` path's, each proposal that lightens a review starting `lightens review:`,"
    E           assert False
    FAILED tests/test_factory_tune.py::test_a_figure_is_unmeasured_never_zero - A...
    FAILED tests/test_factory_tune.py::test_tune_refuses_a_config_that_won_t_parse
    FAILED tests/test_factory_tune.py::test_tune_with_no_history_says_why_once - ...
    FAILED tests/test_factory_tune.py::test_tune_skill_writes_nothing_before_its_wait
    FAILED tests/test_retro.py::test_spend_rows_carry_their_effort - AssertionErr...
    FAILED tests/test_skills.py::test_every_wait_names_its_preview[sdlc-factory:tune]
    6 failed in 1.31s

### Call 95

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_tune.py::test_tune_with_no_history_says_why_once 2>&1 | grep -E "^E " | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'unmeasured'

### Call 96

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_tune.py::test_tune_with_no_history_says_why_once 2>&1 | grep -E "^E " | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert ([{'figure': 'CHANGE lines asked for, dropped and kept, by reviewer', 'value': None, 'n': 0, 'unmeasured': 'no full run...e builder's panel skipped", 'value': None, 'n': 0, 'unmeasured': 'no light run in the window recorded i
    E
    E         Extra items in the left set:
    E         'no factory run in the window ran the spec-writer'

### Call 97

Command:
    git diff --stat && uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q -p no:randomly -n 1 tests/test_factory_tune.py tests/test_skills.py tests/test_retro.py tests/test_modules.py tests/test_feature_map.py tests/test_surface.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
     AGENTS.md                          | 20 ++++++-----
     docs/FEATURES.md                   |  1 +
     docs/PROCESS.md                    |  2 ++
     plugins/factory/MACHINE.md         |  3 ++
     plugins/factory/README.md          | 32 +++++++++++++++--
     plugins/factory/scripts/factory.py | 73 +++++++++++++++++++++++++++++++++++++-
     scripts/retro.py                   |  1 +
     scripts/run_records.py             |  5 +--
     tests/test_modules.py              | 23 ++++++++++--
     tests/test_retro.py                | 14 ++++++++
     tests/test_skills.py               |  5 ++-
     11 files changed, 160 insertions(+), 19 deletions(-)
    All checks passed!
    522 files already formatted
    ...........................................                              [100%]
    1411 passed in 246.29s (0:04:06)

### Call 98

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py tune --commit --check; echo "exit $?"; git -C <path-to-clone> status --porcelain | head -3; git grep -n "report-dir\b.*score\|\`escapes\`, \`report-dir\`\|sweep.*escapes.*report-dir" -- README.md docs plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    {
      "refusals": [
        "tune --commit is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }
    exit 1

### Call 99

Command:
    uv run --quiet --script scripts/sdlc.py vet 2>&1 | grep -i -B1 -A3 "616" | head -20; echo "vet exit ${PIPESTATUS[0]}"
Exit: 0
Output:
    vet exit

### Call 100

Command:
    uv run --quiet --script scripts/sdlc.py vet > /tmp/616-vet.txt 2>&1; echo "exit $?"; grep -c . /tmp/616-vet.txt; grep -i "616\|problem" /tmp/616-vet.txt | head
Exit: 0
Stages: 0 0
Output:
    exit 0
    2
    ■ Problems: 0

### Call 101

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 616
Exit: 1
Output:
    remote-gate-time 0.744 tests/test_nothing_local.py
    remote-gate-time 0.240 tests/test_playbook.py
    remote-gate-time 62.676 tests/test_pr_reading.py
    remote-gate-time 1.245 tests/test_prompts.py
    remote-gate-time 2.100 tests/test_readiness.py
    remote-gate-time 116.741 tests/test_record_pull_request.py
    remote-gate-time 14.202 tests/test_release_lifecycle.py
    remote-gate-time 110.064 tests/test_retro.py
    remote-gate-time 16.634 tests/test_round_gate.py
    remote-gate-time 21.164 tests/test_sdlc.py
    remote-gate-time 14.737 tests/test_surface.py
    remote-gate-time 4.112 tests/test_unrun.py
    remote-gate-time 33.407 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_function_heat.py::test_heat_reads_every_factory_module - AssertionError: ['plugins/factory/scripts/tuning.py']
    FAILED tests/test_windows.py::test_every_script_is_a_windows_script - AssertionError: ['tuning.py']
    FAILED tests/test_windows.py::test_every_factory_script_is_checked_for_windows - AssertionError: SCRIPTS lacks ['tuning.py']
    Remote gate red (red at gate (2): pytest, gate (3): pytest): run 52051882385
    616-factory-tunes-its-settings: the remote gate warns: the gate mirror's Actions budget runs out in about 0.0 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $183 would carry it there

### Call 102

Command:
    grep -n "heat = \|^heat\|import.*heat" tests/test_function_heat.py | head -5; grep -rn "patch_round.py" --include=*.py . | grep -v "^./tests/test_modules.py\|^./plugins/factory/scripts/factory.py" | head; grep -n "patch_round" tests/test_windows.py
Exit: 0
Output:
    18:_spec = importlib.util.spec_from_file_location("sdlc_function_heat_test", SCRIPT)
    19:heat = importlib.util.module_from_spec(_spec)
    plugins/factory/scripts/factory.py:152:    """This module's own names, read when evidence.py, landing.py, train.py, patch_round.py,
    plugins/factory/scripts/factory.py:15574:    naming this whole file; the train is `train.py`'s and the patch round `patch_round.py`'s
    plugins/factory/scripts/factory.py:15609:    """`patch_round.py`, beside this file: the patch round's commands (`patch`, `patch-verdicts`)
    plugins/factory/scripts/factory.py:15614:        "factory_patch_round", Path(__file__).resolve().parent / "patch_round.py"
    plugins/factory/scripts/landing.py:10:readers `patch_round.py`'s (500), each reached as `factory.train.<name>` and
    plugins/factory/scripts/landing.py:17:also calls stays there, and one only `train.py` or `patch_round.py` calls goes there. So
    tests/round_gate.py:55:    "plugins/factory/scripts/patch_round.py": (
    tests/round_gate.py:56:        "tested by test_patch_round.py; the landing's full gate runs the rest"
    tests/test_train.py:6468:    for name in ("train.py", "patch_round.py"):
    tests/test_board.py:4301:    files = ("factory.py", "landing.py", "train.py", "patch_round.py")
    49:    REPO / "plugins" / "factory" / "scripts" / "patch_round.py",

### Call 103

Command:
    sed -n 10,20p tests/test_function_heat.py; grep -n "^FILES" -A25 .sdlc/function-heat.py 2>/dev/null | head -30; sed -n 30,60p tests/test_windows.py; sed -n 40,70p tests/round_gate.py
Exit: 0
Output:
        "scripts/metrics.py": "tested by test_metrics.py",
        "scripts/retro.py": "test_retro.py's trigger; test_land.py only empties a cache of it",
        "plugins/factory/scripts/evidence.py": "tested by test_evidence.py",
        "plugins/factory/scripts/holding.py": "tested by test_holding.py",
        "plugins/factory/scripts/parking.py": "tested by test_factory_park.py",
        "plugins/factory/scripts/machine_pool.py": "tested by test_machine.py and test_gate_queue.py",
        "plugins/factory/scripts/patch_round.py": (
            "tested by test_patch_round.py; the landing's full gate runs the rest"
        ),
        "tests/test_nothing_local.py": "test_land.py borrows its scan; it runs every round itself",
    }


    def left_out(changed: str | None) -> list[str]:
        """The files in `TRIGGERS` none of whose triggers is a line of `changed`, sorted: every one
        when nothing changed, and none when `changed` is None, no `SDLC_CHANGED` at all."""
        if changed is None:
            return []
        paths = set(changed.splitlines())
        return sorted(path for path, triggers in TRIGGERS.items() if paths.isdisjoint(triggers))

### Call 104

Command:
    git grep -n "patch_round.py" -- docs/CONTRIBUTING.md README.md docs/REFERENCE.md .sdlc/*.md | head; uv run --group dev pytest -q -p no:randomly -n 1 tests/test_function_heat.py tests/test_windows.py tests/test_round_gate.py 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    .sdlc/REVIEW.md:70:  (`evidence.py`, `factory.py`, `landing.py`, `patch_round.py`) that judges or parses an agent's
    docs/CONTRIBUTING.md:516:| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    FAILED tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit
    1 failed, 458 passed in 24.79s

### Call 105

Command:
    grep -n "def test_this_repos_rows_stay_under_the_evidence_limit" -A25 tests/test_function_heat.py; uv run --group dev pytest -q -p no:randomly tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit 2>&1 | grep -E "^E " | head -5; sed -n 505,520p docs/CONTRIBUTING.md
Exit: 0
Output:
    166-        cwd=repo, capture_output=True, encoding="utf-8",
    E       assert (20689 + 1) < 20000
    E        +  where 20689 = len('{"name": "scripts/sdlc.py::_findings_from_text", "value": 1000000, "unit": "commits"}\n{"name": "scripts/sdlc.py::_fi...00, "unit": "commits"}\n{"name": "plugins/factory/scripts/tuning.py::_spend_value", "valu
    E        +  and   20000 = retro.EVIDENCE_LIMIT
    | `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry a comment on a holder is
    | `scripts/trackers/` | one module per tracker, loaded by path only when `archive.target` names it |
    | `scripts/metrics.py` | what a change cost, measured at close |
    | `scripts/indicators.py` | what the retrospective's architecture pass counts, from git's output |
    | `docs/RETRO-SCORECARD.md` | the framework `/sdlc:retro` reports against: its pillars, what each metric means and where it comes from; a reference, read by nothing |
    | `templates/` | the shape of a file the plugin writes itself, each time it creates or rewrites one (the change artifacts, direction doc, issue, `inbox.md`, `notes.md`); a host overrides one in `.sdlc/templates/`; one shape, see `AGENTS.md`
    | `guide/` | the process and review guides, read in place from the plugin and never copied; a host's `.sdlc/SDLC.md` and `REVIEW.md` hold only its answers to them; one shape, see `AGENTS.md` |
    | `defaults/` | a doc `/sdlc:setup` copies into a host once, after which the host owns it: the plugin reads it, and a rerun of setup only proposes what a newer default changed (`drift`, against `.sdlc/setup.json`) (the process, review, proj
    | `plugins/factory/` | `sdlc-factory`, a second plugin with its own skills, agents and `factory.py`; its [README](../plugins/factory/README.md) describes it |
    | `plugins/factory/scripts/landing.py` | the factory's landing, its one place that commits, loaded by `factory.py` and reading its names as `factory.<name>`; apart, and listed in `[review] sensitive`, as `closing.py` is |
    | `plugins/factory/scripts/train.py` | the landing train and `resolve`, the code that moves a host's branches, loaded and bound as `landing.py` is and listed in `[review] sensitive` too; it commits nothing |
    | `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    | `plugins/factory/scripts/autopilot.py` | autopilot, its state, its loop, its holds and its budgets, loaded and bound as `landing.py` is and listed in `[review] sensitive` too |
    | `plugins/factory/scripts/run_state.py` | the build loop's one reading, `loop_state()`, which `verdicts` prints, loaded and bound as `landing.py` is |
    | `plugins/factory/scripts/evidence.py` | the evidence check, a reply's `## Evidence` judged against the record of its session's own calls, loaded and bound as `landing.py` is |
    | `plugins/factory/scripts/parking.py` | a busy host's park and `ready`'s list, loaded and bound as `landing.py` is |

### Call 106

Command:
    grep -n "TOP" .sdlc/function-heat.py | head; git grep -n -i "function-heat\|heat indicator" -- docs README.md .sdlc/*.md AGENTS.md tests/test_function_heat.py | grep -i "8\|eight\|top" | head
Exit: 0
Stages: 0 0 0
Output:
    51:TOP = 8
    171:def rank(rows: list[dict], top: int = TOP) -> list[dict]:
    tests/test_function_heat.py:180:    """299: every module split out of `factory.py` stays in the retrospective's heat indicator."""

### Call 107

Command:
    git log --oneline -S"TOP = 8" -- .sdlc/function-heat.py | head -3; git log --oneline -S"TOP = " -- .sdlc/function-heat.py | head -5; grep -n "TOP\b\|top" tests/test_function_heat.py | head
Exit: 0
Stages: 0 0
Output:
    7461f321 Move `landing.py`'s train and patch-round code into modules of their own
    bc7122a0 Retro sees which functions are hotspots
    1:"""This repo's function-level hotspots for the retrospective's architecture pass: which top-level
    72:def test_only_top_level_functions_are_read_with_their_line_ranges():
    115:def test_ranked_by_commits_then_size_and_cut_to_the_top():
    122:    assert [r["name"] for r in heat.rank(rows, top=3)] == ["b", "c", "a"]
    143:    files at its widest numbers, cut to the top, is still under it."""
    152:    by_file = {path: sorted(rows, key=lambda r: -len(r["name"]))[: heat.TOP]
    155:    assert len(text.splitlines()) == 2 * heat.TOP * len(heat.FILES)

### Call 108

Command:
    git show 7461f321 -- .sdlc/function-heat.py | grep -n "^[-+]TOP"
Exit: 0
Stages: 0 0
Output:
    32:-TOP = 10
    33:+TOP = 8

### Call 109

Command:
    sed -n 520,530p docs/CONTRIBUTING.md | cut -c1-80; git grep -n "holding.py\|machine_pool.py" -- docs README.md .sdlc/REVIEW.md .sdlc/SDLC.md .sdlc/config.toml | cut -c1-160 | head
Exit: 0
Stages: 0 0 0
Output:
    | `plugins/factory/scripts/parking.py` | a busy host's park and `ready`'s list,
    | `plugins/factory/scripts/tuning.py` | `tune`'s figures: each `factory.toml` se
    | `plugins/factory/scripts/holding.py` | what a build waits on and the hold, loa
    | `plugins/factory/scripts/machine_pool.py` | the machine's slots, weights, queu
    | `.claude-plugin/` | `plugin.json` and `marketplace.json`: this repo is its own
    | `.sdlc/` | this repo's own config and process docs |
    | `tests/` | pytest; skills are tested as text, the script by loading it by path

    ## Writing a tracker

    A tracker is `scripts/trackers/<name>.py`; adding the file makes `archive.target
    docs/CONTRIBUTING.md:522:| `plugins/factory/scripts/holding.py` | what a build waits on and the hold, loaded and bound as `landing.py` is |
    docs/CONTRIBUTING.md:523:| `plugins/factory/scripts/machine_pool.py` | the machine's slots, weights, queue, holds, readings and pressure, loaded and bound as `l

### Call 110

Command:
    sed -n 1,38p tests/round_gate.py
Exit: 0
Output:
    _LANDING = (
        "plugins/factory/scripts/landing.py",
        "plugins/factory/scripts/train.py",
        "tests/in_process.py",
        "tests/train_driver.py",
    )
    # Each file whose `tmp_path` tests a round leaves out, and the paths that bring them back: the
    # file itself and the code its slow tests cover.
    TRIGGERS: dict[str, tuple[str, ...]] = {
        "tests/test_train.py": ("tests/test_train.py", *_LANDING),
        "tests/test_land.py": ("tests/test_land.py", *_LANDING),
        "tests/test_retro.py": (
            "tests/test_retro.py",
            "scripts/retro.py",
            "scripts/register_file.py",
            "scripts/register_github.py",
            "tests/issue_history.py",
        ),  # fmt: skip
    }
    # What those files import or load that brings none of their tests back, and why. Each is shared

### Call 111

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_function_heat.py tests/test_windows.py tests/test_feature_map.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ................................................                         [100%]
    408 passed in 15.64s

### Call 112

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 616 2>&1 | grep -v "^\.\+ *\[\|remote-gate-time" | tail -25
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 792438d9fa810dc2 141 1
    E
    E       assert '792438d9fa810dc2 141 1\n' in ('792438d9fa810dc2\n', '792438d9fa810dc2 0 1\n')

    /home/<name>/work/<checkout>/tests/test_machine.py:5705: AssertionError
    ----------------------------- Captured stdout call -----------------------------
    a
    c
    ----------------------------- Captured stderr call -----------------------------
    008-reopen-drafts: the machine's slots stayed short for 0.5s, so the command didn't run
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_every_captured_run_leaves_one_stage_line[bash] - AssertionError: 792438d9fa810dc2 141 1

    assert '792438d9fa810dc2 141 1\n' in ('792438d9fa810dc2\n', '792438d9fa810dc2 0 1\n')
    1 failed, 2193 passed, 27 skipped in 394.04s (0:06:34)
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_machine.py::test_every_captured_run_leaves_one_stage_line[bash] - AssertionError: 792438d9fa810dc2 141 1
    Remote gate red (red at gate (1): pytest): run 52052867454
    616-factory-tunes-its-settings: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $184 would carry it there

### Call 113

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_machine.py::test_every_captured_run_leaves_one_stage_line" 2>&1 | tail -2; git diff --stat -- tests/test_machine.py plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.69s

### Call 114

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 616 2>&1 | grep -v "^\.\+ *\[\|remote-gate-time" | tail -12
Exit: 0
Stages: 0 0 0
Output:
    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    616-factory-tunes-its-settings: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $184 would carry it there

## Run 2

Session: 38cfaa9b-09fc-4ede-bf04-0ed022df9816
Task: mend
Replaced: 0189ab60d2cf7324

### Call 1

Command:
    git grep -n "sdlc-factory:spike\|factory:instruct" -- README.md docs plugins/factory/README.md plugins/factory/.claude-plugin .claude-plugin AGENTS.md
Exit: 0
Output:
    AGENTS.md:139:`begin_ranking()`); and `/sdlc-factory:spike`'s throwaway checkout of the base branch, its branch
    docs/FEATURES.md:86:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), recorded through `/sdlc-factory:instruct` and kept
    docs/FEATURES.md:121:- **`/sdlc-factory:spike`**: settles an open seed's question by trying, just before its spec, in a session the person starts (with ultracode on if they choose), moved into a throwaway checkout of the base branch, `.clau
    docs/FEATURES.md:122:- **`/sdlc-factory:instruct`**: records what the person says about the factory's queue as one line of the supervisor ledger, or renames, re-ranks, re-checks or closes a line, each behind a question that shows the line a
    docs/FEATURES.md:225:- **`Sdlc-Spike`**: a spike's time, kept apart from rework: the change's own `stage: spike`, and after its keys the spikes run on its seed before it existed, `seed=` (how many) and `seed_kept=` (how many appended their
    docs/PROCESS.md:26:  seeds -.->|before its spec| fspike["/sdlc-factory:spike, in a session of its own<br/>calls: config, spike<br/>tries it in a throwaway checkout of the base branch"]
    docs/PROCESS.md:27:  fspike --> wfspike["WAIT: /sdlc-factory:spike"]
    docs/PROCESS.md:40:  instruct["/sdlc-factory:instruct, at any time<br/>calls: config, instruct<br/>writes: a line of the supervisor ledger"] --> winstruct["WAIT: /sdlc-factory:instruct"]
    docs/REFERENCE.md:1420:| `/sdlc-factory:spike <id>` ends with a yes | its findings appended as one `## From a spike, <day>` section, made into the ignored file when there was none; with the register on GitHub issues the spike is refused |
    docs/REFERENCE.md:1422:| `/sdlc-factory:build <id>` takes it | copied into the seed folder's `notes.md`, added to there, and moved to the same place in the worktree by `open-seed`, which removes the filed ones; a no leaves them. A `(needs a
    docs/REFERENCE.md:3362:  state and the records ledger, never in a tree. `/sdlc-factory:instruct <words>` records one,
    docs/REFERENCE.md:3516:(`/sdlc-factory:spike`) is costed at its end by `sdlc.py branch-figures <branch> --since <time>`,
    plugins/factory/README.md:65:supervisor offers `/sdlc-factory:spike <id>`, to run in a session of your own, and ends its turn;
    plugins/factory/README.md:185:- **`/sdlc-factory:instruct [words]`**: records what you want of the queue (*land 430 alone first*)
    plugins/factory/README.md:189:- **`/sdlc-factory:spike <register id> [question]`**, from the main checkout, in a session of its
    plugins/factory/README.md:1146:context. `/sdlc-factory:instruct <words>` records one. It drafts a short name (*Build the newer
    plugins/factory/README.md:1537:A spike on a seed (`/sdlc-factory:spike`) keeps its state beside them, ignored too, and only its

### Call 2

Command:
    git grep -n "patch_round.py" -- docs/CONTRIBUTING.md README.md docs/REFERENCE.md .sdlc/*.md
Exit: 0
Output:
    .sdlc/REVIEW.md:70:  (`evidence.py`, `factory.py`, `landing.py`, `patch_round.py`) that judges or parses an agent's
    docs/CONTRIBUTING.md:516:| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |

