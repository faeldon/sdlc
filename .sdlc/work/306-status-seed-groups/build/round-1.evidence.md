# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8e13197b-a34c-4b7f-bd85-2b3340a8591b
Task: build

### Call 1

Command:
    ls .sdlc/work/306-status-seed-groups && cat .sdlc/work/306-status-seed-groups/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      (2026-12-06-2).

    ## Outcome

    - A seed that another lead's draft folder holds is never named for build; its line says which
      draft holds it.
    - A theme's group command names every open idea, bug and nit of that theme that no change or draft
      takes, in the order `/sdlc-factory:build` accepts.
    - Every other next-up line reads as today, and each case has a test.

    ## Approach

    - In `seed_command()` (and its caller in `next_up()`), read `factory_records.seed_drafts()` and
      skip any seed a draft other than its own lead holds, naming the holder.
    - In `_next_themes()`, include the theme's bugs and nits beside its ideas, excluding taken ones.
    - **Moves O3:** status never points the person at a command that would refuse.
    ?? .sdlc/work/306-status-seed-groups/
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32

### Call 2

Command:
    ls .sdlc/work/306-status-seed-groups/runs; grep -n "def seed_command\|def next_up\|def _next_themes\|seed_drafts\|def _group_command\|seed_command(" scripts/*.py plugins/factory/scripts/*.py | head -50
Exit: 0
Output:
    builder.sessions
    scripts/board.py:32:ranked again (`register()`), and `seed_drafts` each seed group `/sdlc-factory:build <register id>`
    scripts/board.py:34:`factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    scripts/board.py:162:        "seed_drafts": sdlc.factory_records.seed_drafts(home, now),
    scripts/factory_records.py:1646:def seed_drafts(home: Path, now: float) -> list[dict]:
    scripts/sdlc.py:8035:def seed_command(rows: list[dict], factory: bool, ignored: bool | None) -> str:
    scripts/sdlc.py:8054:def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:
    scripts/sdlc.py:8112:        return seed_command(rows, factory, ignored)
    scripts/sdlc.py:8251:def _next_themes(

### Call 3

Command:
    sed -n 7980,8360p scripts/sdlc.py && sed -n 1600,1760p scripts/factory_records.py
Exit: 0
Output:
                and ids[-1] not in {row.get("session") for row in rows}
                and now - mtime < AGENT_TIMEOUT
            ):
                state, since = "specifying", mtime
            elif (folder / SPEC_DRAFT).is_file():
                state = "waits"
            else:
                state = "undrafted"
        return {"seed": folder.name, "ids": [i for i, _ in entries], "title": title, "tier": tier,
                "state": state, "since": since, "problems": problems}  # fmt: skip


    def seed_drafts(home: Path, now: float) -> list[dict]:
        """Every seed folder under the main checkout's SEEDS that is still a draft (`seed_draft()`), in
        name order; none when the folder isn't there or won't list."""
        try:
            folders = sorted(p for p in (home / SEEDS).iterdir() if p.is_dir())
        except OSError:
            return []
        return [card for f in folders if (card := seed_draft(f, now)) is not None]

### Call 4

Command:
    grep -n "def cmd_seed" -A140 plugins/factory/scripts/factory.py | grep -n "refus\|draft\|held\|lead\|kind\|nit\|bug\|order" | head -60
Exit: 0
Output:
    144:8327-    """Run the spec-writer on seed `seed`'s draft intent before any change exists, as a session in
    146:8329-    (`_file_draft()`). Writes only in that folder: the scaffold `spec.md` before a first draft,
    147:8330-    the draft and its questions, `runs/spec-writer.sessions` and `runs/costs.jsonl`. `--revise`
    149:8332-    no agent, with no seed folder, no draft intent, or a draft that isn't Tier 2."""
    153:8336-    text, meta, title = _seed_draft(folder)
    154:8337-    refusals = []
    156:8339-        refusals.append(f"no seed folder {rel}: run seed {seed} first")
    158:8341-        refusals.append(f"no draft intent.md in {rel}: draft the intent first")
    160:8343-        refusals.append(f"the draft is tier {meta.get('tier')}: only a Tier 2 has a spec")
    161:8344-    if not refusals and (why := prompt_refusal("spec")):
    162:8345-        refusals.append(why)
    163:8346-    words = read_revision(folder, revise) if revise and not refusals else None
    164:8347-    if revise and not refusals and words is None:
    165:8348-        refusals.append(
    171:8354-    if resumed and not refusals and not ids:
    172:8355-        refusals.append("no spec-writer session to resume: run --task spec first")
    173:8356-    scaffold = None if refusals or resumed else seed_scaffold(main, meta.get("slug") or "", title)
    174:8357-    if not refusals and not resumed and scaffold is None:
    175:8358-        refusals.append("no spec.md template: install sdlc beside the factory")
    176:8359-    if refusals:

### Call 5

Command:
    grep -n "def _other_folders" -A40 plugins/factory/scripts/factory.py; grep -n "def _seed_nits" -A40 plugins/factory/scripts/factory.py | head -50; sed -n 8236,8262p plugins/factory/scripts/factory.py
Exit: 0
Output:
                    out["refusals"].append(
                        f"{i} isn't an open nit: unknown, or an open change takes it"
                    )  # fmt: skip
            elif not (why or why_items) and item is None:
                hint = ""
                if i == ident and opened.is_file():
                    hint = f"; it was opened: finish it with open-seed {i}"
                out["refusals"].append(not_open(i, seeds) + hint)
            if fields["closes"] is None or (item is not None and item.get("issues") is None):
                out["refusals"].append(
                    f"{i}'s Issue: line isn't #N, so its closes: can't be written: fix the entry first"
                )
            title = ENTRY_TITLE_RE.match(texts[i])
            entries.append({
                "id": i, "kind": (item or {}).get("kind") or fields["kind"] or kinds[i],
                "title": (item or {}).get("title") or (title.group(1) if title else None),
                "closes": fields["closes"], "origin": fields["origin"],
            })  # fmt: skip
        if not out["refusals"]:
            out["refusals"] += _other_folders(main, ident, ids)

### Call 6

Command:
    sed -n 1560,1600p scripts/factory_records.py; grep -n "def seed_ids\|def seed_entries" -A15 scripts/factory_records.py; grep -n "def nit_entries" -A40 scripts/sdlc.py | head -60; grep -n "order\|nit\|lead" plugins/factory/skills/build/SKILL.md | head -30
Exit: 0
Output:
    54:order they choose; `/sdlc:ship`, from the change's worktree, is only for a change land refuses
    260:change, and this section doesn't apply. The first id is the group's lead: its folder,
    262:command after `seed` takes the lead alone (`<id>` below). The path makes no worktree, branch,
    274:`seed` writes every entry's text, in the order given, to `<folder>/entry.md` and gives what the
    276:and `origin`), the lead's `kind` and `title`, and the group's `idea` (its ideas and bugs), `fixes`
    277:(its bugs), `nits` (its nits), `closes` (every `Issue:` number), `origin` (`host` when any entry
    284:taken yet, an open change already takes it, or no entry has the id) or an open nit no change takes, an `Issue:` line that isn't
    285:`#N`, an id another seed folder holds (or a lead's folder holding another group: its `--discard`
    293:`/sdlc:intent <id> <id>` drafts one. Take in no nit but the group's. `Write` it to
    300:filled. With `nits`, a Tier 1's Approach holds a `Nits taken in: <id>, <id>.` line naming every
    301:one, and a Tier 2's Problem names each nit id, so the spec-writer puts them on its Requirements'
    317:nit, go straight to S4: its question offers the hold first, which opens the change with no spec,
    319:it never goes stale behind the wait. A nit needs the spec's `Nits taken in:` line, so a group with
    329:the draft's tier, `max_runs`, mode, `ui`, `base`), with `seed` (the lead), `ids`, `tier`, `slug`
    333:Tier 2 with no spec draft and no `depends_on:` wait, or with a nit in its group, a nit of the
    399:an option in that order, labelled as written, `header` the skill's name, and `agent`'s `preview`
    485:in that order, and a rerun finishes one cut short. When the yes came with words, first write them
    773:Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,
    797:Show each change in its order, a change after what it `depends_on`, with its decision, its
    801:this order; only a change it refuses (its `excluded`, such as an irreversible path with no

### Call 7

Command:
    sed -n 256,300p plugins/factory/skills/build/SKILL.md; grep -n "lead.*nit\|nit.*lead" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    refuses the whole group, writing nothing, from anywhere but the main checkout on the base branch,
    for an id that isn't an open seed (each refusal says why: it waits on `After:` seeds no change has
    taken yet, an open change already takes it, or no entry has the id) or an open nit no change takes, an `Issue:` line that isn't
    `#N`, an id another seed folder holds (or a lead's folder holding another group: its `--discard`
    first), a repo whose `.sdlc/work/` is ignored, and a batch: those go through `/sdlc:intent <id>`
    and its `yes, for the factory`.

    **S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read `<folder>/entry.md` and
    the code it names, the process doc's tier table (`/sdlc:intent`'s Step 2: propose the tier, and say
    why in a sentence), and, with `outcomes`, the product doc, to propose `serves:` as its Step 1 does,
    `- **Moves O<n>:**` lines included. For a group, one Problem covers every entry, as
    `/sdlc:intent <id> <id>` drafts one. Take in no nit but the group's. `Write` it to
    `<folder>/intent.md`, in the intent template's shape (`intent_template`): frontmatter with
    `id: NNN`, `slug:`, `tier:`, `stage: plan`, `depends_on:` (`seed`'s `depends_on`, as given,
    `[<n>, <m>]`, left empty for none: never work the numbers out yourself), `serves:` (only with a product doc),
    `origin:` (`seed`'s), `idea:` (`seed`'s `idea`, bare for one, `[<a>, <b>]` for several, left empty
    for none), and `closes:` and `fixes:` from `seed`'s fields when they have any; then
    `# NNN — <title>`, `## Problem`, `## Outcome`, and for a Tier 1 `## Approach`, every section
    filled. With `nits`, a Tier 1's Approach holds a `Nits taken in: <id>, <id>.` line naming every
    3817:    """The path a nit's text leads with (`LEAD_RE`), its pass taken off first; None without one."""

### Call 8

Command:
    grep -n "taken_by" scripts/sdlc.py | head -20; grep -n "def cmd_nits" -A50 scripts/sdlc.py | grep -n "building\|taken" 
Exit: 0
Output:
    2732:    a `Nits taken in:` or held `Retire` line (`taken_by`, `_nit_claims()`), else null. None when
    2750:        n["taken_by"] = taken.get(n["id"])

### Call 9

Command:
    sed -n 2690,2760p scripts/sdlc.py; grep -n "def _nit_claims" -A30 scripts/sdlc.py | head -40
Exit: 0
Output:
    8545-        for i in [*nits_taken_in(p, ids), *retiring]:
    8546-            claims.setdefault(i, p.name)
    8547-    return claims
    8548-
    8549-
    8550-def _claimed_by(entry: dict, claims: list[tuple[str, str]]) -> str | None:
    8551-    """The first open change `claims` (`_open_claims()`) says builds or fixes this entry, by its
    8552-    folder name; None when none does."""
    8553-    return next((name for ref, name in claims if ref_matches(ref, entry)), None)
    8554-
    8555-
    8556-def _as_written(entry: dict | None) -> dict | None:
    8557-    """An entry as its own lines hold it: without `after`, which `parse_entries()` resolves to the
    8558-    title of an entry still in the file, so a neighbour's removal would read as an edit. The
    8559-    `After:` line as written stays in `fields`."""
    8560-    return entry and {k: v for k, v in entry.items() if k != "after"}
    8561-
    8562-
    8563-def _inbox_commit(root: Path, home: Path, state: dict, report: dict) -> int:
    8564-    """`cmd_inbox_commit()`'s work, under its lock: the exit code, with `report` filled in.

### Call 10

Command:
    grep -n "seed_command\|sdlc-factory:build" tests/*.py | head -40; grep -rn "\"command\"\]\|\['command'\]" scripts/sdlc.py scripts/board.py | head
Exit: 0
Output:
    tests/test_metrics.py:563:    `/sdlc-factory:build` naming it and holds only the dialogs naming its `NNN-slug`, so the other
    tests/test_metrics.py:567:        cmd(0, "sdlc-factory:build", "12", "main"),
    tests/test_metrics.py:568:        cmd(1, "sdlc-factory:build", "13", "main"),
    tests/test_metrics.py:578:    assert [e["name"] for e in events if e["kind"] == "skill"] == ["sdlc-factory:build"]
    tests/test_metrics.py:1004:    skill(3, "sdlc-factory:build"), say(4, "approve"), stage(5, "build"), edit(6, "code", 50),
    tests/test_metrics.py:1231:    events = [skill(0, "sdlc-factory:build"), say(1, "approve"),
    tests/test_metrics.py:1980:        _ran(cmd(0, "sdlc-factory:build", "12"), "9.1.10"),
    tests/test_next_up.py:647:STOP_NEXT = "fix its cause, then /sdlc-factory:build 001, or ship it by hand with /sdlc:ship 001"
    tests/test_next_up.py:818:    assert on == ["/sdlc-factory:build 2026-10-02-1", "/sdlc-factory:build 2026-10-01-1"]
    tests/test_next_up.py:859:    assert "→ /sdlc-factory:build 2026-10-01-1 2026-10-02-1  (its ideas as one change)" in out
    scripts/sdlc.py:2631:                    _sh(field["command"].replace("{field}", name)),
    scripts/sdlc.py:3045:                _sh(check["command"]),
    scripts/sdlc.py:3064:                "command": check["command"],
    scripts/sdlc.py:3716:        "command": last["command"] if last else None,
    scripts/sdlc.py:7417:        report["command"], problem = _host_command(rel, "publish", version, tag)
    scripts/sdlc.py:7423:    if report["command"] and not check_only:
    scripts/sdlc.py:7435:                _sh(report["command"]), cwd=home, capture_output=True, encoding="utf-8",
    scripts/sdlc.py:7453:            ("publish command", lambda: not report["command"] or published(), run_command),
    scripts/sdlc.py:7477:    if report["command"] and _git(home, "rev-parse", "-q", "--verify", NOTES_REF) is not None:
    scripts/sdlc.py:12022:            return f"{indent}{item['label']}  {theme}{item['title']}  ({age})  → {item['command']}"

### Call 11

Command:
    sed -n 1210,1310p tests/test_factory_seed.py; sed -n 760,900p tests/test_next_up.py; grep -n "its ideas as one change" scripts/*.py
Exit: 0
Output:
            _entry("2026-10-04", "Saving twice", "bug", "Severity: high"),
            _nit("004-1", "drafts", "2026-10-04"),
        )
        nxt = _next(root, [{"id": "009", "slug": "reopen", "ideas": ["2026-10-01-1"]}])
        seeds = nxt["seeds"]
        assert set(seeds) == {"2026-10-01-1", "2026-10-02-1", "2026-10-03-1", "2026-10-04-1"}
        assert seeds["2026-10-01-1"] == {
            "state": "building", "change": "009-reopen", "after": [], "depends_on": [],
        }  # fmt: skip
        assert seeds["2026-10-04-1"] == {
            "state": "ready", "change": None, "after": [], "depends_on": [],
        }  # fmt: skip
        assert seeds["2026-10-03-1"] == {
            "state": "waiting",
            "change": None,
            "after": [
                {"id": "2026-10-01-1", "title": "Reopen drafts", "open": True, "change": "009-reopen"},
                {"id": "2026-10-02-1", "title": "Share drafts", "open": True, "change": None},
                {"id": None, "title": "Gone drafts", "open": False, "change": None},
    scripts/sdlc.py:12030:                    print(f"      → {group['command']}  (its ideas as one change)")

### Call 12

Command:
    sed -n 12005,12040p scripts/sdlc.py; grep -n "def _nit\b\|def _nit(\|def _entry(\|def _next(\|def _repo(\|def _ideas(" -A12 tests/test_next_up.py | head -80; grep -n "ideas as one\|\"all\"\]\|group\[\"command\"\]\|\"waiting\"" scripts/board.py | head; grep -rn "ideas as one change" docs README.md skills plugins | head
Exit: 0
Output:
    100-
    101-def _close(root: Path, name: str, idea: str) -> None:
    102-    """A change whose intent names `idea`, shipped and then closed on main: a title, quoted, or a
    --
    393:def _entry(day: str, title: str, tag: str = "idea", *lines: str) -> str:
    394-    body = "".join(f"{line}\n" for line in lines)
    395-    return f"## [{day}-1] [{tag}] {title}\n\nWhy it's worth doing.\n{body}\n"
    396-
    397-
    398-@pytest.mark.portable
    399-def test_priority_reads_high_med_low_and_reports_a_bad_word(tmp_path: Path) -> None:
    400-    root = _repo(tmp_path)
    401-    _ideas(
    402-        root,
    403-        _entry("2026-10-01", "Reopen drafts", "idea", "Priority: High"),
    404-        _entry("2026-10-02", "Share drafts", "idea", "Priority: urgent"),
    405-        _entry("2026-10-03", "Sync drafts", "idea", "Priority: med"),
    114:    "wait": "waiting",
    188:        "groups": found["all"],
    docs/REFERENCE.md:859:lines and the command that starts each, the command that takes a theme's ideas as one change, and

### Call 13

Command:
    grep -rn "as one change" --include=* scripts docs skills plugins/factory/README.md README.md 2>/dev/null | grep -v "^Binary" | head; sed -n 850,866p docs/REFERENCE.md
Exit: 0
Output:
    (eval):1: no matches found: --include=*
    under way, the changes it opened, built, landed and parked, and its calls waiting for review,
    linked to the run's `escalations.md`. It is read from autopilot's state and run lock in the git
    common dir, opened read-only and never created, the lock tried only when the state exists. Once
    the run ends, the band says when and why, with a link to its `summary.md`, for a day; a run whose
    loop died says it was interrupted. A card autopilot opened carries an `autopilot` mark. The
    header counts the register's open seeds (every ready or waiting idea and bug no open change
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
    takes its place, or `seed --discard` removes the folder. A change whose `depends_on:` names an

### Call 14

Command:
    grep -rn "as one change\|group.command\|\.command" scripts/board* scripts/static 2>/dev/null | head; ls scripts; grep -rln "ideas as one" . --exclude-dir=.git 2>/dev/null | head
Exit: 0
Output:
    scripts/board.py:1108:            if self.command != "HEAD":
    scripts/board.html:601:      c.gate && c.gate.current && c.gate.command ? h("span", { class: "gate-ran" },
    scripts/board.html:602:        `${c.gate.command}: ${c.gate.summary ? c.gate.summary + ", " : ""}exit ${c.gate.exit}`) : null,
    scripts/board.html:663:    r.command ? h("div", { class: "next" }, h("code", {}, r.command)) : null);
    scripts/board.html:667:// theme's seeds, the command that takes its ideas as one change, and the seeds still waiting.
    scripts/board.html:673:      " ", h("code", {}, next.command))
    scripts/board.html:680:      g.command ? h("div", { class: "next" }, "as one change: ", h("code", {}, g.command)) : null,
    board.html
    board.py
    closing.py
    factory_records.py
    indicators.py
    metrics.py
    retro.py
    sdlc.py
    trackers
    tests/test_next_up.py
    scripts/sdlc.py
    docs/REFERENCE.md
    scripts/board.html

### Call 15

Command:
    grep -n "Issue: line\|isn't .#N\|names build\|sdlc-factory:build <\|theme's ideas\|its ideas" docs/REFERENCE.md skills/status/SKILL.md README.md plugins/factory/README.md | head -20
Exit: 0
Output:
    plugins/factory/README.md:30:Or skip `/sdlc:intent`: `/sdlc-factory:build <register id> …` opens one seed, or a group of them
    docs/REFERENCE.md:648:names is taken by an open change, it can be opened, by `/sdlc-factory:build <id>` or
    docs/REFERENCE.md:657:Each line's command is the one that starts it: `/sdlc-factory:build <id>` when the factory is
    docs/REFERENCE.md:660:while `.sdlc/work/` is ignored and the entry to fix while its `Issue:` line isn't `#N`, and a nits
    docs/REFERENCE.md:683:`/sdlc:intent <id> <id> …` (or `/sdlc-factory:build <id> <id> …`, by the same rule) under a theme
    docs/REFERENCE.md:859:lines and the command that starts each, the command that takes a theme's ideas as one change, and
    docs/REFERENCE.md:861:marked, and named at the top. A seed group `/sdlc-factory:build <register id>` is drafting before
    README.md:123:checkout and the command status names starts a change from one (`/sdlc-factory:build <id>` with
    README.md:197:  the register skips that step: `/sdlc-factory:build <id>` opens and builds it behind one question,

### Call 16

Command:
    sed -n 654,690p docs/REFERENCE.md
Exit: 0
Output:
    2. `[bug]` entries, most severe first, then oldest;
    3. each open milestone's first `Groups:` seed that is ready, in the doc's order;
    4. a seed whose `After:` seeds have all left the register, the next in its series;
    5. nits of cost `S`, one line per theme, oldest theme first;
    6. every other ready idea, oldest first (`idea`);
    7. ideas and bugs marked `Priority: low`, oldest first (`priority low`).

    An entry with no `Priority:` line, or `med`, ranks as it would with none. The first five rules are
    **Ready to build**, what a person or a review already weighed, and the last two **Needs a
    decision**, the seeds no one has ranked, with its `Priority: low` ones counted; status prints them
    under those two headers, ready first. Ten are shown across both, each with
    its `[theme]`, then a count, and `status --all` lists every candidate, grouped by theme, with
    `/sdlc:intent <id> <id> …` (or `/sdlc-factory:build <id> <id> …`, by the same rule) under a theme
    holding two or more ideas: one change that takes them all
    writes every id on its `idea:` line, `idea: [2026-10-24-4, 2026-11-12-2]`, and ship deletes each.
    Several changes open from one run as a batch, its groups separated by `;`, each `<id> … as <slug>
    tier <1|2>`, with `after <slug>` for one that waits on another group and `— <words>` for the
    person's own: `/sdlc:intent 2026-10-24-4 2026-11-12-2 as keep-drafts tier 1; 2026-11-14-1 as
    reopen-drafts tier 2 after keep-drafts`. `sdlc.py groups`, which writes nothing, reads the groups
    against the register and the open changes, refuses an unknown or taken id, a shared slug, an

### Call 17

Command:
    grep -n "nit" skills/intent/SKILL.md | head -20; grep -n "def cmd_groups" -A30 scripts/sdlc.py | grep -n "nit" 
Exit: 0
Output:
    22:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py nits *)'
    61:`[nit]` has no standing there, and is taken as before. A seed that is `waiting` (an `After:` seed
    147:working on this one, a retrospective, a review finding or a nit included. Take it from the seed's
    177:**Open nits, for a Tier 1 change.** A Tier 2 change's spec weighs these instead. List the nits
    181:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py nits --touching <path> <path>
    186:never taken in, so name a nit elsewhere only to say it isn't. `/sdlc:ship` retires each one taken
    316:entry by it. That line is all that marks a seed taken: `status`, `bugs`, `nits` and `groups` read

### Call 18

Command:
    sed -n 52,70p skills/intent/SKILL.md; grep -n "def _group_refusals\|def cmd_groups" -A50 scripts/sdlc.py | grep -in "nit\|is_nit\|unknown" | head
Exit: 0
Output:
    several ids name several, a theme's seeds taken as one change (`status --all` prints the command
    for each theme): draft one Problem covering them all. For an argument of register ids, also read
    each one's standing:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status --json
    ```

    Read `next_up.seeds`, keyed by id. It covers ideas and bugs only: an id the register holds as a
    `[nit]` has no standing there, and is taken as before. A seed that is `waiting` (an `After:` seed
    no change has taken yet) or `building` (an open change already takes it) is named with that
    reason, each `After:` seed with whether a change has taken it, and the run stops; so does an id
    the register has no entry for at all (no entry has that id). A `ready` seed's `depends_on` (the numbers of the changes that took its `After:` seeds) goes
    on the draft's `depends_on:` line, the group's numbers once each, shown in Step 3. Note
    `docs.project.fields` too: the issue fields the repo's project doc turns on, which Step 1 asks
    about. Empty is the usual answer, and then there is nothing to ask. Note whether
    `docs.product` exists, and its `outcomes`: with a product doc, Step 1 asks what the change serves.
    Note `factory.enabled` too: whether `sdlc-factory` is enabled for this repo, read from Claude
    Code's settings files, which decides the form of Step 4's question. It is all this skill knows of

### Call 19

Command:
    grep -n "^factory_records\|factory_records =\|^import time\|^import\b.*time" scripts/sdlc.py | head; grep -n "seed_drafts" tests/*.py | head -5; sed -n 1,80p tests/test_factory_seed.py | grep -n "IDEA\|BUG\|FILED\|BAD_ISSUE\|def _host" 
Exit: 0
Output:
    60:import time
    7533:factory_records = _load_factory_records()
    tests/test_board.py:612:    assert len(json.loads(_get(url + "/state.json")[1])["seed_drafts"]) == 1
    tests/test_board.py:661:    assert st["register"]["count"] == 5 and len(st["seed_drafts"]) == 2
    tests/test_board.py:1763:    assert [(d["seed"], d["state"]) for d in st["seed_drafts"]] == [("2026-11-20-1", "specifying")]
    tests/test_board.py:4170:    return {d["seed"]: d for d in board.state(root)["seed_drafts"]}
    tests/test_board.py:4185:        return {d["seed"]: d for d in st["seed_drafts"]}
    21:IDEA = "2026-12-04-34"
    22:BUG = "2026-12-04-35"
    23:FILED = "2026-12-04-36"
    24:BAD_ISSUE = "2026-12-04-37"
    25:# Two nits; `NIT` is a near id of `IDEA` (`…-3` against `…-34`), never named by it.
    33:## [{IDEA}] [idea] Keep reopened drafts
    37:## [{BUG}] [bug] The drafts list crashes
    44:## [{FILED}] [idea] Show kept drafts
    50:## [{BAD_ISSUE}] [idea] Trim the drafts list
    74:def _host(tmp_path: Path, config: str = "") -> Path:

### Call 20

Command:
    sed -n 18,110p tests/test_factory_seed.py
Exit: 0
Output:
        return {
            p.relative_to(root).as_posix(): p.read_bytes()
            for p in root.rglob("*")
            if p.is_file() and ".git" not in p.relative_to(root).parts
        }


    def _git_state(root: Path) -> dict:
        return {
            "status": _git(root, "status", "--porcelain", "--untracked-files=all"),
            "branches": _git(root, "branch", "--list"),
            "worktrees": _git(root, "worktree", "list", "--porcelain"),
            "head": _git(root, "rev-parse", "HEAD"),
        }


    SEEDS = ".sdlc/reports/seeds"
    # The one file outside a seed folder the seed path may write: `_reports()`'s `.gitignore`, which
    # keeps everything under `.sdlc/reports/` out of git.
    REPORTS_IGNORE = ".sdlc/reports/.gitignore"

### Call 21

Command:
    grep -n "^ENTRY_RE\|^SEED_ENTRY\|^SEEDS\|^SEED_OPENED" scripts/factory_records.py
Exit: 0
Output:
    1551:SEEDS = REPORTS / "seeds"
    1552:SEED_ENTRY = "entry.md"
    1553:SEED_OPENED = "opened"
    1554:ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[[^\]]+\]")

### Call 22

Command:
    uv run --group dev pytest -q tests/test_next_up.py -k "another_draft or themes_group" tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it 2>&1 | tail -15
Exit: 0
Output:
            groups = {g["theme"]: g["command"] for g in _next(root)["all"]}
    >       assert groups["drafts"] == "/sdlc-factory:build 2026-10-02-1 2026-10-03-1 2026-10-04-1"
    E       AssertionError: assert '/sdlc-factor... 2026-10-03-1' == '/sdlc-factor... 2026-10-04-1'
    E
    E         - /sdlc-factory:build 2026-10-02-1 2026-10-03-1 2026-10-04-1
    E         ?                                              -------------
    E         + /sdlc-factory:build 2026-10-01-1 2026-10-02-1 2026-10-03-1
    E         ?                     +++++++++++++

    tests/test_next_up.py:959: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_a_seed_another_draft_holds_names_its_draft
    FAILED tests/test_next_up.py::test_a_themes_group_takes_its_bugs_and_nits - A...
    FAILED tests/test_next_up.py::test_a_themes_group_leaves_out_what_is_taken - ...
    3 failed, 42 deselected in 2.36s

### Call 23

Command:
    grep -n "def ref_matches" -A12 scripts/sdlc.py; grep -n "_next_themes(" scripts/*.py tests/*.py
Exit: 0
Output:
    1624:def ref_matches(ref: str, entry: dict) -> bool:
    1625-    """Whether a reference names this entry: an id its id, a title its title."""
    1626-    kind, value = entry_ref(ref)
    1627-    if kind == "id":
    1628-        return entry.get("id") == value
    1629-    return _seed_title(entry["title"]) == value
    1630-
    1631-
    1632-def same_ref(a: str, b: str) -> bool:
    1633-    """Whether two references name the same thing as written: id to id, title to title."""
    1634-    return entry_ref(a) == entry_ref(b)
    1635-
    1636-
    scripts/sdlc.py:8201:    themes, grouped = _next_themes(
    scripts/sdlc.py:8270:def _next_themes(

### Call 24

Command:
    uv run --group dev pytest -q tests/test_next_up.py -k "another_draft or themes_group" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 41 deselected in 0.79s

### Call 25

Command:
    grep -n "its ideas as one change" scripts/sdlc.py tests/*.py
Exit: 0
Output:
    scripts/sdlc.py:12054:                    print(f"      → {group['command']}  (its ideas as one change)")
    tests/test_next_up.py:513:    assert "      → /sdlc:intent 2026-10-01-1 2026-10-02-1  (its ideas as one change)" in out
    tests/test_next_up.py:859:    assert "→ /sdlc-factory:build 2026-10-01-1 2026-10-02-1  (its ideas as one change)" in out

### Call 26

Command:
    sed -n 470,520p tests/test_next_up.py
Exit: 0
Output:
            root,
            _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
            _entry("2026-10-02", "Sync drafts", "idea", "Theme: drafts"),
            _entry("2026-10-03", "Lint the docs", "idea", "Theme: docs"),
            _nit("004-1", "docs", "2026-10-04"),
            _entry("2026-10-05", "Unthemed one"),
            _entry("2026-10-06", "Unthemed two"),
        )
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
        sdlc.main()
        out = capsys.readouterr().out
        assert "      → /sdlc:intent 2026-10-01-1 2026-10-02-1  (its ideas as one change)" in out
        docs = out.split("    docs\n", 1)[1].split("\n    ", 1)[0]
        assert "→ /sdlc:intent 2026-10-03-1 " not in docs, "one idea and a nit are no theme change"
        assert "2026-10-05-1 2026-10-06-1" not in out, "ideas with no theme share nothing"


    @pytest.mark.portable
    def test_a_change_taking_two_seeds_leaves_both_out(tmp_path: Path) -> None:

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); t = p.read_text()
    t = t.replace("(its ideas as one change)", "(the theme as one change)"); p.write_text(t)
    p = Path("tests/test_next_up.py"); t = p.read_text()
    t = t.replace("(its ideas as one change)", "(the theme as one change)")
    old = '''    assert "→ /sdlc:intent 2026-10-03-1 " not in docs, "one idea and a nit are no theme change"'''
    new = '''    assert "→ /sdlc:intent 2026-10-03-1 2026-10-04-1  (the theme" in docs, "an idea and a nit are (306)"'''
    assert old in t; t = t.replace(old, new)
    old = '''    """R3: a theme holding two or more ideas prints the command that takes them all."""'''
    new = '''    """R3: a theme holding two or more entries, one an idea or a bug, prints the command that
        takes them all (306: its nits too)."""'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    sed -n 840,862p tests/test_next_up.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_status_all_names_build_for_a_theme_with_the_factory_on(
        tmp_path: Path, capsys, monkeypatch
    ) -> None:
        """284: a theme's ideas taken as one change are build's, through status's own printing."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
            _entry("2026-10-02", "Sync drafts", "idea", "Theme: drafts"),
            _nit("004-1", "drafts", "2026-10-04"),
        )
        _factory_on(monkeypatch)
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
        sdlc.main()
        out = capsys.readouterr().out
        assert "→ /sdlc-factory:build 2026-10-01-1 2026-10-02-1  (the theme as one change)" in out
        assert "→ /sdlc-factory:build 2026-10-01-1\n" in out
        assert "→ /sdlc:intent pay down the [drafts] nits" in out, "free words stay intent's"

### Call 28

Command:
    uv run --group dev pytest -q -n auto tests/test_next_up.py tests/test_factory_seed.py tests/test_board.py 2>&1 | tail -15
Exit: 0
Output:
            )
            monkeypatch.chdir(root)
            monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
            sdlc.main()
            out = capsys.readouterr().out
            assert "      → /sdlc:intent 2026-10-01-1 2026-10-02-1  (the theme as one change)" in out
            docs = out.split("    docs\n", 1)[1].split("\n    ", 1)[0]
    >       assert "→ /sdlc:intent 2026-10-03-1 2026-10-04-1  (the theme" in docs, "an idea and a nit are (306)"
    E       AssertionError: an idea and a nit are (306)
    E       assert '→ /sdlc:intent 2026-10-03-1 2026-10-04-1  (the theme' in '      idea  Lint the docs  (65d)  → /sdlc:intent 2026-10-03-1'

    <path-to-clone>/.claude/worktrees/306-status-seed-groups/tests/test_next_up.py:516: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_status_all_offers_a_theme_s_ideas_as_one_change
    1 failed, 501 passed, 29 skipped in 54.14s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_next_up.py"); t = p.read_text()
    old = '''    docs = out.split("    docs\\n", 1)[1].split("\\n    ", 1)[0]
        assert "→ /sdlc:intent 2026-10-03-1 2026-10-04-1  (the theme" in docs, "an idea and a nit are (306)"'''
    new = '''    assert "→ /sdlc:intent 2026-10-03-1 2026-10-04-1  (the theme" in out, "an idea and a nit (306)"'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_next_up.py 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ............................................                             [100%]
    44 passed in 19.72s

### Call 30

Command:
    uv run --group dev pytest -q -rs tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it tests/test_factory_seed.py::test_status_names_build_only_where_seed_takes_it 2>&1 | tail -4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 13.83s

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); t = p.read_text()
    reps = [
    ("""while `.sdlc/work/` is ignored and the entry to fix while its `Issue:` line isn't `#N`, and a nits
    line stays `/sdlc:intent pay down the [<theme>] nits`.""",
    """while `.sdlc/work/` is ignored and the entry to fix while its `Issue:` line isn't `#N`, and a nits
    line stays `/sdlc:intent pay down the [<theme>] nits`. A seed another lead's draft folder holds
    (under `.sdlc/reports/seeds/`, where `/sdlc-factory:build <id> …` drafts a group before the change
    exists) names that draft, `held by seed <lead>'s draft`, never a command build would refuse, and
    a draft's lead names build for the draft's whole group."""),
    ("""`/sdlc:intent <id> <id> …` (or `/sdlc-factory:build <id> <id> …`, by the same rule) under a theme
    holding two or more ideas: one change that takes them all""",
    """`/sdlc:intent <id> <id> …` (or `/sdlc-factory:build <id> <id> …`, by the same rule) under a theme
    holding two or more entries, one of them an idea or a bug: its ideas and bugs as ranked, then its
    nits, leaving out any a draft holds and a nit an open change takes in. One change that takes them all"""),
    ("the command that takes a theme's ideas as one change, and",
     "the command that takes a theme as one change, and"),
    ]
    for a, b in reps:
        assert a in t, a[:40]; t = t.replace(a, b)
    p.write_text(t)
    p = Path("scripts/board.html"); t = p.read_text()
    a = "the command that takes its ideas as one change"
    assert a in t; p.write_text(t.replace(a, "the command that takes the theme as one change"))
    EOF
    sed -n 680,692p docs/REFERENCE.md
Exit: 0
Output:
    An entry with no `Priority:` line, or `med`, ranks as it would with none. The first five rules are
    **Ready to build**, what a person or a review already weighed, and the last two **Needs a
    decision**, the seeds no one has ranked, with its `Priority: low` ones counted; status prints them
    under those two headers, ready first. Ten are shown across both, each with
    its `[theme]`, then a count, and `status --all` lists every candidate, grouped by theme, with
    `/sdlc:intent <id> <id> …` (or `/sdlc-factory:build <id> <id> …`, by the same rule) under a theme
    holding two or more entries, one of them an idea or a bug: its ideas and bugs as ranked, then its
    nits, leaving out any a draft holds and a nit an open change takes in. One change that takes them all
    writes every id on its `idea:` line, `idea: [2026-10-24-4, 2026-11-12-2]`, and ship deletes each.
    Several changes open from one run as a batch, its groups separated by `;`, each `<id> … as <slug>
    tier <1|2>`, with `after <slug>` for one that waits on another group and `— <words>` for the
    person's own: `/sdlc:intent 2026-10-24-4 2026-11-12-2 as keep-drafts tier 1; 2026-11-14-1 as

### Call 32

Command:
    sed -n 655,665p docs/REFERENCE.md && uv run --group dev ruff format scripts/sdlc.py tests/test_next_up.py tests/test_factory_seed.py && uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py tests/test_factory_seed.py
Exit: 0
Output:
    nit, whose `Cost:` and `Value:` rank it), and an `Origin: host` line when it was found using the
    plugin in another repo, never naming which; `/sdlc:intent` proposes it as the change's `origin:`.
    Each line's command is the one that starts it: `/sdlc-factory:build <id>` when the factory is
    enabled (`factory_enabled()`, the settings files alone), which opens and builds it behind one
    question, else `/sdlc:intent <id>`; a seed neither can open names its fix instead, `/sdlc:setup`
    while `.sdlc/work/` is ignored and the entry to fix while its `Issue:` line isn't `#N`, and a nits
    line stays `/sdlc:intent pay down the [<theme>] nits`. A seed another lead's draft folder holds
    (under `.sdlc/reports/seeds/`, where `/sdlc-factory:build <id> …` drafts a group before the change
    exists) names that draft, `held by seed <lead>'s draft`, never a command build would refuse, and
    a draft's lead names build for the draft's whole group. A seed being built is never listed: one an
    open change names on its `idea:` or `fixes:` line, which is all intent writes for it (the register
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files reformatted, 1 file left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    [This command modified 2 files you've previously read: tests/test_next_up.py, scripts/sdlc.py. Call Read before editing.]

### Call 33

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 306 2>&1 | tail -15
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: bci7uvqea). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-306-status-seed-groups/8e13197b-

### Call 34

Command:
    uv run --group dev pytest -q tests/test_next_up.py tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it tests/test_factory_seed.py::test_status_names_build_only_where_seed_takes_it
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..............................................                           [100%]
    46 passed in 46.83s

### Call 35

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py tests/test_factory_seed.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py tests/test_factory_seed.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

### Call 36

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-306-status-seed-groups/8e13197b-a34c-4b7f-bd85-2b3340a8591b/tasks/bci7uvqea.output; for i in $(seq 55); do test -s "$f" && break; sleep 10; done; cat "$f" | tail -15
Exit: 0
Output:
    Plugin directory checks for <path-to-clone>/.claude/worktrees/306-status-seed-groups/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

    [exited with code 0]

### Call 37

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/sdlc.py
     M tests/test_factory_seed.py
     M tests/test_next_up.py
    ?? .sdlc/work/306-status-seed-groups/
    6b28d3ba Close 301-missing-verdict-mends

