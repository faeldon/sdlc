# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 436df6a3-afc9-4fae-85e3-a6dbfbca21ae
Task: build

### Call 1

Command:
    ls .sdlc/work/275-landing-question-sets-impact && cat .sdlc/work/275-landing-question-sets-impact/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_metrics.py tests/test_skills.py`
      should be all green, with the R1–R9 tests among them.
    - `./check.sh` should exit 0: ruff, format check, the full pytest run and
      `claude plugin validate --strict` all clean.
    - `rg -n "yes, with a fix" plugins/ README.md` should print nothing.
    - **The person's check (unattended runs can't do it):** in a host or scratch repo with two ready
      factory changes, one whose approver proposed `major`:
      1. Run `/sdlc-factory:land`.
      2. Check the dialog's preview shows `Impact: major (its approver's)`.
      3. Answer `yes, with a change` with `<NNN> as minor`.
      4. After the train lands, check that the change's commit (`git log --format=%B -1 <its commit>`)
         ends `Sdlc-Landed: by=person impact=minor proposed=major`, and that its `intent.md` reads
         `impact: minor`.
      5. Check the other change's commit has no `impact=` and carries its approver's impact.

    ?? .sdlc/work/275-landing-question-sets-impact/
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py && grep -n "def land_shown\|def land_question\|def read_impact\|def _set_impact\|def _train_begin\|def cmd_land\b\|def cmd_land(\|def _land_readiness\|def land_message\|def _land_commit\|def train_names\|def _train_fix\|def land_signals\|def cli_train\|def cmd_train\|IMPACT_RE\|^IMPACTS\|def names_change\|def _commit_failed" plugins/factory/scripts/*.py
Exit: 0
Output:
         424 plugins/factory/scripts/run_state.py
       15009 total
    plugins/factory/scripts/landing.py:220:def read_impact(folder: Path) -> str | None:
    plugins/factory/scripts/landing.py:224:        if m := factory.IMPACT_RE.match(line):
    plugins/factory/scripts/landing.py:594:def land_shown(batch: list[dict]) -> str:
    plugins/factory/scripts/landing.py:688:def land_signals(
    plugins/factory/scripts/landing.py:817:def land_question(
    plugins/factory/scripts/landing.py:1258:def land_message(
    plugins/factory/scripts/landing.py:1306:def _set_impact(intent: Path, impact: str) -> bool:
    plugins/factory/scripts/landing.py:1420:def _land_readiness(root: Path, folder: Path, by: str) -> dict:
    plugins/factory/scripts/landing.py:1468:def cmd_land(root: Path, ident: str, by: str) -> int:
    plugins/factory/scripts/landing.py:1596:def _land_commit(
    plugins/factory/scripts/landing.py:1617:def _commit_failed(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/landing.py:2012:def _train_fix(root: Path, folder: Path, opened: int | None = None, done: bool = False) -> None:
    plugins/factory/scripts/landing.py:2084:def train_names(root: Path, folder: Path) -> tuple[dict, dict] | None:
    plugins/factory/scripts/landing.py:2196:def cmd_train(
    plugins/factory/scripts/landing.py:2249:def _train_begin(
    plugins/factory/scripts/factory.py:568:def names_change(name: str, ident: str) -> bool:
    plugins/factory/scripts/factory.py:7181:IMPACT_RE = re.compile(r"^\s*- IMPACT:\s*(major|minor|patch|none)\b")
    plugins/factory/scripts/factory.py:9137:def cli_train(root: Path, args) -> int:

### Call 3

Command:
    sed -n 210,235p plugins/factory/scripts/landing.py && echo ---- && sed -n 590,690p plugins/factory/scripts/landing.py && echo ---- && sed -n 810,900p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def cmd_land_check(root: Path, idents: list[str]) -> int:
        """The batch: the ready changes in `ready`'s order (or those named), at most `land.batch`, each
        with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
        whether it calls for the base branch's build (`build`, `build_due()`) and why any is left
        out, the question to ask (`land_question()`), the text the dialog shows beside it
        (`land_shown()`), and `clear`: true when no change in it has a signal, so
        the gate passes itself. Read-only."""
        cfg, warnings = factory.load_config(root)
        picked = [
            r
            for r in factory.ready(root)
            if not idents or any(factory.names_change(r["change"], i) for i in idents)
        ]
        batch, left_out, over = [], [], []
        for r in picked:
            worktree = Path(r["worktree"])
            folder = worktree / factory.work_rel(worktree) / r["change"]
            pre, said = _preflight(folder, worktree)
            unreviewed = _unreviewed_at_test(worktree, folder, cfg)

### Call 4

Command:
    sed -n 900,960p plugins/factory/scripts/landing.py && echo ---- && sed -n 1250,1330p plugins/factory/scripts/landing.py && echo ---- && sed -n 1415,1660p plugins/factory/scripts/landing.py
Exit: 0
Output:
            )  # fmt: skip
        except (subprocess.CalledProcessError, FileNotFoundError):
            return None
        entries, found = done.stdout.split("\0"), []
        i = 0
        while i < len(entries):
            entry = entries[i]
            if len(entry) > 3:
                found.append((entry[:2], entry[3:]))
                if entry[0] in "RC":
                    i += 1
            i += 1
        return found


    def _dirty(root: Path) -> list[str] | None:
        """Every path `root` has uncommitted, untracked ones included (`_status_entries()`). None
        when git fails."""
        entries = _status_entries(root)
        return None if entries is None else [path for _, path in entries]

### Call 5

Command:
    sed -n 2005,2110p plugins/factory/scripts/landing.py && echo ---- && sed -n 2190,2400p plugins/factory/scripts/landing.py
Exit: 0
Output:
            if tree is None:
                return stopping(f"{name}'s worktree is gone: close or drop it by hand")
            mine["worktree"] = str(tree)
            folder = tree / factory.work_rel(tree) / name
            if mine.get("failed"):
                return ejecting(name, mine["failed"], "refusal")
            head = _landing_commit(tree, name)
            if head is None:
                ready_ = _land_readiness(tree, folder, state["by"])
                if ready_["refusal"]:
                    return ejecting(name, ready_["refusal"], "refusal")
                return done("commit", name, before=ready_["before"])
            if mine.get("pre") is None:
                mine["pre"] = head
                mine["on"] = factory._git(tree, "merge-base", f"refs/heads/{base}", head)
        # 2. Each stacked on the one before it; a fix the person asked for made once its change sits
        # there (its conflict resolved), before any gate, so the gate and the review read it (154).
        fix = state.get("fix")
        for name in live:
            mine, tree = state["changes"][name], trees[name]

### Call 6

Command:
    sed -n 9130,9182p plugins/factory/scripts/factory.py && grep -n "^IMPACTS\|IMPACTS =" scripts/sdlc.py plugins/factory/scripts/factory.py && grep -n "BY_VALUES =\|^LANDED" plugins/factory/scripts/factory.py && grep -n "landed\|unreviewed" scripts/metrics.py | head -30
Exit: 0
Output:
    1349:    if landed:
    1375:        "auto": 1 if landed == "auto" else 0,
    1377:        **({"autopilot": 1} if landed == "autopilot" else {}),
    1553:    landed: str | None = None,
    1560:    miss. `first` counts it with `yes`. A change `landed` by the factory has ship and close marked
    1561:    `auto` when its gate passed itself, `autopilot` when autopilot landed it, neither of which a
    1593:    if landed:
    1599:        if landed in ("auto", "autopilot") and stage in ("ship", "close"):
    1600:            out[stage] = landed
    1603:        out[stage] = mark if stage in seen or (landed and stage == "close") else "unknown"
    1834:    landed = requirements(spec)
    1838:        "requirements": len(landed),
    1849:        changed = {k for k in approved.keys() | landed.keys() if approved.get(k) != landed.get(k)}
    1855:        ids = approved.keys() | landed.keys()
    1869:def landed_unreviewed(summary: dict, tip: dict | None) -> None:
    1870:    """`unreviewed=` from the branch tip's `Sdlc-Landed` set on `summary`'s totals, as a count or
    1873:    landed = (tip or {}).get("landed")
    1874:    if not isinstance(landed, dict) or landed.get("by") not in ("auto", "person", "autopilot"):
    1876:    value = landed.get("unreviewed")
    1878:        summary["totals"]["unreviewed"] = value

### Call 7

Command:
    grep -rn "yes, with a fix" --include=*.md --include=*.py . | grep -v "^./.sdlc/work" | grep -v "^./.claude"
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md

### Call 8

Command:
    git grep -n "yes, with a fix" -- . ':!.sdlc/work' ; echo; sed -n 140,165p scripts/metrics.py; grep -n "def parse_trailers" -A40 scripts/metrics.py | grep -n "landed\|=" | head
Exit: 0
Output:
    `Sdlc-Landed: by=<who>` has three values, each kept apart from the others: `person`, whose yes
    passed the batch's gate; `auto`, a batch with no risk signal that passed itself; and `autopilot`
    (216), a change the factory's autopilot landed while the person was away, signals and all. A
    reader that branches on the value names all three. An `autopilot` landing is counted as
    `autopilot=1` in `Sdlc-Totals`, beside `auto=`, and its ship and close read `autopilot` in
    `Sdlc-Happy`, which no first-time rate counts: neither is ever the person's.

    Where a change's finding came from goes on a line of its own, `Sdlc-Origin: <host|self>`, read
    back as `origin`, its text. Close writes it on `Close` commits only, from the intent's `origin:`
    line, and only for one of the two words. A `Close` commit without it was closed before origins
    3:1911-    out: dict = {"stages": {}, "roles": {}, "blocked": {}}
    4:1912-    found = False
    6:1914-        m = re.match(r"^Sdlc-([A-Za-z]+):\s*(.*)$", line.strip())
    9:1917-        found = True
    10:1918-        key, rest = m.group(1).lower(), m.group(2).strip()
    12:1920-            out[key] = rest
    14:1922-        words = rest.split()
    15:1923-        name = words[0] if words and "=" not in words[0] else None
    16:1924-        fields = {}
    18:1926-            k, _, v = word.partition("=")

### Call 9

Command:
    sed -n 1905,1960p scripts/metrics.py; grep -n "landed" tests/test_metrics.py | head; sed -n 100,200p plugins/factory/skills/land/SKILL.md; sed -n 1,20p plugins/factory/skills/land/SKILL.md; sed -n 110,135p plugins/factory/README.md
Exit: 0
Output:
      calls for it (a path its `build_when` matches, or a `[review] sensitive` one, as `/sdlc:ship`
      does by hand), and stops only where you're needed (any other ejection, a train stop, a red
      build, checks changed since your yes that the script's read-only list and the approver haven't
      both cleared, a refused push, a command or agent that fails), naming why and the way on. A
      step that fails on git's lock (another git process holding `index.lock`) is tried again after a
      short wait, a few times, before it stops, and that stop names the lock and never ejects; rerun `/sdlc-factory:land` to go on past it. `train --cancel` stops the loop after the step
      in flight, and one loop runs at a time, under a run lock in the git common dir. Answer
      `yes, with a fix` and name the change, and the fix goes to its own builder, is gated, and every
      reviewer at its depth reads it before it lands; a builder that finds it already made edits
      nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate and
      that review all the same. Your words for it go into the change's
      `decisions.md` as a ticked `(person, fix)` line, never on a command line. A path changed after
      the last review round any other way is a signal, and the commit says so (`unreviewed=<n>`).
      One approval covers the batch, and it **passes itself when no change in it carries a risk
      signal** (a sensitive or irreversible path, `impact: major`, an ESCALATE, an open or assumed
      decision, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
      has seen, a path no review read, a fix made while landing, acceptance checks, skills' cases in
      scope (and any that failed, hit the sandbox or were skipped), undone notes, nits to file),
      recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
      its one question shows what your yes approves, for each change: each acceptance check's name

### Call 10

Command:
    sed -n 670,830p tests/test_land.py && grep -n "^def test.*begin\|^def test.*fix\|^def _\|^def [a-z_]*(" tests/test_train.py | head -80
Exit: 0
Output:
    1428:def test_a_waiting_change_records_what_it_waits_on(tmp_path, capsys) -> None:
    1457:def test_a_resolution_leaves_the_worktree_clean(tmp_path, capsys) -> None:
    1478:def test_a_failed_resolution_leaves_no_marker(tmp_path, capsys) -> None:
    1503:def test_the_train_driver_takes_every_step_a_reading_names() -> None:
    1537:def _loop(root: Path, capsys) -> tuple[int, dict, str]:
    1545:def _committed_step(root: Path, name: str) -> dict:
    1556:def test_train_run_stops_on_a_hand_written_record(tmp_path, capsys, monkeypatch, record, n) -> None:
    1594:def test_train_run_records_each_step(tmp_path, capsys, monkeypatch) -> None:
    1618:def test_the_loop_runs_only_its_named_commands() -> None:
    1636:def _stubbed_loop(
    1659:def _step(nxt: str, **parts) -> dict:
    1664:def test_train_run_stops_at_a_failed_step(tmp_path, capsys, monkeypatch) -> None:
    1680:def _answers(monkeypatch, results: list[dict]) -> list:
    1696:def test_train_run_retries_a_step_that_met_gits_lock(tmp_path, capsys, monkeypatch) -> None:
    1711:def test_train_run_stops_naming_the_lock_once_its_tries_are_spent(
    1731:def test_train_run_never_retries_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    1745:def test_train_run_stops_at_an_agents_problem(tmp_path, capsys, monkeypatch) -> None:
    1755:def test_train_run_stops_at_a_resolve_with_no_conflict(tmp_path, capsys, monkeypatch) -> None:
    1766:def test_train_run_stops_at_the_trains_stop(tmp_path, capsys, monkeypatch) -> None:
    1777:def test_train_run_never_runs_a_prompted_command(tmp_path, capsys, monkeypatch) -> None:

### Call 11

Command:
    sed -n 300,540p tests/test_train.py; grep -n "begin.*fix\|--fix\|fix=" tests/test_*.py | head -20
Exit: 0
Output:
    tests/test_archive.py:590:        ["ship", "001", "--fixed", "F1", "--through", "F1"],
    tests/test_archive.py:599:    """049's ship: `--fixed` and `--through` were the change's own, and this copy's parser
    tests/test_autopilot.py:2439:def test_begin_fixes_the_running_codes_digests(tmp_path, capsys, monkeypatch) -> None:
    tests/test_evals.py:166:    assert hits("ship", "never-ship", {"command": f"{sdlc_py} ship 001 --fixed F1"})
    tests/test_evals.py:545:        ws = Path(tempfile.mkdtemp(prefix="e-", dir=parent))
    tests/test_findings.py:349:    assert " fix=" not in sdlc.findings_trailer(found["entries"])
    tests/test_land.py:3299:        capsys, factory.landing.cmd_train, root, begin=[tree.name], by="person", fix="1=R1"
    tests/test_metrics.py:459:        "Sdlc-Extra: design after_gate=0 revise=0 asked=0 unprompted=1 interrupt=0 fix=0 harness=1 "
    tests/test_metrics.py:485:        "Sdlc-Extra: design after_gate=1 revise=0 asked=0 unprompted=1 interrupt=0 fix=0 "
    tests/test_metrics.py:487:        "Sdlc-Extra: ship after_gate=2 revise=0 asked=0 unprompted=0 interrupt=0 fix=0 "
    tests/test_retro.py:2289:        f"Sdlc-Extra: design after_gate={design} revise=0 asked=0 unprompted=0 interrupt=0 fix=0 "
    tests/test_retro.py:2291:        f"Sdlc-Extra: ship after_gate={ship} revise=0 asked=0 unprompted=0 interrupt=0 fix=0 "
    tests/test_ship_rounds.py:2:marker, `preflight --fixes` scopes the next fresh review to what changed since the last round, and
    tests/test_ship_rounds.py:140:    code, out, err = _run(monkeypatch, capsys, tree, ["preflight", "001", "--fixes", *more])
    tests/test_ship_rounds.py:344:    code, out, err = _run(monkeypatch, capsys, tree, ["preflight", "001", "--fixes", other])
    tests/test_ship_ledger.py:188:    """254 R8: `--confirmed D1,D3`, split as `--fixed` is."""
    tests/test_skills.py:1877:    assert "--fix <NNN>=R<n>" in land.content and '--fix "' not in land.content
    tests/test_skills.py:2280:    """251 R15: the fresh review asks `preflight --fixes` what it reads, a `fixes` round's prompt
    tests/test_skills.py:2284:    assert "sdlc.py preflight <NNN> --fixes --shipping" in fresh
    tests/test_skills.py:2285:    assert fresh.index("--fixes --shipping") < fresh.index('"sdlc:reviewer"')

### Call 12

Command:
    sed -n 3260,3330p tests/test_land.py; grep -n "^def _repo\|^def _ready\|^def _run\b\|^def _run(\|^needs_uv\|^def _folder\|^def _git" tests/test_land.py; sed -n 1860,1885p tests/test_skills.py
Exit: 0
Output:
            text = path.read_text(encoding="utf-8")
            assert "run-cases" not in text and "plugin eval" not in text, path.name


    def test_the_land_skill_passes_a_fixs_id_never_its_words() -> None:
        """A person's words never go in a command line, where a quote or `$(` breaks the command or
        runs: a fix asked at landing is a ticked `(person, fix)` line the skill writes in the change's
        `decisions.md`, after the yes, and `land-fix --ask` takes its id, as build's `--revise` and
        `--words` do."""
        land = frontmatter.load(BY_ID["sdlc-factory:land"])
        assert "Write" in land["allowed-tools"] and "Edit" in land["allowed-tools"]
        assert "--fix <NNN>=R<n>" in land.content and '--fix "' not in land.content
        flat = " ".join(land.content.split())
        assert "- [x] R<n> (person, fix): <their words, as they gave them>" in flat
        assert "The words never go on the command line, only their id" in flat


    def test_land_runs_the_train_unattended() -> None:
        """147 R11, R12: after its question, the land skill runs each change's `accept` and `cases`
        behind the harness's prompt (named, never in a rule), begins the train, and starts

### Call 13

Command:
    sed -n 141,200p tests/test_land.py; git grep -n "leave one out" -- tests | head; git grep -n "approver's impact" -- . ':!.sdlc/work' | grep -v "^tests"
Exit: 0
Output:
        which conflicts; the rebase is left for the landing agent, its resolution is reviewed again at
        the run's depth, and both close in order. Each commit says who passed the gate, and nothing is
        left behind."""
        root = _repo(tmp_path)
        first, second = _ready(root, "first", "first's one"), _ready(root, "second", "second's one")
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and [c["change"] for c in batch["batch"]] == [first.name, second.name]
        assert batch["clear"] is True, batch
        assert [c["impact"] for c in batch["batch"]] == ["minor", "minor"]

    tests/test_land.py:695:        "(yes / yes, with a fix / leave one out / no)"
    tests/test_land.py:722:        "(yes / yes, with a fix / leave one out / no)"
    tests/test_land.py:754:        "git.push says? (yes / yes, with a fix / leave one out / no)"
    tests/test_land.py:820:        assert q.endswith("(yes / yes, with a fix / leave one out / no)")
    tests/test_skills.py:1179:    assert "Write these files and edits: <paths>? (yes / change one / leave one out)" in steps["4"]
    tests/test_train.py:424:        "(yes / yes, with a fix / leave one out / no)"
    plugins/factory/scripts/landing.py:836:    parts = ["each shipped with its approver's impact"]
    plugins/factory/scripts/landing.py:1469:    """Land change `ident`'s first half, in its worktree: the approver's impact on `intent.md`,
    plugins/factory/skills/land/SKILL.md:137:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you
    plugins/factory/skills/land/SKILL.md:211:  assumed decision confirmed. Then it sets the approver's impact, runs `sdlc.py ship` (stamped

### Call 14

Command:
    git grep -n "_train_begin\|cmd_train(" -- plugins scripts | grep -v "def "; sed -n 200,220p plugins/factory/skills/land/SKILL.md; grep -n "impact" plugins/factory/README.md | head -20
Exit: 0
Output:
    - **`commit`**: `land <NNN> --by`, in the change's worktree. It refuses, before writing anything,
      a change whose checks haven't passed on it as it stands or whose cases haven't run. On `--by
      person` it writes each disposition (a carried item's seed held in the change's `entries.md`,
      ticked `→ seed: <id>`; a bug held there with its `Severity:` and `Paths:`, ticked `→ bug: <id>`;
      a dropped one ticked `→ dropped: <reason>`), files each nit to file as a `[nit]` entry with its
      `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:` lines (its `filed_nits`, ids from the
      same `next-entry` call; one already filed for the change is never filed twice), and ticks each
      assumed decision confirmed. Then it sets the approver's impact, runs `sdlc.py ship` (stamped
      shipped, the change's files staged; an untracked file the newest build round's snapshot doesn't
      name, or any with no snapshot, refuses, naming it, as a ship by hand does), adds a `Retire`
      line to `entries.md` for each open nit on a `Nits taken in:` line in its intent's Approach or
      spec's Requirements (its `retired_nits`; an id anywhere else retires nothing), and commits with the change's composed message
      (`Retired nits:`, `Carried forward:`, `Dropped:` and `How to recover:` in it, as ship's). The
      change's branch never edits the register: close files what `entries.md` holds, and retires the
      seed, the bugs and the nits, in its `Close` commit.
    - **`stack`**: `resolve <NNN> --onto <onto>`, the change rebased onto the stacked commit of the
      change before it (the base branch's tip for the first), its records amended in first;
    98:  changes as one batch, in that order, each shipped with the impact its approver proposed and
    130:  signal** (a sensitive or irreversible path, `impact: major`, an ESCALATE, an open or assumed
    632:impact = 3                                 # a major impact; any other impact signal is 1

### Call 15

Command:
    git grep -n "land_shown\|\[\"shown\"\]" -- tests | head -40
Exit: 0
Output:
    tests/test_autopilot.py:455:    shown = out["shown"]
    tests/test_autopilot.py:471:    assert "theme:drafts" in out["shown"].split("Bounds:")[0], "an alternative"
    tests/test_autopilot.py:2074:    shown = out["shown"]
    tests/test_autopilot.py:2502:    budgets = out["shown"].split("Budgets")[1].split("First candidates")[0]
    tests/test_autopilot.py:2506:    budgets = out["shown"].split("Budgets")[1].split("First candidates")[0]
    tests/test_land.py:534:        assert said in batch["shown"], batch["shown"]
    tests/test_land.py:565:    shown = batch["shown"]
    tests/test_land.py:651:    shown = batch["shown"]
    tests/test_land.py:784:        f"  Acceptance checks:\n  - It runs: true\n  Person's steps:\n  - {STEP}" in batch["shown"]
    tests/test_land.py:786:    assert batch["shown"].count("Person's steps") == 1, batch["shown"]
    tests/test_land.py:837:    assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["question"]
    tests/test_land.py:917:    assert factory.landing.land_shown([_entry("007-a", cases=cases)]) == (
    tests/test_land.py:924:    assert factory.landing.land_shown([_entry("007-a", cases=skipped)]).endswith(
    tests/test_land.py:935:    shown = factory.landing.land_shown([
    tests/test_land.py:1802:        in (batch["shown"])
    tests/test_land.py:2090:    shown = factory.landing.land_shown([_entry("008-reopen-drafts", recover=recover)])
    tests/test_land.py:2179:    assert parts[0]["shown"] == (
    tests/test_land.py:2215:    assert entry["undone"][0]["shown"].startswith("filed as a bug, med: The second line")
    tests/test_land.py:2217:    assert f"- {PRE} → filed as a bug, med: The second line" in batch["shown"], batch["shown"]
    tests/test_land.py:3787:    assert "  Escalated:\n  - D1: decided: 30 days\n  - D2: acknowledged: seen\n" in batch["shown"]

### Call 16

Command:
    sed -n 905,960p tests/test_land.py; sed -n 2085,2100p tests/test_land.py; sed -n 555,575p tests/test_land.py; sed -n 645,660p tests/test_land.py
Exit: 0
Output:
        assert ledger.count("→ decided:") == 1 and "50. → decided: " in ledger, ledger
        assert "  - OPTION: 50 — one screen; a second page past it\n" in ledger, "sub-lines kept"


        [c] = batch["batch"]
        assert c["assumed"] == [
            {"id": "D1", "text": "Page at 50? Going with 50.", "default": "50",
             "reason": "50 matches the spec's list; the landing's yes is enough"},
            {"id": "D2", "text": "Log the draft id?", "default": None, "reason": None},
        ], c["assumed"]  # fmt: skip
        shown = batch["shown"]
        assert (
            "  - D1: Page at 50? Going with 50. — assumed: 50 (the approver: 50 matches the spec's "
            "list; the landing's yes is enough)\n  - D2: Log the draft id?\n"
        ) in shown, shown


    @needs_uv
    def test_the_landing_yes_confirms_carried_defaults(tmp_path, capsys) -> None:
        """202 R9: the person's yes ticks each default it showed as confirmed when landing, and

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f in ("tests/test_land.py", "tests/test_train.py"):
        p = Path(f); t = p.read_text()
        t = t.replace("(yes / yes, with a fix / leave one out / no)", "(yes / yes, with a change / leave one out / no)")
        t = t.replace("each shipped with its approver's impact, \"", "each shipped with its approver's impact as shown, or the one you \"\n        \"give, \"")
        t = t.replace("each shipped with its approver's impact, its \"", "each shipped with its approver's impact as shown, or the one you \"\n        \"give, its \"")
        t = t.replace('"impact, its slow gate run once', '"give, its slow gate run once')
        t = t.replace('"impact, its person\'s steps run or confirmed', '"give, its person\'s steps run or confirmed')
        t = t.replace('''"impact, its acceptance checks run as shown, and again as stacked, "''', '''"impact as shown, or the one you give, its acceptance checks run "
                              "as shown, and again as stacked, "''')
        p.write_text(t)
    EOF
    git diff --stat; git grep -n "approver's impact" -- tests
Exit: 0
Output:
     tests/test_land.py  | 24 ++++++++++++++----------
     tests/test_train.py |  8 +++++---
     2 files changed, 19 insertions(+), 13 deletions(-)
    tests/test_land.py:690:        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you "
    tests/test_land.py:715:        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you "
    tests/test_land.py:752:        "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, or the one you "
    tests/test_land.py:2296:        "each shipped with its approver's impact as shown, or the one you "
    tests/test_land.py:2298:        "each shipped with its approver's impact, its agents' nits filed as shown, ",
    tests/test_train.py:419:        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you "

### Call 18

Command:
    sed -n 2285,2305p tests/test_land.py; git diff tests/test_train.py
Exit: 0
Output:
    -        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact, "
    +        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you "
    +        "give, "
             "committed, stacked in this order on main, gated once at the tip (a red tip bisected, "
             "the change at fault left out with why and the rest landed; a conflict resolved by one "
             "landing agent and reviewed again), brought up to date as often as main moves while "
             "landing, up to 4 times, and closed in order, pushed as git.push says? "
    -        "(yes / yes, with a fix / leave one out / no)"
    +        "(yes / yes, with a change / leave one out / no)"
         )
         assert "its builder" not in plain, "one landing agent, never each change's own builder"
         one = factory.landing.land_question(
             [_entry("001-a", checks=[{"name": "x", "command": "true"}])], "t"
         )
         assert one.startswith("Land 1 change in this order, 001-a, each shipped with its approver's "
    -                          "impact, its acceptance checks run as shown, and again as stacked, "
    +                          "impact as shown, or the one you give, its acceptance checks run "
    +                          "as shown, and again as stacked, "
                               "committed, stacked in this "
                               "order on t, gated once at the tip")  # fmt: skip

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); t = p.read_text()
    t = t.replace('''        "each shipped with its approver's impact, its agents' nits filed as shown, ",''',
     '''        "each shipped with its approver's impact as shown, or the one you give, its agents' nits "
            "filed as shown, ",''')
    t = t.replace('''    assert factory.landing.land_shown([_entry("007-a", cases=cases)]) == (
            "007-a\\n"
            "  Skills' cases''', '''    assert factory.landing.land_shown([_entry("007-a", cases=cases)]) == (
            "007-a\\n"
            "  Impact: none proposed\\n"
            "  Skills' cases''')
    t = t.replace('''    assert shown == (
            "007-page-drafts — Drafts are paged\\n"
            "  Acceptance checks:\\n"''', '''    assert shown == (
            "007-page-drafts — Drafts are paged\\n"
            "  Impact: none proposed\\n"
            "  Acceptance checks:\\n"''')
    anchor = "def test_the_dialog_shows_each_disposition_and_assumed_decision() -> None:"
    new = '''def test_land_shown_names_each_changes_impact() -> None:
        """275 R1: each change's impact, right under its title: the approver's part, or none proposed,
        so the yes approves an impact the dialog shows."""
        title = {"title": "Drafts are paged", "problem": "p", "outcome": "o"}
        check = {"name": "It runs", "command": "true"}
        shown = factory.landing.land_shown(
            [_entry("007-a", intent=title, impact="major", checks=[check]), _entry("008-b")]
        )
        assert shown == (
            "007-a — Drafts are paged\\n"
            "  Impact: major (its approver's)\\n"
            "  Acceptance checks:\\n"
            "  - It runs: true\\n"
            "\\n"
            "008-b\\n"
            "  Impact: none proposed"
        ), shown


    '''
    assert anchor in t
    t = t.replace(anchor, new + anchor)
    p.write_text(t)
    EOF
    sed -n 950,985p tests/test_land.py
Exit: 0
Output:
                    {"line": 5, "text": "Rename the flag", "dropped": "the flag went away"},
                ],
                assumed=[{"id": "D1", "text": "Page at 50? Going with 50."}],
                recover=["deploy/: fix forward"],
                nits=[{"shown": "[nit] Rename x (naming, S, low; a.py)"}],
            ),
            _entry("008-plain", intent={"title": "Plain", "problem": "", "outcome": ""}),
        ])  # fmt: skip
        assert shown == (
            "007-page-drafts — Drafts are paged\n"
            "  Impact: none proposed\n"
            "  Acceptance checks:\n"
            "  - It runs: true\n"
            "  Skills' cases (at most $5): ship-basic\n"
            "  Undone notes:\n"
            "  - Page the list → seed: Page the list\n"
            "  - pre-existing: README.md:2: two → " + bug + "\n"
            "  - Rename the flag → dropped: the flag went away\n"
            "  Assumed decisions to confirm:\n"
            "  - D1: Page at 50? Going with 50.\n"

### Call 20

Command:
    sed -n 985,998p tests/test_land.py
Exit: 0
Output:
            "  - D1: Page at 50? Going with 50.\n"
            "  How to recover:\n"
            "  - deploy/: fix forward\n"
            "  Agents' nits to file:\n"
            "  - [nit] Rename x (naming, S, low; a.py)\n"
            "\n"
            "008-plain — Plain"
        )


    @needs_uv
    def test_a_risky_change_is_never_landed_by_auto_whatever_the_skill_says(tmp_path, capsys) -> None:
        """The gate's rule is the script's: `land --by auto` on a change with a risk signal (here the
        approver escalated) is refused before anything is written, and the person's yes lands it."""

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); t = p.read_text()
    t = t.replace('''        "\\n"
            "008-plain — Plain"
        )''', '''        "\\n"
            "008-plain — Plain\\n"
            "  Impact: none proposed"
        )''')
    t = t.replace("agent nit to file, and a change with none of them by its title alone.", "agent nit to file, and a change with none of them by its title and impact alone (275 R1).")
    p.write_text(t)
    EOF
    uv run --group dev ruff format tests/test_land.py tests/test_train.py && uv run --group dev pytest -q tests/test_land.py tests/test_train.py -k "question or shown or dialog" 2>&1 | tail -15
Exit: 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 59ms
    1 file reformatted, 1 file left unchanged
    E         - r's impact as shown, or the one you give, committed, stacked in this order on main, gated once at the tip (a red tip bisected, the change at fault left out with why and the rest landed; a conflict resolved by one landing agent a
    E         + r's impact, committed, stacked in this order on main, gated once at the tip (a red tip bisected...
    E
    E         ...Full output truncated (1 line hidden), use '-vv' to show

    tests/test_train.py:418: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds
    FAILED tests/test_land.py::test_the_landing_question_names_person_steps - ass...
    FAILED tests/test_land.py::test_the_dialog_shows_each_failed_or_skipped_case
    FAILED tests/test_land.py::test_land_shown_names_each_changes_impact - Assert...
    FAILED tests/test_land.py::test_the_dialog_shows_each_disposition_and_assumed_decision
    FAILED tests/test_land.py::test_land_question_names_the_nits - AssertionError...
    FAILED tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once
    7 failed, 2 passed, 295 deselected in 24.18s
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''        lines = [f"{c['change']} — {title}" if title else c["change"]]
            lines += listed("Acceptance checks"'''
    new = '''        lines = [f"{c['change']} — {title}" if title else c["change"]]
            impact = c.get("impact")
            lines.append(f"  Impact: {impact} (its approver's)" if impact else "  Impact: none proposed")
            lines += listed("Acceptance checks"'''
    assert old in t; t = t.replace(old, new)
    old = '''    """What the batch's question calls `as shown`, for the dialog to show beside its yes: each
        change by its name and intent's title, then each part'''
    new = '''    """What the batch's question calls `as shown`, for the dialog to show beside its yes: each
        change by its name and intent's title, its approver's impact (or none proposed) right under
        it (275 R1), then each part'''
    assert old in t; t = t.replace(old, new)
    old = '''    parts = ["each shipped with its approver's impact"]'''
    new = '''    parts = ["each shipped with its approver's impact as shown, or the one you give"]'''
    assert old in t; t = t.replace(old, new)
    old = '''        "(yes / yes, with a fix / leave one out / no)"'''
    new = '''        "(yes / yes, with a change / leave one out / no)"'''
    assert old in t; t = t.replace(old, new)
    old = '''and its four answers, `yes, with a fix`
        among them.'''
    new = '''and its four answers, `yes, with a change`
        (a fix, another impact, or both, 275 R2) among them.'''
    assert old in t; t = t.replace(old, new)
    old = '''    """The batch's question, worded here so the skill never words its own: a clause for the checks'''
    new = '''    """The batch's question, worded here so the skill never words its own: each change shipped
        with its approver's impact or the one the person gives; a clause for the checks'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/landing.py && uv run --group dev pytest -q tests/test_land.py tests/test_train.py -k "question or shown or dialog" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........                                                                [100%]
    9 passed, 295 deselected in 6.19s
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 23

Command:
    git diff --stat && git status --short
Exit: 0
Output:
     plugins/factory/scripts/landing.py | 18 ++++++++-----
     tests/test_land.py                 | 52 ++++++++++++++++++++++++++++----------
     tests/test_train.py                |  8 +++---
     3 files changed, 56 insertions(+), 22 deletions(-)
     M plugins/factory/scripts/landing.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/275-landing-question-sets-impact/

### Call 24

Command:
    sed -n 1,66p tests/test_train.py | grep -n "import\|^sdlc\|^factory\|_load(" ; sed -n 538,560p tests/test_train.py
Exit: 0
Output:
        """R19: the train's state lives in the git common dir, never in a tree; a second `--begin`
        refuses while one is under way, and a later reading carries on where it was."""
        root, trees = _three(tmp_path)
        begun = _begin(root, capsys)
        assert begun["order"] == [t.name for t in trees]
        assert _state_file(root).is_file() and ".git" in _state_file(root).parts, "the common dir"
        assert _git(root, "status", "--porcelain") == "", "the main checkout is untouched"
        drive_train(factory, root, capsys, until=lambda o: o["next"] == "stack")
        code, again = _run(capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person")
        assert code == 1 and "under way" in again["refusals"][0], again
        # A new session: the reading resumes from the state alone.
        readings = drive_train(factory, root, capsys)
        assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [t.name for t in trees]
        assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 3


    @needs_uv
    def test_a_stopped_train_puts_every_unlanded_change_back(tmp_path, capsys) -> None:
        """R11: on a stop, every change not landed goes back to its pre-train commit: its parent is
        its old base again, its tree outside its own folder is its pre-train commit's, a `stop`

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    anchor = "@needs_uv\ndef test_a_stopped_train_puts_every_unlanded_change_back("
    new = '''# ---------------------------------------------------------------- the person's impact (275 R3)


    @pytest.mark.portable
    def test_factory_impacts_match_sdlcs() -> None:
        """275 R3: `factory.py` never imports `sdlc.py`, so its `IMPACTS` is a copy, pinned here."""
        assert factory.IMPACTS == sdlc.IMPACTS


    @needs_uv
    def test_train_begin_stores_the_persons_impact(tmp_path, capsys) -> None:
        """275 R3: `--impact <NNN>=<part>` is stored on that change's train entry; one equal to the
        approver's is no change, and nothing is stored for it."""
        root, trees = _three(tmp_path)
        names = [t.name for t in trees]
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=names, by="person",
                         impacts=["001=major", "2=minor"])  # fmt: skip
        assert (code, out["state"]) == (0, "begun"), out
        changes = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
        assert changes[names[0]]["impact"] == "major"
        assert "impact" not in changes[names[1]], "the approver's minor: no change"
        assert "impact" not in changes[names[2]]


    @needs_uv
    @pytest.mark.parametrize("by", ["auto", "autopilot"])
    def test_train_begin_refuses_an_impact_not_by_person(tmp_path, capsys, monkeypatch, by) -> None:
        """275 R3: only the person's yes carries a changed impact; any other `--by` is refused, and
        no state is written."""
        root, trees = _three(tmp_path)
        monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=[trees[0].name], by=by,
                         impacts=["001=patch"])  # fmt: skip
        assert code == 1 and "--by person" in out["refusals"][0], out
        assert not _state_file(root).exists()


    @needs_uv
    @pytest.mark.parametrize(
        "impacts, said",
        [
            (["004=minor"], "isn't in the batch"),
            (["001=huge"], "isn't one of major, minor, patch, none"),
            (["001"], "isn't one of major, minor, patch, none"),
            (["001=major", "1=patch"], "two impacts"),
        ],
    )
    def test_train_begin_refuses_an_impact_outside_the_batch_or_the_values(
        tmp_path, capsys, impacts, said
    ) -> None:
        """275 R3: a change not in the batch, a value not among the four, or one change named with two
        values: refused before any state is written."""
        root, trees = _three(tmp_path)
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=[t.name for t in trees[:2]],
                         by="person", impacts=impacts)  # fmt: skip
        assert code == 1 and said in out["refusals"][0], out
        assert not _state_file(root).exists()
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=[trees[0].name], by="person",
                         impacts=["001=major", "001=major"])  # fmt: skip
        assert code == 0, "the same value twice is one value"


    '''
    assert anchor in t
    t = t.replace(anchor, new + anchor)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "impact" 2>&1 | tail -8
Exit: 0
Output:
    FAILED tests/test_train.py::test_train_begin_stores_the_persons_impact - Type...
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_not_by_person[auto]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_not_by_person[autopilot]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts0-isn't in the batch]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts1-isn't one of major, minor, patch, none]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts2-isn't one of major, minor, patch, none]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts3-two impacts]
    8 failed, 187 deselected in 19.02s

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    t = t.replace('(["004=minor"], "isn\'t in the batch"),', '(["003=minor"], "isn\'t in the batch"),')
    p.write_text(t)

    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text()
    old = 'IMPACT_RE = re.compile(r"^\\s*- IMPACT:\\s*(major|minor|patch|none)\\b")'
    assert old in t
    t = t.replace(old, '''# The release impacts, a copy of `sdlc.py`'s `IMPACTS`, pinned by `tests/test_train.py`: what a
    # person may give a change at the landing (`train --begin --impact`, 275).
    IMPACTS = ("major", "minor", "patch", "none")
    ''' + old)
    old = '''    arg("--fix", metavar="NNN=R<n>", help="with --begin: the person's fix to make"),
    )
    def cli_train(root: Path, args) -> int:
        return landing.cmd_train(
            root, args.begin, args.by, args.eject, args.stop, args.run, args.cancel, args.fix
        )'''
    new = '''    arg("--fix", metavar="NNN=R<n>", help="with --begin: the person's fix to make"),
        arg("--impact", action="append", metavar="NNN=<part>",
            help="with --begin: the impact the person gives a change"),
    )
    def cli_train(root: Path, args) -> int:
        return landing.cmd_train(
            root, args.begin, args.by, args.eject, args.stop, args.run, args.cancel, args.fix,
            args.impact,
        )'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)

    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    fix: str | None = None,
    ) -> int:
        """The landing train. `--begin <NNN…> --by auto|person` starts one over the named ready
        changes in `ready`'s order, refused while one is under way (R19).'''
    new = '''    fix: str | None = None,
        impacts: list[str] | None = None,
    ) -> int:
        """The landing train. `--begin <NNN…> --by auto|person` starts one over the named ready
        changes in `ready`'s order, refused while one is under way (R19), with the person's own
        impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3).'''
    assert old in t; t = t.replace(old, new)
    old = "        return _train_begin(main, cfg, begin, by, fix)"
    new = "        return _train_begin(main, cfg, begin, by, fix, impacts)"
    assert old in t; t = t.replace(old, new)
    old = '''def _train_begin(
        main: Path, cfg: dict, idents: list[str], by: str | None, fix: str | None = None
    ) -> int:'''
    new = '''def _train_begin(
        main: Path,
        cfg: dict,
        idents: list[str],
        by: str | None,
        fix: str | None = None,
        impacts: list[str] | None = None,
    ) -> int:'''
    assert old in t; t = t.replace(old, new)
    old = '''        stored = {"change": at["change"], "ask": ask, "round": None, "done": False}
        tip ='''
    new = '''        stored = {"change": at["change"], "ask": ask, "round": None, "done": False}
        given, why = _persons_impacts(picked, by, impacts or [])
        if why:
            return factory.emit({"refusals": [why]}, 1)
        tip ='''
    assert old in t; t = t.replace(old, new)
    old = '''                          "fault": None, "rounds_before": before[r["change"]],
                              **approved[r["change"]]}'''
    new = '''                          "fault": None, "rounds_before": before[r["change"]],
                              **approved[r["change"]],
                              **({"impact": given[r["change"]]} if r["change"] in given else {})}'''
    assert old in t; t = t.replace(old, new)
    old = '''def _change_checkouts(main: Path) -> dict[str, Path]:'''
    new = '''def _persons_impacts(
        picked: list[dict], by: str | None, impacts: list[str]
    ) -> tuple[dict[str, str], str | None]:
        """The impacts the person gave at the landing (275 R3), each `<NNN>=<part>`, by change: only
        on `--by person`, each change in the batch, each part one of `IMPACTS`, one part a change.
        One equal to the approver's (`read_impact()`) is no change, and left out. Or why not."""
        if impacts and by != "person":
            return {}, ("train --begin --impact needs --by person: an impact is given in the person's "
                        "yes")  # fmt: skip
        given: dict[str, str] = {}
        for item in impacts:
            ident, _, part = item.partition("=")
            if part not in factory.IMPACTS:
                return {}, f"--impact {item}: {part!r} isn't one of {', '.join(factory.IMPACTS)}"
            at = next((r for r in picked if factory.names_change(r["change"], ident)), None)
            if at is None:
                return {}, f"--impact names {ident}, which isn't in the batch"
            if given.setdefault(at["change"], part) != part:
                return {}, f"--impact gives {at['change']} two impacts: {given[at['change']]}, {part}"
        out = {}
        for name, part in given.items():
            tree = Path(next(r["worktree"] for r in picked if r["change"] == name))
            if read_impact(tree / factory.work_rel(tree) / name) != part:
                out[name] = part
        return out, None


    def _change_checkouts(main: Path) -> dict[str, Path]:'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/ tests/test_train.py && uv run --group dev pytest -q tests/test_train.py -k "impact" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 4 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 187 deselected in 32.13s
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 27

Command:
    grep -n "proposes no" plugins/factory/scripts/landing.py; sed -n 1025,1060p tests/test_metrics.py; grep -n "^metrics\|_load\|import" tests/test_metrics.py | head
Exit: 0
Output:
        s = metrics.summarize([*LANDED, say(9, "approve")], {}, CFG, "factory", 1, "person")
        metrics.landed_unreviewed(s, tip)
        back = metrics.parse_trailers("\n".join(metrics.trailers(s)))
        assert back["totals"]["unreviewed"] == unreviewed and back["totals"]["auto"] == 0
        bare = metrics.summarize(LANDED, {}, CFG, "factory", 1, "auto")
        metrics.landed_unreviewed(bare, metrics.parse_trailers("Sdlc-Landed: by=auto"))
        assert "unreviewed" not in bare["totals"], "a landing with nothing unreviewed"
        unlanded = metrics.summarize(LANDED, {}, CFG, "factory", 1)
        metrics.landed_unreviewed(unlanded, None)
        assert "unreviewed" not in unlanded["totals"], "never on a change no landing made"
    8:from __future__ import annotations
    10:import importlib.util
    11:import json
    12:import re
    13:import subprocess
    14:from datetime import UTC, datetime, timedelta
    15:from pathlib import Path
    17:import pytest
    20:_spec = importlib.util.spec_from_file_location("sdlc_metrics_test", ROOT / "scripts" / "metrics.py")
    21:metrics = importlib.util.module_from_spec(_spec)

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_metrics.py"); t = p.read_text()
    anchor = '@pytest.mark.parametrize("unreviewed", [2, "unknown"])\ndef test_a_landing_with_unreviewed_paths_carries_them_to_totals('
    new = '''def test_sdlc_landed_reads_back_impact_and_proposed() -> None:
        """275 R5: a landing whose person changed the impact says so on `Sdlc-Landed`, `impact=` and
        `proposed=` before any `unreviewed=`, read back as fields of `landed`, and the module's
        contract documents both."""
        tip = metrics.parse_trailers("Sdlc-Landed: by=person impact=minor proposed=major unreviewed=2")
        assert tip["landed"] == {"by": "person", "impact": "minor", "proposed": "major", "unreviewed": 2}
        unset = metrics.parse_trailers("Sdlc-Landed: by=person impact=patch proposed=unset")
        assert unset["landed"] == {"by": "person", "impact": "patch", "proposed": "unset"}
        doc = " ".join(metrics.__doc__.split())
        assert "`impact=<part>`" in doc and "`proposed=<part|unset>`" in doc, "documented"


    '''
    assert anchor in t; t = t.replace(anchor, new + anchor); p.write_text(t)

    p = Path("tests/test_land.py"); t = p.read_text()
    anchor = "@needs_uv\ndef test_a_risky_change_is_never_landed_by_auto_whatever_the_skill_says("
    new = '''# ---------------------------------------------------------------- the person's impact (275)


    def _given(root: Path, capsys, tree: Path, *impacts: str) -> dict:
        """A train of one begun by the person's yes, with the impacts they gave, then its `land`."""
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=[tree.name], by="person",
                         impacts=list(impacts))  # fmt: skip
        assert (code, out["state"]) == (0, "begun"), out
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        return out


    def _landed_impact(tree: Path) -> str:
        rel = f".sdlc/work/{tree.name}/intent.md"
        return factory.frontmatter(_git(tree, "show", f"HEAD:{rel}")).get("impact")


    @needs_uv
    def test_a_batch_landed_with_a_changed_impact_stamps_it(tmp_path, capsys) -> None:
        """275 R4: the person's impact, stored on the change's train entry, is the one its commit's
        `intent.md` reads; the approver's `decision.md` is left as it was."""
        root = _repo(tmp_path)
        tree = _ready(root, "stamped", "stamped's one", impact="major")
        _given(root, capsys, tree, "001=minor")
        assert _landed_impact(tree) == "minor"
        assert factory.landing.read_impact(_folder(tree)) == "major", "the approver's record stands"


    @needs_uv
    def test_a_batch_landed_without_a_change_keeps_the_approvers(tmp_path, capsys) -> None:
        """275 R4, R5: with no impact given, or one equal to the approver's, the commit reads the
        approver's, and its trailer is today's, byte for byte."""
        root = _repo(tmp_path)
        for slug, given in (("kept", ()), ("same", ("002=major",))):
            tree = _ready(root, slug, f"{slug}'s one", impact="major")
            code, out = _run(capsys, factory.landing.cmd_train, root, begin=[tree.name], by="person",
                             impacts=list(given))  # fmt: skip
            assert code == 0, out
            num = tree.name.split("-")[0]
            code, out = _run(capsys, factory.landing.cmd_land, tree, num, "person")
            assert (code, out["state"]) == (0, "committed"), out
            assert _landed_impact(tree) == "major"
            assert _git(tree, "log", "-1", "--format=%B").splitlines()[-1] == "Sdlc-Landed: by=person"
            factory.landing.write_train(root, None)


    @needs_uv
    def test_a_changed_impact_is_recorded_on_sdlc_landed(tmp_path, capsys) -> None:
        """275 R5: the commit says whose impact it is, `impact=` and `proposed=` after `by=` and
        before any `unreviewed=`."""
        root = _repo(tmp_path)
        tree = _ready(root, "recorded", "recorded's one", impact="major")
        _given(root, capsys, tree, "1=minor")
        body = _git(tree, "log", "-1", "--format=%B")
        assert body.splitlines()[-1] == "Sdlc-Landed: by=person impact=minor proposed=major", body
        message = factory.landing.land_message(
            tree, _folder(tree), "person", False, (), ["README.md"], persons="patch", proposed=None
        )
        assert message.splitlines()[-1] == (
            "Sdlc-Landed: by=person impact=patch proposed=unset unreviewed=1"
        )


    @needs_uv
    def test_a_persons_impact_lands_a_change_with_none_proposed(tmp_path, capsys) -> None:
        """275 R6: an approver who proposed no impact no longer stops the landing when the person
        gave one; the batch still carries the signal, so it is never clear."""
        root = _repo(tmp_path)
        tree = _ready(root, "unproposed", "unproposed's one")
        decision = _folder(tree) / "decision.md"
        decision.write_text("DECISION: READY\\n\\nIt does what it says.\\n", encoding="utf-8")
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert "decision.md proposes no `- IMPACT:`" in batch["batch"][0]["signals"], batch
        assert batch["clear"] is False
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "no impact to set" in out["refusals"][0], "none given: refused as today"
        _given(root, capsys, tree, "001=patch")
        assert _landed_impact(tree) == "patch"
        body = _git(tree, "log", "-1", "--format=%B")
        assert body.splitlines()[-1] == "Sdlc-Landed: by=person impact=patch proposed=unset", body


    @needs_uv
    def test_a_changed_impact_never_clears_a_batch(tmp_path, capsys) -> None:
        """275 R7: the signals read only the approver's `decision.md`: an approver's `major` stays
        `impact: major`, the batch not clear and `land --by auto` refused, whatever the person gave;
        and no self-approving `--begin` carries an impact."""
        root = _repo(tmp_path)
        tree = _ready(root, "major", "major's one", impact="major")
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=[tree.name], by="auto",
                         impacts=["001=minor"])  # fmt: skip
        assert code == 1 and "--by person" in out["refusals"][0], out
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=[tree.name], by="person",
                         impacts=["001=minor"])  # fmt: skip
        assert code == 0, out
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        entry = batch["batch"][0]
        assert "impact: major" in entry["signals"] and "impact" in entry["signal_kinds"], entry
        assert (entry["impact"], batch["clear"]) == ("major", False)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "the gate is the person's" in out["refusals"][0], out
        assert "impact: major" in out["refusals"][0]


    '''
    assert anchor in t; t = t.replace(anchor, new + anchor); p.write_text(t)
    EOF
    grep -n '"impact: major"\|impact: {' plugins/factory/scripts/landing.py | head; uv run --group dev ruff format tests/ >/dev/null; uv run --group dev pytest -q tests/test_land.py tests/test_metrics.py -k "impact" 2>&1 | tail -10
Exit: 0
Output:
    769:        add("impact", "impact: major")
    1319:            lines[i] = f"impact: {impact}\n"
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E       AssertionError: documented
    E       assert ('`impact=<part>`' in "What a change cost, from this repo's Claude Code session transcripts: its timeline, read once at close and written as...unds and token spans as lower: a harness entry of a shape not named above still lo

    tests/test_metrics.py:1060: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_batch_landed_with_a_changed_impact_stamps_it
    FAILED tests/test_land.py::test_a_changed_impact_is_recorded_on_sdlc_landed
    FAILED tests/test_land.py::test_a_persons_impact_lands_a_change_with_none_proposed
    FAILED tests/test_metrics.py::test_sdlc_landed_reads_back_impact_and_proposed
    4 failed, 2 passed, 330 deselected in 27.93s
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()

    # _land_readiness: the impact is the person's, else the approver's
    old = '''    out: dict = {"refusal": None, "before": [], "pre": None, "unreviewed": (), "impact": None}
        out["meta"] = meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        out["impact"] = impact = read_impact(folder)'''
    new = '''    out: dict = {"refusal": None, "before": [], "pre": None, "unreviewed": (), "impact": None}
        out["meta"] = meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        out["proposed"] = read_impact(folder)
        out["persons"] = persons_impact(root, folder)
        out["impact"] = impact = out["persons"] or out["proposed"]'''
    assert old in t; t = t.replace(old, new)
    old = '''    (`accept`, `cases`); and what the landing reads on the way (`meta`, `impact`, `pre`,
        `unreviewed`).'''
    new = '''    (`accept`, `cases`); and what the landing reads on the way (`meta`, `pre`, `unreviewed`,
        and `impact`: the person's from the train (`persons`, 275 R4, R6), else the approver's
        (`proposed`)).'''
    assert old in t; t = t.replace(old, new)

    # cmd_land
    old = '''    meta, impact, pre, unreviewed = (ready_[k] for k in ("meta", "impact", "pre", "unreviewed"))'''
    new = '''    meta, impact, pre, unreviewed = (ready_[k] for k in ("meta", "impact", "pre", "unreviewed"))
        whose = {"persons": ready_["persons"], "proposed": ready_["proposed"]}'''
    assert old in t; t = t.replace(old, new)
    assert t.count("if why := _land_commit(root, folder, by, nits, unreviewed):") == 2
    t = t.replace("if why := _land_commit(root, folder, by, nits, unreviewed):",
                  "if why := _land_commit(root, folder, by, nits, unreviewed, **whose):")
    old = '''    """Land change `ident`'s first half, in its worktree: the approver's impact on `intent.md`,'''
    new = '''    """Land change `ident`'s first half, in its worktree: the impact on `intent.md` (the one the
        person gave at `train --begin`, else the approver's, 275 R4),'''
    assert old in t; t = t.replace(old, new)

    # _land_commit
    old = '''def _land_commit(
        root: Path, folder: Path, by: str, nits: list[str], unreviewed: list[str] | None
    ) -> str | None:
        """The landing's one commit of what `sdlc.py ship` staged, with `land_message()`: None, or
        why it failed, in git's own words (the tail of its stderr, else its stdout)."""
        _, cfg_out, _ = factory._sdlc(["config"], root)
        refs = ((cfg_out or {}).get("archive") or {}).get("ids_from") == "github"
        message = land_message(root, folder, by, refs, nits, unreviewed)'''
    new = '''def _land_commit(
        root: Path,
        folder: Path,
        by: str,
        nits: list[str],
        unreviewed: list[str] | None,
        persons: str | None = None,
        proposed: str | None = None,
    ) -> str | None:
        """The landing's one commit of what `sdlc.py ship` staged, with `land_message()`: None, or
        why it failed, in git's own words (the tail of its stderr, else its stdout)."""
        _, cfg_out, _ = factory._sdlc(["config"], root)
        refs = ((cfg_out or {}).get("archive") or {}).get("ids_from") == "github"
        message = land_message(root, folder, by, refs, nits, unreviewed, persons, proposed)'''
    assert old in t; t = t.replace(old, new)

    # land_message
    old = '''    nits: list[str] = (),
        unreviewed: list[str] | None = (),
    ) -> str:'''
    new = '''    nits: list[str] = (),
        unreviewed: list[str] | None = (),
        persons: str | None = None,
        proposed: str | None = None,
    ) -> str:'''
    assert old in t; t = t.replace(old, new)
    old = '''snapshot to compare), `Refs #N` when its number is its issue's, and who passed the gate, with
        `unreviewed=<n|unknown>` when anything is.'''
    new = '''snapshot to compare), `Refs #N` when its number is its issue's, and who passed the gate, with
        `impact=<persons> proposed=<the approver's, or unset>` when the person gave the impact (275
        R5), then `unreviewed=<n|unknown>` when anything is.'''
    assert old in t; t = t.replace(old, new)
    old = '''    landed = f"{factory.LANDED}: by={by}"
        if unreviewed is None:'''
    new = '''    landed = f"{factory.LANDED}: by={by}"
        if persons:
            landed += f" impact={persons} proposed={proposed or 'unset'}"
        if unreviewed is None:'''
    assert old in t; t = t.replace(old, new)

    # persons_impact helper near train_names
    old = '''def _train_fail(root: Path, folder: Path, why: str) -> None:'''
    new = '''def persons_impact(root: Path, folder: Path) -> str | None:
        """The impact the person gave change `folder` at the landing, stored on its entry in the
        train under way (`train --begin --impact`, 275 R3); None when they gave none."""
        named = train_names(root, folder)
        return named[1].get("impact") if named else None


    def _train_fail(root: Path, folder: Path, why: str) -> None:'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)

    p = Path("scripts/metrics.py"); t = p.read_text()
    old = '''carries it to `Sdlc-Totals` as `unreviewed=`, beside `auto=`; a change without it has none.
    '''
    new = '''carries it to `Sdlc-Totals` as `unreviewed=`, beside `auto=`; a change without it has none.
    When the person gave the change an impact at the landing other than its approver's (275), the line
    says so before any `unreviewed=`: `impact=<part>` the person's, `proposed=<part|unset>` the
    approver's, read back as fields of `landed`. A landing without them shipped the approver's.
    '''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/ scripts/metrics.py >/dev/null; uv run --group dev pytest -q tests/test_land.py tests/test_metrics.py tests/test_train.py -k "impact" 2>&1 | tail -6
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..............                                                           [100%]
    14 passed, 517 deselected in 49.63s
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 30

Command:
    grep -n "^ROOT\|^import\|^from" tests/test_land.py | head -20
Exit: 0
Output:
    9:from __future__ import annotations
    11:import importlib.util
    12:import json
    13:import shutil
    14:import subprocess
    15:import sys
    16:from pathlib import Path
    18:import pytest
    19:from train_driver import drive_train
    21:ROOT = Path(__file__).resolve().parents[1]

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); t = p.read_text()
    anchor = "@needs_uv\ndef test_a_risky_change_is_never_landed_by_auto_whatever_the_skill_says("
    new = '''LAND_SKILL = ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"


    def test_the_land_skill_passes_a_changed_impact_by_value() -> None:
        """275 R8: the skill passes each impact the person gave as `--impact <NNN>=<part>`, one of the
        four values, never their words, and its quoted question ends with the script's answers."""
        text = LAND_SKILL.read_text(encoding="utf-8")
        flat = " ".join(text.split())
        assert "--impact <NNN>=<part>" in flat
        assert all(f"`{part}`" in flat for part in factory.IMPACTS), "names the four values"
        answers = factory.landing.land_question([_entry("001-a")], "main").rsplit(" (", 1)[1]
        quoted = [ln for ln in text.splitlines() if ln.startswith("> `Land <n> changes")]
        assert len(quoted) == 1 and quoted[0].endswith(f"({answers}`"), quoted
        assert "yes, with a change" in answers
        description = " ".join(text.split("description:", 1)[1].split("\\n", 1)[0].split())
        assert "or the one the person gives" in description, description


    def test_no_doc_names_yes_with_a_fix() -> None:
        """275 R9: the answer is `yes, with a change` everywhere the factory or the README speaks;
        only the change folders, whose history keeps the old words, still say the old one."""
        paths = [ROOT / "README.md", *(p for p in (ROOT / "plugins" / "factory").rglob("*")
                                       if p.is_file() and p.suffix in (".md", ".py", ".toml"))]  # fmt: skip
        stale = [p.relative_to(ROOT).as_posix() for p in paths
                 if "yes, with a fix" in p.read_text(encoding="utf-8")]  # fmt: skip
        assert stale == []


    '''
    assert anchor in t; t = t.replace(anchor, new + anchor); p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "changed_impact_by_value or yes_with_a_fix" 2>&1 | tail -6
Exit: 0
Output:
    tests/test_land.py:1126: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_the_land_skill_passes_a_changed_impact_by_value
    FAILED tests/test_land.py::test_no_doc_names_yes_with_a_fix - AssertionError:...
    2 failed, 122 deselected in 0.50s

### Call 32

Command:
    grep -n "impact\|with a fix" plugins/factory/skills/land/SKILL.md plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to ship as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes
    plugins/factory/skills/land/SKILL.md:64:`outcome`, quoted from its `intent.md`), its decision, the impact its approver proposed,
    plugins/factory/skills/land/SKILL.md:89:decision, its impact, the changes it overlaps (where a rebase may conflict), and each signal.
    plugins/factory/skills/land/SKILL.md:118:decide alone: a sensitive or irreversible path, `impact: major` or none proposed, an ESCALATE, a
    plugins/factory/skills/land/SKILL.md:137:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you
    plugins/factory/skills/land/SKILL.md:152:disposition, leave that change out and ship it with `/sdlc:ship`. `yes, with a fix` approves the
    plugins/factory/skills/land/SKILL.md:176:**A fix the person asked for** (`yes, with a fix`), only for the change it named: write their
    plugins/factory/skills/land/SKILL.md:211:  assumed decision confirmed. Then it sets the approver's impact, runs `sdlc.py ship` (stamped
    plugins/factory/README.md:98:  changes as one batch, in that order, each shipped with the impact its approver proposed and
    plugins/factory/README.md:123:  `yes, with a fix` and name the change, and the fix goes to its own builder, is gated, and every
    plugins/factory/README.md:130:  signal** (a sensitive or irreversible path, `impact: major`, an ESCALATE, an open or assumed
    plugins/factory/README.md:632:impact = 3                                 # a major impact; any other impact signal is 1

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("each one shipped with the impact its approver proposed, its acceptance",
        "each one shipped with the impact its approver proposed or the one the person gives, its acceptance")
    rep("each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's",
        "each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked, its person's")
    rep("pushed as git.push says? (yes / yes, with a fix / leave one out / no)`",
        "pushed as git.push says? (yes / yes, with a change / leave one out / no)`")
    rep("""disposition, leave that change out and ship it with `/sdlc:ship`. `yes, with a fix` approves the
    batch too, and asks for a fix to one change in it before it is gated: take the change and the
    person's words for the fix from what they typed in Other, or else ask for both as plain text. That
    is not a second approval, and nothing is written until Step 3. Then Step 3, with `--by person`.""",
    """disposition, leave that change out and ship it with `/sdlc:ship`. `yes, with a change` approves
    the batch too, and asks for a fix to one change in it before it is gated, another impact for one
    or more changes than its approver's, or both. For a fix, take the change and the person's words
    for it from what they typed in Other, or else ask for both as plain text. For an impact, take each
    change and its impact from what they typed, each impact one of `major`, `minor`, `patch` or
    `none`; when a change or its impact is unclear, or what they typed isn't one of the four, ask for
    it as plain text. That is not a second approval, and nothing is written until Step 3. Then Step 3,
    with `--by person`.""")
    rep("""**A fix the person asked for** (`yes, with a fix`), only for the change it named: write their""",
        """**A fix the person asked for** (`yes, with a change`), only for the change it named: write their""")
    rep("""`--fix <NNN>=R<n>` to `--begin`. The words never go on the command line, only their id.
    """, """`--fix <NNN>=R<n>` to `--begin`. The words never go on the command line, only their id.

    **An impact the person gave** (`yes, with a change`), for each change they named: pass
    `--impact <NNN>=<part>` to `--begin`, `<part>` the one of `major`, `minor`, `patch` or `none` you
    took from their answer, never their words. `--begin` checks each against the batch and the four,
    and refuses any other `--by` than `person`; one equal to the approver's changes nothing.
    """)
    rep("""Then begin the train over the batch, in `land-check`'s order, with who passed the gate (and the
    fix, with `--by person` only):""", """Then begin the train over the batch, in `land-check`'s order, with who passed the gate (and the
    fix and the impacts, with `--by person` only):""")
    rep("assumed decision confirmed. Then it sets the approver's impact, runs",
        "assumed decision confirmed. Then it sets the impact the person gave, where they gave one, else\n  the approver's, runs")
    p.write_text(t)

    p = Path("plugins/factory/README.md"); t = p.read_text()
    print(t.split("\n")[95:100]); print(t.split("\n")[120:126])
    EOF
Exit: 0
Output:
    ['  through `factory.py ask`, which writes nothing, and starts no agent.', '- **`/sdlc-factory:land [NNN…]`**, from the main checkout: the ready', '  changes as one batch, in that order, each shipped with the impact its approver proposed an
    ['  short wait, a few times, before it stops, and that stop names the lock and never ejects; rerun `/sdlc-factory:land` to go on past it. `train --cancel` stops the loop after the step', '  in flight, and one loop runs at a time, under a ru

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("each shipped with the impact its approver proposed and\n",
        "each shipped with the impact its approver proposed, or the one you\n  give, and\n")
    rep("""Answer
      `yes, with a fix` and name the change, and the fix goes""", """Answer
      `yes, with a change` and name the change and a fix, and the fix goes""")
    rep("""`decisions.md` as a ticked `(person, fix)` line, never on a command line.""",
        """`decisions.md` as a ticked `(person, fix)` line, never on a command line. Answer
      `yes, with a change` and name a change and one of `major`, `minor`, `patch` or `none`, and it
      ships with that impact in place of its approver's (`train --begin --impact <NNN>=<part>`), its
      commit saying whose it is (`Sdlc-Landed: by=person impact=<yours> proposed=<theirs>`); an
      approver's `impact: major` is still a signal, whatever you give.""")
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "changed_impact_by_value or yes_with_a_fix" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 122 deselected in 0.08s

### Call 35

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    1121 |     only the change folders, whose history keeps the old words, still say the old one."""
    1122 |     paths = [ROOT / "README.md", *(p for p in (ROOT / "plugins" / "factory").rglob("*")
    1123 |                                    if p.is_file() and p.suffix in (".md", ".py", ".toml"))]  # fmt: skip
         |                                                                                                     ^^^^
    1124 |     stale = [p.relative_to(ROOT).as_posix() for p in paths
    1125 |              if "yes, with a fix" in p.read_text(encoding="utf-8")]  # fmt: skip
         |

    E501 Line too long (119 > 100)
       --> tests/test_train.py:419:101
        |
    417 |     plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main", 4)
    418 |     assert plain == (
    419 |         "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you "
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    420 |         "give, "
    421 |         "committed, stacked in this order on main, gated once at the tip (a red tip bisected, "
        |

    Found 8 errors.

### Call 36

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_metrics.py tests/test_skills.py tests/test_modules.py 2>&1 | tail -8
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: b1noumy3h). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-275-landing-question-sets-impact

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    for f in ("tests/test_land.py", "tests/test_train.py"):
        p = Path(f); t = p.read_text()
        t = t.replace('''        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you "
            "give, "
    ''', '''        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
            "shown, or the one you give, "
    ''')
        t = t.replace('''        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you "
            "give, its "
    ''', '''        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
            "shown, or the one you give, its "
    ''')
        t = t.replace('''        "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, or the one you "
            "give, "
    ''', '''        "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, "
            "or the one you give, "
    ''')
        t = t.replace('''    paths = [ROOT / "README.md", *(p for p in (ROOT / "plugins" / "factory").rglob("*")
                                       if p.is_file() and p.suffix in (".md", ".py", ".toml"))]  # fmt: skip''',
    '''    factory_files = (ROOT / "plugins" / "factory").rglob("*")
        kept = (".md", ".py", ".toml")
        paths = [ROOT / "README.md", *(p for p in factory_files if p.is_file() and p.suffix in kept)]''')
        p.write_text(t)
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    (`land.moves`, the default's when none is given); and its four answers, `yes, with a change`
        (a fix, another impact, or both, 275 R2) among them. Without `gated` (a base branch naming no `[commands] check`), it says the tip is
        not gated, and why, in place of the gate's clause (217 R7)."""'''
    new = '''    (`land.moves`, the default's when none is given); and its four answers, `yes, with a change`
        (a fix, another impact, or both, 275 R2) among them. Without `gated` (a base branch naming
        no `[commands] check`), it says the tip is not gated, and why, in place of the gate's clause
        (217 R7)."""'''
    assert old in t, 1; t = t.replace(old, new)
    old = '''    R5), then `unreviewed=<n|unknown>` when anything is. No `Sdlc-Findings`: the factory's rounds stood in
        for ship's review, and retro reads a missing line as unanswered. Paths go in the body, never
        in a trailer."""'''
    new = '''    R5), then `unreviewed=<n|unknown>` when anything is. No `Sdlc-Findings`: the factory's
        rounds stood in for ship's review, and retro reads a missing line as unanswered. Paths go in
        the body, never in a trailer."""'''
    assert old in t, 2; t = t.replace(old, new)
    old = '''    impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3). The plain reading names the
        step the skill takes next'''
    new = '''    impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3). The plain
        reading names the step the skill takes next'''
    assert old in t, 3; t = t.replace(old, new)
    p.write_text(t)
    EOF
    sed -n 2236,2245p plugins/factory/scripts/landing.py
Exit: 0
Output:
    ) -> int:
        """The landing train. `--begin <NNN…> --by auto|person` starts one over the named ready
        changes in `ready`'s order, refused while one is under way (R19), with the person's own
        impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3). The plain
        reading names the step the skill takes next and the change it is for, writing the state file alone: `commit`
        (`land <NNN> --by`, after `before`'s `accept` or `cases`), `stack` (`resolve <NNN> --onto
        <onto>`), `resolve` (the stack conflicts in `files`: `agent --task train-resolve`, then
        `resolve --continue`), `gate` (`gate <NNN> --land`, at the tip or a bisected prefix),
        `eject` (`train --eject <NNN>`, with its `reason` and `cause`: `gate`, `review` or
        `refusal`), `accept`, `review`, `arbitrate` and `mend` (as `land-verdicts` names them, in

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    reading names the step the skill takes next and the change it is for, writing the state file alone: `commit`
        (`land <NNN> --by`, after `before`'s `accept` or `cases`), `stack` (`resolve <NNN> --onto
        <onto>`), `resolve`'''
    new = '''    reading names the step the skill takes next and the change it is for, writing the state file
        alone: `commit` (`land <NNN> --by`, after `before`'s `accept` or `cases`), `stack` (`resolve
        <NNN> --onto <onto>`), `resolve`'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (104 > 100)
        --> plugins/factory/scripts/landing.py:2242:101
         |
    2240 |     reading names the step the skill takes next and the change it is for, writing the state file
    2241 |     alone: `commit` (`land <NNN> --by`, after `before`'s `accept` or `cases`), `stack` (`resolve
    2242 |     <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task train-resolve`, then
         |                                                                                                     ^^^^
    2243 |     `resolve --continue`), `gate` (`gate <NNN> --land`, at the tip or a bisected prefix),
    2244 |     `eject` (`train --eject <NNN>`, with its `reason` and `cause`: `gate`, `review` or
         |

    Found 1 error.

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task train-resolve`, then
        `resolve --continue`), `gate`'''
    new = '''    <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
        train-resolve`, then `resolve --continue`), `gate`'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (110 > 100)
        --> plugins/factory/scripts/landing.py:2243:101
         |
    2241 |     alone: `commit` (`land <NNN> --by`, after `before`'s `accept` or `cases`), `stack` (`resolve
    2242 |     <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
    2243 |     train-resolve`, then `resolve --continue`), `gate` (`gate <NNN> --land`, at the tip or a bisected prefix),
         |                                                                                                     ^^^^^^^^^^
    2244 |     `eject` (`train --eject <NNN>`, with its `reason` and `cause`: `gate`, `review` or
    2245 |     `refusal`), `accept`, `review`, `arbitrate` and `mend` (as `land-verdicts` names them, in
         |

    Found 1 error.

### Call 40

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (105 > 100)
        --> plugins/factory/scripts/landing.py:2245:101
         |
    2243 |     train-resolve`, then `resolve --continue`), `gate` (`gate <NNN> --land`, at the tip or a
    2244 |     bisected prefix), `eject` (`train --eject <NNN>`, with its `reason` and `cause`: `gate`,
    2245 |     `review` or `refusal`), `accept`, `review`, `arbitrate` and `mend` (as `land-verdicts` names them, in
         |                                                                                                     ^^^^^
    2246 |     `verdict`), `fix` (the person's fix stored at `--begin --fix <NNN>=R<n>`, once that change
    2247 |     sits in the stack, before any gate: `land-fix --ask`, unless `asked`, `agent --task
         |

    Found 1 error.

### Call 41

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (109 > 100)
        --> plugins/factory/scripts/landing.py:2246:101
         |
    2244 |     bisected prefix), `eject` (`train --eject <NNN>`, with its `reason` and `cause`: `gate`,
    2245 |     `review` or `refusal`), `accept`, `review`, `arbitrate` and `mend` (as `land-verdicts`
    2246 |     names them, in `verdict`), `fix` (the person's fix stored at `--begin --fix <NNN>=R<n>`, once that change
         |                                                                                                     ^^^^^^^^^
    2247 |     sits in the stack, before any gate: `land-fix --ask`, unless `asked`, `agent --task
    2248 |     land-fix`, `land-fix --commit`),
         |

    Found 1 error.

### Call 42

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (136 > 100)
        --> plugins/factory/scripts/landing.py:2248:101
         |
    2246 | …x stored at `--begin --fix <NNN>=R<n>`,
    2247 | …te: `land-fix --ask`, unless `asked`,
    2248 | …lose` (`land <NNN> --close`), `stop` (`train --stop`, with its `reason`) or `done`.
         |                                                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    2249 | …e-train commit, its records and the reason
    2250 | …every change not landed back and ends the
         |

    Found 1 error.

### Call 43

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    361 files already formatted

### Call 44

Command:
    for i in $(seq 60); do grep -qE "passed|failed|error" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-275-landing-question-sets-impact/436df6a3-afc9-4fae-85e3-a6dbfbca21ae/tasks/b1noumy3h.output 2>/dev/null && break; sleep 5; done; tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-275-landing-question-sets-impact/436df6a3-afc9-4fae-85e3-a6dbfbca21ae/tasks/b1noumy3h.output
Exit: 0
Output:
    ........................................................................ [ 65%]
    ........................................................................ [ 71%]
    ........................................................................ [ 78%]
    ........................................................................ [ 84%]
    ........................................................................ [ 91%]
    ........................................................................ [ 97%]
    .......................                                                  [100%]
    1102 passed, 1 skipped in 915.85s (0:15:15)

    [exited with code 0]

### Call 45

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_metrics.py -k "impact or question or shown or dialog or yes_with_a_fix or person_step"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..............................................                           [100%]
    46 passed in 20.56s

### Call 46

Command:
    uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 37%]
    ........................................................................ [ 50%]
    ........................................................................ [ 63%]
    ........................................................................ [ 75%]
    ........................................................................ [ 88%]
    ..................................................................       [100%]
    570 passed in 8.37s

### Call 47

Command:
    git grep -n -- "--fix <NNN>\|--fix NNN\|train --begin" -- docs tests/test_feature_map.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 48

Command:
    ! git grep -n "yes, with a fix" -- plugins README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 49

Command:
    uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_nothing_local.py tests/test_windows.py tests/test_defaults.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 27%]
    ........................................................................ [ 54%]
    ........................................................................ [ 81%]
    ..................................................                       [100%]
    266 passed in 8.74s

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/275-landing-question-sets-impact/plan.md"); t = p.read_text()
    old = '''  - `cmd_train()` / `_train_begin()`: take `impacts: list[str] | None`; check each against
        `factory.IMPACTS`, the batch (`names_change()`), `--by person` and one value a change; store it
        as `changes[name]["impact"]` only when it differs from `read_impact()` (R3).
      - `_persons_impact(root, folder)` (new, small): the train entry's `impact` via `train_names()`,
        else None.'''
    new = '''  - `cmd_train()` / `_train_begin()`: take `impacts: list[str] | None`; `_persons_impacts()`
        (new) checks each against `factory.IMPACTS`, the batch (`names_change()`), `--by person` and
        one value a change, and drops one equal to `read_impact()`; the rest are stored as
        `changes[name]["impact"]` (R3).
      - `persons_impact(root, folder)` (new, small): the train entry's `impact` via `train_names()`,
        else None. `_land_readiness()` returns it as `persons`, the approver's as `proposed`.'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

