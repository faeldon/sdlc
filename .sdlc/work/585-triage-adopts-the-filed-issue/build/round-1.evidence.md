# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2010d1f4-b5f9-4836-b878-a81dfd8f9e92
Task: build

### Call 1

Command:
    ls .sdlc/work/585-triage-adopts-the-filed-issue && cat .sdlc/work/585-triage-adopts-the-filed-issue/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ```bash
    uv run --group dev pytest tests/test_register_github.py tests/test_archive.py tests/test_intake.py tests/test_factory_seed.py tests/test_autopilot.py tests/test_land.py -q -n auto --dist worksteal
    ./check.sh
    uv run --quiet --script scripts/sdlc.py vet --strict
    ```

    Healthy output: every named test passes. That includes the new tests for R1 to R13, and `test_triage_on_issues` with its separate-holder assertion replaced by R5's. `./check.sh` ends green: ruff, the format check, the whole suite, and `clau

    The person's alone, never a requirement's check, on a test repo with `[register] backend = "issues"` and a teammate's clone:
    1. File an issue as someone without push access and triage it as an idea. Confirm that no second issue opens and that the issue shows the labels and one member's entry comment.
    2. Confirm that the teammate's `/sdlc:triage` doesn't offer it.
    3. Take it with `/sdlc:intent <id>`. Confirm that the issue's body shows the change, then `<!-- sdlc:filed -->` and the filer's text unchanged, and that the title is the filer's.
    4. Land it, and confirm that `Closes #N` closes it.

    These need a real GitHub and another account.

    ?? .sdlc/work/585-triage-adopts-the-filed-issue/
    492d2e56 File 2026-12-26-10, 2026-12-26-11
    f24b0679 Close 582-cite-only-unpiped-runs
    05f0cc95 The builder cites only commands whose last run was unpiped

### Call 2

Command:
    wc -l scripts/register_github.py scripts/trackers/github.py scripts/sdlc.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_register_github.py tests/test_archive.py tests/test_intake.py tests/test_factory_seed.py tests/test_autopilot.py tests/test_land.py skills/triage/SKILL.md skills/intent/SKILL.md; echo $SDLC_CPUS
Exit: 0
Output:
         974 scripts/register_github.py
        1539 scripts/trackers/github.py
       16524 scripts/sdlc.py
        4138 plugins/factory/scripts/landing.py
        2376 plugins/factory/scripts/autopilot.py
         958 tests/test_register_github.py
        3544 tests/test_archive.py
         175 tests/test_intake.py
        2574 tests/test_factory_seed.py
        4384 tests/test_autopilot.py
        8313 tests/test_land.py
         242 skills/triage/SKILL.md
         420 skills/intent/SKILL.md
       46161 total
    1

### Call 3

Command:
    grep -n "def recorded_issues\|def _verdicts\|def cmd_mark_triaged\|def mark_issues\|def held_in\|def entry_issues\|def _tracker_change\|def _closes_report\|def cmd_intake\|def unmark_withdrawn\|def withdraw_issues\|seed_body\|give_back\|holder_of\|register_github\.\|def register_of\|def _register_module" scripts/sdlc.py | head -80
Exit: 0
Output:
    11267:    """`scripts/register_github.py`, the register kept as GitHub issues (558), bound like closing:
    11270:        "sdlc_register_github", PLUGIN_DIR / "scripts" / "register_github.py"
    11333:def register_of(root: Path):
    12700:        return register_github.notes_of(home, ident)
    13029:    _, why = register_github.write(home, plan)
    13044:        url, why = register_github.post_verdict(
    13058:        url, why = register_github.post_notes(home, next(
    13100:def _verdicts(home: Path, trunk: str | None) -> dict[int, dict]:
    13104:    (`register_github.verdicts()`), over the trailers written before."""
    13119:        out.update(register_github.verdicts(home))
    13123:def recorded_issues(home: Path, committed_only: bool = False) -> dict[int, dict]:
    13141:    def held_in(ident: str) -> str:
    13145:        n = register_github.holder_of(home, ident)
    13209:def cmd_intake(root: Path) -> int:
    13900:def _closes_report(root: Path, path: Path) -> dict:
    13915:def mark_issues(home: Path, found, only: set[int] | None = None) -> dict:
    13992:def unmark_withdrawn(home: Path, found, marks: dict[int, dict] | None) -> dict:
    14035:def withdraw_issues(home: Path, found, name: str, closes: set[int]) -> dict:
    14070:def cmd_mark_triaged(root: Path) -> int:
    16479:        register_github.status_line(home) if register_of(home) is register_github else None

### Call 4

Command:
    sed -n 2440,2475p scripts/sdlc.py && echo ---- && sed -n 3190,3260p scripts/sdlc.py && echo ---- && sed -n 9520,9600p scripts/sdlc.py
Exit: 0
Output:
        return main_root(home) / ".sdlc" / name


    def _write_state(where: Path, name: str, value: str) -> None:
        """Write `.sdlc/<name>` in the checkout `where`. Replaced, not rewritten in place, so a crash
        mid-write can't leave half a number. The temp file is always made new: what a tree already
        holds at its path may be a symlink a pushed branch committed (`checkout`), and writing through
        one would overwrite whatever it names."""
        path = where / ".sdlc" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        tmp.unlink(missing_ok=True)
        with open(tmp, "x", encoding="utf-8", newline="\n") as f:
            f.write(value)
        os.replace(tmp, path)


    def ids_mode(home: Path, cfg: dict) -> str:
        """`github` or `local`: where the next change's number comes from. GitHub's issue when the
        tracker numbers changes (`archive.target = "github"`), else the counter. Never a fallback

### Call 5

Command:
    sed -n 13095,13260p scripts/sdlc.py && echo ---- && sed -n 13895,14110p scripts/sdlc.py
Exit: 0
Output:
        report.update(mark_issues(home, found))
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 1 if report["failed"] else 0


    @command("mark-triaged", "label, comment on and relate each open issue the repo records, from main")
    def cli_mark_triaged(root: Path, home: Path, args) -> int:
        return cmd_mark_triaged(root)


    NEEDS_INFO_LEAD = "Needs more detail before this can be triaged:"


    def cmd_needs_info(root: Path, number: int, questions_file: str) -> int:
        """Ask issue `number`'s author for what triage needs: the approved questions under a fixed
        lead line, and the `needs-info` label, so `intake` leaves it out until they reply. JSON."""
        home = main_root(root)
        cfg = load_config(home)[0]
        report: dict = {"issue": number, "done": [], "refusals": []}
        try:

### Call 6

Command:
    grep -n "FAKE_GH\|def gh\|fake_gh\|FAKE_GH_SCRIPT\|gh.py" tests/conftest.py | head -30; ls tests | head -100
Exit: 0
Output:
    test_pull_request.py
    test_pull_review.py
    test_push.py
    test_readiness.py
    test_record_lifecycle.py
    test_record_pull_request.py
    test_records_ledger.py
    test_register_edits.py
    test_register_github.py
    test_register_lands.py
    test_registry.py
    test_release_lifecycle.py
    test_release_pull_request.py
    test_release_units.py
    test_release.py
    test_remote_gate.py
    test_resolve.py
    test_retro_hosts.py
    test_retro.py
    test_risk.py

### Call 7

Command:
    sed -n 335,700p tests/conftest.py
Exit: 0
Output:
    @pytest.fixture
    def gh(tmp_path: Path, monkeypatch):
        """The fake gh on PATH; returns a reader for its state."""
        bin_dir = tmp_path / "bin"
        bin_dir.mkdir()
        (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8", newline="\n")
        (bin_dir / "gh").chmod(0o755)
        state = tmp_path / "gh.json"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("FAKE_GH_STATE", str(state))
        monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)
        monkeypatch.delenv("FAKE_GH_START", raising=False)
        monkeypatch.delenv("FAKE_GH_DEFAULT", raising=False)
        monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)
        monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)
        monkeypatch.delenv("FAKE_GH_HOLD_PR", raising=False)
        monkeypatch.delenv("FAKE_GH_REMOTE", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)

### Call 8

Command:
    grep -n '"issue"\|closes' plugins/factory/scripts/landing.py | head -60
Exit: 0
Output:
    1217:    "sensitive", "irreversible", "issue", "ci", "behind", "impact", "escalated", "open", "finding",
    1677:    if (pre.get("closes") or {}).get("closes") or factory.intent_closes(folder):
    1678:        add("issue", "came from a public issue (closes:)")
    1754:            f"{unparsed}: what its closes run can't be read")  # fmt: skip
    1908:        f"change closes, never gated or reviewed again), and {closed}? "
    2805:            "closes it"
    3282:    `register_only`, and the next reading closes the same change),
    3322:    # A batch that passed itself closes a change resolved while landing only once its review

### Call 9

Command:
    sed -n 1640,1700p plugins/factory/scripts/landing.py; grep -n "def intent_closes" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
        if [d for d in ledger if d["open"] and d["kind"] != "finding"]:
            add("open", "decisions still open or assumed in decisions.md")
        # A finding is no decision (378 R7), but one no person has read still makes the landing ask.
        if unread := [d["id"] for d in ledger if d["open"] and d["kind"] == "finding"]:
    3912:def intent_closes(folder: Path) -> str | None:
    3913-    """The issues change `folder` closes: the union of what the records ledger recorded of its
    3914-    intent's `closes:` (`recorded_closes()`) and the working copy's, so a build can add an issue
    3915-    and never drop one. The working copy's text when it holds every recorded issue (as before
    3916-    219), else the union as `[a, b]`, recorded issues first; None when neither names one."""
    3917-    value = _working_closes(folder)
    3918-    working = _closes_items(value)
    3919-    items: list[str] = []
    3920-    for item in [i for r in recorded_closes(folder) for i in _closes_items(r)] + working:
    3921-        if item not in items:
    3922-            items.append(item)
    3923-    if set(items) == set(working):
    3924-        return value
    3925-    return f"[{', '.join(items)}]"
    3926-
    3927-

### Call 10

Command:
    grep -n "def cmd_open_seed" -A120 plugins/factory/scripts/factory.py | grep -n "closes\|number\|values\|seeded_intent" | head -40; grep -n "def opened_intent\|opened_intent(" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    9:13695-    with GitHub numbering, its issue), `opened` records its name in the seed folder at once, so a
    14:13700-    (`seeded_intent()`, the group on `idea:`, `fixes:` and `closes:`), a Tier 2's spec draft moved
    18:13704-    the ones filed with the group's entries removed (545), the closes recorded in the ledger,
    62:13748-    number = name.split("-", 1)[0]
    71:13757-    values = {"depends_on": meta.get("depends_on", "")}
    73:13759-        values["idea"] = (
    76:13762-    values.update({k: meta[k] for k in ("serves",) if k in meta})
    77:13763-    values["origin"] = "host" if group["origin"] == "host" else meta.get("origin") or "self"
    78:13764-    if group["closes"]:
    79:13765-        values["closes"] = _listed_value([str(n) for n in group["closes"]])
    81:13767-        values["fixes"] = _listed_value(group["fixes"])
    84:13770-        written = seeded_intent(intent.read_text(encoding="utf-8"), text, values, number)
    91:13777-        moved = seeded_spec(scaffold, draft.read_text(encoding="utf-8"), number)
    120:13806-        record_closes(main, change)
    1358:        opened_intent(intent.read_text(encoding="utf-8"), draft, seed, depends, list(issues),
    1414:def opened_intent(

### Call 11

Command:
    sed -n 13740,13775p plugins/factory/scripts/factory.py; grep -n "def seeded_intent" -A50 plugins/factory/scripts/factory.py | head -70; sed -n 1320,1470p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        """The planner's wave, each seed in it opened in its order, the budgets read before each
        (R27): an intent opened is a call, so a spent debt opens no more."""
        planned = plan_wave(main, state, items, room)
        # The product doc's open outcomes and the direction's goals, read once for the wave (253).
        _, direction, _ = status_read(main) if planned["wave"] else ([], {}, None)
        opened, done = {s: m["change"] for s, m in state["seeds"].items() if m.get("change")}, []
        issues = {i.get("id"): i.get("issues", []) for i in items}
        lines = {w["seed"]: w for w in (planned.get("plan") or {}).get("wave") or []}
        for seed in planned["wave"]:
            if spent(main, state):
                break
            got = open_seed(main, state, seed, opened, issues.get(seed, []), lines.get(seed), direction)
            if got.get("change"):
                opened[seed] = got["change"]
                state["calls"].append(got["call"])
            done.append(got)
        return {**planned, "opened": done}


    # ---------------------------------------------------------------- landing (R15, R21)

### Call 12

Command:
    head -20 templates/intent.md; grep -n "closes" skills/intent/SKILL.md | head; grep -n "issues\|Issue\|second issue\|holder" skills/triage/SKILL.md | head -60
Exit: 0
Output:
    <What's wrong or missing today, in the originator's own words. Concrete: name the file, the
    228:change takes several seeds, `idea: [2026-10-24-4, 2026-11-12-2]`. When the seed or bug the change takes on has an `Issue:` line, show a `closes:` line with every
    229:number on it, bare: `Issue: #12, #15` becomes `closes: [12, 15]`. Those are the issues people
    230:filed for it, which the change closes when it lands. When a seed it takes has design notes, name
    356:If a seed or bug it takes has an `Issue:` line, add the `closes:` line Step 3 showed under
    3:description: Triage the GitHub issues people filed — reads the open issues no change claims, checks each against the code and the closed changes, proposes a verdict with its evidence (file it as an idea or a bug, add it to an open change'
    27:People who don't run a session file issues on GitHub. Until something reads them they sit outside
    51:- **`issues`**: the open issues no change claims (no `sdlc` label) that triage hasn't labelled.
    57:- **`dangling`**: open issues labelled `triaged` that nothing in the repo records anymore. Offer each
    104:  issue goes on that entry's `Issue:` line after the ones there, so the entry's first issue is its
    139:Then each new entry exactly as it will be appended, with its `Issue:` line:
    148:Issue: #52
    163:it was in or what that repo builds. Each related issue's new `Issue:` line, each covered change's
    170:> `File these entries in .sdlc/work/inbox.md and commit them, with each verdict that closes an issue, as "<subject>"; add the covered issues to their changes' closes: lines; ask the needs-info issues' authors; then label, comment on and
    172:When `config`'s `register.backend` is `issues`, the register is on GitHub issues and nothing is
    175:> `Open an issue for each of these entries (an idea's or a bug's its own, a nit as a comment on its theme's) and comment each verdict that closes an issue on it; add the covered issues to their changes' closes: lines; ask the needs-info
    182:will be appended, then each `Issue:` and `closes:` line, then each needs-info question as it will be
    195:   `Set <id> Issue: <old and new numbers>` line for each related issue's entry, a blank line, then
    204:   anything there is uncommitted: say what it printed and stop. On GitHub issues it commits
    205:   nothing: the entries go on their issues and each verdict is a comment on its own issue, and a

### Call 13

Command:
    sed -n 1,60p skills/triage/SKILL.md; sed -n 160,242p skills/triage/SKILL.md; sed -n 220,240p skills/intent/SKILL.md; sed -n 350,362p skills/intent/SKILL.md
Exit: 0
Output:
    Write in the repo's register: concrete, naming real files, real components and real incidents, and
    explaining *why* and not only *what*. Prefer "the export job reads every order twice when a refund
    exists, so October's total was 1.8× actual" over "export bug".

    ## Step 4 — WAIT for explicit approval

    Read the number from the tool immediately before asking, never from memory or from what
    If the change fixes a `[bug]` entry, the one its argument named or any the human says it fixes: add
    `fixes: [<id>, <id>]` under `depends_on:`, each bug's id, and draft the Problem from the entry's own
    description and repro. Leave the entry as it is, tag and all: `status` leaves out a bug an open
    change fixes, and `/sdlc:close` deletes it in the `Close` commit, which records it as an
    `Sdlc-Fixes:` trailer, which is how `/sdlc:retro` counts it fixed.

    If a seed or bug it takes has an `Issue:` line, add the `closes:` line Step 3 showed under
    `depends_on:`, every number of each, so the issues they were filed from close with the change. `/sdlc:ship`
    asks about each one before it does, and the `sync` below makes each a sub-issue of the change's
    issue and comments on it that the change took it on, so its filer follows the change from now.

    Then move the design notes of the seeds the written intent names into the change's checkout, where
    its spec reads them:

### Call 14

Command:
    grep -n "names this change's own issue" scripts/sdlc.py; grep -n "_closes_report\|\"closes\"" scripts/sdlc.py | head; grep -n "register\|Register on\|Issues people file\|sdlc:idea\|second issue" docs/REFERENCE.md | head -40; grep -n "Writing a tracker" -A5 docs/CONTRIBUTING.md | head
Exit: 0
Output:
    1293:Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    1295:reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers that
    1299:issues filed this way are the register's, never intake's: triage passes over every one. When the
    1301:moving them to issues is its own step; they are never read as the register.
    1304:behind it is neither. When there is more than the entry says, `/sdlc:idea` and `/sdlc:bug` draft
    1307:`/sdlc:idea` offers for an unclear idea nobody discussed, the notes keep three kinds of line
    1314:nor the retrospective, so they stay on the machine that filed them. With the register on GitHub
    1325:| The change is dropped | put back for each of its seeds the register still holds, which `drop --check` and `drop` name in `notes` |
    1326:| The change lands | any still filed for an entry its `Close` took out of the register are removed: `notes_removed`, `notes_failed`, never a failed close |
    1340:**Issues people file.** With `archive.target = "github"`, anyone can file an issue, and
    1396:register and every change's `entries.md`, and every commit that ever held either, so an id is never
    1403:register and not being built (a change at `stage: dropped` builds nothing). Once every seed it
    1421:open change names on its `idea:` or `fixes:` line, which is all intent writes for it (the register
    1424:seeds and nits the same way until its close takes them out of the register; a dropped one holds
    507:## Writing a tracker
    508-
    509-A tracker is `scripts/trackers/<name>.py`; adding the file makes `archive.target = "<name>"`
    510-valid. `sdlc.py` loads it by path and calls `make(home, cfg)`, which returns an object with:
    511-
    512-- `numbers`: whether it numbers changes, from its own issues; when it doesn't, the counter does;

### Call 15

Command:
    sed -n 1263,1300p docs/REFERENCE.md; sed -n 1340,1380p docs/REFERENCE.md; sed -n 507,580p docs/CONTRIBUTING.md
Exit: 0
Output:
      `state` being `open`, `merged`, `closed` or `unknown`, which is what an unreadable one is, or one
      that took more than `timeout` seconds, always with a `why`. `approved` and `changes_requested` are
      the host's verdict on the reviews (with none required, the reviews'), and `behind` whether the
      branch must be updated before it can merge. Close calls it with no `timeout`; `pr_reading.py`, for
      `status` and the board, with one, and caches the reading in `sdlc-pull-requests.json` in the git
      common dir (`PR_CACHE`). With `ref` None, what the repo allows: `{rebase, squash, merge,
      auto_merge, delete_branch, signed_in, why}`, each None when it couldn't be read. `delete_branch`
      is whether the host deletes a merged branch itself;
    - `open_proposals(base, limit, timeout)`: the repo's own open pull requests into `base`, a fork's
      left out, from one listing of the newest `limit`: `{open, more, why}`, each of `open` in
      `proposal()`'s shape with its `branch` and `title`, `more` whether the limit cut it, and `why` when
      it couldn't be read. `pr_reading.py` alone calls it, within `timeout` seconds and cached beside the
      others, for the teammates' changes `status` and the board show; a tracker without it shows none;
    - `closing(numbers)`: the lines that close those issues as the pull request holding them merges,
      since the keyword is the host's: core puts them at the top of its text. Reads no network;
    - `defused(text)`: `text` with nothing left in it that the host would close an issue by, and the rest
      as it was. Core passes a pull request's prose through it, the intent and the findings, before it
      adds `closing()`'s lines. Pure, and a second pass changes nothing;
    - `owns(change)`: why the issue with the change's number isn't the one it was numbered from, or
      None: a pull request that says `Closes #N` closes it as it merges. Read before a first proposal.

### Call 16

Command:
    grep -n "closes" tests/test_factory_seed.py | head -20; echo ---; grep -n "def test_opened_intent\|opened_intent(" tests/test_autopilot.py | head; echo ---; grep -n "came from a public issue\|\"issue\" in\|'issue'" tests/test_land.py | head; echo ---; grep -n "^def \|^def test" tests/test_intake.py | head -30
Exit: 0
Output:
    1660:    """253: `opened_intent()` sets `serves:` and `origin:` by line beside `idea:`, `id:` kept as
    1667:    text = ap.opened_intent(SCAFFOLD, draft, S1, [], number="007", serves="[O1, O3]", origin="host")
    1676:    bare = ap.opened_intent(SCAFFOLD, draft, S1, [], number="007", serves=None, origin="self")
    ---
    ---
    13:def _load():
    40:def _git(root: Path, *args: str) -> str:
    47:def _entry(entry_id: str, title: str, tag: str = "idea", extra: str = "") -> str:
    51:def _repo(tmp_path: Path, *entries: str) -> Path:
    64:def _change(root: Path, name: str, closes: str) -> Path:
    73:def _problems(root: Path, kind: str) -> list[str]:
    80:def test_an_entry_reads_its_issues_in_order(tmp_path: Path) -> None:
    88:def test_an_entry_with_no_issue_line_names_none(tmp_path: Path) -> None:
    93:def test_check_reports_an_issue_not_written_as_a_number(tmp_path: Path) -> None:
    98:def test_check_reports_one_issue_on_two_entries(tmp_path: Path) -> None:
    110:def test_closes_reads_issue_numbers_as_written(tmp_path: Path) -> None:
    118:def test_closes_refuses_a_value_that_is_not_a_number_or_is_its_own(tmp_path: Path) -> None:
    130:def test_check_reports_two_open_changes_closing_one_issue(tmp_path: Path) -> None:
    139:def test_an_intent_without_closes_reads_as_before(tmp_path: Path) -> None:
    151:def test_intake_skips_seed_issues(tmp_path: Path, gh) -> None:

### Call 17

Command:
    sed -n 140,175p tests/test_intake.py; sed -n 1060,1100p tests/test_factory_seed.py; grep -n "def _opened\|def _open_seed\|def _seed_group\|def _group(" tests/test_factory_seed.py | head
Exit: 0
Output:
        nit goes on neither line, the Approach carrying it."""
        root, folder = _group_opened(tmp_path, capsys, ids)
        code, out = _run(capsys, factory.cmd_open_seed, root, ids[0])
        assert code == 0 and out["refusals"] == [] and out["setup"] is None, out
        _, change = _change_of(root, out["change"])
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert (_line(text, "idea"), _line(text, "fixes")) == (idea, fixes), text
        assert (_line(text, "closes"), _line(text, "origin")) == (closes, origin), text
        if ids[0] == NIT:
            assert f"Nits taken in: {NIT}, {NIT_2}." in text
        assert not folder.exists()


    @needs_uv
    def test_open_seed_refuses_a_setup_or_group_changed_since_shown(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """285 R6: a group or a setup command that differs from what `start` showed makes no change."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 1)
    843:def _opened(

### Call 18

Command:
    sed -n 1,80p tests/test_factory_seed.py | grep -n "FILED\|IDEA\|BUG\|Issue" ; grep -n "^FILED\|^ENTRIES\|Issue: #12" tests/test_factory_seed.py | head; grep -n "def _group_opened" -A30 tests/test_factory_seed.py; grep -n "def _line" -A6 tests/test_factory_seed.py
Exit: 0
Output:
    1055-
    1056-
    1057-class SdlcSpy:
    1058-    """A stand-in for `_sdlc()` that records each subcommand and runs the real one."""
    1059-
    1060-    def __init__(self) -> None:
    1061-        self.ran, self.real = [], factory._sdlc
    1062-
    1063-    def __call__(self, args, cwd, **kw):
    1064-        self.ran.append(args[0])
    1065-        return self.real(args, cwd, **kw)
    1066-
    1067-
    1051:def _line(text: str, key: str) -> str | None:
    1052-    """Frontmatter line `key:`'s value as written, read as text, never through YAML."""
    1053-    head = text.split("\n---\n", 1)[0].splitlines()
    1054-    return next((ln.split(":", 1)[1].strip() for ln in head if ln.startswith(f"{key}:")), None)
    1055-
    1056-
    1057-class SdlcSpy:

### Call 19

Command:
    sed -n 36,75p tests/test_factory_seed.py; grep -n "def _host" -A30 tests/test_factory_seed.py | head -40; grep -n "def _group_fields" -A30 plugins/factory/scripts/factory.py | grep -n closes
Exit: 0
Output:
    106-    """Every file under `root` but git's own, by its posix path."""
    107-    return {
    108-        p.relative_to(root).as_posix(): p.read_bytes()
    109-        for p in root.rglob("*")
    110-        if p.is_file() and ".git" not in p.relative_to(root).parts
    111-    }
    112-
    113-
    114-def _git_state(root: Path) -> dict:
    115-    return {
    116-        "status": _git(root, "status", "--porcelain", "--untracked-files=all"),
    117-        "branches": _git(root, "branch", "--list"),
    118-        "worktrees": _git(root, "worktree", "list", "--porcelain"),
    119-        "head": _git(root, "rev-parse", "HEAD"),
    120-    }
    121-
    3:12876-    `nits` its nits, `closes` every `Issue:` number once, `origin` `host` when any entry is."""
    4:12877-    closes: list[int] = []
    6:12879-        closes += [n for n in e["closes"] or [] if n not in closes]
    11:12884-        "closes": closes,

### Call 20

Command:
    sed -n 1600,1690p tests/test_autopilot.py
Exit: 0
Output:
        assert re.search(r"^origin: host$", head, re.M), head
        assert re.search(rf"^idea: {S1}$", head, re.M), head
        assert "serves: [O9]" not in text, "the writer's line is the script's to choose"
        assert body.lstrip().startswith("# 007 — Keep drafts\n"), body
        assert "No NNN here is touched." in body and "# NNN — a later heading" in body
        bare = ap.opened_intent(SCAFFOLD, draft, S1, [], number="007", serves=None, origin="self")
        assert "serves:" not in bare.split("---")[1] and "origin: self" in bare


    def test_intent_serves_prefers_the_goal_then_the_writer() -> None:
        """253: the goal's outcomes when it has open ones (a goal id read through the direction's
        goals), else the writer's own ids the product doc holds open, else `none`; nothing at all
        with no product doc."""
        goals = [{"id": "G1", "serves": ["O1", "O2"]}]
        assert ap.intent_serves({"serves": ["O3"]}, "[O1]", ["O1", "O3"], goals) == "[O3]"
        assert ap.intent_serves({"serves": ["G1", "O3"]}, "", ["O1", "O3"], goals) == "[O1, O3]"
        assert ap.intent_serves({"serves": ["O2"]}, "[O1, O7]", ["O1", "O3"], goals) == "[O1]"
        assert ap.intent_serves(None, "O3, O1", ["O1", "O3"], goals) == "[O3, O1]"
        assert ap.intent_serves({"serves": []}, "none", ["O1"], goals) == "none"
        assert ap.intent_serves(None, "[O2]", ["O1"], goals) == "none", "never a struck outcome"

### Call 21

Command:
    grep -n "public issue\|closes:\|\"closes\"" tests/test_land.py | head -20; sed -n 1600,1640p plugins/factory/scripts/landing.py
Exit: 0
Output:
        `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
        `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
        the same order (216 R25). `behind` is how far the change's branch is behind the base branch
        and the paths both changed since they parted (`_behind_base()`), a signal at `[land] behind`
        commits or more (289 R1), never an exclusion: `train --begin` brings such a change up to date
        before its first stack (`_bring_up_behind()`, 415). With `probe`, the base branch's
        `[land] probe` runs once for the change when set (`run_probe()`, 365 R7): a refusal, or an
        answer it couldn't read, is a signal, never an exclusion (R8). The close keys the change's own
        config sets (`close_keys_set()`, 452 R1) are one `commands` signal, a config that won't parse
        one too (R3); `named`, when given, gets each key the reader named, as `kinds` gets kinds."""
        signals, excluded = [], []
        kinds = [] if kinds is None else kinds

        def add(kind: str, *texts: str) -> None:
            signals.extend(texts)
            kinds.extend([kind] * len(texts))

        if pre is None:
            pre, out = _preflight(folder, worktree)
            if pre is None:

### Call 22

Command:
    sed -n 1590,1600p plugins/factory/scripts/landing.py; grep -n "risk_signals(\|def risk_signals\|_signals(.*pre=" tests/test_land.py | head -10
Exit: 0
Output:
            elif state["state"] == "running":
                out.insert(0, f"{said} is running: wait for it, or {build} if its session ended")
            else:
                out.insert(0, f"{said} is {state['state']}: {build}")
        return out


    def land_signals(
        folder: Path,
        worktree: Path,
        decision: str,

### Call 23

Command:
    grep -n "land_signals(" tests/*.py | head -10
Exit: 0
Output:
    tests/test_autopilot.py:263:    """R25: every string `land_signals()` gives comes with its kind, in order, each one of
    tests/test_autopilot.py:304:    signals, _ = L.land_signals(
    tests/test_autopilot.py:325:    signals, _ = L.land_signals(folder, root, "READY", {"land": {"auto": True}}, kinds=kinds)
    tests/test_factory_decisions.py:210:    assert open_signal in factory.landing.land_signals(folder, root, "READY", cfg)[0], (
    tests/test_factory_decisions.py:216:    assert open_signal not in factory.landing.land_signals(folder, root, "READY", cfg)[0], (
    tests/test_factory_decisions.py:638:        signals = factory.landing.land_signals(folder, root, "READY", cfg)
    tests/test_factory_decisions.py:874:    signals, _ = factory.landing.land_signals(folder, root, "READY", cfg, pre={}, kinds=kinds)
    tests/test_factory_decisions.py:889:    signals, _ = factory.landing.land_signals(folder, root, "READY", cfg, pre={})
    tests/test_factory_decisions.py:2252:    signals, _ = factory.landing.land_signals(folder, root, "ESCALATE", cfg, pre={})
    tests/test_factory_decisions.py:3160:    signals = factory.landing.land_signals(folder, root, "READY", cfg, pre={}, kinds=kinds)[0]

### Call 24

Command:
    sed -n 260,330p tests/test_autopilot.py; grep -n "Sdlc-Landed: by=auto\|by=auto" tests/test_land.py | head -5
Exit: 0
Output:
        assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
        assert list(dict.fromkeys(kinds)) == [k for k in L.SIGNAL_KINDS if k in kinds], "in order"
        assert L.SIGNAL_KINDS.index("commands") == L.SIGNAL_KINDS.index("deploy") + 1
        assert kinds[signals.index('sets what a close runs: git.push: unset → ["close"]')] == "commands"
        assert kinds[signals.index("impact: breaking")] == "impact"
        kept = "the landing review kept 1 change(s) in land-2: /sdlc-factory:build 008 builds them"
        assert kinds[signals.index(kept)] == "unbuilt", signals
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (None, "boom"))
        kinds = []
        signals, _ = L.land_signals(folder, root, "READY", {"land": {"auto": True}}, kinds=kinds)
        assert kinds == ["unread"] and len(signals) == 1
        # `land-check` prints each change's kinds beside its signals.
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (pre, ""))
        monkeypatch.setattr(
            factory.parking,
    405:    assert message.rstrip().endswith("Refs #8\nSdlc-Landed: by=auto")
    502:        assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
    556:    assert "Sdlc-Landed: by=auto" in landed, "the resolution and its review amended in"
    1004:    assert "Sdlc-Landed: by=auto" not in _git(tree, "log", "-1", "--format=%B")
    2793:    """R15: the gate's rule is the script's at the close too. A change committed `by=auto` whose

### Call 25

Command:
    sed -n 860,895p tests/test_factory_decisions.py; grep -n "^def _\|^from\|^import" tests/test_land.py | head -40
Exit: 0
Output:
    57:def _git(root: Path, *args: str) -> str:
    64:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    72:def _plugin(root: Path, name: str, version: str) -> None:
    210:def _module_empties() -> list[tuple[str, str]]:
    371:def _marked(path: Path) -> set[str]:
    435:def _repo(tmp_path: Path) -> Path:
    446:def _ready(
    729:def _folder(tree: Path) -> Path:
    733:def _resnap(tree: Path) -> None:
    742:def _held(tree: Path) -> Path:
    753:def _config(root: Path, text: str) -> None:
    761:def _with_cases(monkeypatch, scope: list[str]) -> None:
    976:def _carried(root: Path) -> tuple[Path, Path]:
    1058:def _shown(root: Path) -> tuple[Path, Path]:
    1185:def _found(root: Path, slug: str, line: str) -> tuple[Path, Path]:
    1401:def _entry(name: str, **parts) -> dict:
    1509:def _stepped(root: Path, slug: str) -> Path:
    1759:def _given(root: Path, capsys, tree: Path, *impacts: str) -> dict:
    1769:def _landed_impact(tree: Path) -> str:
    1991:def _hook(root: Path, says: str | None) -> None:

### Call 26

Command:
    sed -n 435,470p tests/test_land.py; sed -n 725,735p tests/test_land.py; grep -n "_ready(tmp_path" tests/test_land.py | head -3
Exit: 0
Output:
            encoding="utf-8",
        )
        (tree / "README.md").write_text(f"{first_line}\ntwo\nthree\n", encoding="utf-8")
        if reviewed:
            (folder / "build").mkdir()
            (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
            hashes = factory._tree_hashes(tree, "main")
            factory.snapshot_path(folder, 1).write_text(
                "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"

    CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"


    def _folder(tree: Path) -> Path:
        return tree / ".sdlc" / "work" / tree.name


    def _resnap(tree: Path) -> None:
        """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
        the ones the landing adds (246)."""

### Call 27

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "adopt or filed_from or cant_be_adopted" 2>&1 | tail -20
Exit: 0
Output:
            """585 R3: the label edit and the entry's post each land and lose their answer in turn; the
            rerun finishes, labelling #10 once and posting its entry once, and opens nothing."""
            clean = _repo(tmp_path / "clean")
            monkeypatch.setenv("FAKE_GH_STATE", str(tmp_path / "clean.json"))
            _seeded(tmp_path, [*_holders(), _filed()])
            (tmp_path / "gh.json").rename(tmp_path / "clean.json")
            assert _commit(clean, capsys, _edit(clean, FILED_BUG))[0] == 0
            want = json.loads((tmp_path / "clean.json").read_text())
    >       assert [c[:2] for c in _writes(want)] == [["issue", "edit"], ["issue", "comment"]]
    E       AssertionError: assert [['issue', 'c...', 'comment']] == [['issue', 'e...', 'comment']]
    E
    E         At index 0 diff: ['issue', 'create'] != ['issue', 'edit']
    E         Use -v to get more diff

    tests/test_register_github.py:979: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_an_idea_filed_from_an_issue_is_held_on_it
    FAILED tests/test_register_github.py::test_an_entry_whose_issue_cant_be_adopted_opens_its_own[unreadable]
    FAILED tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once
    3 failed, 6 passed, 36 deselected in 4.82s

### Call 28

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "adopt or filed_from or cant_be_adopted" 2>&1 | tail -20
Exit: 0
Output:
    .........                                                                [100%]
    9 passed, 36 deselected in 4.53s

### Call 29

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_an_idea_filed_from_an_issue_is_held_on_it 2>&1 | grep -E "assert|passed|failed" | head -5
Exit: 0
Output:
            assert code == 0, report
    >       assert not [c for c in gh()["calls"] if c[:2] == ["issue", "create"]], "no issue opened"
    E       assert not [['issue', 'create', '--title', 'Pinned drafts vanish', '--body-file', '-', ...]]
    1 failed in 0.46s

### Call 30

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_an_entry_whose_issue_cant_be_adopted_opens_its_own 2>&1 | grep -E "^E  .*assert|passed|failed|FAILED" | head -12
Exit: 0
Output:
    E       assert 0 == 1
    E       assert 0 == 1
    E       assert 0 == 1
    FAILED tests/test_register_github.py::test_an_entry_whose_issue_cant_be_adopted_opens_its_own[closed]
    FAILED tests/test_register_github.py::test_an_entry_whose_issue_cant_be_adopted_opens_its_own[change]
    FAILED tests/test_register_github.py::test_an_entry_whose_issue_cant_be_adopted_opens_its_own[landed]
    3 failed, 4 passed in 3.00s

### Call 31

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_register_github.py::test_an_entry_whose_issue_cant_be_adopted_opens_its_own[holds-an-entry]" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Output:
    E       assert 0 == 1
    1 failed in 0.46s

### Call 32

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Output:
    E           assert [{'number': 1... 'OPEN', ...}] == [{'number': 1... 'OPEN', ...}]
    1 failed in 1.13s

### Call 33

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "adopt or filed_from or cant_be_adopted" 2>&1 | tail -1
Exit: 0
Output:
    9 passed, 36 deselected in 5.31s

### Call 34

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "read_as_its_seed or no_entry_is_a_problem" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    E       assert False
    E       assert False
    3 failed, 45 deselected in 2.60s

### Call 35

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "read_as_its_seed" 2>&1 | grep -E "^E  |Error" | head -6
Exit: 0
Output:
    E       KeyError: '2026-12-02-1'
    tests/test_register_github.py:1004: KeyError

### Call 36

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_register_github.py 2>&1 | tail -5
Exit: 0
Output:
    tests/test_register_github.py:870: StopIteration
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_triage_on_issues - StopIteration
    1 failed, 47 passed in 70.67s (0:01:10)

### Call 37

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_an_adopted_issue_is_read_as_its_seed 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       KeyError: '2026-12-02-1'
    1 failed in 0.61s

### Call 38

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_an_adopted_issue_is_read_as_its_seed 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'2026-12-01-1': 1, '2026-12-01-2': 2}
    E       assert None == 10
    E        +  where None = <built-in method get of dict object at 0x10b472480>('2026-12-02-1')

### Call 39

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k no_entry_is_a_problem 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Output:
    E       assert False
    E       assert False
    2 failed, 46 deselected in 0.49s

### Call 40

Command:
    grep -n "cmd_mark_triaged\|def test.*triag" tests/test_archive.py | head -10
Exit: 0
Output:
    1805:def test_unmark_sends_an_issue_back_to_triage(tmp_path, gh) -> None:
    1853:def test_sync_sends_an_issue_that_left_the_closes_line_back_to_triage(tmp_path, gh, capsys) -> None:
    1923:def test_a_dropped_change_sends_the_issues_it_would_close_back_to_triage(
    2043:def test_mark_triaged_marks_what_main_has_committed_once(tmp_path, gh, capsys) -> None:
    2064:        code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    2097:        code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    2124:    code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    2128:        code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    2145:    code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    2167:    code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))

### Call 41

Command:
    sed -n 2000,2110p tests/test_archive.py
Exit: 0
Output:
        code, out = _json(capsys, lambda: sdlc.cmd_inbox_commit(root, triaged=["60=wontfix"],
                                                                 whys=["60=Out of scope"]))  # fmt: skip
        assert code == 0, out

        def views_of_a_run() -> list[str]:
            before = len(gh()["calls"])
            code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
            assert code == 0, out
            return sorted(c[2] for c in gh()["calls"][before:] if c[:2] == ["issue", "view"])

        assert views_of_a_run() == ["12", "15", "20", "60"], "the first run views each issue it marks"
        # #12 asked for more detail since; #60's close failed, leaving it open with its marks set.
        state = gh()
        for i in state["issues"]:
            if i["number"] == 12:
                i["labels"].append({"name": "needs-info"})
            if i["number"] == 60:
                i["state"], i["reason"] = "OPEN", None
        Path(os.environ["FAKE_GH_STATE"]).write_text(json.dumps(state), encoding="utf-8")
        assert views_of_a_run() == ["12", "15", "60"], "#20 alone is settled by the listing"

### Call 42

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py tests/test_archive.py -k "triage_on_issues or tells_an_adopted or still_labels_triaged" 2>&1 | grep -E "^E  .*|passed|failed" | head -10
Exit: 0
Output:
    E       AssertionError: {'filed': '2026-12-02-1', 'comment': 'Filed as 2026-12-02-1 ([bug]) in #10.', 'marker': '<!-- sdlc:intake:2026-12-02-1 -->', 'parent': None, ...}
    E       assert 'Filed as 202...bug]) in #10.' == 'Filed as 202...p will close.'
    E
    E         - Filed as 2026-12-02-1 ([bug]) on this issue, which the change that takes it up will close.
    E         + Filed as 2026-12-02-1 ([bug]) in #10.
            it, never labelled `triaged` nor given a parent, its `needs-info` taken off, and passed over by
    E       AssertionError: assert {'filed': '20...t': None, ...} == {'filed': '20... close.', ...}
    E
    E         Omitting 4 identical items, use -vv to show
    E         Differing items:

### Call 43

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py tests/test_archive.py -k "triage_on_issues or tells_an_adopted or still_labels_triaged" 2>&1 | grep -E "^E  .*|passed|failed" | head -10
Exit: 0
Output:
    3 passed, 247 deselected in 3.24s

### Call 44

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_triage_tells_an_adopted_issue_once 2>&1 | grep -E "^E  .*|passed|failed" | head -3
Exit: 0
Output:
            it, never labelled `triaged` nor given a parent, its `needs-info` taken off, and passed over by
    E           AssertionError: (10, [{'name': 'priority:high'}, {'name': 'sdlc:bug'}, {'name': 'triaged'}])
    E           assert not ({'needs-info', 'triaged'} & {'priority:high', 'sdlc:bug', 'triaged'})

### Call 45

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_the_file_register_still_labels_triaged 2>&1 | grep -E "^E  .*|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: []
    E       assert {'name': 'triaged'} in []
    1 failed in 0.28s

### Call 46

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_triage_tells_an_adopted_issue_once 2>&1 | grep -E "^E  .*|passed|failed" | head -3
Exit: 0
Output:
            it, never labelled `triaged` nor given a parent, its `needs-info` taken off, and passed over by
    E       AssertionError: [['issue', 'view', '10', '--json', 'number,state,comments,labels,parent'], ['issue', 'view', '12', '--json', 'number,state,comments,labels,parent']]
    E       assert [['issue', 'v...bels,parent']] == []

### Call 47

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py tests/test_archive.py -k "triage_on_issues or tells_an_adopted or still_labels_triaged" 2>&1 | tail -1
Exit: 0
Output:
    3 passed, 247 deselected in 1.93s

### Call 48

Command:
    sed -n 1,80p tests/test_intake.py
Exit: 0
Output:
        return root


    def _change(root: Path, name: str, closes: str) -> Path:
        number, slug = name.split("-", 1)
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True, exist_ok=True)
        text = INTENT.format(id=number, slug=slug, closes=closes)
        (folder / "intent.md").write_text(text, encoding="utf-8")
        return folder


    def _problems(root: Path, kind: str) -> list[str]:
        return [p["detail"] for p in sdlc.analyze(root)["problems"] if p["kind"] == kind]


    # R1. An entry carries its issues, the first the others' parent.


    def test_an_entry_reads_its_issues_in_order(tmp_path: Path) -> None:

### Call 49

Command:
    cat >> tests/test_intake.py <<'EOF'


    # 585 R6. An issue someone filed, adopted as its seed's own, is the register's on every machine.


    def test_intake_never_offers_an_adopted_issue(tmp_path: Path, gh, capsys) -> None:
        import json

        import test_register_github as trg

        rg = trg.sdlc.register_github
        root = trg._repo(tmp_path)
        trg._seeded(tmp_path, [*trg._holders(), trg._filed()])
        code, report = trg._commit(root, capsys, trg._edit(root, trg.FILED_BUG))
        assert code == 0, report
        # The teammate: a clone of its own, its register cache and send record empty.
        mate = tmp_path / "mate"
        _git(tmp_path, "clone", "-q", str(root), str(mate))
        _git(mate, "remote", "set-url", "origin", "https://github.com/o/r.git")
        common = trg.sdlc.git_common_dir(mate)
        assert not (common / rg.REGISTER_CACHE).exists() and not (common / rg.REGISTER_SENDS).exists()
        for where in (root, mate):
            capsys.readouterr()
            assert trg.sdlc.cmd_intake(where) == 0
            out = json.loads(capsys.readouterr().out)
            assert out["unavailable"] is None, out
            assert 10 not in [i["number"] for i in out["issues"]], (where, out["issues"])
            assert 10 not in [i["number"] for i in out["dangling"]], (where, out["dangling"])
        found, _ = trg.sdlc._intake_tracker(mate, trg.sdlc.load_config(mate)[0])
        before = len(gh()["calls"])
        trg.sdlc.unmark_withdrawn(mate, found, found.open_marks())
        trg.sdlc.withdraw_issues(mate, found, "012-reopen-drafts", set())
        assert not [c for c in trg._writes(gh())[0:] if c in gh()["calls"][before:] and "10" in c]
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_intake.py::test_intake_never_offers_an_adopted_issue 2>&1 | grep -E "^E  .*|passed|failed" | head -5
Exit: 0
Output:
    1 passed in 0.85s

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_intake.py")
    t = p.read_text()
    old = '    assert not [c for c in trg._writes(gh())[0:] if c in gh()["calls"][before:] and "10" in c]\n'
    new = ('    touched = [c for c in gh()["calls"][before:] if c[:1] == ["issue"] and c[2:3] == ["10"]]\n'
           '    assert touched == [], "neither send-back views or edits it"\n')
    assert old in t
    p.write_text(t.replace(old, new), encoding="utf-8")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 51

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_intake.py::test_intake_never_offers_an_adopted_issue 2>&1 | grep -E "^E  .*|passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: (PosixPath('<tmp>/pytest-of-<user>/pytest-221/test_intake_never_...ub.com/o/r/issues/10', 'title': 'pinned drafts gone??', 'body': 'They vanish.\r
    E             \r
    E             Steps: pin one, reload.

### Call 52

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_intake.py::test_intake_never_offers_an_adopted_issue 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.85s

### Call 53

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_change_takes_an_adopted_issue 2>&1 | grep -E "^E  .*|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: ⚠  #10 isn't marked as 2026-12-02-1's issue
    E
    E       assert 1 == 0
    1 failed in 0.72s

### Call 54

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_change_takes_an_adopted_issue 2>&1 | grep -E "^E  .*|passed|failed" | head -4
Exit: 0
Output:
    1 passed in 0.68s

### Call 55

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_change_takes_an_adopted_issue 2>&1 | grep -E "^E  .*|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: <!-- sdlc:keep-pins -->
    E         They vanish.
    E

### Call 56

Command:
    sed -n 1,60p tests/intents.py | head -70; grep -n "def cmd_sync" scripts/sdlc.py
Exit: 0
Output:
        for name in wanted:
            heading = f"## {name}"
            lines = body.splitlines()
            if heading not in (ln.rstrip() for ln in lines):
                body = body.rstrip("\n") + f"\n\n{heading}\n\nWritten.\n"
                continue
            at = next(i for i, ln in enumerate(lines) if ln.rstrip() == heading)
            rest = lines[at + 1 :]
            end = next((i for i, ln in enumerate(rest) if ln.startswith("## ")), len(rest))
            if not any(ln.strip() for ln in rest[:end]):
                lines[at + 1 : at + 1] = ["", "Written."]
                body = "\n".join(lines) + ("\n" if body.endswith("\n") else "")
        return head + body


    def write(path: Path, origin: str = "self") -> Path:
        """Rewrite the intent at `path` as `written()` gives it; `path` back."""
        path.write_text(written(path.read_text(encoding="utf-8"), origin), "utf-8", newline="\n")
        return path
    3947:def cmd_sync(root: Path, ident: str | None) -> int:

### Call 57

Command:
    cat >> tests/test_archive.py <<'EOF'


    def test_sync_and_close_keep_the_filed_text(tmp_path, gh, capsys) -> None:
        """585 R8: on a change's issue someone filed, two syncs and close's archive rewrite only the
        text above `<!-- sdlc:filed -->`, leaving the mark and the filer's body after it exactly as
        `adopt()` wrote them, and the archive reads back as archived."""
        import intents
        import test_register_github as trg

        root, folder = trg._taken(tmp_path, capsys)
        intents.write(folder / "intent.md")
        mark = sdlc.register_github.FILED_MARK
        kept = f"{mark}\n{trg.FILED_BODY}"
        for _ in range(2):
            capsys.readouterr()
            assert sdlc.cmd_sync(root, "010") == 0, capsys.readouterr()
            body = _issue(gh, 10)["body"]
            assert body[body.index(mark) :] == kept, body
            assert body.startswith("<!-- sdlc:010-keep-pins -->"), body
        change = sdlc._tracker_change(root, folder)
        assert change["keep_from"] == mark
        tracker = sdlc.tracker(root, sdlc.load_config(root)[0])
        url, why = tracker.archive(change)
        assert why is None and url.endswith("/issues/10"), why
        body = _issue(gh, 10)["body"]
        assert body[body.index(mark) :] == kept, body
        assert body.startswith(change["body"].rstrip("\n") + "\n\n" + mark), body
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    t = p.read_text()
    anchor = 'SPLIT = ("## [2026-12-02-2]'
    new = '''def test_sync_keeps_a_filed_issue_s_title(tmp_path, gh, capsys) -> None:
        """585 R13: sync never retitles the change's issue someone filed: no `--title` edit, and the
        filer's title stays."""
        import intents

        root, folder = _taken(tmp_path, capsys)
        intents.write(folder / "intent.md")
        rec = sdlc.load_change(folder, root)
        assert sdlc.TITLE_ID_RE.sub("", rec["title"]) != "pinned drafts gone??"
        capsys.readouterr()
        assert sdlc.cmd_sync(root, "010") == 0, capsys.readouterr()
        assert not [c for c in gh()["calls"] if c[:2] == ["issue", "edit"] and "--title" in c]
        assert _issues(gh())[10]["title"] == "pinned drafts gone??"


    '''
    assert anchor in t
    p.write_text(t.replace(anchor, new + anchor, 1), encoding="utf-8")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_sync_and_close_keep_the_filed_text tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title 2>&1 | grep -E "^E  .*|passed|failed" | head -8
Exit: 0
Output:
    E           ValueError: substring not found
    E       AssertionError: assert not [['issue', 'edit', 'https://github.com/o/r/issues/10', '--title', 'keep pins']]
    2 failed in 1.92s

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_archive.py")
    t = p.read_text()
    old = "assert body[body.index(mark) :] == kept, body"
    assert t.count(old) == 2
    t = t.replace(old, "assert mark + body.partition(mark)[2] == kept, body")
    p.write_text(t, encoding="utf-8")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_sync_and_close_keep_the_filed_text 2>&1 | grep -E "^E  .*|passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: <!-- sdlc:010-keep-pins -->
    E             | Tier | Stage | Impact | Branch | Commit | Depends on | Updated |
    E             |---|---|---|---|---|---|---|

### Call 59

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_sync_and_close_keep_the_filed_text tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title 2>&1 | grep -E "^E  .*|passed|failed" | head -8
Exit: 0
Output:
    2 passed in 1.98s

### Call 60

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_sync_and_close_keep_the_filed_text 2>&1 | grep -E "^E  .*Error|passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: <!-- sdlc:010-keep-pins -->
    1 failed in 0.90s

### Call 61

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title 2>&1 | grep -E "^E  .*Error|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert not [['issue', 'edit', 'https://github.com/o/r/issues/10', '--title', 'keep pins']]
    1 failed in 0.81s

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    t = p.read_text()
    anchor = 'SPLIT = ("## [2026-12-02-2]'
    new = '''def test_a_dropped_change_gives_the_filed_issue_back(tmp_path, gh, capsys, monkeypatch) -> None:
        """585 R9: a change dropped from an issue someone filed gives it back as filed: its body the
        filer's, byte for byte, the change's labels off and the seed's kept, open, through sync and
        close alike; and `new` failing after it took one gives it back the same way."""
        import intents
        import test_archive as ta

        root, folder = _taken(tmp_path, capsys)
        seed = {"sdlc:bug", "priority:high"}
        intents.write(folder / "intent.md")
        intent = folder / "intent.md"
        intent.write_text(intent.read_text() + "\\n## Dropped\\n\\nNot wanted now.\\n", encoding="utf-8")
        assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
        capsys.readouterr()
        assert sdlc.cmd_sync(root, "010") == 0, capsys.readouterr()
        issue = _issues(gh())[10]
        assert (issue["state"], _labels(issue), issue["body"]) == ("OPEN", seed, FILED_BODY), issue
        code, out = ta._close(root, capsys, "010")
        assert code == 0, out
        issue = _issues(gh())[10]
        assert (issue["state"], _labels(issue), issue["body"]) == ("OPEN", seed, FILED_BODY), issue
        assert sdlc.register_github.seed_of(root, 10)[0] == "2026-12-02-1"
        # `new` failing after it took the issue gives the filer's body back.
        monkeypatch.setattr(sdlc, "_add_worktree", lambda *a: (None, "boom"))
        code, said = _new(root, capsys, "keep-pins-again", "2026-12-02-1")
        assert code == 1 and "gave back" in said, said
        issue = _issues(gh())[10]
        assert (issue["state"], _labels(issue), issue["body"]) == ("OPEN", seed, FILED_BODY), issue


    '''
    assert anchor in t
    p.write_text(t.replace(anchor, new + anchor, 1), encoding="utf-8")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back 2>&1 | grep -E "^E  .*|passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: {'number': 10, 'title': 'pinned drafts gone??', 'url': 'https://github.com/o/r/issues/10', 'state': 'OPEN', ...}
    E       assert ('OPEN', {'pr...ch change.\n') == ('OPEN', {'pr...e, reload.\n')
    E
    E         At index 2 diff: "<!-- sdlc:seed:2026-12-02-1 -->\nA bug in this repo's register, filed as 2026-12-02-1: Pinned drafts vanish\n\nIts entry is the comment below this one, which the register reads; this text is a summary, rewritten
    E         Use -v to get more diff
    1 failed in 1.46s

### Call 63

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back 2>&1 | grep -E "^tests/.*Error" | head -3
Exit: 0
Output:
    tests/test_register_github.py:1094: AssertionError

### Call 64

Command:
    sed -n 1090,1095p tests/test_register_github.py
Exit: 0
Output:
        monkeypatch.setattr(sdlc, "_add_worktree", lambda *a: (None, "boom"))
        code, said = _new(root, capsys, "keep-pins-again", "2026-12-02-1")
        assert code == 1 and "gave back" in said, said
        issue = _issues(gh())[10]
        assert (issue["state"], _labels(issue), issue["body"]) == ("OPEN", seed, FILED_BODY), issue

### Call 65

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "dropped" 2>&1 | grep -E "^E  .*|passed|failed" | head -6
Exit: 0
Output:
    2 passed, 50 deselected in 2.48s

### Call 66

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back 2>&1 | grep -E "^E  .*Error|^tests/.*Error|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'number': 10, 'title': 'pinned drafts gone??', 'url': 'https://github.com/o/r/issues/10', 'state': 'OPEN', ...}
    tests/test_register_github.py:1083: AssertionError
    1 failed in 0.86s

### Call 67

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_intake.py tests/test_archive.py 2>&1 | tail -6
Exit: 0
Output:
    ........................................................................ [ 27%]
    ........................................................................ [ 54%]
    ........................................................................ [ 81%]
    ................................................                         [100%]
    264 passed in 168.55s (0:02:48)

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    anchor = "@needs_uv\ndef test_open_seed_refuses_a_setup_or_group_changed_since_shown("
    new = '''@needs_uv
    @pytest.mark.parametrize("issues, closes", [("#1, #15", "[15]"), ("#1", "")])
    def test_open_seed_leaves_the_taken_issue_off_closes(
        tmp_path, capsys, monkeypatch, issues, closes
    ) -> None:
        """585 R10: the group's `Issue:` numbers go on `closes:` less the change's own number, and with
        none left the line is written blank, never naming the issue the change took as its own."""
        monkeypatch.setattr(
            sys.modules[__name__], "REGISTER", REGISTER.replace("Issue: #12, #15", f"Issue: {issues}")
        )
        root, _ = _group_opened(tmp_path, capsys, [FILED])
        code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
        assert code == 0 and out["refusals"] == [], out
        assert out["change"].startswith("001-"), out["change"]
        _, change = _change_of(root, out["change"])
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert _line(text, "closes") == closes, text


    '''
    assert anchor in t
    t = t.replace(anchor, new + anchor, 1)
    p.write_text(t, encoding="utf-8")
    EOF
    grep -n "^import sys\|^import" tests/test_factory_seed.py | head
Exit: 0
Output:
    14:import hashlib
    15:import json
    16:import re
    17:import subprocess
    18:import sys
    22:import orphans
    23:import pytest

### Call 69

Command:
    sed -n 1,36p tests/test_factory_seed.py | grep -n "import\|needs_uv"
Exit: 0
Output:
    12:from __future__ import annotations
    14:import hashlib
    15:import json
    16:import re
    17:import subprocess
    18:import sys
    19:from datetime import date
    20:from pathlib import Path
    22:import orphans
    23:import pytest
    24:from factory_helpers import (
    32:    needs_uv,

### Call 70

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py::test_opened_intent_leaves_its_own_issue_off_closes tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes 2>&1 | grep -E "^E  .*Error|^E  +assert|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError:
    E       assert None
    E       AssertionError: ---
    E       assert '[1, 15]' == '[15]'
    E       AssertionError: ---
    E       assert '[1]' == ''
    3 failed in 4.48s

### Call 71

Command:
    grep -n "closes: \[\|when the seed names issues" plugins/factory/scripts/autopilot.py | head -3; uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py::test_opened_intent_leaves_its_own_issue_off_closes tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes tests/test_factory_seed.py::test_open_seed_writes_a_group_on_idea_fixes_and_closes 2>&1 | grep -E "^E  .*Error|^E  +assert|passed|failed" | head -8
Exit: 0
Output:
    1419:    YAML), `idea:`, `depends_on:`, `closes:` (when the seed names issues), `serves:` (when there
    6 passed in 7.23s

### Call 72

Command:
    sed -n 1416,1422p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        number: str | None = None, serves: str | None = None, origin: str | None = None,
    ) -> str:  # fmt: skip
        """The scaffold `new` wrote, its frontmatter kept line for line (`id:` as it is, never through
        YAML), `idea:`, `depends_on:`, `closes:` (when the seed names issues), `serves:` (when there
        is a product doc), `origin:` and `opened_by: autopilot` set by line, then the draft's body,
        its first `# NNN` heading given the change's `number` (253)."""
        lines = scaffold.splitlines(keepends=True)

### Call 73

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py::test_opened_intent_leaves_its_own_issue_off_closes tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes 2>&1 | grep -E "^E  +assert|passed|failed" | head -8
Exit: 0
Output:
    E       assert None
    E       assert '[1, 15]' == '[15]'
    E       assert '[1]' == ''
    3 failed in 3.03s

### Call 74

Command:
    grep -n "def cmd_preflight\|_closes_report(" scripts/sdlc.py | head; grep -n "cmd_preflight(" tests/test_preflight.py | head -3
Exit: 0
Output:
    13469:def cmd_preflight(root: Path, ident: str) -> int:
    13492:        "closes": _closes_report(root, path),
    13898:    print(json.dumps(_closes_report(root, path), indent=2, ensure_ascii=False))
    13911:def _closes_report(root: Path, path: Path) -> dict:
    149:    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    173:    sdlc.cmd_preflight(root, "001")
    184:    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))

### Call 75

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    t = p.read_text()
    anchor = 'SPLIT = ("## [2026-12-02-2]'
    new = '''def test_preflight_names_a_filed_own_issue(tmp_path, gh, capsys, monkeypatch) -> None:
        """585 R11: preflight's `closes` part names the change's own issue when someone filed it
        (`filed`), and says why when the register on issues can't be read (`filed_unread`); a change
        on the plugin's own seed issue gets neither."""
        import intents

        root, folder = _taken(tmp_path, capsys)
        intents.write(folder / "intent.md")
        capsys.readouterr()
        assert sdlc.cmd_preflight(root, "010") == 0
        said = json.loads(capsys.readouterr().out)["closes"]
        assert said.get("filed") == [10] and "filed_unread" not in said, said
        cache = sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE
        cache.unlink()
        monkeypatch.setenv("FAKE_GH_FAIL", "list")
        said = sdlc._closes_report(root, folder)
        assert "filed" not in said and "couldn't be read" in said.get("filed_unread", ""), said
        monkeypatch.delenv("FAKE_GH_FAIL")
        assert _new(root, capsys, "reopen-drafts", "2026-12-01-1")[0] == 0
        other = root / ".claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts"
        said = sdlc._closes_report(root, other)
        assert "filed" not in said and "filed_unread" not in said, said


    '''
    assert anchor in t
    p.write_text(t.replace(anchor, new + anchor, 1), encoding="utf-8")
    EOF
    cat >> tests/test_land.py <<'EOF'


    @pytest.mark.parametrize(
        "closes", [{"closes": [], "filed": [12]}, {"closes": [], "filed_unread": "GitHub couldn't"}]
    )
    def test_a_filed_own_issue_is_an_issue_signal(tmp_path, closes) -> None:
        """585 R11: a change whose own issue someone filed, or whose register on issues can't be read
        to say, carries the `issue` signal, so it never lands `Sdlc-Landed: by=auto`; with neither,
        and no `closes:`, it doesn't."""
        root = _repo(tmp_path)
        tree = _ready(root, "keep-pins", "kept")
        folder = _folder(tree)
        cfg = factory.load_config(tree)[0]
        kinds: list[str] = []
        signals, _ = factory.landing.land_signals(
            folder, tree, "READY", cfg, pre={"closes": closes}, kinds=kinds
        )
        assert "issue" in kinds, signals
        kinds = []
        signals, _ = factory.landing.land_signals(
            folder, tree, "READY", cfg, pre={"closes": {"closes": []}}, kinds=kinds
        )
        assert "issue" not in kinds, signals
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_preflight_names_a_filed_own_issue tests/test_land.py::test_a_filed_own_issue_is_an_issue_signal 2>&1 | grep -E "^E  +assert|^E  .*Error|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: {'change': '010-keep-pins', 'closes': []}
    E       assert (None == [10])
    E       AssertionError: []
    E       assert 'issue' in []
    E       AssertionError: []
    E       assert 'issue' in []
    3 failed in 2.09s

### Call 76

Command:
    grep -n '"id"' scripts/sdlc.py | sed -n 1,5p; uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_preflight_names_a_filed_own_issue tests/test_land.py::test_a_filed_own_issue_is_an_issue_signal 2>&1 | grep -E "^E  +assert|^E  .*Error|passed|failed" | head -8
Exit: 0
Output:
    1005:            {"id": i["id"], "name": i["name"], "title": i["title"]}
    1574:        "id": m.group(1),
    1697:        open_bugs = {e["id"] for e in inbox_entries(checkout_of(path)) if is_bug(e)}
    1737:    known = {i["id"] for i in product["items"]}
    2196:    out["open"] = [e["id"] for e in out["entries"] if e["disposition"] == "open"]
    3 passed in 1.81s

### Call 77

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_preflight_names_a_filed_own_issue tests/test_land.py::test_a_filed_own_issue_is_an_issue_signal 2>&1 | grep -E "^E  +assert|^E  .*Error|passed|failed|^FAILED" | head -8
Exit: 0
Output:
    E       AssertionError: {'change': '010-keep-pins', 'closes': []}
    E       assert (None == [10])
    E       AssertionError: []
    E       assert 'issue' in []
    FAILED tests/test_register_github.py::test_preflight_names_a_filed_own_issue
    FAILED tests/test_land.py::test_a_filed_own_issue_is_an_issue_signal[closes0]
    2 failed, 1 passed in 1.52s

### Call 78

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_filed_own_issue_is_an_issue_signal 2>&1 | grep -E "^E  +assert|passed|failed|^FAILED" | head -4
Exit: 0
Output:
    E       assert 'issue' in []
    FAILED tests/test_land.py::test_a_filed_own_issue_is_an_issue_signal[closes1]
    1 failed, 1 passed in 0.77s

### Call 79

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_preflight_names_a_filed_own_issue tests/test_land.py::test_a_filed_own_issue_is_an_issue_signal 2>&1 | tail -1; grep -n "SIGNAL\|public issue\|closes:)" plugins/factory/README.md docs/*.md | head
Exit: 0
Output:
    3 passed in 1.67s
    plugins/factory/README.md:1649:A seed whose `Issue:` line names a public issue only when `--seeds` names it, since its text is an
    docs/FEATURES.md:105:- **`upstream bug`**: a bug in the plugin met in a host, filed by `/sdlc:bug` as a public issue on the plugin's repo (`sdlc.py upstream`), from an allowlist with the host's specifics cut, after the exact body is shown,

### Call 80

Command:
    grep -n '`issue`\|closes:` line\b' plugins/factory/README.md | head -20; grep -n "preflight.*closes\|closes.*part" docs/REFERENCE.md | head
Exit: 0
Output:
    459:  carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit
    1650:outsider's and nobody reads it before it is built. Such a seed is opened with the `closes:` line
    1651:`/sdlc:intent` writes, so its landing carries the `issue` signal and the issue is closed; one whose

### Call 81

Command:
    sed -n 450,462p plugins/factory/README.md; sed -n 1645,1656p plugins/factory/README.md; grep -n "risk signal\|signals:" plugins/factory/README.md | head
Exit: 0
Output:
      `closes:` together: a build can add an issue to it, never drop one, so it can't lift the bar on
      carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit
      and Write tools, which work in the change's worktree; it does not protect against a shell
      command that can reach the git common dir, which could append to the ledger itself.
    - **One machine budget.** New to how parallel changes share the machine? [MACHINE.md](MACHINE.md)
    is missing or has a problem, and offers `change the ranking`, which approves nothing;
    `--begin --ranking <hash>` fixes the ranking the preview showed into the run's state, refusing one
    that changed since, and removes the file. The run builds in that order, and its summary lists the
    ranking it ran under. A priority only informs the order and the planner: nothing branches on `low`.
    A seed whose `Issue:` line names a public issue only when `--seeds` names it, since its text is an
    outsider's and nobody reads it before it is built. Such a seed is opened with the `closes:` line
    `/sdlc:intent` writes, so its landing carries the `issue` signal and the issue is closed; one whose
    `Issue:` line can't be read is held before any agent runs.

    **What it holds**, unlanded, with nothing that depends on it built: a change touching the code
    the run runs, whatever `guards` says, where the plugin is read in place from the repo it lands
    into (`sdlc`'s `scripts/`, `templates/`, `guide/`, `hooks/` and `.claude-plugin/`, the factory's
    121:  one approval that approves itself only when no change in it carries a risk signal, the
    1481:auto = true                                # a batch with no risk signal lands without asking
    1772:landing's question shows them passed, carries no risk signal for them, and runs them only again as

### Call 82

Command:
    sed -n 26,36p skills/triage/SKILL.md; grep -n "mark(\|needs_info(\|intake()\|keep_from\|seed_body" docs/CONTRIBUTING.md | head
Exit: 0
Output:
    People who don't run a session file issues on GitHub. Until something reads them they sit outside
    the pipeline: nothing lists them, nothing closes them when the work lands, and their filer never
    hears back. This skill reads them, checks each against the repo, and records a verdict for each one:
    an inbox entry, a place on an open change's `closes:` line, or a verdict that closes it now. Every
    issue it touches ends with a comment and a parent to follow, or is the parent itself.

    **One record per issue, written before the issue is told.** The register's commit, or the change's
    `closes:` line, comes first. The labels, comments and parents come after, from `mark-triaged`, so a
    run that stops halfway is finished by the next one and never files anything twice.

    547:`intake()` passes over every issue carrying a seed label (`SEED_LABELS`), which are the register's.
    598:A tracker that reads the issues people file has `intake()`. The commands that read or mark issues
    599:go through `_intake_tracker()`, which refuses a tracker without it: `intake` (`intake()`,
    600:`dangling()`), `closes` and ship's `preflight` (`titles()`), `needs-info` (`needs_info()`), and
    601:`mark-triaged` and `sync` (`mark()`, `open_marks()`, `open_numbers()`, `unmark()`, and
    603:whenever the tracker has `mark()`, with or without `intake()`, calling `mark()`, `open_marks()`,
    604:`open_numbers()`, `unmark()` and `closed_by()`. `closed_by()` is also read on its own, whenever
    609:- `intake()`: the open issues no change claims and triage hasn't marked, as
    613:  `(issues, None)` or `(None, why)`. `sdlc.py intake`, beside `intake()`;
    621:- `mark(number, comment, marker, parent=None, close=None)`: record triage on an issue: the comment

### Call 83

Command:
    sed -n 615,640p docs/CONTRIBUTING.md
Exit: 0
Output:
    - `mark(number, comment, marker, parent=None, close=None)`: record triage on an issue: the comment
      once (under `marker`), marked triaged and no longer waiting, `parent` as its parent, and closed
      for `close` (`completed` or `not planned`). `sdlc.py mark-triaged`, `sync` for a change's
      `closes:`, and close once the change has landed;
    - `unmark(number, comment, marker)`, optional: send an issue back to triage: the comment once
      (under `marker`), no longer marked triaged, and no parent. `sdlc.py sync`, for an issue the
      change marked that has left its `closes:` line and that nothing else the repo holds records
      (`withdraw_issues()`), only when the tracker also has `open_marks()`. A full marking pass
      (close, `mark-triaged`), for an issue it marked whose record went, unless a commit the base
      branch hasn't pushed closes it (`unmark_withdrawn()`), only when the tracker also has
      `open_marks()` and `closed_by()`. A dropped change's
      `closes:` issues are the tracker's own to let go, in `archive()`, with core's text;
    - `needs_info(number, comment)`: ask the issue's author for detail, once until they reply, and
      mark it waiting. `sdlc.py needs-info`, for `/sdlc:triage`;
    - `closed_by(message)`, optional: the issue numbers a commit message closes once it reaches the
      default branch, reading no network. The unpushed commits status, close and release report
      (`_unpushed()`), for the issues a push would close, and a full marking pass reads
      (`unpushed_closes()`), so it leaves an issue the push will close for the push.

    `change` is a dict: the change's record (`id`, `slug`, `name`, `title`, `tier`, `stage`, `impact`,

### Call 84

Command:
    sed -n 640,660p docs/CONTRIBUTING.md
Exit: 0
Output:
    `change` is a dict: the change's record (`id`, `slug`, `name`, `title`, `tier`, `stage`, `impact`,
    `depends_on`, `updated`), its `branch` and `sha`, the `issue_title` its issue carries (the heading
    without its id, or None when unread), the rendered `marker`, `body` and `comments`, an
    `error` when it couldn't be rendered, `vocabulary` (every
    tier, stage and impact, an impact's old name included, so its label comes off) and `fields` (the project doc's fields that are on, with the intent's
    values: mirror these exactly, and never touch one that isn't there). A tracker never imports
    `sdlc.py` and never reads `.sdlc/`, the change folder included; it has the standard library and the script's
    PEP 723 dependencies, nothing more. Core never calls `gh`: every call lives in the tracker. Drive
    it in the tests through a fake of its command-line tool on `PATH`, as the `gh` fixture in
    `tests/conftest.py` does.

    ## Releasing

    Releases are made with the plugin's own release loop: `/sdlc:release` from the main checkout,
    then `/sdlc:publish`. `sdlc` and `sdlc-factory` always release as one version, held in both
    manifests and `pyproject.toml`.

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/CONTRIBUTING.md")
    t = p.read_text()
    reps = [
    ("""- `mark(number, comment, marker, parent=None, close=None)`: record triage on an issue: the comment
      once (under `marker`), marked triaged and no longer waiting, `parent` as its parent, and closed
      for `close` (`completed` or `not planned`). `sdlc.py mark-triaged`, `sync` for a change's
      `closes:`, and close once the change has landed;""",
    """- `mark(number, comment, marker, parent=None, close=None, label=True)`: record triage on an
      issue: the comment once (under `marker`), marked triaged and no longer waiting, `parent` as its
      parent, and closed for `close` (`completed` or `not planned`). With `label=False`, for an issue
      that holds its own seed's entry on the register on GitHub issues (585), it is never marked
      triaged; core passes the argument only then. `sdlc.py mark-triaged`, `sync` for a change's
      `closes:`, and close once the change has landed;"""),
    ("""- `verdict_comments()`: the issues a verdict comment may be on, in `holders()`' shape, for
      `_verdicts()`.""",
    """- `verdict_comments()`: the issues a verdict comment may be on, in `holders()`' shape, for
      `_verdicts()`;
    - `issue(number)`: one issue in any state, in `holders()`' shape, `(issue, None)` or `(None,
      why)`. Read-only: `write()` reads the issue an idea's or a bug's `Issue:` line names, to hold the
      entry on it when someone filed it (585)."""),
    ("""an
    `error` when it couldn't be rendered, `vocabulary` (every""",
    """an
    `error` when it couldn't be rendered, `keep_from` with the register on GitHub issues (a line, `<!--
    sdlc:filed -->`: on an issue whose body holds it alone, `sync()` and `archive()` replace only the
    text above it, leave that line and the rest as they are, and never retitle the issue, 585),
    `seed_body` for a dropped change on a seed's issue (the body it goes back to), `vocabulary` (every"""),
    ]
    for old, new in reps:
        assert old in t, old[:60]
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 86

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/triage/SKILL.md")
    t = p.read_text()
    reps = [
    ("""an inbox entry, a place on an open change's `closes:` line, or a verdict that closes it now. Every
    issue it touches ends with a comment and a parent to follow, or is the parent itself.
    """,
    """an inbox entry, a place on an open change's `closes:` line, or a verdict that closes it now. Every
    issue it touches ends with a comment and a parent to follow, or is the parent itself. With the
    register on GitHub issues, an idea or a bug filed from an issue is held on that issue itself,
    labelled with its kind: no second issue is opened, and the change that takes it up closes it.
    """),
    ("""> `Open an issue for each of these entries (an idea's or a bug's its own, a nit as a comment on its theme's) and comment each verdict that closes an issue on it; add the covered issues to their changes' closes: lines; ask the needs-info issues' authors; then label, comment on and relate every issue above on GitHub? (yes / change a line / no)`""",
    """> `Hold each idea or bug filed from an issue on that issue itself, labelled with its kind and opening no second issue, open an issue for any other idea or bug, and put each nit as a comment on its theme's; comment each verdict that closes an issue on it; add the covered issues to their changes' closes: lines; ask the needs-info issues' authors; then label, comment on and relate every issue above on GitHub? (yes / change a line / no)`"""),
    ("""   anything there is uncommitted: say what it printed and stop. On GitHub issues it commits
       nothing: the entries go on their issues and each verdict is a comment on its own issue, and a
       refusal after a write is safe to run again, since what was written is skipped.""",
    """   anything there is uncommitted: say what it printed and stop. On GitHub issues it commits
       nothing: an idea or a bug filed from an issue is held on that issue itself, labelled with its
       kind, and no second issue is opened; any other entry goes on an issue of its own, a nit on its
       theme's; each verdict is a comment on its own issue; and a refusal after a write is safe to run
       again, since what was written is skipped."""),
    ("""   `sync` once per change an issue was added to. `mark-triaged` comments once on each issue the repo
       records, labels it `triaged`, sets its parent (an entry's first issue, or the change's issue),
       and closes each one a verdict closed.""",
    """   `sync` once per change an issue was added to. `mark-triaged` comments once on each issue the repo
       records, labels it `triaged`, sets its parent (an entry's first issue, or the change's issue),
       and closes each one a verdict closed. An issue held on itself is told so and never labelled
       `triaged`: its kind's label already keeps it out of `intake`."""),
    ]
    for old, new in reps:
        assert old in t, old[:60]
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 87

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    reps = [
    ("""| An issue labelled `sdlc:idea` or `sdlc:bug` | one idea or bug: its body opens `<!-- sdlc:seed:<id> -->` and is a summary, never read back; its first comment, opening `<!-- sdlc:entry:<id> -->`, is the entry, word for word |""",
    """| An issue labelled `sdlc:idea` or `sdlc:bug` | one idea or bug: its first comment, opening `<!-- sdlc:entry:<id> -->`, is the entry, word for word. One the plugin opened has a body opening `<!-- sdlc:seed:<id> -->`, a summary never read back. An idea or a bug filed from an issue is held on that issue itself, labelled with its kind, and no second issue is opened: its seed's id is read from the entry, its body is never read, and once a change takes it, its filer's body is kept below `<!-- sdlc:filed -->` |"""),
    ("""opened if there is none. An edit edits the comment in place;""",
    """opened if there is none. An idea or a bug whose `Issue:` line's first issue someone filed (open,
    carrying none of the register's labels, `sdlc` or `landed`, and holding no entry) is held on that
    issue itself instead: labelled first, then its entry posted, so no second issue is opened. An edit
    edits the comment in place;"""),
    ("""`/sdlc:triage` reads the open ones that carry neither `sdlc` (a change's own) nor `triaged` nor
    `landed`, through `sdlc.py intake`.""",
    """`/sdlc:triage` reads the open ones that carry neither `sdlc` (a change's own) nor `triaged` nor
    `landed`, nor, with the register on GitHub issues, a seed label, through `sdlc.py intake`. With the
    register on GitHub issues, an idea or a bug filed from an issue is held on that issue itself,
    labelled with its kind, and no second issue is opened: `mark-triaged` tells it once that the change
    taking it up will close it, with no `triaged` label and no parent, and the change `new --seed`
    opens takes it as its own issue. Its body is never read; once a change takes it, the change's text
    goes above a `<!-- sdlc:filed -->` line and the filer's body is kept below it, never retitled,
    `sync` and close rewriting only the text above, and a dropped change gives the body back as filed.
    Such a change's own number is never on its `closes:` line, and `preflight` names it as `filed`,
    which the factory's landing reads as its `issue` signal."""),
    ]
    for old, new in reps:
        assert old in t, old[:60]
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 88

Command:
    grep -n "def cmd_accept\|\"accept\"" scripts/sdlc.py | head -3
Exit: 0
Output:
    142:    "checks", "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base",
    4433:def cmd_accept(root: Path, ident: str, base: str | None = None) -> int:
    4517:    "accept",

### Call 89

Command:
    uv run --quiet --script scripts/sdlc.py accept 585
Exit: 1
Output:
        },
        {
          "name": "contributing-names-the-tracker-calls",
          "command": "j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' \"$j\" | grep -qF -- '- `issue(number)`:' && printf '%s' \"$j\" | grep -qF 'close=None, label=True)`' && printf '%s' \"$j\" | grep -qF '`keep_from`'",
          "exit": 0,
          "passed": true,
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
      "base": "492d2e56218f03d45e90ee4a91fe9d60f6df5a1d",
      "problems": [],
      "warnings": []
    }

### Call 90

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/triage/SKILL.md")
    t = p.read_text()
    old = "> `Hold each idea or bug filed from an issue on that issue itself, labelled with its kind and opening no second issue, open an issue for any other idea or bug, and put each nit as a comment on its theme's;"
    new = "> `File each idea or bug from an issue held on that issue itself, labelled with its kind, opening no second issue; open an issue for any other idea or bug, and put each nit as a comment on its theme's;"
    assert old in t
    p.write_text(t.replace(old, new, 1), encoding="utf-8")
    EOF
    uv run --quiet --script scripts/sdlc.py accept 585 | grep -E '"(name|passed)"'
Exit: 0
Output:
          "name": "intent-leaves-its-own-issue-off-closes",
          "passed": true,
          "name": "triage-says-it-adopts",
          "passed": true,
          "name": "reference-names-the-filed-issue",
          "passed": true,
          "name": "contributing-names-the-tracker-calls",
          "passed": true,
      "passed": true,

### Call 91

Command:
    git grep -n "issue per idea or bug\|filing an idea or a bug opens\|opens a second issue\|Open an issue for each of these entries\|closes.*part\b.*preflight\|in #M\|Filed as <id>" -- README.md docs plugins/factory/README.md skills guide | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 92

Command:
    git grep -n -i "triaged\` label\|labels it \`triaged\`\|its own issue.*idea\|an idea's or a bug's own\|issue of its own" -- README.md docs skills plugins/factory/README.md | head -20; git grep -n "\"closes\"\|closes\` part\|\`closes\`," -- docs/REFERENCE.md plugins/factory/README.md | head
Exit: 0
Output:
    docs/CONTRIBUTING.md:411:A reported bug is an issue too. `/sdlc:triage` records it and labels it `triaged`; label it by
    docs/REFERENCE.md:1293:`open-seed`) passes `new --seed <id>`, so an idea's or a bug's own issue becomes the change's,
    docs/REFERENCE.md:1348:taking it up will close it, with no `triaged` label and no parent, and the change `new --seed`
    docs/REFERENCE.md:1367:  lose their `triaged` label and parent and go back to triage.
    docs/REFERENCE.md:1381:`triaged` label, and its parent (the entry's first issue, or the change's issue), closing those a
    skills/drop/SKILL.md:23:stays open, loses its `triaged` label and its parent, and is told why.
    skills/intent/SKILL.md:317:its `idea:` or `fixes:` line will hold); leave it out for a change from no seed. With the register on GitHub issues, an idea's or a bug's own issue
    skills/triage/SKILL.md:208:   kind, and no second issue is opened; any other entry goes on an issue of its own, a nit on its
    skills/triage/SKILL.md:229:   records, labels it `triaged`, sets its parent (an entry's first issue, or the change's issue),
    docs/REFERENCE.md:1988:`nits --change`, `closes`, `checks`, `findings` and `context` give it, then `branches`, the files

### Call 93

Command:
    sed -n 1378,1384p docs/REFERENCE.md; sed -n 314,320p skills/intent/SKILL.md
Exit: 0
Output:
    An issue too thin to judge gets its author asked, by `sdlc.py needs-info`, and the `needs-info`
    label; `intake` leaves it out until the author comments. Then `sdlc.py mark-triaged`, from the
    main checkout, tells each open issue the repo records where it stands: one comment each, the
    `triaged` label, and its parent (the entry's first issue, or the change's issue), closing those a
    verdict closed. It reads only what is committed on the base branch and the open changes, so a run
    that stops halfway is finished by the next. `/sdlc:close` reruns the marking once the change's
    entries are on the base branch. An issue the marking labelled whose record went (an entry's
    ```

    `--seed` names the seed the change takes, by its register id, the first of several (the first id
    its `idea:` or `fixes:` line will hold); leave it out for a change from no seed. With the register on GitHub issues, an idea's or a bug's own issue
    becomes the change's.

    It prints the folder's path, the worktree's and the main checkout's, and the issue's URL when it

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    old = """main checkout, tells each open issue the repo records where it stands: one comment each, the
    `triaged` label, and its parent (the entry's first issue, or the change's issue), closing those a
    verdict closed."""
    new = """main checkout, tells each open issue the repo records where it stands: one comment each, the
    `triaged` label (but on an issue holding its own entry, above), and its parent (the entry's first
    issue, or the change's issue), closing those a verdict closed."""
    assert old in t
    p.write_text(t.replace(old, new, 1), encoding="utf-8")
    p = Path("skills/intent/SKILL.md")
    t = p.read_text()
    old = "With the register on GitHub issues, an idea's or a bug's own issue\nbecomes the change's."
    new = ("With the register on GitHub issues, an idea's or a bug's own issue\nbecomes the change's, "
           "one someone filed included, whose number then stays off `closes:`.")
    assert old in t
    p.write_text(t.replace(old, new, 1), encoding="utf-8")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 95

Command:
    sed -n 1984,1995p docs/REFERENCE.md; git grep -n "SIGNAL_KINDS\|\`issue\` signal\|issue signal" -- docs plugins/factory/README.md | head
Exit: 0
Output:
    `/sdlc:ship` reads all of this in one call, `sdlc.py preflight NNN`: the change's undone notes,
    the nits its diff touches, the issues on its `closes:` line, its acceptance checks, its earlier
    findings and the context docs its diff could have made wrong, each part as `undone`,
    `nits --change`, `closes`, `checks`, `findings` and `context` give it, then `branches`, the files
    beside ship's skill those parts call for, which ship reads and no others, `untracked`, each
    untracked file outside the change's folder and `.sdlc/last-id`, and `decisions`, a factory run's
    open `decisions.md` lines: each assumed default with its alternatives, and each blocking line,
    which stops ship until the person answers it. A run that stopped before its approver can leave
    such a default, so ship shows each one, its question confirms each as shown (`--changed D<n>`
    for one the person changed), and `sdlc.py ship NNN --confirmed D2,D3` ticks the confirmed ones
    in the landing's own form, refusing while any default or blocking line is still open. `sdlc.py ship`
    docs/REFERENCE.md:1353:which the factory's landing reads as its `issue` signal. It checks each against the code and the closed changes, and
    plugins/factory/README.md:459:  carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit
    plugins/factory/README.md:1652:`filed` (585), so its landing carries the `issue` signal and the issue is closed; one whose

### Call 96

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    start = t.index("`landed`, nor, with the register on GitHub issues, a seed label, through `sdlc.py intake`.")
    head = "`landed`, nor, with the register on GitHub issues, a seed label, through `sdlc.py intake`."
    s = t.index(" With the\nregister on GitHub issues, an idea or a bug filed from an issue is held", start)
    e = t.index("which the factory's landing reads as its `issue` signal.", s) + len("which the factory's landing reads as its `issue` signal.")
    moved = t[s + 1 : e]
    t = t[:s] + t[e:]
    anchor = "\nAn issue that opens with `<!-- sdlc:host-bug:`"
    assert anchor in t
    t = t.replace(anchor, "\n" + moved + "\n" + anchor, 1)
    p.write_text(t, encoding="utf-8")
    EOF
    grep -n "through \`sdlc.py intake\`" -A3 docs/REFERENCE.md | head -5; grep -n "^register on GitHub issues, an idea or a bug filed\|^With the$" -B2 -A10 docs/REFERENCE.md | sed -n 1,16p
Exit: 0
Output:
    1345:`landed`, nor, with the register on GitHub issues, a seed label, through `sdlc.py intake`. It checks each against the code and the closed changes, and
    1346-after one approval records each issue once, in one of three ways:
    1347-
    1348-- **An entry** carrying an `Issue: #12, #15` line: the issues it was filed from, the first the
    1364-  counts them under `bugs.triaged`.
    1365-
    1366:With the
    1367:register on GitHub issues, an idea or a bug filed from an issue is held on that issue itself,
    1368-labelled with its kind, and no second issue is opened: `mark-triaged` tells it once that the change
    1369-taking it up will close it, with no `triaged` label and no parent, and the change `new --seed`
    1370-opens takes it as its own issue. Its body is never read; once a change takes it, the change's text
    1371-goes above a `<!-- sdlc:filed -->` line and the filer's body is kept below it, never retitled,
    1372-`sync` and close rewriting only the text above, and a dropped change gives the body back as filed.
    1373-Such a change's own number is never on its `closes:` line, and `preflight` names it as `filed`,
    1374-which the factory's landing reads as its `issue` signal.
    1375-
    1376-An issue that opens with `<!-- sdlc:host-bug:` was filed by `/sdlc:bug` in another repo (see
    1377-*Trackers*): `intake` flags it `from_host`, and the entry triage files from it carries

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    old1 = """`landed`, nor, with the register on GitHub issues, a seed label, through `sdlc.py intake`. It checks each against the code and the closed changes, and
    after one approval records each issue once, in one of three ways:"""
    new1 = """`landed`, nor, with the register on GitHub issues, a seed label, through `sdlc.py intake`. It
    checks each against the code and the closed changes, and after one approval records each issue
    once, in one of three ways:"""
    old2 = """With the
    register on GitHub issues, an idea or a bug filed from an issue is held on that issue itself,
    labelled with its kind, and no second issue is opened: `mark-triaged` tells it once that the change
    taking it up will close it, with no `triaged` label and no parent, and the change `new --seed`
    opens takes it as its own issue."""
    new2 = """With the register on GitHub issues, an idea or a bug filed from an issue is held on that issue
    itself, labelled with its kind, and no second issue is opened: `mark-triaged` tells it once that
    the change taking it up will close it, with no `triaged` label and no parent, and the change `new
    --seed` opens takes it as its own issue."""
    for o, n in ((old1, new1), (old2, new2)):
        assert o in t
        t = t.replace(o, n, 1)
    p.write_text(t, encoding="utf-8")
    EOF
    uv run --quiet --script scripts/sdlc.py accept 585 | grep -E '"passed"'
Exit: 0
Output:
          "passed": true,
          "passed": true,
          "passed": true,
          "passed": true,
      "passed": true,

### Call 98

Command:
    uv run --group dev ruff check . ; uv run --group dev ruff format --check . 2>&1 | tail -5
Exit: 0
Output:
    E501 Line too long (104 > 100)
        --> tests/test_register_github.py:1160:101
         |
    1158 |     assert sdlc.cmd_mark_triaged(root) == 0, capsys.readouterr().out
    1159 |     again = [c for c in gh()["calls"][before:] if c[:1] == ["issue"] and c[2:3] in (["10"],
    1160 |                                                                                    ["12"])]  # fmt: skip
         |                                                                                                     ^^^^
    1161 |     assert again == [], again
         |

    Found 1 error.
    961 +         ),  # fmt: skip
    962 |         "no-issue-line": _filed(),
        |

    3 files would be reformatted, 490 files already formatted

### Call 99

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    t = p.read_text()
    old = '''    again = [c for c in gh()["calls"][before:] if c[:1] == ["issue"] and c[2:3] in (["10"],
                                                                                       ["12"])]  # fmt: skip
    '''
    new = '''    again = [c for c in gh()["calls"][before:] if c[:1] == ["issue"] and c[2:3] in (["10"], ["12"])]
    '''
    assert old in t
    p.write_text(t.replace(old, new), encoding="utf-8")
    EOF
    uv run --group dev ruff format --diff . 2>&1 | head -80
Exit: 0
Output:
             "retired": _filed(labels=[{"name": "sdlc:retired"}]),
    -        "holds-an-entry": _filed(comments=[_comment(10, 9, sdlc.register_github.entry_comment(
    -            "2026-12-01-9", NIT.replace("01-3]", "01-9]")))]),  # fmt: skip
    +        "holds-an-entry": _filed(
    +            comments=[
    +                _comment(
    +                    10,
    +                    9,
    +                    sdlc.register_github.entry_comment(
    +                        "2026-12-01-9", NIT.replace("01-3]", "01-9]")
    +                    ),
    +                )
    +            ]
    +        ),  # fmt: skip
             "no-issue-line": _filed(),
             "unreadable": None,
         }[case]

    3 files would be reformatted, 490 files already formatted
    [This command modified 1 file you've previously read: tests/test_register_github.py. Call Read before editing.]

### Call 100

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    t = p.read_text()
    old = '''        "holds-an-entry": _filed(comments=[_comment(10, 9, sdlc.register_github.entry_comment(
                "2026-12-01-9", NIT.replace("01-3]", "01-9]")))]),  # fmt: skip
    '''
    new = '''        "holds-an-entry": _filed(comments=[held]),
    '''
    assert old in t
    t = t.replace(old, new)
    old2 = '''    root = _repo(tmp_path)
        filed = {
            "closed": _filed(state="CLOSED"),'''
    new2 = '''    root = _repo(tmp_path)
        nit = NIT.replace("01-3]", "01-9]")
        held = _comment(10, 9, sdlc.register_github.entry_comment("2026-12-01-9", nit))
        filed = {
            "closed": _filed(state="CLOSED"),'''
    assert old2 in t
    t = t.replace(old2, new2)
    p.write_text(t, encoding="utf-8")
    EOF
    uv run --group dev ruff format scripts/register_github.py scripts/sdlc.py tests/test_register_github.py && uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1
Exit: 0
Output:
    2 files reformatted, 1 file left unchanged
    All checks passed!
    493 files already formatted
    [This command modified 3 files you've previously read: scripts/sdlc.py, tests/test_register_github.py, scripts/register_github.py. Call Read before editing.]

### Call 101

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_output_checks.py tests/test_feature_map.py tests/test_defaults.py tests/test_factory_docs.py 2>&1 | tail -8
Exit: 0
Output:
    >       assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
    E       AssertionError: sdlc.py calls these in register_github.py; they should stay: ['filed_by_someone', 'return_body']
    E       assert not ['filed_by_someone', 'return_body']

    tests/test_modules.py:1336: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[register_github]
    1 failed, 1458 passed in 59.71s

### Call 102

Command:
    sed -n 1270,1340p tests/test_modules.py | grep -n "register_github\|STAY\|stay\|def \|calls" | head -30
Exit: 0
Output:
    19:def test_the_docs_point_to_the_machine_pool_module() -> None:
    30:def test_the_docs_name_every_factory_module() -> None:
    46:def test_run_state_defines_no_constant() -> None:
    47:    """171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, or, a
    58:def test_the_line_between_script_and_module_holds(
    61:    """R3: a function moves when it is a named entry or only moved code calls it. One the script
    62:    reaches in the module that isn't named should have stayed; one in the script that only the
    63:    module calls should have moved."""
    66:    stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
    67:    assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"

### Call 103

Command:
    grep -n "register_github" tests/test_modules.py | head; grep -n "MODULE_ENTRIES\|\"give_back\"" tests/test_modules.py | head
Exit: 0
Output:
    31:REGISTER_GITHUB_PY = ROOT / "scripts" / "register_github.py"
    178:    "register_github": REGISTER_GITHUB_PY,
    518:        "register_github",
    521:        _beside("register_github"),
    522:        id="register_github",
    602:        pytest.param(SDLC_PY, REGISTER_GITHUB_PY, REGISTER_GITHUB_NAMES, id="register_github"),
    717:def test_the_register_github_docstring_holds_the_rules() -> None:
    718:    """558: `register_github.py`'s docstring is the issues register's contract."""
    723:    assert not missing, f"register_github.py's docstring lacks {missing}"
    808:                         ("register_github", REGISTER_GITHUB_PY)):  # fmt: skip
    162:    "labels_of", "status_line", "adopt", "seed_of", "give_back", "REGISTER_CACHE",

### Call 104

Command:
    sed -n 155,168p tests/test_modules.py
Exit: 0
Output:
    REGISTER_FILE_NAMES = {"read", "plan", "write", "files", "plan_text"}
    # 558: the register kept as GitHub issues, its second backend: the four calls, and what core
    # asks of the issues alone.
    REGISTER_GITHUB_NAMES = {
        "read", "plan", "write", "files", "fresh", "cached", "view", "render", "problems",
        "holder_of", "notes_of", "ids_used", "sends", "post_notes", "post_verdict", "verdicts",
        "verdict_comment", "entry_comment", "retired_comment", "seed_body", "nits_body",
        "labels_of", "status_line", "adopt", "seed_of", "give_back", "REGISTER_CACHE",
        "REGISTER_SENDS", "REGISTER_EVERY", "ENTRY_CAP",
    }  # fmt: skip

    # The modules bound to `sdlc.py`, each of whose `sdlc.<name>` calls counts as the script's own for
    # every other one's line.
    SDLC_BOUND = {

### Call 105

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    t = p.read_text()
    old = '''# 558: the register kept as GitHub issues, its second backend: the four calls, and what core
    # asks of the issues alone.
    REGISTER_GITHUB_NAMES = {
        "read", "plan", "write", "files", "fresh", "cached", "view", "render", "problems",
        "holder_of", "notes_of", "ids_used", "sends", "post_notes", "post_verdict", "verdicts",
        "verdict_comment", "entry_comment", "retired_comment", "seed_body", "nits_body",
        "labels_of", "status_line", "adopt", "seed_of", "give_back", "REGISTER_CACHE",
        "REGISTER_SENDS", "REGISTER_EVERY", "ENTRY_CAP",
    }  # fmt: skip'''
    new = '''# 558: the register kept as GitHub issues, its second backend: the four calls, and what core
    # asks of the issues alone; 585: what it asks of an issue someone filed that a change took.
    REGISTER_GITHUB_NAMES = {
        "read", "plan", "write", "files", "fresh", "cached", "view", "render", "problems",
        "holder_of", "notes_of", "ids_used", "sends", "post_notes", "post_verdict", "verdicts",
        "verdict_comment", "entry_comment", "retired_comment", "seed_body", "nits_body",
        "labels_of", "status_line", "adopt", "seed_of", "give_back", "REGISTER_CACHE",
        "REGISTER_SENDS", "REGISTER_EVERY", "ENTRY_CAP", "return_body", "filed_by_someone",
        "FILED_MARK",
    }  # fmt: skip'''
    assert old in t
    p.write_text(t.replace(old, new), encoding="utf-8")
    EOF
    uv run --group dev pytest -q -n 1 tests/test_modules.py 2>&1 | tail -2
Exit: 0
Output:
    ............................................................             [100%]
    204 passed in 28.23s

### Call 106

Command:
    grep -ln "recorded_issues\|def mark(\|\.mark(\|_closes_report\|opened_intent\|keep_from\|seed_body" tests/*.py
Exit: 0
Output:
    tests/test_archive.py
    tests/test_autopilot.py
    tests/test_modules.py
    tests/test_output_checks.py
    tests/test_register_github.py
    tests/test_register_lands.py
    tests/test_stage_lifecycle.py
    tests/test_upstream.py

### Call 107

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_intake.py tests/test_register_lands.py tests/test_stage_lifecycle.py tests/test_upstream.py tests/test_preflight.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 90%]
    ........................                                                 [100%]
    240 passed in 125.25s (0:02:05)

### Call 108

Command:
    ls .sdlc/work/585-triage-adopts-the-filed-issue/; ls templates | grep -i note
Exit: 0
Output:
    checks.md
    intent.md
    plan.md
    runs
    spec.md
    notes.md

### Call 109

Command:
    cat templates/notes.md
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 110

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict 2>&1 | tail -5
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 111

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 112

Command:
    uv run --quiet --script scripts/sdlc.py accept 585 > /dev/null && echo accept-ok
Exit: 0
Output:
    accept-ok

### Call 113

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 114

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_an_idea_filed_from_an_issue_is_held_on_it tests/test_register_github.py::test_an_entry_whose_issue_cant_be_adopted_opens_its_own tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once tests/test_register_github.py::test_an_adopted_issue_is_read_as_its_seed tests/test_register_github.py::test_a_seed_label_with_no_entry_is_a_problem tests/test_register_github.py::test_triage_tells_an_adopted_issue_once tests/test_register_github.py::test_triage_on_issues tests/test_register_github.py::test_a_change_takes_an_adopted_issue tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back tests/test_register_github.py::test_preflight_names_a_filed_own_issue tests/test_archive.py::test_sync_and_close_keep_the_filed_text tests/test_archive.py::test_the_file_register_still_labels_triaged tests/test_intake.py::test_intake_never_offers_an_adopted_issue tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes tests/test_autopilot.py::test_opened_intent_leaves_its_own_issue_off_closes tests/test_land.py::test_a_filed_own_issue_is_an_issue_signal
Exit: 0
Output:
    ..........................                                               [100%]
    26 passed in 17.18s

### Call 115

Command:
    uv run --quiet --script scripts/sdlc.py accept 585
Exit: 0
Output:
        },
        {
          "name": "contributing-names-the-tracker-calls",
          "command": "j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' \"$j\" | grep -qF -- '- `issue(number)`:' && printf '%s' \"$j\" | grep -qF 'close=None, label=True)`' && printf '%s' \"$j\" | grep -qF '`keep_from`'",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "492d2e56218f03d45e90ee4a91fe9d60f6df5a1d",
      "problems": [],
      "warnings": []
    }

### Call 116

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/register_github.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/intent/SKILL.md
     M skills/triage/SKILL.md
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_seed.py
     M tests/test_intake.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_register_github.py
    ?? .sdlc/work/585-triage-adopts-the-filed-issue/
    492d2e56 File 2026-12-26-10, 2026-12-26-11

