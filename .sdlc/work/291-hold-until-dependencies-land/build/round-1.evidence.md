# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5756af30-b70a-427b-833a-fbe93e8141fb
Task: build

### Call 1

Command:
    ls .sdlc/work/291-hold-until-dependencies-land/ && cat .sdlc/work/291-hold-until-dependencies-land/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Verification

    - `./check.sh`: ruff, the format check, the full pytest run and `claude plugin validate --strict`,
      all green.
    - `uv run --group dev pytest -q -n auto tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_board.py tests/test_sdlc.py tests/test_skills.py`:
      every test R1–R14 names passes.
    - `uv run --group dev pytest -q -m portable`: green. The hold writes and `named_paths()` run on
      Windows too.
    - The person's checks:
      - Run `/sdlc-factory:build <register id>` on a seed whose draft names a file an open change edits.
        Healthy: the dialog's first option is `yes, hold until NNN land`, the question names why, and
        choosing it opens the change with no `builder started` line.
      - Then `/sdlc:status` and the board. Healthy: the change sits in Planned or Designing with
        `waits on NNN`. Once that change closes, the line becomes `→ /sdlc-factory:build NNN`.
      - The build skill's cases (`sdlc.py run-cases`), if the person chooses to spend on them.

    ?? .sdlc/work/291-hold-until-dependencies-land/
    65a6a712 Close 289-landing-lands-first-time
    ee8f1adb A landing lands the first time: a stale build meets main before its gate, a fix for each change, and checks that survive a rewrap
    cdc9589c Close 290-spurious-stops-by-cause

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py scripts/*.py && grep -n "^def \|^@command\|^    @command" plugins/factory/scripts/factory.py | grep -n "start\|question\|preview\|closes\|worktrees\|_changed_paths\|def ready\|seeded_intent\|autopilot_running\|STARTS\|cmd_stage\|open_seed\|write_spec\|DIR_RE\|frontmatter\|names_change\|def command\|base\b\|_base\|trunk\|HELD\|PREVIEW" 
Exit: 0
Output:
    280:5762:def cmd_restart(root: Path, ident: str, words: str | None) -> int:
    282:5809:def cli_restart(root: Path, args) -> int:
    290:6249:def _wrapped_end(lines: list[str], start: int, closing: int) -> tuple[int, int | None] | None:
    319:7241:def _land_diff(root: Path, base: str) -> str | None:
    321:7275:def _spec_preview(root: Path, folder: Path) -> str | None:
    322:7284:def _requirements_preview(text: str, path: Path) -> str:
    335:7656:def ready(root: Path) -> list[dict]:
    352:8009:def frontmatter_ids(text: str, key: str) -> list[str]:
    368:8249:def _changed_since(root: Path, base: str, tip: str, kind: str) -> set[str]:
    374:8416:def closes(root: Path, base: str) -> tuple[dict[str, dict], list[dict]]:
    390:8648:def _base_setup(main: Path) -> str | None:
    402:8938:def seed_question(
    403:8974:def _frontmatter_lines(text: str) -> list[str]:
    404:8983:def seed_preview(
    407:9024:def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    408:9092:def _split_frontmatter(text: str) -> tuple[list[str], str] | None:
    410:9109:def seeded_intent(scaffold: str, draft: str, values: dict[str, str], number: str) -> str:
    418:9229:def cmd_open_seed(root: Path, seed: str) -> int:
    420:9334:def cli_open_seed(root: Path, args) -> int:
    443:9725:def _open_change_paths(root: Path, base: str) -> set[str]:

### Call 3

Command:
    sed -n 1440,1760p plugins/factory/scripts/factory.py
Exit: 0
Output:
            # A register id: the seed form, which opens no change before the yes (261 R4).
            return cmd_seed_start(root, args.id, args.purpose)
        return cmd_start(root, args.id, args.purpose)


    def opening(lines: list[str], regex: re.Pattern) -> tuple[int, re.Match] | None:
        """A reply's answer line, `(index, match)`, or None: its first line when that matches;
        otherwise the first line that does, when every line that matches names the same answer, the
        prose before it kept where it stands; otherwise (none, or lines that disagree) no answer. The
        one reader of a verdict or a decision: `board.py` and `sdlc.py` read with copies, pinned by
        a shared table of cases (`tests/fixtures/opening-cases.json`)."""
        if lines and (m := regex.match(lines[0])):
            return 0, m
        found = [(i, m) for i, line in enumerate(lines) if (m := regex.match(line))]
        if found and len({m.group(1) for _, m in found}) == 1:
            return found[0]
        return None


    def read_rounds(

### Call 4

Command:
    sed -n 8930,9100p plugins/factory/scripts/factory.py
Exit: 0
Output:
            out, check, _sensitive(main, base), serving, meta.get("origin") or "self", ids_from,
            setup=setup,
        )  # fmt: skip
        spec = spec_draft.read_text(encoding="utf-8") if tier == 2 else None
        out["preview"] = seed_preview(text, spec, out, check, setup=setup)
        shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if tier == 2 else None,
                 "ids": ids, "setup": setup}  # fmt: skip
        (folder / SEED_SHOWN).write_text(json.dumps(shown) + "\n", encoding="utf-8", newline="\n")
        return emit(out)


    def _split_frontmatter(text: str) -> tuple[list[str], str] | None:
        """`text`'s frontmatter block, its `---` lines included, each with its line ending, and the
        rest, byte for byte; None when it opens with no closed block."""
        lines = text.splitlines(keepends=True)
        if not lines or lines[0].strip() != "---":
            return None
        end = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
        if end is None:
            return None

### Call 5

Command:
    f=plugins/factory/scripts/factory.py; sed -n 535,600p $f; sed -n 1110,1135p $f; sed -n 8005,8030p $f; sed -n 8410,8470p $f; grep -n "^DIR_RE\|^STARTS\|^def find_change\|^def work_rel\|^def main_checkout\|^def _git\b\|^def _git(\|^REASK\|^SPEC_DRAFT\|^def _scaffold\|^def _clock\|^def utc\|^def _stamp\|^def now_\|^RUNS\b\|^def arg(\|^def runs_dir\|^RUNS_DIR\|^PARKED\|^MENDED\|^def vouch\|^def record_" $f
Exit: 0
Output:
    269:STARTS = {
    491:def _git(root: Path, *args: str) -> str | None:
    939:def find_change(root: Path, ident: str) -> tuple[Path | None, str | None]:
    956:def work_rel(root: Path) -> str:
    1253:def record_answer(root: Path, folder: Path, report: Path, decided: str, before: str | None) -> bool:
    1316:def record_directed(root: Path, folder: Path, n: int, ids: list[str]) -> bool:
    4387:def vouched(root: Path, folder: Path, path: Path) -> bool:
    4398:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    4553:def record_closes(root: Path, folder: Path) -> None:
    5138:PARKED = Path("runs") / "parked.md"
    5139:PARKED_RE = re.compile(r"^PARKED: (gate)\s*$")
    5161:def _clock() -> datetime:
    5171:def _stamp_time(stamp: str) -> datetime:
    5175:def _stamp_of(when: datetime) -> str:
    5630:def _scaffold(text: str) -> bool:
    5994:MENDED = Path("runs") / "mended"
    5995:REASK = "reask"
    6176:SPEC_DRAFT = Path("runs") / "spec-draft.md"
    6568:def record_cost(
    8530:def main_checkout(root: Path) -> Path:

### Call 6

Command:
    f=plugins/factory/scripts/factory.py; sed -n 260,285p $f; sed -n 920,975p $f; sed -n 4890,4910p $f; sed -n 5155,5180p $f; sed -n 5590,5680p $f; sed -n 7656,7760p $f
Exit: 0
Output:
    def read_cases_note(folder: Path) -> dict | None:
        """findings.md's `Skill evals:` line, read: whether it `ran`, its `skipped` why, the cases it
        lists as `failed`, `environment` and `passed_on_rerun`, and its `run` folder. None without
        the line."""
        path = folder / "findings.md"
        for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
            if line.startswith("## "):
                break
            m = CASES_RE.match(line.strip())
            if not m:
                continue
            out: dict = {"ran": m.group(1) == "ran", "skipped": None, "run": None,
                         **{k: [] for k in CASES_NOTE_LISTS.values()}}  # fmt: skip
            if not out["ran"]:
                return {**out, "skipped": m.group(2).strip() or "no reason given"}
            for part in m.group(2).split("; ")[1:]:
                word, _, rest = part.partition(": ")
                if word == "run":

### Call 7

Command:
    grep -n "def needs_of\|def column\|def _change_lines\|def cmd_status\|def seen_stage\|def names_change\|depends_on\|factory_records\.\(\w*\)" scripts/sdlc.py | head -60; grep -n "def next_step\|def _next\|next_step\|def card\|depends_on\|\"held\"\|waits" scripts/board.py | head -40
Exit: 0
Output:
    8900:    if (path / factory_records.DECISION_FILE).exists():
    8982:    "factory.md": lambda parts, path: (path / factory_records.DECISION_FILE).exists(),
    9013:    `decisions`, a factory run's open ledger lines (`factory_records.open_ledger()`, 254),
    9037:        "decisions": factory_records.open_ledger(path),
    9241:    (`factory_records.open_ledger()`), which the script reads itself so the skill can't leave a
    9262:        [d["id"] for d in factory_records.open_ledger(path)["assumed"]], changed,
    9322:    assumed = factory_records.open_ledger(path)["assumed"]
    10063:            "depends_on",
    11824:def _change_lines(rec: dict, a: dict) -> list[str]:
    12085:            factory_records.read_stop(Path(root, rec["dir"])) if rec["stage"] == "build" else None
    383:        "stage": None, "title": "", "artifacts": [], "open_questions": 0, "depends_on": [],
    397:        "depends_on": [f"{d:03d}" for d in rec["depends_on"]],
    660:    a train (`k of n`) and what it waits on there (`wait`), the current step's time against the
    691:    # The change it waits on by its number, as a card names a change.
    692:    waits = re.sub(r"\b(\d{3,})-[a-z0-9][a-z0-9-]*", r"\1", rec["waits"] or "")
    697:        "wait": f"waiting to {waits}" if step == "wait" and waits else None,
    831:    a decision that still waits named before it), a ship by hand under way (at its question, the
    841:    # (the record names `resolve`, no stop): the person waits, or lands it again if its session
    896:        # A change in a train waiting its turn: what it waits on, never the step it last finished.
    910:            # A stop its supervisor is mending (233): the person waits, unless its session ended.

### Call 8

Command:
    sed -n 960,1040p scripts/sdlc.py; sed -n 5830,5970p scripts/sdlc.py; sed -n 11820,11900p scripts/sdlc.py
Exit: 0
Output:
        mark = "  (dropped)" if rec.get("kind") == "dropped" else ""
        if not mark and rec.get("behind") and not rec.get("needs"):
            mark = f"  (behind {a.get('trunk')} by {rec['behind']}: rebase and ship again)"
        return f"    {rec['id']}  {rec['slug']:<28} → /sdlc:close {rec['id']}{mark}"


    def print_status(a: dict) -> None:
        print(f"{a['work']} — {len(a['open'])} open, {len(a['changes'])} total   today: {a['today']}")

        states = _by_state(a)
        # The `~` legend once, after the last section that showed one.
        tildes = [k for k, (recs, _) in states.items() if any(r["unfilled"] for r in recs)]
        for key, label in STATUS_STATES:
            recs, closing = states[key]
            print(f"\n■ {label}: {len(recs) + len(closing)}")
            for rec in recs:
                for line in _change_lines(rec, a):
                    print(line)
            for rec in closing:
                print(_close_line(rec, a))

### Call 9

Command:
    grep -n '"opened_by"\]\|rec\["opened_by"\]\|\["open"\]\|a\["ready"\]\|"ready": \[' scripts/sdlc.py | head -30
Exit: 0
Output:
    1079:    rec["opened_by"] = opened_by[0] if opened_by == list(OPENED_BY) else None
    1363:    out["open"] = [e["id"] for e in out["entries"] if e["disposition"] == "open"]
    3003:    return 1 if found["problems"] or found["open"] else 0
    4414:    unanswered = found["open"] + found["fix"]
    6850:        open_ids = [f"{r['id']}-{r['slug']}" for r in analyze(home)["open"]]
    6851:    out["open"] = open_ids
    11537:    for rec in analyze(home)["open"]:
    11814:    for rec in a["open"]:
    11933:    if bugs and bugs["open"]:
    12052:        found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    12061:    a["ready"] = ready_to_close(root) + held_by_rebase(home)
    12074:    for rec in a["open"] + a["ready"]:
    12079:    for rec in a["open"]:
    12126:    for rec in a["ready"]:
    12139:    open_ids = [f"{r['id']}-{r['slug']}" for r in a["open"]]
    12147:    a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    12149:    fixing = {f for r in a["open"] for f in r.get("fixes") or []}

### Call 10

Command:
    sed -n 12030,12175p scripts/sdlc.py; grep -n "^def analyze\|^def ready_to_close\|^def held_by_rebase" scripts/sdlc.py
Exit: 0
Output:
        "vet",
        "vet the change folders against each one's tier and stage",
        arg("--strict", action="store_true", help="exit 1 if any problem is found"),
    )
    def cli_vet(root: Path, home: Path, args) -> int:
        a = analyze(root)
        print(f"■ Problems: {len(a['problems'])}")
        for pr in a["problems"]:
            print(f"    ⚠  {pr['dir']}: {pr['detail']}")
        if not a["problems"]:
            print("    none ✅")
        return 1 if (args.strict and a["problems"]) else 0


    def main() -> int:
        _utf8_streams()
        ap = _parser(
    1903:def analyze(root: Path, today: date | None = None) -> dict:
    4988:def ready_to_close(root: Path) -> list[dict]:
    5009:def held_by_rebase(root: Path) -> list[dict]:

### Call 11

Command:
    sed -n 1903,1990p scripts/sdlc.py; sed -n 4988,5040p scripts/sdlc.py
Exit: 0
Output:
            if kind in ("shipped", "dropped"):
                out.append(
                    {"id": m.group(1), "slug": m.group(2), "branch": branch, "worktree": str(tree),
                     "kind": kind}
                )  # fmt: skip
        return out


    def behind_trunk(main: Path, branch: str, trunk: str | None) -> int | None:
        """How many of the base branch's commits `branch` lacks; None when either isn't a local
        branch. 0 is close's precondition, the base an ancestor of the branch, so a fast-forward is
        possible. Status shows anything else, and ship stops on it, before the gate and the review run
        on a base that close would refuse."""
        if not trunk:
            return None
        out = _git(main, "rev-list", "--count", f"refs/heads/{branch}..refs/heads/{trunk}")
        return int(out) if out and out.isdigit() else None


    # An open change nothing has touched for this long is quiet: no session is likely on it, so the

### Call 12

Command:
    grep -n '"open":' scripts/sdlc.py | head; sed -n 370,420p scripts/board.py; grep -n "def \|\"plan\"\|/sdlc:spec\|plan mode" scripts/board.py | sed -n 1,200p | grep -n "plan\|next\|def card\|def _card\|def state\|def cards" 
Exit: 0
Output:
            # Opened with no person's yes (216): the page marks autopilot's.
            "opened_by": rec.get("opened_by"),
        }  # fmt: skip
        if entry["mode"] == "manual" or rec["stage"] == "test":
            # The record a gate run by hand left (`sdlc.py gate`); a factory run's gate is its own
            # while it builds, and at `test` the hand gate clears the approver's `gate` reasons.
            entry["gate"] = read(
                sdlc.factory_records.HAND_GATE.as_posix(),
                lambda: sdlc.hand_gate(folder, home, trunk),
    1:142:def state(root: Path) -> dict:
    17:455:            entry["progress"]["plan"] = read(
    18:485:def _plan_named(text: str) -> list[str]:
    19:504:def _plan_hint(entry: dict, folder: Path, home: Path, trunk: str | None) -> dict | None:
    24:627:        "plan": None,
    26:651:        "fraction": None, "samples": None, "plan": None,
    28:701:        "samples": found["samples"] if fraction is not None else None, "plan": None,
    32:825:def next_action(entry: dict) -> str:
    33:938:    if stage == "plan":
    34:939:        return "/sdlc:spec" if tier == 2 else "plan mode, then build it"
    35:941:        return "plan mode, then build it"

### Call 13

Command:
    sed -n 142,260p scripts/board.py; sed -n 420,485p scripts/board.py; sed -n 825,950p scripts/board.py
Exit: 0
Output:
        if entry.get("decision") and stage == "test":
            return "/sdlc:ship, or /sdlc-factory:land with the others ready"
        if entry["mode"] == "factory" and stage in ("design", "build") and entry.get("built"):
            return "the factory is building it: wait for its decision"
        gate = entry.get("gate")
        if gate and gate["current"] and gate["verdict"] == "FAIL":
            return f"the gate is red: read build/gate.md, fix it, then sdlc.py gate {entry['id']}"
        if stage == "plan":
            return "/sdlc:spec" if tier == 2 else "plan mode, then build it"
        if stage == "design":
            return "plan mode, then build it"
        if stage == "build":
            return "build it, then /sdlc:ship"
        return "/sdlc:ship"


    def file_at(root: Path, change: str, rel: str) -> Path | None:
        """The file `rel` of the folder of change `change`, one the board shows, or None: a path that
        leaves the folder, by `..`, by being absolute or through a link, is never served."""
        if not change or not rel or Path(rel).is_absolute() or ".." in Path(rel).parts:

### Call 14

Command:
    grep -n "^[A-Z_]* = Path\|^def specifying\|^def mending\|^def park(" scripts/factory_records.py | head -30; grep -n "def test_.*one_name\|def test_.*same_name\|SPECIFYING\|STOPPED ==\|factory_records.STOPPED\|records.STOPPED" tests/test_modules.py | head -20
Exit: 0
Output:
    58:MENDED = Path("runs") / "mended"
    60:MEND_CAUSES = Path("runs") / "mend-causes"
    65:BUILDER_SESSIONS = Path("runs") / "builder.sessions"
    69:SPEC_SESSIONS = Path("runs") / "spec-writer.sessions"
    70:SPEC_DRAFT = Path("runs") / "spec-draft.md"
    124:STOPPED = Path("runs") / "stopped.md"
    130:STEP = Path("runs") / "step.md"
    148:PARKED = Path("runs") / "parked.md"
    165:LAND_STEP = Path("runs") / "land-step.md"
    177:LAND_TIMES = Path("runs") / "land-times.jsonl"
    178:COSTS = Path("runs") / "costs.jsonl"
    183:EJECTIONS = Path("runs") / "ejections.jsonl"
    188:LAND_TRAIN = Path("runs") / "land-train.md"
    190:LAND_ACCEPT = Path("build") / "land-accept.md"
    280:def park(folder: Path, minutes: int) -> dict | None:
    293:def mending(folder: Path) -> dict | None:
    413:def specifying(folder: Path) -> bool:
    1256:HAND_GATE = Path("build") / "gate.md"
    1411:TERMS_FILE = Path(".sdlc", "terms.local")
    1423:REPORTS = Path(".sdlc") / "reports"

### Call 15

Command:
    sed -n 1,60p scripts/factory_records.py; sed -n 405,425p scripts/factory_records.py; grep -n "PARKED\|SPEC_DRAFT\|def test_" tests/test_modules.py | head -60
Exit: 0
Output:
    783:def test_the_seed_reader_is_a_pinned_copy(tmp_path) -> None:
    827:def test_every_shared_name_is_the_factorys() -> None:
    868:def test_sub_lines_is_the_factorys(lines) -> None:
    876:def test_reconsider_section_is_the_factorys(text) -> None:
    900:    "PARKED: gate\nROUND: 1\nRESOURCE: staging db\nHOLDER: 219-other\n"
    903:    "PARKED: gate\nROUND: \nRESOURCE: x\nHOLDER: y\nSINCE: 2026-11-21T15:00:00Z\n"
    905:    "PARKED: review\nROUND: 1\n",
    906:    "PARKED: gate\nROUND: 1\nRESOURCE: x\n",
    912:def test_both_park_readers_read_a_record_alike(text) -> None:
    919:def test_park_records_read_back_what_the_factory_writes() -> None:
    930:def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    946:def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    960:def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:
    971:def test_spec_sessions_is_the_spec_writers_file() -> None:
    981:def test_look_seen_is_the_decide_skills_answer() -> None:
    1001:def test_preview_cut_is_a_pinned_copy() -> None:
    1009:def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    1034:def test_the_exit_rule_is_one_rule() -> None:
    1066:def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
    1098:def test_agents_md_names_every_state_write_and_factory_read() -> None:

### Call 16

Command:
    sed -n 480,560p tests/test_modules.py; sed -n 686,745p tests/test_modules.py; sed -n 827,870p tests/test_modules.py; sed -n 1,60p tests/test_modules.py | grep -n "import\|^[A-Z]\|def \|load"
Exit: 0
Output:
    def test_sub_lines_is_the_factorys(lines) -> None:
        """254 R9: core's `sub_lines()` is a copy of `factory.py`'s, reading every run alike."""
        records = _load("factory_records_sub_lines", RECORDS_PY)
    2:in `plugins/factory/scripts/landing.py`, each loaded by path and bound to a live view of its
    5:falls, and that neither module does anything while it loads."""
    7:from __future__ import annotations
    9:import ast
    10:import importlib.util
    11:import json
    12:import re
    13:from pathlib import Path
    15:import pytest
    19:ROOT = Path(__file__).resolve().parents[1]
    20:SDLC_PY = ROOT / "scripts" / "sdlc.py"
    21:CLOSING_PY = ROOT / "scripts" / "closing.py"
    22:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    23:LANDING_PY = ROOT / "plugins" / "factory" / "scripts" / "landing.py"
    24:RUN_STATE_PY = ROOT / "plugins" / "factory" / "scripts" / "run_state.py"
    25:AUTOPILOT_PY = ROOT / "plugins" / "factory" / "scripts" / "autopilot.py"
    28:CLOSING_NAMES = {

### Call 17

Command:
    wc -l tests/test_factory.py tests/test_factory_seed.py tests/test_board.py tests/test_sdlc.py; grep -n "^def [a-z_]*(\|^@pytest.fixture" tests/test_factory.py | head -60; grep -n "def test_start\|cmd_start(" tests/test_factory.py | head -30
Exit: 0
Output:
    wc: tests/test_factory.py: open: No such file or directory
        1263 tests/test_factory_seed.py
        4264 tests/test_board.py
        3471 tests/test_sdlc.py
        8998 total
    ugrep: warning: tests/test_factory.py: No such file or directory
    ugrep: warning: tests/test_factory.py: No such file or directory

### Call 18

Command:
    ls tests/ | head -80; grep -ln "def test_.*start" tests/*.py
Exit: 0
Output:
    tests/test_defaults.py
    tests/test_board.py
    tests/test_factory_depth.py
    tests/test_evals.py
    tests/test_factory_gate.py
    tests/test_factory_decisions.py
    tests/test_factory_ui.py
    tests/test_factory_loop.py
    tests/test_factory_seed.py
    tests/test_factory_agent.py
    tests/test_hand_gate.py
    tests/test_indicators.py
    tests/test_factory_park.py
    tests/test_sdlc.py
    tests/test_ship_rounds.py
    tests/test_metrics.py
    tests/test_train.py
    tests/test_skills.py
    tests/test_retro.py
    tests/test_update.py

### Call 19

Command:
    sed -n 1,80p tests/test_suite_shape.py; sed -n 1,120p tests/factory_helpers.py
Exit: 0
Output:
    def _build_report(root: Path, n: int, *lines: str) -> None:
        folder = root / ".sdlc" / "work" / NAME / "build"
        folder.mkdir(parents=True, exist_ok=True)
        text = "Built slice 1.\n" + "".join(lines) + EVIDENCE
        (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
        _recorded(folder / f"round-{n}.md")


    def said_calls(text: str) -> list[dict]:
        """The calls a reply's `## Evidence` says its session ran: each `$ ` line, with the `exit:`
        typed after it before the next one (0 when none). What a test's stand-in session ran, given
        to `agent` as its stream's calls or written as the reply's record (`_recorded()`)."""
        lines = text.splitlines()
        if "## Evidence" not in [line.strip() for line in lines]:
            return []
        calls: list[dict] = []
        for line in lines[[line.strip() for line in lines].index("## Evidence") + 1 :]:
            if line.lstrip().startswith("$ "):

### Call 20

Command:
    grep -ln "cmd_start\b\|cmd_start(" tests/*.py; grep -n "cmd_start(" tests/test_factory_agent.py | head -5; grep -n "^def \|^@pytest.fixture\|cmd_open_seed\|cmd_seed_start" tests/test_factory_seed.py | head -80
Exit: 0
Output:
    965:    code, out = _run(capsys, factory.cmd_open_seed, root, ids[0])
    977:def test_open_seed_refuses_a_setup_or_group_changed_since_shown(
    987:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    995:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1001:def test_open_seed_refuses_a_group_member_taken_since_shown(tmp_path, capsys, monkeypatch) -> None:
    1008:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1014:def _setup(marker: Path, tail: str = "") -> str:
    1021:def test_worktree_setup_runs_once_after_new_and_never_before_the_yes(
    1039:        factory.cmd_open_seed(root, IDEA)
    1048:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1061:        factory.cmd_open_seed(root, IDEA)
    1065:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1071:def test_a_failed_worktree_setup_is_reported_not_a_stop(tmp_path, capsys, monkeypatch) -> None:
    1077:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1088:def test_open_seed_refuses_under_autopilot(tmp_path, capsys, monkeypatch) -> None:
    1096:        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1108:def test_nothing_public_before_the_yes(tmp_path, capsys, monkeypatch, gh) -> None:
    1123:    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    1131:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1139:def test_seed_copies_are_autopilots(tmp_path) -> None:

### Call 21

Command:
    sed -n 1,124p tests/test_factory_seed.py; sed -n 360,410p tests/test_factory_seed.py; sed -n 485,760p tests/test_factory_seed.py
Exit: 0
Output:
        return tree, tree / ".sdlc" / "work" / name


    @needs_uv
    def test_open_seed_writes_the_approved_intent(tmp_path, capsys, monkeypatch) -> None:
        """R7: `open-seed` runs `new` and writes the draft as the change's `intent.md`: `new`'s
        frontmatter with the approved lines set, the body byte for byte, the heading numbered."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 1, FILED)
        draft = (folder / "intent.md").read_text(encoding="utf-8")
        code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
        assert code == 0 and out["refusals"] == [], out
        name = out["change"]
        number = name.split("-")[0]
        assert name.endswith("-keep-drafts")
        tree, change = _change_of(root, name)
        assert Path(out["worktree"]).resolve() == tree.resolve()
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert text.startswith(f"---\nid: {number}\nslug: keep-drafts\ntier: 1\n"), text
        meta = factory.frontmatter(text)
        assert (meta["idea"], meta["closes"], meta["serves"], meta["origin"]) == (

### Call 22

Command:
    wc -l plugins/factory/skills/build/*.md && cat plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    Output too large (51.4KB). Full output saved to: <home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-291-hold-until-dependencies-land/5756af30-b70a-427b-833a-fbe93e8141fb/tool-results/bw0t6x7ok.txt

    Preview (first 2KB):
         752 plugins/factory/skills/build/SKILL.md
    ---
    name: build
    description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in the change's worktree, reviewers check it
    argument-hint: "[NNN — the change to add, or one or more register ids (YYYY-MM-DD-N …) — the seeds to open and build as one change]"
    allowed-tools:
      - Read
      - Write
      - Edit
      - AskUserQuestion
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh *)'
    ...
    </persisted-output>

### Call 23

Command:
    grep -n "^#\|open-seed\|write-spec\|stage <NNN> design\|stage .* design\|yes, <words>\|yes, " plugins/factory/skills/build/SKILL.md | head -80
Exit: 0
Output:
    244:## A seed — opened and built behind the one question
    252:issue, commit or number before the yes: `open-seed` does all of that after it.
    273:and its `yes, for the factory`.
    313:with the ids and the setup command: `open-seed` refuses when any changed after it. Then show,
    327:are the only files this session writes before the yes, both in the seed folder, both deciding
    335:## Step 2 — WAIT for explicit approval
    360:A typed `yes, <words>` to it is a yes with the person's direction for the builder.
    368:yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed
    388:## Step 3 — Run it
    393:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
    409:below as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s `head`
    416:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec <NNN> && \
    417:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design && \
    421:`write-spec` copies `runs/spec-draft.md` exactly as shown, byte for byte, and refuses, writing
    424:rerun after the spec was copied), run only the moves still owed: no `write-spec`, `stage design`
    602:     `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the moves still owed
    697:### Words for a running change
    710:restart's `yes, <words>`.
    712:## Step 4 — Report it ready to land
    746:## Out of scope

### Call 24

Command:
    sed -n 1,31p plugins/factory/skills/build/SKILL.md; sed -n 173,440p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    `write-spec` copies `runs/spec-draft.md` exactly as shown, byte for byte, and refuses, writing
    nothing, with no draft, off a Tier 2 at `stage: plan`, or once `spec.md` is no longer its scaffold;
    a refusal stops the change, reported. On an upgraded run whose `verdicts` said `written` true (a
    rerun after the spec was copied), run only the moves still owed: no `write-spec`, `stage design`
    only while the change is at `stage: plan`, then `stage build`. Then strike the open questions the spec resolved in
    `intent.md` with `Edit` (`- ~~Question?~~ Resolved: ...`). Without a spec draft, run only the
    last `stage`. With a `restart`, run `restart` in place of both: it writes
    `build/round-<R>.restart.md`, renames `decision.md` to `decision-<n>.md` and sets `stage: build`,
    in that order, and a rerun finishes one cut short. When the yes came with words, first write them
    at the end of `decisions.md` (`Write` it with a `# Decisions` heading first when it doesn't exist)
    as `- [x] R<n> (person, restart): <their words, as they gave them>`, `<n>` one past the highest
    `R` there, and pass `--words R<n>`; without words, leave `--words` out. The words never go on the
    command line, only their id.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart <NNN> --words <R1>
    ```

    Then go to step 2: `verdicts` names `build` at round `<R>`. **On a rerun whose `start` gave a
    `parked` with `expired` true,** clear that park after the yes and before the first `verdicts`, so

### Call 25

Command:
    grep -rn "COMMANDS\b\|@command\|command table\|factory/README" tests/*.py | grep -v "^tests/test_sdlc.py.*COMMANDS\[" | head -20; grep -n "calls:" docs/PROCESS.md | head; grep -n "sdlc-factory:build" docs/PROCESS.md | head
Exit: 0
Output:
    tests/test_surface.py:146:    assert sorted(found) == sorted(loaded.COMMANDS)
    tests/test_surface.py:148:    assert sorted(core) == sorted(sdlc.COMMANDS)
    tests/test_surface.py:206:@command("one", "reads by name")
    tests/test_surface.py:213:@command("two", "writes, and reads by get")
    tests/test_surface.py:226:@command("three", "reaches a method")
    tests/test_surface.py:283:    monkeypatch.setitem(sdlc.COMMANDS, "made-up", None)
    tests/test_surface.py:448:        "".join(f'@command("{c}", "about")\ndef f(): ...\n' for c in commands), encoding="utf-8"
    19:  update["/sdlc:update, when a session says a release is out<br/>calls: config, update<br/>runs: claude plugin update, per install"] --> wupdate["WAIT: /sdlc:update"]
    21:  setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, record, reset, vet<br/>writes: .sdlc/config.toml, the process and review docs"]
    23:  uninstall["/sdlc:uninstall<br/>calls: config, uninstall<br/>removes what setup wrote"] --> wuninstall["WAIT: /sdlc:uninstall"]
    25:  intent["/sdlc:intent<br/>calls: config, status, next, lookup, groups, nits, new, sync"]
    28:  plan -->|Tier 2| spec["/sdlc:spec<br/>calls: config, vet, lookup, nits, status, sync"]
    29:  plan -->|Tier 2, factory| fspec["/sdlc-factory:spec<br/>calls: config, start, fresh, agent, write-spec, stage"]
    36:  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage<br/>builder, reviewers, arbiter and approver in rounds"]
    41:  test -->|factory decisions| decide["/sdlc-factory:decide<br/>calls: config, ask<br/>writes: decisions.md"]
    43:  test --> ship["/sdlc:ship, stage: ship<br/>calls: config, preflight, vet, findings, base, resolve, ship, next-entry, sync<br/>checks: the gate, acceptance checks, review passes"]
    46:  test -->|factory batch| land["/sdlc-factory:land<br/>calls: config, train, land-check, accept, cases, sdlc-path<br/>ships and closes each change in a train, the gate at its tip"]
    36:  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage<br/>builder, reviewers, arbiter and approver in rounds"]
    37:  fbuild --> wfbuild["WAIT: /sdlc-factory:build"]
    100:  seeds --> next["the next /sdlc:intent, or /sdlc-factory:build with the factory on"]

### Call 26

Command:
    sed -n 150,175p tests/test_registry.py; grep -n "open-seed" plugins/factory/README.md docs/*.md | head
Exit: 0
Output:
        assert not unknown, f"HELP_ORDER names unregistered commands: {unknown}"
        listed = list(mod._parser("d", False)._subparsers._group_actions[0].choices)
        rest = [n for n in mod.COMMANDS if n not in order]
        assert listed == [n for n in order] + rest


    def _source(path: Path, name: str) -> str:
        node = _top(_tree(path), name)
        if ast.get_docstring(node) is not None and isinstance(node, ast.FunctionDef):
            node.body = node.body[1:]
        return ast.unparse(node)

    plugins/factory/README.md:38:`open-seed` makes the change through `sdlc.py new` (its worktree, branch and issue), runs that
    plugins/factory/README.md:592:git, and `open-seed` moves what the change keeps into it:
    plugins/factory/README.md:604:  shown                         the hashes of the drafts start showed, which open-seed checks
    plugins/factory/README.md:605:  opened                        the change open-seed made, written as soon as new made it, so a
    plugins/factory/README.md:872:through one function (`_run_check()`), the only places it runs a host's command (but for `open-seed`, which runs
    plugins/factory/README.md:879:(`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    docs/PROCESS.md:36:  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage<br/>builder, reviewers, arbiter and approver in rounds"]
    docs/REFERENCE.md:859:spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card

### Call 27

Command:
    grep -n "change_root(" plugins/factory/scripts/factory.py | head; grep -n "^HELP_ORDER" -A12 plugins/factory/scripts/factory.py; grep -n "calls\b\|calls:" tests/test_feature_map.py | head; grep -n "^CLOSE_PREFIX\|^DROP_PREFIX" plugins/factory/scripts/factory.py
Exit: 0
Output:
    80:(`change_root()`).
    566:def change_root(root: Path, ident: str) -> Path:
    941:    change's own worktree (`change_root()` finds it from the main checkout), so its agents do."""
    9973:        root = change_root(root, ident)
    195:HELP_ORDER = (
    196-    "config", "start", "seed", "open-seed", "fresh", "verdicts", "decisions", "ask", "carry",
    197-    "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "restart",
    198-    "upgrade", "move",
    199-    "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    200-    "cases", "land-fix", "ready", "escapes", "report-dir", "score", "slice", "answer", "autopilot",
    201-)  # fmt: skip
    202-
    203-
    204-# The change-folder names `sdlc.py` gives: three digits at least, then the slug.
    205-DIR_RE = re.compile(r"^(\d{3,})-([a-z0-9][a-z0-9-]*)$")
    206-# A conflict marker as git writes it, a whole line: never a run of the signs quoted mid-line, as
    207-# a check like this one, or a register naming it, holds. A copy of `sdlc.py`'s, pinned by a test.
    314:    """187 R11: nothing calls a command, agent, task or file by the name it no longer has, in code
    8340:CLOSE_PREFIX = "Close "

### Call 28

Command:
    sed -n 9955,9981p plugins/factory/scripts/factory.py; grep -n "^def _on_board\|^def _entry" -A25 scripts/board.py | head -60; grep -n "^def \|^@pytest.fixture" tests/test_board.py | head -40
Exit: 0
Output:
    330:def test_the_cost_is_summed_as_the_factory_sums_it(repo) -> None:
    368:def _stopped_run(root: Path, name: str = "013-draft-escapes", stage: str = "build") -> Path:
    392:def test_a_stopped_run_needs_the_person(repo) -> None:
    405:def test_an_unreadable_stop_record_is_a_stop_as_in_status(repo) -> None:
    419:def test_the_stop_record_says_why_and_reads_as_before(tmp_path) -> None:
    437:def test_a_long_next_step_wraps_inside_its_card() -> None:
    446:def test_a_stop_hides_the_step_track_as_it_always_has(repo) -> None:
    464:def test_a_stop_record_counts_only_at_build(repo) -> None:
    483:def test_a_resumed_run_goes_back_to_build(repo) -> None:
    493:def test_the_factory_parsing_is_a_pinned_copy() -> None:
    507:def test_the_boards_opening_is_a_pinned_copy() -> None:
    523:def test_the_board_reads_a_verdict_and_a_decision_after_prose(tmp_path) -> None:
    546:def test_a_change_s_issue_link_is_built_from_the_remote_only_when_github_numbers_it(
    562:@pytest.fixture
    563:def served(repo):
    574:def _get(url: str, method: str = "GET", headers: dict | None = None) -> tuple[int, bytes, dict]:
    584:def test_the_board_answers_three_gets_and_nothing_else(served) -> None:
    605:def test_file_never_leaves_an_open_change_s_folder(served) -> None:
    634:def test_the_board_writes_nothing(served) -> None:
    669:def test_a_second_board_reports_the_first_and_anything_else_is_refused(served, capsys) -> None:

### Call 29

Command:
    sed -n 60,216p tests/test_board.py; grep -n "PRECEDENCE\|BOTH =" tests/test_board.py | head -5
Exit: 0
Output:
        folder = _change(tree, name, tier, stage, name.split("-", 1)[1])
        if factory:
            _write(folder / "runs" / "builder.sessions", "s-9\n")
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", f"wip {name[:3]}")
        for rel in commit:
            _write(tree / rel, "changed\n")
        if commit:
            _git(tree, "add", "-A")
            _git(tree, "commit", "-q", "-m", "build")
        for rel in dirty:
            _write(tree / rel, "edited\n")
        return folder


    @pytest.mark.portable
    1358:PRECEDENCE = [
    1415:BOTH = {
    1456:    [(PRECEDENCE[i], PRECEDENCE[j]) for i in range(len(PRECEDENCE))
    1457:     for j in range(i, len(PRECEDENCE))],

### Call 30

Command:
    sed -n 1340,1480p tests/test_board.py
Exit: 0
Output:
        """Rounds 1 and 2 of 098 each found one more pair of states `next_action()` put in the
        wrong order: every pair that can overlap is pinned here, by the full text of its step."""
        entry = _in_states(high[1], low[1])
        if entry is None:
            pytest.skip(f"{high[0]} and {low[0]} set different stages")
        one = [k for k in ("progress", "shipping") if k in high[1] and k in low[1]]
        if high is not low and one:
            pytest.skip(f"{high[0]} and {low[0]} are two readings of one record")
        assert board.next_action(entry) == BOTH.get((high[0], low[0]), high[2])


    @pytest.mark.portable
    def test_a_card_with_a_problem_and_a_decision_names_both(repo) -> None:
        """2026-11-17-57: a `build` card with a reply that won't read and a blocking decision says
        the decision waits too, never only the problem."""
        four = _cards(repo)["004-draft-purge"]
        assert four["problems"] and four["needs"][-1] == "decide D1", four["needs"]
        assert four["next"] == (
            "decide D1 in the session running /sdlc-factory:build 004 (rerun it if that session "
            "ended), and fix what its problems name"

### Call 31

Command:
    sed -n 976,992p plugins/factory/scripts/factory.py; sed -n 8330,8345p plugins/factory/scripts/factory.py; grep -n "def _git_z" -A12 plugins/factory/scripts/factory.py; grep -n "^def record_closes" -A22 plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    4556-    value = _working_closes(folder)
    4557-    if value is not None and value not in recorded_closes(folder):
    4558-        _append_ledger(root, _closes_line(folder.name, value))
    4559-
    4560-
    4561-def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    4562-    """Why a writer won't append to the record at `path`: it exists and isn't `vouched()`, so a
    4563-    genuine attempt written after a forged one would vouch for both. None to go ahead."""
    4564-    if not path.is_file() or vouched(root, folder, path):
    4565-        return None
    4566-    rel = path.relative_to(folder).as_posix()
    4567-    return (f"{rel} isn't a record the script wrote: remove it, then run this again; nothing "
    4568-            "was run")  # fmt: skip
    4569-
    4570-
    4571-def landed_build(root: Path) -> str:
    4572-    """The change as a landing gates it: its commit, rebased onto the base branch."""
    4573-    return (_git(root, "rev-parse", "HEAD") or "")[:16]
    4574-
    4575-

### Call 32

Command:
    uv run --group dev pytest -q tests/test_factory.py 2>&1 | tail -15
Exit: 0
Output:
    >       assert factory.named_paths(tracked, [text]) == (
                   ^^^^^^^^^^^^^^^^^^^
                {SCRIPT, "docs/guide.md"}, {"docs"}
            )
    E       AttributeError: module 'factory_under_test' has no attribute 'named_paths'

    tests/test_factory.py:188: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory.py::test_start_reports_what_a_change_waits_on - Key...
    FAILED tests/test_factory.py::test_start_offers_the_build_once_what_it_waits_on_closed
    FAILED tests/test_factory.py::test_start_proposes_an_open_change_whose_diff_touches_a_named_path
    FAILED tests/test_factory.py::test_a_basename_two_files_share_proposes_nothing
    FAILED tests/test_factory.py::test_a_change_waiting_on_this_one_is_never_proposed
    FAILED tests/test_factory.py::test_named_paths_keeps_only_tracked_paths_and_never_the_change_folders
    6 failed in 1.80s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_factory.py 2>&1 | tail -15
Exit: 0
Output:
                ".sdlc/work/007-x/intent.md, `nothing.py`."
            )
    >       assert factory.named_paths(tracked, [text]) == (
                {SCRIPT, "docs/guide.md"}, {"docs"}
            )
    E       AssertionError: assert ({'README.md'...y'}, {'docs'}) == ({'docs/guide...y'}, {'docs'})
    E
    E         At index 0 diff: {'docs/guide.md', 'plugins/factory/scripts/factory.py', 'README.md'} != {'docs/guide.md', 'plugins/factory/scripts/factory.py'}
    E         Use -v to get more diff

    tests/test_factory.py:188: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory.py::test_a_basename_two_files_share_proposes_nothing
    FAILED tests/test_factory.py::test_named_paths_keeps_only_tracked_paths_and_never_the_change_folders
    2 failed, 4 passed in 2.21s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_factory.py 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed in 6.04s

### Call 35

Command:
    cat >> tests/test_factory.py <<'EOF'


    # ---------------------------------------------------------------- R3 to R5: the question


    def _answers(question: str) -> list[str]:
        return question.rpartition(" (")[2].rstrip(")").split(" / ")


    def _seed_start(tier: int) -> dict:
        """`start`'s run fields as the seed form gives them, without a repo."""
        cfg, _ = factory.load_config(Path("/nonexistent"))
        light = {**cfg["light"], "reviewers": factory.light_reviewers(cfg, tier)}
        models = {r: "opus" for r in factory.ROLES}
        return {**cfg, "light": light, "max_runs": factory.max_runs(cfg), "seed": "2026-12-07-8",
                "tier": tier, "slug": "keep-drafts", "spec": tier == 2, "base": "main",
                "models_at": {"light": models, "full": models}}  # fmt: skip


    WAITS = [{"change": "288-open-one", "why": "depends_on"},
             {"change": "290-edits-script", "why": f"edits {SCRIPT}"}]  # fmt: skip


    def test_a_held_question_puts_the_hold_first_in_four_answers_at_most(tmp_path, capsys) -> None:
        """R3: on each of the four forms the hold comes first, `yes` second, the rest in their order,
        cut to four, the cut ones `typed`; the question names each wait and its why first."""
        root = _host(tmp_path)
        _open(root, "288-open-one")
        tree = _open(root, "008-reopen-drafts", "plan", 1, depends="[288]")
        out = _waits(capsys, tree)
        hold = out["hold"]
        assert hold == {"on": ["288"], "answer": "yes, hold until 288 land", "typed": []}, hold
        assert out["question"].startswith(
            "008-reopen-drafts waits on 288-open-one (depends_on), not yet closed: the hold sets 288 "
            "on its depends_on: and starts no agent. Or run the factory on 008-reopen-drafts: the "
            "builder plans and builds it"
        ), out["question"]
        assert _answers(out["question"]) == [
            "yes, hold until 288 land", "yes", "change the reviewers or rounds", "no"]  # fmt: skip

        root = _host(tmp_path / "spec")
        _open(root, "288-open-one")
        tree = _open(root, "008-reopen-drafts", "plan", 2, depends="[288]")
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        _write(folder / "spec.md", "# spec\n\n<Numbered requirements.>\n<Design.>\n")
        _write(folder / "runs" / "spec-draft.md", SPEC)
        out = _waits(capsys, tree)
        assert out["spec"] and out["question"].startswith("008-reopen-drafts waits on 288"), out
        assert "Or write this spec and run the factory on 008-reopen-drafts" in out["question"]
        assert _answers(out["question"]) == ["yes, hold until 288 land", "yes",
                                             "revise a requirement", "change the reviewers or rounds"]
        assert out["hold"]["typed"] == ["no"]

        for tier, last, typed in ((2, "revise a requirement", "change the tier"),
                                  (1, "change the tier", "no")):  # fmt: skip
            start = _seed_start(tier)
            plain = factory.seed_question(start, None, [], None, "self", "local")
            question, hold = factory.held_question(plain, WAITS, "NNN-keep-drafts", seed=True)
            assert question.startswith(
                "NNN-keep-drafts waits on 288-open-one (depends_on) and 290-edits-script (edits "
                f"{SCRIPT}), not yet closed: the hold still opens the change (its number, worktree, "
                "issue and setup, and a Tier 2's spec), sets 288 and 290 on its depends_on: and "
                "starts no agent. Or open 2026-12-07-8 as Tier"
            ), question
            assert _answers(question) == [
                "yes, hold until 288 and 290 land", "yes", "edit the intent", last]
            assert hold == {"on": ["288", "290"], "answer": "yes, hold until 288 and 290 land",
                            "typed": [typed]}  # fmt: skip


    def test_nothing_waiting_leaves_the_question_as_it_was(tmp_path, capsys, monkeypatch) -> None:
        """R4: with nothing waited on, and on a rerun at `build`, an upgraded run or a restart even
        with a wait, no hold, and the question and preview the plain functions give."""
        root = _host(tmp_path)
        _open(root, "288-open-one")
        tree = _open(root, "008-reopen-drafts", "design", 2)
        out = _waits(capsys, tree)
        assert out["waits_on"] == [] and out["hold"] is None
        assert out["question"] == factory.build_question(out, None, [])
        assert out["preview"] == factory.build_preview(out, None, None, [])

        intent = tree / ".sdlc" / "work" / "008-reopen-drafts" / "intent.md"
        text = intent.read_text(encoding="utf-8").replace("depends_on: \n", "depends_on: [288]\n")
        for stage in ("build",):
            intent.write_text(text.replace("stage: design", f"stage: {stage}"), encoding="utf-8")
            out = _waits(capsys, tree)
            assert out["waits_on"] and out["hold"] is None, out
            assert out["question"] == factory.build_question(out, None, [])
            assert out["preview"] == factory.build_preview(out, None, None, [])

        intent.write_text(text.replace("stage: design", "stage: plan"), encoding="utf-8")
        upgrade = {"round": 2, "decision": "D1", "answer": "upgrade to Tier 2"}
        monkeypatch.setattr(factory, "read_upgrade", lambda folder: (upgrade, None))
        out = _waits(capsys, tree)
        assert out["upgraded"] and out["waits_on"] and out["hold"] is None, out
        assert out["question"] == factory.build_question(out, None, [])
        monkeypatch.undo()

        intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8")
        restart = {"archive": "decision-1.md", "round": 3}
        monkeypatch.setattr(factory, "restart_state", lambda folder: (restart, None))
        out = _waits(capsys, tree)
        assert out["restart"] and out["waits_on"] and out["hold"] is None, out
        assert out["question"] == factory.build_question(out, None, [])
        assert out["preview"] == factory.build_preview(out, None, None, [])


    def test_the_preview_names_each_wait(tmp_path, capsys) -> None:
        """R5: a held preview opens with a `Waits on:` line for each wait, the seed's too, and is
        still cut to `PREVIEW_LINES`."""
        root = _host(tmp_path)
        _open(root, "288-open-one")
        tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]")
        out = _waits(capsys, tree)
        assert out["preview"] == (
            "Waits on: 288-open-one (depends_on)\n" + factory.build_preview(out, None, None, [])
        )
        many = [{"change": f"{n}-x", "why": "depends_on"} for n in range(300, 360)]
        lines = factory.build_preview(out, None, None, [], waits=many).splitlines()
        assert len(lines) == factory.PREVIEW_LINES + 1 and lines[0] == "Waits on: 300-x (depends_on)"
        draft = INTENT.format(id="NNN", slug="keep-drafts", tier=1, stage="plan", depends="[288]",
                              problem="Keep them.")  # fmt: skip
        seed = factory.seed_preview(draft, None, _seed_start(1), None, waits=WAITS)
        assert seed.startswith(
            f"Waits on: 288-open-one (depends_on)\nWaits on: 290-edits-script (edits {SCRIPT})\nid: NNN"
        ), seed
    EOF
    uv run --group dev pytest -q tests/test_factory.py 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........                                                                [100%]
    9 passed in 4.35s

### Call 36

Command:
    cp plugins/factory/scripts/factory.py /tmp/291-factory.py && git show HEAD:plugins/factory/scripts/factory.py > plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_factory.py -k "held_question or nothing_waiting or preview_names" 2>&1 | tail -5; cp /tmp/291-factory.py plugins/factory/scripts/factory.py && git diff --stat
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory.py::test_a_held_question_puts_the_hold_first_in_four_answers_at_most
    FAILED tests/test_factory.py::test_nothing_waiting_leaves_the_question_as_it_was
    FAILED tests/test_factory.py::test_the_preview_names_each_wait - AssertionErr...
    3 failed, 6 deselected in 0.76s
     plugins/factory/scripts/factory.py | 255 +++++++++++++++++++++++++++++++++++--
     1 file changed, 242 insertions(+), 13 deletions(-)

### Call 37

Command:
    grep -n "for stage in" -A6 tests/test_factory.py; wc -l tests/test_factory.py
Exit: 0
Output:
    274:    for stage in ("build",):
    275-        intent.write_text(text.replace("stage: design", f"stage: {stage}"), encoding="utf-8")
    276-        out = _waits(capsys, tree)
    277-        assert out["waits_on"] and out["hold"] is None, out
    278-        assert out["question"] == factory.build_question(out, None, [])
    279-        assert out["preview"] == factory.build_preview(out, None, None, [])
    280-
         316 tests/test_factory.py

### Call 38

Command:
    cat >> tests/test_factory.py <<'EOF'


    # ---------------------------------------------------------------- R6, R7: hold


    def _held_tree(tmp_path: Path, depends: str = "[288]", stage: str = "design") -> Path:
        root = _host(tmp_path)
        _open(root, "288-open-one")
        _open(root, "290-open-two")
        tree = _open(root, "008-reopen-drafts", stage, 2, depends=depends)
        return tree


    def _files(folder: Path) -> dict[str, bytes]:
        return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
                if p.is_file()}  # fmt: skip


    def test_hold_writes_depends_on_in_place_and_starts_nothing(tmp_path, capsys) -> None:
        """R6: `hold` sets `depends_on:` to the union, ascending, editing that one line (or adding one
        before the closing `---`), writes `runs/held.md`, and nothing else: no session, no commit, no
        stage moved; a rerun with the same ids changes no byte."""
        tree = _held_tree(tmp_path, depends="[290]")
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        intent = folder / "intent.md"
        before, head = intent.read_text(encoding="utf-8"), _git(tree, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.cmd_hold, tree, "008", "288")
        assert code == 0 and out["depends_on"] == ["288", "290"], out
        after = intent.read_text(encoding="utf-8")
        assert after == before.replace("depends_on: [290]\n", "depends_on: [288, 290]\n")
        assert after.startswith("---\nid: 008\n") and "stage: design\n" in after
        record = (folder / "runs" / "held.md").read_text(encoding="utf-8")
        assert record.startswith("HELD: 288, 290\nSINCE: 20"), record
        assert factory.held(folder) == ["288", "290"]
        assert not list(folder.glob("runs/*.sessions"))
        assert _git(tree, "rev-parse", "HEAD") == head
        files = _files(folder)
        code, out = _run(capsys, factory.cmd_hold, tree, "008", "288,290")
        assert code == 0 and _files(folder) == files, "a rerun with the same ids changes nothing"

        tree = _held_tree(tmp_path / "none", depends="")
        intent = tree / ".sdlc" / "work" / "008-reopen-drafts" / "intent.md"
        text = intent.read_text(encoding="utf-8").replace("depends_on: \n", "")
        intent.write_text(text, encoding="utf-8", newline="\n")
        code, out = _run(capsys, factory.cmd_hold, tree, "8", "290")
        assert code == 0, out
        assert intent.read_text(encoding="utf-8") == text.replace(
            "updated: 2026-12-07\n---\n", "updated: 2026-12-07\ndepends_on: [290]\n---\n"
        )


    @pytest.mark.parametrize("case", ["autopilot", "no change", "stage", "empty", "itself",
                                      "closed", "dropped", "unknown"])  # fmt: skip
    def test_hold_refuses(tmp_path, capsys, monkeypatch, case) -> None:
        """R7: each case refuses, writing nothing; an id `start` wouldn't wait on now says to run
        `start` again."""
        tree = _held_tree(tmp_path, stage="build" if case == "stage" else "design")
        root = tmp_path / "host"
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        ident, on = "008", "290"
        if case == "autopilot":
            monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        elif case == "no change":
            ident = "099"
        elif case == "empty":
            on = " , "
        elif case == "itself":
            on = "8"
        elif case == "closed":
            _close(root, "290-open-two")
        elif case == "dropped":
            _open(root, "291-dropped-one", stage="dropped")
            on = "291"
        elif case == "unknown":
            on = "777"
        files = _files(folder)
        code, out = _run(capsys, factory.cmd_hold, tree, ident, on)
        assert code == 1 and out["refusals"], out
        assert _files(folder) == files, "a refusal writes nothing"
        if case in ("closed", "dropped", "unknown"):
            assert "run start 008 again" in out["refusals"][0], out
    EOF
    uv run --group dev pytest -q tests/test_factory.py -k hold 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_factory.py::test_hold_refuses[itself] - AttributeError: mod...
    FAILED tests/test_factory.py::test_hold_refuses[closed] - AttributeError: mod...
    FAILED tests/test_factory.py::test_hold_refuses[dropped] - AttributeError: mo...
    FAILED tests/test_factory.py::test_hold_refuses[unknown] - AttributeError: mo...
    9 failed, 1 passed, 8 deselected in 2.11s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_factory.py 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..................                                                       [100%]
    18 passed in 5.31s

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '"defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "restart",'
    new = '"defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold", "restart",'
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), newline="\n")
    EOF
    grep -n '"hold", "restart"' plugins/factory/scripts/factory.py; sed -n 1088,1110p tests/test_factory_seed.py
Exit: 0
Output:
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, str(common / factory.AUTOPILOT_RUN_LOCK))
        spy = SdlcSpy()
        monkeypatch.setattr(factory, "_sdlc", spy)
        with factory.autopilot.autopilot_lock(root):
            code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and "autopilot" in out["refusals"][0], out
        assert spy.ran == [] and not (folder / "opened").exists()


    # ---------------------------------------------------------------- R6: nothing public before the yes


    GITHUB = '[archive]\ntarget = "github"\n\n[git]\npush = []\n'


    @needs_uv
    def test_nothing_public_before_the_yes(tmp_path, capsys, monkeypatch, gh) -> None:
        """R6: in a host numbered by GitHub issues, `seed`, the spec-writer and `start` call no `gh`,
        make no branch, worktree or commit, write no `.sdlc/last-id` and leave the register as it

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '"stage", "hold", "restart",\n    "upgrade", "move",'
    new = '"stage", "hold",\n    "restart", "upgrade", "move",'
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), newline="\n")
    EOF
    sed -n 195,202p plugins/factory/scripts/factory.py
Exit: 0
Output:
    HELP_ORDER = (
        "config", "start", "seed", "open-seed", "fresh", "verdicts", "decisions", "ask", "carry",
        "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold",
        "restart", "upgrade", "move",
        "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
        "cases", "land-fix", "ready", "escapes", "report-dir", "score", "slice", "answer", "autopilot",
    )  # fmt: skip

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    anchor = "# ---------------------------------------------------------------- R6: nothing public before the yes\n"
    assert t.count(anchor) == 1
    new = '''# ---------------------------------------------------------------- 291 R8: a held seed


    @needs_uv
    def test_a_held_seed_opens_with_depends_on_and_no_builder_run(tmp_path, capsys, monkeypatch) -> None:
        """291 R8: a seed whose draft waits on an open change is asked with the hold first; the
        hold's steps (`open-seed`, `write-spec`, `stage design`, `hold`) open the change at
        `stage: design` with `depends_on:` naming the hold, `runs/held.md` written and no builder."""
        root, folder = _seeded(tmp_path, capsys)
        other = root / ".claude" / "worktrees" / "007-other-drafts"
        _git(root, "worktree", "add", "-q", "-b", "007-other-drafts", str(other), "main")
        (other / ".sdlc" / "work" / "007-other-drafts").mkdir(parents=True)
        (other / ".sdlc" / "work" / "007-other-drafts" / "intent.md").write_text(
            "---\\nid: 007\\nslug: other-drafts\\ntier: 1\\nstage: build\\n---\\n\\n# 007 — Other\\n",
            encoding="utf-8", newline="\\n",
        )  # fmt: skip
        draft = (folder / "intent.md").read_text(encoding="utf-8")
        (folder / "intent.md").write_text(draft.replace("depends_on:\\n", "depends_on: [007]\\n"),
                                          encoding="utf-8", newline="\\n")  # fmt: skip
        monkeypatch.setattr(factory, "_claude", Session())
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        assert code == 0, out
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["hold"]["on"] == ["007"], out
        assert out["waits_on"] == [{"change": "007-other-drafts", "why": "depends_on"}]
        assert out["question"].startswith("NNN-keep-drafts waits on 007-other-drafts (depends_on)")
        assert out["preview"].startswith("Waits on: 007-other-drafts (depends_on)\\n")

        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0, out
        name = out["change"]
        number = name.split("-")[0]
        tree, change = _change_of(root, name)
        for step in ((factory.cmd_write_spec, tree, number), (factory.cmd_stage, tree, number, "design"),
                     (factory.cmd_hold, tree, number, "007")):  # fmt: skip
            code, out = _run(capsys, *step)
            assert code == 0, out
        meta = factory.frontmatter((change / "intent.md").read_text(encoding="utf-8"))
        assert (meta["stage"], meta["depends_on"]) == ("design", "[007]"), meta
        assert factory.held(change) == ["007"]
        assert not (change / "runs" / "builder.sessions").exists()


    '''
    p.write_text(t.replace(anchor, new + anchor), newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k held_seed 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 53 deselected in 1.92s

### Call 43

Command:
    grep -n "def _names_a_record" -B25 tests/test_modules.py | grep -n "RECORD_FILES\|=\|held\|parked" | head -20
Exit: 0
Output:
    1:593-    found = set()
    3:595-        body = getattr(node, "body", None)
    6:598-        first = body[0] if body else None
    18:610-    docs = _docstrings(tree)

### Call 44

Command:
    sed -n 560,592p tests/test_modules.py; sed -n 606,628p tests/test_modules.py
Exit: 0
Output:
    def _strings(tree: ast.AST) -> list[ast.Constant]:
        """Every string constant but a docstring, f-string pieces included."""
        docs = _docstrings(tree)
        return [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docs
        ]


    def _names_a_record(source: str) -> list[str]:
        """R5's checker: each string literal in `source` that names a factory record and holds no
        whitespace (prose does), as `line N: 'text'`."""
        return [
            f"line {node.lineno}: {node.value!r}"
            for node in _strings(ast.parse(source))
            if not any(ch.isspace() for ch in node.value)
            and any(name in node.value for name in RECORD_FILES)
        ]

### Call 45

Command:
    grep -n "cli_status\|def _status\|\"status\"\]" tests/test_sdlc.py | head -10; grep -n "^def \|^@pytest.fixture" tests/test_sdlc.py | head -40
Exit: 0
Output:
    276:def _details(root: Path) -> list[str]:
    286:def test_check_leaves_out_the_template_plan_during_a_live_first_build(tmp_path, step) -> None:
    298:def test_the_template_plan_shows_once_the_first_build_is_not_live(tmp_path, case) -> None:
    317:def _upgraded_build(root: Path, **files: str) -> Path:
    341:def test_check_leaves_out_the_template_plan_during_a_live_upgraded_build(tmp_path) -> None:
    358:def test_the_template_plan_shows_once_the_upgraded_build_is_not_live(tmp_path, case) -> None:
    379:def test_a_live_first_build_hides_no_other_problem(tmp_path) -> None:
    402:def test_bad_frontmatter_is_reported_not_raised(tmp_path: Path, bad: dict, needle: str) -> None:
    408:def test_unparseable_yaml_is_reported_not_raised(tmp_path: Path) -> None:
    416:def test_a_shipped_change_still_open_is_not_a_problem(tmp_path: Path) -> None:
    423:def test_dropped_changes_are_exempt_from_their_tiers_artifacts(tmp_path: Path) -> None:
    430:def test_a_dropped_change_owes_its_reason_and_a_real_stage(tmp_path: Path) -> None:
    442:def test_stamp_dropped_edits_its_three_lines_and_nothing_else() -> None:
    454:def test_age_is_computed_for_the_status_signal(tmp_path: Path) -> None:
    462:def test_next_id_allocates_sequentially(tmp_path: Path) -> None:
    468:def test_next_id_starts_at_001_on_an_empty_pipeline(tmp_path: Path) -> None:
    473:def _counter(root: Path, text: str) -> None:
    479:def test_next_id_reads_the_counter_and_the_folders(
    488:def test_new_seeds_a_missing_counter_from_the_folders_then_writes_it(tmp_path: Path) -> None:
    497:def test_a_number_is_never_reused_after_its_folder_is_deleted(tmp_path: Path) -> None:

### Call 46

Command:
    sed -n 1590,1640p tests/test_sdlc.py; sed -n 30,66p tests/test_sdlc.py; sed -n 191,212p tests/test_sdlc.py
Exit: 0
Output:
        d = root / ".sdlc" / "work" / name
        d.mkdir(parents=True)
        (d / "intent.md").write_text(frontmatter_body, encoding="utf-8")
        for fname, text in (extra or {}).items():
            (d / fname).write_text(text, encoding="utf-8")
        return d


    def _fm(**kw) -> str:
        base = {
            "id": "001",
            "slug": "x",
            "tier": 1,
            "stage": "plan",
            "created": "2026-10-01",
            "updated": "2026-10-01",
        }
        base.update(kw)
        lines = "\n".join(f"{k}: {v}" for k, v in base.items())
        return f"---\n{lines}\n---\n\n# 001 — Written prose here, at length.\n\nBody text.\n"

### Call 47

Command:
    grep -n "^def _repo\|^def _opened\|^def _commit_on_main\|^def _git" -A18 tests/test_sdlc.py | head -70
Exit: 0
Output:
    1277-
    1278-def test_base_fast_forwards_and_carries_uncommitted_edits(tmp_path: Path, capsys) -> None:
    1279-    root = _repo(tmp_path)
    1280-    tree = _opened(root)
    --
    1356:def _git_or_none(root: Path, *args: str) -> str | None:
    1357-    return sdlc._git(root, *args)
    1358-
    1359-
    1360-def test_resolve_takes_uncommitted_work_over_a_file_main_changed(tmp_path: Path, capsys) -> None:
    1361-    """071's shape: no commits of its own, uncommitted work over a file main changed, and an
    1362-    untracked file beside it. The work ends uncommitted on main, merged, and named in
    1363-    conflicts.md; nothing is ever committed on the branch."""
    1364-    root = _repo(tmp_path)
    1365-    tree = _opened(root)
    1366-    start = _git(tree, "rev-parse", "HEAD")
    1367-    (tree / "README.md").write_text("our line\n", encoding="utf-8")
    1368-    (tree / "new.txt").write_text("new\n", encoding="utf-8")
    1369-    _commit_on_main(root, "README.md", "their line\n")
    1370-

### Call 48

Command:
    grep -n "^STATUS_STATES" -A8 scripts/sdlc.py; grep -n "^from\|^import" tests/test_modules.py
Exit: 0
Output:
    11800:STATUS_STATES = (
    11801-    ("planned", "Planned"), ("designing", "Designing"), ("building", "Building"),
    11802-    ("ready", "Ready"), ("landing", "Landing"),
    11803-)  # fmt: skip
    11804-STATUS_TILDE = "    ~ = scaffolded from the template, not written yet"
    11805-
    11806-
    11807-def _by_state(a: dict) -> dict[str, tuple[list[dict], list[dict]]]:
    11808-    """Each state's open changes and its changes waiting on close, by each record's `column`, in
    7:from __future__ import annotations
    9:import ast
    10:import importlib.util
    11:import json
    12:import re
    13:from pathlib import Path
    15:import pytest

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    t = p.read_text()
    old = '    "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot",\n)  # fmt: skip'
    assert t.count(old) == 1
    t = t.replace(old, '    "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",\n)  # fmt: skip')
    old = '    # 290: each mend\'s cause, for the retrospective.\n    "MEND_CAUSES", "MEND_CAUSE_NAMES",\n}  # fmt: skip'
    assert t.count(old) == 1
    t = t.replace(old, old[:-len('}  # fmt: skip')] + '    # 291: a change held until what it waits on lands.\n    "HELD", "HELD_RE", "held",\n}  # fmt: skip')
    t += '''

    # ---------------------------------------------------------------- 291: what a held change waits on


    HELD_TEXTS = ["HELD: 288, 290\\nSINCE: 2026-12-07T05:00:00Z\\n", "HELD: 7\\n", "SINCE: x\\n", "",
                  "HELD:  \\n", "prose\\nHELD: 012,  13 \\n"]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize("text", HELD_TEXTS)
    def test_the_held_record_is_one_name(tmp_path, text) -> None:
        """291 R11: core's `HELD` is the factory's path, and both `held()` readers read a record
        alike, a missing one included."""
        records = _load("factory_records_held", RECORDS_PY)
        factory = _load("factory_held", FACTORY_PY)
        assert records.HELD == factory.HELD and records.HELD.as_posix() == "runs/held.md"
        assert records.held(tmp_path) is None and factory.held(tmp_path) is None
        (tmp_path / "runs").mkdir()
        (tmp_path / "runs" / "held.md").write_text(text, encoding="utf-8", newline="\\n")
        assert records.held(tmp_path) == factory.held(tmp_path)


    def _wait_repo(tmp_path: Path):
        """A host whose change 008 depends on an open change (288), one shipped but not closed
        (289), a closed one (290), a dropped one (291) and an unknown id (777)."""
        import subprocess

        def git(where: Path, *args: str) -> None:
            subprocess.run(["git", "-C", str(where), "-c", "user.name=t", "-c", "user.email=t@t",
                            *args], capture_output=True, check=True)  # fmt: skip

        root = tmp_path / "repo"
        root.mkdir()
        (root / ".gitignore").write_text(".claude/worktrees/\\n", encoding="utf-8")
        git(root, "init", "-q", "-b", "main")
        git(root, "add", "-A")
        git(root, "commit", "-q", "-m", "init")
        git(root, "commit", "-q", "--allow-empty", "-m", "Close 290-closed-one")
        for name, stage, depends in (("288-open-one", "build", ""), ("289-shipped-one", "shipped", ""),
                                     ("291-dropped-one", "dropped", ""),
                                     ("008-reopen-drafts", "plan", "[288, 289, 290, 291, 777]")):
            tree = root / ".claude" / "worktrees" / name
            git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
            ident, slug = name.split("-", 1)
            folder = tree / ".sdlc" / "work" / name
            folder.mkdir(parents=True)
            (folder / "intent.md").write_text(
                f"---\\nid: {ident}\\nslug: {slug}\\ntier: 1\\nstage: {stage}\\ncreated: 2026-12-07\\n"
                f"updated: 2026-12-07\\ndepends_on: {depends}\\n---\\n\\n# {ident} — {slug}\\n",
                encoding="utf-8", newline="\\n",
            )  # fmt: skip
        return root


    def test_core_and_factory_agree_on_what_waits(tmp_path) -> None:
        """291 R10: core's `waiting_on()`, over `status`'s open and ready-to-close lists, reads the
        fixture set as the factory's `dep_states()` does: the open and the shipped-not-closed wait;
        the closed, the dropped and the unknown don't."""
        from factory_helpers import factory, sdlc

        root = _wait_repo(tmp_path)
        ids = ["288", "289", "290", "291", "777"]
        theirs = [i for i, state, _ in factory.dep_states(root, "main", ids, "008-reopen-drafts")
                  if state == "waits"]  # fmt: skip
        a = sdlc.analyze(root)
        open_names = [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
            r["branch"] for r in sdlc.ready_to_close(root) if r["kind"] != "dropped"
        ]
        rec = next(r for r in a["open"] if r["id"] == "008")
        assert sdlc.waiting_on(rec, open_names) == theirs == ["288", "289"]
    '''
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "held or agree or record_readers or named_outside" 2>&1 | tail -8
Exit: 0
Output:
    FAILED tests/test_modules.py::test_the_held_record_is_one_name[HELD: 288, 290\nSINCE: 2026-12-07T05:00:00Z\n]
    FAILED tests/test_modules.py::test_the_held_record_is_one_name[HELD: 7\n] - A...
    FAILED tests/test_modules.py::test_the_held_record_is_one_name[SINCE: x\n] - ...
    FAILED tests/test_modules.py::test_the_held_record_is_one_name[] - AttributeE...
    FAILED tests/test_modules.py::test_the_held_record_is_one_name[HELD:  \n] - A...
    FAILED tests/test_modules.py::test_the_held_record_is_one_name[prose\nHELD: 012,  13 \n]
    FAILED tests/test_modules.py::test_core_and_factory_agree_on_what_waits - Att...
    8 failed, 2 passed, 62 deselected in 1.03s

### Call 50

Command:
    sed -n 140,165p scripts/factory_records.py; sed -n 275,295p scripts/factory_records.py
Exit: 0
Output:
        return {**park, "deadline": deadline.strftime(STAMP_FORMAT),
                "retry": retry.strftime(STAMP_FORMAT)}  # fmt: skip


    def park(folder: Path, minutes: int) -> dict | None:
        """The park a factory run left in `folder` (`read_park()`), its deadline cut by the base
        branch's `[park] deadline`, `minutes` (`capped_park()`), as `verdicts` reads it, for `status`
        and the board; None without one or for one that won't read: the run's own `verdicts` reads
        that as a stop, which `runs/stopped.md` then shows. Never raises."""
        try:
            text = (folder / PARKED).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        found = read_park(text)
        return capped_park(found, minutes) if found else None


    def mending(folder: Path) -> dict | None:
        """The mend `factory.py agent --task mend` recorded in `runs/step.md` as it started (233):
        `role`, `round`, `since` and `deadline`, the agent's own timeout past `since`, as stamps. None

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    old = "NOTE_RE = re.compile(r\"^- NOTE: (.+?)\\s*$\")\n"
    assert t.count(old) == 1
    t = t.replace(old, old + """# A change held until what it waits on lands (291): `runs/held.md`, which only `factory.py hold`
    # writes, its ids on a `HELD:` line. Copies of `factory.py`'s, pinned (`tests/test_modules.py`).
    HELD = Path("runs") / "held.md"
    HELD_RE = re.compile(r"^HELD: (.+?)\\s*$")
    """)
    old = "def mending(folder: Path) -> dict | None:\n"
    assert t.count(old) == 1
    t = t.replace(old, '''def held(folder: Path) -> list[str] | None:
        """The ids `runs/held.md` says the change was held on, or None without a readable record. A
        copy of `factory.py`'s, pinned. Never raises."""
        try:
            text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        for line in text.splitlines():
            if m := HELD_RE.match(line):
                return [i.strip() for i in m.group(1).split(",") if i.strip()]
        return None


    ''' + old)
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "held_record" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 66 deselected in 0.20s

### Call 52

Command:
    cat >> tests/test_sdlc.py <<'EOF'


    # ---------------------------------------------------------------- 291: a held change's wait


    def _waiting_change(root: Path, name: str, stage: str, depends: str = "", held: bool = False):
        tree = root / ".claude" / "worktrees" / name
        _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
        ident, slug = name.split("-", 1)
        folder = tree / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(
            f"---\nid: {ident}\nslug: {slug}\ntier: 1\nstage: {stage}\ncreated: 2026-12-07\n"
            f"updated: 2026-12-07\ndepends_on: {depends}\n---\n\n# {ident} — {slug}\n\n"
            "## Problem\n\nReal prose.\n\n## Outcome\n\nIt holds.\n\n## Approach\n\nHold it.\n",
            encoding="utf-8",
            newline="\n",
        )
        if held:
            (folder / "runs").mkdir()
            (folder / "runs" / "held.md").write_text(f"HELD: {depends.strip('[]')}\n", "utf-8")
        return tree


    def _status_text(root: Path, capsys, monkeypatch) -> str:
        monkeypatch.chdir(root)
        monkeypatch.setattr(sys, "argv", ["sdlc.py", "status"])
        capsys.readouterr()
        sdlc.main()
        return capsys.readouterr().out


    def test_status_names_what_a_held_change_waits_on(tmp_path: Path, capsys, monkeypatch) -> None:
        """291 R12: an open change waiting on another gets `· waits on`; a held one at `plan` also
        the `→` line naming the wait, then the build, and, once nothing waits, the build alone; it
        stays in Planned, never Needs you."""
        root = _repo(tmp_path)
        _waiting_change(root, "288-open-one", "build")
        _waiting_change(root, "008-reopen-drafts", "plan", "[288]", held=True)
        _waiting_change(root, "009-other-drafts", "build", "[288]")
        out = _status_text(root, capsys, monkeypatch)
        planned = out.split("■ Planned", 1)[1].split("■ Designing", 1)[0]
        assert "008  T1 plan" in planned and "· waits on 288" in planned, out
        assert "→ waits on 288 to land, then /sdlc-factory:build 008" in planned, out
        building = out.split("■ Building", 1)[1].split("■ Ready", 1)[0]
        line = next(ln for ln in building.splitlines() if "009  T1" in ln)
        assert "· waits on 288" in line and "/sdlc-factory:build 009" not in building, out
        assert "needs you" not in planned

        _git(root, "worktree", "remove", "--force", str(root / ".claude" / "worktrees" / "288-open-one"))
        _git(root, "commit", "-q", "--allow-empty", "-m", "Close 288-open-one")
        out = _status_text(root, capsys, monkeypatch)
        planned = out.split("■ Planned", 1)[1].split("■ Designing", 1)[0]
        assert "→ /sdlc-factory:build 008" in planned and "waits on" not in planned, out
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py -k held_change 2>&1 | tail -5
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/291-hold-until-dependencies-land/tests/test_sdlc.py:3514: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_status_names_what_a_held_change_waits_on - As...
    1 failed, 309 deselected in 0.50s

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = "def decide_step(rec: dict) -> str | None:\n"
    assert t.count(old) == 1
    t = t.replace(old, '''def waiting_on(rec: dict, open_changes: list[str]) -> list[str]:
        """The numbers on a change's `depends_on` (`rec["depends_on"]`, as ints or text) that name a
        change in `open_changes` (the names of `status`'s open and ready-to-close changes, the dropped
        left out), in order, matched by `names_change()`: what it waits on to land (291). The factory's
        `dep_states()` reads the same, pinned by a shared fixture. It reads nothing itself."""
        me = f"{rec.get('id')}-{rec.get('slug')}"
        found: list[str] = []
        for dep in rec.get("depends_on") or []:
            name = next((n for n in open_changes if names_change(n, str(dep)) and n != me), None)
            number = DIR_RE.match(name).group(1) if name else None
            if number and number not in found:
                found.append(number)
        return found


    def held_step(rec: dict) -> str | None:
        """A held change's next step (291), at `plan` or `design`, from `held` and `waits_on`:
        `waits on <ids> to land, then /sdlc-factory:build NNN` while anything does, else the build;
        None for a change not held. `status` and the board both name it."""
        if not rec.get("held") or rec.get("stage") not in ("plan", "design"):
            return None
        build = f"/sdlc-factory:build {rec['id']}"
        waits = rec.get("waits_on")
        return f"waits on {', '.join(waits)} to land, then {build}" if waits else build


    ''' + old)
    old = '''    a["all"] = getattr(args, "all", False)
        open_ids = [f"{r['id']}-{r['slug']}" for r in a["open"]]'''
    assert t.count(old) == 1
    t = t.replace(old, '''    # What each open change waits on to land (291), by the one rule the board reads too, and
        # whether a hold recorded it.
        alive = [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
            r["branch"] for r in a["ready"] if r["kind"] != "dropped"
        ]
        for rec in a["open"]:
            rec["waits_on"] = waiting_on(rec, alive)
            rec["held"] = (
                factory_records.held(Path(root, rec["dir"]))
                if rec["stage"] in ("plan", "design")
                else None
            )
    ''' + old)
    old = '''    if rec.get("opened_by"):
            # Opened with no person's yes (216): autopilot's, and said so wherever it is listed.
            undone += f"  · opened by {rec['opened_by']}"'''
    assert t.count(old) == 1
    t = t.replace(old, old + '''
        if rec.get("waits_on"):
            undone += f"  · waits on {', '.join(rec['waits_on'])}"''')
    old = '''        lines.append(f"{indent}⏸ {_cut(held + ';', STATUS_WIDTH - len(indent) - 2)}")
            lines.append(f"{indent}  {when}")
        return lines'''
    assert t.count(old) == 1
    t = t.replace(old, '''        lines.append(f"{indent}⏸ {_cut(held + ';', STATUS_WIDTH - len(indent) - 2)}")
            lines.append(f"{indent}  {when}")
        elif step := held_step(rec):
            # A change held until what it waits on lands (291): the wait, then the build.
            lines.append(f"{indent}→ {step}")
        return lines''')
    p.write_text(t, newline="\n")
    EOF
    grep -n "^DIR_RE" scripts/sdlc.py; uv run --group dev pytest -q tests/test_sdlc.py -k held_change tests/test_modules.py 2>&1 | tail -5
Exit: 0
Output:
    174:DIR_RE = re.compile(r"^(\d{3,})-([a-z0-9][a-z0-9-]*)$")
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 381 deselected in 0.59s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [100%]
    72 passed in 5.10s

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    t = p.read_text()
    old = '    "UI_DEFAULTS", "_park_deadline_at", "mend_running",\n}  # fmt: skip'
    assert t.count(old) == 1
    t = t.replace(old, '    "UI_DEFAULTS", "_park_deadline_at", "mend_running", "waiting_on", "held_step",\n}  # fmt: skip')
    p.write_text(t, newline="\n")

    p = Path("tests/test_board.py")
    t = p.read_text()
    old = '    ("its stage\'s step", {}, "plan mode, then build it"),\n]  # fmt: skip'
    assert t.count(old) == 1
    t = t.replace(old, '''    # 291 R13: a change held until what it waits on lands.
        ("held", {"held": ["288"], "waits_on": ["288"]},
         "waits on 288 to land, then /sdlc-factory:build 016"),
    ''' + old)
    t += '''

    # ---------------------------------------------------------------- 291 R13: a held card


    @pytest.mark.portable
    def test_a_held_card_names_its_wait_then_the_build(repo) -> None:
        """291 R13: a held card carries `waits_on` and `held`, names its wait then the build while
        the change it waits on is open, the build alone once it has closed, and keeps its column."""
        _worktree(repo, "288-open-one", 1, "build")
        for name, tier, stage in (("008-held-drafts", 1, "plan"), ("009-held-specs", 2, "design")):
            tree = _worktree(repo, name, tier, stage).parents[2]
            folder = _change(tree, name, tier, stage, name.split("-", 1)[1], "[288]")
            _write(folder / "runs" / "held.md", "HELD: 288\\nSINCE: 2026-12-07T05:00:00Z\\n")
        _change(repo, "010-not-held", 1, "plan", "Not held", "[288]")
        cards = _cards(repo)
        held, design, plain = cards["008-held-drafts"], cards["009-held-specs"], cards["010-not-held"]
        assert (held["waits_on"], held["held"], held["column"]) == (["288"], ["288"], "planned")
        assert held["next"] == "waits on 288 to land, then /sdlc-factory:build 008"
        assert design["column"] == "designing", design["column"]
        assert design["next"] == "waits on 288 to land, then /sdlc-factory:build 009"
        assert plain["waits_on"] == ["288"] and plain["next"] == "plan mode, then build it"

        _git(repo, "worktree", "remove", "--force", str(repo / ".claude" / "worktrees" / "288-open-one"))
        _git(repo, "commit", "-q", "--allow-empty", "-m", "Close 288-open-one")
        held = _cards(repo)["008-held-drafts"]
        assert held["waits_on"] == [] and held["next"] == "/sdlc-factory:build 008"
        assert held["column"] == "planned"
    '''
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "held or two_states" 2>&1 | tail -6
Exit: 0
Output:
    tests/test_board.py:4285: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[held-held]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[held-its stage's step]
    FAILED tests/test_board.py::test_a_held_card_names_its_wait_then_the_build - ...
    3 failed, 180 passed, 29 skipped, 212 deselected in 1.63s

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    t = p.read_text()
    old = '''    _mark_unattended(home, changes)
        return {'''
    assert t.count(old) == 1
    t = t.replace(old, '''    _mark_unattended(home, changes)
        _mark_waits(changes)
        return {''')
    old = "def register(root: Path, home: Path, cfg: dict) -> dict:\n"
    assert t.count(old) == 1
    t = t.replace(old, '''def _mark_waits(changes: list[dict]) -> None:
        """Set `waits_on` on each card (291): what its `depends_on` names among the cards still open
        (`sdlc.waiting_on()`, the rule `status` reads), and a held card's next step from it."""
        alive = [c["change"] for c in changes if c["stage"] != "dropped"]
        for card in changes:
            card["waits_on"] = sdlc.waiting_on(card, alive)
            if card.get("held"):
                card["next"] = next_action(card)


    ''' + old)
    old = '''    entry["problems"] = problems
        entry["spec_filled"] ='''
    assert t.count(old) == 1
    t = t.replace(old, '''    # A hold (291) at `plan` or `design`: what it waits on is set once every card is read.
        entry["held"] = (
            read(sdlc.factory_records.HELD.as_posix(),
                 lambda: sdlc.factory_records.held(folder), None)
            if rec["stage"] in ("plan", "design")
            else None
        )  # fmt: skip
        entry["problems"] = problems
        entry["spec_filled"] =''')
    old = '''    if stage == "plan":
            return "/sdlc:spec" if tier == 2 else "plan mode, then build it"'''
    assert t.count(old) == 1
    t = t.replace(old, '''    if step := sdlc.held_step(entry):
            # A change held until what it waits on lands (291): the wait, then the factory's build.
            return step
    ''' + old)
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_board.py 2>&1 | tail -4
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/291-hold-until-dependencies-land/tests/test_board.py:1993: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_status_records_only_gain_keys - AssertionErr...
    1 failed, 394 passed, 29 skipped in 99.64s (0:01:39)

### Call 57

Command:
    sed -n 1960,2000p tests/test_board.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_status_records_only_gain_keys(repo, monkeypatch, capsys) -> None:
        """R12: each open record gains `needs` and `answered`, and every other key stays as it was."""
        _needs_folders(repo)
        before = {r["dir"]: set(r) for r in sdlc.analyze(repo)["open"]}
        _, a = _status(repo, monkeypatch, capsys)
        dispatch = {"behind", "touched_ago", "quiet", "stopped", "mending", "parked", "gate",
                    "shipping"}  # fmt: skip
        for rec in a["open"]:
            gained = {"needs", "answered", "column", "mend_running"}
            assert set(rec) == before[rec["dir"]] | dispatch | gained, rec["dir"]
            assert isinstance(rec["needs"], list) and isinstance(rec["answered"], bool)


    @pytest.mark.portable
    def test_status_reads_a_malformed_open_line_as_a_problem(repo, monkeypatch, capsys) -> None:
        """R6 in status: the escalation stays the person's."""
        folder = _escalated(repo, "041-esc-garbled", "test", commit=["src/garbled.py"])

### Call 58

Command:
    uv run --group dev pytest -q -n 4 tests/test_board.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 84%]
    ................................................................         [100%]
    395 passed, 29 skipped in 35.77s

### Call 59

Command:
    sed -n 81,172p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    `[review] sensitive` list and its `[ui]` already read into it.

    With no refusals, bring the change up to date before any agent reads it:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
    ```

    `fresh` runs `sdlc.py`'s own `base` in the change's worktree, and its `resolve` when the base
    changed what the change's uncommitted work changes, so the spec-writer drafts and the builder
    builds on current code. It is a write before this skill's WAIT, by a named exception to
    confirm-before-writing, as ship's `base` is: it moves only the change's own branch, never stashes,
    merges the base or forces, and prints the command that undoes it. Its `state`: `current`,
    `fast-forwarded`, `rebased` or `resolved`, each with `from`, `head` and `undo`; `held` for a run that
    stopped part way at `stage: build`, or one upgraded to Tier 2 at any stage, which moves nothing, since its rounds were gated and reviewed on
    the base they had and landing rebases and gates it again; or `refused`, with the worktree as it
    was. A conflict git can't settle is aborted and refused, naming its files: the person resolves it
    with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent before the run's yes.
    **If `fresh` refuses, show its refusal and stop.** Keep `fresh`'s `head`, not `start`'s: it is
    the `--head` every `verdicts` is given, and a run stops when `HEAD` moves.

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)

    rule = '''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage *)'
    '''
    rep(rule, rule + '''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold *)'
    ''')

    rep('''`[review] sensitive` list and its `[ui]` already read into it.

    With no refusals, bring the change up to date''', '''`[review] sensitive` list and its `[ui]` already read into it.

    **What the change waits on.** `start` also gives `waits_on`: each open change this one should land
    after, as `change` and `why`. `why` is `depends_on` for a change its `depends_on:` names that has
    no `Close` commit yet, and `edits <paths>` for an open change whose diff touches a path its intent
    or spec names. The second kind is the script's proposal, for the person to confirm. A
    `depends_on:` id that names a dropped change, or no change at all, is a `warnings` line, never a
    wait. A change no builder has started (Tier 1 at `plan`, Tier 2 at `plan` or `design`, with no
    `restart`, `upgraded` or `reask`) that waits on anything also gets `hold`: `on`, the numbers it
    waits on; `answer`, the hold's answer; and `typed`, each answer the four-answer dialog leaves out.
    Its `question` and `preview` then put the hold first. Show each wait with its why.

    With no refusals, bring the change up to date''')

    rep('''A typed `yes, <words>` to it is a yes with the person's direction for the builder.
    ''', '''A typed `yes, <words>` to it is a yes with the person's direction for the builder.

    **With a `hold`**, the question opens by naming what the change waits on, and its first answer is
    `hold.answer` (`yes, hold until 288 and 290 land`), with `yes` second. That answer, chosen or
    typed, is the hold, never a `yes, <words>` direction: run Step 3's hold, and nothing after it. An
    answer in `hold.typed` is left out of the dialog, and is still taken when typed in Other.
    `hold.answer` is a yes option and carries the same preview as `yes`.
    ''')

    rep('''## Step 3 — Run it

    ''', '''## Step 3 — Run it

    **On the hold's answer** (`hold.answer`, chosen or typed), open and hold the change, and start no
    agent. For a seed, run `open-seed` first, as below. With a spec draft, run `write-spec` and
    `stage <NNN> design`, as below, and never `stage <NNN> build`. Then:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on>
    ```

    `--on` takes `hold.on`'s numbers joined by commas. `hold` adds them to the change's
    `depends_on:`, writes `runs/held.md` and starts nothing. It refuses, writing nothing, for an id
    that no longer waits (a change closed since `start` asked): show the refusal, and run `start`
    again for the question as it now stands. Then report `NNN-slug: held until <numbers> land`, and
    that `/sdlc:status` and the board name `/sdlc-factory:build NNN` once they have. That ends the run
    for this change.

    ''')
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q -n 4 tests/test_skills.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 84%]
    ........................................................................ [ 98%]
    .........                                                                [100%]
    513 passed in 2.63s

### Call 61

Command:
    grep -n "^| \`stage\|parked.md\|^  runs/\|^    runs/\|  parked\.md\| stage <NNN>\|\`stage\`" plugins/factory/README.md | head -20; grep -n "→ /sdlc-factory\|waits on\|opened by autopilot\|· gate green\|plan mode, then build" docs/REFERENCE.md | head
Exit: 0
Output:
    410:| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in | the next step taken: the loop names it until it runs |
    541:  runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
    544:  runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and
    566:  runs/spec-draft.md            the spec-writer's draft, whole, which write-spec copies into
    568:  runs/spec-questions.md        the open questions it resolved and left, after the draft's ---
    569:  runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
    570:  runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
    573:  runs/ejections.jsonl          each time a landing train put the change back: when (at), its
    579:  runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
    585:  runs/step.md                  the step the supervisor's last reading named, for the board's
    600:  runs/spec-draft.md            the spec-writer's draft; moved into the change's runs/ with the
    602:  runs/spec-questions.md        its questions; runs/spec-writer.sessions and runs/costs.jsonl,
    255:### A host resource the check waits on: the factory's `[park]`
    565:the main checkout's register, which must be clean and on the base branch, so it never waits on
    630:records anymore, which includes one whose send-back failed, or that waits on that push, flagged
    681:tier <1|2>`, with `after <slug>` for one that waits on another group and `— <words>` for the
    687:gave the change it waits on. The session stays where it started, and the same command run again
    726:read runs/stopped.md` for a record that won't read, `stopped: free what it waits on and rerun`
    825:what it waits on there (`waiting to stack on 140`), the current step timed against closed
    903:and `/sdlc:status` read the record (`· gate green` or `· gate red` on the change's line) only while

### Call 62

Command:
    sed -n 536,546p plugins/factory/README.md; grep -n "^##\|command\b.*|" plugins/factory/README.md | head -40; sed -n 815,830p docs/REFERENCE.md
Exit: 0
Output:
    738:## Autopilot
    834:### Why these defaults
    861:## Mechanism
    910:## License
    run against the median time that step took at that tier in the last 20 closed factory changes, a
    bar labelled an estimate that never fills past 95%, or its elapsed time alone with fewer than 3 of
    them; a Tier 2's card adds how many of the files `plan.md`'s `## Files to change` names its branch
    has touched (so an overriding `.sdlc/templates/plan.md` keeps that heading). A change the factory
    is landing shows the landing's track instead (its acceptance checks or cases, then ship, rebase,
    resolving, stacking or waiting, gate, acceptance run again after the commit, review, arbitrate,
    close), from the
    `runs/land-step.md` each landing command writes as it starts its step: the landing round, how
    often the base branch has moved out of `[land] moves`, register-only moves aside, a change's
    place in a train (`2 of 3`) and
    what it waits on there (`waiting to stack on 140`), the current step timed against closed
    changes' landings (each step's time is kept in `runs/land-times.jsonl` as the next replaces it),
    or, for a step with no history or one that is open-ended (a conflict, a fix, a mend, a paid case
    run, a turn in a train), its elapsed time and `running`, never a made-up bar; and a stopped
    landing marked at its step with why, in Landing before its commit and after. Its next step names the landing, not
    `/sdlc:close` or `/sdlc:ship`, while it runs; once it stops, the card is in Needs you (`landing

### Call 63

Command:
    grep -n "write-spec" plugins/factory/README.md | head; sed -n 30,48p plugins/factory/README.md; sed -n 896,910p docs/REFERENCE.md
Exit: 0
Output:
    What stays deterministic, and the person's, is manual mode's:

    - **The stages.** `factory.py` refuses a step the change's tier and `stage:` don't allow, and
      moves `stage:` only as far as `test`: `shipped` is `sdlc.py ship`'s alone.
    the record is vouched for first in the factory's records ledger, `sdlc-factory-records.jsonl` in the
    git common dir, outside every worktree, and the factory reads a green hand gate only while a line
    there vouches for it, so a `build/gate.md` written by hand clears nothing; `sdlc.py gate` refuses
    to add to a record the ledger doesn't vouch for (remove it and run the gate again). The ledger
    protects against an agent's Edit and Write tools, which work in the change's worktree, not against
    a shell command that can reach the git common dir. It is the person's step after building, never
    pre-approved, since it runs a command: no skill runs it, and ship's own gate is unchanged. The board
    and `/sdlc:status` read the record (`· gate green` or `· gate red` on the change's line) only while
    it is current, and ship commits it with the change's folder. While `sdlc-factory` is enabled,
    the hand gate shares the factory's gate slots (`gate_jobs`, read from the base branch's
    `.sdlc/factory.toml`, 1 by default), so a hand gate and the factory's gates never run more checks
    at once than that. A hand gate that finds every slot taken prints `NNN-slug: waiting for a gate
    slot (1 of 1 in use), up to 30 minutes`, and its wait is not in its `Seconds:`; when no slot comes
    free in 30 minutes it refuses with `no gate slot came free in 30 minutes (…): nothing was judged,
    run it again`, exits 1, and leaves the record as it was. Like the factory's gate, it waits out

### Call 64

Command:
    sed -n 850,866p docs/REFERENCE.md
Exit: 0
Output:
    builds, and every open nit, the total of the themes `/sdlc:status` prints), and a click on the
    count opens the register in the drawer as `status --all` ranks and groups it, never ranked
    again: each theme's seeds with their kind, severity or cost, priority, age, `Issue:` and `After:`
    lines and the command that starts each, the command that takes a theme's ideas as one change, and
    the seeds still waiting on another, each under its theme; the one `status` recommends next is
    marked, and named at the top. A seed group `/sdlc-factory:build <register id>` is drafting before
    any change exists (its folder under `.sdlc/reports/seeds/`) is a card of its own in Designing, by
    its ids and title, saying whether it is drafting its intent, its spec-writer is running (and for
    how long, until the agent's 3-hour timeout), its draft waits for your yes, or a Tier 2 has no
    spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card
    takes its place, or `seed --discard` removes the folder. A
    click opens
    any file in the change's folder, a markdown file rendered (its text never parsed as HTML; a link
    followed only to the web, in a new tab, or to another file of the change) with a `Raw` toggle for
    its exact text. It writes nothing, answers only `GET` for the page, `/state.json`,
    `/file` (one file inside the folder of a change it shows) and `/autopilot` (the current run's
    `escalations.md` or `summary.md`), refuses a request naming another host,

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old[:50])
        p.write_text(t.replace(old, new), newline="\n")

    rep("docs/REFERENCE.md", """takes its place, or `seed --discard` removes the folder. A
    click opens""", """takes its place, or `seed --discard` removes the folder. A change whose `depends_on:` names an
    open change (one in `/sdlc:status`'s open or Landing lists, not dropped) carries `waits on 288,
    290` on its `/sdlc:status` line and its card. A change `/sdlc-factory:build` held until those land
    (its `runs/held.md`, at `plan` or `design`) stays in Planned or Designing, never Needs you. Its
    next step, on the card and as `/sdlc:status`'s `→` line, is `waits on 288, 290 to land, then
    /sdlc-factory:build NNN` while any is open, and `/sdlc-factory:build NNN` once none is. A
    click opens""")

    rep("plugins/factory/README.md", """(`seed <id> --discard`) and leaves the seeds in the register. A `;` batch goes through
    `/sdlc:intent`.
    """, """(`seed <id> --discard`) and leaves the seeds in the register. A `;` batch goes through
    `/sdlc:intent`.

    A change that should land after others can be opened now and built later. `start` reads its
    `depends_on:` and gives `waits_on`: each change it names that has no `Close` commit on the base
    branch yet. It also proposes each other open change whose diff touches a path the intent or spec
    (or a seed's drafts) names, for the person to confirm. With any, on a change no builder has
    started, the question's first answer is `yes, hold until <numbers> land`. That answer opens the
    change, for a seed through `open-seed` and for a Tier 2 through `write-spec` and `stage design`.
    It then runs `hold <NNN> --on <numbers>`, which sets `depends_on:` in place, writes `runs/held.md`
    and starts no agent. `/sdlc:status` and the board show what the change waits on, and name
    `/sdlc-factory:build NNN` once the last of those has closed.
    """)

    rep("plugins/factory/README.md", """  runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and
    """, """  runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; written
                                    by hold, read by status and the board at plan or design
      runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and
    """)

    rep("docs/PROCESS.md", "calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage<br/>",
        "calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold<br/>")
    EOF
    uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_registry.py tests/test_surface.py tests/test_nothing_local.py 2>&1 | tail -4
Exit: 0
Output:
    bringing up nodes...

    ........................................................                 [100%]
    56 passed in 10.30s

### Call 66

Command:
    uv run --group dev ruff format scripts/sdlc.py scripts/board.py scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_sdlc.py tests/test_board.py && uv run --group dev ruff check . 2>&1 | tail -20
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    5 files reformatted, 4 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (101 > 100)
        --> tests/test_factory_seed.py:1136:101
         |
    1134 |     number = name.split("-")[0]
    1135 |     tree, change = _change_of(root, name)
    1136 |     for step in ((factory.cmd_write_spec, tree, number), (factory.cmd_stage, tree, number, "design"),
         |                                                                                                     ^
    1137 |                  (factory.cmd_hold, tree, number, "007")):  # fmt: skip
    1138 |         code, out = _run(capsys, *step)
         |

    Found 1 error.
    [This command modified 5 files you've previously read: tests/test_factory.py, tests/test_modules.py, tests/test_board.py, tests/test_factory_seed.py, tests/test_sdlc.py. Call Read before editing.]

### Call 67

Command:
    sed -n 1130,1140p tests/test_factory_seed.py
Exit: 0
Output:
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0, out
        name = out["change"]
        number = name.split("-")[0]
        tree, change = _change_of(root, name)
        for step in ((factory.cmd_write_spec, tree, number), (factory.cmd_stage, tree, number, "design"),
                     (factory.cmd_hold, tree, number, "007")):  # fmt: skip
            code, out = _run(capsys, *step)
            assert code == 0, out
        meta = factory.frontmatter((change / "intent.md").read_text(encoding="utf-8"))

### Call 68

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    377 files already formatted

### Call 69

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_board.py tests/test_sdlc.py tests/test_skills.py
Exit: 0
Output:
    .............sssssss...............sssss.........s.......s......s.....s. [ 10%]
    ...s.................................................................... [ 15%]
    ........................................................................ [ 20%]
    ..........................................................ss............ [ 25%]
    .........................s.ss........................................... [ 31%]
    ........................................................................ [ 36%]
    ........................................................................ [ 41%]
    ........................................................................ [ 46%]
    ........................................................................ [ 51%]
    ........................................................................ [ 56%]
    ........................................................................ [ 62%]
    ........................................................................ [ 67%]
    ........................................................................ [ 72%]
    ........................................................................ [ 77%]
    ........................................................................ [ 82%]
    ........................................................................ [ 87%]
    ........................................................................ [ 93%]
    ........................................................................ [ 98%]
    .......................                                                  [100%]
    1362 passed, 29 skipped in 79.95s (0:01:19)

### Call 70

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 291
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/291-hold-until-dependencies-land/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 71

Command:
    git log --oneline -1 && git status --short
Exit: 0
Output:
    65a6a712 Close 289-landing-lands-first-time
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory_seed.py
     M tests/test_modules.py
     M tests/test_sdlc.py
    ?? .sdlc/work/291-hold-until-dependencies-land/
    ?? tests/test_factory.py

