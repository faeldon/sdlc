# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 175b4bab-357c-4895-be20-cb1caef54921
Task: build

### Call 1

Command:
    ls .sdlc/work/590-retro-reads-the-issue-register/ && cat .sdlc/work/590-retro-reads-the-issue-register/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    What the retrospective reads from git:

    - **Retired bugs and triage verdicts:** `bugs_retro()` (`scripts/retro.py`) counts them from the
      `Sdlc-Retired:` and `Sdlc-Triaged:` trailers on the base branch's first-parent commits. On
      issues, a retirement makes no commit: `register_github._retire()` marks the entry's comment
      retired and closes its issue. A triage verdict is a comment there (`_verdicts()`). So the
      retired-by-reason figure and the triage counts read zero.
    - **Retired seeds:** `retired_entries()` (`scripts/sdlc.py`) walks `Retire` subjects. It feeds
      `_seed_follow()`, which classes last retrospective's seeds as done, dropped, carried or
      vanished, and `_milestone_verdicts()`. On issues, a retired seed reads as `vanished`.
    - **The register as it was:**
      - `_register_at()`, behind the themes and work-mix views, reads `.sdlc/work/inbox.md` at a
        change's base;
      - `_seed_follow()` reads it at the last retrospective's commit;
      - `_bug_texts_at()` reads it at a fixing change's commit, for each escaped bug's text.

      On issues there is no such file, so the views read empty, the follow-through lands in `missing`,
    ...
    </persisted-output>

### Call 2

Command:
    wc -l scripts/retro.py scripts/sdlc.py scripts/register_github.py scripts/register_file.py scripts/trackers/github.py scripts/closing.py tests/test_retro.py tests/test_bugs.py tests/test_register_github.py tests/test_archive.py tests/conftest.py && ls tests/ | head -80 && ls .sdlc/work/590-retro-reads-the-issue-register/runs; echo $SDLC_CPUS
Exit: 0
Output:
    test_nits.py
    test_nothing_local.py
    test_output_checks.py
    test_patch_lifecycle.py
    test_patch_round.py
    test_playbook.py
    test_pr_reading.py
    test_preflight.py
    test_prompt_paths.py
    test_prompts.py
    test_proposal_lifecycle.py
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    1

### Call 3

Command:
    grep -n "^def \|^class \|^[A-Z_]* = " scripts/register_github.py
Exit: 0
Output:
    485:def entry_comment(ident: str, text: str) -> str:
    489:def retired_comment(ident: str, text: str, why: str, kind: str = "retired") -> str:
    496:class _Run:
    655:def write(home: Path, plan: dict):
    698:def _update(run: _Run, ident: str, entry: dict, was: dict | None, text: str,
    738:def _retire(run: _Run, ident: str, was: dict | None, plan: dict, touched: set[int]) -> str | None:
    773:def _settle(run: _Run, touched: set[int]) -> str | None:
    800:def _renames(run: _Run, plan: dict) -> str | None:
    833:CHANGE_LABEL = "sdlc"
    834:CHANGE_GROUPS = ("tier: ", "stage: ", "impact: ")
    837:def adopt(home: Path, ident: str, slug: str, tier: int, used: set[int]):
    869:def seed_of(root: Path, number: int) -> tuple[str, dict] | None:
    882:def give_back(home: Path, number: int) -> str | None:
    898:VERDICT_MARK = "<!-- sdlc:verdict -->"
    899:VERDICT_RE = re.compile(r"^Triaged: verdict=(\S+) ref=(\S+)\s*$")
    902:def verdict_comment(verdict: str, ref: str, why: str) -> str:
    907:def _post_once(
    924:def post_verdict(home: Path, number: int, verdict: str, ref: str, why: str):
    935:def verdicts(home: Path) -> dict[int, dict]:
    957:def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:

### Call 4

Command:
    sed -n 1,340p scripts/register_github.py
Exit: 0
Output:
                    if ident in out["entries"]:
                        out["problems"].append(f"#{h['number']} holds {ident} again: only the "
                                               "first filed is read")  # fmt: skip
                        continue
                    out["entries"][ident] = {
                        "text": text,
                        "issue": h["number"],
                        "comment": c.get("id"),
                        "created": c.get("created"),
                    }
        return out


    def _order(ident: str) -> tuple[str, int]:
        day, _, n = ident.rpartition("-")
        return day, int(n)


    def render(seen: dict) -> str:
        """The entries `view()` read, as one register's text: the heading, then each in id order, a

### Call 5

Command:
    sed -n 440,500p scripts/register_github.py && sed -n 735,800p scripts/register_github.py && sed -n 895,974p scripts/register_github.py
Exit: 0
Output:
    def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:
        """Post seed `ident`'s design notes as a comment on its holder, once (R8's record): (its URL
        or None, why not)."""
        home = sdlc.main_root(home)
        try:
            seen = view(fresh(home))
            number = (seen["entries"].get(ident) or {}).get("issue")
            if number is None:
                return None, f"{ident} isn't on GitHub, so its notes have nowhere to go"
            return _post_once(
                home,
                f"notes:{ident}:{_digest(text)}",
                number,
                f"{_mark('notes', ident)}\n{text}",
                lambda: ident in seen["notes"],
            )
        except OSError as e:
            return None, str(e)

### Call 6

Command:
    grep -n "    def \|^def \|^class " scripts/trackers/github.py | head -120
Exit: 0
Output:
    1090:    def mark(
    1126:    def unmark(self, number: int, comment: str, marker: str) -> str | None:
    1141:    def needs_info(self, number: int, comment: str) -> str | None:
    1166:    def _wanted(change: dict) -> set[str]:
    1175:    def _managed(change: dict) -> set[str]:
    1180:    def _reconcile(self, url: str, change: dict) -> tuple[list[str], list[str], str | None]:
    1231:    def _sub_issues(self, change: dict, seen: dict, done: list[str], skipped: list[str]) -> None:
    1258:    def _fields(
    1291:    def sync(self, change: dict) -> dict:
    1333:    def _give_back(self, url: str, issue: dict, change: dict) -> dict:
    1351:    def _archive_seed(self, change: dict) -> tuple[str | None, str | None]:
    1368:    def _key(text: str) -> str:
    1374:    def _holds(self, issue: dict, marker: str, comments: list[str]) -> bool:
    1385:    def _fill_and_close(
    1420:    def _landing(self, change: dict) -> bool:
    1443:    def closed_by(message: str) -> list[int]:
    1449:    def _closing(url: str) -> str:
    1453:    def archive(self, change: dict) -> tuple[str | None, str | None]:
    1501:    def _settle(self, change: dict, own: str | None, land: bool) -> None:
    1538:def make(home: Path, cfg: dict) -> Tracker:

### Call 7

Command:
    sed -n 1,127p scripts/trackers/github.py && sed -n 188,240p scripts/trackers/github.py && sed -n 296,316p scripts/trackers/github.py && sed -n 750,1000p scripts/trackers/github.py
Exit: 0
Output:
                    out[i["number"]] = {
                        "triaged": TRIAGED in names,
                        "needs_info": NEEDS_INFO in names,
                        "comments": [c.get("body") or "" for c in i.get("comments") or []],
                    }
            return out

        # ------------------------------------------------------------ upstream
        #
        # A bug in the plugin, filed on the plugin's own repo (`sdlc.py upstream`), whatever
        # `archive.target` says. Core renders the title and body and keeps the record; these take
        # every value as an argument and set nothing GitHub drops for someone without push access to
        # the repo: no label, assignee or milestone.

        UPSTREAM_REPO_RE = re.compile(r"^https://github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?$")

        @classmethod
        def repo_of(cls, url: str | None) -> str | None:
            """`owner/name` from a manifest's `repository`, or None when it isn't a repo on GitHub."""
            m = cls.UPSTREAM_REPO_RE.match(url or "")

### Call 8

Command:
    grep -n "FAKE_GH\|def fake_gh\|fake_gh" tests/conftest.py | head -30; grep -rn "FAKE_GH_FAIL" tests/*.py | head -5; sed -n 1,140p tests/test_register_github.py
Exit: 0
Output:
                   "<!-- sdlc:seed:2026-12-01-1 -->\nsummary\n", [entry(1, 1, IDEA)]),
            _issue(2, "Saving a draft loses its title", ["sdlc:bug"],
                   "<!-- sdlc:seed:2026-12-01-2 -->\nsummary\n", [entry(2, 2, BUG)]),
            _issue(3, "Nits: docs", ["sdlc:nit", "theme:docs"], "<!-- sdlc:nits:docs -->\nsummary\n",
                   [entry(3, 3, NIT), _comment(3, 4, "Nice catch.", "NONE", "stranger"),
                    entry(3, 5, NIT2)]),
        ]  # fmt: skip


    def _edit(root: Path, text: str) -> Path:
        path = Path(sdlc.main_root(root)) / sdlc.REGISTER_EDITS / "edit.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path


    def _commit(root: Path, capsys, source: Path, **more) -> tuple[int, dict]:
        capsys.readouterr()
        code = sdlc.cmd_inbox_commit(root, source=source, **more)
        return code, json.loads(capsys.readouterr().out)

### Call 9

Command:
    sed -n 330,720p tests/conftest.py
Exit: 0
Output:
        monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
        return lambda: (
            json.loads(state.read_text(encoding="utf-8"))
            if state.exists()
            else {"issues": [], "calls": []}
        )


    # Claude Code, as a fake `claude` on PATH that replies as each test sets, so the factory's tests
    # (tests/test_factory_*.py) run an agent's session without a model: the `claude` fixture.
    FAKE_CLAUDE = """\
    #!/usr/bin/env python3
    import json, os, re, sys

    # As a real session streams them (244): a Bash call for each command the reply cites with an
    # `exit:` line, its result an error with `Exit code <n>` when that exit isn't 0.
    def bash_calls(reply, tag):
        cmd, n = None, 0
        for line in reply.splitlines():
            s = line.strip()

### Call 10

Command:
    grep -n "^def \|^[A-Z_]* = " scripts/retro.py | head -400
Exit: 0
Output:
    7061:def _question_blocks(text: str) -> list[tuple[str | None, int, str, str]]:
    7083:def insight_questions(home: Path, cfg: dict) -> tuple[list[dict], list[str]]:
    7118:def _pick(out: dict, path: str) -> tuple[bool, object]:
    7128:def _put(into: dict, path: str, value: object) -> None:
    7136:def insight_bundles(out: dict, questions: list[dict], own: bool) -> list[dict]:
    7162:FIELD_RE = re.compile(rf"^({'|'.join(INSIGHT_FIELDS)}):[ \t]*(.*)$")
    7163:DISPOSITION_RE = re.compile(r"^(?:seed\s+(\S+)|(?:intent|dropped|none):\s*\S.*)$")
    7166:def insight_answers(
    7209:def _draft_answers(
    7222:def _lean_out(out: dict, metrics: bool) -> dict:
    7240:def retro_insights(home: Path, cfg: dict, today: date | None = None) -> dict:
    7255:def cmd_retro(
    7283:GUARDS_REVIEW = frozenset({
    7288:LAND_REST_NOTE = (
    7292:SENSITIVE_NOTE = (
    7298:def _tune_notes(home: Path, cfg: dict) -> dict[str, str]:
    7310:NEVER_RECORDED = (
    7322:def _tune_row(figure: str, value: object, n: int | None, of: str, why: str) -> dict:
    7330:def _tune_window(home: Path, trunk: str | None) -> list[dict]:
    7338:def _host_rows(home: Path, cfg: dict) -> dict[str, list[dict]]:

### Call 11

Command:
    sed -n 1,45p scripts/retro.py && sed -n 100,172p scripts/retro.py && sed -n 455,800p scripts/retro.py
Exit: 0
Output:
            return {"since": None, "n": 0, "share": None, "unmeasured": 0, "seeds": None,
                    "milestones": None, "intents": None,
                    "missing": ["no earlier retrospective to follow through on"]}  # fmt: skip
        trunk = cfg["git"]["base"]
        seeds = _seed_follow(home, since, trunk, changes, missing)
        milestones = _milestone_follow(home, cfg, since, trunk, missing)
        intents = _intent_follow(home, cfg, since, trunk, changes, missing)
        kinds = [k for k in (seeds, milestones, intents) if k]
        n = sum(k["n"] for k in kinds)
        kept = sum(k["done"] + k["dropped"] for k in kinds)
        unmeasured = sum(r["verdict"] == "unmeasured" for r in (milestones or {}).get("rows", []))
        return {"since": since["date"], "n": n, "share": round(kept / n, 2) if n else None,
                "unmeasured": unmeasured, "missing": missing, "seeds": seeds,
                "milestones": milestones, "intents": intents}  # fmt: skip


    def value_band(
        home: Path,
        cfg: dict,
        since: dict | None,

### Call 12

Command:
    sed -n 3986,4070p scripts/retro.py && sed -n 5205,5313p scripts/retro.py
Exit: 0
Output:
            "pipeline": f["pipeline"],
            "direction": direction,
            "metrics": f["metrics"],
            "product": product,
            "prose": prose_metrics(home, cfg),
            "architecture": _architecture(home, cfg, since, changes, kind, lookback),
            "spend": f["spend"],
            "cost": f["cost"],
            "tests": _tests(home, cfg, lookback),
            "surface": f["surface"],
            "simplicity": {"workarounds": f["workarounds"], "subtraction": f["subtraction"]},
            "scorecard": f["scorecard"],
            "experience": {"last": f["experience_last"]},
            "hosts": f["hosts"],
            "harness": f["harness"],
            **f["value"],
        }


    def _origins(changes: list[dict]) -> dict:

### Call 13

Command:
    sed -n 5583,5870p scripts/retro.py && sed -n 6030,6060p scripts/retro.py
Exit: 0
Output:
    def _review_at(home: Path, name: str, sha: str, counts: dict | None) -> dict:
        """What a closed change's ship review left, from its own commit: its findings.md (`file`), only
        the `Sdlc-Findings` counts (`trailer`), or neither (`unknown`, never a clean review)."""
        text = sdlc._git(home, "show", f"{sha}:{sdlc.work_rel(home)}/{name}/{sdlc.FINDINGS}")
        entries, problems = sdlc._findings_from_text(text) if text else ([], [])
        keys = ("id", "rank", "pass", "title", "class", "disposition", "by", "evidence", "reason")
        return {
            "state": "file" if text else "trailer" if counts else "unknown",
            "counts": counts,
            "findings": [{k: e[k] for k in keys} for e in entries],
            # A section that no longer parses is said, never quietly one finding fewer.
            "problems": problems,
        }


    # ---------------------------------------------------------------- the hosts (208)

    # The person's list of host repos to read, in the main checkout, gitignored like `terms.local`.
    HOSTS_FILE = ".sdlc/hosts.local"

### Call 14

Command:
    sed -n 1124,1225p scripts/retro.py && sed -n 1791,1830p scripts/retro.py && grep -n "pipeline_counts" scripts/retro.py && sed -n 2023,2050p scripts/retro.py
Exit: 0
Output:
        by_stage: dict[str, dict] = {}
        by_group: dict[str, dict] = {}
        for d in captured:
            m = d["metrics"]
            group = f"tier {d['tier']}, {m.get('mode') or 'manual'}"
            for key, table in ((d.get("dropped_at", "unknown"), by_stage), (group, by_group)):
                sums = table.setdefault(key, {"changes": 0, **dict.fromkeys(DROPPED_COST, 0)})
                sums["changes"] += 1
                for k in DROPPED_COST:
                    value = m["totals"].get(k)
                    sums[k] += value if isinstance(value, int) else 0
        return {
            "captured": len(captured),
            "uncaptured": len(dropped) - len(captured),
            "by_stage": by_stage,
            "by_group": by_group,
        }


    CLOCKS = ("agent", "response", "away", "blocked")

### Call 15

Command:
    sed -n 1010,1065p scripts/retro.py && sed -n 821,835p scripts/retro.py && grep -n "^def dropped_changes\|^def retired_entries\|^def _milestone_verdicts\|^def window_start\|^def last_retrospective\|^def retrospectives\|^def render_issue\|^def register_backend\|^def base_config\|^def _config_at\|^def git_memo\|^REACHED\|^def ideas_of\|^def cmd_next\|^def next_up\|^def _change_marker\|^CHANGE_MARKER\|^def cmd_retro_commit\|^def _body_of\|^def _artifact_block\|^def _days_between\|^RETIRE_REASONS\|^def register_of\|^def inbox_entries" scripts/*.py
Exit: 0
Output:
    scripts/sdlc.py:1129:def git_memo():
    scripts/sdlc.py:1146:def git_memo_off():
    scripts/sdlc.py:2371:def inbox_entries(root: Path) -> list[dict]:
    scripts/sdlc.py:2480:def ideas_of(rec: dict) -> list[str]:
    scripts/sdlc.py:7686:REACHED = (*(s for s in STAGES if s != "dropped"), "unknown")
    scripts/sdlc.py:9380:def _body_of(text: str) -> str:
    scripts/sdlc.py:9448:def _artifact_block(name: str, text: str) -> str:
    scripts/sdlc.py:9471:def render_issue(
    scripts/sdlc.py:9934:def dropped_changes(home: Path, since: str | None, trunk: str | None) -> list[dict]:
    scripts/sdlc.py:11307:def base_config(root: Path) -> dict:
    scripts/sdlc.py:11333:def register_backend(root: Path) -> tuple[str, str | None]:
    scripts/sdlc.py:11339:def register_of(root: Path):
    scripts/sdlc.py:11582:def _days_between(start: str, end: str) -> int | None:
    scripts/sdlc.py:11589:def retrospectives(home: Path, trunk: str | None) -> list[dict]:
    scripts/sdlc.py:11629:def window_start(since: dict | None) -> str | None:
    scripts/sdlc.py:11635:def last_retrospective(home: Path, trunk: str | None) -> dict | None:
    scripts/sdlc.py:11823:def retired_entries(home: Path, trunk: str | None, since: str | None = None) -> list[dict]:
    scripts/sdlc.py:11859:def _milestone_verdicts(
    scripts/sdlc.py:12048:def next_up(home: Path, cfg: dict, holding: list[dict], today: date) -> dict:
    scripts/sdlc.py:12372:RETIRE_REASONS = {

### Call 16

Command:
    sed -n 775,810p scripts/sdlc.py && sed -n 1120,1160p scripts/sdlc.py && sed -n 9934,10010p scripts/sdlc.py && sed -n 11300,11350p scripts/sdlc.py && sed -n 11589,11660p scripts/sdlc.py && sed -n 11823,11960p scripts/sdlc.py && sed -n 12372,12395p scripts/sdlc.py
Exit: 0
Output:
    }
    INBOX_SUBJECTS = ("File", "Retire", "Update")
    # The part of a register commit's subject naming the issues triage closed (`_inbox_commit()`).
    TRIAGE_SUBJECT = "Triage"
    # What triage can decide about an issue that closes it there: nothing more will be done. Anything
    # else is filed as an entry or put on a change's `closes:` line, and closes when that lands.
    TRIAGE_VERDICTS = ("resolved", "wontfix", "not-a-bug", "duplicate")
    TRIAGE_REF_NEEDED = ("resolved", "duplicate")


    def _triage_verdicts(
        triaged: list[str], whys: list[str], refusals: list[str]
    ) -> tuple[list[str], list[str], list[int]]:
        """`--triaged <N>=<verdict>[:<ref>]` and `--why <N>=<text>` as the `Sdlc-Triaged:` trailers,
        the `Why #N:` body lines and the issue numbers, adding to `refusals` what's malformed: a
        verdict not in TRIAGE_VERDICTS, a resolved or duplicate one with no ref, any other with no
        why. The why is the reason the issue's closing comment gives."""
        said: dict[int, str] = {}
        for w in whys:
            n, _, text = w.partition("=")

### Call 17

Command:
    sed -n 9370,9560p scripts/sdlc.py && sed -n 7680,7690p scripts/sdlc.py
Exit: 0
Output:
            "issue_title": TITLE_ID_RE.sub("", rec["title"]) or None,
            "body": "",
            "comments": [],
            "error": None,
            # The labels a tracker may set or remove: an impact's old name too, which nothing sets any
            # more, so the next sync takes that label off.
            "vocabulary": {
                "tier": list(TIER_ARTIFACTS),
                "stage": STAGES,
                "impact": [*IMPACTS, *run_records.IMPACT_WAS],
            },
        return own, unclaimed


    # A dropped change says why under this heading of its intent, and its frontmatter's `dropped_at:`
    # says how far it got: one of these. `shipped` only of one whose pull request never merged (527).
    DROPPED = "Dropped"
    REACHED = (*(s for s in STAGES if s != "dropped"), "unknown")
    # What `new` writes beside a change's folder, committed with it whether it ships or is dropped.
    STATE_FILES = (LAST_ID,)

### Call 18

Command:
    grep -n "^def _change_record\|^def load_change\|dropped_at\|\"proposed\"" scripts/sdlc.py | head -40 && grep -n "def _record_commit\|def _close_apart\|Sdlc-Counted" scripts/closing.py | head
Exit: 0
Output:
    3901:    return _stamp(text, {"stage": "dropped", "updated": stamp, "dropped_at": reached}, "dropped_at")
    5623:        "proposed": f"waiting on review: {again} once it has merged",
    5629:    if state == "proposed" and seen.get("auto_merge") is False:
    5687:        "proposed": f"waiting on review: {again} once it has merged",
    5693:    if state == "proposed" and seen.get("auto_merge") is False:
    5785:    first = next((c["change"] for c in changes if c["state"] in ("proposed", "live")), None)
    5795:        if c["state"] == "proposed":
    7683:# A dropped change says why under this heading of its intent, and its frontmatter's `dropped_at:`
    7772:    """Record a change as dropped on its own branch: stamp `stage: dropped` and `dropped_at:` in
    7805:    reached = (frontmatter_list(text, "dropped_at") or [""])[0]
    9830:def _change_record(name: str, text: str | None, sha: str, closed: bool, read: bool = True) -> dict:
    9855:    rec["proposed"] = frontmatter_list(text or "", "proposed") or []
    9871:        rec["dropped_at"] = (frontmatter_list(text, "dropped_at") or [""])[0] or "unknown"
    9919:                    was = {k: landed[k] for k in ("impact", "proposed") if k in landed}
    9937:    parent, the branch's tip, holds the intent with `dropped_at:` and the reason. Never counted by
    15059:            found |= {"path": rel, "proposed": _without_lines(working, {at})}
    15139:            out["refresh"].append({"doc": key, "path": rel, "units": changes, "proposed": proposed})
    3519:def _close_apart(c: _Close) -> int:
    4514:COUNTED = "Sdlc-Counted"
    4755:def _record_commit(r: _RecordPr, head: str) -> tuple[str, dict[str, str], str | None]:

### Call 19

Command:
    sed -n 1567,1600p scripts/sdlc.py && sed -n 1660,1680p scripts/sdlc.py && sed -n 9830,9880p scripts/sdlc.py && sed -n 3519,3600p scripts/closing.py
Exit: 0
Output:
    # ------------------------------------------------ the question


    def _question(c: _Close, step: str) -> str:
        """The question close's WAIT asks for this run, word for word: everything the run does, and,
        while the change isn't merged, everything a later run does without asking again."""
        b, base, remote, n = c.branch, c.trunk or c.cfg["git"]["base"], c.remote, _number(c)
        pr = f"#{(c.entry or {}).get('number')}"
        tidy = "archive it to its GitHub issue, remove its worktree and delete its branch"
        if sdlc.register_of(c.main) is sdlc.register_github:
            # Its entries are GitHub writes, made once merged, never in a commit (558 R11).
            tidy = f"file and retire its register entries on GitHub issues, {tidy}"
        named = _named(c.fold) if c.fold else ""
        shipped = " and with what was shipped since" if step == "fold again" else ""
        later = (
            f"then, on a later /sdlc:close {n}, bring that branch up to date with a leased push if "
            f"{base} has moved, or, once merged, fast-forward {base}, {tidy}"
        )
        asked = {

### Call 20

Command:
    sed -n 4505,4530p scripts/closing.py && sed -n 4740,4800p scripts/closing.py && sed -n 7634,7831p scripts/retro.py
Exit: 0
Output:
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                path.unlink(missing_ok=True)
                undo()
                sdlc._git(home, "reset", "-q", "--", *own, report_at)
                return emit(1)
        report["done"].append("commit")
        report["sha"] = sdlc._git(home, "rev-parse", "--short", "HEAD")
        # Only once the commit holds the report: a failed git step above leaves it for a rerun.
        if answers is not None:
            (home / draft_at).unlink(missing_ok=True)
            report["done"].append("draft removed")
        if experience is not None:
            (home / felt_at).unlink(missing_ok=True)
            report["done"].append("experience draft removed")
        if source is not None:
            sdlc.drop_edit_file(home, source)
        if in_flight:
            sdlc.closing._leave_record(r, report)
        return emit(0)

### Call 21

Command:
    sed -n 1,60p scripts/register_file.py && grep -n "renamed" scripts/register_github.py scripts/retro.py scripts/sdlc.py | head -20 && grep -n "def _register_plan" -A30 scripts/retro.py | head -45
Exit: 0
Output:
    7618-                     "/sdlc:bug does the rest" for line in named]  # fmt: skip
    7619-    plan = register.plan(home, edits)
    7620-    refusals += plan["refusals"]
    7621-    if not refusals:
    7622-        before = sdlc.parse_entries(register.read(home, "HEAD") or "")
    7623-        refusals += register_drift(before, plan["after"])
    7624-    if source is not None:
    7625-        ranked = {i for i, _, _ in edits["set"]}
    7626-        refusals += sdlc.priority_problems([e for e in plan["after"] if e["id"] in ranked])
    7627-        seeds = [e for e in plan["after"] if e["id"] in plan["file"]]
    7628-        words = sdlc.severities(home, cfg)
    7629-        for found in sdlc.entry_problems(seeds, words, plan["after"]).values():
    7630-            refusals += found
    7631-    return plan, refusals
    7632-
    7633-
    7634-def cmd_retro_commit(
    7635-    root: Path,
    7636-    today: date | None = None,
    7637-    source: Path | None = None,

### Call 22

Command:
    grep -n "dropped_changes\|drop_sha\|for d in dropped\|for rec in dropped\|in dropped" scripts/retro.py scripts/sdlc.py | grep -v "^.*#" | head -40
Exit: 0
Output:
    scripts/retro.py:743:        *sdlc.dropped_changes(home, sdlc.window_start(since), trunk),
    scripts/retro.py:750:        gave_up = next((c["name"] for c in dropped if item["id"] in c.get("proposed", [])), None)
    scripts/retro.py:1138:    for rec, gone in [*((c, False) for c in changes), *((d, True) for d in dropped)]:
    scripts/retro.py:2029:    captured = [d for d in dropped if (d.get("metrics") or {}).get("totals")]
    scripts/retro.py:4023:    dropped = sdlc.dropped_changes(home, start, trunk)
    scripts/retro.py:4817:    gone |= {d["name"]: d["drop_date"] for d in sdlc.dropped_changes(home, None, trunk)}
    scripts/retro.py:5230:    for rec in dropped:
    scripts/retro.py:5233:        fork = sdlc._git(home, "merge-base", f"{rec['drop_sha']}^1", f"{rec['drop_sha']}^2")
    scripts/retro.py:5260:        "dropped_at_counts": dict(Counter(d.get("dropped_at", "unknown") for d in dropped)),
    scripts/retro.py:6216:            "dropped": sdlc.dropped_changes(checkout, None, ref),
    scripts/retro.py:6340:        "dropped_at": dict(sorted(Counter(d["dropped_at"] for d in dropped).items())),
    scripts/retro.py:6352:        "drop_share": _share(len(dropped), n),
    scripts/sdlc.py:2926:        dropped = [d["name"] for d in dropped_changes(home, None, trunk)] if reworked else []
    scripts/sdlc.py:9934:def dropped_changes(home: Path, since: str | None, trunk: str | None) -> list[dict]:
    scripts/sdlc.py:9938:    a release, which reads only `Close` commits. Each record adds `drop_sha`, `drop_date`,
    scripts/sdlc.py:9947:        drop_sha, parents, drop_date, drop_at, subject = (line.split("\x00") + [""] * 4)[:5]
    scripts/sdlc.py:9951:            text = _git(home, "show", f"{drop_sha}^2:{work_rel(home)}/{name}/intent.md")
    scripts/sdlc.py:9953:            rec.update(drop_sha=drop_sha, drop_date=drop_date, drop_at=drop_at)
    scripts/sdlc.py:9957:                _git(home, "show", "-s", "--format=%B", drop_sha)

### Call 23

Command:
    sed -n 4794,4830p scripts/retro.py && sed -n 4979,5085p scripts/retro.py && sed -n 2915,2935p scripts/sdlc.py && sed -n 6084,6092p scripts/retro.py && sed -n 6462,6540p scripts/retro.py
Exit: 0
Output:
            "busiest": None
            if busiest is None
            else {
                "closed": len(busiest["closed"]),
                "by_way": _by_way_medians(busiest["closed"]),
            },  # fmt: skip
            # What setup last recorded (`SETUP_RECORDED_NOTE`), never compared with this plugin's.
            "versions": {
                "setup_recorded": dict(sorted(Counter(h["version"] for h in hosts).items())),
            },
            "surface": _host_surface(hosts),
        }
        words = set().union(*vocab.values())
        figures, dropped_names = _scrub(figures, words)
        figures["read"]["dropped_names"] = dropped_names
        return figures


    def _hosts_text(hosts: dict | None) -> str:
        """`{{hosts}}` (R11): in the plugin's own repo, how many hosts were read of how many listed,

### Call 24

Command:
    sed -n 1,80p tests/test_retro.py && grep -n "^def _\|^def [a-z_]*(" tests/test_retro.py | head -60 && grep -n "^def \|^@pytest.fixture" tests/test_bugs.py | head -40
Exit: 0
Output:
    280:def _commit(root: Path, capsys, *reasons: str) -> tuple[int, dict]:
    286:def test_inbox_commit_files_a_new_bug(tmp_path: Path, capsys, form) -> None:
    296:def test_inbox_commit_updates_a_retagged_entry(tmp_path: Path, capsys, form) -> None:
    304:def test_inbox_commit_retires_with_a_reason_and_a_trailer(tmp_path: Path, capsys, form) -> None:
    322:def test_inbox_commit_retires_an_entry_another_waits_on(tmp_path: Path, capsys, form) -> None:
    339:def test_inbox_commit_refuses_before_writing(tmp_path: Path, capsys) -> None:
    355:def _idea(entry_id: str, title: str, tag: str = "idea") -> str:
    360:def test_inbox_commit_retires_by_the_entry_s_kind(tmp_path: Path, capsys, form) -> None:
    415:def _taking(root: Path, name: str, approach: str, stage: str = "build", held: str = "") -> None:
    431:def test_inbox_commit_never_retires_a_nit_an_open_change_takes_in(
    456:def test_inbox_commit_never_retires_what_an_open_change_builds_or_fixes(
    481:def test_inbox_commit_never_retires_a_seed_named_second_on_an_open_change(
    503:def test_bug_commit_is_gone(monkeypatch) -> None:
    510:def _tree(root: Path, name: str = "001-x") -> Path:
    516:def _tree_inbox(tree: Path, *entries: str) -> None:
    522:def _edit_file(root: Path, text: str) -> Path:
    529:def _file(tree: Path, capsys, text: str) -> tuple[int, dict]:
    535:def test_a_worktree_files_its_edits_on_main(tmp_path: Path, capsys) -> None:
    557:def test_a_worktree_files_nothing_without_a_file(tmp_path: Path, capsys, monkeypatch) -> None:
    581:def test_inbox_commit_refuses_a_stray_path_and_another_branch(tmp_path: Path, capsys, form) -> None:

### Call 25

Command:
    sed -n 77,200p tests/test_retro.py && sed -n 431,490p tests/test_retro.py
Exit: 0
Output:
    def test_dropped_changes_are_counted_apart_and_by_how_far_they_got(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        _drop(root, "002-draft-sync", at="build")
        _drop(root, "003-draft-export", at="plan", dropped="2026-10-04")
        out = _retro(root)
        assert [c["name"] for c in out["changes"]] == ["001-reopen-drafts"]
        assert [d["name"] for d in out["dropped"]] == ["002-draft-sync", "003-draft-export"]
        first = out["dropped"][0]
        assert first["dropped_at"] == "build" and first["reason"] == "Nobody needed it."
        assert first["days_open"] == 2 and first["tier"] == 2 and first["files"] == 2
        assert out["dropped_at_counts"] == {"build": 1, "plan": 1}
        assert out["problems"] == [], "a dropped change never settles an impact"
        assert out["impacts"] == {"patch": 1}


    def test_retro_prints_each_change_s_numbers_only_when_asked(tmp_path: Path, capsys) -> None:
        """R3, R4: the per-change `metrics` of closed and dropped changes are left out of what retro

### Call 26

Command:
    grep -n '"Reason \|f"Reason\|Reason {' scripts/sdlc.py | head; grep -n "retired\b\|\"retired\"\|'retired'" scripts/metrics.py | head -20; grep -n "^def bug_entries\|^def _bug_of\|^def parse_entries\|^def entry_kind\|^def is_bug\|reported" scripts/sdlc.py | head -30
Exit: 0
Output:
    12946:            reason_lines.append(f"Reason {k}: {given[k]}")
    335:# `sdlc-factory:spec` here, in `SKILL_STAGE`, `GATES` and `SPEC_SKILLS` is a retired skill (517):
    2346:        elif key in ("fixes", "retired", "triaged") and name:
    2383:def parse_entries(text: str) -> list[dict]:
    2575:def is_bug(entry: dict) -> bool:
    2580:def entry_kind(entry: dict) -> str:
    2649:def bug_entries(root: Path, words: list[str] | None = None) -> tuple[list[dict], list[str]]:
    2651:    severity missing or not among the process doc's words. Its reported date is its id's."""
    2666:                "reported": e["date"],
    2721:    ages = [_age_days({"created": b["reported"]}, today) for b in bugs]
    2844:                # A spec or plan missing or left as the template is reported above already.
    3893:    reported instead of written past.
    4313:        b["age_days"] = _age_days({"created": b["reported"]}, today)
    9965:    template is input, and bad input is reported rather than raised. `{name}` is filled for a
    11023:    skips an upload; a refused notes push is reported, never a failed publish."""
    11164:    # published, so it is reported, never a failed publish.
    11697:# reported by `retro`, not refused.
    12943:                f"Sdlc-Retired: {k} severity={severity} reported={e['date']} reason={given[k]}"
    14584:# Classes a refresh proposes text for; the rest are reported or left alone.

### Call 27

Command:
    sed -n 12925,12960p scripts/sdlc.py && sed -n 2383,2420p scripts/sdlc.py && sed -n 2575,2700p scripts/sdlc.py
Exit: 0
Output:
            return [f"{name} has no `Severity:` line"]
        if words and severity not in words:
            return [f"{name}: Severity must be one of {'|'.join(words)}, got {severity!r}"]
        return []


    def entry_problems(entries: list[dict], words: list[str], everyone: list[dict]) -> dict:
        """What's wrong with each of `entries`, by id, read by the readers `vet`, `nits` and `bugs`
        use (`_nit_problems()`, `_bug_problems()`, `priority_problems()`, `entry_issues()`), an id
        `everyone` (the register as it will be) holds twice, and an entry with no line of
        description; each problem ends naming the skill step that writes that kind (`GAP_STEPS`).
        Only the entries given are read: one long in the register is never `inbox-commit`'s to
        refuse (428)."""
        counts = Counter(e["id"] for e in everyone)
        out: dict[str, list[str]] = {}
        for e in entries:
            kind = entry_kind(e)
            found = _nit_problems(e) if kind == "nit" else []
            found += _bug_problems(e, words) if kind == "bug" else []
            found += priority_problems([e])

### Call 28

Command:
    grep -n '"retired"\]\|\["triaged"\]\|\["reported"\]\|bugs\["retired\|bugs\[.triaged\|bugs\[.reported\|DROPS_UNCOUNTED\|follow_through\|\["seeds"\]' scripts/retro.py | head -30; grep -rn '"triaged"\|"retired"' templates/retro*.md 2>/dev/null | head; ls templates | head -40
Exit: 0
Output:
    810:        "follow_through": _follow_through(home, cfg, since, changes),
    2862:    mix, ttu, ft = value["work_mix"], value["time_to_users"], value["follow_through"]
    3664:            + (DROPS_UNCOUNTED if DROPS_UNMEASURED in (figures.get("unmeasured") or []) else "")
    5617:        if b["id"] and in_window(b["reported"]):
    5651:         "reported": b["reported"], "text": "\n".join(filter(None, [b["title"], b["text"]]))}
    5709:        (str(b["reported"]), str(b["introduced_by"]))
    5844:                    "age_days": sdlc._age_days({"created": b["reported"]}, today),
    7028:        "work_mix", "time_to_users", "follow_through", "direction.milestones", "hosts.all",
    7051:    "Tradeoffs": ("work_mix", "time_to_users", "follow_through", "hosts.all"),
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md

### Call 29

Command:
    sed -n 3620,3770p scripts/retro.py && cat templates/retro.md | head -80 && grep -n "bugs\b\|\.get(\"bugs\|\[\"bugs\"\]" scripts/retro.py | sed -n 1,60p
Exit: 0
Output:
    4044:    ways = by_way(changes, process["lead"], cost.pop("_landed"), bugs, since, today)
    4055:        "paths": paths, "diffs": diffs, "rework": rework, "questions": questions, "bugs": bugs,
    4779:    """The register's entries a retrospective may re-rank: open ideas and bugs, each with its
    4859:    history, 493): each change's `reworks:` ids and its fixed bugs' `Introduced by:`, resolved
    5239:    rework, questions, bugs = f["rework"], f["questions"], f["bugs"]
    5281:        "bugs": bugs,
    5584:    """What retro counts about bugs in its window: each reported one once, by id and its reported
    5593:    open_bugs = sdlc.bug_entries(home, words)[0]
    5616:    for b in open_bugs:
    5627:    # Each `Introduced by:` value's change in history, worked out once however many bugs name it.
    5652:        for b in open_bugs
    5679:            {"bugs": 0, "tier": (history.get(name) or {}).get("tier"),
    5682:        row["bugs"] += 1
    5694:            # Named by any of the change's escaped bugs; unknown while one couldn't be read.
    5701:    # The escape rate, this window's against the one before: bugs reported in a window and tied
    5786:    # The same bugs by the window their introducing change closed in (429 R1), whenever they
    5787:    # were reported: a window's changes are the ones it closed, so its bugs are theirs alone.
    5846:                for b in open_bugs
    5872:    attributed bugs reported within `ESCAPE_HORIZON_DAYS` of their introducing change's close,
    7037:        "process.escapes", "process.rework", "process.review_sources", "rework_questions", "bugs",

### Call 30

Command:
    grep -n "^@_memoised" -A1 scripts/retro.py; grep -n "def tune\b\|^def tune" scripts/retro.py; sed -n 2344,2420p scripts/retro.py | grep -n "escapes\|reported" ; grep -n "escapes\"\]\[\"reported\|\[\"escapes\"\]" scripts/retro.py | head
Exit: 0
Output:
    --
    5204:@_memoised
    5205-def retro(home: Path, cfg: dict, today: date | None = None) -> dict:
    --
    7239:@_memoised
    7240-def retro_insights(home: Path, cfg: dict, today: date | None = None) -> dict:
    --
    7528:@_memoised
    7529-def tune(home: Path, cfg: dict) -> dict:
    7529:def tune(home: Path, cfg: dict) -> dict:
    8:    `rework_splits()`'s, beside its counts) and escapes, and
    61:        "escapes": {
    62:            "reported": sum((bugs.get("reported") or {}).values()),
    2796:        n, closed = r["escapes"], r["changes"]
    2919:    tput, esc = ways["throughput"], ways["escapes"]
    2998:        ("lead time", process["lead"]), ("escape rate", process["escapes"]),
    3679:            [[process["escapes"][k]
    3743:            "Escapes:\n\n" + values["escapes"], "Rework:\n\n" + values["rework"],
    3951:    esc = process["escapes"]
    3965:        got = ways["escapes"][way]

### Call 31

Command:
    sed -n 589,722p tests/test_retro.py
Exit: 0
Output:
            fix("2026-10-18-4", "004"), fix("2026-10-18-5", "005"), fix("2026-10-18-6", "099"),
        ))  # fmt: skip
        out = _retro(root)
        window = out["bugs"]["rate"]["window"]
        assert sdlc.retro.PANELS == ("chosen", "light", "full", "by hand", "unrecorded")
        assert window["by_panel"] == {
            "chosen": {"escapes": 1, "changes": 1, "rate": 1.0},
            "light": {"escapes": 1, "changes": 1, "rate": 1.0},
            "full": {"escapes": 1, "changes": 1, "rate": 1.0},
            "by hand": {"escapes": 1, "changes": 2, "rate": 0.5},
            "unrecorded": {"escapes": 2, "changes": 1, "rate": 2.0},
        }
        assert sum(p["escapes"] for p in window["by_panel"].values()) == window["escapes"] == 6
        text = sdlc.retro._panel_text(out["bugs"])
        assert "Introduced by a change reviewed by" in text
        for name in sdlc.retro.PANELS:
            assert f"| {name} |" in text, name


    def test_rework_links_are_split_by_the_reworked_change_s_approval(tmp_path: Path) -> None:

### Call 32

Command:
    grep -n "^def _filed\|^def test_a_retrospective_reads_each_change_s_diff_once" -A18 tests/test_retro.py | head -50; tail -30 tests/test_retro.py
Exit: 0
Output:
    def test_overlaps_are_unmeasured_in_a_host(tmp_path: Path) -> None:
        """R13: a host gets the diff, never overlaps or wraps, whatever its docs hold."""
        root = _repo(tmp_path)
        (root / "docs").mkdir()
        (root / "docs" / "FEATURES.md").write_text(FEATURES_DOC, encoding="utf-8")
        _snap(root, "2026-12-01", session=_session())
        h = _harness(root)
        unmeasured = {"state": "unmeasured", "why": sdlc.retro.OWN_ONLY_WHY}
        assert h["overlaps"] == unmeasured and h["wraps"] == unmeasured


    def test_each_wrap_is_listed_with_its_presence(tmp_path: Path) -> None:
        """R14: each `wrap` marker with its presence here and `elsewhere: unmeasured`, and no
        proposal of an adopt."""
        root = _own_plugin(tmp_path)
        _snap(root, "2026-12-01", flags=("--worktree",))
        h = _harness(root)
        assert h["wraps"] == [{"feature": "worktree", "built_in": "flag:--worktree", "present": True,
                               "elsewhere": "unmeasured"}]  # fmt: skip
        assert "adopt" not in json.dumps(h).lower()

### Call 33

Command:
    cat >> tests/test_retro.py <<'EOF'


    # ---------------------------------------------------------------- the issue register's history (590)


    def test_each_change_s_pipeline_counts_are_read_once(tmp_path: Path, monkeypatch) -> None:
        """590 R20 (nit 2026-12-26-12): `_pipeline()` and the escape rate's `by_panel` share one
        `pipeline_counts()` a change, read once a retrospective."""
        root = _repo(tmp_path)

        def fix(bug: str, by: str) -> str:
            return f"Sdlc-Fixes: {bug} severity=high reported={bug[:10]} introduced_by={by}"

        _close(root, "001-reopen-drafts")
        _close(root, "002-draft-titles")
        _close(root, "003-keep-one-draft", closed="2026-10-20",
               trailers=(fix("2026-10-18-1", "001"), fix("2026-10-18-2", "002")))  # fmt: skip
        real, calls = sdlc.run_records.pipeline_counts, Counter()

        def counting(show, listing):
            intent = show("intent.md") or ""
            calls[next((x for x in intent.splitlines() if x.startswith("slug:")), "?")] += 1
            return real(show, listing)

        monkeypatch.setattr(sdlc.run_records, "pipeline_counts", counting)
        out = _retro(root)
        assert out["bugs"]["rate"]["window"]["by_panel"]["by hand"]["escapes"] == 2
        assert len(calls) == 3 and set(calls.values()) == {1}, calls
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_each_change_s_pipeline_counts_are_read_once 2>&1 | tail -5
Exit: 0
Output:
    tests/test_retro.py:8902: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_each_change_s_pipeline_counts_are_read_once
    1 failed in 3.35s

### Call 34

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_each_change_s_pipeline_counts_are_read_once 2>&1 | grep -E "^E" | head -5
Exit: 0
Output:
    E       AssertionError: Counter({'slug: reopen-drafts': 2, 'slug: draft-titles': 2, 'slug: keep-one-draft': 2})
    E       assert (3 == 3 and {2} == {1}
    E        +  where 3 = len(Counter({'slug: reopen-drafts': 2, 'slug: draft-titles': 2, 'slug: keep-one-draft': 2}))
    E
    E         Extra items in the left set:

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None) -> dict:'''
    new = '''def _pipeline_memo(home: Path):
        """`counts(rec)`: a closed change's `run_records.pipeline_counts()`, read once a change however
        many readers ask (nit 2026-12-26-12): `report_figures()` hands one to `_pipeline()` and to
        `bugs_retro()`'s `by_panel`, and each makes its own when called alone."""
        seen: dict[tuple[str, str], object] = {}

        def counts(rec: dict):
            key = (rec["name"], rec["sha"])
            if key not in seen:
                seen[key] = sdlc.run_records.pipeline_counts(*_records_at(home, rec))
            return seen[key]

        return counts


    def _pipeline(
        home: Path, changes: list[dict], previous: list[dict] | None, counts=None
    ) -> dict:'''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''    mix may have made (`_mix_notes()`). Read-only."""
        counts = sdlc.run_records.pipeline_counts
        window = [{"rec": rec, "counts": counts(*_records_at(home, rec))} for rec in changes]'''
    new = '''    mix may have made (`_mix_notes()`). `counts` is `_pipeline_memo()`'s, one made here without
        it. Read-only."""
        counts = counts or _pipeline_memo(home)
        window = [{"rec": rec, "counts": counts(rec)} for rec in changes]'''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''        read = [(counts(*_records_at(home, rec)), rec) for rec in previous]'''
    new = '''        read = [(counts(rec), rec) for rec in previous]'''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''def bugs_retro(home: Path, cfg: dict, since: dict | None, changes: list[dict], today: date) -> dict:'''
    new = '''def bugs_retro(
        home: Path, cfg: dict, since: dict | None, changes: list[dict], today: date, counts=None
    ) -> dict:'''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''    introducing change's way (`_way()`). Read from the register and history alone."""
        trunk = cfg["git"]["base"]'''
    new = '''    introducing change's way (`_way()`). Read from the register and history alone. `counts` is
        `_pipeline_memo()`'s, one made here without it."""
        trunk = cfg["git"]["base"]
        counts = counts or _pipeline_memo(home)'''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''            counts = sdlc.run_records.pipeline_counts(*_records_at(home, rec)) if rec else None
                panels[name] = _panel(rec, counts)'''
    new = '''            panels[name] = _panel(rec, counts(rec) if rec else None)'''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''    bugs = bugs_retro(home, cfg, since, changes, today)
        cost = _cost(home, changes, dropped)
        pipeline = _pipeline(home, changes, previous)'''
    new = '''    counts = _pipeline_memo(home)
        bugs = bugs_retro(home, cfg, since, changes, today, counts)
        cost = _cost(home, changes, dropped)
        pipeline = _pipeline(home, changes, previous, counts)'''
    assert old in s
    s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_each_change_s_pipeline_counts_are_read_once 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.45s

### Call 36

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_each_change_s_pipeline_counts_are_read_once 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: Counter({'slug: reopen-drafts': 2, 'slug: draft-titles': 2, 'slug: keep-one-draft': 2})
    E       assert (3 == 3 and {2} == {1}
    E        +  where 3 = len(Counter({'slug: reopen-drafts': 2, 'slug: draft-titles': 2, 'slug: keep-one-draft': 2}))

### Call 37

Command:
    sed -n 1,40p tests/test_archive.py && grep -n "def _tracker\|def _gh_tracker\|tracker(\b\|\.holders(\|verdict_comments" tests/test_archive.py | head -10
Exit: 0
Output:
    import os
    import re
    import shutil
    import subprocess
    import sys
    from datetime import UTC, date, datetime
    from pathlib import Path

    import intents
    import pytest

    ROOT = Path(__file__).resolve().parents[1]


    def _load():
        spec = importlib.util.spec_from_file_location("sdlc_archive", ROOT / "scripts" / "sdlc.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    1776:    return sdlc.tracker(root, sdlc.load_config(root)[0])
    2325:    tracker = sdlc.tracker(root, sdlc.load_config(root)[0])

### Call 38

Command:
    sed -n 1760,1800p tests/test_archive.py && grep -n "^def _github\|^def _repo\|^def _init" -A15 tests/test_archive.py | head -50
Exit: 0
Output:
    71-    if github:
    72-        _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    73-    return root
    --
    1775:def _github(root: Path):
    1776-    return sdlc.tracker(root, sdlc.load_config(root)[0])
    1777-
    1778-
    1779-def test_mark_comments_once_labels_and_sets_the_parent(tmp_path, gh) -> None:
    1780-    root = _repo(tmp_path)
    1781-    _filed(gh, 50)
    1782-    _filed(gh, 51)
    1783-    for _ in range(2):
    1784-        assert (
    1785-            _github(root).mark(51, "Filed with #50.", "<!-- sdlc:intake:x -->", parent=50) is None
    1786-        )
    1787-    issue = _issue(gh, 51)
    1788-    assert [c["body"] for c in issue["comments"]] == ["<!-- sdlc:intake:x -->\nFiled with #50."]
    1789-    assert {"name": "triaged"} in issue["labels"] and issue["parent"] == 50
    1790-    edits = [c for c in gh()["calls"] if c[:3] == ["issue", "edit", "51"]]

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/conftest.py")
    s = p.read_text()
    old = '''if fail and args[:2] == ["issue", fail]:
        print("boom", file=sys.stderr)
        done(1)
    '''
    new = '''if fail and args[:2] == ["issue", fail]:
        print("boom", file=sys.stderr)
        done(1)
    # FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
    if fail == "all":
        print("boom: gh can't reach GitHub", file=sys.stderr)
        done(1)
    '''
    assert old in s; s = s.replace(old, new, 1)
    old = '''if args[0] == "api" and "--method" in args and "/issues/comments/" in " ".join(args):
        # A comment edited by its database id (558).
        wanted = next(a for a in args if "/issues/comments/" in a).rsplit("/", 1)[1]
        for i in st["issues"]:
            for c in i.get("comments") or []:
                if (c.get("url") or "").endswith(f"#issuecomment-{wanted}"):
                    c["body"] = json.load(sys.stdin)["body"]
                    done(out="{}")
    '''
    new = '''if args[0] == "api" and "--method" in args and "/issues/comments/" in " ".join(args):
        # A comment edited by its database id (558), its edit time the clock's next tick (590).
        wanted = next(a for a in args if "/issues/comments/" in a).rsplit("/", 1)[1]
        for i in st["issues"]:
            for c in i.get("comments") or []:
                if (c.get("url") or "").endswith(f"#issuecomment-{wanted}"):
                    c["body"] = json.load(sys.stdin)["body"]
                    st["clock"] = st.get("clock", 0) + 1
                    c["updatedAt"] = f"2026-10-26T00:{st['clock']:04d}"
                    done(out="{}")
    '''
    assert old in s; s = s.replace(old, new, 1)
    old = '''if args[0] == "api":
        # Lists from the state, as the `--jq` the tracker passes would leave them.'''
    new = '''if args[0] == "api" and any(a.startswith("repos/") and "/issues/comments?" in a for a in args):
        # Every issue's comments in REST's shape (590), those updated at `since` or after, in pages of
        # FAKE_GH_PAGE, printed as `gh api --paginate` prints them: one array after another.
        if fail == "comments":
            print("boom", file=sys.stderr)
            done(1)
        asked = next(a for a in args if "/issues/comments?" in a)
        query = dict(q.split("=", 1) for q in asked.partition("?")[2].split("&") if "=" in q)
        rows = []
        for i in st["issues"]:
            for c in i.get("comments") or []:
                if "#issuecomment-" not in (c.get("url") or ""):
                    continue
                rows.append({
                    "id": int(c["url"].rsplit("-", 1)[1]), "html_url": c["url"],
                    "issue_url": f"https://api.github.com/repos/o/r/issues/{i['number']}",
                    "user": {"login": (c.get("author") or {}).get("login")},
                    "author_association": c.get("authorAssociation") or "NONE",
                    "body": c.get("body") or "", "created_at": c.get("createdAt"),
                    "updated_at": c.get("updatedAt") or c.get("createdAt"),
                })
        if query.get("since"):
            rows = [r for r in rows if (r["updated_at"] or "") >= query["since"]]
        rows.sort(key=lambda r: r["id"])
        size = int(os.environ.get("FAKE_GH_PAGE") or 100)
        pages = [rows[k : k + size] for k in range(0, len(rows), size)] or [[]]
        done(out="".join(json.dumps(page) for page in pages))
    if args[0] == "api":
        # Lists from the state, as the `--jq` the tracker passes would leave them.'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
    '''
    new = '''    monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
        monkeypatch.delenv("FAKE_GH_PAGE", raising=False)
    '''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    grep -n "^def test_" tests/test_archive.py | tail -3
Exit: 0
Output:
    3444:def test_a_spec_line_that_fails_never_stops_close(tmp_path, gh, capsys, monkeypatch) -> None:
    3466:def test_close_records_the_machine_on_every_landed_change(tmp_path, gh, capsys, monkeypatch):
    3503:def test_a_machine_reading_that_fails_leaves_every_other_line(tmp_path, gh, monkeypatch):

### Call 40

Command:
    cat >> tests/test_archive.py <<'EOF'


    # ---------------------------------------------------------------- the register's history (590)


    def _commented(gh, n: int, *comments: tuple[int, str, str, str]) -> None:
        """Issue `n` on the fake GitHub holding `comments`, each (id, body, created, updated)."""
        state = gh()
        state["issues"].append({
            "number": n, "title": f"Holder {n}", "url": f"https://github.com/o/r/issues/{n}",
            "state": "OPEN", "labels": [{"name": "sdlc:idea"}], "body": "", "reason": None,
            "assignees": [], "blockedBy": [],
            "comments": [{"body": body, "author": {"login": "pat"}, "authorAssociation": "MEMBER",
                          "createdAt": made, "updatedAt": edited,
                          "url": f"https://github.com/o/r/issues/{n}#issuecomment-{cid}"}
                         for cid, body, made, edited in comments],
        })  # fmt: skip
        Path(os.environ["FAKE_GH_STATE"]).write_text(json.dumps(state), encoding="utf-8")


    def test_register_history_joins_pages_and_passes_since(tmp_path, gh, monkeypatch) -> None:
        """590 R3: one paginated read of the repo's issue comments since a time, its pages joined
        whatever `gh` prints between them, each comment as core reads it; a failure says why."""
        root = _repo(tmp_path)
        _commented(gh, 7, (1, "old", "2026-11-01T00:00:00Z", "2026-11-01T00:00:00Z"),
                   (2, "edited", "2026-11-01T00:00:00Z", "2026-12-02T00:00:00Z"),
                   (3, "new", "2026-12-03T00:00:00Z", "2026-12-03T00:00:00Z"))  # fmt: skip
        _commented(gh, 8, (4, "newer", "2026-12-04T00:00:00Z", "2026-12-04T00:00:00Z"))
        monkeypatch.setenv("FAKE_GH_PAGE", "2")
        found, why = _github(root).register_history("2026-12-01T00:00:00Z")
        assert why is None
        assert [(c["issue"], c["id"], c["body"]) for c in found] == [
            (7, 2, "edited"), (7, 3, "new"), (8, 4, "newer"),
        ]  # fmt: skip
        assert found[0] == {
            "issue": 7, "id": 2, "author": "pat", "association": "MEMBER", "body": "edited",
            "created": "2026-11-01T00:00:00Z", "updated": "2026-12-02T00:00:00Z",
        }  # fmt: skip
        asked = [c for c in gh()["calls"] if c[:1] == ["api"]]
        assert len(asked) == 1 and "--paginate" in asked[0]
        assert any("since=2026-12-01T00:00:00Z" in a for a in asked[0])
        monkeypatch.setenv("FAKE_GH_FAIL", "comments")
        assert _github(root).register_history(None) == (None, "boom")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_register_history_joins_pages_and_passes_since 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Output:
    E       AttributeError: 'Tracker' object has no attribute 'register_history'
    1 failed in 0.73s

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/trackers/github.py")
    s = p.read_text()
    old = '''from pathlib import Path

    ARCHIVE_LABEL = "sdlc"'''
    new = '''from pathlib import Path
    from urllib.parse import quote

    ARCHIVE_LABEL = "sdlc"'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''def _url(made: subprocess.CompletedProcess) -> str:'''
    new = '''def json_arrays(text: str) -> list:
        """The JSON arrays `text` holds one after another, as `gh api --paginate` prints a list's
        pages, joined into one list; raises `ValueError` on anything else."""
        decoder, at, out = json.JSONDecoder(), 0, []
        while True:
            while at < len(text) and text[at].isspace():
                at += 1
            if at == len(text):
                return out
            page, at = decoder.raw_decode(text, at)
            if not isinstance(page, list):
                raise ValueError("a page that isn't a list")
            out += page


    def _url(made: subprocess.CompletedProcess) -> str:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_register_history_joins_pages_and_passes_since 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Output:
    1 passed in 0.46s

### Call 42

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_register_history_joins_pages_and_passes_since 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert [(7, 2, 'edit...(7, 3, 'new')] == [(7, 2, 'edit..., 4, 'newer')]
    E

### Call 43

Command:
    grep -n "^def test_" tests/test_register_github.py | tail -5 && grep -n "def test_retro_commit_on_issues" -A40 tests/test_register_github.py | head -60
Exit: 0
Output:
    925-    monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    926-    code = sdlc.retro.cmd_retro_commit(root, date(2026, 12, 2), path)
    927-    out = json.loads(capsys.readouterr().out)
    928-    assert code == 0, out
    929-    assert _git(root, "log", "-1", "--format=%s") == "Retrospective 2026-12-02"
    930-    landed = _git(root, "show", "--name-only", "--format=", "HEAD").split()
    931-    assert ".sdlc/work/inbox.md" not in landed and ".sdlc/DIRECTION.md" in landed, landed
    932-    issues = _issues(gh())
    933-    assert "priority:low" in _labels(issues[1])
    934-    made = [i for i in issues.values() if i["title"] == "Name drafts"]
    935-    assert len(made) == 1 and len(made[0]["comments"]) == 1, "filed once"
    936-    assert not path.exists()
    937-
    938-
    939-# ---------------------------------------------------------------- R21
    940-
    941-AGENT = re.compile(r"claude|anthropic|co-authored-by|generated with|\bagent\b|\bmodel\b", re.I)
    942-
    943-
    944-def test_issue_text_names_no_agent() -> None:

### Call 44

Command:
    cat >> tests/test_register_github.py <<'EOF'


    # ---------------------------------------------------------------- the register's history (590)


    def _mark(n: int, cid: int, body: str, made: str, edited: str | None = None,
              assoc: str = "MEMBER", who: str = "pat") -> dict:  # fmt: skip
        """A comment on issue `n` as the fake GitHub keeps one, with real ISO times."""
        return {**_comment(n, cid, body, assoc, who), "createdAt": made, "updatedAt": edited or made}


    def _retired(ident: str, text: str, why: str, kind: str = "retired") -> str:
        return sdlc.register_github.retired_comment(ident, text, why, kind)


    def _history_issues() -> list[dict]:
        """The register's history on GitHub: an idea retired `declined` and a bug closed `wontfix`, a
        bug close retired with no reason and one taken in a change, a nit moved between two themes'
        issues, an entry filed before the window and edited inside it, triage's verdicts, and a
        stranger's retired mark and verdict."""
        entry = sdlc.register_github.entry_comment
        verdict = sdlc.register_github.verdict_comment
        nit5 = NIT.replace("2026-12-01-3", "2026-12-05-1")
        idea6 = IDEA.replace("2026-12-01-1", "2026-12-06-1")
        bug7 = BUG.replace("2026-12-01-2", "2026-12-06-2")
        bug8 = BUG.replace("2026-12-01-2", "2026-12-06-3")
        bug9 = BUG.replace("2026-12-01-2", "2026-12-06-4")
        day = "2026-12-{:02d}T10:00:00Z".format
        return [
            _issue(1, "Reopen drafts", ["sdlc:retired"], "", [
                _mark(1, 1, entry("2026-12-01-1", IDEA), day(1), day(1))]),
            _issue(2, "Name drafts", ["sdlc:retired"], "", [
                _mark(2, 2, _retired("2026-12-06-1", idea6, "→ retired: declined"), day(6), day(8))]),
            _issue(3, "Bugs", ["sdlc:retired"], "", [
                _mark(3, 3, _retired("2026-12-06-2", bug7, "→ retired: wontfix"), day(6), day(9)),
                _mark(3, 4, _retired("2026-12-06-3", bug8, "→ retired: retired"), day(6), day(9)),
                _mark(3, 5, _retired("2026-12-06-4", bug9, "→ taken in #12"), day(6), day(9)),
                _mark(3, 6, _retired("2026-12-01-2", BUG, "→ retired: wontfix"), day(6), day(9),
                      "NONE", "stranger")]),
            _issue(4, "Nits: docs", ["sdlc:nit"], "", [
                _mark(4, 7, _retired("2026-12-05-1", nit5, "→ moved to #5", "moved"), day(5), day(7))]),
            _issue(5, "Nits: style", ["sdlc:nit"], "", [
                _mark(5, 8, entry("2026-12-05-1", nit5.replace("Theme: docs", "Theme: style")),
                      day(7))]),
            _issue(6, "A report", [], "", [
                _mark(6, 9, verdict("resolved", "#3", ""), day(8)),
                _mark(6, 10, verdict("wontfix", "-", "No."), day(9)),
                _mark(6, 11, verdict("wontfix", "-", "No."), day(9), None, "NONE", "stranger")]),
            _issue(9, "Drafts", ["sdlc:idea"], "", [
                _mark(9, 12, entry("2026-12-01-1", IDEA), day(1), day(10))]),
        ]  # fmt: skip


    def test_history_counts_members_alone(tmp_path, gh) -> None:
        """590 R4: a stranger's retired mark and verdict count for nothing; a member's verdicts are
        read with their time, and no login reaches what is read."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _history_issues())
        seen = sdlc.register_github.history(root, "2026-12-04T00:00:00Z")
        assert [(r["id"], r["reason"]) for r in seen["retired"]] == [
            ("2026-12-06-1", "declined"), ("2026-12-06-2", "wontfix"),
        ]  # fmt: skip
        assert seen["verdicts"] == [
            {"verdict": "resolved", "at": "2026-12-08T10:00:00Z"},
            {"verdict": "wontfix", "at": "2026-12-09T10:00:00Z"},
        ]
        assert "pat" not in json.dumps(seen) and "stranger" not in json.dumps(seen)


    def test_a_moved_nit_is_filed_once(tmp_path, gh) -> None:
        """590 R4: a nit moved between two themes' issues is filed once, at its first comment's
        time, its text the newest mark's."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _history_issues())
        seen = sdlc.register_github.history(root, "2026-12-04T00:00:00Z")
        assert seen["filed"]["2026-12-05-1"] == {"kind": "nit", "at": "2026-12-05T10:00:00Z"}
        assert sorted(seen["filed"]) == [
            "2026-12-05-1", "2026-12-06-1", "2026-12-06-2", "2026-12-06-3", "2026-12-06-4",
        ]  # fmt: skip
        assert seen["entries"]["2026-12-05-1"]["fields"]["Theme"] == "style"


    def test_a_retired_idea_s_reason_is_read(tmp_path, gh) -> None:
        """590 R4: an idea retired on GitHub is read with its kind, its reason and the time of the edit
        that marked it, and a bug's with the date and severity a `Sdlc-Retired:` line would carry."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _history_issues())
        seen = sdlc.register_github.history(root, "2026-12-04T00:00:00Z")
        idea, bug = seen["retired"]
        assert idea == {"id": "2026-12-06-1", "kind": "idea", "reason": "declined",
                        "at": "2026-12-08T10:00:00Z", "reported": "2026-12-06",
                        "severity": "unset"}  # fmt: skip
        assert (bug["kind"], bug["reported"], bug["severity"]) == ("bug", "2026-12-06", "high")
        assert seen["texts"]["2026-12-06-2"].startswith("Saving a draft loses its title\n")


    def test_an_entry_edited_in_the_window_is_not_filed_in_it(tmp_path, gh) -> None:
        """590 R4: an entry filed before `since` and edited after it is read, but not as filed."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _history_issues())
        seen = sdlc.register_github.history(root, "2026-12-04T00:00:00Z")
        assert "2026-12-01-1" in seen["texts"] and "2026-12-01-1" not in seen["filed"]


    def test_a_bug_close_retired_is_no_retirement(tmp_path, gh) -> None:
        """590 R5: `→ retired: retired` and `→ taken in #N` are a shipped entry's marks, never a
        retirement a person made."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _history_issues())
        seen = sdlc.register_github.history(root, "2026-12-04T00:00:00Z")
        ids = {r["id"] for r in seen["retired"]}
        assert "2026-12-06-3" not in ids and "2026-12-06-4" not in ids
        assert {"2026-12-06-3", "2026-12-06-4"} <= set(seen["texts"])


    def test_history_raises_when_github_can_t_be_read(tmp_path, gh, monkeypatch) -> None:
        """590 R4, R18: an unreadable GitHub raises, naming why, never an empty history."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _history_issues())
        monkeypatch.setenv("FAKE_GH_FAIL", "comments")
        with pytest.raises(OSError, match="boom"):
            sdlc.register_github.history(root, None)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "history or moved_nit or retired_idea or edited_in or close_retired" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_register_github.py::test_a_bug_close_retired_is_no_retirement
    FAILED tests/test_register_github.py::test_history_raises_when_github_can_t_be_read
    6 failed, 36 deselected in 0.49s

### Call 45

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "history or moved_nit or retired_idea or edited_in or close_retired" 2>&1 | grep -E "^E   |passed|failed" | head
Exit: 0
Output:
    6 passed, 36 deselected in 1.02s

### Call 46

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_history_counts_members_alone 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert [('2026-12-06...', 'wontfix')] == [('2026-12-06...', 'wontfix')]
    E

### Call 47

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_moved_nit_is_filed_once 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert {'kind': 'nit...07T10:00:00Z'} == {'kind': 'nit...05T10:00:00Z'}
    E

### Call 48

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_an_entry_edited_in_the_window_is_not_filed_in_it 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert ('2026-12-01-1' in {'2026-12-01-1': 'Reopen drafts\nA person can reopen a draft they closed.', '2026-12-05-1': 'Name the drafts folder in...raft they closed.', '2026-12-06-2': 'Saving a draft loses its title\n
    1 failed in 0.27s

### Call 49

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_bug_close_retired_is_no_retirement 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert ('2026-12-06-3' not in {'2026-12-06-1', '2026-12-06-2', '2026-12-06-3'})
    1 failed in 0.25s

### Call 50

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "history or moved_nit or retired_idea or edited_in or close_retired" 2>&1 | tail -1
Exit: 0
Output:
    6 passed, 36 deselected in 1.03s

### Call 51

Command:
    grep -n "^def backend_problem" -A15 scripts/sdlc.py && grep -n '"register": {' -A4 scripts/sdlc.py | head
Exit: 0
Output:
    518-    """Why `cfg`'s `[register] backend` can't stand: a value that is none of REGISTER_BACKENDS, or
    519-    `issues` without the GitHub tracker, which holds the issues. None when it can."""
    520-    backend = cfg["register"]["backend"]
    521-    if backend not in REGISTER_BACKENDS:
    522-        return f"register.backend must be {' or '.join(REGISTER_BACKENDS)}, got {backend}"
    523-    if backend == "issues" and cfg["archive"]["target"] != "github":
    524-        return (
    525-            'register.backend is "issues", which needs archive.target = "github": no entries '
    526-            "are read, and every register write refuses, until one of the two is changed"
    527-        )
    528-    return None
    529-
    530-
    531-# A `[cases]` table naming one command of its two, which reads as none (313 R2).
    532-CASES_HALF = "cases.scope and cases.run go together: neither is read"
    446:    "register": {
    447-        "backend": "file",
    448-    },
    449-    # A host's own skills' cases (313), read only from the base branch's config, both or neither.
    450-    "cases": {

### Call 52

Command:
    cat >> tests/test_retro.py <<'EOF'


    def _config(root: Path, text: str, when: str, subject: str = "Configure") -> None:
        """`.sdlc/config.toml` set to `text` on the base branch, committed at `when`."""
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", subject, when=f"{when}T12:00:00")


    ON_ISSUES = '[archive]\ntarget = "github"\n[git]\npush = []\n[register]\nbackend = "issues"\n'
    ON_FILE = '[archive]\ntarget = "github"\n[git]\npush = []\n'


    def test_the_register_is_read_span_by_span(tmp_path: Path, gh) -> None:
        """590 R1: the window splits where the base branch's config moves the register: two spans and
        the date it switched; a window after the switch one issues span; none, one file span."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", closed="2026-10-02")
        out = _retro(root)["register"]
        assert out["spans"] == [{"backend": "file", "from": out["spans"][0]["from"],
                                 "to": "2026-10-24"}] and out["switched"] is None  # fmt: skip
        _config(root, ON_FILE, "2026-10-03")
        _config(root, ON_ISSUES, "2026-10-05", "Move the register to GitHub issues")
        _close(root, "002-draft-titles", created="2026-10-05", closed="2026-10-06")
        out = _retro(root)["register"]
        assert [(s["backend"], s["to"]) for s in out["spans"]] == [
            ("file", "2026-10-05"), ("issues", "2026-10-24"),
        ]  # fmt: skip
        assert out["spans"][1]["from"] == "2026-10-05" and out["switched"] == "2026-10-05"
        _record(root, "2026-10-08")
        _close(root, "003-keep-one-draft", created="2026-10-09", closed="2026-10-10")
        out = _retro(root)["register"]
        assert out["spans"] == [{"backend": "issues", "from": "2026-10-08", "to": "2026-10-24"}]
        assert out["switched"] is None


    def test_a_file_register_s_retro_calls_no_gh(tmp_path: Path, gh, monkeypatch) -> None:
        """590 R2: a file register, landing locally, asks GitHub nothing, though the tracker is set
        and a remote is on GitHub, and its report says nothing of where the register was read."""
        root = _repo(tmp_path)
        _config(root, ON_FILE, "2026-10-01")
        _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
        _filed(root, SEEDS)
        _close(root, "001-reopen-drafts", closed="2026-10-02", idea="2026-10-01-3")
        monkeypatch.setenv("FAKE_GH_FAIL", "all")
        cfg = sdlc.load_config(root)[0]
        out = sdlc.retro.retro(root, cfg, date(2026, 10, 24))
        report = sdlc.retro.retro_report(root, cfg, date(2026, 10, 24))
        assert gh()["calls"] == []
        assert out["register"]["unmeasured"] == {} and out["register"]["switched"] is None
        assert "GitHub" not in report and "register was read" not in report
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "span_by_span or calls_no_gh" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    E       KeyError: 'register'
    E       KeyError: 'register'
    2 failed, 433 deselected in 2.22s

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''def _register_at(home: Path, base: str | None, cache: dict[str, list[dict]]) -> list[dict]:'''
    new = '''# ---------------------------------------------------------------- the register's history (590)

    # Each reading of the register's history a command made, by what it asked: opened by the
    # outermost `_memoised` call and emptied when it ends, as `sdlc.git_memo()` is, so a retrospective
    # asks GitHub each thing once. None outside one: each call reads afresh.
    _HISTORY: dict | None = None


    def _once(key: tuple, read):
        """`read()`, once a command under `_memoised`, else each call."""
        if _HISTORY is None:
            return read()
        if key not in _HISTORY:
            _HISTORY[key] = read()
        return _HISTORY[key]


    def _when_of(at: str | None) -> datetime | None:
        """An ISO time as an aware instant (a naive one read as UTC), None when it won't parse."""
        try:
            when = datetime.fromisoformat(str(at))
        except (TypeError, ValueError):
            return None
        return when if when.tzinfo else when.replace(tzinfo=timezone.utc)


    def _backend_at(home: Path, ref: str | None) -> tuple[str, str | None]:
        """Where the register was at commit `ref`, as `sdlc._config_at()` reads the config there:
        `issues` or `file`, and why an `issues` there can't stand (`backend_problem()`), or None. A
        ref with no config, or one that won't parse, is the defaults', as `base_config()` reads one."""
        cfg = sdlc._config_at(home, ref) if ref else None
        cfg = cfg or {section: dict(keys) for section, keys in sdlc.CONFIG_KEYS.items()}
        if cfg["register"]["backend"] != "issues":
            return "file", None
        return "issues", sdlc.backend_problem(cfg)


    def _spans(home: Path, cfg: dict, since: dict | None) -> tuple[list[dict], str | None]:
        """The window cut where the register moved (R1): each first-parent commit that touched the
        config and put the register somewhere else starts a span. Each span's `backend` and `why`
        (`_backend_at()`), `from` (a date) and `start` (an instant, None for all of history), `end`
        (the next span's `start`, None for now) and `commits`, the full shas of the window's commits
        in it; a span holding none of them, before a switch that is the window's first commit, is
        left out. Then the date of the first commit in the window that put it on issues, or None.
        The window's own edge is the retrospective's `counted_at`, else its counted commit's time,
        as `hosts_figures()` reads it."""
        trunk = cfg["git"]["base"]
        if not trunk:
            return [], None
        start = sdlc.window_start(since)
        span = f"{start}..{trunk}" if start else trunk
        log = sdlc._git(home, "log", "--first-parent", "--reverse", "--format=%H%x00%cI%x00%cs", span)
        rows = [line.split("\\x00") for line in (log or "").splitlines() if line.count("\\x00") == 2]
        rel = f"{sdlc.HOST_DIR}/config.toml"
        touched = set((sdlc._git(home, "log", "--first-parent", "--format=%H", span, "--", rel)
                       or "").split())  # fmt: skip
        backend, why = _backend_at(home, start) if start else ("file", None)
        if since:
            edge = since.get("counted_at") or sdlc._git(home, "show", "-s", "--format=%cI", start)
            day = since["date"]
        else:
            edge, day = None, rows[0][2] if rows else None
        spans = [{"backend": backend, "why": why, "from": day, "start": edge, "end": None,
                  "commits": set()}]  # fmt: skip
        was, switched = backend, None
        for sha, at, day in rows:
            if sha in touched:
                backend, why = _backend_at(home, sha)
                if backend == "issues" and was != "issues" and switched is None:
                    switched = day
                was = backend
                if backend != spans[-1]["backend"] or why != spans[-1]["why"]:
                    if not spans[-1]["commits"]:
                        spans.pop()
                    else:
                        spans[-1]["end"] = at
                    spans.append({"backend": backend, "why": why, "from": day, "start": at,
                                  "end": None, "commits": set()})  # fmt: skip
            spans[-1]["commits"].add(sha)
        return spans, switched


    def _in_spans(at: str | None, spans: list[dict]) -> bool:
        """Whether the instant `at` falls in one of `spans`, from its `start` (all of history when
        None) up to its `end` (now when None). A time that won't parse is in none."""
        when = _when_of(at)
        if when is None:
            return False
        for s in spans:
            start, end = _when_of(s["start"]), _when_of(s["end"])
            if (s["start"] is None or (start is not None and when >= start)) and (
                s["end"] is None or (end is not None and when < end)
            ):
                return True
        return False


    def _github_since(at: str | None) -> str | None:
        """An instant as GitHub's `since` takes it, `YYYY-MM-DDTHH:MM:SSZ`, or None."""
        when = _when_of(at)
        return when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if when else None


    def _register_history(home: Path, cfg: dict, since: dict | None) -> dict:
        """Where the register was in the window and what happened to it there (590): the one place
        the retrospective asks, read once a command (`_once()`). `spans` and `switched` (`_spans()`);
        `issues`, the spans on issues; `marks`, `register_github.history()` read once from the first
        issues span's start, or None with `why` it couldn't be (a span whose config can't stand, or
        GitHub unreadable). A file register with no issues span reads nothing from GitHub."""

        def read() -> dict:
            spans, switched = _spans(home, cfg, since)
            issues = [s for s in spans if s["backend"] == "issues"]
            out = {"spans": spans, "switched": switched, "issues": issues, "marks": None, "why": None}
            if issues:
                bad = next((s["why"] for s in issues if s["why"]), None)
                if bad:
                    out["why"] = bad
                else:
                    try:
                        out["marks"] = sdlc.register_github.history(
                            home, _github_since(issues[0]["start"])
                        )
                    except OSError as e:
                        out["why"] = str(e)
            return out

        return _once(("history", str(home), sdlc.window_start(since)), read)


    def register_view(history: dict, today: date) -> dict:
        """The JSON's `register` block (R1): each span's `backend`, `from` and `to` (today for the
        last), `switched`, and `unmeasured`, each figure GitHub was needed for and couldn't give, by
        its reason (R18)."""
        spans = history["spans"]
        return {
            "spans": [
                {"backend": s["backend"], "from": s["from"],
                 "to": spans[k + 1]["from"] if k + 1 < len(spans) else today.isoformat()}
                for k, s in enumerate(spans)
            ],  # fmt: skip
            "switched": history["switched"],
            "unmeasured": {},
        }


    def _register_at(home: Path, base: str | None, cache: dict[str, list[dict]]) -> list[dict]:'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''from datetime import date, datetime, timedelta'''
    new = '''from datetime import date, datetime, timedelta, timezone'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    @functools.wraps(fn)
        def call(*args, **kwargs):
            with sdlc.git_memo():
                return fn(*args, **kwargs)

        return call'''
    new = '''    @functools.wraps(fn)
        def call(*args, **kwargs):
            global _HISTORY
            outer = _HISTORY is None
            if outer:
                _HISTORY = {}
            try:
                with sdlc.git_memo():
                    return fn(*args, **kwargs)
            finally:
                if outer:
                    _HISTORY = None

        return call'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''        "hosts": hosts_figures(home, since),
            "harness": harness,'''
    new = '''        "hosts": hosts_figures(home, since),
            "harness": harness,
            "register": register_view(_register_history(home, cfg, since), today),'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''        "hosts": f["hosts"],
            "harness": f["harness"],
            **f["value"],'''
    new = '''        "hosts": f["hosts"],
            "harness": f["harness"],
            "register": f["register"],
            **f["value"],'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    grep -n "_memoised(fn)" -A3 scripts/retro.py | head; uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "span_by_span or calls_no_gh" 2>&1 | grep -E "^E   |passed|failed" | head -6
Exit: 0
Output:
    4150:def _memoised(fn):
    4151-    """`fn` run under `sdlc.git_memo()` (429 R11), so one call reads each record once: worn by
    4152-    `retro()`, `retro_report()`, `retro_insights()` and `tune()` alone. `sdlc.git_memo` is read as
    4153-    the call starts, so a test's stand-in reaches it."""
    2 passed, 433 deselected in 85.00s (0:01:24)

### Call 54

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "span_by_span or calls_no_gh" --durations=3 2>&1 | tail -6
Exit: 0
Output:
    ..                                                                       [100%]
    ============================= slowest 3 durations ==============================
    3.27s call     tests/test_retro.py::test_the_register_is_read_span_by_span
    0.93s call     tests/test_retro.py::test_a_file_register_s_retro_calls_no_gh
    0.01s setup    tests/test_retro.py::test_the_register_is_read_span_by_span
    2 passed, 433 deselected in 4.32s

### Call 55

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_the_register_is_read_span_by_span 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert [('file', '2026-10-24')] == [('file', '20...'2026-10-24')]
    E

### Call 56

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_a_file_register_s_retro_calls_no_gh 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E                   IndexError: list index out of range
    1 failed in 3.38s

### Call 57

Command:
    sed -n 578,592p scripts/retro.py
Exit: 0
Output:
            if True:
                bad = next((s["why"] for s in issues if s["why"]), None)
                if bad:
                    out["why"] = bad
                else:
                    try:
                        out["marks"] = sdlc.register_github.history(
                            home, _github_since(issues[0]["start"])
                        )
                    except OSError as e:
                        out["why"] = str(e)
            return out

        return _once(("history", str(home), sdlc.window_start(since)), read)

### Call 58

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_a_file_register_s_retro_calls_no_gh 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert [['api', '--p...er_page=100']] == []
    E

### Call 59

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "span_by_span or calls_no_gh" 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 433 deselected in 2.75s

### Call 60

Command:
    sed -n 1,112p tests/test_bugs.py && grep -n "^def test_" tests/test_bugs.py | tail -3
Exit: 0
Output:
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"Ship {name}")
        _git(root, "rm", "-rq", f".sdlc/work/{name}")
        _git(root, "commit", "-q", "-m", f"Close {name}")


    def _process(root: Path, bullet: str) -> None:
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "SDLC.md").write_text(
            f"# Process\n\n#### Nits\n\n- **severity:** `nope`\n\n#### Bugs here\n\n{bullet}\n",
            encoding="utf-8",
        )


    # Severity.


    1625:def test_take_notes_refuses_and_is_never_preapproved(tmp_path: Path, capsys) -> None:
    1661:def test_a_drop_puts_the_notes_back(tmp_path: Path, capsys, monkeypatch) -> None:
    1703:def test_a_drop_with_no_notes_says_none(tmp_path: Path, capsys) -> None:

### Call 61

Command:
    grep -n "Sdlc-Triaged: " scripts/sdlc.py tests/*.py | head -3; sed -n 2330,2360p scripts/metrics.py; head -20 tests/register_forms.py
Exit: 0
Output:
        return out if found else None
    """553 R6: one register edit recorded in both forms `inbox-commit` takes, so a refusal is checked
    in each. A test writes the register as it should become and asks for a form: `hand` records the
    edit as it stands, and `from` puts the register back and gives the same edit as a file."""

    from __future__ import annotations

    import json
    import subprocess
    from pathlib import Path

    import pytest

    INBOX = ".sdlc/work/inbox.md"
    both_forms = pytest.mark.parametrize("form", ["hand", "from"])


    def _git(root: Path, *args: str) -> str:
        done = subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True)
        return done.stdout.decode("utf-8")

### Call 62

Command:
    cat >> tests/test_bugs.py <<'EOF'


    # ---------------------------------------------------------------- bugs on the issue register (590)


    def _github_bugs(tmp_path: Path, day: str = "2026-11-02") -> None:
        """The fake GitHub: a bug retired `wontfix` and an idea retired `declined` on `day`, and
        triage's verdicts `resolved` and `wontfix` the day after, all by a member."""
        import issue_history as h

        rg = sdlc.register_github
        bug = _bug(f"{day}-1", "Drafts vanish")
        idea = f"## [{day}-2] [idea] Name drafts\n\nWhy.\n"
        after = f"{day[:-2]}{int(day[-2:]) + 1:02d}"
        h.seed(tmp_path, [
            h.issue(1, "Drafts vanish", ["sdlc:retired"], [h.mark(
                1, 1, rg.retired_comment(f"{day}-1", bug, "→ retired: wontfix"), h.at(day),
                h.at(day, 11))]),
            h.issue(2, "Name drafts", ["sdlc:retired"], [h.mark(
                2, 2, rg.retired_comment(f"{day}-2", idea, "→ retired: declined"), h.at(day),
                h.at(day, 11))]),
            h.issue(3, "A report", ["triaged"], [
                h.mark(3, 3, rg.verdict_comment("resolved", "#1", ""), h.at(after)),
                h.mark(3, 4, rg.verdict_comment("wontfix", "-", "No."), h.at(after, 11))]),
        ])  # fmt: skip


    def test_bugs_on_issues_come_from_the_issues(tmp_path: Path, gh) -> None:
        """590 R6: on issues, where no commit ever held the register, the bugs retired by reason, the
        verdicts and the reported bugs are read from the issues' marks."""
        import issue_history as h

        root = h.repo(tmp_path)
        _github_bugs(tmp_path)
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 24))
        assert _git(root, "log", "--format=%H", "--", ".sdlc/work/inbox.md") == ""
        bugs = out["bugs"]
        assert bugs["retired"] == {"wontfix": 1}
        assert bugs["triaged"] == {"resolved": 1, "wontfix": 1}
        assert bugs["reported"] == {"high": 1}


    def test_a_switched_window_sums_both_spans(tmp_path: Path, gh) -> None:
        """590 R6: a window that moved the register adds git's trailers before the move to GitHub's
        marks after it; a mark made before the move counts for nothing."""
        import issue_history as h

        root = h.repo(tmp_path, h.ON_FILE, "2026-10-20")
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".sdlc" / "work" / "inbox.md").write_text(
            "# Inbox\n\n" + _bug("2026-10-20-1", "Titles vanish"), encoding="utf-8"
        )
        h.git(root, "add", "-A")
        h.git(root, "commit", "-q", "-m", "File 2026-10-20-1", when="2026-10-20")
        _inbox(root)
        h.git(root, "add", "-A")
        trailers = ("Sdlc-Retired: 2026-10-20-1 severity=high reported=2026-10-20 reason=duplicate\n"
                    "Sdlc-Triaged: #9 verdict=resolved ref=-")  # fmt: skip
        h.git(root, "commit", "-q", "-m", "Retire 2026-10-20-1; Triage #9", "-m", trailers,
              when="2026-10-21")  # fmt: skip
        _github_bugs(tmp_path, "2026-10-22")
        h.configure(root, h.ON_ISSUES, "2026-10-25", "Move the register to GitHub issues")
        state = json.loads((tmp_path / "gh.json").read_text(encoding="utf-8"))
        later = [h.mark(3, 5, sdlc.register_github.verdict_comment("wontfix", "-", "No."),
                        h.at("2026-10-26"))]  # fmt: skip
        state["issues"].append(h.issue(4, "Another report", ["triaged"], later))
        (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 24))
        bugs = out["bugs"]
        assert bugs["retired"] == {"duplicate": 1}, "GitHub's retirements came before the move"
        assert bugs["triaged"] == {"resolved": 1, "wontfix": 1}
        assert bugs["reported"] == {"high": 1}
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py -k "come_from_the_issues or sums_both_spans" 2>&1 | grep -E "^E   |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: assert {} == {'wontfix': 1}
    E
    E         Right contains 1 more item:
    E         {'wontfix': 1}
    E         Use -v to get more diff
    E       AssertionError: assert {'resolved': 1} == {'resolved': 1, 'wontfix': 1}

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''        # Issues triage closed without a change: already resolved, or nothing will be done.
            for f in (trailers.get("triaged") or {}).values():
                triaged[str(f.get("verdict") or "unset")] += 1
    '''
    new = '''        # Issues triage closed without a change: already resolved, or nothing will be done.
            for f in (trailers.get("triaged") or {}).values():
                triaged[str(f.get("verdict") or "unset")] += 1
        # On issues no commit records either (590 R6): the issues spans' marks do, and while GitHub
        # can't be read, every figure that needed it is null, never what git alone gave.
        reading = _register_history(home, cfg, since)
        unread = bool(reading["issues"]) and reading["marks"] is None
        for r in (reading["marks"] or {}).get("retired") or []:
            if r["kind"] == "bug" and _in_spans(r["at"], reading["issues"]):
                retired.append({**{k: r[k] for k in ("id", "reason", "reported", "severity")},
                                "date": r["at"][:10]})  # fmt: skip
        for v in (reading["marks"] or {}).get("verdicts") or []:
            if _in_spans(v["at"], reading["issues"]):
                triaged[v["verdict"]] += 1
    '''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    return {
            "reported": by_severity(list(reported.values())),
            "fixed": by_severity(fixed),
            "retired": dict(Counter(r.get("reason") or "unset" for r in retired)),
            "triaged": dict(triaged),'''
    new = '''    return {
            "reported": None if unread else by_severity(list(reported.values())),
            "fixed": by_severity(fixed),
            "retired": None if unread else dict(Counter(r.get("reason") or "unset" for r in retired)),
            "triaged": None if unread else dict(triaged),'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py -k "come_from_the_issues or sums_both_spans" 2>&1 | grep -E "^E   |passed|failed" | head -6
Exit: 0
Output:
    2 passed, 115 deselected in 1.93s

### Call 64

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_a_switched_window_sums_both_spans 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    1 passed in 1.60s

### Call 65

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_bugs_on_issues_come_from_the_issues 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert {} == {'wontfix': 1}
    E

### Call 66

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_a_switched_window_sums_both_spans 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    1 passed in 1.43s

### Call 67

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_a_switched_window_sums_both_spans 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert {'resolved': ... 'wontfix': 1} == {'resolved': 1, 'wontfix': 1}
    E

### Call 68

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py -k "come_from_the_issues or sums_both_spans" 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 115 deselected in 1.78s

### Call 69

Command:
    cat >> tests/test_retro.py <<'EOF'


    IDEA_A = "## [2026-10-20-1] [idea] Reopen drafts\n\nWhy.\n"
    NIT_A = "## [2026-10-20-2] [nit] Name the folder\n\nTheme: docs\nCost: S\nValue: low\n\nWhy.\n"


    def _switched(tmp_path: Path, issues: list[dict] | None = None) -> Path:
        """A register filed and retired from in git until 2026-10-25, then moved to GitHub issues:
        an idea and a nit filed on 10-20, the nit retired `stale` on 10-21; on GitHub (`issues`, else
        an idea filed on 10-26, an idea retired `declined` and a bug retired `wontfix` on 10-27)."""
        import issue_history as h

        rg = sdlc.register_github
        root = h.repo(tmp_path, h.ON_FILE, "2026-10-20")
        register = root / ".sdlc" / "work" / "inbox.md"
        register.parent.mkdir(parents=True)
        register.write_text(f"# Inbox\n\n{IDEA_A}\n{NIT_A}", encoding="utf-8")
        h.git(root, "add", "-A")
        h.git(root, "commit", "-q", "-m", "File 2026-10-20-1, 2026-10-20-2", when="2026-10-20")
        register.write_text(f"# Inbox\n\n{IDEA_A}", encoding="utf-8")
        h.git(root, "add", "-A")
        h.git(root, "commit", "-q", "-m", "Retire 2026-10-20-2", "-m", "Reason 2026-10-20-2: stale",
              when="2026-10-21")  # fmt: skip
        h.configure(root, h.ON_ISSUES, "2026-10-25", "Move the register to GitHub issues")
        filed = "## [2026-10-26-1] [idea] Share drafts\n\nWhy.\n"
        dropped = "## [2026-10-26-2] [idea] Print drafts\n\nWhy.\n"
        bug = "## [2026-10-26-3] [bug] Drafts vanish\n\nWhy.\n\nSeverity: high\n"
        h.seed(tmp_path, issues if issues is not None else [
            h.issue(1, "Share drafts", ["sdlc:idea"], [
                h.mark(1, 1, rg.entry_comment("2026-10-26-1", filed), h.at("2026-10-26"))]),
            h.issue(2, "Print drafts", ["sdlc:retired"], [h.mark(
                2, 2, rg.retired_comment("2026-10-26-2", dropped, "→ retired: declined"),
                h.at("2026-10-26"), h.at("2026-10-27"))]),
            h.issue(3, "Drafts vanish", ["sdlc:retired"], [h.mark(
                3, 3, rg.retired_comment("2026-10-26-3", bug, "→ retired: wontfix"),
                h.at("2026-10-26"), h.at("2026-10-27"))]),
        ])  # fmt: skip
        return root


    def test_register_figures_sum_both_spans(tmp_path: Path, gh) -> None:
        """590 R7: what the register filed by kind and retired by kind and reason, git's before the
        move and GitHub's after it, summed."""
        root = _switched(tmp_path)
        out = _retro(root)["register"]
        assert out["filed"] == {"idea": 3, "nit": 1, "bug": 1}
        assert out["retired"] == {
            "nit": {"stale": 1}, "idea": {"declined": 1}, "bug": {"wontfix": 1},
        }  # fmt: skip
        assert out["unmeasured"] == {} and out["switched"] == "2026-10-25"
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_register_figures_sum_both_spans 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       KeyError: 'filed'
    1 failed in 1.69s

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''        spans[-1]["commits"].add(sha)
        return spans, switched'''
    new = '''        spans[-1].setdefault("first", sha)
            spans[-1]["commits"].add(sha)
        return spans, switched'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''def register_view(history: dict, today: date) -> dict:
        """The JSON's `register` block (R1): each span's `backend`, `from` and `to` (today for the
        last), `switched`, and `unmeasured`, each figure GitHub was needed for and couldn't give, by
        its reason (R18)."""
        spans = history["spans"]
        return {
            "spans": [
                {"backend": s["backend"], "from": s["from"],
                 "to": spans[k + 1]["from"] if k + 1 < len(spans) else today.isoformat()}
                for k, s in enumerate(spans)
            ],  # fmt: skip
            "switched": history["switched"],
            "unmeasured": {},
        }
    '''
    new = '''# The figures that need GitHub wherever a span is on issues, null with their reason while it
    # can't be read (R18): a part read as the whole is the zero this exists to stop.
    REGISTER_FIGURES = (
        "bugs.retired", "bugs.triaged", "bugs.reported", "register.filed", "register.retired",
    )  # fmt: skip
    RETIRE_PART_RE = re.compile(r"^Retire (.+)$")
    REASON_LINE_RE = re.compile(r"^Reason (\\S+): (\\S+)\\s*$", re.M)


    def _file_register(home: Path, cfg: dict, spans: list[dict]) -> tuple[Counter, dict]:
        """What the file spans of the window filed, by kind, and retired, by kind then reason (R7),
        from git alone: an id is filed when a first-parent commit in a file span adds its heading
        to the register and the commit before its span's first didn't hold it (one `git log -p`);
        one is retired when a commit's subject says `Retire` it, its reason from `Sdlc-Retired:` for
        a bug, else from a `Reason <id>:` line, its kind from the register just before."""
        filed: Counter = Counter()
        retired: dict[str, Counter] = {}
        trunk = cfg["git"]["base"]
        files = [s for s in spans if s["backend"] == "file" and s.get("first")]
        if not trunk or not files:
            return filed, retired
        rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
        start = sdlc.window_start_of(spans) if hasattr(sdlc, "window_start_of") else None
        span = f"{files[0]['first']}^..{trunk}" if sdlc._git(
            home, "rev-parse", "--verify", "-q", f"{files[0]['first']}^"
        ) else trunk  # fmt: skip
        del start
        known: dict[str, set[str]] = {}

        def held(s: dict) -> set[str]:
            if s["first"] not in known:
                before = sdlc._git(home, "show", f"{s['first']}^:{rel}") or ""
                known[s["first"]] = {e["id"] for e in sdlc.parse_entries(before)}
            return known[s["first"]]

        def span_of(sha: str) -> dict | None:
            return next((s for s in files if sha in s["commits"]), None)

        log = sdlc._git(home, "log", "--first-parent", "-m", "-p", "-U0", "--reverse",
                        "--format=%x1e%H", span, "--", rel) or ""  # fmt: skip
        seen: set[str] = set()
        for block in log.split("\\x1e"):
            sha, _, diff = block.partition("\\n")
            s = span_of(sha.strip())
            if s is None:
                continue
            for line in diff.splitlines():
                if not line.startswith("+## ["):
                    continue
                for e in sdlc.parse_entries(line[1:]):
                    if e["id"] not in seen and e["id"] not in held(s):
                        seen.add(e["id"])
                        filed[sdlc.entry_kind(e)] += 1
        log = sdlc._git(home, "log", "--first-parent", "--format=%x1e%H%x00%s%x00%B", span) or ""
        for block in log.split("\\x1e"):
            sha, _, rest = block.strip("\\n").partition("\\x00")
            subject, _, body = rest.partition("\\x00")
            ids = [
                i.strip() for part in subject.split("; ") if (m := RETIRE_PART_RE.match(part))
                for i in m.group(1).split(",") if i.strip()
            ]  # fmt: skip
            if not ids or span_of(sha) is None:
                continue
            bugs = (sdlc.metrics.parse_trailers(body) or {}).get("retired") or {}
            reasons = dict(REASON_LINE_RE.findall(body))
            before = {e["id"]: e for e in sdlc.parse_entries(sdlc._git(home, "show", f"{sha}^:{rel}")
                                                              or "")}  # fmt: skip
            for i in ids:
                if i in bugs:
                    kind, reason = "bug", str(bugs[i].get("reason") or "unset")
                else:
                    kind = sdlc.entry_kind(before[i]) if i in before else "unknown"
                    reason = reasons.get(i, "unset")
                retired.setdefault(kind, Counter())[reason] += 1
        return filed, retired


    def register_view(home: Path, cfg: dict, since: dict | None, today: date) -> dict:
        """The JSON's `register` block: each span's `backend`, `from` and `to` (today for the last)
        and `switched` (R1); what the window `filed`, by kind, and `retired`, by kind then reason,
        git's for the file spans and GitHub's marks for the issues spans (R7); and `unmeasured`, each
        figure GitHub was needed for and couldn't give, by its reason, those figures null (R18)."""
        reading = _register_history(home, cfg, since)
        spans, why = reading["spans"], reading["why"]
        unread = bool(reading["issues"]) and reading["marks"] is None
        filed: Counter = Counter()
        retired: dict[str, Counter] = {}
        if not unread:
            filed, retired = _file_register(home, cfg, spans)
            marks = reading["marks"] or {"filed": {}, "retired": []}
            for f in marks["filed"].values():
                if _in_spans(f["at"], reading["issues"]):
                    filed[f["kind"]] += 1
            for r in marks["retired"]:
                if _in_spans(r["at"], reading["issues"]):
                    retired.setdefault(r["kind"], Counter())[r["reason"]] += 1
        return {
            "spans": [
                {"backend": s["backend"], "from": s["from"],
                 "to": spans[k + 1]["from"] if k + 1 < len(spans) else today.isoformat()}
                for k, s in enumerate(spans)
            ],  # fmt: skip
            "switched": reading["switched"],
            "filed": None if unread else dict(filed),
            "retired": None if unread else {k: dict(v) for k, v in retired.items()},
            "unmeasured": dict.fromkeys(REGISTER_FIGURES, why) if unread else {},
        }
    '''
    assert old in s; s = s.replace(old, new, 1)
    old = '''        "register": register_view(_register_history(home, cfg, since), today),'''
    new = '''        "register": register_view(home, cfg, since, today),'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_register_figures_sum_both_spans 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    1 passed in 1.34s

### Call 71

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_register_figures_sum_both_spans tests/test_retro.py::test_the_register_is_read_span_by_span 2>&1 | tail -1
Exit: 0
Output:
    2 passed in 2.28s

### Call 72

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_register_figures_sum_both_spans 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert {'idea': 1, 'nit': 1} == {'idea': 3, '...: 1, 'bug': 1}
    E

### Call 73

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_register_figures_sum_both_spans 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert {'nit': {'uns...'wontfix': 1}} == {'nit': {'sta...'wontfix': 1}}
    E

### Call 74

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_register_figures_sum_both_spans 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 1.38s

### Call 75

Command:
    sed -n "$(grep -n '^def _names' scripts/retro.py | cut -d: -f1),+24p" scripts/retro.py; grep -n "names\"\] is True\|\"names\": True\|names.*True" tests/test_bugs.py tests/test_retro.py | head -5
Exit: 0
Output:
        if bug_id and re.search(rf"(?<![\w-]){re.escape(bug_id)}(?![\w-])", held):
            return True
        if bug_text is None:
            return None
        text = _fold(bug_text)
        number, _, slug = change.partition("-")
        cites_change = bool(
            re.search(rf"(?<![\w.-]){re.escape(number)}(?!\d)", text)
            or (slug and re.search(rf"(?<![\w-]){re.escape(slug.lower())}(?![\w-])", text))
        )
        own = str(finding.get("id") or "")
        if own and cites_change and re.search(rf"(?<!\w){re.escape(own.lower())}(?!\d)", text):
            return True
        kind = _fold(str(finding.get("class") or ""))
        return bool(kind) and kind in text


    def _bug_texts_at(home: Path, sha: str) -> dict[str, str]:
    tests/test_bugs.py:1027:@pytest.mark.parametrize(("filed", "names"), [(False, None), (True, True)])
    tests/test_retro.py:8458:    for name, day in zip(names, days, strict=True):

### Call 76

Command:
    sed -n 985,1065p tests/test_bugs.py
Exit: 0
Output:
        fixes = (
            "Sdlc-Fixes: 2026-10-10-1 severity=high reported=2026-10-10 introduced_by=001-start "
            "paths=src/drafts.py"
        )
        _git(root, "commit", "-q", "-m", "Close 002-fix-drafts", "-m", fixes)
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
        (escape,) = out["escapes"]
        assert {f["id"]: f["names"] for f in escape["review"]["findings"]} == {
            "F1": names, "F2": None if names is None else False,
        }  # fmt: skip


    def _windows(root: Path, before: int, now: int, prev_bugs: int, now_bugs: int) -> None:
        """Changes and bugs in two windows: before the first retrospective, then between it and the
        second (the previous window), then after (this one). Bugs are tied to 001-start."""
        _close(root, "001-start", "src/a.py")
        _git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-10-01")
        for i in range(before):
            _close(root, f"{i + 2:03d}-before", f"src/b{i}.py")
        _git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-10-10")

### Call 77

Command:
    grep -n "^def _reviewed\|^FINDINGS\|^TRAILER\|^F1 " -A14 tests/test_bugs.py | head -60
Exit: 0
Output:
    929-    tmp_path: Path, findings: str | None, trailer: str | None, state: str
    930-) -> None:
    931-    root = _repo(tmp_path)
    932-    _reviewed(root, "001-start", "src/drafts.py", findings, trailer)
    933-    _inbox(root, _bug("2026-10-10-1", "Two drafts", extra="Paths: src/drafts.py\n"
    934-                      "Introduced by: 001-start\n"))  # fmt: skip
    935-    _git(root, "add", "-A")
    --
    968:F1 = {
    969-    "id": "F1", "title": "A draft saved twice keeps two",
    970-    "class": "a write with no check for the row it replaces", "evidence": "src/drafts.py:3",
    971-    "reason": None,
    972-}  # fmt: skip
    973-
    974-
    975-@pytest.mark.parametrize(
    976-    ("finding", "text", "names"),
    977-    [
    978-        (F1, "Saved twice. F1 of 001 flagged it.", True),
    979-        (F1, "Saved twice; the start change's F1 saw it.", True),

### Call 78

Command:
    cat >> tests/test_bugs.py <<'EOF'


    def test_an_escaped_bug_s_text_on_issues_names_its_finding(tmp_path: Path, gh) -> None:
        """590 R8: a bug fixed by a change that closed on issues has its text from GitHub's marks,
        the comment close retired, never a register file no commit holds: the finding it cites is
        named, never null."""
        import issue_history as h

        root = h.repo(tmp_path)
        bug = _bug("2026-11-10-1", "Two drafts", extra="F1 of 001 flagged it.\n")
        h.seed(tmp_path, [h.issue(12, "Two drafts", ["sdlc:retired"], [h.mark(
            12, 1, sdlc.register_github.retired_comment("2026-11-10-1", bug, "→ taken in #13"),
            h.at("2026-11-10"), h.at("2026-11-12"))])])  # fmt: skip
        _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
        folder = root / ".sdlc" / "work" / "002-fix-drafts"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(INTENT.format(id="002", slug="fix-drafts"), encoding="utf-8")
        (root / "src" / "drafts.py").write_text("fixed\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Fix drafts")
        _git(root, "rm", "-rq", ".sdlc/work/002-fix-drafts")
        fixes = (
            "Sdlc-Fixes: 2026-11-10-1 severity=high reported=2026-11-10 introduced_by=001-start "
            "paths=src/drafts.py"
        )
        _git(root, "commit", "-q", "-m", "Close 002-fix-drafts", "-m", fixes)
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 25))["bugs"]
        (escape,) = out["escapes"]
        assert {f["id"]: f["names"] for f in escape["review"]["findings"]} == {
            "F1": True, "F2": False,
        }  # fmt: skip
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_an_escaped_bug_s_text_on_issues_names_its_finding 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert {'F1': None, 'F2': None} == {'F1': True, 'F2': False}
    E
    E         Differing items:

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''    # Each escaped bug's own text, for `_names()`: an open one's from the register now, a fixed
        # one's from the register as its fixing change's own commit held it (R8), each read once.
        registers: dict[str, dict[str, str]] = {}
        texts: dict[str, list[tuple[str | None, str | None]]] = {}

        def text_of(source: dict) -> str | None:
            if "text" in source:
                return source["text"]
            at = source.get("at")
            if not at:
                return None
            if at not in registers:
                registers[at] = _bug_texts_at(home, at)
            return registers[at].get(source.get("id") or "")'''
    new = '''    # Each escaped bug's own text, for `_names()`: an open one's from the register now, a fixed
        # one's from the register as its fixing change's own commit held it (R8), each read once; on
        # issues, from GitHub's marks, none while GitHub can't be read (590 R8).
        registers: dict[str, dict[str, str]] = {}
        texts: dict[str, list[tuple[str | None, str | None]]] = {}

        def text_of(source: dict) -> str | None:
            if "text" in source:
                return source["text"]
            at = source.get("at")
            if not at:
                return None
            if at not in registers:
                on_issues = _backend_at(home, at)[0] == "issues"
                marked = ((reading["marks"] or {}).get("texts") or {}) if on_issues else None
                registers[at] = marked if marked is not None else _bug_texts_at(home, at)
            return registers[at].get(source.get("id") or "")'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_an_escaped_bug_s_text_on_issues_names_its_finding 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Output:
    1 passed in 1.66s

### Call 80

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_an_escaped_bug_s_text_on_issues_names_its_finding 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert {'F1': None, 'F2': None} == {'F1': True, 'F2': False}
    E

### Call 81

Command:
    grep -n "_register_at(\|_none_themes(\|_work_mix(" scripts/retro.py && sed -n "$(grep -n '^def value_band' scripts/retro.py | cut -d: -f1),+20p" scripts/retro.py
Exit: 0
Output:
        home: Path,
        cfg: dict,
        since: dict | None,
        changes: list[dict],
        bases: dict[str, str | None],
        paths: dict[str, list[str]],
    ) -> dict:
        """The Value band's figures, the one function `retro()` and `retro_report()` both call: work
        mix (setting each change's `work`), time to users and follow-through."""
        return {
            "work_mix": _work_mix(home, cfg, changes, bases, paths),
            "time_to_users": _time_to_users(home, cfg, since, changes),
            "follow_through": _follow_through(home, cfg, since, changes),
        }


    # The totals a retrospective compares, as medians per tier and way of running.
    COMPARED = (
        "elapsed", "agent", "response", "away", "blocked", "stops", "required", "prompts",
        "ship_runs", "reenter", "in", "cache_read", "out",

### Call 82

Command:
    cat >> tests/test_retro.py <<'EOF'


    def test_a_bug_seed_on_issues_classes_its_change_fix(tmp_path: Path, gh) -> None:
        """590 R9: a change based on issues whose `idea:` names a bug its close retired is classed
        `fix` by `bug seed`: the register at its base is the register now and GitHub's marks."""
        import issue_history as h

        root = h.repo(tmp_path)
        bug = "## [2026-11-10-1] [bug] Drafts vanish\n\nWhy.\n\nSeverity: high\n"
        h.seed(tmp_path, [h.issue(5, "Drafts vanish", ["sdlc:retired"], [h.mark(
            5, 1, sdlc.register_github.retired_comment("2026-11-10-1", bug, "→ retired: retired"),
            h.at("2026-11-10"), h.at("2026-11-12"))])])  # fmt: skip
        _close(root, "001-keep-drafts", idea="2026-11-10-1", based=True, created="2026-11-11",
               closed="2026-11-12")  # fmt: skip
        (change,) = _retro(root)["changes"]
        assert change["work"]["class"] == "fix" and change["work"]["by"] == "bug seed"
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_a_bug_seed_on_issues_classes_its_change_fix 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert ('debt' == 'fix'
    E
    E         - fix

### Call 83

Command:
    grep -n "_product(home, cfg, doc" scripts/retro.py && sed -n "$(grep -n '^def _product' scripts/retro.py | cut -d: -f1),+12p" scripts/retro.py
Exit: 0
Output:
    5518:        None if doc is None else _product(home, cfg, doc, changes, a["open"], direction, bases)
    def _product(
        home: Path,
        cfg: dict,
        doc: dict,
        changes: list[dict],
        open_recs: list[dict],
        direction: dict,
        bases: dict[str, str | None],
    ) -> dict:
        """What the product pass counts: for each open outcome, the changes closed since the last
        retrospective that serve it and the open ones that do; the closed changes that name no outcome
        (`unlinked`, no `serves:` line, kept apart from a deliberate `none`) or say `none`, and those
        by their seeds' themes; the open outcomes nothing serves; the open changes still naming one a

### Call 84

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''    direction: dict,
        bases: dict[str, str | None],
    ) -> dict:
        """What the product pass counts:''', '''    direction: dict,
        bases: dict[str, str | None],
        marked: dict[str, dict] | None = None,
    ) -> dict:
        """What the product pass counts:''')
    rep('''        "none_themes": _none_themes(home, changes, bases),''',
        '''        "none_themes": _none_themes(home, changes, bases, marked),''')
    rep('''def _register_at(home: Path, base: str | None, cache: dict[str, list[dict]]) -> list[dict]:
        """The register's entries as `base` held them, read once a base into `cache`; [] with no
        base."""
        if not base:
            return []
        if base not in cache:
            rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
            cache[base] = sdlc.parse_entries(sdlc._git(home, "show", f"{base}:{rel}") or "")
        return cache[base]


    def _none_themes(home: Path, changes: list[dict], bases: dict[str, str | None]) -> list[dict]:''',
    '''def _marked(home: Path, cfg: dict, since: dict | None) -> dict[str, dict]:
        """Each entry GitHub's marks hold in the window, by id (`_register_history()`), {} with none:
        what `_register_at()` adds on issues."""
        return (_register_history(home, cfg, since)["marks"] or {}).get("entries") or {}


    def _register_at(
        home: Path, base: str | None, cache: dict[str, list[dict]], marked: dict | None = None
    ) -> list[dict]:
        """The register's entries as `base` held them, read once a base into `cache`; [] with no
        base. A base on issues (`_backend_at()`) has no register in git: the register now, and each
        entry `marked` (`_marked()`) holds that it doesn't (590 R9)."""
        if not base:
            return []
        if base not in cache:
            if _backend_at(home, base)[0] == "issues":
                now = sdlc.inbox_entries(home)
                have = {e["id"] for e in now}
                cache[base] = [*now, *(e for i, e in (marked or {}).items() if i not in have)]
            else:
                rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
                cache[base] = sdlc.parse_entries(sdlc._git(home, "show", f"{base}:{rel}") or "")
        return cache[base]


    def _none_themes(
        home: Path, changes: list[dict], bases: dict[str, str | None], marked: dict | None = None
    ) -> list[dict]:''')
    rep('''        entries = _register_at(home, bases.get(rec["name"]), registers)
            themes: list[str] = []''', '''        entries = _register_at(home, bases.get(rec["name"]), registers, marked)
            themes: list[str] = []''')
    rep('''    bases: dict[str, str | None],
        paths: dict[str, list[str]],
    ) -> dict:
        """Each change's `work`, set on its record,''', '''    bases: dict[str, str | None],
        paths: dict[str, list[str]],
        marked: dict | None = None,
    ) -> dict:
        """Each change's `work`, set on its record,''')
    rep('''        entries = _register_at(home, bases.get(rec["name"]), registers) if refs else []''',
        '''        entries = _register_at(home, bases.get(rec["name"]), registers, marked) if refs else []''')
    rep('''        "work_mix": _work_mix(home, cfg, changes, bases, paths),''',
        '''        "work_mix": _work_mix(home, cfg, changes, bases, paths, _marked(home, cfg, since)),''')
    rep('''        None if doc is None else _product(home, cfg, doc, changes, a["open"], direction, bases)''',
        '''        None
            if doc is None
            else _product(
                home, cfg, doc, changes, a["open"], direction, bases, _marked(home, cfg, since)
            )''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_a_bug_seed_on_issues_classes_its_change_fix 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Output:
    1 passed in 1.38s

### Call 85

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_a_bug_seed_on_issues_classes_its_change_fix 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert ('debt' == 'fix'
    E

### Call 86

Command:
    uv run --group dev pytest -q -p no:randomly -x tests/test_retro.py tests/test_bugs.py > /tmp/590-retro-bugs.log 2>&1; tail -15 /tmp/590-retro-bugs.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bklpdzm94. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-590-retro-reads-the-issue-register/175b4bab-357c-4895-be20-cb1caef54921/tasks/bk

### Call 87

Command:
    sed -n 991,1032p tests/test_retro.py; grep -ln "Sdlc-Counted" tests/*.py; grep -n "def _record_pr\b\|^def _record_pr(" scripts/closing.py
Exit: 0
Output:
        root = _ranked(tmp_path)
        edits = f"Set 2026-10-01-1 Priority: high\nSet 2026-10-05-1 Priority:\n\n{SEED}"
        code, out = _retro_from(root, capsys, edits)
        assert code == 0, out
        want = REGISTER.replace("Theme: drafts\n", "Theme: drafts\nPriority: high\n")
        want = want.replace("Priority: low\n", "").rstrip("\n") + f"\n\n{SEED}"
        assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == want
        assert _git(root, "log", "-1", "--format=%s") == "Retrospective 2026-10-24"
        assert _git(root, "log", "--format=%s").count("\n") == 2, "one commit over the two there"
        assert _git(root, "show", "--name-only", "--format=", "HEAD").split() == out["paths"] == [
            ".sdlc/DIRECTION.md", ".sdlc/retros/2026-10-24.md", ".sdlc/work/inbox.md",
        ]  # fmt: skip
        assert _git(root, "status", "--short") == ""
        assert not (root / ".sdlc" / "reports" / "register" / "2026-10-24.md").exists()


    def test_retro_commit_records_a_rerank_alone(tmp_path: Path, capsys) -> None:
    tests/test_function_heat.py
    tests/test_record_pull_request.py
    4568:def _record_pr(r: _RecordPr, refused: list[str], unfit: list[str]) -> int | None:

### Call 88

Command:
    grep -n "Sdlc-Counted" tests/test_record_pull_request.py | head -5; sed -n 1,30p tests/test_record_pull_request.py; grep -n "^def _\|^def test_" tests/test_record_pull_request.py | head -40
Exit: 0
Output:
    280:def test_a_closing_keyword_in_the_report_closes_nothing(
    292:def test_the_leased_push_reaches_a_record_s_branch_and_no_other(tmp_path) -> None:
    317:def test_the_checkout_is_as_it_was_after_a_proposal(tmp_path, fake, remote, capsys, kind) -> None:
    356:def _killed(monkeypatch, name: str, before: bool, when) -> None:
    373:def test_a_proposal_stopped_anywhere_loses_nothing_and_goes_on(
    402:def _ahead(root, fake, monkeypatch) -> None:
    406:def _no_rebase(root, fake, monkeypatch) -> None:
    410:def _no_tracker(root, fake, monkeypatch) -> None:
    416:def _no_remote(root, fake, monkeypatch) -> None:
    423:def _unread(root, fake, monkeypatch) -> None:
    438:def test_what_can_t_be_proposed_is_refused_first(
    460:def test_check_writes_and_fetches_nothing(tmp_path, fake, remote, capsys, kind, state) -> None:
    485:def test_the_clause_names_all_its_yes_does(tmp_path, fake, remote, capsys, kind) -> None:
    500:def _rekey(entry: dict, root: Path, what: str) -> None:
    521:def test_a_yes_covers_what_it_named_and_no_more(tmp_path, fake, remote, capsys, kind, what) -> None:
    537:def test_a_new_one_needs_its_yes(tmp_path, fake, remote, capsys, kind) -> None:
    552:def test_a_second_one_is_refused_while_one_waits(tmp_path, fake, remote, capsys, kind) -> None:
    567:def test_each_kind_waits_apart(tmp_path, fake, remote, capsys, kind) -> None:
    582:def test_a_closed_one_is_begun_afresh(tmp_path, fake, remote, capsys, kind, theirs) -> None:
    604:def test_a_closed_one_with_nothing_new_is_forgotten(tmp_path, fake, remote, capsys, kind) -> None:

### Call 89

Command:
    grep -n "self.subject\|self.build\|self.drafts\|self.paths" scripts/closing.py | head -10
Exit: 0
Output:
    4539:        self.subject = ""
    4540:        self.paths: list[str] = []
    4541:        self.build: Callable[[], dict[str, str]] = dict
    4542:        self.drafts: list[str] = []

### Call 90

Command:
    sed -n 4530,4545p scripts/closing.py
Exit: 0
Output:
            self.check_only, self.asked, self.report = check_only, asked, report
            self.trunk = cfg["git"]["base"] or ""
            self.remote = cfg["release"]["remote"]
            self.entry: dict | None = sdlc.record_proposals(main).get(kind)
            self.answer: dict | None = None  # the tracker's reading of the pull request
            self.stands: str | None = None  # `run_records.record_state()`'s
            self.tip: str | None = None  # the base branch's commit on the remote
            self.remote_branch: str | None = None  # the record's branch on the remote
            self.key = ""  # what a yes to this run covers
            self.subject = ""
            self.paths: list[str] = []
            self.build: Callable[[], dict[str, str]] = dict
            self.drafts: list[str] = []

        @property
        def table(self) -> dict:

### Call 91

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''        self.build: Callable[[], dict[str, str]] = dict
            self.drafts: list[str] = []
    ''', '''        self.build: Callable[[], dict[str, str]] = dict
            self.drafts: list[str] = []
            # A retrospective's `Sdlc-Seeds:` line on a register on issues (590 R10), or None.
            self.seeds: str | None = None
    ''')
    rep('''    """(the commit of what the checkout holds on `head`, the files only it holds, why not), each of
        the paths as a local commit takes it. A retrospective's says what its figures counted to."""''',
    '''    """(the commit of what the checkout holds on `head`, the files only it holds, why not), each of
        the paths as a local commit takes it. A retrospective's says what its figures counted to, and,
        on a register on issues, the seeds it filed (`r.seeds`, 590 R10), in the one last paragraph
        git reads as its trailers."""''')
    rep('''    counted = f"\\n{COUNTED}: {head}\\n" if r.of == "retro" else ""''',
    '''    counted = f"\\n{COUNTED}: {head}\\n" if r.of == "retro" else ""
        if counted and r.seeds:
            counted += f"{r.seeds}\\n"''')
    p.write_text(s)

    p = Path("scripts/retro.py")
    s = p.read_text()
    rep('''def cmd_retro_commit(
        root: Path,''', '''# What a `Retrospective` commit on a register on issues names (590 R10): the seeds it filed there,
    # after any rename, or `none`; since no commit holds that register, the next retrospective's
    # follow-through reads its seeds from it (`_seed_follow()`).
    SEEDS_TRAILER = "Sdlc-Seeds"


    def _seeds_line(register, plan: dict, source: Path | None) -> str | None:
        """The `Sdlc-Seeds:` line a retrospective's commit carries on issues; None on a file."""
        if register is not sdlc.register_github:
            return None
        renamed = plan.get("renamed") or {}
        ids = [renamed.get(i, i) for i in plan["file"]] if source is not None else []
        return f"{SEEDS_TRAILER}: {', '.join(ids) or 'none'}"


    def cmd_retro_commit(
        root: Path,''')
    rep('''            put_back, why = register.write(home, plan)
                if why:
                    refusals.append(f"the register wasn't written: {why}")
                    return emit(1)
                r.paths = sorted({*r.paths, *held})''', '''            put_back, why = register.write(home, plan)
                if why:
                    refusals.append(f"the register wasn't written: {why}")
                    return emit(1)
                r.seeds = _seeds_line(register, plan, source)
                r.paths = sorted({*r.paths, *held})''')
    rep('''    own = held if source is not None else []
        path = home / report_at''', '''    own = held if source is not None else []
        seeds = _seeds_line(register, plan, source)
        path = home / report_at''')
    rep('''    for args in (["add", "--", *changed], ["commit", "-q", "-m", report["commit"], "--", *changed]):''',
    '''    said = ["-m", report["commit"], *(["-m", seeds] if seeds else [])]
        for args in (["add", "--", *changed], ["commit", "-q", *said, "--", *changed]):''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 92

Command:
    tail -15 /tmp/590-retro-bugs.log
Exit: 0
Output:
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-465/test_the_tests_block_stays_sma0')

        def test_the_tests_block_stays_small_however_large_the_suite(tmp_path: Path) -> None:
            """R6: 5,000 cases, and the block holds aggregates, at most `TOP` rows and no raw output."""
            root = _repo(tmp_path)
            _junit(root / "junit.xml", [round(0.001 * n, 3) for n in range(1, 5001)])
    >       _config(root, '[retro]\ntest_times = ["cat junit.xml"]\n')
    E       TypeError: _config() missing 1 required positional argument: 'when'

    tests/test_retro.py:2306: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_the_tests_block_stays_small_however_large_the_suite
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 143 passed in 31.31s

### Call 93

Command:
    grep -n "^def _config\|^ON_ISSUES\|^ON_FILE\|^IDEA_A\|^NIT_A\|^def _switched" tests/test_retro.py && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    old = '''def _config(root: Path, text: str, when: str, subject: str = "Configure") -> None:
        """`.sdlc/config.toml` set to `text` on the base branch, committed at `when`."""
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", subject, when=f"{when}T12:00:00")


    ON_ISSUES = '[archive]\\ntarget = "github"\\n[git]\\npush = []\\n[register]\\nbackend = "issues"\\n'
    ON_FILE = '[archive]\\ntarget = "github"\\n[git]\\npush = []\\n'


    '''
    assert old in s, "helper"
    s = s.replace(old, "")
    s = s.replace('''    _config(root, ON_FILE, "2026-10-03")
        _config(root, ON_ISSUES, "2026-10-05", "Move the register to GitHub issues")''', '''    h.configure(root, h.ON_FILE, "2026-10-03")
        h.configure(root, h.ON_ISSUES, "2026-10-05", "Move the register to GitHub issues")''')
    s = s.replace('''    the date it switched; a window after the switch one issues span; none, one file span."""
        root = _repo(tmp_path)''', '''    the date it switched; a window after the switch one issues span; none, one file span."""
        import issue_history as h

        root = _repo(tmp_path)''')
    s = s.replace('''    and a remote is on GitHub, and its report says nothing of where the register was read."""
        root = _repo(tmp_path)
        _config(root, ON_FILE, "2026-10-01")''', '''    and a remote is on GitHub, and its report says nothing of where the register was read."""
        import issue_history as h

        root = _repo(tmp_path)
        h.configure(root, h.ON_FILE, "2026-10-01")''')
    assert "_config(root, ON" not in s
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "span_by_span or calls_no_gh or sum_both_spans or bug_seed_on_issues or read_once" tests/test_retro.py::test_the_tests_block_stays_small_however_large_the_suite 2>&1 | tail -1
Exit: 0
Output:
    1220:def _config_too(root: Path) -> None:
    2451:def _config(root: Path, text: str) -> None:
    8905:def _config(root: Path, text: str, when: str, subject: str = "Configure") -> None:
    8913:ON_ISSUES = '[archive]\ntarget = "github"\n[git]\npush = []\n[register]\nbackend = "issues"\n'
    8914:ON_FILE = '[archive]\ntarget = "github"\n[git]\npush = []\n'
    8957:IDEA_A = "## [2026-10-20-1] [idea] Reopen drafts\n\nWhy.\n"
    8958:NIT_A = "## [2026-10-20-2] [nit] Name the folder\n\nTheme: docs\nCost: S\nValue: low\n\nWhy.\n"
    8961:def _switched(tmp_path: Path, issues: list[dict] | None = None) -> Path:
    5 passed, 432 deselected in 4.33s

### Call 94

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py tests/test_bugs.py > /tmp/590-retro-bugs.log 2>&1; tail -15 /tmp/590-retro-bugs.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bpjm2cmoy. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-590-retro-reads-the-issue-register/175b4bab-357c-4895-be20-cb1caef54921/tasks/bp

### Call 95

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    old = '''    made = [i for i in issues.values() if i["title"] == "Name drafts"]
        assert len(made) == 1 and len(made[0]["comments"]) == 1, "filed once"
        assert not path.exists()
    '''
    new = '''    made = [i for i in issues.values() if i["title"] == "Name drafts"]
        assert len(made) == 1 and len(made[0]["comments"]) == 1, "filed once"
        assert not path.exists()
        # 590 R10: the commit names the seed it filed, since no commit holds this register.
        seeds = _git(root, "log", "-1", "--format=%(trailers:key=Sdlc-Seeds,valueonly)")
        assert seeds.strip() == "2026-12-02-1"
    '''
    assert old in s
    s = s.replace(old, new, 1)
    s += '''

    def test_a_proposed_retrospective_names_its_seeds_beside_its_count(tmp_path) -> None:
        """590 R10: through a pull request, `Sdlc-Seeds:` sits in the one last paragraph with
        `Sdlc-Counted:`, so git reads both as trailers; a setup refresh's carries neither."""
        from types import SimpleNamespace

        root = _repo(tmp_path)
        head = _git(root, "rev-parse", "HEAD")
        for of in ("retro", "setup"):
            r = SimpleNamespace(of=of, main=root, paths=[], build=lambda: {"note.md": "x\\n"},
                                subject="Retrospective 2026-12-02", seeds="Sdlc-Seeds: 2026-12-02-1")
            commit, _, why = sdlc.closing._record_commit(r, head)
            assert why is None
            said = _git(root, "show", "-s", "--format=%(trailers:key=Sdlc-Seeds,valueonly)", commit)
            counted = _git(root, "show", "-s", "--format=%(trailers:key=Sdlc-Counted,valueonly)",
                           commit)  # fmt: skip
            if of == "retro":
                assert (said.strip(), counted.strip()) == ("2026-12-02-1", head)
            else:
                assert (said, counted) == ("", "")
    '''
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_retro_commit_on_issues tests/test_register_github.py::test_a_proposed_retrospective_names_its_seeds_beside_its_count 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    2 passed in 1.45s

### Call 96

Command:
    cat >> tests/test_retro.py <<'EOF'


    def test_a_file_register_s_retrospective_names_no_seeds(tmp_path: Path, capsys) -> None:
        """590 R10: on a file register its commit holds the register, so it carries no
        `Sdlc-Seeds:`."""
        root = _ranked(tmp_path)
        code, out = _retro_from(root, capsys, f"Set 2026-10-01-1 Priority: high\n\n{SEED}")
        assert code == 0, out
        assert "Sdlc-Seeds" not in _git(root, "log", "-1", "--format=%B")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_a_file_register_s_retrospective_names_no_seeds 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.67s

### Call 97

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_retro_commit_on_issues tests/test_retro.py::test_a_file_register_s_retrospective_names_no_seeds 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert '' == '2026-12-02-1'
    E
    E         - 2026-12-02-1
    E       AssertionError: assert 'Sdlc-Seeds' not in 'Retrospecti...2026-10-24-1'

### Call 98

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_proposed_retrospective_names_its_seeds_beside_its_count 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E               AssertionError: assert ('2026-12-02-1', '') == ('2026-12-02-...09f1ed3ed071')
    E

### Call 99

Command:
    grep -n "^def ref_matches" -A12 scripts/sdlc.py | head -16 && cat >> tests/test_retro.py <<'EOF'


    def _issues_retro(tmp_path: Path, seeds: str | None) -> Path:
        """A register on issues from 2026-11-01, and a retrospective on 11-05 whose commit names
        `seeds` (no line with None); four seeds on GitHub: -1 retired `declined` on 11-08, -2 still
        open, -3 nowhere, -4 the idea of 001, closed on 11-06."""
        import issue_history as h

        rg = sdlc.register_github
        root = h.repo(tmp_path)
        said = ["-m", f"Sdlc-Seeds: {seeds}"] if seeds is not None else []
        h.git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-11-05", *said,
              when="2026-11-05")  # fmt: skip
        idea = "## [2026-11-05-{}] [idea] {}\n\nWhy.\n".format
        h.seed(tmp_path, [
            h.issue(1, "Print drafts", ["sdlc:retired"], [h.mark(
                1, 1, rg.retired_comment("2026-11-05-1", idea(1, "Print drafts"),
                                         "→ retired: declined"),
                h.at("2026-11-05", 13), h.at("2026-11-08"))]),
            h.issue(2, "Share drafts", ["sdlc:idea"], [h.mark(
                2, 2, rg.entry_comment("2026-11-05-2", idea(2, "Share drafts")),
                h.at("2026-11-05", 13))], body="<!-- sdlc:seed:2026-11-05-2 -->\\nsummary\\n"),
        ])  # fmt: skip
        _close(root, "001-tag-drafts", idea="2026-11-05-4", created="2026-11-06", closed="2026-11-06")
        return root


    def test_a_seed_retired_on_github_follows_through_dropped(tmp_path: Path, gh) -> None:
        """590 R11: on issues the last retrospective's seeds come from its `Sdlc-Seeds:` line, and
        one retired on GitHub since reads `dropped`, never `vanished`."""
        root = _issues_retro(tmp_path, "2026-11-05-1, 2026-11-05-2, 2026-11-05-3, 2026-11-05-4")
        seeds = _retro(root)["follow_through"]["seeds"]
        assert {r["id"]: r["verdict"] for r in seeds["rows"]} == {
            "2026-11-05-1": "dropped", "2026-11-05-2": "carried", "2026-11-05-3": "vanished",
            "2026-11-05-4": "done",
        }  # fmt: skip


    def test_a_retrospective_on_issues_with_no_seeds_line_is_missing(tmp_path: Path, gh) -> None:
        """590 R11: a retrospective on issues with no `Sdlc-Seeds:` line has no seeds to follow:
        null, and `missing` says why, never every seed vanished."""
        root = _issues_retro(tmp_path, None)
        ft = _retro(root)["follow_through"]
        assert ft["seeds"] is None
        assert any("Sdlc-Seeds" in line for line in ft["missing"]), ft["missing"]
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "follows_through_dropped or no_seeds_line" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    2437:def ref_matches(ref: str, entry: dict) -> bool:
    2438-    """Whether a reference names this entry: an id its id, a title its title."""
    2439-    kind, value = entry_ref(ref)
    2440-    if kind == "id":
    2441-        return entry.get("id") == value
    2442-    return _seed_title(entry["title"]) == value
    2443-
    2444-
    2445-def same_ref(a: str, b: str) -> bool:
    2446-    """Whether two references name the same thing as written: id to id, title to title."""
    2447-    return entry_ref(a) == entry_ref(b)
    2448-
    2449-
    E       TypeError: 'NoneType' object is not subscriptable
    E       AssertionError: ['the register at the retrospective (.sdlc/work/inbox.md)', 'the direction doc at the retrospective (.sdlc/DIRECTION.md)']
    E       assert False
    E        +  where False = any(<generator object test_a_retrospective_on_issues_with_no_seeds_line_is_missing.<locals>.<genexpr> at 0x10ac58450>)

### Call 100

Command:
    grep -n 'sdlc:seed:2026-11-05-2 -->' tests/test_retro.py && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    old = 'body="<!-- sdlc:seed:2026-11-05-2 -->\\\\nsummary\\\\n"'
    assert old in s, "x"
    s = s.replace(old, 'body="<!-- sdlc:seed:2026-11-05-2 -->\\nsummary\\n"')
    p.write_text(s)
    EOF
    grep -n 'sdlc:seed:2026-11-05-2 -->' tests/test_retro.py
Exit: 0
Output:
    9043:            h.at("2026-11-05", 13))], body="<!-- sdlc:seed:2026-11-05-2 -->\\nsummary\\n"),
    9043:            h.at("2026-11-05", 13))], body="<!-- sdlc:seed:2026-11-05-2 -->\nsummary\n"),

### Call 101

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''def _seed_follow(
        home: Path, since: dict, trunk: str, changes: list[dict], missing: list[str]
    ) -> dict | None:
        """The seeds the retrospective at `since` added to the register, each `done` (a change in the
        window names it), `dropped` (a `Retire` subject since names it), `carried` (still in the
        register) or `vanished`. None, and a line in `missing`, when its register can't be read."""
        rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"''', '''def _seed_follow(
        home: Path,
        since: dict,
        trunk: str,
        changes: list[dict],
        missing: list[str],
        cfg: dict | None = None,
    ) -> dict | None:
        """The seeds the retrospective at `since` added to the register, each `done` (a change in the
        window names it), `dropped` (a `Retire` subject since names it), `carried` (still in the
        register) or `vanished`. None, and a line in `missing`, when its register can't be read. A
        retrospective on issues (`_backend_at()`) is read by `_issue_seed_follow()` (590 R11)."""
        if cfg is not None and _backend_at(home, since["sha"])[0] == "issues":
            return _issue_seed_follow(home, cfg, since, changes, missing)
        rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"''')
    rep('''def _milestone_follow(
        home: Path, cfg: dict, since: dict, trunk: str, missing: list[str]
    ) -> dict | None:''', '''def _done_by(e: dict, changes: list[dict]) -> str | None:
        """The change in `changes` whose `idea:` or `fixes:` names entry `e`, or None."""
        return next(
            (c["name"] for c in changes
             if any(sdlc.ref_matches(r, e) for r in [*sdlc.ideas_of(c), *(c.get("fixes") or [])])),
            None,
        )  # fmt: skip


    def _issue_seed_follow(
        home: Path, cfg: dict, since: dict, changes: list[dict], missing: list[str]
    ) -> dict | None:
        """`_seed_follow()` for a retrospective on issues (590 R11): its seeds are the ids its
        commit's `Sdlc-Seeds:` line names (`none`, none), each `done` as on a file, `dropped` when a
        member retired it on GitHub since the window started (R5's), `carried` when the register
        holds it now, else `vanished`. None, and a line in `missing`, with no line (a retrospective
        from before it was written) or no reading of GitHub."""
        line = sdlc._git(home, "show", "-s", f"--format=%(trailers:key={SEEDS_TRAILER},valueonly)",
                         since["sha"])  # fmt: skip
        if not (line or "").strip():
            missing.append(
                f"the seeds the retrospective of {since['date']} filed on GitHub issues: its commit "
                f"has no {SEEDS_TRAILER} line"
            )
            return None
        reading = _register_history(home, cfg, since)
        if reading["marks"] is None:
            why = reading["why"] or "the register isn't on GitHub issues in this window"
            missing.append(f"the seeds' retirements on GitHub issues: {why}")
            return None
        ids = [i.strip() for i in line.replace("\\n", ",").split(",")]
        ids = list(dict.fromkeys(i for i in ids if i and i != "none"))
        marks = reading["marks"]
        retired = {r["id"] for r in marks["retired"]}
        current = {e["id"]: e for e in sdlc.inbox_entries(home)}
        rows = []
        for ident in ids:
            e = current.get(ident) or marks["entries"].get(ident) or {"id": ident, "title": ""}
            if by := _done_by(e, changes):
                rows.append({"id": ident, "verdict": "done", "change": by})
            else:
                verdict = (
                    "dropped" if ident in retired else "carried" if ident in current else "vanished"
                )
                rows.append({"id": ident, "verdict": verdict})
        return _followed(rows)


    def _milestone_follow(
        home: Path, cfg: dict, since: dict, trunk: str, missing: list[str]
    ) -> dict | None:''')
    rep('''    seeds = _seed_follow(home, since, trunk, changes, missing)''',
        '''    seeds = _seed_follow(home, since, trunk, changes, missing, cfg)''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "follows_through_dropped or no_seeds_line" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    2 passed, 438 deselected in 2.67s

### Call 102

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_a_seed_retired_on_github_follows_through_dropped 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert {'2026-11-05-...05-4': 'done'} == {'2026-11-05-...05-4': 'done'}
    E

### Call 103

Command:
    sleep 0; tail -5 /tmp/590-retro-bugs.log
Exit: 0
Output:
    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 38%]
    ........................................................................ [ 51%]
    ................

### Call 104

Command:
    grep -n "Groups:" tests/test_retro.py | head -5; grep -n "def cmd_next\|\"next\"" scripts/sdlc.py | head -5
Exit: 0
Output:
    1323:Groups: 011-keep-one-draft, "Reopen drafts from the list"
    1329:Groups: 014
    1404:        '### M1. One draft\n\nGroups: 011, "Reopen drafts"\nServes: G1, O4 and then some\n'
    1406:        "### M2. Titles\n\nGroups: 012\n\n"
    1421:        "## Goals\n\n- G1. Kept\n\n## Milestones\n\n### M1. One\n\nGroups: 011\n",
    140:    "status", "new", "checkout", "vet", "ship", "next", "undone", "bugs", "entries", "inbox-commit",
    1524:# The last id handed out, as the bare number, in `.sdlc/last-id`. "Last", not "next": the meaning
    3016:@command("next", "the id `new` would allocate now; writes nothing")
    8979:            owed = {"next": step.get("step") or "build", "round": step.get("round"), "at": at}
    8985:    return {"step": owed["next"], "round": owed.get("round"), "since": owed["at"],

### Call 105

Command:
    grep -n "_milestone_verdicts(" scripts/*.py && sed -n 1310,1340p tests/test_retro.py && grep -n "^def next_up" -A5 scripts/sdlc.py && grep -n "next_up(" scripts/sdlc.py | head
Exit: 0
Output:
    def test_statuses_reasons_successors_and_next_ids() -> None:
        out = sdlc.direction_items(DOC)
        assert out["problems"] == []
        by = {i["id"]: i for i in out["items"]}
        assert by["G2"]["status"] == "done" and by["G2"]["reason"] == "012 shipped it"
        assert by["G3"]["status"] == "dropped"
        assert (by["M2"]["status"], by["M2"]["successor"]) == ("revised", "M3")
        assert by["M1"]["groups"] == {"changes": ["011"], "seeds": ["Reopen drafts from the list"]}
    12048:def next_up(home: Path, cfg: dict, holding: list[dict], today: date) -> dict:
    12049-    """What to work on once the open changes are done, from the main checkout's ideas, nits and
    12050-    direction doc, ordered by NEXT_RULES. Read-only, and a missing file adds nothing. Also the
    12051-    open milestones with nothing left in their groups, and `After:` lines that can never be met.
    12052-    `holding` is `analyze()`'s: the changes that hold a seed, the open ones and those shipped, which
    12053-    hold theirs until close takes the seed out of the register (541)."""
    2963:        # What holds a register seed, for `next_up()` alone (541): the open changes and those
    12048:def next_up(home: Path, cfg: dict, holding: list[dict], today: date) -> dict:
    16310:        # The factory's autopilot reads its candidates here (216 R10): `next_up()`'s items, in
    16316:        found = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
    16472:    a["next_up"] = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))

### Call 106

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''    trunk: str | None,
        history: list[dict] | None = None,
    ) -> dict:
        """What each open milestone's grouped seeds and changes have become, from history: a change
        closed (with when), still open, or unknown; a seed still in the register, shipped by the change
        whose `idea:` names it or that fixed it (`_shipped_refs()`, a fix matched id to id alone),
        dropped when gone from the register and an `inbox-commit` `Retire`
        named it (`retired_entries()`, walked only when a seed has gone), or vanished with none of
        these. `history`, every closed change, when the caller has walked it already."""''', '''    trunk: str | None,
        history: list[dict] | None = None,
        retired: Callable[[], list[dict]] | None = None,
    ) -> dict:
        """What each open milestone's grouped seeds and changes have become, from history: a change
        closed (with when), still open, or unknown; a seed still in the register, shipped by the change
        whose `idea:` names it or that fixed it (`_shipped_refs()`, a fix matched id to id alone),
        dropped when gone from the register and an `inbox-commit` `Retire`
        named it (`retired_entries()`, walked only when a seed has gone), or vanished with none of
        these. `history`, every closed change, when the caller has walked it already. `retired`, when
        given, adds the entries (`id`, `title`) retired elsewhere, called only when a seed has gone:
        retro's, the marks on GitHub issues (590 R12); `next_up()` gives none, so it stays offline."""''')
    rep('''                if retired is None:
                        retired = [
                            {"id": e["id"], "title": e.get("title") or ""}
                            for e in retired_entries(home, trunk)
                        ]
                    gone = any(ref_matches(seed, e) for e in retired)''', '''                if gone_ones is None:
                        gone_ones = [
                            {"id": e["id"], "title": e.get("title") or ""}
                            for e in retired_entries(home, trunk)
                        ] + (retired() if retired else [])
                    gone = any(ref_matches(seed, e) for e in gone_ones)''')
    rep('''    entries = inbox_entries(home)
        retired: list[dict] | None = None
        out: dict[str, list[dict]] = {}
        for item in wanted:''', '''    entries = inbox_entries(home)
        gone_ones: list[dict] | None = None
        out: dict[str, list[dict]] = {}
        for item in wanted:''')
    p.write_text(s)

    p = Path("scripts/register_github.py")
    s = p.read_text()
    rep('''def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:''', '''def retired_ever(home: Path) -> list[dict]:
        """Every entry a member retired on GitHub, whenever (R5's rule, `history_of()`), as `id` and
        `title`, from one listing of the register's holders of any state (`holders(every=True)`):
        what a milestone's grouped seed needs once it has gone (590 R12), which no window bounds.
        Raises `OSError` naming why when GitHub can't answer."""
        found, why = _tracker(sdlc.main_root(home)).holders(
            (*KIND_LABELS.values(), RETIRED_LABEL), every=True
        )
        if found is None:
            raise OSError(f"GitHub couldn't be read: {why}")
        seen = history_of([c for h in found for c in h["comments"]])
        return [
            {"id": r["id"], "title": (seen["entries"].get(r["id"]) or {}).get("title") or ""}
            for r in seen["retired"]
        ]


    def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:''')
    p.write_text(s)

    p = Path("scripts/retro.py")
    s = p.read_text()
    rep('''def _register_at(
        home: Path, base: str | None, cache: dict[str, list[dict]], marked: dict | None = None
    ) -> list[dict]:''', '''def _retired_on_github(home: Path, cfg: dict, since: dict | None):
        """What `_milestone_verdicts()` takes as `retired` (590 R12): with a span on issues, a reader
        of every entry a member retired there (`register_github.retired_ever()`), read once a command
        and only when called; [] when GitHub can't answer. None with no span on issues."""
        if not _register_history(home, cfg, since)["issues"]:
            return None

        def read() -> list[dict]:
            try:
                return sdlc.register_github.retired_ever(home)
            except OSError:
                return []

        return lambda: _once(("retired", str(home)), read)


    def _register_at(
        home: Path, base: str | None, cache: dict[str, list[dict]], marked: dict | None = None
    ) -> list[dict]:''')
    rep('''    grouped = sdlc._milestone_verdicts(home, still, open_names, trunk) if still else {}''',
    '''    retired = _retired_on_github(home, cfg, since)
        grouped = (
            sdlc._milestone_verdicts(home, still, open_names, trunk, retired=retired) if still else {}
        )''')
    rep('''    direction["milestones"] = sdlc._milestone_verdicts(home, direction["items"], open_names, trunk)''',
    '''    direction["milestones"] = sdlc._milestone_verdicts(
            home, direction["items"], open_names, trunk, retired=_retired_on_github(home, cfg, since)
        )''')
    p.write_text(s)
    EOF
    grep -n "^from collections.abc import\|Callable" scripts/sdlc.py | head -3
Exit: 0
Output:
    68:from collections.abc import Callable, Iterable, Iterator
    7495:def held_entries(text: str, verb: Callable[[int, str], None] | None = None) -> dict:
    11865:    retired: Callable[[], list[dict]] | None = None,

### Call 107

Command:
    cat >> tests/test_retro.py <<'EOF'


    MILESTONE = "# Direction\n\n## Goals\n\n- G1. Drafts\n\n## Milestones\n\n### M1. Print\n\nGroups: {}\n"


    def _milestone_on_issues(tmp_path: Path) -> Path:
        """A register on issues, a direction doc whose open milestone groups seed 2026-11-02-1, and
        that seed retired `declined` on GitHub, its issue closed."""
        import issue_history as h

        rg = sdlc.register_github
        root = h.repo(tmp_path)
        (root / ".sdlc" / "DIRECTION.md").write_text(MILESTONE.format("2026-11-02-1"), "utf-8")
        h.git(root, "add", "-A")
        h.git(root, "commit", "-q", "-m", "Direction", when="2026-11-02")
        idea = "## [2026-11-02-1] [idea] Print drafts\n\nWhy.\n"
        h.seed(tmp_path, [h.issue(1, "Print drafts", ["sdlc:retired"], [h.mark(
            1, 1, rg.retired_comment("2026-11-02-1", idea, "→ retired: declined"),
            h.at("2026-11-02", 13), h.at("2026-11-03"))], state="CLOSED", reason="not planned")])
        return root


    def test_a_milestone_seed_retired_on_github_reads_dropped(tmp_path: Path, gh) -> None:
        """590 R12: a milestone's grouped seed a member retired on GitHub reads `dropped` in retro,
        read from one listing of the holders of any state."""
        root = _milestone_on_issues(tmp_path)
        out = _retro(root)
        assert out["direction"]["milestones"]["M1"] == [
            {"entry": "2026-11-02-1", "kind": "seed", "verdict": "dropped"},
        ]
        every = [c for c in json.loads((tmp_path / "gh.json").read_text())["calls"]
                 if c[:2] == ["issue", "list"] and c[c.index("--state") + 1] == "all"]  # fmt: skip
        assert len(every) == 4, "one listing: a call a label"


    def test_next_reads_no_comments(tmp_path: Path, gh) -> None:
        """590 R12: `next_up()` on issues passes no `retired`, so it reads neither the comments nor
        the holders of any state: it stays offline but for the register's present."""
        root = _milestone_on_issues(tmp_path)
        cfg = sdlc.load_config(root)[0]
        out = sdlc.next_up(root, cfg, [], date(2026, 11, 24))
        calls = json.loads((tmp_path / "gh.json").read_text())["calls"]
        assert not any(c[:1] == ["api"] for c in calls), calls
        assert not any("all" in c for c in calls if c[:2] == ["issue", "list"]), calls
        assert out is not None
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "milestone_seed_retired_on_github or next_reads_no_comments" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    2 passed, 440 deselected in 2.28s

### Call 108

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_a_milestone_seed_retired_on_github_reads_dropped 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert [{'entry': '2...: 'vanished'}] == [{'entry': '2...': 'dropped'}]
    E

### Call 109

Command:
    tail -25 /tmp/590-retro-bugs.log | grep -E "FAILED|passed|failed|Error" | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 110

Command:
    tail -3 /tmp/590-retro-bugs.log
Exit: 0
Output:
    ........................................................................ [ 77%]
    ........................................................................ [ 90%]
    ....

### Call 111

Command:
    grep -n "render_issue(\|def _change(\|def _folder(" tests/test_archive.py | head -8; grep -n "dropped_at" tests/test_archive.py | head -5
Exit: 0
Output:
    1268:    assert "stage: dropped" in intent and "dropped_at: build" in intent
    1271:def test_a_change_dropped_at_intent_is_committed_and_recorded_too(tmp_path, gh, capsys) -> None:
    1292:    assert "dropped_at: test" in intent.read_text()

### Call 112

Command:
    sed -n 1235,1300p tests/test_archive.py; grep -n "^def _new\|^def _start\|^def _open" tests/test_archive.py | head
Exit: 0
Output:
        tree = sdlc.checkout_of(folder)
        intent = folder / "intent.md"
        intent.write_text(intent.read_text().replace("stage: plan\n", "stage: test\n", 1))
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "work")
        intent.write_text(
            intent.read_text().replace("stage: test\n", "stage: dropped\n", 1) + "\n## Dropped\n\nNo.\n"
        )
        assert sdlc.cmd_drop(tree, None) == 0
        assert "dropped_at: test" in intent.read_text()


    def test_drop_refuses_without_a_reason_or_with_other_work_uncommitted(tmp_path, gh, capsys) -> None:
        root = _repo(tmp_path)
        folder = _open(root)
        tree = sdlc.checkout_of(folder)
        (tree / "half-done.py").write_text("x = 1\n", encoding="utf-8")
        capsys.readouterr()
    85:def _open(root: Path, slug: str = "thing") -> Path:
    2507:def _opened(tree_folder: Path, opened: str | None) -> None:

### Call 113

Command:
    sed -n 85,120p tests/test_archive.py; grep -n "^def _dropped" -A25 tests/test_archive.py | head -30
Exit: 0
Output:
    1052-) -> str:
    1053-    """A change opened, worked to `at`, given its reason and run through `drop` in its worktree,
    1054-    as /sdlc:drop leaves it for close; its name. `fixes` is its intent's `fixes:` line."""
    1055-    folder = _open(root, slug)
    1056-    intent = folder / "intent.md"
    1057-    text = intent.read_text().replace("stage: plan\n", f"stage: {at}\n", 1)
    1058-    if fixes:
    1059-        text = text.replace("depends_on:", f"fixes: {fixes}\ndepends_on:", 1)
    1060-    intent.write_text(text + "\n## Dropped\n\nThe drafts it reopens are gone.\n\nMore.\n")
    1061-    for name, text in (extra or {}).items():
    1062-        (folder / name).write_text(text, encoding="utf-8")
    1063-    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    1064-    return folder.name
    1065-
    1066-
    1067-def test_a_dropped_change_records_no_fixes(tmp_path, gh, capsys) -> None:
    1068-    """Nit 2026-10-25-22: a bug a dropped change meant to fix isn't fixed, so its `Drop` commit
    1069-    names none; retro would count it fixed. A shipped one's `Close` does (test_adoption)."""
    1070-    root = _repo(tmp_path)
    1071-    name = _dropped(root, fixes="[2026-10-01-1]")

### Call 114

Command:
    grep -E "FAILED|passed|failed" /tmp/590-retro-bugs.log | tail -12
Exit: 0
Output:
    555 passed in 185.31s (0:03:05)

### Call 115

Command:
    cat >> tests/test_archive.py <<'EOF'


    def _rendered(root: Path, name: str) -> str:
        """The issue body `render_issue()` gives the change `name`, in its worktree."""
        folder = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name
        rendered = sdlc.render_issue(root, folder, sdlc.load_change(folder, root), None, None)
        return rendered[1]


    def test_a_dropped_change_s_issue_carries_the_drop_line(tmp_path, gh) -> None:
        """590 R13: a dropped change's issue says how far it got and the proposed intents it opened
        on the line after its marker, only `I<n>` ids kept; a shipped one's says nothing; and
        `issue_drop()` reads it back, with the reason under its intent's `Dropped`."""
        root = _repo(tmp_path)
        name = _dropped(root, at="build")
        intent = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name / "intent.md"
        intent.write_text(intent.read_text().replace("depends_on:", "proposed: [I3, x9]\ndepends_on:"))
        body = _rendered(root, name)
        lines = body.splitlines()
        assert lines[0] == f"<!-- sdlc:{name} -->"
        assert lines[1] == "<!-- sdlc:dropped reached=build proposed=I3 -->"
        shipped = _shipped(root, "other")
        assert "sdlc:dropped" not in _rendered(root, shipped)
        issue = {
            "number": 1, "title": "The thing", "body": body, "stateReason": "NOT_PLANNED",
            "labels": [{"name": "sdlc"}, {"name": "tier: 1"}, {"name": "stage: dropped"}],
            "createdAt": "2026-11-01T10:00:00Z", "closedAt": "2026-11-04T10:00:00Z", "comments": [],
        }  # fmt: skip
        rec = sdlc.issue_drop(issue)
        assert {k: rec[k] for k in ("name", "dropped_at", "proposed", "reason", "tier")} == {
            "name": name, "dropped_at": "build", "proposed": ["I3"],
            "reason": "The drafts it reopens are gone.", "tier": 1,
        }  # fmt: skip
        old = {**issue, "body": body.replace(lines[1] + "\n", "", 1)}
        assert (sdlc.issue_drop(old)["dropped_at"], sdlc.issue_drop(old)["proposed"]) == ("unknown", [])
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_a_dropped_change_s_issue_carries_the_drop_line 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert '| Tier | Sta...n | Updated |' == '<!-- sdlc:dr...oposed=I3 -->'
    E
    E         - <!-- sdlc:dropped reached=build proposed=I3 -->

### Call 116

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''def render_issue(
        home: Path, folder: Path, rec: dict, branch: str | None, sha: str | None
    ) -> tuple[str, str, list[str]] | str:
        """(marker, body, comments): the change as its issue shows it, from the issue template. The
        artifacts stay in the body, in order, while it fits; the rest become one comment each, headed
        with a marker of their own so a rerun can tell what it posted. Why not, when one alone is too
        long for any of them."""
        name = folder.name
        marker = f"<!-- sdlc:{name} -->"
        files = sorted(folder.glob("*.md"), key=lambda p: (ARTIFACT_ORDER.get(p.name, 9), p.name))
        texts = {p.name: p.read_text(encoding="utf-8") for p in files}''', '''# The line after a dropped change's marker on its issue (590 R13): how far it got and the proposed
    # intents it opened, what a drop made with no commit keeps nowhere else. Core's, never the
    # template's, so a host's `issue.md` can't lose it.
    DROP_LINE_RE = re.compile(r"^<!-- sdlc:dropped reached=(\\S+) proposed=(\\S+) -->\\s*$")
    PROPOSED_ID_RE = re.compile(r"^I\\d+$")


    def drop_line(rec: dict, intent: str) -> str | None:
        """A dropped change's line for its issue, from its intent's `dropped_at:` (one of `REACHED`,
        else `unknown`) and the `I<n>` ids on its `proposed:`; None for any other change."""
        if rec.get("stage") != "dropped":
            return None
        reached = (frontmatter_list(intent, "dropped_at") or [""])[0]
        reached = reached if reached in REACHED else "unknown"
        proposed = [p for p in rec.get("proposed") or [] if PROPOSED_ID_RE.match(str(p))]
        return f"<!-- sdlc:dropped reached={reached} proposed={','.join(proposed) or '-'} -->"


    def issue_drop(issue: dict) -> dict | None:
        """A change dropped with no commit, as retro counts one (590 R14), from its closed issue
        (the tracker's `dropped_issues()`): None unless it was closed as not planned and its body's
        first line is a change's marker. Its `tier` from its `tier: N` label, `created`,
        `drop_date`, `drop_at` and `days_open` from its times, `dropped_at` and `proposed` from
        `drop_line()`'s line (`unknown` and [] without it, every value checked again), the `reason`
        under its intent's `Dropped`, in the body or the comment it overflowed to, and no `metrics`
        or `sha`: what those hold lives on a `Drop` commit. Issue text is untrusted: nothing else is
        read from it."""
        if str(issue.get("stateReason") or "").upper() != "NOT_PLANNED":
            return None
        lines = (issue.get("body") or "").replace("\\r\\n", "\\n").split("\\n")
        m = re.match(r"^<!-- sdlc:(\\S+) -->\\s*$", lines[0])
        if not m or not DIR_RE.match(m.group(1)):
            return None
        name = m.group(1)
        said = DROP_LINE_RE.match(lines[1]) if len(lines) > 1 else None
        reached = said.group(1) if said and said.group(1) in REACHED else "unknown"
        proposed = [p for p in (said.group(2) if said else "").split(",") if PROPOSED_ID_RE.match(p)]
        tiers = [lb.get("name", "")[len("tier: "):] for lb in issue.get("labels") or []
                 if str(lb.get("name", "")).startswith("tier: ")]  # fmt: skip
        created = str(issue.get("createdAt") or "")[:10]
        drop_at = str(issue.get("closedAt") or "")
        texts = [issue.get("body") or "", *(
            c.get("body") or "" for c in issue.get("comments") or []
            if (c.get("body") or "").startswith(f"<!-- sdlc:{name}:intent.md -->")
        )]  # fmt: skip
        m = DIR_RE.match(name)
        return {
            "id": m.group(1), "slug": m.group(2), "name": name,
            "title": TITLE_ID_RE.sub("", str(issue.get("title") or "")),
            "tier": int(tiers[0]) if tiers and tiers[0].isdigit() else None,
            "created": created, "drop_date": drop_at[:10], "drop_at": drop_at,
            "days_open": _days_between(created, drop_at[:10]),
            "dropped_at": reached, "proposed": proposed,
            "reason": next((r for t in texts if (r := _dropped_reason(t))), ""),
            "metrics": None, "sha": None, "drop_sha": None, "source": "issue", "problems": [],
            "impact": "", "idea": "", "ideas": [], "fixes": [], "reworks": [],
        }  # fmt: skip


    def _dropped_reason(text: str) -> str:
        """The first paragraph under the `Dropped` heading of the `intent.md` block an issue's text
        holds (`_artifact_block()` demotes it to `####`), or ""."""
        inside, block, out = False, False, []
        for line in text.splitlines():
            if "<b>intent.md</b>" in line:
                block = True
            elif block and line.strip() == "</details>":
                break
            elif block and HEADING_RE.match(line):
                if inside:
                    break
                inside = line.lstrip("#").strip() == DROPPED
            elif inside and line.strip():
                out.append(line.strip())
            elif inside and out:
                break
        return " ".join(out)


    def render_issue(
        home: Path, folder: Path, rec: dict, branch: str | None, sha: str | None
    ) -> tuple[str, str, list[str]] | str:
        """(marker, body, comments): the change as its issue shows it, from the issue template, a
        dropped change's `drop_line()` right after its marker. The
        artifacts stay in the body, in order, while it fits; the rest become one comment each, headed
        with a marker of their own so a rerun can tell what it posted. Why not, when one alone is too
        long for any of them."""
        name = folder.name
        marker = f"<!-- sdlc:{name} -->"
        files = sorted(folder.glob("*.md"), key=lambda p: (ARTIFACT_ORDER.get(p.name, 9), p.name))
        texts = {p.name: p.read_text(encoding="utf-8") for p in files}
        dropped = drop_line(rec, texts.get("intent.md", ""))
        lead = f"{marker}\\n{dropped}" if dropped else marker''')
    rep('''        for key, value in {**values, "artifacts": artifacts}.items():
                body = body.replace("{{" + key + "}}", value)
            return f"{marker}\\n{body}"''', '''        for key, value in {**values, "artifacts": artifacts}.items():
                body = body.replace("{{" + key + "}}", value)
            return f"{lead}\\n{body}"''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_a_dropped_change_s_issue_carries_the_drop_line 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Output:
    1 passed in 0.68s

### Call 117

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_a_dropped_change_s_issue_carries_the_drop_line 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert '| Tier | Sta...n | Updated |' == '<!-- sdlc:dr...oposed=I3 -->'
    E

### Call 118

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py tests/test_register_github.py > /tmp/590-archive.log 2>&1; grep -E "FAILED|passed|failed" /tmp/590-archive.log | tail -15
Exit: none (it ran in the background)
Output:
    Command running in background with ID: be3bie2p5. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-590-retro-reads-the-issue-register/175b4bab-357c-4895-be20-cb1caef54921/tasks/be

### Call 119

Command:
    sed -n "$(grep -n '^def tracker(' scripts/sdlc.py | cut -d: -f1),+25p" scripts/sdlc.py
Exit: 0
Output:
        return _tracker_module(target).make(home, cfg)


    def _tracker_module(name: str):
        """`scripts/trackers/<name>.py`, loaded by path once."""
        mod = _TRACKERS.get(name)
        if mod is None:
            spec = importlib.util.spec_from_file_location(
                f"sdlc_tracker_{name}", TRACKER_DIR / f"{name}.py"
            )
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            _TRACKERS[name] = mod
        return mod


    def archive_unavailable(home: Path, cfg: dict) -> str | None:
        """Why close can't archive here, or None when it can. Reads no network."""
        target = cfg["archive"]["target"]
        if target == "none":

### Call 120

Command:
    grep -rn "DROPS_UNMEASURED\|DROPS_UNCOUNTED\|_unmeasured(" tests/ scripts/ | grep -v "^scripts/retro.py:1[0-9][0-9]:" | head; sed -n "$(grep -n '^def process_views' scripts/retro.py | cut -d: -f1),+40p" scripts/retro.py | grep -n "dropped" 
Exit: 0
Output:
    tests/test_retro_hosts.py:287:def test_no_host_list_is_unmeasured(tmp_path: Path, monkeypatch, installs) -> None:
    tests/test_retro.py:8599:def test_the_rules_behind_stops_are_unmeasured(tmp_path: Path) -> None:
    tests/test_retro.py:8715:def test_no_snapshot_is_unmeasured(tmp_path: Path) -> None:
    tests/test_tune.py:394:def test_what_no_record_holds_is_unmeasured(tmp_path: Path, capsys) -> None:
    tests/test_surface.py:459:def test_a_supervised_skills_calls_are_unmeasured(tmp_path: Path, monkeypatch) -> None:
    tests/test_surface.py:507:def test_a_command_whose_recorded_callers_never_ran_is_unmeasured(
    tests/test_surface.py:568:def test_the_share_leaves_out_the_unmeasured(tmp_path: Path) -> None:
    scripts/retro.py:4014:            + (DROPS_UNCOUNTED if DROPS_UNMEASURED in (figures.get("unmeasured") or []) else "")
    scripts/retro.py:4413:        "unmeasured": _unmeasured(cfg),
    2:    changes: list[dict], dropped: list[dict], rework: list[dict], questions: list[dict],

### Call 121

Command:
    grep -rn "changes dropped\|is on its closed issue\|land = \"pr\"" tests/test_retro.py tests/test_record_pull_request.py | head -8; sed -n "$(grep -n '^def process_views' scripts/retro.py | cut -d: -f1),+140p" scripts/retro.py | grep -n "dropped\|drop_" | head
Exit: 0
Output:
    tests/test_record_pull_request.py:2:issue alone (554): `[git] land = "pr"`. The remote, the fake `gh` and the merges GitHub makes are
    tests/test_record_pull_request.py:411:    _write(root, ".sdlc/config.toml", '[git]\nland = "pr"\n')
    tests/test_record_pull_request.py:1236:    assert out["dropped"] == [] and "changes dropped" in [u["signal"] for u in out["unmeasured"]]
    tests/test_record_pull_request.py:1241:    assert "changes dropped" not in [u["signal"] for u in _reads(root)["unmeasured"]]
    2:    changes: list[dict], dropped: list[dict], rework: list[dict], questions: list[dict],
    42:            "dropped": len(dropped),

### Call 122

Command:
    sed -n 1205,1245p tests/test_record_pull_request.py; grep -n "^GITHUB\|^PR =" tests/test_pull_request.py
Exit: 0
Output:
        text = "---\nid: 002\nslug: again\nstage: intent\ntier: 1\nreworks: 001\n---\n\n# 002 — Again\n"
        (folder / "intent.md").write_text(text, encoding="utf-8")
        problems = sdlc.analyze(root)["problems"]
        assert not [p for p in problems if p["kind"] == "reworks"], problems
        later = [{"name": "002-again", "reworks": ["001"], "close_date": "2026-12-10", "metrics": {}}]
        links, _, unknown = sdlc.retro._rework(root, "main", later, {}, {"002-again": ""})
        assert unknown == [] and links[0]["reworks"] == branch and links[0]["dropped"] is True
        out = _reads(root)
        assert out["dropped"] == [] and "changes dropped" in [u["signal"] for u in out["unmeasured"]]
        cfg = sdlc.load_config(root)[0]
        assert "isn't in that count" in sdlc.retro.retro_report(root, cfg, DAY)
        _write(root, ".sdlc/config.toml", LOCAL)
        _git(root, "commit", "-qam", "Back to local")
        assert "changes dropped" not in [u["signal"] for u in _reads(root)["unmeasured"]]


    # ---------------------------------------------------------------- the retrospective's window

    32:GITHUB = '[archive]\ntarget = "github"\n'
    33:PR = GITHUB + '[git]\nland = "pr"\n'

### Call 123

Command:
    grep -n "^def fake\|^def remote\|^def _reads\|^def _dropped_whole" -A14 tests/test_pull_request.py tests/test_record_pull_request.py | head -70
Exit: 0
Output:
    tests/test_record_pull_request.py-1206-    """R23: its branch on the remote isn't listed as open, and checking it out is refused, naming
    tests/test_record_pull_request.py-1207-    the ref and the way back; another clone's list still has it."""
    tests/test_record_pull_request.py-1208-    root, branch = _dropped_whole(tmp_path, capsys, monkeypatch)
    tests/test_record_pull_request.py-1209-    cfg = sdlc.load_config(root)[0]
    --
    tests/test_record_pull_request.py:1261:def _reads(root: Path) -> dict:
    tests/test_record_pull_request.py-1262-    return sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    tests/test_record_pull_request.py-1263-
    tests/test_record_pull_request.py-1264-
    tests/test_record_pull_request.py-1265-def _waited(tmp_path: Path) -> tuple[Path, str]:
    tests/test_record_pull_request.py-1266-    """A retrospective counted after 001 and merged after 002 landed: the repo, and what it counted
    tests/test_record_pull_request.py-1267-    to. 003 landed since."""
    tests/test_record_pull_request.py-1268-    root = rt._repo(tmp_path)
    tests/test_record_pull_request.py-1269-    rt._close(root, "001-before", closed="2026-10-02")
    tests/test_record_pull_request.py-1270-    counted = _git(root, "rev-parse", "HEAD")
    tests/test_record_pull_request.py-1271-    rt._close(root, "002-meanwhile", closed="2026-10-11")
    tests/test_record_pull_request.py-1272-    _git(root, "tag", "v0.2.0")
    tests/test_record_pull_request.py-1273-    _retrospective(root, "2026-10-10", counted)
    tests/test_record_pull_request.py-1274-    rt._close(root, "003-after", closed="2026-10-12")
    tests/test_record_pull_request.py-1275-    return root, counted

### Call 124

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, (path, old)
            s = s.replace(old, new)
        p.write_text(s)

    edit("tests/conftest.py", [
    ('''    if "comments" in out:
            out["comments"] = i.get("comments") or []
        return out
    ''', '''    if "comments" in out:
            out["comments"] = i.get("comments") or []
        if "stateReason" in out:
            # As GitHub words why an issue closed (590).
            out["stateReason"] = {"not planned": "NOT_PLANNED", "completed": "COMPLETED"}.get(
                i.get("reason"), i.get("stateReason"))
        return out
    '''),
    ('''    every_state = "--state" not in args or args[args.index("--state") + 1] == "all"
        found = [i for i in st["issues"] if every_state or i["state"] == "OPEN"]''',
    '''    wanted = args[args.index("--state") + 1] if "--state" in args else "all"
        found = [i for i in st["issues"] if wanted == "all" or i["state"] == wanted.upper()]'''),
    ])

    edit("scripts/trackers/github.py", [
    ('''    ISSUE_URL_RE = re.compile(r"/issues/(\\d+)$")
    ''', '''    ISSUE_URL_RE = re.compile(r"/issues/(\\d+)$")
        DROPPED_FIELDS = "number,title,body,labels,stateReason,createdAt,closedAt,comments"

        def dropped_issues(self, limit: int = 1000) -> tuple[list[dict] | None, str | None]:
            """The closed issues labelled `sdlc` and `stage: dropped`, a change's dropped without a
            commit among them (590 R14), as `gh` gives them: their `number`, `title`, `body`, `labels`,
            `stateReason`, `createdAt`, `closedAt` and `comments`; (issues, None), or (None, why).
            Core decides which is a drop."""
            try:
                out = self._gh(
                    "issue", "list", "--state", "closed", "--label", ARCHIVE_LABEL,
                    "--label", "stage: dropped", "--json", self.DROPPED_FIELDS,
                    "--limit", str(limit),
                )  # fmt: skip
            except OSError as e:
                return None, f"gh issue list failed: {e}"
            if out.returncode != 0:
                return None, out.stderr.strip() or "gh issue list failed"
            try:
                items = json.loads(out.stdout or "[]")
            except json.JSONDecodeError:
                return None, "gh issue list didn't parse"
            return [i for i in items if isinstance(i, dict)], None
    '''),
    ])
    EOF
    grep -n "def _records_at" -A6 scripts/retro.py | head -8
Exit: 0
Output:
    1342:def _records_at(home: Path, rec: dict):
    1343-    """`show` and `listing` over a closed change's folder at its own commit, as
    1344-    `run_records` takes them: `show(rel)` the file `<folder>/<rel>`, or None; `listing(rel)`
    1345-    every path under `<folder>/<rel>`, one a line, relative to the folder."""
    1346-    sha, folder = rec["sha"], f"{sdlc.work_rel(home)}/{rec['name']}"
    1347-
    1348-    def show(rel: str) -> str | None:

### Call 125

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py"); s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)

    rep('''def _unmeasured(cfg: dict) -> list[dict]:
        """`UNMEASURED`, with the drops a repo landing through pull requests can't show: read from
        `cfg`, as every other key the retrospective reads, since it only words a figure, and a read of
        the base branch's own config would ask git again for what `load_config()` already asked."""
        return [*UNMEASURED, *([DROPS_UNMEASURED] if cfg["git"]["land"] == "pr" else [])]''',
    '''def _unmeasured(cfg: dict, drops_why: str | None = "") -> list[dict]:
        """`UNMEASURED`, with the drops a repo landing through pull requests can't show while their
        issues couldn't be read (`drops_why`, 590 R16; None when they were): read from `cfg`, as
        every other key the retrospective reads, since it only words a figure, and a read of the base
        branch's own config would ask git again for what `load_config()` already asked."""
        unread = cfg["git"]["land"] == "pr" and drops_why is not None
        return [*UNMEASURED, *([DROPS_UNMEASURED] if unread else [])]''')

    rep('''        spans, switched = _spans(home, cfg, since)
            issues = [s for s in spans if s["backend"] == "issues"]
            out = {"spans": spans, "switched": switched, "issues": issues, "marks": None, "why": None}''',
    '''        spans, switched = _spans(home, cfg, since)
            issues = [s for s in spans if s["backend"] == "issues"]
            out = {"spans": spans, "switched": switched, "issues": issues, "marks": None, "why": None,
                   "drops": [], "drops_why": None}  # fmt: skip
            if since:
                start = sdlc.window_start(since)
                out["edge"] = since.get("counted_at") or sdlc._git(
                    home, "show", "-s", "--format=%cI", start
                )
            if cfg["git"]["land"] == "pr":
                out["drops"], out["drops_why"] = _issue_drops(home, cfg)''')

    rep('''    """Where the register was in the window and what happened to it there (590): the one place
        the retrospective asks, read once a command (`_once()`). `spans` and `switched` (`_spans()`);
        `issues`, the spans on issues; `marks`, `register_github.history()` read once from the first
        issues span's start, or None with `why` it couldn't be (a span whose config can't stand, or
        GitHub unreadable). A file register with no issues span reads nothing from GitHub."""''',
    '''    """Where the register was in the window and what happened to it there (590): the one place
        the retrospective asks, read once a command (`_once()`). `spans` and `switched` (`_spans()`);
        `issues`, the spans on issues; `marks`, `register_github.history()` read once from the first
        issues span's start, or None with `why` it couldn't be (a span whose config can't stand, or
        GitHub unreadable); `edge`, the window's start as an instant; and, where `[git] land` is
        `"pr"`, `drops`, every change dropped with no commit (`_issue_drops()`, R14), or [] with
        `drops_why`. A file register landing locally reads nothing from GitHub (R2)."""''')

    rep('''def register_view(home: Path, cfg: dict, since: dict | None, today: date) -> dict:''',
    '''def _issue_drops(home: Path, cfg: dict) -> tuple[list[dict], str | None]:
        """Every change dropped through a pull request (590 R14): each closed issue the tracker's
        `dropped_issues()` lists that `sdlc.issue_drop()` reads as one (closed as not planned, its
        body opening with a change's marker) and no `Drop` commit on the base branch records, which
        counts it already; ([], why) when the issues can't be read."""
        found = sdlc.tracker(home, cfg)
        lister = getattr(found, "dropped_issues", None)
        if lister is None:
            return [], "a drop through a pull request is on its GitHub issue, and no GitHub tracker is set"
        if away := found.unavailable():
            return [], f"GitHub can't be reached from here: {away}"
        issues, why = lister()
        if issues is None:
            return [], f"GitHub couldn't be read: {why}"
        committed = {d["name"] for d in sdlc.dropped_changes(home, None, cfg["git"]["base"])}
        drops = [d for d in map(sdlc.issue_drop, issues) if d and d["name"] not in committed]
        return sorted(drops, key=lambda d: d["drop_at"]), None


    def _issue_dropped(home: Path, cfg: dict, since: dict | None, every: bool = False) -> list[dict]:
        """The changes dropped through a pull request after the window's start (all of them with
        `every`), each a copy, so a reader may change its own (R15)."""
        reading = _register_history(home, cfg, since)
        edge = None if every else _when_of(reading.get("edge"))
        return [
            {**d, "problems": list(d["problems"])}
            for d in reading["drops"]
            if edge is None or ((when := _when_of(d["drop_at"])) is not None and when > edge)
        ]


    def register_view(home: Path, cfg: dict, since: dict | None, today: date) -> dict:''')

    # _records_at: no git with a missing sha
    rep('''    sha, folder = rec["sha"], f"{sdlc.work_rel(home)}/{rec['name']}"

        def show(rel: str) -> str | None:
            return sdlc._git(home, "show", f"{sha}:{folder}/{rel}")

        def listing(rel: str) -> str:
            listed = sdlc._git(home, "ls-tree", "-r", "--name-only", sha, f"{folder}/{rel}") or ""''',
    '''    sha, folder = rec["sha"], f"{sdlc.work_rel(home)}/{rec['name']}"

        def show(rel: str) -> str | None:
            # A change dropped through a pull request has no commit here (590 R15): nothing to read.
            return sdlc._git(home, "show", f"{sha}:{folder}/{rel}") if sha else None

        def listing(rel: str) -> str:
            if not sha:
                return ""
            listed = sdlc._git(home, "ls-tree", "-r", "--name-only", sha, f"{folder}/{rel}") or ""''')

    rep('''    if not c["rows"]:
            factory = (c["rec"].get("metrics") or {}).get("mode") == "factory"''',
    '''    if c["rec"].get("source") == "issue":
            return "dropped through a pull request: unrecorded"
        if not c["rows"]:
            factory = (c["rec"].get("metrics") or {}).get("mode") == "factory"''')

    # report_figures: the window's drops and rework
    rep('''    dropped = sdlc.dropped_changes(home, start, trunk)
        autonomy, unread = _autonomy(home, changes)''',
    '''    dropped = sdlc.dropped_changes(home, start, trunk)
        # And those dropped through a pull request, which no commit records (590 R14).
        if issued := _issue_dropped(home, cfg, since):
            dropped = sorted([*dropped, *issued], key=lambda d: _when_of(d["drop_at"]) or _NEVER)
        autonomy, unread = _autonomy(home, changes)''')
    rep('''    rework, questions, unnamed = _rework(home, trunk, changes, bases, diffs)''',
    '''    rework, questions, unnamed = _rework(
            home, trunk, changes, bases, diffs, _issue_dropped(home, cfg, since, every=True)
        )''')
    rep('''        "unmeasured": _unmeasured(cfg),''',
    '''        "unmeasured": _unmeasured(cfg, _register_history(home, cfg, since)["drops_why"]),''')

    # _rework
    rep('''    bases: dict[str, str | None],
        diffs: dict[str, str],
    ) -> tuple[list[dict], list[dict], list[str]]:
        """Retro's rework, from what people declared, and the questions blame raises beside it.''',
    '''    bases: dict[str, str | None],
        diffs: dict[str, str],
        issued: list[dict] | None = None,
    ) -> tuple[list[dict], list[dict], list[str]]:
        """Retro's rework, from what people declared, and the questions blame raises beside it.''')
    rep('''    gone |= {d["name"]: d["drop_date"] for d in sdlc.dropped_changes(home, None, trunk)}''',
    '''    gone |= {d["name"]: d["drop_date"] for d in sdlc.dropped_changes(home, None, trunk)}
        # And each dropped through a pull request, read from its issue (590 R15).
        gone |= {d["name"]: d["drop_date"] for d in issued or []}''')
    rep('''    Questions are never counted: a planned follow-up replacing a first draft isn't a fix. Each id
        naming no change is a problem. `diffs` is `_diffs()`'s, read once for `_spend()` too."""''',
    '''    Questions are never counted: a planned follow-up replacing a first draft isn't a fix. Each id
        naming no change is a problem. `diffs` is `_diffs()`'s, read once for `_spend()` too, and
        `issued` the changes dropped through a pull request (`_issue_dropped()`)."""''')

    # retro(): dropped branch size
    rep('''    for rec in dropped:
            problems += rec.pop("problems")
            # What the dropped branch touched: its tip against where it left the base.
            fork = sdlc._git(home, "merge-base", f"{rec['drop_sha']}^1", f"{rec['drop_sha']}^2")''',
    '''    for rec in dropped:
            problems += rec.pop("problems")
            if not rec.get("drop_sha"):
                rec["files"] = None  # dropped through a pull request: no commit here to size (R15)
                continue
            # What the dropped branch touched: its tip against where it left the base.
            fork = sdlc._git(home, "merge-base", f"{rec['drop_sha']}^1", f"{rec['drop_sha']}^2")''')

    # _intent_follow
    rep('''    dropped = [
            *sdlc.dropped_changes(home, sdlc.window_start(since), trunk),
            *(r for r in opened if r["stage"] == "dropped"),
        ]''', '''    dropped = [
            *sdlc.dropped_changes(home, sdlc.window_start(since), trunk),
            *_issue_dropped(home, cfg, since),
            *(r for r in opened if r["stage"] == "dropped"),
        ]''')

    rep('''# ---------------------------------------------------------------- the register's history (590)
    ''', '''# ---------------------------------------------------------------- the register's history (590)

    # What sorts before any time: a drop whose time won't parse.
    _NEVER = datetime.min.replace(tzinfo=timezone.utc)
    ''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check scripts/retro.py 2>&1 | tail -5
Exit: 0
Output:
    697 |         return [], f"GitHub can't be reached from here: {away}"
        |

    Found 4 errors.
    [*] 3 fixable with `--fix`.

### Call 126

Command:
    uv run --group dev ruff check scripts/ tests/ 2>&1 | grep -E "^[A-Z]+[0-9]+|-->" | head -20
Exit: 0
Output:
    UP017 [*] Use `datetime.UTC` alias
       --> scripts/retro.py:470:38
    UP017 [*] Use `datetime.UTC` alias
       --> scripts/retro.py:493:57
    UP017 [*] Use `datetime.UTC` alias
       --> scripts/retro.py:571:28
    E501 Line too long (103 > 100)
       --> scripts/retro.py:695:101
    E501 Line too long (101 > 100)
        --> tests/test_retro.py:8877:101
    E501 Line too long (103 > 100)
        --> tests/test_retro.py:9069:101

### Call 127

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py"); s = p.read_text()
    s = s.replace("from datetime import date, datetime, timedelta, timezone", "from datetime import UTC, date, datetime, timedelta")
    s = s.replace("tzinfo=timezone.utc", "tzinfo=UTC").replace("astimezone(timezone.utc)", "astimezone(UTC)")
    assert "timezone" not in s.split("def ")[0] or True
    old = '''        return [], "a drop through a pull request is on its GitHub issue, and no GitHub tracker is set"'''
    new = '''        return [], (
                "a drop through a pull request is on its GitHub issue, and no GitHub tracker is set"
            )'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "timezone" scripts/retro.py; sed -n 8877p tests/test_retro.py; sed -n 9069p tests/test_retro.py
Exit: 0
Output:
    571:    return when.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ") if when else None
    # ---------------------------------------------------------------- the issue register's history (590)
    MILESTONE = "# Direction\n\n## Goals\n\n- G1. Drafts\n\n## Milestones\n\n### M1. Print\n\nGroups: {}\n"

### Call 128

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py"); s = p.read_text()
    s = s.replace("# ---------------------------------------------------------------- the issue register's history (590)",
                  "# ------------------------------------------------------------ the issue register's history (590)")
    s = s.replace('''MILESTONE = "# Direction\\n\\n## Goals\\n\\n- G1. Drafts\\n\\n## Milestones\\n\\n### M1. Print\\n\\nGroups: {}\\n"''',
    '''MILESTONE = (
        "# Direction\\n\\n## Goals\\n\\n- G1. Drafts\\n\\n## Milestones\\n\\n### M1. Print\\n\\nGroups: {}\\n"
    )''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check scripts/ tests/ 2>&1 | tail -2; grep -E "FAILED|passed|failed" /tmp/590-archive.log | tail
Exit: 0
Output:
    All checks passed!

### Call 129

Command:
    grep -n "## Proposed intents" tests/test_retro.py | head -3; grep -n "def _proposals\|def _intents_doc" -A20 tests/test_retro.py | head -40
Exit: 0
Output:
    1605:        ("## Proposed intents\n\n- I2. Something else\n",
    1608:        ("## Proposed intents\n\n- ~~I1. Keep drafts~~ Done: 052-keep-drafts\n", None),
    1609:        ("## Proposed intents\n\n- I1. Keep drafts\n", None),

### Call 130

Command:
    grep -n "proposed=\"\[I\|proposed=\"I" tests/test_retro.py | head -5; sed -n "$(grep -n 'def test_a_proposed_intent_a_dropped' tests/test_retro.py | cut -d: -f1),+25p" tests/test_retro.py
Exit: 1
Output:
    3971:    _close(root, "001-keep-drafts", proposed="[I1]", closed="2026-10-12")
    3972:    _drop(root, "002-share-drafts", proposed="[I3]", dropped="2026-10-13")
    3975:    _open_change(root, "003-open-drafts", "Open drafts", proposed="[I2, I9]")
    4003:    _close(root, "001-named-twice", proposed="[I1]", closed="2026-10-12")
    4004:    _drop(root, "002-also-named", proposed="[I1]", dropped="2026-10-13")
    sed: 1: ",+25p
    ": invalid command code ,

### Call 131

Command:
    sed -n 3945,3995p tests/test_retro.py
Exit: 0
Output:
        intents = _retro(root)["follow_through"]["intents"]
        assert [(r["id"], r["verdict"], r.get("change")) for r in intents["rows"]] == [
            ("I1", "done", "001-keep-drafts"),
            ("I2", "done", "003-open-drafts"),
            ("I3", "dropped", "002-share-drafts"),
            ("I4", "done", None),
            ("I5", "dropped", None),
            ("I6", "dropped", None),
            ("I7", "vanished", None),
            ("I8", "carried", None),
        ]
        assert intents["rows"][0]["title"] == "Closed by a change"
        assert {k: intents[k] for k in ("n", "done", "dropped", "carried", "vanished")} == {
            "n": 8, "done": 3, "dropped": 3, "carried": 1, "vanished": 1,
        }  # fmt: skip


    def test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop(tmp_path: Path) -> None:
        """341 R5's order: a built change naming the proposal is `done` whatever a dropped change or
        the doc now says; an open change at `stage: dropped` reads as dropped (D2); a change that

### Call 132

Command:
    grep -n "^def _retrospective" -A14 tests/test_retro.py | head -16
Exit: 0
Output:
    3704:def _retrospective(root: Path, day: str, direction: str, register: str | None = None) -> None:
    3705-    """A `Retrospective` commit holding the direction doc and, when given, the register, as
    3706-    `retro-commit` writes them."""
    3707-    (root / ".sdlc").mkdir(exist_ok=True)
    3708-    (root / ".sdlc" / "DIRECTION.md").write_text(direction, encoding="utf-8")
    3709-    if register is not None:
    3710-        (root / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
    3711-        (root / ".sdlc" / "work" / "inbox.md").write_text(register, encoding="utf-8")
    3712-    _git(root, "add", "-A")
    3713-    _git(root, "commit", "-q", "-m", f"Retrospective {day}")
    3714-
    3715-
    3716-def _seed(sid: str, title: str) -> str:
    3717-    return f"## [{sid}] [idea] {title}\n\nWhy.\n\n"
    3718-

### Call 133

Command:
    cat >> tests/test_retro.py <<'EOF'


    def _dropped_issue(name: str, n: int, created: str, closed: str, reason: str = "not planned",
                       line: str = "<!-- sdlc:dropped reached=build proposed=I2 -->") -> dict:
        """The issue of change `name`, dropped with no commit, as close's archive leaves it."""
        import issue_history as h

        body = (
            f"<!-- sdlc:{name} -->\n{line}\n| Tier | Stage |\n\n<details>\n<summary><b>intent.md"
            "</b> — Problem · Dropped</summary>\n\n#### Problem\n\nX.\n\n#### Dropped\n\nNobody "
            "wanted it.\n\nMore.\n\n</details>\n"
        )
        return h.issue(n, name.split("-", 1)[1], ["sdlc", "tier: 2", "stage: dropped"], [], body,
                       "CLOSED", reason, h.at(created), h.at(closed))  # fmt: skip


    def _pr_drops(tmp_path: Path) -> Path:
        """Changes landing through pull requests from 2026-11-01, a retrospective that day proposing
        I2, then 002 dropped with a `Drop` commit and 001 through its pull request (its issue alone),
        004 reworking 001; on GitHub, 002's issue too, an issue closed as completed, and one with no
        change's marker."""
        import issue_history as h

        root = h.repo(tmp_path, h.ON_FILE.replace("push = []\n", 'push = []\nland = "pr"\n'))
        (root / ".sdlc" / "DIRECTION.md").write_text(
            "# Direction\n\n## Proposed intents\n\n- I2. Print drafts\n", encoding="utf-8"
        )
        h.git(root, "add", "-A")
        h.git(root, "commit", "-q", "-m", "Retrospective 2026-11-01", when="2026-11-01")
        _drop(root, "002-draft-sync", created="2026-11-02", dropped="2026-11-03")
        _close(root, "004-print-again", reworks="[001]", created="2026-11-06", closed="2026-11-07")
        stray = _dropped_issue("005-other", 5, "2026-11-02", "2026-11-04")
        stray["body"] = stray["body"].split("\n", 1)[1]
        h.seed(tmp_path, [
            _dropped_issue("001-print-drafts", 1, "2026-11-02", "2026-11-05"),
            _dropped_issue("002-draft-sync", 2, "2026-11-02", "2026-11-03"),
            _dropped_issue("003-done-drafts", 3, "2026-11-02", "2026-11-04", "completed"),
            stray,
        ])  # fmt: skip
        return root


    def test_drops_through_a_pull_request_are_read_from_issues(tmp_path: Path, gh) -> None:
        """590 R14: where changes land through pull requests, a drop with no commit is read from its
        issue, closed as not planned with a change's marker, once even when a `Drop` commit records
        it too; one closed as completed, or with no marker, isn't one."""
        root = _pr_drops(tmp_path)
        out = _retro(root)
        assert [d["name"] for d in out["dropped"]] == ["002-draft-sync", "001-print-drafts"]
        issued = out["dropped"][1]
        assert {k: issued[k] for k in ("tier", "created", "drop_date", "days_open", "dropped_at",
                                       "proposed", "reason", "metrics", "sha", "source",
                                       "files")} == {
            "tier": 2, "created": "2026-11-02", "drop_date": "2026-11-05", "days_open": 3,
            "dropped_at": "build", "proposed": ["I2"], "reason": "Nobody wanted it.",
            "metrics": None, "sha": None, "source": "issue", "files": None,
        }  # fmt: skip
        assert out["dropped_at_counts"] == {"build": 2}


    def test_an_issue_drop_reaches_every_reader(tmp_path: Path, gh) -> None:
        """590 R15: a drop read from its issue is counted unrecorded, never at no cost; the proposal it
        opened reads `dropped`; and a `reworks:` line naming it is no problem."""
        root = _pr_drops(tmp_path)
        out = _retro(root)
        assert out["dropped_cost"]["captured"] == 0 and out["dropped_cost"]["uncaptured"] == 2
        assert out["cost"]["waste"]["missing_because"]["dropped through a pull request: unrecorded"] == 1
        (row,) = out["follow_through"]["intents"]["rows"]
        assert (row["verdict"], row["change"]) == ("dropped", "001-print-drafts")
        (link,) = out["rework"]
        assert (link["reworks"], link["dropped"]) == ("001-print-drafts", True)
        assert not [p for p in out["problems"] if "001" in p], out["problems"]


    def test_drops_unmeasured_only_when_unread(tmp_path: Path, gh, monkeypatch) -> None:
        """590 R16: once the drops' issues are read, neither the data nor the report says drops
        through a pull request are uncounted; while they can't be, both do."""
        root = _pr_drops(tmp_path)
        cfg = sdlc.load_config(root)[0]
        day = date(2026, 11, 24)
        assert sdlc.retro.DROPS_UNMEASURED not in sdlc.retro.retro(root, cfg, day)["unmeasured"]
        assert "isn't in that count" not in sdlc.retro.retro_report(root, cfg, day)
        monkeypatch.setenv("FAKE_GH_FAIL", "list")
        out = sdlc.retro.retro(root, cfg, day)
        assert sdlc.retro.DROPS_UNMEASURED in out["unmeasured"]
        assert [d["name"] for d in out["dropped"]] == ["002-draft-sync"]
        assert "isn't in that count" in sdlc.retro.retro_report(root, cfg, day)
    EOF
    uv run --group dev ruff check tests/test_retro.py | tail -3; uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "pull_request_are_read or reaches_every_reader or only_when_unread" 2>&1 | grep -E "^E   |passed|failed" | head -8
Exit: 0
Output:
         |

    Found 1 error.
    3 passed, 442 deselected in 4.13s

### Call 134

Command:
    uv run --group dev ruff check tests/test_retro.py 2>&1 | grep -E "^[A-Z]|-->"
Exit: 0
Output:
    E501 Line too long (101 > 100)
        --> tests/test_retro.py:9180:101
    Found 1 error.

### Call 135

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_drops_through_a_pull_request_are_read_from_issues 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert ['002-draft-s...print-drafts'] == ['002-draft-s...print-drafts']
    E

### Call 136

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_an_issue_drop_reaches_every_reader 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       ValueError: not enough values to unpack (expected 1, got 0)
    1 failed in 1.59s

### Call 137

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_an_issue_drop_reaches_every_reader 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: assert [] == [('001-print-drafts', True)]
    E

### Call 138

Command:
    grep -E "FAILED|passed|failed" /tmp/590-archive.log | tail -8
Exit: 0
Output:
    245 passed in 164.08s (0:02:44)

### Call 139

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_drops_unmeasured_only_when_unread 2>&1 | grep -E "^E   |passed|failed" | head -2
Exit: 0
Output:
    E       assert {'signal': 'changes dropped', 'needs': "a reader of each issue's own events: where changes land through a pull request a drop is on its closed issue alone"} not in [{'signal': 'findings caught at ship vs. found later', 'needs
    E        +  where {'signal': 'changes dropped', 'needs': "a reader of each issue's own events: where changes land through a pull request a drop is on its closed issue alone"} = <module 'sdlc_retro' from '<home>/<term>/s

### Call 140

Command:
    grep -n "DROPS_UNMEASURED = {" -A6 scripts/retro.py
Exit: 0
Output:
    151:DROPS_UNMEASURED = {
    152-    "signal": "changes dropped",
    153-    "needs": "a reader of each issue's own events: where changes land through a pull request a "
    154-    "drop is on its closed issue alone",
    155-}
    156-
    157-

### Call 141

Command:
    sed -n 145,163p scripts/retro.py
Exit: 0
Output:
        },
    ]


    # Added where `[git] land` is `"pr"` on the base branch: a drop there makes no commit (554), and a
    # ref in one clone would give another other figures.
    DROPS_UNMEASURED = {
        "signal": "changes dropped",
        "needs": "a reader of each issue's own events: where changes land through a pull request a "
        "drop is on its closed issue alone",
    }


    # The report's own word for it, right after the drops it did count.
    DROPS_UNCOUNTED = (
        " A drop made while changes land through a pull request is on its closed issue alone, and "
        "isn't in that count."
    )

### Call 142

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py"); s = p.read_text()
    old = '''# Added where `[git] land` is `"pr"` on the base branch: a drop there makes no commit (554), and a
    # ref in one clone would give another other figures.
    DROPS_UNMEASURED = {
        "signal": "changes dropped",
        "needs": "a reader of each issue's own events: where changes land through a pull request a "
        "drop is on its closed issue alone",
    }


    # The report's own word for it, right after the drops it did count.
    DROPS_UNCOUNTED = (
        " A drop made while changes land through a pull request is on its closed issue alone, and "
        "isn't in that count."
    )'''
    new = '''# Added where `[git] land` is `"pr"` on the base branch while the drops' issues couldn't be read
    # (590 R16): a drop there makes no commit (554), and a ref in one clone would give another other
    # figures, so its closed issue is its one record (`_issue_drops()`).
    DROPS_UNMEASURED = {
        "signal": "changes dropped",
        "needs": "the changes' GitHub issues, read: where changes land through a pull request a drop "
        "is on its closed issue alone",
    }


    # The report's own word for it, right after the drops it did count.
    DROPS_UNCOUNTED = (
        " A drop made while changes land through a pull request is on its closed issue alone, which "
        "GitHub didn't answer for, and isn't in that count."
    )'''
    assert old in s; s = s.replace(old, new); p.write_text(s)
    EOF
    grep -rn "a reader of each issue's own events" docs/ README.md scripts/ tests/ AGENTS.md | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 143

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_record_pull_request.py::test_a_reworks_line_may_name_a_kept_drop 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert ([{'id': '001'...'thing', ...}] == []
    E
    E         Left contains one more item: {'id': '001', 'slug': 'thing', 'name': '001-thing', 'title': 'thing', ...}
    E         Use -v to get more diff)

### Call 144

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_record_pull_request.py::test_a_reworks_line_may_name_a_kept_drop 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    1 passed in 3.51s

### Call 145

Command:
    sed -n 1,60p tests/test_retro_hosts.py | head -80; grep -n "^def _\|^def test_" tests/test_retro_hosts.py | head -30
Exit: 0
Output:
    223:def _remote_close(host: Path, name: str, *, fetched: bool, remote: str = "origin") -> str:
    249:def _retro(root: Path) -> dict:
    253:def _dumped(value) -> str:
    261:def test_the_host_list_format(tmp_path: Path) -> None:
    276:def test_a_host_repo_never_reads_hosts(tmp_path: Path, installs) -> None:
    287:def test_no_host_list_is_unmeasured(tmp_path: Path, monkeypatch, installs) -> None:
    301:def test_host_reads_are_log_and_show_only(tmp_path: Path, monkeypatch) -> None:
    329:def test_a_fetched_host_is_read_at_its_remote(tmp_path: Path) -> None:
    345:def test_a_host_ahead_is_read_locally(tmp_path: Path) -> None:
    364:def test_the_report_says_where_hosts_were_read(tmp_path: Path) -> None:
    378:def test_an_unreadable_host_is_counted_not_fatal(tmp_path: Path, monkeypatch, capsys) -> None:
    411:def _listed(tmp_path: Path) -> tuple[Path, Path, Path]:
    420:def test_two_fixture_hosts_give_known_counts(tmp_path: Path) -> None:
    470:def test_older_trailers_are_unmeasured_not_zero(tmp_path: Path) -> None:
    482:def test_an_empty_list_reads_no_host_and_shows_no_zero(tmp_path: Path) -> None:
    494:def test_no_host_name_or_path_reaches_the_output(tmp_path: Path) -> None:
    512:def test_the_last_guard_drops_a_name_the_filter_missed() -> None:
    521:def test_host_figures_never_move_this_repos_figures(tmp_path: Path) -> None:
    546:def test_an_excluded_host_is_never_read(tmp_path: Path) -> None:
    563:def test_discovery_counts_unlisted_installs(tmp_path: Path, monkeypatch) -> None:

### Call 146

Command:
    sed -n 88,105p tests/test_retro_hosts.py; sed -n 206,260p tests/test_retro_hosts.py; sed -n 411,425p tests/test_retro_hosts.py; grep -n "def installs" -A10 tests/conftest.py tests/test_retro_hosts.py | head -14
Exit: 0
Output:
        return _own(tmp_path, "\n".join(lines) + "\n"), a, b


    def test_two_fixture_hosts_give_known_counts(tmp_path: Path) -> None:
        """R6: every count, over two hosts with known `Close`/`Drop` commits and trailers. 235 R14:
        a path under this repo's `.claude/worktrees/` is `own`, as the main checkout is."""
        root, _, _ = _listed(tmp_path)
        h = _retro(root)["hosts"]
        assert h["state"] == "read"
    tests/test_retro_hosts.py:237:def installs(monkeypatch) -> list:
    tests/test_retro_hosts.py-238-    """`claude plugin list` stubbed: no installs, and each call recorded."""
    tests/test_retro_hosts.py-239-    calls: list = []
    tests/test_retro_hosts.py-240-
    tests/test_retro_hosts.py-241-    def stub(home):
    tests/test_retro_hosts.py-242-        calls.append(home)
    tests/test_retro_hosts.py-243-        return [], None
    tests/test_retro_hosts.py-244-
    tests/test_retro_hosts.py-245-    monkeypatch.setattr(sdlc, "plugin_installs", stub)
    tests/test_retro_hosts.py-246-    return calls
    tests/test_retro_hosts.py-247-

### Call 147

Command:
    cat >> tests/test_retro_hosts.py <<'EOF'


    def test_hosts_name_drops_through_a_pull_request_unmeasured(tmp_path: Path, gh) -> None:
        """590 R17: what a host dropped through a pull request is on its GitHub issues, which the
        hosts' reading, by git alone, never asks: it is named unmeasured, and no `gh` call is made,
        though the host lands through pull requests on GitHub."""
        import issue_history as h

        host = _host(tmp_path, "pr-host")
        (host / ".sdlc").mkdir(exist_ok=True)
        (host / ".sdlc" / "config.toml").write_text(h.ON_ISSUES_PR, encoding="utf-8", newline="\n")
        _git(host, "add", "-A")
        _git(host, "commit", "-q", "-m", "Land through pull requests", when="2026-11-16T12:00:00")
        _git(host, "remote", "add", "origin", "https://github.com/o/r.git")
        root = _own(tmp_path, f"{host}\n")
        hosts = _retro(root)["hosts"]
        assert hosts["state"] == "read"
        signals = [u["signal"] for u in hosts["read"]["unmeasured"]]
        assert "the changes a host dropped through a pull request" in signals
        assert gh()["calls"] == []
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro_hosts.py::test_hosts_name_drops_through_a_pull_request_unmeasured 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Output:
    E       assert 'the changes a host dropped through a pull request' in ["friction in a host's sessions outside a change (refusals, prompts, errors)"]
    1 failed in 1.30s

### Call 148

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro_hosts.py 2>&1 | tail -2
Exit: 0
Output:
    ............................                                             [100%]
    28 passed in 17.90s

### Call 149

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro_hosts.py::test_hosts_name_drops_through_a_pull_request_unmeasured 2>&1 | grep -E "Error|passed|failed" | head -5
Exit: 0
Output:
    tests/test_retro_hosts.py:838: AssertionError
    1 failed in 3.74s

### Call 150

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro_hosts.py::test_hosts_name_drops_through_a_pull_request_unmeasured 2>&1 | tail -1; grep -n "HOSTS_UNMEASURED\|the changes a host dropped" -r docs README.md AGENTS.md scripts tests | head
Exit: 0
Output:
    1 passed in 1.39s
    scripts/retro.py:6535:HOSTS_UNMEASURED = [
    scripts/retro.py:6542:        "signal": "the changes a host dropped through a pull request",
    scripts/retro.py:6696:        HOST_NOTE, *(u[k] for u in HOSTS_UNMEASURED for k in ("signal", "needs")),
    scripts/retro.py:6972:            "unmeasured": HOSTS_UNMEASURED,
    tests/test_retro_hosts.py:838:    assert "the changes a host dropped through a pull request" in signals

### Call 151

Command:
    grep -n "^- \*\*R1[789]\|^- \*\*R2[01]\|^\*\*R1[89]\|R18\|R19\|R21" .sdlc/work/590-retro-reads-the-issue-register/spec.md | head -20
Exit: 0
Output:
    199:R18. **An unreadable GitHub is said, never zeroed.** When a GitHub reading fails (no `gh`, signed
    211:R19. **Read-only, read once, no names.** A retrospective sends GitHub reads alone. The fake `gh`'s
    223:R21. **The docs say it.** The change edits four docs:
    290:- **Retro is read-only but for its report.** It makes no GitHub write (R19) and writes no cache, so
    294:  missing data.** R15 and R18 are this rule applied to the new readings.

### Call 152

Command:
    sed -n 195,245p .sdlc/work/590-retro-reads-the-issue-register/spec.md
Exit: 0
Output:
    - `docs/REFERENCE.md` *A drop makes no commit* names R13's line;
    - `AGENTS.md` *Dropping* and *Retrospectives* say retro reads drops through a pull request back
      from their issues;
    - the `Sdlc-Seeds:` trailer is in REFERENCE.md beside `Sdlc-Counted`.

    The check is a `checks.md` section, `## The docs name the issue register's history`, which greps
    for each of these.

    ## Design

    **One reading per command.** `_register_history(home, cfg, since)` in `scripts/retro.py` is the one
    place the retrospective asks where the register was and what happened to it. It is memoised for
    the command in the same way `sdlc.git_memo()` is, cleared when the outermost `_memoised` call ends.
    So `bugs_retro()`, `_follow_through()`, `_register_at()`, `_intent_follow()`, `_rework()` and the
    milestone readers all ask it, and GitHub is asked once. It returns:
    - the spans from R1;
    - for the file spans, the commit ranges the existing walks already take (`retired_entries()`,
      the trailer walk in `bugs_retro()`, `_register_at()` by commit, `_bug_texts_at()`), unchanged;
    - for the issues spans, `register_github.history()`, read once from the earliest issues span's
      start, then cut by time into each span;

### Call 153

Command:
    sed -n 815,845p tests/test_retro_hosts.py
Exit: 0
Output:
    def test_hosts_name_drops_through_a_pull_request_unmeasured(tmp_path: Path, gh) -> None:
        """590 R17: what a host dropped through a pull request is on its GitHub issues, which the
        hosts' reading, by git alone, never asks: it is named unmeasured, and no `gh` call is made,
        though the host lands through pull requests on GitHub."""
        import issue_history as h

        host = _host(tmp_path, "pr-host")
        (host / ".sdlc").mkdir(exist_ok=True)
        (host / ".sdlc" / "config.toml").write_text(h.ON_ISSUES_PR, encoding="utf-8", newline="\n")
        _git(host, "add", "-A")
        _git(host, "commit", "-q", "-m", "Land through pull requests", when="2026-11-16T12:00:00")
        _git(host, "remote", "add", "origin", "https://github.com/o/r.git")
        root = _own(tmp_path, f"{host}\n")
        hosts = _retro(root)["hosts"]
        assert hosts["state"] == "read"
        signals = [u["signal"] for u in hosts["read"]["unmeasured"]]
        assert "the changes a host dropped through a pull request" in signals
        assert gh()["calls"] == []

### Call 154

Command:
    grep -n "590\|^def _issues_retro\|^def _switched\|^def test_a_retrospective_on_issues_with_no_seeds\|^def test_an_escaped" tests/test_retro.py | head -40; cat tests/issue_history.py
Exit: 0
Output:
            "url": f"https://github.com/o/r/issues/{n}#issuecomment-{cid}",
        }  # fmt: skip


    def issue(n: int, title: str, labels: list[str], comments: list[dict], body: str = "",
              state: str = "OPEN", reason: str | None = None, created: str | None = None,
              closed: str | None = None) -> dict:  # fmt: skip
        """An issue as the fake GitHub keeps one."""
        return {
            "number": n, "title": title, "url": f"https://github.com/o/r/issues/{n}",
            "state": state, "labels": [{"name": x} for x in labels], "body": body,
            "comments": comments, "reason": reason, "assignees": [], "blockedBy": [],
            "createdAt": created, "closedAt": closed,
        }  # fmt: skip


    def seed(tmp_path: Path, issues: list[dict]) -> None:
        """The fake GitHub holding `issues`, its clock past every comment they hold."""
        state = {"issues": issues, "calls": [], "clock": 100}
        (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")

### Call 155

Command:
    sed -n 8950,9090p tests/test_retro.py
Exit: 0
Output:
    MILESTONE = (
        "# Direction\n\n## Goals\n\n- G1. Drafts\n\n## Milestones\n\n### M1. Print\n\nGroups: {}\n"
    )


    def _milestone_on_issues(tmp_path: Path) -> Path:
        """A register on issues, a direction doc whose open milestone groups seed 2026-11-02-1, and
        that seed retired `declined` on GitHub, its issue closed."""
        import issue_history as h

        rg = sdlc.register_github
        root = h.repo(tmp_path)
        (root / ".sdlc" / "DIRECTION.md").write_text(MILESTONE.format("2026-11-02-1"), "utf-8")
        h.git(root, "add", "-A")
        h.git(root, "commit", "-q", "-m", "Direction", when="2026-11-02")
        idea = "## [2026-11-02-1] [idea] Print drafts\n\nWhy.\n"
        h.seed(tmp_path, [h.issue(1, "Print drafts", ["sdlc:retired"], [h.mark(
            1, 1, rg.retired_comment("2026-11-02-1", idea, "→ retired: declined"),
            h.at("2026-11-02", 13), h.at("2026-11-03"))], state="CLOSED", reason="not planned")])
        return root

### Call 156

Command:
    grep -n "^def _github_bugs\|^def test_an_escaped_bug_s_text_on_issues" tests/test_bugs.py
Exit: 0
Output:
    1717:def _github_bugs(tmp_path: Path, day: str = "2026-11-02") -> None:
    1789:def test_an_escaped_bug_s_text_on_issues_names_its_finding(tmp_path: Path, gh) -> None:

### Call 157

Command:
    sed -n 1700,1830p tests/test_bugs.py
Exit: 0
Output:
            12, 1, sdlc.register_github.retired_comment("2026-11-10-1", bug, "→ taken in #13"),
            h.at("2026-11-10"), h.at("2026-11-12"))])])  # fmt: skip
        _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
        folder = root / ".sdlc" / "work" / "002-fix-drafts"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(INTENT.format(id="002", slug="fix-drafts"), encoding="utf-8")
        (root / "src" / "drafts.py").write_text("fixed\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Fix drafts")
        _git(root, "rm", "-rq", ".sdlc/work/002-fix-drafts")
        fixes = (
            "Sdlc-Fixes: 2026-11-10-1 severity=high reported=2026-11-10 introduced_by=001-start "
            "paths=src/drafts.py"
        )
        _git(root, "commit", "-q", "-m", "Close 002-fix-drafts", "-m", fixes)
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 25))["bugs"]
        (escape,) = out["escapes"]
        assert {f["id"]: f["names"] for f in escape["review"]["findings"]} == {
            "F1": True, "F2": False,
        }  # fmt: skip

### Call 158

Command:
    grep -n "unread\|\"names\"\|names=\|def text_of\|def bugs_retro\|def process_views\|def render_report\|\"reported\"" scripts/retro.py | head -60; grep -n "FAKE_GH_FAIL" tests/*.py | head
Exit: 0
Output:
    6164:        and str(b.get("reported") or "unknown") != "unknown"
    6281:        "reported": None if unread else by_severity(list(reported.values())),
    6283:        "retired": None if unread else dict(Counter(r.get("reason") or "unset" for r in retired)),
    6284:        "triaged": None if unread else dict(triaged),
    6295:                    "age_days": sdlc._age_days({"created": b["reported"]}, today),
    6966:            "unreadable": {w: states[w] for w in UNREADABLE if states[w]},
    6997:    the unreadable and the unlisted, the note, and the tables; outside it, one line."""
    7003:    unread = sum(r["unreadable"].values())
    7008:        f"{r['read']} host repos read of {r['listed']} listed; {unread} couldn't be read; "
    7937:    asked = {k: sum(p[k] for p in prompts["names"].values()) for k in ("asked", "rejected")}
    tests/conftest.py:339:fail = os.environ.get("FAKE_GH_FAIL", "")
    tests/conftest.py:387:# FAKE_GH_FAIL_AFTER=n: the nth call that writes does its write, then fails, as a network that
    tests/conftest.py:392:    fail_now = st["writes"] == int(os.environ.get("FAKE_GH_FAIL_AFTER") or 0)
    tests/conftest.py:426:    # FAKE_GH_FAIL_PR names the pull request call that fails, as the network or GitHub would.
    tests/conftest.py:427:    if what in os.environ.get("FAKE_GH_FAIL_PR", "").split(","):
    tests/conftest.py:464:# FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
    tests/conftest.py:469:flag = os.environ.get("FAKE_GH_FAIL_FLAG", "")
    tests/conftest.py:728:    monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
    tests/conftest.py:729:    monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)
    tests/conftest.py:734:    monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)

### Call 159

Command:
    sed -n 6100,6160p scripts/retro.py; sed -n 2795,2830p scripts/retro.py
Exit: 0
Output:
                "fixed": sum((bugs.get("fixed") or {}).values()),
                "days_to_fix": (bugs.get("days_to_fix") or {}).get("median"),
                "rate": ((bugs.get("rate") or {}).get("window") or {}).get("rate"),
                "previous": ((bugs.get("rate") or {}).get("previous") or {}).get("rate"),
                "trend": (bugs.get("rate") or {}).get("trend"),
                # The rate rests on every closed change: none is left out of it.
                **_coverage(changes, lambda c: True, lambda c: ""),
            },
            "review_sources": bugs.get("review_sources") or {},
            # A window the factory built nothing in has no landing to catch anything: no figure.
            "landing_catches": bugs.get("landing_catches") if factory else None,
            "cycle": None, "time": None, "wip": None, "capacity": None,
            # Each tier's reach for the person's minutes, over all its changes, measured or not, so a
            # null median says why even when `time` is None (189 R11).
            "response": {tier: _coverage(rows, _minutes_measured, _minutes_why)
                         for tier, rows in by_tier(changes).items()},
            "lead": lead_view(changes),
            "underneath": underneath(changes, previous),
            "by_hand": _by_hand_view(changes),
        }  # fmt: skip

### Call 160

Command:
    grep -n "^def _retro\b\|^def _reviewed\|^FINDINGS\|^TRAILER\|^def _bug\b\|^def render\|report_text\|render_report" tests/test_bugs.py | head; grep -n "def _report\|render_report(" tests/test_retro.py | head -5
Exit: 0
Output:
    64:def _bug(entry_id: str, title: str, severity: str | None = "high", extra: str = "") -> str:
    882:FINDINGS = """\
    902:def _reviewed(
    921:TRAILER = "Sdlc-Findings: important=1 nit=1 correctness=1 contract=0 cost=1 context=0"
    2695:    text = sdlc.retro.render_report(template, {"process": _views([])}, indicators=host)
    2924:    text = sdlc.retro.render_report(template, {"process": out})
    2932:    text = sdlc.retro.render_report(
    3403:    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    3436:    text = sdlc.retro.render_report(template, {"process": _views(changes)})

### Call 161

Command:
    grep -n "def _retro_report\|\"report\"\]\|render_report(\|def cmd_retro\b\|--report\|def _report_of" tests/test_retro.py | head -10; grep -n "^def cmd_retro\|def write_report\|report_path\|render_report(" scripts/sdlc.py scripts/retro.py | head
Exit: 0
Output:
    1183:    """R5, R6: the committed report is the one `retro --report` renders for the window the commit
    2435:    """R2: `vet`, `status`, `config`, `readiness` and `retro --report` never run it."""
    2439:    for argv in (["vet"], ["status"], ["config"], ["readiness"], ["retro", "--report"]):
    2593:def _retro_report_at(root: Path, day: str, report: str) -> None:
    2695:    text = sdlc.retro.render_report(template, {"process": _views([])}, indicators=host)
    2924:    text = sdlc.retro.render_report(template, {"process": out})
    2932:    text = sdlc.retro.render_report(
    2942:    """R1, R5: `retro`'s `process` and `--report` come from one function over one window, and the
    2948:    assert out["report"] == ".sdlc/retros/2026-10-24.md"
    3403:    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    scripts/sdlc.py:14661:    # The report's scorecard, spend and indicators views (`retro.render_report()`); the next
    scripts/retro.py:4025:def render_report(
    scripts/retro.py:4502:    return render_report(template, f, indicators=host, insights=insights, experience=experience)
    scripts/retro.py:7711:def cmd_retro(
    scripts/retro.py:8105:def cmd_retro_commit(

### Call 162

Command:
    sed -n 4490,4505p scripts/retro.py; sed -n 2940,2960p tests/test_retro.py; grep -n "def test_drops_unmeasured_only_when_unread" -A25 tests/test_retro.py | grep -n "report\|main(" 
Exit: 0
Output:
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", tier=2, trailers=(TOTALS.format(elapsed=76, agent=40),))
        _close(root, "002-draft-sync", closed="2026-10-03")
        out = _retro(root)
        assert out["report"] == ".sdlc/retros/2026-10-24.md"
        assert out["changes"][0]["close_at"].startswith("2026-10-02T12:00:00")
        cycle = out["process"]["cycle"]["2"]
        assert (cycle["elapsed"], cycle["agent"]) == (76, 40)
        assert out["process"]["window"]["unmeasured"] == 1
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(
            '[retro]\nevidence = ["touch ran-evidence"]\nindicators = ["touch ran-indicator"]\n'
            'test_times = ["touch ran-times"]\n', "utf-8"
        )  # fmt: skip
        assert sdlc.retro.retro(root, sdlc.load_config(root)[0])["architecture"]["host"], "it would run"
        # `retro` runs the evidence only with a product doc; the other two run either way.
        assert (root / "ran-indicator").exists() and (root / "ran-times").exists()
    2:9190-    """590 R16: once the drops' issues are read, neither the data nor the report says drops
    8:9196-    assert "isn't in that count" not in sdlc.retro.retro_report(root, cfg, day)
    13:9201-    assert "isn't in that count" in sdlc.retro.retro_report(root, cfg, day)

### Call 163

Command:
    grep -n "REGISTER_FIGURES =" -A4 scripts/retro.py; sed -n 715,760p scripts/retro.py
Exit: 0
Output:
            "spans": [
                {"backend": s["backend"], "from": s["from"],
                 "to": spans[k + 1]["from"] if k + 1 < len(spans) else today.isoformat()}
                for k, s in enumerate(spans)
            ],  # fmt: skip
            "switched": reading["switched"],
            "filed": None if unread else dict(filed),
            "retired": None if unread else {k: dict(v) for k, v in retired.items()},
            "unmeasured": dict.fromkeys(REGISTER_FIGURES, why) if unread else {},
        }


    def _marked(home: Path, cfg: dict, since: dict | None) -> dict[str, dict]:
        """Each entry GitHub's marks hold in the window, by id (`_register_history()`), {} with none:
        what `_register_at()` adds on issues."""
        return (_register_history(home, cfg, since)["marks"] or {}).get("entries") or {}


    def _retired_on_github(home: Path, cfg: dict, since: dict | None):
        """What `_milestone_verdicts()` takes as `retired` (590 R12): with a span on issues, a reader

### Call 164

Command:
    cat >> tests/test_bugs.py <<'EOF'


    def test_an_unreadable_github_is_said_never_zeroed(tmp_path: Path, gh, monkeypatch) -> None:
        """590 R18: with GitHub unreadable, every figure that needed it is null, never 0 or {}: the
        bugs' and the register's counts, the last retrospective's seeds and an escape's `names`; the
        register's `unmeasured` gives each its reason, and the report prints it where the figure
        would be."""
        import issue_history as h

        root = h.repo(tmp_path)
        h.git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-11-05",
              "-m", "Sdlc-Seeds: 2026-11-05-1", when="2026-11-05")  # fmt: skip
        h.seed(tmp_path, [])
        _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
        fixes = (
            "Sdlc-Fixes: 2026-11-10-1 severity=high reported=2026-11-10 introduced_by=001-start "
            "paths=src/drafts.py"
        )
        _git(root, "commit", "-q", "--allow-empty", "-m", "Close 002-fix-drafts", "-m", fixes)
        monkeypatch.setenv("FAKE_GH_FAIL", "all")
        cfg, day = sdlc.load_config(root)[0], date(2026, 11, 25)
        out = sdlc.retro.retro(root, cfg, day)
        bugs, register = out["bugs"], out["register"]
        assert (bugs["reported"], bugs["retired"], bugs["triaged"]) == (None, None, None)
        assert (register["filed"], register["retired"]) == (None, None)
        why = register["unmeasured"]["bugs.reported"]
        assert why and register["unmeasured"] == dict.fromkeys(sdlc.retro.REGISTER_FIGURES, why)
        assert out["follow_through"]["seeds"] is None and out["follow_through"]["missing"]
        (escape,) = bugs["escapes"]
        assert {f["names"] for f in escape["review"]["findings"]} == {None}
        assert out["process"]["escapes"]["reported"] is None
        report = sdlc.retro.retro_report(root, cfg, day)
        assert f"unmeasured: {why}" in report
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_an_unreadable_github_is_said_never_zeroed 2>&1 | grep -E "^E |Error|passed|failed" | head -12
Exit: 0
Output:
    E       assert 0 is None
    tests/test_bugs.py:1848: AssertionError
    1 failed in 2.00s

### Call 165

Command:
    grep -n "escapes\"\]\[\"reported\"\]\|\[\"reported\"\]\|get(\"reported\")\|escapes\[\"reported\"\]\|esc\[\"reported\"\]\|e\[\"reported\"\]" scripts/retro.py scripts/sdlc.py scripts/indicators.py scripts/board.py | head -20
Exit: 0
Output:
    scripts/retro.py:2810:            "reported": sum((bugs.get("reported") or {}).values()),
    scripts/retro.py:6066:        if b["id"] and in_window(b["reported"]):
    scripts/retro.py:6069:        if in_window(f.get("reported")):
    scripts/retro.py:6100:         "reported": b["reported"], "text": "\n".join(filter(None, [b["title"], b["text"]]))}
    scripts/retro.py:6122:        if not in_window(source.get("reported")):
    scripts/retro.py:6161:        (str(b["reported"]), str(b["introduced_by"]))
    scripts/retro.py:6164:        and str(b.get("reported") or "unknown") != "unknown"
    scripts/retro.py:6295:                    "age_days": sdlc._age_days({"created": b["reported"]}, today),
    scripts/sdlc.py:2721:    ages = [_age_days({"created": b["reported"]}, today) for b in bugs]
    scripts/sdlc.py:4313:        b["age_days"] = _age_days({"created": b["reported"]}, today)

### Call 166

Command:
    sed -n 4070,4095p scripts/retro.py; grep -n "\"escapes\"" scripts/retro.py scripts/indicators.py scripts/metrics.py | head
Exit: 0
Output:
            ) + _readings_text((figures.get("bugs") or {}).get("rate") or {})
            + _sources_text(process.get("review_sources") or {},
                              process.get("landing_catches"), w)
            + _by_hand_text(process.get("by_hand"), figures.get("bugs"))
            + _approval_text(figures.get("bugs"))
            + _panel_text(figures.get("bugs")),  # fmt: skip

            "cycle": unmeasured, "time": unmeasured, "capacity": unmeasured,
            "spend": _spend_text(spend, w["closed"]),
            "indicators": _indicators_text(indicators),
    scripts/retro.py:2809:        "escapes": {
    scripts/retro.py:2965:        got = rate.get(way) or {"escapes": 0, "changes": 0, "rate": None}
    scripts/retro.py:2982:        "escapes": {way: escapes(way) for way in WAYS},
    scripts/retro.py:3023:    rows = [[h, *(rate.get(h, {}).get(k) for k in ("escapes", "changes", "rate"))] for h in HANDS]
    scripts/retro.py:3037:    rows = [[a, *(rate.get(a, {}).get(k) for k in ("escapes", "changes", "rate"))]
    scripts/retro.py:3049:    rows = [[p, *(rate.get(p, {}).get(k) for k in ("escapes", "changes", "rate"))]
    scripts/retro.py:3201:        n, closed = r["escapes"], r["changes"]
    scripts/retro.py:3207:    n = window.get("escapes") or 0
    scripts/retro.py:3224:                    [r[k] for k in ("version", "changes", "escapes", "rate")]
    scripts/retro.py:3324:    tput, esc = ways["throughput"], ways["escapes"]

### Call 167

Command:
    grep -n "triaged\|\"retired\"\|seeds\"\]\|follow_through" scripts/retro.py | sed -n 1,60p | grep -v "^6[0-9][0-9][0-9]:" ; sed -n 2749,2760p scripts/retro.py
Exit: 0
Output:
    737:        for r in marks["retired"]:
    748:        "retired": None if unread else {k: dict(v) for k, v in retired.items()},
    772:    return lambda: _once(("retired", str(home)), read)
    1029:    retired = {r["id"] for r in marks["retired"]}
    1156:def _follow_through(home: Path, cfg: dict, since: dict | None, changes: list[dict]) -> dict:
    1192:        "follow_through": _follow_through(home, cfg, since, changes),
    3267:    mix, ttu, ft = value["work_mix"], value["time_to_users"], value["follow_through"]
    7484:        "work_mix", "time_to_users", "follow_through", "direction.milestones", "hosts.all",
    7507:    "Tradeoffs": ("work_mix", "time_to_users", "follow_through", "hosts.all"),
    def process_views(
        changes: list[dict], dropped: list[dict], rework: list[dict], questions: list[dict],
        bugs: dict, since: dict | None, today: date, previous: list[dict] | None = None,
        splits: dict | None = None,
    ) -> dict:  # fmt: skip
        """The retrospective's process views, the report's figures: cycle time, throughput, where the
        time went, how many changes ran at once and what that did to them, rework (with `splits`,
        `rework_splits()`'s, beside its counts) and escapes, and
        what ran underneath against `previous`, the last window's changes (`underneath()`). Only
        changes close measured (`Sdlc-Totals` with `elapsed`) are in the four timed views, which are
        None with none; the rest count every change. No figure combines them into one."""

### Call 168

Command:
    sed -n 3260,3300p scripts/retro.py
Exit: 0
Output:
        ttu_text = (
            f"Time to users: a median {ttu['median_days']} days from landing to release, over "
            f"{ttu['n']} changes; {', '.join(left)}."
            if ttu["n"]
            else f"Time to users: no change in the window was released; {', '.join(left)}."
        ) + f" {ttu['releases']} releases in the window."
        if ft["since"] is None:
            ft_text = "Follow-through: no earlier retrospective to follow through on."
        else:
            kinds = {kind: ft.get(kind) for kind in ("seeds", "milestones", "intents")}
            done = {kind: k["done"] + k["dropped"] for kind, k in kinds.items() if k}
            parts = [
                f"{kind} {done[kind]} of {k['n']}" if k else f"{kind} unread"
                for kind, k in kinds.items()
            ]
            share = f" ({_pct(ft['share'])})" if ft["share"] is not None else ""
            kept = f"{sum(done.values())} of {ft['n']} done or dropped{share}"
            unmeasured = f"; {ft['unmeasured']} milestones not scored" if ft["unmeasured"] else ""
            listed = f"{', '.join(parts[:-1])} and {parts[-1]}"
            ft_text = (

### Call 169

Command:
    grep -n "bugs\[\"retired\"\]\|bugs\[\"triaged\"\]\|get(\"triaged\")\|\.get(\"retired\")\|\"window\": \|def _window_text" scripts/retro.py | head; grep -n "{{window}}\|{{escapes}}" templates/retro.md
Exit: 0
Output:
    674:        bugs = (sdlc.metrics.parse_trailers(body) or {}).get("retired") or {}
    2010:            "shares": {"window": shares(now), "previous": shares(last)},
    2263:            "window": _gate_spreads(found, recs),
    2713:    return {"window": now, "previous": before, "changed": changed}
    2785:        "window": {
    4065:        "window": (
    6044:        for bug_id, f in (trailers.get("retired") or {}).items():
    6047:        for f in (trailers.get("triaged") or {}).values():
    6053:    for r in (reading["marks"] or {}).get("retired") or []:
    6251:        "window": close_rate(now_names),
    16:{{window}}

### Call 170

Command:
    sed -n 4025,4070p scripts/retro.py; cat templates/retro.md | head -40
Exit: 0
Output:
    ## Insights

    {{insights}}

    ## Experience

    {{experience}}

    ## Speed

    {{speed}}

    ## Quality

    {{quality}}

    ## Indicators

    {{indicators}}

### Call 171

Command:
    grep -n "\[\"escapes\"\]\|get(\"escapes\")" scripts/retro.py scripts/indicators.py scripts/sdlc.py scripts/board.py | head
Exit: 0
Output:
    scripts/retro.py:3201:        n, closed = r["escapes"], r["changes"]
    scripts/retro.py:3207:    n = window.get("escapes") or 0
    scripts/retro.py:3324:    tput, esc = ways["throughput"], ways["escapes"]
    scripts/retro.py:3403:        ("lead time", process["lead"]), ("escape rate", process["escapes"]),
    scripts/retro.py:4084:            [[process["escapes"][k]
    scripts/retro.py:4148:            "Escapes:\n\n" + values["escapes"], "Rework:\n\n" + values["rework"],
    scripts/retro.py:4356:    esc = process["escapes"]
    scripts/retro.py:4370:        got = ways["escapes"][way]

### Call 172

Command:
    sed -n 4350,4368p scripts/retro.py
Exit: 0
Output:
            # No change of the way: the escape rate's reason, not the coverage's (seed 2026-11-20-24).
            block = lead if ways["changes"][way] else {**lead, "missing_because": _no_way(way)}
            add("Speed", "headline", f"Median lead time, {said}", "minutes",
                _minutes(got["median"]), got["n"], block)  # fmt: skip
        add("Speed", "guardrail", "Rework links per closed change", "per change",
            process["rework"]["per_change"], w["closed"])  # fmt: skip
        esc = process["escapes"]
        add("Quality", "headline", "Escape rate", "per change", esc["rate"], w["closed"], esc,
            {"last": esc["previous"], "trend": esc["trend"]})  # fmt: skip
        tiers = list(w["tiers"])
        for tier in tiers or [None]:
            said = f"Median response, tier {tier}" if tier else "Median response"
            timed = ((process.get("time") or {}).get("tiers") or {}).get(tier) or {}
            n = ((process.get("cycle") or {}).get(tier) or {}).get("n", 0)
            reach = (process.get("response") or {}).get(tier)
            add("Autonomy", "headline", said, "minutes", _minutes(timed.get("response")), n, reach)
        asked = autonomy["asked"]
        add("Autonomy", "headline", "Questions answered per factory change", "per change",
            asked["per_change"], asked["n"], asked)  # fmt: skip

### Call 173

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_an_unreadable_github_is_said_never_zeroed 2>&1 | grep -E "^E |Error|passed|failed" | head -12
Exit: 0
Output:
    1 passed in 2.47s

### Call 174

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_an_unreadable_github_is_said_never_zeroed 2>&1 | grep -E "^E |Error|passed|failed" | head -4
Exit: 0
Output:
    E       assert 0 is None
    tests/test_bugs.py:1848: AssertionError
    1 failed in 2.07s

### Call 175

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_an_unreadable_github_is_said_never_zeroed 2>&1 | grep -E "^E  +assert|Error|passed|failed" | head -4
Exit: 0
Output:
    1 passed in 2.48s

### Call 176

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_an_unreadable_github_is_said_never_zeroed 2>&1 | grep -E "^E  +|Error|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: the escapes table's Reported cell
    E       assert "| unmeasured: GitHub couldn't be read: boom: gh can't reach GitHub |" in "# Retrospective report\n\n> How the process ran from 2026-11-05 to 2026-11-25, from the numbers `/sdlc:close` recorde...none |\n| Required fields | 0
    tests/test_bugs.py:1850: AssertionError
    1 failed in 2.25s

### Call 177

Command:
    grep -n "\"reported\": None if unread\|\"filed\": None if unread" scripts/retro.py
Exit: 0
Output:
    747:        "filed": None if unread else dict(filed),
    6313:        "reported": None if unread else by_severity(list(reported.values())),

### Call 178

Command:
    sed -n 6080,6086p scripts/retro.py
Exit: 0
Output:
                triaged[str(f.get("verdict") or "unset")] += 1
        # On issues no commit records either (590 R6): the issues spans' marks do, and while GitHub
        # can't be read, every figure that needed it is null, never what git alone gave.
        reading = _register_history(home, cfg, since)
        unread = bool(reading["issues"]) and reading["marks"] is None
        for r in (reading["marks"] or {}).get("retired") or []:
            if r["kind"] == "bug" and _in_spans(r["at"], reading["issues"]):

### Call 179

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_an_unreadable_github_is_said_never_zeroed 2>&1 | grep -E "^E  +|Error|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert ({'high': 1}, {}, {}) == (None, None, None)
    E
    E         At index 0 diff: {'high': 1} != None

### Call 180

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_an_unreadable_github_is_said_never_zeroed 2>&1 | grep -E "^E  +|Error|passed|failed" | head -3
Exit: 0
Output:
    E       assert ({}, None) == (None, None)
    E
    E         At index 0 diff: {} != None

### Call 181

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_bugs.py::test_an_unreadable_github_is_said_never_zeroed tests/test_retro.py -k "unreadable or 590 or issues or register or seeds or drop" 2>&1 | tail -2
Exit: 0
Output:
    ..................................................                       [100%]
    50 passed, 396 deselected in 15.16s

### Call 182

Command:
    sed -n 8930,8950p tests/test_retro.py; grep -n "^def _retro(" -A12 tests/test_retro.py
Exit: 0
Output:
        assert gh()["calls"] == []
        assert out["register"]["unmeasured"] == {} and out["register"]["switched"] is None
        assert "GitHub" not in report and "register was read" not in report


    IDEA_A = "## [2026-10-20-1] [idea] Reopen drafts\n\nWhy.\n"
    NIT_A = "## [2026-10-20-2] [nit] Name the folder\n\nTheme: docs\nCost: S\nValue: low\n\nWhy.\n"
    165:def _retro(root: Path) -> dict:
    166-    return sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    167-
    168-
    169-def _state(root: Path) -> tuple[str, str]:
    170-    return _git(root, "status", "--porcelain"), _git(root, "rev-parse", "HEAD")
    171-
    172-
    173-def _record(root: Path, day: str = "2026-10-10") -> None:
    174-    (root / ".sdlc").mkdir(exist_ok=True)
    175-    (root / ".sdlc" / "DIRECTION.md").write_text(f"# Direction\n\n{day}\n", encoding="utf-8")
    176-    _git(root, "add", "-A")
    177-    _git(root, "commit", "-q", "-m", f"Retrospective {day}")

### Call 183

Command:
    sed -n "$(grep -n '^def cmd_retro(' scripts/retro.py | cut -d: -f1),+60p" scripts/retro.py; grep -n "def _memoised" -A25 scripts/retro.py | head -40
Exit: 0
Output:
    4429-    def call(*args, **kwargs):
    4430-        global _HISTORY
    4431-        outer = _HISTORY is None
    4432-        if outer:
    4433-            _HISTORY = {}
    4434-        try:
    4435-            with sdlc.git_memo():
    4436-                return fn(*args, **kwargs)
    4437-        finally:
    4438-            if outer:
    4439-                _HISTORY = None
    4440-
    4441-    return call
    4442-
    4443-
    4444-def report_figures(home: Path, cfg: dict, today: date, *, surface: bool) -> dict:
    4445-    """The figures the report shows, and `retro()` gives, worked out once for the window since the
    4446-    last retrospective, so the two never disagree: each closed change's start (`bases`), its rows
    4447-    and paths, `days_open` and `release`; the dropped changes; the rework, the bugs, the Value band
    4448-    (before the process views, so each change's `work` is set when the weeks are counted by it),

### Call 184

Command:
    grep -n "calls\"\].append\|\"calls\"" tests/conftest.py | head -5
Exit: 0
Output:
    341:st = json.load(open(path)) if os.path.exists(path) else {"issues": [], "calls": []}
    343:st["calls"].append(args)
    743:        else {"issues": [], "calls": []}

### Call 185

Command:
    cat >> tests/test_retro.py <<'EOF'


    def test_retro_on_issues_reads_once_and_names_nobody(tmp_path: Path, gh) -> None:
        """590 R19: a retrospective on issues, landing through pull requests and with a milestone
        whose seed GitHub retired, sends GitHub reads alone, each reading once, and no comment
        author's login reaches its JSON or its report."""
        import issue_history as h

        root = _switched(tmp_path)
        h.configure(root, h.ON_ISSUES_PR, "2026-10-28", "Land through pull requests")
        (root / ".sdlc" / "DIRECTION.md").write_text(MILESTONE.format("2026-10-26-2"), "utf-8")
        h.git(root, "add", "-A")
        h.git(root, "commit", "-q", "-m", "Direction", when="2026-10-28")
        state = json.loads((tmp_path / "gh.json").read_text(encoding="utf-8"))
        for i in state["issues"]:
            for c in i["comments"]:
                c["author"]["login"] = "zq-member-login"
        (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
        out = _retro(root)
        calls = gh()["calls"]
        assert out["register"]["filed"], "GitHub was read"
        writes = [c for c in calls if c[:2] in (["issue", "create"], ["issue", "edit"],
                  ["issue", "comment"], ["issue", "close"]) or "--method" in c]  # fmt: skip
        assert writes == []
        assert all(n == 1 for n in Counter(map(tuple, calls)).values()), calls
        assert sum(c[0] == "api" and "/comments" in " ".join(c) for c in calls) == 1, calls
        report = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
        assert "zq-member-login" not in json.dumps(out, default=str)
        assert "zq-member-login" not in report
    EOF
    grep -n "^from collections\|^import json\|^from collections import" tests/test_retro.py | head -3; uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_retro_on_issues_reads_once_and_names_nobody 2>&1 | grep -E "^E  +|Error|passed|failed" | head -8
Exit: 0
Output:
    13:import json
    19:from collections import Counter
    1 passed in 2.20s

### Call 186

Command:
    grep -n "^def _once" -A14 scripts/retro.py
Exit: 0
Output:
    479:def _once(key: tuple, read):
    480-    """`read()`, once a command under `_memoised`, else each call."""
    481-    if _HISTORY is None:
    482-        return read()
    483-    if key not in _HISTORY:
    484-        _HISTORY[key] = read()
    485-    return _HISTORY[key]
    486-
    487-
    488-def _when_of(at: str | None) -> datetime | None:
    489-    """An ISO time as an aware instant (a naive one read as UTC), None when it won't parse."""
    490-    try:
    491-        when = datetime.fromisoformat(str(at))
    492-    except (TypeError, ValueError):
    493-        return None

### Call 187

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_retro_on_issues_reads_once_and_names_nobody 2>&1 | grep -E "^E  +|Error|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: [['issue', 'list', '--state', 'closed', '--label', 'sdlc', ...], ['api', '--paginate', 'repos/{owner}/{repo}/issues/co...'--state', 'open', '--label', 'sdlc:idea', ...], ['issue', 'list', '--state', 'open', '--label'
    E       assert False
    E        +  where False = all(<generator object test_retro_on_issues_reads_once_and_names_nobody.<locals>.<genexpr> at 0x109237510>)

### Call 188

Command:
    grep -n "^def history_of" -A60 scripts/register_github.py | grep -n "reason\|author" 
Exit: 0
Output:
    9:991-      the entry's kind), with its `id`, `kind`, `reason`, the time of the edit that marked it
    15:997-    No author's login is kept. Pure."""
    49:1031-            retired[ident] = {"id": ident, "kind": kind, "reason": word.group(1), "at": edited,

### Call 189

Command:
    sed -n 1005,1040p scripts/register_github.py
Exit: 0
Output:
            kind, made = sdlc.entry_kind(entry), c.get("created") or ""
            edited = c.get("updated") or made
            if ident not in first or made < first[ident][0]:
                first[ident] = (made, kind)
            if edited >= newest.get(ident, ""):
                newest[ident] = edited
                out["texts"][ident] = "\n".join([entry["title"], *entry["text"]])
                out["entries"][ident] = entry
            word = RETIRED_WHY_RE.match(why) if mark == "retired" else None
            if word and word.group(1) in sdlc.RETIRE_REASONS[kind]:
                severity = (entry["fields"].get("Severity") or "unset").replace(" ", "-")
                retired[ident] = {"id": ident, "kind": kind, "reason": word.group(1), "at": edited,
                                  "reported": entry["date"], "severity": severity}  # fmt: skip
        out["filed"] = {
            ident: {"kind": kind, "at": made}
            for ident, (made, kind) in sorted(first.items(), key=lambda kv: _order(kv[0]))
            if _later(made, since)
        }
        out["retired"] = sorted(retired.values(), key=lambda r: (r["at"], _order(r["id"])))
        return out

### Call 190

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_retro_on_issues_reads_once_and_names_nobody 2>&1 | grep -E "^E  +|Error|passed|failed" | head -3
Exit: 0
Output:
    E       assert 'zq-member-login' not in '{"since": n...rough on"]}}'
    E
    E         'zq-member-login' is contained here:

### Call 191

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_retro_on_issues_reads_once_and_names_nobody 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 1.71s

### Call 192

Command:
    grep -n "^#\+ .*Retrospective\|^#\+ .*window\|A drop makes no commit\|Sdlc-Counted\|DROPS\|isn't in that count\|dropped through a pull request\|on its closed issue" docs/REFERENCE.md README.md docs/*.md AGENTS.md | head -30
Exit: 0
Output:
    docs/REFERENCE.md:509:**A retrospective's window.** One proposed this way carries `Sdlc-Counted: <sha>`, the base commit
    docs/REFERENCE.md:517:**A drop makes no commit.** A `Drop` merge can't go through a pull request: a rebase would land the
    docs/REFERENCE.md:2415:## Retrospectives
    docs/REFERENCE.md:2420:`Sdlc-Counted` line names (*Landing through a pull request*, *A retrospective's window*): the
    docs/FEATURES.md:226:- **`Sdlc-Counted`**: on a retrospective proposed through a pull request, the base commit its figures were counted to, which the next retrospective's window starts from, so what landed while it waited is counted next ti
    docs/REFERENCE.md:509:**A retrospective's window.** One proposed this way carries `Sdlc-Counted: <sha>`, the base commit
    docs/REFERENCE.md:517:**A drop makes no commit.** A `Drop` merge can't go through a pull request: a rebase would land the
    docs/REFERENCE.md:2415:## Retrospectives
    docs/REFERENCE.md:2420:`Sdlc-Counted` line names (*Landing through a pull request*, *A retrospective's window*): the
    docs/RETRO-SCORECARD.md:1:# Retrospective scorecard

### Call 193

Command:
    sed -n 505,530p docs/REFERENCE.md; echo ----; sed -n 2415,2470p docs/REFERENCE.md
Exit: 0
Output:
    `Sdlc-Landed`, or `unrecorded` when history holds no `Close` for it, never folded together, and
    `window.by_panel`, the same for the review panel the introducing change ran under, from its
    commit's factory records: `chosen` for a light run whose builder skipped a reviewer and the skip
    stood, `light` for one without, `full`, `by hand` with no factory run, or `unrecorded` for a run
    with no depth recorded or a change history doesn't hold) and
    the one
    between the two retrospectives before it, by the bugs' reported dates, with a `trend` of `up`,
    `down`, `flat`, or `unknown` when either window has fewer than five closed changes, and
    `window.older` and `window.unplaced`, how many of this window's came from changes closed before
    it or from no closed change; `rate.by_close`, the same bugs counted by the window their
    introducing change closed in, whenever reported, for this window and the one before; and
    `rate.by_version`, by the plugin version each change closed with, the bugs reported within
    `horizon_days` (28) of their change's close, a version `shown` only once its newest change closed
    that long ago, else `not_yet` with the day it will be, never a rate. The report labels the table's
    rate as by report date and gives the other two beneath it. And `important`, the window's
    Important findings with their class, beside `important_unknown`, the changes with no
    `findings.md`, or one that no longer parses, whose review's `problems` say which sections, each
    with its `by`. `review_sources` compares the two ways of building from the one record: for each
    source (`ship`, `fresh`, then each factory role) the findings by rank, those answered `wrong`, and
    the changes it reviewed, counted from every `findings.md` in the window; a change with none read

### Call 194

Command:
    awk 'NR>2415 && /^## /{print NR": "$0; exit}' docs/REFERENCE.md; grep -n "unmeasured\|follow_through\|Follow-through\|register" docs/REFERENCE.md | awk -F: '$1>2415 && $1<2700' | head -30
Exit: 0
Output:
    3102: ## Metrics
    2442:commit held the register), and `on_paths` when its `Evidence:` shares a file with a bug's paths
    2480:is; and `measured` and `unmeasured`, the changes with and without the line, which move no figure.
    2508:names was a `[bug]` in the register at its base; else `capability` for `impact: breaking|minor`;
    2509:else `process` when every path it touched, past the change folders and the register, is under
    2514:share of `n`, the changes classed; `unmeasured` are those no rule classes (an unreadable impact
    2519:release tags. `follow_through` scores the last retrospective's plans: the seeds its commit added
    2520:to the register, each `done` (a change in the window names it on `idea:` or `fixes:`), `dropped`
    2521:(an `inbox-commit` subject since says `Retire` with its id), `carried` (still in the register) or
    2525:dropped, `vanished` when gone from the doc, unmeasured when a grouped change is
    2582:`uses` and a `state`: `used`; `unused`, only where a record could have shown it; or `unmeasured`,
    2589:worktree, so a command only a batch runs is unmeasured even when `/sdlc:intent` was recorded. A
    2592:none of them ran it is `unmeasured` (`no skill that records its calls ran`), and in a window
    2608:record could show didn't run, or nothing reads it; `unmeasured` when every reader runs where no
    2612:so a command only those skills run is unmeasured; one an agent ran is still used. `share` is used
    2613:over used and unused, per kind (`skills`, `commands`, `keys`) and `overall`, the unmeasured in
    2688:in `unmeasured`: it needs per-test coverage or mutation results no host records here.

### Call 195

Command:
    sed -n 2500,2535p docs/REFERENCE.md
Exit: 0
Output:
    days, to one place, from each change's `Close` commit to the creation of the first release tag
    holding it, over the `n` released; a change no release holds yet is counted under `why` as
    `unreleased`, one whose tag has no readable date as `no date`, and `releases` is the window's
    release tags. `follow_through` scores the last retrospective's plans: the seeds its commit added
    to the register, each `done` (a change in the window names it on `idea:` or `fixes:`), `dropped`
    (an `inbox-commit` subject since says `Retire` with its id), `carried` (still in the register) or
    `vanished` (gone with neither); and the milestones open in its direction doc, `done` when struck
    Done or when every change and seed they group has closed, shipped or been dropped with at least
    one closed or shipped, `dropped` when struck Dropped or Revised or when every row they group was
    dropped, `vanished` when gone from the doc, unmeasured when a grouped change is
    unknown, and `carried` otherwise; and the intents it proposed, each `- I<n>.` line open in its
    direction doc (`intents`): `done` with the `change` when a change closed in the window or open now
    names it on its intent's `proposed:` line, `dropped` with the `change` when only a dropped one
    does, then `done` when struck Done, `dropped` when struck Dropped or Revised, `vanished` when gone
    from the doc, and `carried` otherwise. A change whose title matches a proposal's but whose
    `proposed:` doesn't name it never counts: it is named under the row's `same_title`, a question for
    the person. `share` is done and dropped over the `n` scored, all three kinds together. `missing`
    names each source that couldn't be read; a retrospective whose direction doc has neither a
    `## Proposed intents` heading nor an `I` line recorded no intent titles, so its `intents` is null
    and `missing` says so once. With no earlier retrospective `since`, `share`, `seeds`, `milestones`

### Call 196

Command:
    sed -n 2535,2545p docs/REFERENCE.md; echo ----; sed -n 3085,3101p docs/REFERENCE.md
Exit: 0
Output:
    - **Lead time:** `not measured at close` (no `Sdlc-*` at all), `no opened: line`, `opened:
      unreadable`, `timing failed` (` lead=none`, ` lead=bad-opened`, ` lead=failed`), or `closed
      before lead time was recorded`.
    ----
    retrospective proposes, `- I1. …` under `## Proposed intents`. `/sdlc:intent I1` opens it, writing
    `proposed: [I1]` on the change's intent, but the line stays open until a retrospective strikes it:
    `Done: <change>` once follow-through scores it done, else `Dropped:` or `Revised →`. Until then
    `status --json` lists it under `direction.intents`, and `retro-commit` refuses a doc that drops it.
    `retro` reports what each
    milestone's seeds and changes became (`direction.milestones`: a change `closed`, `open` or
    `unknown`; a seed `shipped` (a closed change names it on `idea:`, or, by id alone, fixed it,
    on its intent's `fixes:` or its `Close` commit's `Sdlc-Fixes:`), `open`, `dropped` when it left
    the register in an `inbox-commit` `Retire`, matched by id or by its title as the register held it, or `vanished` with none of
    these), and `retro-commit` refuses a doc that drops an open id. `status` says a milestone has
    nothing left in its groups when every row is `closed`, `shipped`, `dropped` or `vanished`.
    A goal ends with the outcomes in the product doc it answers to (`- G1. … (O1, O3)`), and a
    milestone has a `Serves:` line beside `Groups:` naming its goal, its outcomes or both
    (`Serves: G1, O4`). With a product doc, `retro`'s `product.uncited` reports each open goal or
    milestone that reaches no open outcome, and `product.none_themes` groups the changes serving
    `none` by their seeds' themes; an uncited item is reported, never refused.

### Call 197

Command:
    sed -n '/^R1\. /,/^R3\. /p' .sdlc/work/590-retro-reads-the-issue-register/spec.md
Exit: 0
Output:
    R1. **Where the register was, span by span.** The retrospective splits its window into spans at
    each first-parent commit on the base branch where the backend changes, as `sdlc._config_at()`
    reads the config at that commit. A span is on issues when the config there says
    `[register] backend = "issues"`; otherwise it is on the file. The JSON gains a `register` block:
    - `spans`: each span's `backend`, `from` and `to` dates;
    - `switched`: the date of the first commit in the window that put the register on issues, or null.

    A test in `tests/test_retro.py` builds a scratch repo that commits the switch mid-window, and
    asserts two spans and `switched` set to that commit's date. A retrospective whose window starts
    after the switch reads one issues span. One with no switch reads one file span.

    R2. **A file register reads as today, offline.** When no span is on issues and `[git] land` isn't
    `"pr"`, the retrospective calls `gh` not once. Every figure it gave before is unchanged, and the
    report holds no line about where the register was read. A test runs `retro` on a file register
    with the fake `gh` failing every call, and asserts that its recorded `calls` are empty. The
    existing tests in `tests/test_retro.py` and `tests/test_bugs.py` pass unedited.

    R3. **The tracker reads the history.** A new `Tracker.register_history(since)` in

### Call 198

Command:
    grep -n "Sdlc-Counted" docs/REFERENCE.md | head; grep -n "^\*\*Dropping\|^\*\*Retrospectives" AGENTS.md
Exit: 0
Output:
    509:**A retrospective's window.** One proposed this way carries `Sdlc-Counted: <sha>`, the base commit
    2424:`Sdlc-Counted` line names (*Landing through a pull request*, *A retrospective's window*): the
    2552:names its seeds on an `Sdlc-Seeds:` line, beside `Sdlc-Counted` where it is proposed, since the
    171:**Dropping.** `/sdlc:drop` writes the reason; `sdlc.py drop` stamps `stage: dropped` and commits the
    190:**Retrospectives: `retro()`.** Read-only but for its report, and bounded by the newest

### Call 199

Command:
    sed -n 171,200p AGENTS.md
Exit: 0
Output:
    with uncommitted tracked changes: loosen that and the release commit sweeps up unrelated work. A
    shim in `sdlc.py`, a `RETIRED_KEYS` entry included, gets an entry in `.sdlc/deprecations.toml`; a
    path kept for good (whatever reads what history holds) is not a shim. Where the base branch's `[git]
    land` is `"pr"`, or a release is already proposed, `cmd_release()` hands it to
    `closing._release_pr()` (534), which pushes `sdlc-release` alone and, by
    `run_records.release_state()`, waits, makes the commit again or tags what GitHub merged: only a
    commit the remote's base branch holds, merged as it was proposed. A run on another plan than the one
    `RELEASE_RECORD` says a yes covered asks first (`_release_agreed()`). REFERENCE.md, *Releases*.

    **Retrospectives: `retro()`.** Read-only but for its report, and bounded by the newest
    `Retrospective YYYY-MM-DD` commit, which only `cmd_retro_commit` writes (or proposes, where `land`
    is `"pr"`), holding the direction doc, the register, the product doc and the report, nothing else.
    The report is from history but for the day's insights, each from an `sdlc:insight` agent, and the
    person's rating, drafts never committed. It runs the host's `retro.evidence`, `retro.indicators`
    and `retro.test_times` (`_evidence()`, the only place they run), so `retro` is not in `READ_ONLY`.
    Rework across changes is only what a change declares (`_rework()`). Its `surface` is built from
    the code, never a list kept by hand, and an item no record could show is `unmeasured`, never
    `unused`; `docs/FEATURES.md` and `docs/PROCESS.md` are the maps of it, checked by
    `tests/test_feature_map.py`. In the plugin's
    own repo alone it also reads the host repos `.sdlc/hosts.local` lists, into counts and fixed words,

### Call 200

Command:
    grep -n "Sdlc-\|TRAILER\|trailer" tests/test_feature_map.py | head; uv run --group dev pytest -q -p no:randomly tests/test_feature_map.py 2>&1 | tail -3
Exit: 0
Output:
    36:# A trailer's key where the code writes it: a string starting `Sdlc-<Key>`.
    37:TRAILER_RE = re.compile(r"[\"']Sdlc-([A-Z][A-Za-z]*)\b")
    38:TRAILER_WRITERS = ("scripts/metrics.py", "scripts/sdlc.py", "scripts/closing.py")
    74:    for rel in TRAILER_WRITERS:
    75:        terms |= {f"Sdlc-{k}" for k in TRAILER_RE.findall(_text(ROOT / rel))}
    80:    """R11: a stage, tier, impact, nit cost or value, review pass, skill, board column or trailer
    83:    assert {"stage: build", "Tier 0", "/sdlc-factory:build", "Needs you", "Sdlc-Skill"} <= (
    180:    for term in ("stop", "Sdlc-Stage", "Sdlc-AfterGate", "Sdlc-Landed"):
    329:    code = "Not prose: `the verifier`, `Sdlc-AfterGate`.\n\n```sh\nits checks\n```\n"
    ...............                                                          [100%]
    15 passed in 1.47s

### Call 201

Command:
    sed -n 222,230p docs/FEATURES.md
Exit: 0
Output:
    - **`Sdlc-Happy`**: which stages the change passed straight through. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Stage`.
    - **`Sdlc-Spike`**: a spike's time, kept apart from rework. Specified: `scripts/metrics.py`. Depends on: `stage: spike`.
    - **`Sdlc-Base`**: where the change's branch started, so its size is all of its commits. Specified: `scripts/sdlc.py`. Depends on: `change`.
    - **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed; none on a local close. Specified: `docs
    - **`Sdlc-Counted`**: on a retrospective proposed through a pull request, the base commit its figures were counted to, which the next retrospective's window starts from, so what landed while it waited is counted next time; none on a local o
    - **`Sdlc-Findings`**: ship's findings by rank and disposition, on the change's own commit. Specified: `scripts/sdlc.py`. Depends on: `findings.md`.
    - **`Sdlc-Landed`**: who gave a factory landing its approval: the person, the WAIT itself (`by=auto`, which keeps its name), or the factory's autopilot (`by=autopilot`), three values never read as one another. Specified: `plugins/factory/RE
    - **`Sdlc-Fixes`**: each bug a change's `fixes:` names, with its severity, when it was reported and the change that introduced it. Specified: `scripts/closing.py`. Depends on: `seed`.
    - **`Sdlc-ByHand`**: the stages a change ran outside their skill (`stages=none` with none), read from the transcripts' `sdlc.py new`, `mark-spec`, `ship` and `close` calls and the skill the person had started; none when the transcripts were

### Call 202

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_feature_map.py 2>&1 | tail -3; sed -n 1,60p scripts/register_github.py | grep -n "" | sed -n 1,60p
Exit: 0
Output:
    41:  planned) or `plan["taken"]` (the change's issue number, closed as completed). It sets
    42:  `plan["issues"]`, what it wrote with each URL, `plan["unlinked"]`, each "blocked by" link it
    43:  couldn't set, and `plan["renamed"]`, R9's. `undo` does nothing: a filed issue isn't unfiled.
    44:- `files(plan)`: always `{}`: no commit holds a register.
    45:
    46:`sdlc.py` loads this file by path and binds `sdlc` here to a live view of its own names, as it does
    47:`register_file.py`; `tests/test_modules.py` holds the line between the two. The tracker
    48:(`scripts/trackers/github.py`) gets dicts and calls `gh`. This repo lists the file in `[review]
    49:sensitive`.
    50:"""
    51:
    52:from __future__ import annotations
    53:
    54:import hashlib
    55:import json
    56:import re
    57:import threading
    58:from contextlib import contextmanager, suppress
    59:from datetime import UTC, datetime
    60:from pathlib import Path

### Call 203

Command:
    sed -n 1,40p scripts/trackers/github.py
Exit: 0
Output:
    import json
    import os
    import re
    import shutil
    import subprocess
    from pathlib import Path
    from urllib.parse import quote

    ARCHIVE_LABEL = "sdlc"
    DESCRIPTION = "A change tracked by the sdlc plugin"
    # Archived on the local base branch, open until its Close commit reaches the default branch. Never
    # one of the labels `_reconcile()` manages, so nothing removes it.
    LANDED = "landed"
    # An issue triage has recorded, as an inbox entry, on a change's `closes:` line, or as a verdict
    # that closed it; and one waiting on its author for more detail. Neither is ever managed by sync.
    TRIAGED = "triaged"
    NEEDS_INFO = "needs-info"
    NEEDS_INFO_MARKER = "<!-- sdlc:needs-info -->"
    # The labels a holder of the register on issues carries (558), and a retired seed's in their place:

### Call 204

Command:
    sed -n 1,80p scripts/retro.py | grep -n "register\|drop\|GitHub\|gh" 
Exit: 0
Output:
    4:its own names right after: every helper this code shares with the rest of the process (`_git`,
    16:dropped as a last guard (`_scrub()`), so no host's name, path, title or prose reaches a figure,
    17:an insight bundle or a report, and nothing from a host is pooled with this repo's own figures.
    42:sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file

### Call 205

Command:
    sed -n 1,20p scripts/retro.py
Exit: 0
Output:
    """retro — the retrospective's readers, apart from `sdlc.py` so a change to them reads on its own.

    `sdlc.py` loads this file by path, as it loads `metrics.py`, and binds `sdlc` here to a live view of
    its own names right after: every helper this code shares with the rest of the process (`_git`,
    `load_config`, `closed_changes`, `inbox_entries` …) is read as `sdlc.<name>` when it runs, so a
    test's stand-in on the loaded `sdlc` module reaches it. Unlike `metrics.py` and `indicators.py` it
    is not pure, and it is never run on its own: `sdlc.py retro`, `retro-commit`, `tune` (each config
    key beside its figures, for `/sdlc:setup tune`), `hosts` and `harness` are its commands. The tests
    call this file's own names as `sdlc.retro.<name>`.

    In the plugin's own repo alone, with a host list (`.sdlc/hosts.local`, gitignored), it also reads
    the host repos the list names, by git reads alone (`hosts_figures()`). Every figure from them is a
    number, a bool, null or a word of a fixed vocabulary (`_vocabulary()`: the plugin's own skill,
    command, key and template names, its stages and tiers, and the section's own words); each host
    record is reduced to that before anything sums it (`_host_safe()`), and a string outside it is
    dropped as a last guard (`_scrub()`), so no host's name, path, title or prose reaches a figure,
    an insight bundle or a report, and nothing from a host is pooled with this repo's own figures.
    Only `sdlc.py hosts` prints paths, to the terminal.

    `sdlc` is unbound while this file loads, so a default argument here can't read it. What `status`

### Call 206

Command:
    grep -n "_close_apart\|def render_issue" scripts/sdlc.py scripts/closing.py | head -4; git grep -n "can't count such drops\|DROPS_UNCOUNTED\|isn't in that count\|lists them under .unmeasured" -- docs README.md AGENTS.md plugins skills guide | head
Exit: 0
Output:
    scripts/sdlc.py:9550:def render_issue(
    scripts/closing.py:22:where changes land that way makes no commit at all (`_close_apart()`): its issue is the record, and
    scripts/closing.py:3441:    `_close_here()` does or on its issue alone (`_close_apart()`). A merged one landed, so it is no
    scripts/closing.py:3476:    return _close_apart(c) if c.apart else _close_here(c)

### Call 207

Command:
    git grep -n "outside a change (refusals\|friction in a host\|which this retro never reads\|retire_reasons\|Retrospective commit.*holding\|holding the direction doc, the register" -- docs README.md AGENTS.md plugins skills guide templates | head; git grep -n "unmeasured" -- docs/REFERENCE.md | sed -n 1,40p | grep -i "host\|drop"
Exit: 0
Output:
    AGENTS.md:193:is `"pr"`), holding the direction doc, the register, the product doc and the report, nothing else.
    docs/REFERENCE.md:2531:dropped, `vanished` when gone from the doc, unmeasured when a grouped change is
    docs/REFERENCE.md:2560:and in rework and follow-through like any drop. Drops are listed under `unmeasured` only while
    docs/REFERENCE.md:2716:in `unmeasured`: it needs per-test coverage or mutation results no host records here.
    docs/REFERENCE.md:2975:`sdlc.py retro`'s `hosts` is `{"state": "unmeasured", "why": "read only in the plugin's own repo"}`
    docs/REFERENCE.md:2978:is `unmeasured`, `why` `no host list`. Its `versions.setup_recorded` counts the hosts by the
    docs/REFERENCE.md:3049:`hosts.read` (with `hosts.state`, or `hosts.why` when unmeasured), and

### Call 208

Command:
    sed -n 2975,3055p docs/REFERENCE.md | grep -n "unmeasured\|transcript\|session" 
Exit: 0
Output:
    1:`sdlc.py retro`'s `hosts` is `{"state": "unmeasured", "why": "read only in the plugin's own repo"}`
    4:is `unmeasured`, `why` `no host list`. Its `versions.setup_recorded` counts the hosts by the
    20:`name`, `marketplace`, `version` and `enabled` alone, never a path), `session` and `why`. A part
    24:empty scratch directory, with a timeout) and fills `session` from its init event: `probed`,
    28:event's session id, `cwd`, model, MCP servers and plugins are never read. One file a day: a rerun
    29:replaces it, and a bare rerun keeps the day's `session`, so a paid probe is never lost.
    32:`{"state": "unmeasured", "why": "no snapshot: run sdlc.py harness"}`. Otherwise it gives `newest`
    34:`session`), `claude` (`from`, `to`), and `appeared` and `disappeared` per kind (`cli`, `flags`,
    35:`tools`, `commands`, `agents`): `cli` and `flags` compare the two newest snapshots, the session
    36:kinds the two newest with a `session`. A kind null on either side is under `unmeasured`, never all
    45:names; `wraps` lists each `wrap` with `present` here and `elsewhere: unmeasured`. In every other
    46:repo both are `unmeasured`.
    75:`hosts.read` (with `hosts.state`, or `hosts.why` when unmeasured), and

### Call 209

Command:
    sed -n 2955,2992p docs/REFERENCE.md
Exit: 0
Output:
    without `{{hosts}}` renders as before.

    `sdlc.py retro`'s `hosts` is `{"state": "unmeasured", "why": "read only in the plugin's own repo"}`
    in every repo but the plugin's own, which reads no other repo. There, with a host list (below),
    it holds the counts from the listed repos' history, apart from every other figure; with no list it
    is `unmeasured`, `why` `no host list`. Its `versions.setup_recorded` counts the hosts by the
    version their `.sdlc/setup.json` last recorded, which is not the version a host runs (one reading
    the plugin in place runs the clone's), so no host is called behind on it. Each host is read at the
    newer of its base branch and that branch's remote-tracking ref: `hosts.read.at` counts the hosts
    read at each (`remote`, `local`), and `hosts.read.local_why` the local reads by why (`ahead`, the
    local base has commits the remote lacks; `no-tracking`, it has no remote-tracking ref). The scan
    never fetches; `sdlc.py hosts --fetch`, run by you alone, first fetches each host's base branch
    into its remote-tracking ref, nothing else, so the next retrospective reads it as its remote has
    it.

    **What Claude Code offers: `sdlc.py harness`.** Run by you alone, never by a skill, the
    retrospective, the gate or CI, and in neither the read-only list nor the allow rules: it writes
    `.sdlc/reports/harness-<YYYY-MM-DD>.json` in the main checkout, under the folder's own `*`
    `.gitignore`, so a snapshot is never committed. It holds `schema` (1), `taken`, `claude` (the
    version `claude --version` prints), `cli` (the subcommands under `claude --help`'s `Commands:`),

### Call 210

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 211

Command:
    uv run --quiet --script scripts/sdlc.py accept 590
Exit: 1
Output:
      "checks": [
        {
          "name": "The docs name the issue register's history",
          "command": "ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && agents=$(tr -s '[:space:]' ' ' < AGENTS.md) && printf '%s' \"$ref\" | grep -qF '**Where the register was.**' && printf '%s' \"$ref\" | grep -qF 'the window splits into sp
          "exit": 1,
          "passed": false,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "timed_out": false,
      "base": "849677a9052fbd121ef86b20a1fe3df87c8e65b9",
      "problems": [],
      "warnings": []
    }

### Call 212

Command:
    uv run --quiet --script scripts/sdlc.py accept 590 | grep -E '"passed"|"exit"'
Exit: 0
Output:
          "exit": 0,
          "passed": true,
      "passed": true,

### Call 213

Command:
    uv run --group dev ruff check scripts tests plugins 2>&1 | tail -15; uv run --group dev ruff format --check scripts tests plugins 2>&1 | tail -5
Exit: 0
Output:
    E501 Line too long (103 > 100)
        --> scripts/retro.py:4056:101
         |
    4054 |     if register.get("filed") is None:
    4055 |         why = next(iter((register.get("unmeasured") or {}).values()), "")
    4056 |         return f" The register was on GitHub issues, which couldn't be read: unmeasured: {why}.{where}"
         |                                                                                                     ^^^
    4057 |     filed = ", ".join(f"{kind} {n}" for kind, n in sorted(register["filed"].items())) or "none"
    4058 |     retired = sum(sum(by.values()) for by in (register.get("retired") or {}).values())
         |

    Found 1 error.
    9141 + ) -> dict:
    9142 |     """The issue of change `name`, dropped with no commit, as close's archive leaves it."""
         |

    3 files would be reformatted, 286 files already formatted

### Call 214

Command:
    uv run --group dev ruff format --check scripts tests plugins 2>&1 | grep "Would reformat"
Exit: 0
Output:
    (Bash completed with no output)

### Call 215

Command:
    uv run --group dev ruff format --check scripts tests plugins 2>&1 | grep -v "^ \|^$" | head -10
Exit: 0
Output:
    unformatted: File would be reformatted
    749  |         "spans": [
    750  +             {
    751  +                 "backend": s["backend"],
    752  +                 "from": s["from"],
    753  +                 "to": spans[k + 1]["from"] if k + 1 < len(spans) else today.isoformat(),
    754  +             }
    755  |             for k, s in enumerate(spans)
    --------------------------------------------------------------------------------
    2203 |

### Call 216

Command:
    uv run --group dev ruff format scripts tests plugins 2>&1 | tail -2; git status --short; uv run --group dev ruff check scripts tests plugins && uv run --group dev ruff format --check scripts tests plugins | tail -1
Exit: 0
Output:
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/register_github.py
     M scripts/retro.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M tests/conftest.py
     M tests/test_archive.py
     M tests/test_bugs.py
     M tests/test_record_pull_request.py
     M tests/test_register_github.py
     M tests/test_retro.py
     M tests/test_retro_hosts.py
    ?? .sdlc/work/590-retro-reads-the-issue-register/
    ?? tests/issue_history.py
    All checks passed!
    289 files already formatted
    [This command modified 1 file you've previously read: scripts/retro.py. Call Read before editing.]

### Call 217

Command:
    git diff -U0 tests/test_retro.py tests/test_bugs.py | grep -c "^-[^-]"; git diff -U0 tests/test_retro.py tests/test_bugs.py | grep "^@@" 
Exit: 0
Output:
    0
    @@ -1711,0 +1712,140 @@ def test_a_drop_with_no_notes_says_none(tmp_path: Path, capsys) -> None:
    @@ -8874,0 +8875,380 @@ def test_each_wrap_is_listed_with_its_presence(tmp_path: Path) -> None:

### Call 218

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py tests/test_bugs.py tests/test_archive.py tests/test_register_github.py tests/test_record_pull_request.py tests/test_retro_hosts.py tests/test_modules.py tests/test_windows.py tests/test_tune.py tests/test_feature_map.py tests/test_nothing_local.py > /tmp/590-named.log 2>&1; tail -3 /tmp/590-named.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bfoa6nee1. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-590-retro-reads-the-issue-register/175b4bab-357c-4895-be20-cb1caef54921/tasks/bf

### Call 219

Command:
    git grep -n "\`bugs\`, \`\|\"bugs\", \"\|follow_through\`, \`\|\`product\`, \`" -- docs README.md skills AGENTS.md | head; ls .sdlc/work/590-retro-reads-the-issue-register/
Exit: 0
Output:
    skills/setup/SKILL.md:65:**Otherwise** (not `complete`, or the argument `product`, `project` or `reset`), `Read`
    skills/setup/drafts.md:4:> `complete`, or the argument `product`, `project` or `reset`. `SKILL.md` names this file in
    skills/setup/drafts.md:39:by its `docs` key (`process`, `review`, `health`, `product`, `project`), a template override by its
    checks.md
    intent.md
    plan.md
    runs
    spec.md

### Call 220

Command:
    for i in $(seq 170); do grep -qE "passed|failed|error" /tmp/590-named.log 2>/dev/null && tail -c 300 /tmp/590-named.log | grep -qE "in [0-9.]+s" && break; sleep 5; done; tail -3 /tmp/590-named.log
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_only_the_backend_opens_the_register_s_file
    1 failed, 1613 passed in 572.83s (0:09:32)

### Call 221

Command:
    grep -n "test_only_the_backend_opens_the_register_s_file" -B2 -A40 /tmp/590-named.log | grep -E "^[0-9]+-E |assert" | head -15; grep -n "def test_only_the_backend_opens_the_register_s_file" -A30 tests/test_modules.py
Exit: 0
Output:
    789-    )
    790-    assert not set(NAMES_THE_REGISTER) - found, "listed and no longer naming it"
    791-    planted = 'def peek(root):\n    return (root / ".sdlc/work/inbox.md").read_text()\n'
    792-    assert _names_the_register(planted) == {"peek"}, "the control"
    793-
    794-
    795-def test_the_docs_point_to_the_new_modules() -> None:
    796-    """312 R12: AGENTS.md's *Modules loaded by path* names the four modules, and AGENTS.md
    797-    names none of their functions but those `sdlc.py` calls into; CONTRIBUTING.md's Layout has a
    798-    row for each."""
    799-    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    800-    para = agents[agents.index("**Modules loaded by path.**") :]
    801-    para = para[: para.index("\n\n")]
    802-    script = _tree(SDLC_PY)
    803-    layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
    804-    for modvar, path in (("updates", UPDATES_PY), ("ci_reading", CI_READING_PY),
    805-                         ("pr_reading", PR_READING_PY), ("upstream", UPSTREAM_PY),
    806-                         ("pull_review", PULL_REVIEW_PY),
    807-                         ("register_file", REGISTER_FILE_PY),
    808-                         ("register_github", REGISTER_GITHUB_PY)):  # fmt: skip

### Call 222

Command:
    grep -n "(\"retro.py\"" tests/test_modules.py
Exit: 0
Output:
    747:    ("retro.py", "_register_at"): HISTORY,
    748:    ("retro.py", "_seed_follow"): HISTORY,
    749:    ("retro.py", "_restored"): HISTORY,
    750:    ("retro.py", "_bug_texts_at"): HISTORY,
    751:    ("retro.py", "_is_process"): LEAVES_OUT,
    752:    ("retro.py", "_rework"): LEAVES_OUT,
    753:    ("retro.py", "_spend"): LEAVES_OUT,
    754:    ("retro.py", "_skip"): LEAVES_OUT,
    1820:    ("retro.py", "fetch_host"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    1841:    ("retro.py", "fetch_host"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    1937:    ("retro.py", "fetch_host"): [

### Call 223

Command:
    grep -n "^HISTORY =" -A3 tests/test_modules.py
Exit: 0
Output:
    727:HISTORY = "reads what a commit held, which stays a file whatever the backend"
    728-NAMES_IT = "names the path in a message or a report"
    729-LEAVES_OUT = "leaves the path out of what it counts"
    730-NAMES_THE_REGISTER = {

### Call 224

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py 2>&1 | tail -1
Exit: 0
Output:
    204 passed in 27.57s

### Call 225

Command:
    uv run --group dev ruff check scripts tests plugins && uv run --group dev ruff format --check scripts tests plugins | tail -1 && uv run --quiet --script scripts/sdlc.py accept 590 | grep -E '^  "passed"'
Exit: 0
Output:
    All checks passed!
    289 files already formatted
      "passed": true,

### Call 226

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 590 > /tmp/590-check.log 2>&1; echo "exit=$?"; tail -8 /tmp/590-check.log
Exit: 0
Output:
    exit=1
    remote-gate-time 20.661 tests/test_stage_lifecycle.py
    remote-gate-time 2.398 tests/test_stalled.py
    remote-gate-time 2.986 tests/test_unrun.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named - AssertionError: assert {'tests/test_..._history.py']} == {'tests/test_...retro.py': []}
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: sdlc.drop_line reads the state: list it
    Remote gate red (red at gate (2): pytest): run 51893110730

### Call 227

Command:
    grep -n "def test_every_load_of_a_left_out_file_is_named" -A30 tests/test_round_gate.py; grep -n "test_every_load_of_a_left_out_file_is_named" -A12 /tmp/590-check.log | grep "^[0-9]*-E" | head -8
Exit: 0
Output:
    629-    }
    630-    assert unnamed == {path: [] for path in round_gate.TRIGGERS}
    631-    assert "scripts/retro.py" in loads(ROOT / "tests/test_retro.py")
    632-    assert "plugins/factory/scripts/landing.py" in loads(ROOT / "tests/test_train.py")
    633-    assert "tests/train_driver.py" in loads(ROOT / "tests/test_land.py")
    634-
    635-
    636-def test_the_load_scan_can_fail(tmp_path) -> None:
    637-    """The scan above finds each kind of load: a helper imported from `tests/` (and what a
    638-    followed one imports, never an unfollowed one's), a script named by its path, and a script's
    639-    module reached by attribute."""
    640-    (tmp_path / "helper_a.py").write_text("from helper_b import x\nfactory.parking\n", "utf-8")
    641-    (tmp_path / "helper_b.py").write_text("sdlc.metrics\n", encoding="utf-8")
    642-    sample = tmp_path / "test_sample.py"
    643-    sample.write_text(
    644-        "import helper_a\n"
    645-        'mod = _load("x", ROOT / "plugins" / "factory" / "scripts" / "factory.py")\n'
    646-        "def test_x():\n"
    647-        "    sdlc.closing.cmd_close\n",
    648-        encoding="utf-8",

### Call 228

Command:
    grep -rn "round_gate" tests/test_round_gate.py | head -3; f=$(git ls-files | grep "round_gate.py$" | grep -v tests); echo $f; grep -n "TRIGGERS\s*=\|UNTRIGGERED\s*=\|test_retro.py\|train_driver" $f | head -20
Exit: 0
Output:
    tests/test_round_gate.py:2:files `round_gate.TRIGGERS` names unless the round's changed paths (`SDLC_CHANGED`) hold one of
    tests/test_round_gate.py:16:import round_gate
    tests/test_round_gate.py:31:    assert round_gate.left_out(None) == []

### Call 229

Command:
    find . -name "round_gate.py" -not -path "./.claude/*" | head; 
Exit: 0
Output:
    ./tests/round_gate.py

### Call 230

Command:
    grep -n "TRIGGERS\|UNTRIGGERED\|test_retro\|train_driver\|test_bugs" tests/round_gate.py | head -30
Exit: 0
Output:
    5:passing pytest `--round` (`conftest.py`). Under it the `tmp_path` tests of each file in `TRIGGERS`
    23:    "tests/train_driver.py",
    27:TRIGGERS: dict[str, tuple[str, ...]] = {
    30:    "tests/test_retro.py": (
    31:        "tests/test_retro.py",
    39:UNTRIGGERED: dict[str, str] = {
    48:    "scripts/retro.py": "test_retro.py's trigger; test_land.py only empties a cache of it",
    61:    """The files in `TRIGGERS` none of whose triggers is a line of `changed`, sorted: every one
    66:    return sorted(path for path, triggers in TRIGGERS.items() if paths.isdisjoint(triggers))

### Call 231

Command:
    sed -n 1,60p tests/round_gate.py
Exit: 0
Output:
        "plugins/factory/scripts/factory.py": "loaded by every factory test file",
        "tests/factory_helpers.py": "the factory tests' shared helpers",
        "tests/intents.py": "intent text shared by the factory tests",
        "tests/uv_run.py": "the `uv run --script` helper shared by the suite",
        "scripts/closing.py": "close's own, tested by the close and push tests",
        "scripts/run_records.py": "the one reader of a run's records, loaded by both scripts",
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

### Call 232

Command:
    grep -n "def test_no_function_that_decides_by_a_stage_is_left_out" -A30 tests/test_stage_lifecycle.py
Exit: 0
Output:
    939-    assert lifecycles.found_in("board", sample, _reads) == {
    940-        "board.key", "board.got", "board.given", "board.called",
    941-    }  # fmt: skip
    942-    named = [name for group in NAMES.values() for name in group.split()]
    943-    lists = (READERS, RUN_IN_EVERY_STAGE, named, PASSES_ON)
    944-    assert sum(map(len, lists)) == len(set().union(*lists)), "a function is in two lists"
    945-    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), *lists)
    946-    assert not left, "\n".join(left)
    947-
    948-
    949-@pytest.mark.portable
    950-def test_a_function_names_the_stages_its_entry_says() -> None:
    951-    """R17: the stages each function's source names are its entry's, each entry says what it
    952-    makes of every declared stage, and a function that passes the stage on names none. The reading
    953-    is shown on a sample, through a name given the stage and a collection named."""
    954-    sample = (
    955-        "def direct(rec):\n    return rec['stage'] in ('test', 'ship') and rec['x'] == 'plan'\n"
    956-        "def through(rec):\n    at = rec['stage']\n    return at == 'plan' or at in CLOSED\n"
    957-    )
    958-    shared = {"CLOSED": ast.parse("('shipped', 'dropped')").body[0].value}

### Call 233

Command:
    grep -n "^READERS\|^RUN_IN_EVERY_STAGE\|^PASSES_ON\|^NAMES\b\|^NAMES =" tests/test_stage_lifecycle.py; grep -n "def drop_line" -A20 scripts/sdlc.py
Exit: 0
Output:
    9479-    """A dropped change's line for its issue, from its intent's `dropped_at:` (one of `REACHED`,
    9480-    else `unknown`) and the `I<n>` ids on its `proposed:`; None for any other change."""
    9481-    if rec.get("stage") != "dropped":
    9482-        return None
    9483-    reached = (frontmatter_list(intent, "dropped_at") or [""])[0]
    9484-    reached = reached if reached in REACHED else "unknown"
    9485-    proposed = [p for p in rec.get("proposed") or [] if PROPOSED_ID_RE.match(str(p))]
    9486-    return f"<!-- sdlc:dropped reached={reached} proposed={','.join(proposed) or '-'} -->"
    9487-
    9488-
    9489-def issue_drop(issue: dict) -> dict | None:
    9490-    """A change dropped with no commit, as retro counts one (590 R14), from its closed issue
    9491-    (the tracker's `dropped_issues()`): None unless it was closed as not planned and its body's
    9492-    first line is a change's marker. Its `tier` from its `tier: N` label, `created`,
    9493-    `drop_date`, `drop_at` and `days_open` from its times, `dropped_at` and `proposed` from
    9494-    `drop_line()`'s line (`unknown` and [] without it, every value checked again), the `reason`
    9495-    under its intent's `Dropped`, in the body or the comment it overflowed to, and no `metrics`
    9496-    or `sha`: what those hold lives on a `Drop` commit. Issue text is untrusted: nothing else is
    9497-    read from it."""
    9498-    if str(issue.get("stateReason") or "").upper() != "NOT_PLANNED":

### Call 234

Command:
    sed -n 660,690p tests/test_stage_lifecycle.py; grep -n "render_issue\|_drop_record\|cmd_drop\|dropped" tests/test_stage_lifecycle.py | sed -n 1,30p
Exit: 0
Output:
    681:        (("needs-you", "landing"), "test"), (("landing", "landing"), "shipped dropped"),
    689:        (("needs-you", "building", "ready"), "test"), (("landing",) * 3, "shipped dropped"),
    692:        ([], "- spike design ship dropped"), (["approve its spec"], "plan"),
    699:        ((None, None), "- spike test ship shipped dropped"),
    703:        (None, "- spike build test ship shipped dropped"),
    707:        (None, "- plan spike design build ship shipped dropped"),
    711:        (True, "test"), (False, "- plan spike design build ship shipped dropped"),
    714:        (True, "build"), (False, "- plan spike design test ship shipped dropped"),
    717:        (True, "build"), (False, "- plan spike design test ship shipped dropped"),
    720:        (True, "- plan spike design build test ship"), (False, "shipped dropped"),
    723:        (["008"], "- plan spike design build test ship shipped"), ([], "dropped"),
    730:        (("/sdlc:close 008",) * 2, "dropped"),
    734:        ("land, at gate", "test shipped"), ("build, at done", "dropped"),
    737:        (True, "plan design"), (False, "- spike build test ship shipped dropped"),
    743:        (None, "- plan spike design build ship shipped dropped"),
    748:        ("decide D1", "- plan spike design build ship shipped dropped"),
    752:        ((True, False), "shipped dropped"),
    755:        ([NAME], "- plan spike design build test ship shipped"), ([], "dropped"),
    758:        (["008"], "- plan spike design build test ship shipped"), ([], "dropped"),
    762:        (True, "test shipped"), (False, "- plan spike design build ship dropped"),

### Call 235

Command:
    sed -n 690,760p tests/test_stage_lifecycle.py
Exit: 0
Output:
            {"id": "D1", "source": "code round 1", "question": "Keep it?"}]), _cells(
            ("Answers not built · build it first", "test"),
            (None, "- plan spike design build ship shipped dropped"),
        )),
        "board.yours": (_of(lambda rec: board.yours(rec)["words"], column="needs-you",
                            needs=["decide D1"], land_stop=None), _cells(
            ("Escalated · answer D1", "test"),
            ("decide D1", "- plan spike design build ship shipped dropped"),
        )),
        "board._on_board": (_on_board, _cells(
            ((True, True), "- plan spike design build test ship"),
            ((True, False), "shipped dropped"),
        )),
        "board._open_names": (_of(lambda rec: board._open_names([rec])), _cells(
            ([NAME], "- plan spike design build test ship shipped"), ([], "dropped"),
        )),
        "board._mark_waits": (_waited_on, _cells(
            (["008"], "- plan spike design build test ship shipped"), ([], "dropped"),
        )),
        "run_records.landing": (lambda root, stage, capsys: sdlc.run_records.landing(

### Call 236

Command:
    sed -n 786,860p tests/test_stage_lifecycle.py
Exit: 0
Output:
        "sdlc.render_issue": "gives it to the issue's template",
        "closing._close_target": "sets the close's `kind`, which `_close_refusals()` asks of",
        "factory._land_task": "git's index stage in a conflict, never a change's",
        "factory.set_stage": "writes the line, for `cmd_stage()` and `cmd_restart()`, which refuse",
        "holding._change_trees": "gives each open change's to `dep_states()` and `waits_on()`",
        "retro._host_safe": "keeps the stage names of a host's figures that are in the plugin's words",
        "retro.retro": "puts each open change's in the report",
        "run_records.in_train": "gives it to `landing()`",
    }


    def _constants(node: ast.AST) -> set[str]:
        return {n.value for n in ast.walk(node) if isinstance(n, ast.Constant)
                and isinstance(n.value, str)}  # fmt: skip


    def _assigned(body: ast.AST) -> dict[str, ast.AST]:
        """Each plain name `body` assigns, wherever in it, with what it was given."""
        return {n.targets[0].id: n.value for n in ast.walk(body)
                if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}  # fmt: skip

### Call 237

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_stage_lifecycle.py tests/test_round_gate.py 2>&1 | tail -4
Exit: 0
Output:
    tests/test_round_gate.py:630: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named
    1 failed, 117 passed in 35.51s

### Call 238

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named 2>&1 | grep -E "^E " | head -8
Exit: 0
Output:
    E       AssertionError: assert {'tests/test_...r_github.py']} == {'tests/test_...retro.py': []}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Differing items:
    E         {'tests/test_retro.py': ['scripts/register_github.py']} != {'tests/test_retro.py': []}
    E         Use -v to get more diff

### Call 239

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_round_gate.py tests/test_stage_lifecycle.py 2>&1 | tail -1; git grep -n "register_file.py\b" -- docs/CONTRIBUTING.md tests/remote_gate.py | grep -i "round\|trigger" | head
Exit: 0
Output:
    118 passed in 34.78s

### Call 240

Command:
    git grep -n "round_gate\|TRIGGERS" -- docs README.md AGENTS.md .sdlc/*.md | head
Exit: 0
Output:
    .sdlc/SDLC.md:72:(`tests/round_gate.py`), with its lint, format check and pytest run on GitHub Actions on the
    docs/CONTRIBUTING.md:143:`TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
    docs/CONTRIBUTING.md:159:`tests/test_round_gate.py` fails when a trigger path no longer exists, or when one of those files

### Call 241

Command:
    sed -n 136,160p docs/CONTRIBUTING.md; sed -n 68,76p .sdlc/SDLC.md
Exit: 0
Output:
    `./check.sh --rest` (484), run by hand, is pytest alone, told `--rest`, which keeps exactly what
    `--round` left out for the same `SDLC_CHANGED` (an empty set exits 0).
    A bisected prefix of a landing train whose tip's gate was red runs `./check.sh --failed`, this
    repo's `[commands] bisect_check` (564): `tests/failed_gate.py` reads the red attempt the factory
    names (`SDLC_RED_GATE`, `SDLC_RED_ATTEMPT`), and when its tail holds pytest's `N failed` with no
    error and exactly `N` distinct `FAILED` ids, pytest alone runs, told `--failed`, which keeps only
    those ids (none here exits 0); otherwise every step runs, as a plain run. The factory runs it
    only when `./check.sh --failed --remote`, this repo's `[commands] bisect_remote` (572), couldn't
    run: that runs the same ids off this machine, or, with none named, the whole suite there.
    `tests/test_round_gate.py` fails when a trigger path no longer exists, or when one of those files
    comes to import or load repo code that is neither its trigger nor in `UNTRIGGERED`, where each is
    through a fake `gh`, so it stays offline. There is no slow gate: nothing here needs a real
    service. Ship's gate and CI's are `./check.sh` in full. A factory build round's gate is
    `./check.sh --round --remote`, the `round_remote`: `./check.sh --round`, which leaves out the slow
    scratch-repo tests of the landing and the retrospective unless the round touches their code
    (`tests/round_gate.py`), with its lint, format check and pytest run on GitHub Actions on the
    private mirror the clone's `git config gate.mirror` names, and the validates here, holding one
    agent slot while it waits. It needs the network but is never skipped: with no mirror set, or a
    remote that can't reach its gate steps, it exits 75 and the factory runs `./check.sh --round`,
    the `round_check`, here on a gate's share (docs/CONTRIBUTING.md, *The round gate off this

### Call 242

Command:
    uv run --group dev ruff check scripts tests plugins && uv run --group dev ruff format --check scripts tests plugins | tail -1
Exit: 0
Output:
    All checks passed!
    289 files already formatted

### Call 243

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 590 > /tmp/590-check.log 2>&1; echo "exit=$?"; tail -6 /tmp/590-check.log
Exit: 0
Output:
    exit=0

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 244

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_register_history_joins_pages_and_passes_since tests/test_archive.py::test_a_dropped_change_s_issue_carries_the_drop_line tests/test_register_github.py::test_history_counts_members_alone tests/test_register_github.py::test_a_moved_nit_is_filed_once tests/test_register_github.py::test_a_retired_idea_s_reason_is_read tests/test_register_github.py::test_an_entry_edited_in_the_window_is_not_filed_in_it tests/test_register_github.py::test_a_bug_close_retired_is_no_retirement tests/test_register_github.py::test_history_raises_when_github_can_t_be_read tests/test_register_github.py::test_retro_commit_on_issues tests/test_register_github.py::test_a_proposed_retrospective_names_its_seeds_beside_its_count tests/test_bugs.py::test_bugs_on_issues_come_from_the_issues tests/test_bugs.py::test_a_switched_window_sums_both_spans tests/test_bugs.py::test_an_escaped_bug_s_text_on_issues_names_its_finding tests/test_bugs.py::test_an_unreadable_github_is_said_never_zeroed tests/test_retro.py::test_each_change_s_pipeline_counts_are_read_once tests/test_retro.py::test_the_register_is_read_span_by_span tests/test_retro.py::test_a_file_register_s_retro_calls_no_gh tests/test_retro.py::test_register_figures_sum_both_spans tests/test_retro.py::test_a_bug_seed_on_issues_classes_its_change_fix tests/test_retro.py::test_a_file_register_s_retrospective_names_no_seeds tests/test_retro.py::test_a_seed_retired_on_github_follows_through_dropped tests/test_retro.py::test_a_retrospective_on_issues_with_no_seeds_line_is_missing tests/test_retro.py::test_a_milestone_seed_retired_on_github_reads_dropped tests/test_retro.py::test_next_reads_no_comments tests/test_retro.py::test_drops_through_a_pull_request_are_read_from_issues tests/test_retro.py::test_an_issue_drop_reaches_every_reader tests/test_retro.py::test_drops_unmeasured_only_when_unread tests/test_retro.py::test_retro_on_issues_reads_once_and_names_nobody tests/test_retro_hosts.py::test_hosts_name_drops_through_a_pull_request_unmeasured tests/test_record_pull_request.py::test_a_reworks_line_may_name_a_kept_drop
Exit: 0
Output:
    ..............................                                           [100%]
    30 passed in 29.30s

### Call 245

Command:
    uv run --group dev ruff check scripts tests plugins
Exit: 0
Output:
    All checks passed!

### Call 246

Command:
    uv run --quiet --script scripts/sdlc.py accept 590
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs name the issue register's history",
          "command": "ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && agents=$(tr -s '[:space:]' ' ' < AGENTS.md) && printf '%s' \"$ref\" | grep -qF '**Where the register was.**' && printf '%s' \"$ref\" | grep -qF 'window splits into spans'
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
      "base": "849677a9052fbd121ef86b20a1fe3df87c8e65b9",
      "problems": [],
      "warnings": []
    }

### Call 247

Command:
    uv run --group dev ruff format --check scripts tests plugins
Exit: 0
Output:
    289 files already formatted

### Call 248

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_round_gate.py tests/test_stage_lifecycle.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 21%]
    ........................................................................ [ 42%]
    ........................................................................ [ 64%]
    ........................................................................ [ 85%]
    .................................................                        [100%]
    337 passed in 106.42s (0:01:46)

### Call 249

Command:
    git grep -n "Sdlc-Seeds" -- docs AGENTS.md README.md
Exit: 0
Output:
    docs/FEATURES.md:227:- **`Sdlc-Seeds`**: on a retrospective with the register on GitHub issues, the seeds it filed (`none` with none), which the next retrospective's follow-through reads, since the commit holds no register; none on a file r
    docs/REFERENCE.md:512:`Sdlc-Seeds: <ids>` line (`none` with none) follows it, naming the seeds the retrospective filed,
    docs/REFERENCE.md:2554:names its seeds on an `Sdlc-Seeds:` line, beside `Sdlc-Counted` where it is proposed, since the

### Call 250

Command:
    ! git grep -n "can't count such drops" -- docs README.md AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 251

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 590
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/590-retro-reads-the-issue-register/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

