# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4ae42776-2e43-4bcb-8cef-52dcd8dd522a
Task: build

### Call 1

Command:
    ls .sdlc/work/684-drop-dead-id-less-entry-guards && cat .sdlc/work/684-drop-dead-id-less-entry-guards/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - No change in what any command prints for a register `parse_entries()` can produce.
    - `_next_themes()`'s `rank` guard is left alone.

    ## Open questions

    - None.

    ## Approach

    Delete each guard and simplify the expression around it; where a docstring or comment says "or its
    title, with none", drop those words. Before deleting, confirm for each that every caller's entries
    come from `parse_entries()` (or the GitHub register's equivalent, which also gives every entry an
    id), and say in the report which were checked. If one turns out reachable, leave it and say why.
    No new test: the existing status and next-up tests pin the output, and a test for an unreachable
    input would be the same dead case kept alive.
    ?? .sdlc/work/684-drop-dead-id-less-entry-guards/
    313696ed Close 681-early-stages-start-from-the-remote-base
    cc473775 Opening a change and ship's base start from the remote's base
    8c0c0d9a File 2026-12-30-12

### Call 2

Command:
    grep -n 'def _standings\|def next_up\|ids\[t\] or\|if w\["id"\] else\|if not e\["id"\]\|or its title\|with none' scripts/sdlc.py | head -30; grep -n 'r\["id"\] or' tests/test_next_up.py
Exit: 0
Output:
    6228:    """The factory's train under way as `status` shows it (524), None with none or one that won't
    6264:    the next landing (604 R13), then whether a loop runs it and, with none, the command that
    6557:    its tail holding a runner's count (`RUNNER_COUNT_RE`); on a red attempt with none, the tail's
    6558:    last non-empty line; on a green one with none, None. The tail is already masked."""
    7684:    # findings.md ship wrote, never of a change with none, which predates the file.
    9369:    unanswered), or with none a park past its deadline (its supervisor gone before it recorded the
    9541:    (`put_back`): the factory's step, ahead of the landing it stopped; None with none running.
    9874:    offline; 0 with none, or outside git. Numbering calls it only when the counter is missing;
    10860:    plain list with none breaking."""
    11533:    `cmd_publish`, after its approval. A remote with none is nothing to do. Fetched into a mirror,
    12076:    """The text of `path` at `ref`, every byte kept; None with none there."""
    12937:    named it (`retired_entries()`, walked only when a seed has gone), or vanished with none of
    13126:def next_up(home: Path, cfg: dict, holding: list[dict], today: date, reading=_UNREAD) -> dict:
    13270:    # Each still-open `After:` seed, by its id, or its title quoted with none (675 R3).
    13273:        e["title"]: [ids[t] or f'"{t}"' for t in e["after"] if t in open_titles] for e in ideas
    13323:def _standings(
    13334:        if not e["id"]:
    13447:    one (or since the start, with none yet), or any release in that range that raised the major
    13464:        last = "the last retrospective" if since else "the start, with none yet"
    1285:    by = {r["id"] or r["title"]: (r["taken_by"], r.get("waits_on")) for r in rows}

### Call 3

Command:
    sed -n 13126,13145p scripts/sdlc.py; echo ----; sed -n 13255,13345p scripts/sdlc.py; echo ---; grep -n "w\['id'\]" scripts/sdlc.py; sed -n 1275,1290p tests/test_next_up.py
Exit: 0
Output:
                "change": holder[e["title"]],
                "after": after,
    ---
    17926:                name = f"{w['id']} {w['title']}" if w["id"] else w["title"]
        severity = {w["title"]: w["severity"] for w in group["waiting"]}
        assert severity == {"Saving twice": "high", "Merge drafts": None}, severity


    # ---------------------------------------------------------------- 675: where each seed has got to


    def _free_and_held(found: dict) -> dict:
        """Each row of `all`, by its id (or its title, with none), to its `taken_by` and `waits_on`."""
        rows = [r for g in found["all"] for r in [*g["items"], *g["waiting"], *g.get("held", [])]]
        by = {r["id"] or r["title"]: (r["taken_by"], r.get("waits_on")) for r in rows}
        assert len(by) == len(rows), "an entry listed twice"
        return by


    @pytest.mark.portable

### Call 4

Command:
    grep -n 'def _next_themes\|def inbox_entries\|def parse_entries\|^ENTRY_RE\|def nit_entries' scripts/sdlc.py; sed -n 17915,17930p scripts/sdlc.py
Exit: 0
Output:
    2651:def inbox_entries(root: Path) -> list[dict]:
    2663:def parse_entries(text: str) -> list[dict]:
    2766:def nit_entries(root: Path) -> tuple[list[dict], list[str]]:
    13351:def _next_themes(
                    kinds = ", ".join(
                        f"{n} {k}s" if n > 1 else f"{n} {k}"
                        for k in ("bug", "idea", "nit")
                        if (n := t["counts"].get(k))
                    )
                    age = f", oldest {t['age_days']}d" if t["age_days"] is not None else ""
                    print(f"      {t['theme']}  {total} ({kinds}){age}")
            if nxt["waiting"]:
                print(f"    {nxt['waiting']} waiting on earlier seeds")
            if a.get("all"):
                for w in [w for g in nxt["all"] for w in g["waiting"]]:
                    name = f"{w['id']} {w['title']}" if w["id"] else w["title"]
                    print(f"      {name} — waits on {', '.join(w['waits_on'])}")
            if nxt["building"]:
                print(f"    {len(nxt['building'])} being built")
            if a.get("all"):

### Call 5

Command:
    sed -n 2651,2700p scripts/sdlc.py; sed -n 13351,13450p scripts/sdlc.py; grep -n 'def entries\|"id":' scripts/register_github.py | head
Exit: 0
Stages: 0 0
Output:
                "held": [kept(e, by) for e, by in held if entry_theme(e) == name],
            })  # fmt: skip
        return themes, grouped


    def retro_due(home: Path, cfg: dict) -> dict:
        """Whether a retrospective is due, and why: `retro.after_releases` release tags since the last
        one (or since the start, with none yet), or any release in that range that raised the major
        version. Never runs one; `status` and release only say so."""
        since = last_retrospective(home, cfg["git"]["base"])
        every = _release_tags(home, cfg, None)
    707:        self.done.append({"id": ident, "action": "File", "issue": number,
    835:    run.done.append({"id": ident, "action": "Update", "issue": found["issue"],
    859:    run.done.append({"id": ident, "action": "Retire", "issue": number, "url": run._url(number)})
    945:    found = _entry_of({"number": 0}, {"id": 0, "body": entry_comment(ident, chunk),
    993:        out["entries"].append({"id": ident, "kind": kind, "title": e["title"], "goes": goes,
    1005:            out["entries"].append({"id": ident, "kind": None, "title": title, "goes": None,
    1008:            out["already"].append({"id": ident, "title": title, "issue": on["issue"]})
    1294:            retired[ident] = {"id": ident, "kind": kind, "reason": word.group(1), "at": edited,
    1317:        {"id": r["id"], "title": (seen["entries"].get(r["id"]) or {}).get("title") or ""}

### Call 6

Command:
    sed -n 2766,2800p scripts/sdlc.py; grep -n '_standings(' scripts/*.py plugins/factory/scripts/*.py
Exit: 0
Output:
                "id": e["id"],
                "theme": (fields.get("Theme") or "").strip(),
                "title": e["title"],
                "raised": e["date"],
                "by": raised.group(1) if raised else None,
                "pass": raised.group(2) if raised else None,
                "paths": [p.strip().strip("`") for p in paths.split(",") if p.strip()],
                "cost": fields.get("Cost"),
                "value": fields.get("Value"),
                "text": " ".join(e["text"]),
            }
            problems += _nit_problems(e)
            nits.append(nit)
        return nits, problems


    def _nit_problems(e: dict) -> list[str]:
        """What's wrong with one `[nit]` entry, as `nit_entries()` reports it."""
    scripts/sdlc.py:13318:            "all": grouped, "seeds": _standings(ideas, states, holder, taker),
    scripts/sdlc.py:13323:def _standings(

### Call 7

Command:
    grep -n 'open_titles' scripts/sdlc.py
Exit: 0
Output:
    13039:def _seed_state(entry: dict, open_titles: set[str], building: set[str]) -> str:
    13044:    if any(t in open_titles for t in entry["after"]):
    13151:    open_titles = {
    13157:        states.setdefault(e["title"], _seed_state(e, open_titles, building))
    13273:        e["title"]: [ids[t] or f'"{t}"' for t in e["after"] if t in open_titles] for e in ideas

### Call 8

Command:
    sed -n 13146,13160p scripts/sdlc.py
Exit: 0
Output:
        live = {f"{r['id']}-{r['slug']}" for r in holding if r.get("stage") != "dropped"}
        taker = {
            e["title"]: next((c for ref, c in named if c in live and ref_matches(ref, e)), None)
            for e in ideas
        }
        open_titles = {
            e["title"] for e in ideas
            if e["title"] not in states or (holder[e["title"]] and not taker[e["title"]]
                                            and not is_building(e))
        }  # fmt: skip
        for e in ideas:
            states.setdefault(e["title"], _seed_state(e, open_titles, building))
        every = sorted((e for e in ideas if states[e["title"]] == "ready"), key=lambda e: e["date"])
        # High and low are ranked apart from the rules between them, so an entry without a
        # `Priority:` line ranks among the rest exactly as it did before there was one.

### Call 9

Command:
    git grep -nE "title quoted|its title, quoted, with none|or its title, with none|waits_on.*quot" -- README.md docs scripts plugins tests | head; uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py && uv run --group dev pytest -q -n 4 tests/test_next_up.py tests/test_status.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 28ms
    All checks passed!
    2 files already formatted
    ........................................................................ [ 98%]
    .                                                                        [100%]
    73 passed in 3.52s

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 684 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 11.957 tests/test_release.py
    remote-gate-time 8.893 tests/test_release_lifecycle.py
    remote-gate-time 13.799 tests/test_retro_hosts.py
    remote-gate-time 18.299 tests/test_round_gate.py
    remote-gate-time 23.619 tests/test_sdlc.py
    remote-gate-time 4.684 tests/test_setup_lifecycle.py
    remote-gate-time 1.251 tests/test_short_questions.py
    remote-gate-time 3.558 tests/test_unrun.py
    remote-gate-time 15.882 tests/test_windows.py
    remote-gate-time 2.774 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing - assert 'up to 0.5 seconds' in ''
    Remote gate red (red at gate (3): pytest): run 52660087805
    684-drop-dead-id-less-entry-guards: the remote gate warns: the gate mirror's Actions budget runs out in about 1.9 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 11

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing 2>&1 | tail -3; git diff --stat
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.24s
     scripts/sdlc.py       | 13 ++++---------
     tests/test_next_up.py |  4 ++--
     2 files changed, 6 insertions(+), 11 deletions(-)

