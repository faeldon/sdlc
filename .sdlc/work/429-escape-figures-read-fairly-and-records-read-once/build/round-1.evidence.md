# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e220720b-94dc-4119-bd12-e5bed3da555e
Task: build

### Call 1

Command:
    ls .sdlc/work/429-*/ && cat .sdlc/work/429-*/intent.md .sdlc/work/429-*/spec.md && cat .sdlc/work/429-*/decisions.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
    - **Changing `_on_paths()` to the new rule.** The factory's eval scores reviewer `CHANGE:` lines with its pinned copy, and there sharing the path is the right question. A second reading beside it leaves the eval alone.
    - **Matching a finding to a bug by word overlap, or by a model's judgment in the script.** Overlap counts the same false hits sharing a file did, and the script makes no judgment calls. The `sdlc:insight` agents still read the titles beside
    - **A memo inside `_records_at()` alone.** It misses the repeated `closed_changes()` walks and `_review_at()`, which the intent lists among the repeats.
    - **A cache across calls or on disk.** Ruled out by the intent's constraint, and it would go stale on the next commit.
    - **Rewriting the reads as one `git cat-file --batch` stream.** It is larger and touches every reader. It stays open as a later change if R10's after-profile still shows per-change cost dominated by process starts.

    ## Verification

    - `./check.sh` should be green, with nothing skipped that was not skipped before.
    - `uv run --group dev pytest -q tests/test_bugs.py tests/test_retro.py tests/test_factory_eval.py tests/test_skills.py -n auto --dist worksteal` should pass, including R1–R14's new tests.
    - `uv run --group dev pytest -q tests/test_retro.py -p no:randomly --durations=0 -n 0`, run before and after, should show the summed durations recorded in `notes.md` dropping (R10).
    - `uv run --quiet --script scripts/sdlc.py retro --json` in this repo should give `bugs.rate.window` with the old `rate` equal to the 2026-12-11 report's figure over the same window, plus `by_close`, `older`, `by_version.shown`/`not_yet`, a
    - The change's `checks.md` sections *Escape findings read by names* and *Profile recorded* should exit 0.
    - The person's check: read the rendered Escapes part of a report from `retro_report()` on this repo. Confirm the two readings' labels say which is which, the version table names its horizon, and the old figure reads as before.

    (eval):1: no matches found: .sdlc/work/429-*/decisions.md
    ?? .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/
    3ad16418 Retire 2026-12-10-6
    3cc8fadf Retire 2026-11-10-2
    2f1c57e7 Retire 2026-10-26-13

### Call 2

Command:
    cat .sdlc/work/429-*/plan.md; ls -R .sdlc/work/429-*/runs; wc -l scripts/retro.py scripts/sdlc.py tests/test_retro.py tests/test_bugs.py; echo $SDLC_CPUS
Exit: 0
Output:
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
        6047 scripts/retro.py
       12810 scripts/sdlc.py
        7206 tests/test_retro.py
        1066 tests/test_bugs.py
       27129 total
    1

### Call 3

Command:
    grep -n "^def \|^    def " scripts/retro.py | awk -F: '$1>4850 && $1<5250'; grep -n "def _git\b\|^def _git(\|_GIT_\|def git_memo\|def _days_between\|def names_change\|def parse_entries\|def bug_entries\|def closed_changes" scripts/sdlc.py
Exit: 75
Output:
    429-escape-figures-read-fairly-and-records-read-once: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 4

Command:
    grep -n "^def \|^    def " scripts/retro.py | awk -F: '$1>4850 && $1<5250'; grep -n "^def _git(\|_GIT_\|def git_memo\|def _days_between\|def names_change\|def parse_entries\|def bug_entries\|def closed_changes" scripts/sdlc.py
Exit: 0
Output:
    4893:def bugs_retro(home: Path, cfg: dict, since: dict | None, changes: list[dict], today: date) -> dict:
    4922:    def in_window(reported: str | None) -> bool:
    4940:    def introducer(by: str) -> str | None:
    4945:    def review(name: str) -> dict:
    5006:    def window_rate(first: str | None, last: str | None, closed: int, way: str | None = None):
    5050:    def by_severity(rows: list[dict] | list[str]) -> dict[str, int]:
    5093:def _review_sources(changes: list[dict], review) -> tuple[dict[str, dict], int]:
    5125:def _landing_catches(changes: list[dict], review) -> dict[str, int]:
    5146:def _bug_paths(raw: object) -> list[str] | None:
    5156:def _on_paths(evidence: str, paths: list[str] | None) -> bool | None:
    5169:def _review_at(home: Path, name: str, sha: str, counts: dict | None) -> dict:
    5215:def host_list(text: str) -> tuple[list[Path], list[Path]]:
    5230:def _git_dir(path: Path) -> bool:
    5234:def read_host(path: Path) -> dict | str:
    815:def _git(root: Path, *args: str) -> str | None:
    1084:def names_change(name: str, ident: str) -> bool:
    1729:def parse_entries(text: str) -> list[dict]:
    1993:def bug_entries(root: Path, words: list[str] | None = None) -> tuple[list[dict], list[str]]:
    7745:def closed_changes(
    8750:def _days_between(start: str, end: str) -> int | None:

### Call 5

Command:
    sed -n 4893,5215p scripts/retro.py
Exit: 0
Output:
    # What `versions` counts (288): a host reading this plugin in place, or updated since, runs a
    # newer one than its record says, so no host is ever called behind on it.
    SETUP_RECORDED_NOTE = (
        "The version each host's setup last recorded, in its .sdlc/setup.json: not the version it runs."
    )
    # Why a listed host couldn't be read, each a fixed word (R5).
    UNREADABLE = ("missing", "not-a-repo", "no-base", "failed")
    # What a host holds that no figure here reads, and what would measure it.
    HOSTS_UNMEASURED = [
        {
            "signal": "friction in a host's sessions outside a change (refusals, prompts, errors)",
            "needs": "a count read from those sessions' transcripts, which this retro never reads",
        },
    ]
    TIERS = ("0", "1", "2")
    # The `Sdlc-Totals` and `Sdlc-Stage` fields a host's records keep: numbers alone.
    HOST_NUMBERS = (*COMPARED, "target", "allowance", "gate", "extra", "harness", "command")


    def host_list(text: str) -> tuple[list[Path], list[Path]]:

### Call 6

Command:
    sed -n 800,850p scripts/sdlc.py; grep -n "_GIT_KEPT\|def git_memo\|def _git_class\|def git_memo_off\|_GIT_MEMO" plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
        env: dict[str, str] | None = None,
        prefix: str | None = None,
    547:_GIT_MEMO: dict | None = None
    550:_GIT_KEPT = frozenset({"rev-parse", "show", "log", "merge-base", "rev-list", "cat-file", "ls-tree"})
    560:def git_memo():
    569:    global _GIT_MEMO
    570:    if _GIT_MEMO is not None or not _main_thread():
    573:    _GIT_MEMO = {}
    577:        _GIT_MEMO = None
    610:def git_memo_off():
    617:    global _GIT_MEMO
    618:    outer, _GIT_MEMO = _GIT_MEMO, None
    624:        _GIT_MEMO = outer
    627:def _git_class(args: tuple[str, ...] | list[str]) -> str:
    629:    (`_GIT_KEPT`, `diff` naming two revisions, `branch --show-current`, `worktree list
    638:    if verb in _GIT_KEPT:
    659:    if _GIT_MEMO is not None:
    660:        _GIT_MEMO.clear()
    672:    memo = _GIT_MEMO if _main_thread() else None
    673:    cls = _git_class(args) if _GIT_MEMO is not None else "pass"

### Call 7

Command:
    sed -n 535,720p plugins/factory/scripts/factory.py
Exit: 75
Output:
    429-escape-figures-read-fairly-and-records-read-once: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 8

Command:
    grep -n "^def retro\b\|^def retro(\|^def retro_report\|^def retro_insights\|^def _evidence\|^def report_figures\|^def process_views\|^def render_report\|^def _records_at\|^def _plugin_version\|^def _version_order\|^def _table\|^RATE_MIN_CHANGES\|^RETIRE_AFTER\|^def _way\|^WAYS" scripts/retro.py; grep -n "def cmd_retro_commit\|^import\|^from\|^def _main_thread" scripts/sdlc.py | head -30
Exit: 0
Output:
    53:import math
    54:import ntpath
    55:import os
    56:import posixpath
    57:import re
    58:import shlex
    59:import shutil
    60:import subprocess
    61:import sys
    62:import tempfile
    63:import time
    64:import tomllib
    65:import unicodedata
    66:from collections import Counter
    67:from collections.abc import Callable, Iterator
    68:from contextlib import contextmanager, nullcontext, suppress
    69:from datetime import UTC, date, datetime
    70:from pathlib import Path, PurePosixPath
    72:import frontmatter
    73:import yaml

### Call 9

Command:
    sed -n 185,260p scripts/retro.py; sed -n 925,1005p scripts/retro.py; sed -n 3466,3545p scripts/retro.py; sed -n 4525,4545p scripts/retro.py; sed -n 5861,5880p scripts/retro.py; grep -n "threading" scripts/sdlc.py | head
Exit: 0
Output:
    def retro_insights(home: Path, cfg: dict, today: date | None = None) -> dict:
        """`retro --insights` (189 R3, R4): each question `insight_questions()` gives, with its
        figures (`insight_bundles()`), and `problems`, the question doc's. The figures are `retro()`'s
        with every host command list emptied, so none runs and no output of one is in a bundle.
        Read-only."""
        quiet = {**cfg, "retro": {**cfg["retro"], **{k: [] for k in HOST_COMMANDS}}}
        out = _lean_out(retro(home, quiet, today), metrics=False)
        out = json.loads(json.dumps(out, default=str))  # what an agent is shown, as `retro` prints it
        questions, problems = insight_questions(home, cfg)
        return {
            "questions": insight_bundles(out, questions, sdlc._own_repo(home)),
            "problems": problems,
        }


    def cmd_retro(
        root: Path, metrics: bool = False, report: bool = False, insights: bool = False
    ) -> int:
        """The retrospective's counts as JSON, each change's measured numbers only with `metrics`
        (their medians are always there), or with `report` the report `retro-commit` would write, as

### Call 10

Command:
    grep -n "escape\|Escape" scripts/retro.py | grep -v "^49[0-9][0-9]\|^50[0-9][0-9]" | head -80
Exit: 0
Output:
    3171:        "escapes": _table(
    3173:            [[process["escapes"][k]
    3232:            "Escapes:\n\n" + values["escapes"], "Rework:\n\n" + values["rework"],
    3408:    only with `surface`, which only the plugin's own repo passes. The escape rate's last and trend
    3409:    are `process.escapes`' own. Pure."""
    3425:        # No change of the way: the escape rate's reason, not the coverage's (seed 2026-11-20-24).
    3431:    esc = process["escapes"]
    3432:    add("Quality", "headline", "Escape rate", "per change", esc["rate"], w["closed"], esc,
    3445:        got = ways["escapes"][way]
    3446:        add("Autonomy", "guardrail", f"Escape rate, {said}", "per change", got["rate"],
    3893:    named = re.compile(r"(?<![\w.])(" + "|".join(map(re.escape, names)) + r")(?![\w])")
    4368:    unescaped (`core.quotePath=false`), as the record prefixes they are compared with are."""
    4897:    to fix, the open ones by age, and the escapes: each introducing change with its tier, and how
    4898:    many no one attributed. Each escape and the window's rate (`by_way`) are also given by the
    5157:    """Whether a finding's `Evidence:` path is one of an escaped bug's paths, under one, or holds
    5299:    when it closed or stopped, its escape counts, and its numbers. Names, titles, prompts' and
    5366:    keys = ("closed", "dropped", "by_way", "tiers", "dropped_at", "escapes", "prompts", "metrics",
    5383:        "escapes": {
    5661:        "process.escapes", "process.rework", "process.review_sources", "rework_questions", "bugs",
    5663:        "hosts.window.escapes", "hosts.window.dropped_at", "spec",

### Call 11

Command:
    sed -n 2135,2160p scripts/retro.py; sed -n 3160,3240p scripts/retro.py; grep -rn "on_paths\|on its paths\|escape" skills/retro/SKILL.md | head -20; grep -n "on_paths\|shares a file\|escape" docs/REFERENCE.md | head -20
Exit: 0
Output:
    skills/retro/SKILL.md:128:- Trust: `process.lead`, `process.escapes`, `metrics` and `spend` each carry `coverage`
    skills/retro/SKILL.md:302:   Then `bugs`: what got through. Weigh each escape against the introducing change's tier: a
    skills/retro/SKILL.md:305:   - **no finding `on_paths`**: the passes missed it, a class the review doesn't look for;
    skills/retro/SKILL.md:306:   - **a finding `on_paths` answered `wrong`, `minor`, `intentional` or `recorded`**: the review
    skills/retro/SKILL.md:313:   the change and the findings it rests on. Say how many are `unattributed`, since an escape no
    skills/retro/SKILL.md:318:   whichever the escapes point to. On `down` or `flat` with `review.sensitive` or
    1506:to fix, the open ones by age, and the escapes: each introducing change with its tier, its `way`
    1508:and their paths (`escaped`), and the review it got (`review`): `state` is `file` when its
    1509:`findings.md` is in history, each finding marked `on_paths` when its `Evidence:` sits on a bug's
    1512:(`unattributed`); `rate`, the escapes per closed change in this window (with `window.by_way`,
    1544:and `escapes`
    1589:Each headline says how far it can be trusted. `process.lead`, `process.escapes`, `metrics` (the
    1938:pipeline's gates and landing), *Quality* (escapes, who found what, rework, and the pipeline's red
    1956:rework links per closed change, the escape rate, the person's median response by tier, questions
    1957:answered per factory change, the escape rate by way, the median dollars per landed change by tier,
    1962:the escape rate and lead time by way `no <way> change in the window`, the commits outside the
    1969:table as the indicators are (the escape rate keeps `process.escapes`' own `previous` and `trend`),
    2027:(`{{cycle}}`, `{{throughput}}`, `{{time}}`, `{{capacity}}`, `{{rework}}`, `{{escapes}}`) still
    2032:escaped as `\|`, a missing figure `—`, a change signed `+3` or `−2`), or one sentence saying it
    2036:process doc, the review doc or `.sdlc/config.toml`: a lesson an escape holds for the review (a

### Call 12

Command:
    grep -n "^def \|^@pytest" tests/test_bugs.py | head -80
Exit: 75
Output:
    429-escape-figures-read-fairly-and-records-read-once: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 13

Command:
    grep -n "bugs_retro\|on_paths\|def _closed_fixing\|rate\"\]\[\"window\|by_way\"\]" tests/test_retro.py tests/test_bugs.py | head -50
Exit: 0
Output:
    tests/test_retro.py:187:    "retro", "_change_rows", "_kind", "_line_counts", "_architecture", "bugs_retro", "_bug_paths",
    tests/test_retro.py:188:    "_on_paths", "_review_at", "cmd_retro", "RERANK_KEYS", "register_drift", "cmd_retro_commit",
    tests/test_retro.py:608:    window = bugs["rate"]["window"]
    tests/test_retro.py:609:    assert window["by_way"] == {
    tests/test_retro.py:614:    assert sum(w["escapes"] for w in window["by_way"].values()) == window["escapes"] == 3
    tests/test_retro.py:5197:    assert out["by_way"]["changes"] == {"factory": 0, "manual": 0, "unknown": 1}
    tests/test_retro.py:5209:    by_way = out["by_way"]
    tests/test_retro.py:5223:    assert lean == out["bugs"]["rate"]["window"]["by_way"]
    tests/test_retro.py:5236:    cost = _retro(root)["by_way"]["cost"]
    tests/test_retro.py:5762:    tput = _retro(root)["by_way"]["throughput"]["factory"]
    tests/test_retro.py:5802:        out = sdlc.retro.bugs_retro(root, cfg, None, changes, date(2026, 10, 24))
    tests/test_retro.py:5804:        assert out["rate"]["window"]["by_way"]["manual"] == {
    tests/test_retro.py:5853:        out["process"], out["autonomy"], out["by_way"], out["cost"],
    tests/test_bugs.py:870:    found = [(f["id"], f["disposition"], f["on_paths"]) for f in review["findings"]]
    tests/test_bugs.py:889:    assert sdlc.retro._on_paths(evidence, paths) is on
    tests/test_bugs.py:946:    assert out["rate"]["window"]["escapes"] == 0, "a retired or unattributed bug never counts"

### Call 14

Command:
    grep -n "^def _\|^def test_.*factory" tests/test_retro.py | head -80
Exit: 0
Output:
    4780:def _cost_window(root: Path) -> None:
    4888:def _rework_window(root: Path, verified: bool = True) -> None:
    4969:def _rework_more(root: Path) -> None:
    5107:def _versions_window(root: Path) -> None:
    5182:def _by_hand(root: Path, name: str, tokens: tuple[int, int, int], **kw) -> None:
    5331:def _gate_file(*attempts: tuple) -> str:
    5347:def _land_step(moves: int = 0) -> str:
    5351:def _pipeline(root: Path) -> dict:
    5355:def _nulls_and_ns(value, path=()) -> list[tuple]:
    5367:def test_pipeline_is_null_with_no_factory_change(tmp_path: Path) -> None:
    5425:def _train_record(name: str, k: int, *gates: str) -> str:
    5472:def _ejected(*causes: str) -> str:
    5580:def _hand(root: Path, subject: str, files: dict[str, str]) -> str:
    5595:def _register(*ids: str) -> str:
    5599:def _workarounds(root: Path) -> dict:
    5697:def test_with_no_factory_change_the_overrides_are_null(tmp_path: Path) -> None:
    5710:def _factory_texts(name: str, rows: list[dict], asks: int = 0, garbled: bool = False) -> dict:
    5723:def test_overrides_are_read_from_each_factory_changes_commit(tmp_path: Path) -> None:
    5777:def _bugs_from_one_change(root: Path, bugs: int) -> None:
    5851:def _card(out: dict, own: bool = False, last: dict | None = None) -> dict:

### Call 15

Command:
    grep -n "^FACTORY\b\|^FACTORY =\|^FACTORY=" -A3 tests/test_retro.py; grep -n "Sdlc-Runtime" tests/test_retro.py | head -5; grep -n "^def _report\|^def _part" -A6 tests/test_retro.py
Exit: 0
Output:
    4779-
    4780-def _cost_window(root: Path) -> None:
    4400:    return ("Sdlc-Mode: manual", f"Sdlc-Runtime: {runtime}")
    4404:    """Two retrospectives: 002 and 003 in the last window (003 from before `Sdlc-Runtime`, with a
    5115:        trailers = (*FACTORY, *((f"Sdlc-Runtime: {runtime}",) if runtime else ()))
    6038:def _part(text: str, heading: str) -> str:
    6039-    return text.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]
    6040-
    6041-
    6042-def _factory_window(root: Path) -> None:
    6043-    _factory(root, "001-reopen-drafts", {"decision.md": READY})
    6044-    _close(root, "002-draft-titles", trailers=("Sdlc-Mode: manual",))
    --
    6047:def _report(root: Path) -> str:
    6048-    return sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    6049-
    6050-
    6051-def test_the_report_s_sections_come_in_order(tmp_path: Path) -> None:
    6052-    """184 R1: the template's `##` sections, in order, each with its one placeholder, and none
    6053-    left in the report."""

### Call 16

Command:
    uv run --group dev pytest -q tests/test_retro.py -p no:randomly --durations=0 -n 0 > /tmp/429-before-durations.txt 2>&1; echo done $?
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b40s90ylr. Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-429-escape-figures-read-fairly-and-records-read-once/e220720b-94dc-4119-bd12-e5b

### Call 17

Command:
    mkdir -p /tmp/429prof && cat > /tmp/429prof/profile.py <<'EOF'
    """Count the git processes one retro() starts, by the function that called `_git()`, on a
    fixture of N factory changes. Usage: profile.py <tests/test_retro.py> <N> [<N2>]"""
    import collections, importlib.util, subprocess, sys, tempfile, traceback, json
    from datetime import date
    from pathlib import Path

    spec = importlib.util.spec_from_file_location("tr", sys.argv[1])
    tr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tr)
    sdlc = tr.sdlc

    FINDINGS = "# Findings\n\n> x\n\n## F1. [important] [correctness] A draft saved twice\n\nEvidence: src/drafts.py:3\nClass: a write with no check\nDisposition: fixed\n"


    def build(root: Path, n: int) -> None:
        bugs = []
        for i in range(n):
            name = f"{i + 1:03d}-draft-part{i}"
            files = {
                "decision.md": tr.READY,
                "findings.md": FINDINGS,
                "build/round-1.md": "# Round 1\n\nBuilt.\n",
                "runs/costs.jsonl": tr._row("b", 1.0, task="build", round=1) + "\n",
                "runs/ejections.jsonl": json.dumps({"at": "2026-10-01T10:00:00Z", "land": 1, "cause": "gate"}) + "\n",
            }
            tr._factory(root, name, files, trailers=(*tr.FACTORY, "Sdlc-Runtime: plugin=1.9.0"))
            bugs.append(f"## [2026-10-1{i % 9}-{i + 1}] [bug] Bug {i}\n\nWhat happens.\n\nSeverity: high\nPaths: src/drafts.py\nIntroduced by: {name}\n\n")
        (root / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
        (root / ".sdlc" / "work" / "inbox.md").write_text("# Inbox\n\n" + "".join(bugs), encoding="utf-8")
        tr._git(root, "add", "-A")
        tr._git(root, "commit", "-q", "-m", "File the bugs")


    def count(n: int) -> collections.Counter:
        tmp = Path(tempfile.mkdtemp())
        root = tr._repo(tmp)
        build(root, n)
        cfg = sdlc.load_config(root)[0]
        seen: collections.Counter = collections.Counter()
        real = subprocess.run

        def run(argv, *a, **kw):
            if argv and argv[0] == "git":
                stack = traceback.extract_stack()[:-1]
                names = [f.name for f in stack]
                i = max(j for j, f in enumerate(names) if f in ("_git", "run") or True and j < len(names))
                # the caller of `_git()`, else the direct caller
                if "_git" in names:
                    k = len(names) - 1 - names[::-1].index("_git")
                    seen[names[k - 1]] += 1
                else:
                    seen[names[-1]] += 1
            return real(argv, *a, **kw)

        subprocess.run = run
        try:
            sdlc.retro.retro(root, cfg, date(2026, 10, 24))
        finally:
            subprocess.run = real
        return seen


    if __name__ == "__main__":
        ns = [int(a) for a in sys.argv[2:]]
        got = {n: count(n) for n in ns}
        callers = sorted(set().union(*got.values()), key=lambda c: -got[ns[-1]][c])
        print("| caller | " + " | ".join(f"N={n}" for n in ns) + " |")
        print("|---|" + "---|" * len(ns))
        for c in callers:
            print(f"| `{c}` | " + " | ".join(str(got[n][c]) for n in ns) + " |")
        print("| **total** | " + " | ".join(str(sum(got[n].values())) for n in ns) + " |")
        if len(ns) == 2:
            a, b = ns
            print(f"\nper change: {(sum(got[b].values()) - sum(got[a].values())) / (b - a):.1f}")
    EOF
    cd <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once && uv run --group dev python /tmp/429prof/profile.py tests/test_retro.py 5 10
Exit: 0
Output:
    | `_config_at` | 4 | 4 |
    | `retrospectives` | 3 | 3 |
    | `_checkouts` | 2 | 2 |
    | `dropped_changes` | 2 | 2 |
    | `_log_blocks` | 2 | 2 |
    | `_release_tags` | 2 | 2 |
    | `_host_cases` | 2 | 2 |
    | `git_common_dir` | 1 | 1 |
    | `_keys_set` | 1 | 1 |
    | `bugs_retro` | 1 | 1 |
    | `work_ignored` | 1 | 1 |
    | `folder_ignores` | 1 | 1 |
    | `_tag_times` | 1 | 1 |
    | `_line_counts` | 1 | 1 |
    | `_lookback` | 1 | 1 |
    | `_adoption_commit` | 1 | 1 |
    | `_footprint` | 1 | 1 |
    | **total** | 297 | 562 |

    per change: 53.0

### Call 18

Command:
    tail -5 /tmp/429-before-durations.txt; grep -E "^[0-9.]+s (call|setup|teardown)" /tmp/429-before-durations.txt | awk '{s+=$1} END {printf "summed: %.1f s over %d entries\n", s, NR}'
Exit: 0
Output:
    0.01s call     tests/test_retro.py::test_a_truncated_report_is_a_failure_not_a_partial_read
    0.01s call     tests/test_retro.py::test_slow_needs_ten_times_the_median_and_a_second[4.0-True]

    (815 durations < 0.005s hidden.  Use -vv to show these durations.)
    354 passed in 236.89s (0:03:56)
    summed: 234.7 s over 247 entries

### Call 19

Command:
    cd /tmp/429prof && python3 - <<'EOF'
    p = open("profile.py").read()
    p = p.replace("    seen: collections.Counter = collections.Counter()\n", "    seen: collections.Counter = collections.Counter()\n    keys: set = set()\n")
    p = p.replace("        if argv and argv[0] == \"git\":\n", "        if argv and argv[0] == \"git\":\n            keys.add(tuple(argv))\n")
    p = p.replace("    return seen\n", "    seen[\"(distinct argvs)\"] = -len(keys)\n    return seen\n")
    open("profile.py", "w").write(p)
    EOF
    grep -n "distinct\|keys" profile.py
Exit: 0
Output:
    40:    keys: set = set()
    45:            keys.add(tuple(argv))
    62:    seen["(distinct argvs)"] = -len(keys)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once

### Call 20

Command:
    cd /tmp/429prof && python3 - <<'EOF'
    p = open("profile.py").read()
    p = p.replace('    seen["(distinct argvs)"] = -len(keys)\n    return seen\n', '    DISTINCT[n] = len(keys)\n    return seen\n')
    p = p.replace("def count(n: int)", "DISTINCT = {}\n\n\ndef count(n: int)")
    p = p.replace('    if len(ns) == 2:', '    print("| distinct argvs | " + " | ".join(str(DISTINCT[n]) for n in ns) + " |")\n    if len(ns) == 2:')
    open("profile.py", "w").write(p)
    EOF
    cd <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once && uv run --group dev python /tmp/429prof/profile.py tests/test_retro.py 5 10 | tail -6
Exit: 0
Output:
    | `git_common_dir` | 1 | 1 |
    | `work_ignored` | 1 | 1 |
    | **total** | 297 | 562 |
    | distinct argvs | 191 | 361 |

    per change: 53.0

### Call 21

Command:
    grep -rn "Previous rate\|Median days to fix\|\"escapes\": {\"reported\"\|escapes\"\] ==\|\[\"escapes\"\] == {" tests/ | head; grep -n "^from datetime\|^import" scripts/retro.py | head; grep -n "def last_retrospective" -A15 scripts/sdlc.py | head -25
Exit: 0
Output:
    30:import statistics
    31:import subprocess
    32:import tomllib
    34:from datetime import date, datetime, timedelta
    8773:def last_retrospective(home: Path, trunk: str | None) -> dict | None:
    8774-    """The newest retrospective, the boundary of the next one."""
    8775-    return next(iter(retrospectives(home, trunk)), None)
    8776-
    8777-
    8778-def _release_tags(home: Path, cfg: dict, since: dict | None) -> list[dict]:
    8779-    """The release tags on the base branch after the last retrospective, oldest first."""
    8780-    trunk = cfg["git"]["base"]
    8781-    if not trunk:
    8782-        return []
    8783-    pattern = cfg["release"]["tag"].replace("{version}", "*")
    8784-    fmt = "--format=%(refname:short)%00%(creatordate:short)"
    8785-    listed = _git(home, "tag", "--merged", trunk, "--list", pattern, "--sort=creatordate", fmt)
    8786-    tags = []
    8787-    for line in (listed or "").splitlines():
    8788-        tag, _, when = line.partition("\x00")

### Call 22

Command:
    uv run --group dev pytest -q -n 0 tests/test_bugs.py -k "by_close or older_change" 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_bugs.py::test_the_escape_rate_by_close_counts_bugs_by_their_change_s_window
    FAILED tests/test_bugs.py::test_an_escape_from_an_older_change_is_counted_older
    FAILED tests/test_bugs.py::test_without_two_retrospectives_the_window_before_has_no_by_close_reading
    3 failed, 59 deselected in 6.15s

### Call 23

Command:
    uv run --group dev pytest -q -n 0 tests/test_bugs.py -k "by_close or older_change" 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
    E       KeyError: 'by_close'
    E       KeyError: 'older'
    E       KeyError: 'by_close'

### Call 24

Command:
    uv run --group dev pytest -q -n 0 tests/test_bugs.py -k "by_close or older_change" 2>&1 | tail -3
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 59 deselected in 6.27s

### Call 25

Command:
    uv run --group dev pytest -q -n 0 tests/test_bugs.py -k "names_each_escape_reading" 2>&1 | grep -E "^E |passed|failed" | head -5; grep -n "def _sources_text" scripts/retro.py; grep -n "^    process = \|^    bugs = \|figures\[\"process\"\]\|figures.get(\"bugs\")" scripts/retro.py | sed -n 1,10p
Exit: 0
Output:
    E       assert '| Rate by report date | Previous rate by report date |' in "# Retrospective report\n\n> How the process ran from 2026-10-10 to 2026-10-25, from the numbers `/sdlc:close` recorde...: ejections —, stops —, fixes asked at landi
    1 failed, 62 deselected in 4.53s
    2423:def _sources_text(
    3146:    process = figures["process"]
    3496:    bugs = bugs_retro(home, cfg, since, changes, today)
    3499:    process = process_views(changes, dropped, rework, questions, bugs, since, today, previous)
    4574:    process = f["process"]

### Call 26

Command:
    uv run --group dev pytest -q -n 0 tests/test_bugs.py -k "names_each_escape_reading" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    1 passed, 62 deselected in 4.66s

### Call 27

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_bugs.py 2>&1 | grep -E "^FAILED|passed|failed" | head -10
Exit: 0
Output:
    FAILED tests/test_bugs.py::test_retro_counts_no_bugs_as_nothing - AssertionEr...
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-5-1-3-up]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-5-3-1-down]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-5-2-2-flat]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[4-5-1-3-unknown]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-4-1-3-unknown]
    6 failed, 57 passed in 32.86s

### Call 28

Command:
    uv run --group dev pytest -q -n 0 tests/test_bugs.py -k "by_version or horizon" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AttributeError: module 'sdlc_retro' has no attribute 'ESCAPE_HORIZON_DAYS'
    E       KeyError: 'by_version'
    2 failed, 63 deselected in 2.41s

### Call 29

Command:
    uv run --group dev pytest -q -n 0 tests/test_bugs.py -k "by_version or horizon" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       assert '| 1.9.0 | 1 | 1 | 1.0 |' in "# Retrospective report\n\n> How the process ran from the start of history to 2026-10-25, from the numbers `/sdlc:clos...: ejections —, stops —, fixes asked at landing —.\n\n## Hosts\n\nOther repo
    1 failed, 1 passed, 63 deselected in 3.84s

### Call 30

Command:
    uv run --group dev pytest -q -n 0 tests/test_bugs.py -k "short_of_the_horizon" 2>&1 | grep -o "By plugin version[^#]*Not yet[^.]*\.[^.]*\." | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 31

Command:
    uv run --group dev pytest -q -n 0 -vv tests/test_bugs.py -k "short_of_the_horizon" 2>&1 | grep -o "By plugin.\{0,400\}" | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 32

Command:
    uv run --group dev pytest -q -n 0 -vv tests/test_bugs.py -k "short_of_the_horizon" 2>&1 | grep -io "escape.\{0,300\}" | head -8
Exit: 0
Output:
    escape-figures-read-fairly-and-records-read-once/.venv/bin/python
    escape-figures-read-fairly-and-records-read-once

### Call 33

Command:
    cat > /tmp/429prof/dump.py <<'EOF'
    import sys, importlib.util
    from datetime import date
    spec = importlib.util.spec_from_file_location("tb", sys.argv[1]); tb = importlib.util.module_from_spec(spec); spec.loader.exec_module(tb)
    import pytest, tempfile
    from pathlib import Path
    mp = pytest.MonkeyPatch()
    root = tb._versions(Path(tempfile.mkdtemp()), mp)
    text = tb.sdlc.retro.retro_report(root, tb.sdlc.load_config(root)[0], date(2026, 10, 25))
    i = text.find("By the window"); print(text[i-600:i+900])
    EOF
    uv run --group dev python /tmp/429prof/dump.py tests/test_bugs.py
Exit: 0
Output:
    Not yet 28 days past their newest change: 1.10.0 (on 2026-11-12).

    No factory changes in this window. 3 changes record no way of building, so they may have been.

    Rework:

    | Declared links | Changes reworked | Links per closed change | Questions |
    |---|---|---|---|
    | 0 | 0 | 0 | 0 |

    Specs: Not measured: no Tier 2 change closed.

    ## Indicators

    No indicators set: name commands in retro.indicators (.sdlc/config.toml) to see them here.

    ## Autonomy

    0 factory chan

### Call 34

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_bugs.py 2>&1 | grep -E "^FAILED|passed|failed" | head -10
Exit: 0
Output:
    65 passed in 34.70s

### Call 35

Command:
    sed -n 1084,1100p scripts/sdlc.py; grep -n "def _findings_from_text" -A40 scripts/sdlc.py | grep -n "reason\|\"evidence\"\|entries.append\|dict(" | head
Exit: 0
Output:
    def names_change(name: str, ident: str) -> bool:
        """Whether `ident`, as a human types it, names the change folder or branch `name`: `42`,
        `042`, `042-slug` and `042-slug` all name `042-slug`."""
        if ident.isdigit():
            return _number(name) == int(ident)
        return name == ident or name.startswith(f"{ident}-")


    # The last id handed out, as the bare number, in `.sdlc/last-id`. "Last", not "next": the meaning
    # is in the name, so nobody has to guess which side of the off-by-one the file is on. It is
    # committed, so a fresh clone carries on from it, and removing a change's folder from
    # `.sdlc/work/` (which close does once it is archived) can't reset the numbering. `new --worktree`
    # writes it in the change's own worktree, so the bump reaches main with the change's commit: the
    # main checkout is never left dirty, which close would refuse.
    LAST_ID = "last-id"

### Call 36

Command:
    grep -n "def _findings_from_text\|def findings_entries\|def _finding_entry" scripts/sdlc.py; grep -n '"reason":' scripts/sdlc.py | head
Exit: 0
Output:
    1521:def findings_entries(folder: Path) -> dict:
    1608:def _findings_from_text(text: str) -> tuple[list[dict], list[str]]:
    1671:             "disposition": disposition, "reason": fields.get("Reason"),
    6074:                    "from": None, "to": None, "undo": None, "reason": None,
    6343:                    "resolved": [], "base": None, "undo": None, "reason": None}  # fmt: skip
    8889:                "reason": (m["reason"] or "").strip() if struck else "",

### Call 37

Command:
    grep -rn "\"evidence\": " tests/test_retro.py tests/test_bugs.py tests/test_retro_hosts.py | head; grep -n "names\b\|\"named\"" scripts/retro.py | head
Exit: 75
Output:
    429-escape-figures-read-fairly-and-records-read-once: the machine's slots stayed short for 301s, so the command didn't run

### Call 38

Command:
    grep -rn "\"evidence\": " tests/test_retro.py tests/test_bugs.py tests/test_retro_hosts.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    grep -n "^INBOX\|def inbox_rel\|def inbox_path\|def register_rel" scripts/sdlc.py; grep -n "INBOX\b\|inbox_rel(" scripts/retro.py | head -5
Exit: 0
Output:
    239:INBOX = "inbox.md"
    9489:INBOX_SUBJECTS = ("File", "Retire", "Update")
    397:        rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
    442:    skip = {f"{sdlc.work_rel(home)}/{sdlc.INBOX}"}
    565:    rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
    4354:    written = {f"{sdlc.work_rel(home)}/{sdlc.INBOX}", sdlc.MANIFEST}
    4439:    paths = [f"{w}{name}" for w in sdlc.CHANGE_FOLDERS for name in (sdlc.INBOX, sdlc.OLD_INBOX)]

### Call 40

Command:
    uv run --group dev pytest -q -n 0 tests/test_bugs.py -k "names_a_bug or names_an_escape or read_at_its_fix" 2>&1 | grep -E "^E  +[A-Z]|passed|failed" | sort | uniq -c | head
Exit: 0
Output:
       1 14 failed, 65 deselected in 5.00s
      10 E       AttributeError: module 'sdlc_retro' has no attribute '_names'. Did you mean: '_times'?
       4 E       KeyError: 'names'

### Call 41

Command:
    uv run --group dev pytest -q -n 0 tests/test_bugs.py -k "names_a_bug or names_an_escape or read_at_its_fix" 2>&1 | grep -E "^E  +[A-Z]|^FAILED|passed|failed" | head
Exit: 0
Output:
    14 passed, 65 deselected in 3.65s

### Call 42

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_bugs.py 2>&1 | grep -E "^FAILED|passed|failed" | head -10
Exit: 75
Output:
    429-escape-figures-read-fairly-and-records-read-once: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 43

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_bugs.py 2>&1 | grep -E "^FAILED|passed|failed" | head -10
Exit: 75
Output:
    429-escape-figures-read-fairly-and-records-read-once: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 44

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_bugs.py 2>&1 | grep -E "^FAILED|passed|failed" | head -10
Exit: 0
Output:
    FAILED tests/test_bugs.py::test_retro_counts_bugs_reported_fixed_retired_open_and_escaped
    1 failed, 78 passed in 38.02s

### Call 45

Command:
    grep -n "factory.py\"\|def _factory_module\|spec_from_file_location" tests/test_factory_eval.py | head -5; grep -n "^import threading\|^import functools" scripts/sdlc.py scripts/retro.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 46

Command:
    grep -n "on_paths_is_sdlc_s_own" -B2 -A12 tests/test_factory_eval.py | head -30; sed -n 1,40p tests/test_factory_eval.py | grep -n "import\|factory\b\|= _load\|load"
Exit: 0
Output:
    158-    assert factory.on_paths(evidence, paths) is sdlc.retro._on_paths(evidence, paths)
    159-
    160-
    161-# ---------------------------------------------------------------- reports and scores
    162-
    163-
    164-def test_a_report_folder_ignores_itself(tmp_path, capsys) -> None:
    165-    root = _change(tmp_path)
    166-    _git(root, "add", "-A")
    167-    _git(root, "commit", "-q", "-m", "the change so far")
    168-    _, first = _run(capsys, factory.cmd_report_dir, root, "eval")
    169-    _, second = _run(capsys, factory.cmd_report_dir, root, "eval")
    1:"""The factory's eval and review: escapes from the register's history, reports and scores, and the
    4:`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
    8:from __future__ import annotations
    10:import json
    11:from pathlib import Path
    13:import pytest
    14:from factory_helpers import (
    19:    factory,

### Call 47

Command:
    tail -20 tests/test_retro.py; grep -n "^import\|^from" tests/test_retro.py
Exit: 0
Output:
        assert f"    - class {LARGE}: 1 waits, median 30s" in text, text
        assert f"    - class {SMALL}: 1 runs, 4 cores used of 6 given; 400 CPU s per run." in text
        assert f"    - class {LARGE}: 1 runs, 2 cores used of 6 given; 200 CPU s per run." in text
        assert "6 slots held; 300 CPU s per run." in text, text
        assert f"  - class {SMALL}: median 100s, 85th percentile 100s, over 3" in text, text
        assert "  - machine unknown: median 70s" in text, text
        assert "core-seconds median 800" in text, text
        assert "- Round gates: 100% slower than the last window, from the machine mix" in text, text
    9:from __future__ import annotations
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import shutil
    16:import subprocess
    17:import sys
    18:from collections import Counter
    19:from datetime import date
    20:from pathlib import Path
    22:import pytest

### Call 48

Command:
    cat >> tests/test_retro.py <<'EOF'


    # ---------------------------------------------------------------- each record read once (429)

    MEMO_FINDINGS = """\
    # Findings

    > What ship's review found.

    ## F1. [important] [correctness] A draft saved twice keeps two

    Evidence: src/drafts.py:3
    Class: a write with no check for the row it replaces
    Disposition: fixed
    """


    def _memo_window(root: Path, n: int) -> None:
        """`n` factory changes, each with the records a run leaves and one bug against it (the first
        citing its F1), and one change built by hand."""
        bugs = []
        for i in range(n):
            name = f"{i + 1:03d}-draft-part{i}"
            _factory(root, name, {
                "decision.md": READY, "findings.md": MEMO_FINDINGS,
                "build/round-1.md": "# Round 1\n\nBuilt.\n",
                "runs/costs.jsonl": _row("b", 1.0, task="build", round=1) + "\n",
                "runs/ejections.jsonl": json.dumps(
                    {"at": "2026-10-01T10:00:00Z", "land": 1, "cause": "gate"}) + "\n",
            }, trailers=(*FACTORY, "Sdlc-Runtime: plugin=1.9.0"), files=("src/drafts.py",))  # fmt: skip
            cites = f"F1 of {name[:3]} saw it.\n" if i == 0 else ""
            bugs.append(
                f"## [2026-10-1{i % 9}-{i + 1}] [bug] Bug {i}\n\nWhat happens.\n{cites}\n"
                f"Severity: high\nPaths: src/drafts.py\nIntroduced by: {name}\n\n"
            )
        _close(root, f"{n + 1:03d}-by-hand", trailers=("Sdlc-Mode: manual",))
        (root / ".sdlc" / "work" / "inbox.md").write_text("# Inbox\n\n" + "".join(bugs), "utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "File the bugs")


    def _git_runs(monkeypatch) -> list[tuple[str, ...]]:
        """Every git process started from here on, its argv, as `subprocess.run` is asked for it."""
        ran: list[tuple[str, ...]] = []
        real = subprocess.run

        def run(argv, *args, **kwargs):
            if argv and argv[0] == "git":
                ran.append(tuple(argv))
            return real(argv, *args, **kwargs)

        monkeypatch.setattr(subprocess, "run", run)
        return ran


    def test_a_read_outside_retro_is_never_kept(tmp_path: Path, monkeypatch) -> None:
        """429 R11: with no memo open every read runs; inside one a read of objects runs once, and a
        command that isn't a read empties it first."""
        root = _repo(tmp_path)
        ran = _git_runs(monkeypatch)
        sdlc._git(root, "rev-parse", "HEAD")
        sdlc._git(root, "rev-parse", "HEAD")
        assert len(ran) == 2 and sdlc._GIT_MEMO is None
        with sdlc.git_memo():
            sdlc._git(root, "rev-parse", "HEAD")
            sdlc._git(root, "rev-parse", "HEAD")
            assert len(ran) == 3
            sdlc._git(root, "tag", "kept-nothing")
            sdlc._git(root, "rev-parse", "HEAD")
            assert len(ran) == 5, "a write empties the memo"
            with sdlc.git_memo():
                sdlc._git(root, "rev-parse", "HEAD")
            assert len(ran) == 5, "opened again inside itself, it is the same memo"
        assert sdlc._GIT_MEMO is None
        sdlc._git(root, "rev-parse", "HEAD")
        assert len(ran) == 6


    @pytest.mark.parametrize("entry", ["retro", "retro_report", "retro_insights"])
    def test_the_memo_is_closed_after_retro_returns_or_raises(
        tmp_path: Path, monkeypatch, entry: str
    ) -> None:
        """429 R11: each of retro's entries reads under the memo and leaves none open, whether it
        returns or raises."""
        root = _repo(tmp_path)
        _close(root, "001-keep-one-draft")
        seen: list[bool] = []
        real = sdlc.retro.bugs_retro

        def spy(*args, **kwargs):
            seen.append(sdlc._GIT_MEMO is not None)
            return real(*args, **kwargs)

        monkeypatch.setattr(sdlc.retro, "bugs_retro", spy)
        call = getattr(sdlc.retro, entry)
        call(root, sdlc.load_config(root)[0], date(2026, 10, 24))
        assert seen == [True] and sdlc._GIT_MEMO is None

        def boom(*args, **kwargs):
            raise RuntimeError("boom")

        monkeypatch.setattr(sdlc.retro, "bugs_retro", boom)
        with pytest.raises(RuntimeError):
            call(root, sdlc.load_config(root)[0], date(2026, 10, 24))
        assert sdlc._GIT_MEMO is None


    def test_evidence_runs_with_no_memo_open(tmp_path: Path, monkeypatch) -> None:
        """429 R12: a host command runs with the memo suspended, and finds it open again after."""
        root = _repo(tmp_path)
        _close(root, "001-keep-one-draft")
        cfg = sdlc.load_config(root)[0]
        cfg["retro"]["evidence"] = ["echo one", "echo two"]
        states: list[object] = []
        real = subprocess.run

        def run(argv, *args, **kwargs):
            if argv and argv[0] != "git":
                states.append(sdlc._GIT_MEMO)
            elif states:
                states.append("git" if sdlc._GIT_MEMO is not None else "git without")
            return real(argv, *args, **kwargs)

        monkeypatch.setattr(subprocess, "run", run)
        sdlc.retro.retro(root, cfg, date(2026, 10, 24))
        commands = [s for s in states if not isinstance(s, str)]
        assert commands == [None, None], "no memo while a host command runs"
        assert "git" in states and "git without" not in states, "and open again after"


    def test_retro_commit_never_opens_the_memo() -> None:
        """429 R12: retro-commit writes, so nothing it reads is kept."""
        import inspect

        assert "git_memo" not in inspect.getsource(sdlc.retro.cmd_retro_commit)


    def test_the_memo_changes_no_figure(tmp_path: Path, monkeypatch) -> None:
        """429 R13: the same window read with the memo and with a memo that opens nothing gives an
        equal dict and the same report, byte for byte."""
        import contextlib

        root = _repo(tmp_path)
        _memo_window(root, 3)
        cfg = sdlc.load_config(root)[0]
        with_memo = (_retro(root), sdlc.retro.retro_report(root, cfg, date(2026, 10, 24)))
        monkeypatch.setattr(sdlc, "git_memo", contextlib.nullcontext)
        without = (_retro(root), sdlc.retro.retro_report(root, cfg, date(2026, 10, 24)))
        assert with_memo[0]["bugs"]["escapes"][0]["named"] == 1, "the fixture reaches the escapes"
        assert with_memo[0] == without[0]
        assert with_memo[1] == without[1]


    # The git processes each further factory change may add to one `retro()`: the after-profile's
    # per-change count in the change's notes (429 R10, R14), below the before-profile's 53.
    GIT_PER_CHANGE = 0


    def test_git_reads_grow_by_at_most_the_bound_per_change(tmp_path: Path, monkeypatch) -> None:
        """429 R14: each factory change adds no more than `GIT_PER_CHANGE` git processes to one
        `retro()`, counted on windows of two and five."""
        counts = []
        for n in (2, 5):
            root = _repo(tmp_path / str(n))
            _memo_window(root, n)
            with monkeypatch.context() as m:
                ran = _git_runs(m)
                _retro(root)
            counts.append(len(ran))
        assert (counts[1] - counts[0]) / 3 <= GIT_PER_CHANGE, counts
    EOF
    mkdir -p /dev/null 2>&1; true
Exit: 0
Output:
    mkdir: /dev/null: File exists

### Call 49

Command:
    uv run --group dev pytest -q -n 0 tests/test_retro.py tests/test_factory_eval.py -k "memo or never_kept or git_reads_grow or git_class" 2>&1 | grep -E "^E  +[A-Z]|^FAILED|passed|failed" | sort | uniq -c | head -20
Exit: 0
Output:
       1 36 failed, 2 passed, 370 deselected in 5.04s
       2 E           TypeError: _factory() got multiple values for argument 'files'
       1 E         Right contains 2 more items, first extra item: None
       1 E         Use -v to get more diff
       1 E       AssertionError: no memo while a host command runs
      29 E       AttributeError: module 'sdlc_for_factory' has no attribute '_git_class'
       4 E       AttributeError: module 'sdlc_retro' has no attribute '_GIT_MEMO'
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args0]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args1]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args10]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args11]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args12]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args13]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args14]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args15]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args16]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args17]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args18]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args19]
       1 FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args2]

### Call 50

Command:
    grep -n "^def retro_report\|^def retro(\|^def retro_insights" scripts/retro.py
Exit: 0
Output:
    3589:def retro_report(
    4591:def retro(home: Path, cfg: dict, today: date | None = None) -> dict:
    6055:def retro_insights(home: Path, cfg: dict, today: date | None = None) -> dict:

### Call 51

Command:
    python3 - <<'EOF'
    p = "scripts/retro.py"
    s = open(p, encoding="utf-8").read()
    for head in ("def retro_report(\n", "def retro(home: Path, cfg: dict, today: date | None = None) -> dict:\n",
                 "def retro_insights(home: Path, cfg: dict, today: date | None = None) -> dict:\n"):
        assert s.count("\n" + head) == 1, head
        s = s.replace("\n" + head, "\n@_memoised\n" + head)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    grep -n -A1 "^@_memoised" scripts/retro.py
Exit: 0
Output:
    3589:@_memoised
    3590-def retro_report(
    --
    4592:@_memoised
    4593-def retro(home: Path, cfg: dict, today: date | None = None) -> dict:
    --
    6057:@_memoised
    6058-def retro_insights(home: Path, cfg: dict, today: date | None = None) -> dict:

### Call 52

Command:
    uv run --group dev pytest -q -n 0 tests/test_retro.py tests/test_factory_eval.py -k "memo or never_kept or git_class" 2>&1 | grep -E "^E  +[A-Z]|^FAILED|passed|failed" | sort | uniq -c | head -20
Exit: 0
Output:
       1 2 failed, 35 passed, 371 deselected in 4.40s
       1 E         Right contains 2 more items, first extra item: None
       1 E         Use -v to get more diff
       1 E       AssertionError: no memo while a host command runs
       1 E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-1783/test_the_memo_changes_no_figur0/repo/.sdlc/work/inbox.md'
       1 FAILED tests/test_retro.py::test_evidence_runs_with_no_memo_open - AssertionE...
       1 FAILED tests/test_retro.py::test_the_memo_changes_no_figure - FileNotFoundErr...

### Call 53

Command:
    uv run --group dev pytest -q -n 0 tests/test_retro.py tests/test_factory_eval.py -k "memo or never_kept or git_class" 2>&1 | grep -E "^E  +[A-Z]|^FAILED|passed|failed" | sort | uniq -c | head -20
Exit: 75
Output:
    429-escape-figures-read-fairly-and-records-read-once: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 54

Command:
    uv run --group dev pytest -q -n 0 tests/test_retro.py tests/test_factory_eval.py -k "memo or never_kept or git_class" 2>&1 | grep -E "^E  +[A-Z]|^FAILED|passed|failed" | sort | uniq -c | head -20
Exit: 0
Output:
       1 1 failed, 36 passed, 371 deselected in 8.82s
       1 E         Right contains 2 more items, first extra item: None
       1 E         Use -v to get more diff
       1 E       AssertionError: no memo while a host command runs
       1 FAILED tests/test_retro.py::test_evidence_runs_with_no_memo_open - AssertionE...

### Call 55

Command:
    cp scripts/retro.py /tmp/429prof/retro.py.keep && python3 -c "
    p='scripts/retro.py'; s=open(p).read(); s=s.replace('with sdlc.git_memo_off():','with sdlc.nullcontext():',1); open(p,'w').write(s)" && uv run --group dev pytest -q -n 0 tests/test_retro.py -k "evidence_runs_with_no_memo" 2>&1 | grep -E "^E  +[A-Z]|passed|failed"; cp /tmp/429prof/retro.py.keep scripts/retro.py && grep -c "git_memo_off" scripts/retro.py
Exit: 0
Output:
    E       AssertionError: each evidence command ran
    1 failed, 361 deselected in 2.29s
    1

### Call 56

Command:
    python3 -c "
    p='scripts/retro.py'; s=open(p).read(); s=s.replace('with sdlc.git_memo_off():','with memoryview(b\"\"):',1); open(p,'w').write(s)" && uv run --group dev pytest -q -n 0 tests/test_retro.py -k "evidence_runs_with_no_memo" 2>&1 | grep -E "^E  +[A-Z]|passed|failed"; cp /tmp/429prof/retro.py.keep scripts/retro.py && grep -c "git_memo_off" scripts/retro.py
Exit: 0
Output:
    E       AssertionError: each evidence command ran
    1 failed, 361 deselected in 1.78s
    1

### Call 57

Command:
    python3 -c "
    p='scripts/retro.py'; s=open(p).read(); s=s.replace('with sdlc.git_memo_off():','with memoryview(b\"\"):',1); open(p,'w').write(s)" && uv run --group dev pytest -q -n 0 tests/test_retro.py -k "evidence_runs_with_no_memo" 2>&1 | grep -E "^E " | head -8; cp /tmp/429prof/retro.py.keep scripts/retro.py && grep -c "git_memo_off" scripts/retro.py
Exit: 0
Output:
    E       AssertionError: each evidence command ran
    E       assert 0 >= 2
    E        +  where 0 = len([])
    1

### Call 58

Command:
    python3 -c "
    p='scripts/retro.py'; s=open(p).read(); s=s.replace('with sdlc.git_memo_off():','with memoryview(b\"\"):',1); open(p,'w').write(s)" && grep -n -A3 'with memoryview' scripts/retro.py; uv run --group dev pytest -q -n 0 tests/test_retro.py -k "evidence_runs_with_no_memo" --showlocals 2>&1 | grep -E "^states|^commands" | cut -c1-300; cp /tmp/429prof/retro.py.keep scripts/retro.py && grep -c "git_memo_off" scripts/retro.py
Exit: 0
Output:
    214:            with memoryview(b""):
    215-                ran = subprocess.run(
    216-                    sdlc._sh(command), cwd=home, capture_output=True, encoding="utf-8",
    217-                    errors="replace", timeout=timeout, env=sdlc.host_env(),
    commands   = []
    states     = []
    1

### Call 59

Command:
    uv run --group dev pytest -q -n 0 tests/test_retro.py -k "evidence_runs_with_no_memo" --showlocals 2>&1 | grep -E "^states|^commands|passed|failed" | cut -c1-300
Exit: 0
Output:
    commands   = []
    states     = []
    1 failed, 361 deselected in 1.73s

### Call 60

Command:
    grep -n "_evidence(home\|_evidence(\|HOST_COMMANDS =" scripts/retro.py | head
Exit: 0
Output:
    198:def _evidence(
    239:    `_evidence()` at `TIMES_TIMEOUT` and `TIMES_LIMIT`, read by `indicators.junit_times()`, every
    246:    for ran in _evidence(home, commands, timeout=TIMES_TIMEOUT, limit=TIMES_LIMIT):
    356:        "evidence": _evidence(home, cfg["retro"]["evidence"]),
    3596:    own repo; and the host's `retro.indicators`, run through `_evidence()` as the architecture pass
    3601:    host = _indicator_rows(home, f["since"], _evidence(home, cfg["retro"]["indicators"]))
    4878:    through `_evidence()`. None without a base branch."""
    4905:        "host": _indicator_rows(home, since, _evidence(home, cfg["retro"]["indicators"])),
    4930:    """`_evidence()`'s rows for `retro.indicators`, each read as `indicators.host_rows()`: with
    5876:HOST_COMMANDS = ("evidence", "indicators", "test_times")

### Call 61

Command:
    sed -n 335,360p scripts/retro.py; grep -n "_architecture(" scripts/retro.py | head -4
Exit: 75
Output:
    429-escape-figures-read-fairly-and-records-read-once: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 62

Command:
    python3 - <<'EOF'
    p = "tests/test_retro.py"
    s = open(p, encoding="utf-8").read()
    a = 'cfg["retro"]["evidence"] = ["echo one", "echo two"]'
    b = 'if argv and argv[-1] in cfg["retro"]["evidence"]:'
    assert s.count(a) == 1 and s.count(b) == 1
    s = s.replace(a, 'cfg["retro"]["indicators"] = ["echo one", "echo two"]').replace(b, 'if argv and argv[-1] in cfg["retro"]["indicators"]:')
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n 0 tests/test_retro.py -k "evidence_runs_with_no_memo" 2>&1 | grep -E "^E  +[A-Z]|passed|failed"
Exit: 0
Output:
    E       AssertionError: and open again after
    1 failed, 361 deselected in 3.37s

### Call 63

Command:
    uv run --group dev pytest -q -n 0 tests/test_retro.py -k "evidence_runs_with_no_memo" 2>&1 | grep -E "^E  +[A-Z]|passed|failed"; python3 -c "
    p='scripts/retro.py'; s=open(p).read(); s=s.replace('with sdlc.git_memo_off():','with memoryview(b\"\"):',1); open(p,'w').write(s)" && uv run --group dev pytest -q -n 0 tests/test_retro.py -k "evidence_runs_with_no_memo" 2>&1 | grep -E "^E  +[A-Z]|passed|failed"; cp /tmp/429prof/retro.py.keep scripts/retro.py && grep -c "git_memo_off" scripts/retro.py
Exit: 0
Output:
    1 passed, 361 deselected in 4.02s
    E       AssertionError: no memo while a host command runs
    1 failed, 361 deselected in 1.71s
    1

### Call 64

Command:
    uv run --group dev python /tmp/429prof/profile.py tests/test_retro.py 5 10
Exit: 0
Output:
    | `retrospectives` | 3 | 3 |
    | `_log_blocks` | 2 | 2 |
    | `_host_cases` | 2 | 2 |
    | `_release_tags` | 2 | 2 |
    | `_keys_set` | 1 | 1 |
    | `_checkouts` | 1 | 1 |
    | `dropped_changes` | 1 | 1 |
    | `_lookback` | 1 | 1 |
    | `bugs_retro` | 1 | 1 |
    | `_footprint` | 1 | 1 |
    | `git_common_dir` | 1 | 1 |
    | `_line_counts` | 1 | 1 |
    | `work_ignored` | 1 | 1 |
    | `folder_ignores` | 1 | 1 |
    | `_adoption_commit` | 1 | 1 |
    | `_tag_times` | 1 | 1 |
    | **total** | 258 | 488 |
    | distinct argvs | 191 | 361 |

    per change: 46.0

### Call 65

Command:
    cd /tmp/429prof && cat > writes.py <<'EOF'
    import sys, collections, subprocess, importlib.util, tempfile
    from datetime import date
    from pathlib import Path
    sys.argv = [sys.argv[0], sys.argv[1], "5"]
    spec = importlib.util.spec_from_file_location("prof", "/tmp/429prof/profile.py"); prof = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prof)
    tr, sdlc = prof.tr, prof.sdlc
    root = tr._repo(Path(tempfile.mkdtemp())); prof.build(root, 5)
    cfg = sdlc.load_config(root)[0]
    seen = collections.Counter(); real = subprocess.run
    def run(argv, *a, **kw):
        if argv and argv[0] == "git":
            args = tuple(argv[3:])
            c = sdlc._git_class(args)
            if c != "keep": seen[(c, " ".join(args[:2]))] += 1
        return real(argv, *a, **kw)
    subprocess.run = run
    sdlc.retro.retro(root, cfg, date(2026, 10, 24))
    for k, v in seen.most_common(): print(v, k)
    EOF
    cd <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once && uv run --group dev python /tmp/429prof/writes.py tests/test_retro.py
Exit: 0
Output:
    5 ('write', 'tag --contains')
    2 ('write', 'tag --merged')
    2 ('write', '-c core.quotePath=false')
    1 ('write', 'for-each-ref refs/tags/v*')
    1 ('pass', 'check-ignore -q')
    1 ('pass', 'check-ignore -v')
    1 ('write', 'grep -I')

### Call 66

Command:
    cd /tmp/429prof && cat > repeats.py <<'EOF'
    import sys, collections, subprocess, importlib.util, tempfile, traceback
    from datetime import date
    from pathlib import Path
    sys.argv = [sys.argv[0], sys.argv[1], "5"]
    spec = importlib.util.spec_from_file_location("prof", "/tmp/429prof/profile.py"); prof = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prof)
    tr, sdlc = prof.tr, prof.sdlc
    root = tr._repo(Path(tempfile.mkdtemp())); prof.build(root, 5)
    cfg = sdlc.load_config(root)[0]
    runs = collections.defaultdict(list); order = []; real = subprocess.run
    def run(argv, *a, **kw):
        if argv and argv[0] == "git":
            names = [f.name for f in traceback.extract_stack()[:-1]]
            top = [n for n in names if n in ("_change_rows","_release_of","dropped_changes","_autonomy","spec_view","_previous_window","_diffs","_rework","bugs_retro","value_band","_workarounds","process_views","_cost","by_way","_pipeline","_surface","_last_rows","scorecard","hosts_figures","_spend","report_figures","closed_changes")]
            key = tuple(argv[3:])
            runs[key].append(top[1] if len(top) > 1 else (top[0] if top else names[-3]))
            if sdlc._git_class(key) == "write": order.append(("CLEAR", " ".join(key[:2]), top[1] if len(top)>1 else "?"))
        return real(argv, *a, **kw)
    subprocess.run = run
    sdlc.retro.retro(root, cfg, date(2026, 10, 24))
    c = collections.Counter()
    for k, who in runs.items():
        if len(who) > 1: c[(k[0], tuple(who))] += len(who) - 1
    for k, v in c.most_common(25): print(v, k)
    print(order)
    EOF
    cd <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once && uv run --group dev python /tmp/429prof/repeats.py tests/test_retro.py
Exit: 0
Output:
    12 ('show', ('closed_changes', '_change_rows', 'bugs_retro', '_change_rows'))
    10 ('show', ('closed_changes', 'bugs_retro'))
    10 ('rev-parse', ('_change_rows', '_change_rows'))
    5 ('log', ('_change_rows', '_change_rows'))
    5 ('diff', ('_change_rows', '_change_rows'))
    5 ('show', ('_autonomy', '_workarounds'))
    5 ('show', ('spec_view', '_cost'))
    5 ('ls-tree', ('spec_view', '_workarounds'))
    3 ('log', ('closed_changes', '_rework', 'closed_changes', 'closed_changes'))
    2 ('log', ('report_figures', 'bugs_retro', 'report_figures'))
    2 ('show', ('closed_changes', 'bugs_retro', '_change_rows'))
    1 ('tag', ('value_band', 'retro'))
    1 ('rev-parse', ('report_figures', 'has_cases'))
    1 ('rev-parse', ('report_figures', '_host_cases'))
    1 ('show', ('report_figures', '_host_cases'))
    [('CLEAR', 'tag --contains', '_release_of'), ('CLEAR', 'tag --contains', '_release_of'), ('CLEAR', 'tag --contains', '_release_of'), ('CLEAR', 'tag --contains', '_release_of'), ('CLEAR', 'tag --contains', '_release_of'), ('CLEAR', 'for-each

### Call 67

Command:
    grep -n '\["release"\]\|get("release")' scripts/retro.py | head -20
Exit: 0
Output:
    193:    pattern = cfg["release"]["tag"].replace("{version}", "*")
    335:                    {"change": rec["name"], "release": rec["release"], "moves": moves}
    517:    pattern = cfg["release"]["tag"].replace("{version}", "*")
    532:        tag = rec["release"] if "release" in rec else _release_of(home, cfg, rec["sha"])
    3555:        rec["release"] = _release_of(home, cfg, rec["sha"])

### Call 68

Command:
    grep -n 'rec\["[a-z_]*"\] = \|c\["[a-z_]*"\] = \|rec\.update(\|\.setdefault("work"' scripts/retro.py | head -30; grep -n "^def _cost\b\|^def _cost(\|^def _pipeline(\|^def _workarounds(\|^def value_band(" scripts/retro.py
Exit: 75
Output:
    429-escape-figures-read-fairly-and-records-read-once: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 69

Command:
    grep -n 'rec\["[a-z_]*"\] = \|c\["[a-z_]*"\] = \|rec\.update(\|\.setdefault("work"' scripts/retro.py | head -30; grep -n "^def _cost(\|^def _pipeline(\|^def _workarounds(\|^def value_band(" scripts/retro.py
Exit: 0
Output:
    503:        rec["work"] = _work_class(rec, seeds, process)
    3554:        rec["days_open"] = sdlc._days_between(rec["created"], rec["close_date"])
    3555:        rec["release"] = _release_of(home, cfg, rec["sha"])
    4140:        rec["metrics"] = sdlc.metrics.parse_trailers(body)
    4611:        rec.update(
    4625:        rec["files"] = len(files)
    727:def value_band(
    1050:def _cost(home: Path, changes: list[dict], dropped: list[dict]) -> dict:
    1629:def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None) -> dict:
    4512:def _workarounds(

### Call 70

Command:
    awk 'NR>=1050 && NR<=1900 && /"work"|\["release"\]|days_open/ {print NR": "$0}' scripts/retro.py | head; awk 'NR>=4512 && NR<=4600 && /"work"|\["release"\]/ {print NR": "$0}' scripts/retro.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 71

Command:
    uv run --group dev python /tmp/429prof/profile.py tests/test_retro.py 5 10 | tail -4 && uv run --group dev python /tmp/429prof/repeats.py tests/test_retro.py | head -12
Exit: 0
Output:
    | **total** | 237 | 447 |
    | distinct argvs | 191 | 361 |

    per change: 42.0
    10 ('rev-parse', ('_change_rows', '_change_rows'))
    5 ('show', ('closed_changes', '_change_rows'))
    5 ('log', ('_change_rows', '_change_rows'))
    5 ('diff', ('_change_rows', '_change_rows'))
    5 ('show', ('_autonomy', '_workarounds'))
    5 ('ls-tree', ('spec_view', '_workarounds'))
    5 ('show', ('_cost', '_workarounds'))
    2 ('log', ('closed_changes', 'closed_changes', 'closed_changes'))
    1 ('log', ('report_figures', 'report_figures'))
    1 ('tag', ('value_band', 'retro'))
    1 ('rev-parse', ('report_figures', 'has_cases'))
    1 ('rev-parse', ('report_figures', '_host_cases'))

### Call 72

Command:
    grep -n "_change_rows(" scripts/retro.py scripts/sdlc.py | head; grep -n "def _workarounds" -A40 scripts/retro.py | grep -n "_git\|quotePath\|_records_at\|show(" | head
Exit: 0
Output:
    scripts/retro.py:3552:        bases[rec["name"]], rows[rec["name"]] = _change_rows(home, rec)
    scripts/retro.py:4713:def _change_rows(home: Path, rec: dict) -> tuple[str | None, list]:
    scripts/retro.py:4727:    """A closed change's `git diff -U0`, on the same base as `_change_rows()`: its whole branch
    scripts/retro.py:4870:    rows = [(rec["name"], _change_rows(home, rec)[1]) for rec in recent]
    29:4544-            own.update((sdlc._git(home, "rev-list", "--first-parent", span) or "").split())
    31:4546-        sha = sdlc._git(home, "rev-parse", "--verify", "-q", f"{rec['sha']}^{{commit}}")

### Call 73

Command:
    uv run --group dev pytest -q -n 0 tests/test_retro.py -k "grow_by_at_most or changes_no_figure" 2>&1 | grep -E "^E  +|passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: [132, 258]
    E       assert ((258 - 132) / 3) <= 0
    1 failed, 1 passed, 360 deselected in 11.75s

### Call 74

Command:
    uv run --group dev pytest -q -n 0 tests/test_retro.py -k "grow_by_at_most" 2>&1 | grep -E "^E  +|passed|failed" | head -3; python3 -c "
    import contextlib
    p='scripts/retro.py'; s=open(p).read(); s=s.replace('        with sdlc.git_memo():\n            return fn(*args, **kwargs)','        with memoryview(b\"\"):\n            return fn(*args, **kwargs)',1); open(p,'w').write(s)" && uv run --group dev pytest -q -n 0 tests/test_retro.py -k "grow_by_at_most" 2>&1 | grep -E "^E  +|passed|failed" | head -3; git diff --stat scripts/retro.py >/dev/null; grep -c "with memoryview" scripts/retro.py
Exit: 0
Output:
    1 passed, 361 deselected in 4.80s
    E       AssertionError: [165, 324]
    E       assert ((324 - 165) / 3) <= 42
    1 failed, 361 deselected in 5.04s
    1

### Call 75

Command:
    grep -c "with sdlc.git_memo():" scripts/retro.py && uv run --group dev pytest -q tests/test_retro.py -p no:randomly --durations=0 -n 0 > /tmp/429-after-durations.txt 2>&1; echo done $?
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bf9dg32b5. Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-429-escape-figures-read-fairly-and-records-read-once/e220720b-94dc-4119-bd12-e5b

### Call 76

Command:
    uv run --group dev python /tmp/429prof/profile.py tests/test_retro.py 5 10
Exit: 0
Output:
    | `retrospectives` | 2 | 2 |
    | `_host_cases` | 2 | 2 |
    | `_log_blocks` | 2 | 2 |
    | `_release_tags` | 2 | 2 |
    | `work_ignored` | 1 | 1 |
    | `_checkouts` | 1 | 1 |
    | `_keys_set` | 1 | 1 |
    | `_footprint` | 1 | 1 |
    | `_line_counts` | 1 | 1 |
    | `_lookback` | 1 | 1 |
    | `_adoption_commit` | 1 | 1 |
    | `dropped_changes` | 1 | 1 |
    | `git_common_dir` | 1 | 1 |
    | `bugs_retro` | 1 | 1 |
    | `folder_ignores` | 1 | 1 |
    | `_tag_times` | 1 | 1 |
    | **total** | 237 | 447 |
    | distinct argvs | 191 | 361 |

    per change: 42.0

### Call 77

Command:
    tail -2 /tmp/429-after-durations.txt; grep -E "^[0-9.]+s (call|setup|teardown)" /tmp/429-after-durations.txt | awk '{s+=$1} END {printf "summed: %.1f s over %d entries\n", s, NR}'; grep -E "FAILED|failed" /tmp/429-after-durations.txt | head
Exit: 0
Output:
    FAILED tests/test_retro.py::test_the_report_shows_the_value_figures_in_its_window
    17 failed, 345 passed in 208.51s (0:03:28)
    summed: 201.7 s over 255 entries
    0.53s call     tests/test_retro.py::test_a_failed_commit_leaves_the_insights_draft_for_a_rerun
    0.46s call     tests/test_retro.py::test_a_failed_commit_leaves_the_experience_draft_for_a_rerun
    0.34s call     tests/test_retro.py::test_a_failed_or_cut_indicator_passes_through_with_its_reason
    0.04s call     tests/test_retro.py::test_times_unset_failed_and_ok
    FAILED tests/test_retro.py::test_a_closed_change_carries_its_fixes_line - Typ...
    FAILED tests/test_retro.py::test_each_grouped_seed_and_change_says_what_it_became
    FAILED tests/test_retro.py::test_a_seed_named_by_id_reads_shipped_open_or_vanished
    FAILED tests/test_retro.py::test_a_bug_a_change_fixed_reads_shipped_under_its_milestone
    FAILED tests/test_retro.py::test_a_titled_group_ref_is_not_matched_by_a_fix_id
    FAILED tests/test_retro.py::test_a_milestone_whose_bug_was_fixed_follows_through_as_done

### Call 78

Command:
    grep -E "^FAILED" /tmp/429-after-durations.txt; grep -E "^E  +[A-Z]" /tmp/429-after-durations.txt | sort | uniq -c | head
Exit: 0
Output:
    FAILED tests/test_retro.py::test_a_closed_change_carries_its_fixes_line - Typ...
    FAILED tests/test_retro.py::test_each_grouped_seed_and_change_says_what_it_became
    FAILED tests/test_retro.py::test_a_seed_named_by_id_reads_shipped_open_or_vanished
    FAILED tests/test_retro.py::test_a_bug_a_change_fixed_reads_shipped_under_its_milestone
    FAILED tests/test_retro.py::test_a_titled_group_ref_is_not_matched_by_a_fix_id
    FAILED tests/test_retro.py::test_a_milestone_whose_bug_was_fixed_follows_through_as_done
    FAILED tests/test_retro.py::test_a_seed_shipped_by_an_idea_holding_its_heading_reads_shipped
    FAILED tests/test_retro.py::test_each_change_says_what_it_serves_and_what_should_move
    FAILED tests/test_retro.py::test_none_changes_are_grouped_by_their_seeds_themes
    FAILED tests/test_retro.py::test_a_theme_recurs_at_three_none_changes[themes0-False]
    FAILED tests/test_retro.py::test_a_theme_recurs_at_three_none_changes[themes1-True]
    FAILED tests/test_retro.py::test_a_theme_recurs_at_three_none_changes[themes2-False]
    FAILED tests/test_retro.py::test_work_mix_classes_each_change_by_its_first_signal
    FAILED tests/test_retro.py::test_work_mix_counts_an_unreadable_impact_as_unmeasured_never_a_class
    FAILED tests/test_retro.py::test_follow_through_scores_the_last_retrospective_s_seeds
    FAILED tests/test_retro.py::test_follow_through_scores_the_milestones_open_at_the_last_retrospective
    FAILED tests/test_retro.py::test_the_report_shows_the_value_figures_in_its_window
      17 E           TypeError: _register_at() takes 2 positional arguments but 3 were given

### Call 79

Command:
    grep -n "_register_at" scripts/retro.py
Exit: 0
Output:
    394:def _register_at(home: Path, base: str | None, cache: dict[str, list[dict]]) -> list[dict]:
    416:        entries = _register_at(home, bases.get(rec["name"]), registers)
    500:        entries = _register_at(home, bases.get(rec["name"]), registers) if refs else []
    5048:            registers[at] = _register_at(home, at)
    5360:def _register_at(home: Path, sha: str) -> dict[str, str]:

### Call 80

Command:
    python3 - <<'EOF'
    p = "scripts/retro.py"
    s = open(p, encoding="utf-8").read()
    for a, b in (("            registers[at] = _register_at(home, at)", "            registers[at] = _bug_texts_at(home, at)"),
                 ("def _register_at(home: Path, sha: str) -> dict[str, str]:", "def _bug_texts_at(home: Path, sha: str) -> dict[str, str]:")):
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    grep -n "_register_at\|_bug_texts_at" scripts/retro.py; sed -n 394,400p scripts/retro.py
Exit: 0
Output:
    394:def _register_at(home: Path, base: str | None, cache: dict[str, list[dict]]) -> list[dict]:
    416:        entries = _register_at(home, bases.get(rec["name"]), registers)
    500:        entries = _register_at(home, bases.get(rec["name"]), registers) if refs else []
    5048:            registers[at] = _bug_texts_at(home, at)
    5360:def _bug_texts_at(home: Path, sha: str) -> dict[str, str]:
    def _register_at(home: Path, base: str | None, cache: dict[str, list[dict]]) -> list[dict]:
        """The register's entries as `base` held them, read once a base into `cache`; [] with no
        base."""
        if not base:
            return []
        if base not in cache:
            rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"

### Call 81

Command:
    uv run --group dev pytest -q tests/test_retro.py -p no:randomly --durations=0 -n 0 > /tmp/429-after-durations.txt 2>&1; echo done $?
Exit: none (it ran in the background)
Output:
    Command running in background with ID: beb01e7qg. Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-429-escape-figures-read-fairly-and-records-read-once/e220720b-94dc-4119-bd12-e5b

### Call 82

Command:
    uv run --group dev ruff check scripts/retro.py scripts/sdlc.py tests/test_retro.py tests/test_bugs.py tests/test_factory_eval.py && uv run --group dev ruff format --check scripts/retro.py scripts/sdlc.py tests/test_retro.py tests/test_bugs.py tests/test_factory_eval.py
Exit: 1
Output:
    E501 Line too long (104 > 100)
        --> scripts/retro.py:2445:101
         |
    2443 |         noun = f" escape{'' if n == 1 else 's'}" if first else ""
    2444 |         return f"{shown} {'this window' if first else 'the window before'} ({n}{noun} over " + (
    2445 |             f"{r['changes']} change{'' if r['changes'] == 1 else 's'})" if first else f"{r['changes']})"
         |                                                                                                     ^^^^
    2446 |         )
         |

    Found 1 error.

### Call 83

Command:
    tail -3 /tmp/429-after-durations.txt; grep -E "^[0-9.]+s (call|setup|teardown)" /tmp/429-after-durations.txt | awk '{s+=$1} END {printf "summed: %.1f s over %d entries\n", s, NR}'; grep -E "^FAILED" /tmp/429-after-durations.txt | head
Exit: 0
Output:
    (832 durations < 0.005s hidden.  Use -vv to show these durations.)
    362 passed in 208.16s (0:03:28)
    summed: 206.7 s over 254 entries

### Call 84

Command:
    uv run --group dev ruff check scripts/retro.py scripts/sdlc.py tests/test_retro.py tests/test_bugs.py tests/test_factory_eval.py && uv run --group dev ruff format --check scripts/retro.py scripts/sdlc.py tests/test_retro.py tests/test_bugs.py tests/test_factory_eval.py
Exit: 1
Output:
    177 +         ("ls-files",),
    178 +         ("check-ignore", "x"),
    179 +         ("diff", "a", "b"),
    180 +         ("diff", "--numstat", "a", "b", "--", "x"),
    181 +         ("diff", "a..b"),
    182 +         ("diff", "a"),
    183 +         ("diff", "--cached", "a", "b"),
    184 +         ("diff",),
    185 +         ("branch", "--show-current"),
    186 +         ("branch", "-D", "x"),
    187 +         ("worktree", "list", "--porcelain"),
    188 +         ("worktree", "add", "x"),
    189 +         ("tag", "--contains", "abc"),
    190 +         ("commit", "-m", "x"),
    191 +         ("for-each-ref",),
    192 +         ("config", "--get", "x"),
    193 |     ],
        |

    2 files would be reformatted, 3 files already formatted

### Call 85

Command:
    uv run --group dev ruff format scripts/retro.py tests/test_factory_eval.py && git diff --stat
Exit: 0
Output:
    2 files reformatted
     docs/REFERENCE.md          |  27 +++--
     scripts/retro.py           | 238 ++++++++++++++++++++++++++++++++++++++++++---
     scripts/sdlc.py            |  93 +++++++++++++++++-
     skills/retro/SKILL.md      |  28 ++++--
     tests/test_bugs.py         | 222 +++++++++++++++++++++++++++++++++++++++++-
     tests/test_factory_eval.py |  39 ++++++++
     tests/test_retro.py        | 179 ++++++++++++++++++++++++++++++++++
     7 files changed, 790 insertions(+), 36 deletions(-)
    [This command modified 2 files you've previously read: scripts/retro.py, tests/test_factory_eval.py. Call Read before editing.]

### Call 86

Command:
    cat >> .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md <<'EOF'

    ### After

    With `sdlc.git_memo()` open over `retro()`, `retro_report()` and `retro_insights()`, and
    `report_figures()` reading each change's `release` (`tag --contains`, which the memo can't keep
    and which empties it) after the passes that read the change's records rather than inside the
    first loop:

    | caller | N=5 | N=10 |
    |---|---|---|
    | `show` (`_records_at()`) | 105 | 210 |
    | `_change_base` | 35 | 70 |
    | `closed_changes` | 18 | 33 |
    | `listing` (`_records_at()`) | 15 | 30 |
    | `_change_rows` | 10 | 20 |
    | `_rework` | 5 | 10 |
    | `hand_spec_counts` | 5 | 10 |
    | `_review_at` | 5 | 10 |
    | `_workarounds` | 5 | 10 |
    | `_added_diff` | 5 | 10 |
    | `_release_of` | 5 | 10 |
    | everything else (config, retrospectives, tags, checkouts, …) | 24 | 24 |
    | **total** | 237 | 447 |
    | distinct argvs | 191 | 361 |

    Per change: 42.0 git processes, from 53.0, against 34 distinct. R14's bound,
    `GIT_PER_CHANGE` in `tests/test_retro.py`, is 42; its own fixture counts 42 a change with the memo
    and 53 with a memo that opens nothing.

    `tests/test_retro.py`: 362 passed in 208.16 s; summed durations 206.7 s over 254 reported
    entries (from 234.7 s, with eight more tests). The machine was shared with other builds both
    times, so the seconds are rough; the git counts are exact.

    ## Left for later

    - [ ] The 8 repeats a change left cross a read the classifier calls a write, which empties the
      memo: `_workarounds()`' `git -c core.quotePath=false log …` (its verb read as `-c`), `tag
      --contains`/`--merged`, `for-each-ref` and `grep`. Each is a read of refs or a tree; keeping
      them means changing `factory.py`'s `_git_class()` and core's pinned copy together (a `-c k=v`
      prefix skipped before the verb, `tag --list`/`--contains`/`--merged` and `for-each-ref` kept),
      and `_lookback()` rereading `_change_rows()` for changes the window already sized.
    EOF
    grep -c "" .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md
Exit: 0
Output:
    77

### Call 87

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_bugs.py tests/test_factory_eval.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_guard.py
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 17%]
    ........................................................................ [ 23%]
    ........................................................................ [ 29%]
    ........................................................................ [ 35%]
    ........................................................................ [ 41%]
    ........................................................................ [ 47%]
    ........................................................................ [ 53%]
    ........................................................................ [ 59%]
    ........................................................................ [ 65%]
    ........................................................................ [ 71%]
    ........................................................................ [ 77%]
    ........................................................................ [ 83%]
    ........................................................................ [ 89%]
    ........................................................................ [ 95%]
    ..........................................................               [100%]
    1210 passed in 72.72s (0:01:12)

### Call 88

Command:
    for f in docs/REFERENCE.md skills/retro/SKILL.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'each finding marked `names` when the bug' || exit 1; tr -s '[:space:]' ' ' < "$f" | grep -qE '`on_paths` [^.]*shares a file' || exit 1; done && tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -qF 'no finding that `names` it'
Exit: 0
Output:
    (Bash completed with no output)

### Call 89

Command:
    awk '/^## Git reads per retro\(\)/{on=1; next} /^## /{on=0} on' .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md | awk '/^### Before/{s="b"} /^### After/{s="a"} /^\| \*\*total\*\*/{t[s]=1} END{exit !(t["b"] && t["a"])}'
Exit: 0
Output:
    (Bash completed with no output)

### Call 90

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 429
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: e220720b-94dc-4119-bd12-e5bed3da555e
Task: mend
Replaced: 1d9cd1b62ed10a75

### Call 1

Command:
    uv run --group dev python /tmp/429prof/profile.py tests/test_retro.py 5 10
Exit: 0
Output:
    | `_release_tags` | 2 | 2 |
    | `retrospectives` | 2 | 2 |
    | `_log_blocks` | 2 | 2 |
    | `_host_cases` | 2 | 2 |
    | `_tag_times` | 1 | 1 |
    | `_lookback` | 1 | 1 |
    | `git_common_dir` | 1 | 1 |
    | `_line_counts` | 1 | 1 |
    | `_keys_set` | 1 | 1 |
    | `bugs_retro` | 1 | 1 |
    | `work_ignored` | 1 | 1 |
    | `dropped_changes` | 1 | 1 |
    | `folder_ignores` | 1 | 1 |
    | `_checkouts` | 1 | 1 |
    | `_footprint` | 1 | 1 |
    | `_adoption_commit` | 1 | 1 |
    | **total** | 237 | 447 |
    | distinct argvs | 191 | 361 |

    per change: 42.0

### Call 2

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_bugs.py tests/test_factory_eval.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_guard.py
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 17%]
    ........................................................................ [ 23%]
    ........................................................................ [ 29%]
    ........................................................................ [ 35%]
    ........................................................................ [ 41%]
    ........................................................................ [ 47%]
    ........................................................................ [ 53%]
    ........................................................................ [ 59%]
    ........................................................................ [ 65%]
    ........................................................................ [ 71%]
    ........................................................................ [ 77%]
    ........................................................................ [ 83%]
    ........................................................................ [ 89%]
    ........................................................................ [ 95%]
    ..........................................................               [100%]
    1210 passed in 75.30s (0:01:15)

### Call 3

Command:
    for f in docs/REFERENCE.md skills/retro/SKILL.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'each finding marked `names` when the bug' || exit 1; tr -s '[:space:]' ' ' < "$f" | grep -qE '`on_paths` [^.]*shares a file' || exit 1; done && tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -qF 'no finding that `names` it'
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    awk '/^## Git reads per retro\(\)/{on=1; next} /^## /{on=0} on' .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md | awk '/^### Before/{s="b"} /^### After/{s="a"} /^\| \*\*total\*\*/{t[s]=1} END{exit !(t["b"] && t["a"])}'
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 429
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

